"""Verificação profunda de uma vaga antes de recomendá-la.

Faz a parte mecânica que a triagem rápida costuma errar: acha a vaga no site de
recrutamento da própria empresa, lê a descrição inteira, o salário (com moeda e
país), as perguntas do formulário, as faixas de outras vagas da mesma empresa no
Brasil e a lista de países, quando a vaga linka uma.

Uso:
    python -I verificar.py --url https://job-boards.greenhouse.io/<empresa>/jobs/<id>
    python -I verificar.py --url https://jobs.ashbyhq.com/<empresa>/<id>
    python -I verificar.py --url https://jobs.lever.co/<empresa>/<id>
    python -I verificar.py --url <qualquer outro link, como Gupy>   (mostra o texto da página)
    python -I verificar.py --empresa "Nome" --cargo "nome do cargo"
    (vaga de agregador ou do LinkedIn: use --empresa e --cargo para achar o board da empresa)

Opções: --token <slug do ATS> quando o nome da empresa não bate com o slug;
--salvar grava o resultado em dados/verificacoes/<empresa>-<id>.json.
"""

import argparse
import datetime as dt
import json
import re
import sys
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # funciona com python -I
from coletor import baixar, baixar_texto, sinais_de_golpe, texto_puro  # noqa: E402

PASTA = Path(__file__).resolve().parent
BRASIL = re.compile(r"brazil|brasil|s[aã]o paulo|\blatam\b|latin america|south america", re.I)
ELIMINATORIAS = {
    "fuso ou horário": re.compile(r"time ?zone|working hours|\bpst\b|\best\b|\bcst\b|hor[aá]rio|fuso", re.I),
    "autorização de trabalho ou visto": re.compile(r"authori[sz]ed|work permit|visa|sponsor|eligible work", re.I),
    "local ou mudança": re.compile(r"relocat|located in|reside|based in|city|country|commute|office", re.I),
    "graduação": re.compile(r"bachelor|degree|gradua|university|diploma|gpa|promedio|transcript", re.I),
    "anos de experiência": re.compile(r"years? of experience|\d\+? years|anos de experi", re.I),
    "idioma": re.compile(r"english|spanish|portuguese|espa[nñ]ol|ingl[eê]s|language", re.I),
    "salário": re.compile(r"salary|compensation|pretens|expectation", re.I),
}
SALARIO_TEXTO = re.compile(
    r"(?:salary|range|compensation|pay|sal[aá]rio|remunera[cç][aã]o|faixa)[^.]{0,80}?((?:US|R)?\$\s?[\d.,]+\s?[kK]?\s?(?:-|–|to|and|a|at[eé])\s?(?:US|R)?\$?\s?[\d.,]+\s?[kK]?[^.]{0,60})",
    re.I,
)


def slug_variantes(empresa):
    base = (empresa or "").lower().strip()
    sem = re.sub(r"[^a-z0-9]", "", base)
    hifen = re.sub(r"[^a-z0-9]+", "-", base).strip("-")
    return list(dict.fromkeys(v for v in [sem, hifen, base.replace(" ", ""), sem + "inc", sem + "hq", sem + ".com", sem + ".ai"] if v))


def tentar(func, *args):
    try:
        return func(*args)
    except Exception:
        return None


# ---------- Leitura por ATS ----------

def greenhouse_vagas(token):
    dados = tentar(baixar, f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs?content=true")
    if not dados or "jobs" not in dados:
        return None
    return [{"ats": "greenhouse", "token": token, "id": str(j["id"]), "titulo": j["title"],
             "local": (j.get("location") or {}).get("name", ""), "url": j.get("absolute_url"),
             "conteudo": j.get("content", "")} for j in dados["jobs"]]


def greenhouse_detalhe(token, id_):
    j = baixar(f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs/{id_}?questions=true&pay_transparency=true")
    perguntas = []
    for q in j.get("questions") or []:
        opcoes = [v["label"] for f in q.get("fields", []) for v in (f.get("values") or [])]
        perguntas.append({"pergunta": q.get("label"), "obrigatoria": bool(q.get("required")), "opcoes": opcoes})
    faixas = [f"{p.get('title') or ''} {p.get('min_cents', 0) / 100:,.0f}-{p.get('max_cents', 0) / 100:,.0f} {p.get('currency_type', '')}".strip()
              for p in j.get("pay_input_ranges") or []]
    return {"titulo": j.get("title"), "local": (j.get("location") or {}).get("name", ""), "url": j.get("absolute_url"),
            "aberta_em": (j.get("first_published") or "")[:10], "atualizada_em": (j.get("updated_at") or "")[:10],
            "descricao": texto_completo(j.get("content")), "html": html_puro(j.get("content")), "salario": faixas,
            "perguntas": perguntas}


def ashby_vagas(token):
    dados = tentar(baixar, f"https://api.ashbyhq.com/posting-api/job-board/{urllib.parse.quote(token)}?includeCompensation=true")
    if not dados or "jobs" not in dados:
        return None
    saida = []
    for j in dados["jobs"]:
        locais = [j.get("location") or ""] + [s.get("location", "") for s in j.get("secondaryLocations") or []]
        saida.append({"ats": "ashby", "token": token, "id": j["id"], "titulo": j["title"], "local": " / ".join(filter(None, locais)),
                      "url": j.get("jobUrl"), "bruto": j, "conteudo": j.get("descriptionPlain") or ""})
    return saida


def ashby_detalhe(token, id_, bruto=None):
    if bruto is None:
        bruto = next((v["bruto"] for v in ashby_vagas(token) or [] if v["id"] == id_), {})
    faixas = []
    for tier in (bruto.get("compensation") or {}).get("compensationTiers") or []:
        for c in tier.get("components") or []:
            if c.get("minValue") or c.get("maxValue"):
                faixas.append(f"{tier.get('title') or 'geral'}: {c.get('compensationType')} {c.get('minValue')}-{c.get('maxValue')} "
                              f"{c.get('currencyCode')} por {c.get('interval')}")
    perguntas = []
    consulta = ("query ApiJobPosting($organizationHostedJobsPageName: String!, $jobPostingId: String!) { jobPosting("
                "organizationHostedJobsPageName: $organizationHostedJobsPageName, jobPostingId: $jobPostingId) { applicationForm "
                "{ sections { fieldEntries { field isRequired } } } } }")
    corpo = json.dumps({"operationName": "ApiJobPosting", "query": consulta,
                        "variables": {"organizationHostedJobsPageName": token, "jobPostingId": id_}}).encode()
    try:
        import urllib.request
        pedido = urllib.request.Request("https://jobs.ashbyhq.com/api/non-user-graphql?op=ApiJobPosting", data=corpo,
                                        headers={"Content-Type": "application/json", "User-Agent": "radar-vagas/1.0"})
        with urllib.request.urlopen(pedido, timeout=25) as r:
            form = json.load(r)["data"]["jobPosting"]["applicationForm"]
        for secao in form.get("sections") or []:
            for f in secao.get("fieldEntries") or []:
                campo = f.get("field") or {}
                perguntas.append({"pergunta": campo.get("title"), "obrigatoria": bool(f.get("isRequired")),
                                  "opcoes": [o.get("label") for o in campo.get("selectableValues") or []]})
    except Exception as erro:
        perguntas.append({"pergunta": f"(não foi possível ler o formulário: {erro})", "obrigatoria": False, "opcoes": []})
    locais = [bruto.get("location") or ""] + [s.get("location", "") for s in bruto.get("secondaryLocations") or []]
    return {"titulo": bruto.get("title"), "local": " / ".join(filter(None, locais)), "url": bruto.get("jobUrl"),
            "aberta_em": (bruto.get("publishedAt") or "")[:10], "atualizada_em": "",
            "descricao": texto_completo(bruto.get("descriptionHtml") or bruto.get("descriptionPlain")),
            "html": bruto.get("descriptionHtml") or "", "salario": faixas, "perguntas": perguntas}


def lever_vagas(token):
    dados = tentar(baixar, f"https://api.lever.co/v0/postings/{token}?mode=json")
    if not isinstance(dados, list) or not dados:
        return None
    saida = []
    for j in dados:
        cat = j.get("categories") or {}
        saida.append({"ats": "lever", "token": token, "id": j["id"], "titulo": j["text"],
                      "local": " / ".join(filter(None, [cat.get("location"), ", ".join(cat.get("allLocations") or [])])),
                      "url": j.get("hostedUrl"), "bruto": j, "conteudo": j.get("descriptionPlain") or ""})
    return saida


def lever_detalhe(token, id_, bruto=None):
    if bruto is None:
        bruto = next((v["bruto"] for v in lever_vagas(token) or [] if v["id"] == id_), {})
    listas = "\n".join(f"{l.get('text')}:\n{texto_completo(l.get('content'))}" for l in bruto.get("lists") or [])
    faixa = bruto.get("salaryRange") or {}
    perguntas = []
    pagina = tentar(baixar_texto, f"https://jobs.lever.co/{token}/{id_}/apply") or ""
    for rotulo in re.findall(r'class="application-label[^"]*"[^>]*>(.*?)</div>', pagina, re.S):
        texto = re.sub(r"<[^>]+>", " ", rotulo)
        texto = re.sub(r"\s+", " ", texto).strip()
        if texto:
            perguntas.append({"pergunta": texto.rstrip("✱ *"), "obrigatoria": "✱" in texto, "opcoes": []})
    cat = bruto.get("categories") or {}
    return {"titulo": bruto.get("text"), "local": " / ".join(filter(None, [cat.get("location"), ", ".join(cat.get("allLocations") or [])])),
            "url": bruto.get("hostedUrl"),
            "aberta_em": dt.datetime.fromtimestamp(bruto.get("createdAt", 0) / 1000).date().isoformat() if bruto.get("createdAt") else "",
            "atualizada_em": "", "descricao": texto_completo("\n".join(filter(None, [bruto.get("descriptionPlain"), listas, bruto.get("additionalPlain")]))),
            "salario": [f"{faixa.get('min')}-{faixa.get('max')} {faixa.get('currency')} {faixa.get('interval')}"] if faixa else [],
            "html": (bruto.get("description") or "") + " ".join(l.get("content", "") for l in bruto.get("lists") or []),
            "perguntas": perguntas}


def bamboohr_vagas(token):
    dados = tentar(baixar, f"https://{token}.bamboohr.com/careers/list")
    if not dados or not dados.get("result"):
        return None
    saida = []
    for j in dados["result"]:
        loc = j.get("location") or {}
        ats_loc = j.get("atsLocation") or {}
        local = ", ".join(filter(None, [loc.get("city"), loc.get("state"), ats_loc.get("country")]))
        saida.append({"ats": "bamboohr", "token": token, "id": str(j["id"]), "titulo": j.get("jobOpeningName", ""),
                      "local": local or j.get("jobOpeningName", ""), "url": f"https://{token}.bamboohr.com/careers/{j['id']}",
                      "conteudo": ""})
    return saida


def bamboohr_detalhe(token, id_):
    jo = (baixar(f"https://{token}.bamboohr.com/careers/{id_}/detail").get("result") or {}).get("jobOpening") or {}
    loc = jo.get("location") or {}
    return {"titulo": jo.get("jobOpeningName"), "url": jo.get("jobOpeningShareUrl") or f"https://{token}.bamboohr.com/careers/{id_}",
            "local": ", ".join(filter(None, [loc.get("city"), loc.get("state"), loc.get("addressCountry")])) or jo.get("jobOpeningName", ""),
            "aberta_em": (jo.get("datePosted") or "")[:10], "atualizada_em": "",
            "descricao": texto_completo(jo.get("description")), "html": html_puro(jo.get("description")),
            "salario": [jo["compensation"]] if jo.get("compensation") else [],
            "perguntas": []}


LISTAR = {"greenhouse": greenhouse_vagas, "ashby": ashby_vagas, "lever": lever_vagas, "bamboohr": bamboohr_vagas}


def html_puro(conteudo):
    import html as html_lib
    return html_lib.unescape(conteudo or "")


def texto_completo(conteudo):
    import coletor
    limite, coletor.LIMITE_DESCRICAO = coletor.LIMITE_DESCRICAO, 10**7
    try:
        return texto_puro(conteudo)
    finally:
        coletor.LIMITE_DESCRICAO = limite


def detalhe(vaga):
    if vaga["ats"] == "greenhouse":
        return greenhouse_detalhe(vaga["token"], vaga["id"])
    if vaga["ats"] == "ashby":
        return ashby_detalhe(vaga["token"], vaga["id"], vaga.get("bruto"))
    if vaga["ats"] == "bamboohr":
        return bamboohr_detalhe(vaga["token"], vaga["id"])
    return lever_detalhe(vaga["token"], vaga["id"], vaga.get("bruto"))


# ---------- Achar a vaga ----------

def pela_url(url):
    m = re.search(r"greenhouse\.io/(?:embed/job_app\?for=)?([\w-]+)/jobs/(\d+)", url)
    if m:
        return [{"ats": "greenhouse", "token": m.group(1), "id": m.group(2)}], m.group(1)
    m = re.search(r"jobs\.ashbyhq\.com/([^/]+)/([0-9a-f-]{36})", url)
    if m:
        return [{"ats": "ashby", "token": urllib.parse.unquote(m.group(1)), "id": m.group(2)}], m.group(1)
    m = re.search(r"jobs\.lever\.co/([\w-]+)/([0-9a-f-]{36})", url)
    if m:
        return [{"ats": "lever", "token": m.group(1), "id": m.group(2)}], m.group(1)
    m = re.search(r"([\w-]+)\.bamboohr\.com/careers/(\d+)", url)
    if m:
        return [{"ats": "bamboohr", "token": m.group(1), "id": m.group(2)}], m.group(1)
    return None, None


def achar_board(empresa, token=None):
    """Devolve (ats, token, vagas) do primeiro board que responder."""
    for t in ([token] if token else []) + slug_variantes(empresa):
        for ats, listar in LISTAR.items():
            vagas = listar(t)
            if vagas:
                return ats, t, vagas
    return None, None, []


def pontuar(vaga, palavras):
    titulo = vaga["titulo"].lower()
    acertos = sum(1 for p in palavras if p in titulo)
    return (acertos, bool(BRASIL.search(vaga["local"] or "")))


# ---------- Sinais extras ----------

def lista_de_paises(descricao, html_bruto=""):
    """Procura links de planilha ou página de países e, se for Google Sheets, lê a linha do Brasil."""
    achados = []
    texto = (descricao or "") + " " + (html_bruto or "")
    for link in dict.fromkeys(re.findall(r"https://docs\.google\.com/spreadsheets/d/[\w-]+[^\s\"'<>)]*", texto)):
        doc = re.search(r"/d/([\w-]+)", link).group(1)
        gid = re.search(r"gid=(\d+)", link)
        csv = tentar(baixar_texto, f"https://docs.google.com/spreadsheets/d/{doc}/export?format=csv&gid={gid.group(1) if gid else 0}")
        linha = next((l for l in (csv or "").splitlines() if re.match(r"\s*\"?brazil|\s*\"?brasil", l, re.I)), None)
        achados.append({"link": link, "linha_brasil": linha or "Brasil não aparece na planilha (ou não deu para ler)"})
    for frase in re.findall(r"[^.]{0,120}(?:countries where we|cannot hire|can(?:not|'t) employ|eligible countries|"
                            r"where we can hire|employer of record|\bEOR\b)[^.]{0,120}", descricao or "", re.I):
        achados.append({"trecho": re.sub(r"\s+", " ", frase).strip()})
    return achados


def faixas_brasil(vagas, ats, token):
    """Faixas salariais publicadas em outras vagas da empresa no Brasil ou na América Latina."""
    saida = []
    for v in vagas:
        if not BRASIL.search(v.get("local") or ""):
            continue
        faixa = None
        if ats == "ashby":
            comp = (v.get("bruto") or {}).get("compensation") or {}
            faixa = comp.get("scrapeableCompensationSalarySummary") or comp.get("compensationTierSummary")
        elif ats == "lever":
            f = (v.get("bruto") or {}).get("salaryRange") or {}
            faixa = f"{f.get('min')}-{f.get('max')} {f.get('currency')} {f.get('interval')}" if f else None
        if not faixa:
            m = SALARIO_TEXTO.search(texto_completo(v.get("conteudo")))
            faixa = re.split(r"\n|\s{2,}", m.group(1).replace("\xa0", " "))[0].strip() if m else None
        if faixa:
            faixa = re.sub(r"\s+", " ", faixa.replace("&nbsp;", " ")).strip()
            saida.append(f"{v['titulo'].strip()} ({v['local']}): {faixa}")
    return saida[:15]


def eliminatorias(perguntas):
    saida = []
    for p in perguntas:
        rotulo = p.get("pergunta") or ""
        tipos = [nome for nome, padrao in ELIMINATORIAS.items() if padrao.search(rotulo)]
        if tipos and not re.match(r"^(first|last|legal|preferred) name|^email|^phone|^resume", rotulo, re.I):
            saida.append({**p, "tipo": ", ".join(tipos)})
    return saida


def pagina_generica(url):
    """Link que não é de Greenhouse, Ashby, Lever ou BambooHR (Gupy, site próprio): mostra o texto da página."""
    import html as html_lib
    try:
        bruto = baixar_texto(url)
    except Exception as erro:
        print(f"# Não foi possível abrir {url}: {erro}")
        print("Abra a vaga com a busca ou leitura de páginas da web e confira manualmente.")
        return
    bruto = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", bruto, flags=re.S | re.I)
    texto = html_lib.unescape(re.sub(r"<[^>]+>", " ", bruto))
    texto = re.sub(r"\s+", " ", texto).strip()
    print(f"# Página da vaga: {url}")
    print("- Não é um board com API conhecida: o formulário não dá para ler por aqui.")
    m = SALARIO_TEXTO.search(texto)
    print(f"- Salário citado na página: {m.group(1)[:120] if m else 'nenhum encontrado'}")
    print("- Sinais de golpe: " + ("; ".join(sinais_de_golpe(texto)) or "nenhum visto"))
    print("\n## Texto da página (até 15 mil caracteres)\n")
    print(texto[:15000] or "(página sem texto legível: pode ser carregada por JavaScript; use a leitura de páginas da web)")


# ---------- Principal ----------

def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--url")
    p.add_argument("--empresa")
    p.add_argument("--cargo", default="")
    p.add_argument("--token")
    p.add_argument("--salvar", action="store_true")
    a = p.parse_args()

    candidatos, token = (pela_url(a.url) if a.url else (None, None))
    if a.url and not candidatos:
        pagina_generica(a.url)
        return
    ats, vagas = None, []
    if candidatos:
        ats = candidatos[0]["ats"]
        vagas = LISTAR[ats](token) or []
        alvo = next((v for v in vagas if v["id"] == candidatos[0]["id"]), {**candidatos[0], "titulo": "", "local": ""})
    else:
        if not a.empresa:
            sys.exit("Passe --url com o link da vaga, ou --empresa e --cargo.")
        ats, token, vagas = achar_board(a.empresa, a.token)
        if not vagas:
            print(f"# {a.empresa}: nenhum board público achado em Greenhouse, Ashby ou Lever.")
            print("Procure o site de carreiras da empresa na web e confira a vaga e o Brasil manualmente.")
            return
        palavras = [w for w in a.cargo.lower().split() if len(w) > 2]
        minimo = len(palavras) if len(palavras) <= 2 else len(palavras) - 1
        parecidas = sorted((v for v in vagas if pontuar(v, palavras)[0] >= max(1, minimo)),
                           key=lambda v: pontuar(v, palavras), reverse=True)
        if not parecidas:
            print(f"# {a.empresa} ({ats}/{token}): {len(vagas)} vagas abertas, nenhuma parecida com '{a.cargo}'.")
            print("A vaga pode ter fechado ou ter outro nome. Vagas abertas no Brasil:")
            for v in vagas:
                if BRASIL.search(v["local"] or ""):
                    print(f"  - {v['titulo']} | {v['local']} | {v['url']}")
            return
        print(f"## Versões da vaga no board da empresa ({ats}/{token})")
        for v in parecidas[:12]:
            print(f"- {v['titulo']} | {v['local']} | {v['url']}")
        alvo = parecidas[0]
        print(f"\nAnalisando a versão mais próxima do Brasil: {alvo['titulo']} | {alvo['local']}\n")

    d = detalhe(alvo)
    if not d["salario"]:
        # Muitas vagas só citam a faixa no texto (ex.: "salary range between $80k and $120k").
        m = SALARIO_TEXTO.search(d.get("descricao") or "")
        if m:
            d["salario"] = ["(do texto da vaga) " + re.sub(r"\s+", " ", m.group(1)).strip()]
    hoje = dt.date.today()
    dias = (hoje - dt.date.fromisoformat(d["aberta_em"])).days if d.get("aberta_em") else None
    elim = eliminatorias(d["perguntas"])
    paises = lista_de_paises(d["descricao"], d.get("html", ""))
    brasil = faixas_brasil(vagas, ats, token)

    print(f"# {d['titulo']} ({ats}/{token})")
    print(f"- Link direto: {d['url']}")
    print(f"- Local: {d['local'] or 'não informado'}  |  Brasil citado no local: {'sim' if BRASIL.search(d['local'] or '') else 'NÃO'}")
    print(f"- Aberta em: {d.get('aberta_em') or 'não informado'}" + (f" ({dias} dias)" if dias is not None else "")
          + (f"  |  atualizada em {d['atualizada_em']}" if d.get("atualizada_em") else ""))
    print("\n## Salário publicado nesta vaga")
    print("\n".join(f"- {s}" for s in d["salario"]) or "- Nenhum.")
    print("\n## Faixas de outras vagas da empresa no Brasil ou na América Latina")
    print("\n".join(f"- {s}" for s in brasil) or "- Nenhuma publicada.")
    print("\n## Lista de países ou regras de contratação")
    print("\n".join(f"- {x.get('link', '')} => {x['linha_brasil']}" if "link" in x else f"- trecho: {x['trecho']}" for x in paises)
          or "- Nenhuma encontrada na descrição. Confirme se a empresa contrata no Brasil (vaga própria para o Brasil, EOR ou contractor).")
    print("\n## Perguntas eliminatórias do formulário")
    if not d["perguntas"]:
        print("- Formulário não disponível por API. Abra a vaga para conferir antes de recomendar.")
    for q in elim:
        opcoes = f" Opções: {', '.join(q['opcoes'][:8])}" if q["opcoes"] else ""
        print(f"- [{q['tipo']}] {q['pergunta']}{' (obrigatória)' if q['obrigatoria'] else ''}.{opcoes}")
    outras = [q for q in d["perguntas"] if q not in [{k: v for k, v in e.items() if k != 'tipo'} for e in elim]]
    if outras:
        print("\n## Outras perguntas do formulário")
        for q in outras:
            print(f"- {q['pergunta']}{' (obrigatória)' if q['obrigatoria'] else ''}")
    print("\n## Sinais de golpe")
    print("\n".join(f"- {g}" for g in sinais_de_golpe(d["descricao"])) or "- Nenhum visto.")
    print("\n## Descrição completa\n")
    print(d["descricao"])

    if a.salvar:
        pasta = PASTA / "dados" / "verificacoes"
        pasta.mkdir(parents=True, exist_ok=True)
        nome = re.sub(r"[^a-z0-9]+", "-", f"{token}-{alvo['id']}".lower())
        (pasta / f"{nome}.json").write_text(json.dumps({**d, "ats": ats, "token": token, "dias_aberta": dias,
                                                        "eliminatorias": elim, "paises": paises, "faixas_brasil": brasil},
                                                       ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n(salvo em {pasta / (nome + '.json')})")


if __name__ == "__main__":
    main()
