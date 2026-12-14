"""Coleta vagas novas conforme radar/config.json.

Fontes (cada uma liga e desliga no config):
- Gupy: portal público de vagas, a maior fonte de vagas CLT no Brasil.
- LinkedIn: busca pública de vagas, sem login.
- Greenhouse, Lever e Ashby: APIs públicas das empresas listadas em "empresas".
- Agregadores de vagas remotas: Himalayas, Remotive, Get on Board,
  We Work Remotely e Remote OK.

Só usa a biblioteca padrão do Python.

Uso:
    python -I coletor.py                    coleta e marca as vagas como vistas
    python -I coletor.py --sem-marcar       teste: não atualiza vistas.json e grava em dados/teste-AAAA-MM-DD.json
    python -I coletor.py --janela-linkedin 30   força a janela do LinkedIn nesta rodada, em dias
    python -I coletor.py --fontes gupy,linkedin só essas fontes (gupy, linkedin, empresas, agregadores)
    python -I coletor.py --linkedin-ids 123,456 busca essas vagas do LinkedIn (ex.: de alertas por e-mail)
    python -I coletor.py --dias-desde-ultima    só diz há quantos dias foi a última coleta

Saída: dados/novas-AAAA-MM-DD.json com as vagas que ainda não tinham aparecido,
já filtradas por cargo e local, mais "erros" (fontes que falharam), "avisos"
(uma busca que falhou, detalhe que não baixou), "dias_desde_ultima_coleta" e
"janela_linkedin_dias". Cada vaga pode trazer "historico" (repostagem de vaga já
avaliada num relatório), "outras_vagas_da_empresa", "candidatura" (já está em
candidaturas.json) e "pasta_em_vagas" (a empresa tem pasta em ../vagas/). A
triagem fina (encaixe no perfil, salário, requisitos) é feita depois, lendo esse
arquivo e perfil.md.

Rodar duas vezes no mesmo dia soma ao arquivo do dia, sem repetir vagas.
"""

import concurrent.futures as cf
import datetime as dt
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

PASTA = Path(__file__).resolve().parent
CONFIG = PASTA / "config.json"
VISTAS = PASTA / "vistas.json"
DADOS = PASTA / "dados"
DIAS_MEMORIA = 120
LIMITE_DESCRICAO = 12000  # requisitos costumam vir no fim da descrição

CFG = {}
CARGO_SIM = CARGO_NAO = LOCAL_SIM = OUTRA_REGIAO = PAIS = PRESENCIAL_EM = None
REMOTO_GENERICO = re.compile(r"^\s*(fully\s+|100%\s+)?(remote|remoto|home ?office|anywhere)\s*$", re.I)

# Sinais de vaga falsa ou golpe. São sinais, não veredito: a triagem lê o trecho
# (uma vaga séria pode dizer "nunca cobramos taxa de inscrição").
GOLPE = {
    "pede pagamento": r"taxa de (inscri[cç][aã]o|cadastro|treinamento|matr[ií]cula)|pagamento antecipado|investimento inicial|application fee|training fee|pay (a fee|for (your )?(equipment|training))",
    "compra de kit ou equipamento": r"compr(a|ar) (de |do |o |seu |um )?(kit|equipamento)|purchase (your own )?equipment",
    "contato só por mensageiro": r"(entrevista|contato|chame|fale|envie|curr[ií]culo|interview|contact|message)[^.\n]{0,30}(whats ?app|telegram)",
    "e-mail gratuito": r"[\w.+-]+@(gmail|hotmail|outlook|yahoo|bol|uol)\.com",
    "pede documento ou dados bancários": r"envi\w* (seu |sua |o |a |uma )?(c[oó]pia (do |da )?)?(cpf|rg\b|documento|dados banc|comprovante)|bank (account )?details|copy of your (passport|id)",
    "promessa de ganho fácil": r"renda extra|ganhe at[eé]|earn up to \$",
}
GOLPE_RX = {nome: re.compile(rx, re.I) for nome, rx in GOLPE.items()}


def sinais_de_golpe(texto):
    """Lista os sinais de golpe achados no texto, com um trecho de cada."""
    achados = []
    for nome, rx in GOLPE_RX.items():
        m = rx.search(texto or "")
        if m:
            trecho = " ".join((texto or "")[max(0, m.start() - 40):m.end() + 40].split())
            achados.append(f"{nome}: '{trecho}'")
    return achados


SINAIS_PADRAO = {
    "ingles": r"\benglish\b|ingl[eê]s",
    "espanhol": r"spanish|espa[nñ]ol",
    "pj": r"\bpj\b|pessoa jur[ií]dica|\bcontractor\b|independent contract",
    "clt": r"\bclt\b",
    "presencial_ou_hibrido": r"\bon-?site\b|\bin-?office\b|\bhybrid\b|h[ií]brido|presencial",
    "salario_informado": r"r\$\s?\d|\busd\b|us\$|\$\s?\d",
    "exige_eua": r"authori[sz]ed to work in the (us|united states)|\bu\.?s\.? citizen|security clearance|green card",
    "possivel_golpe": "|".join(f"(?:{rx})" for rx in GOLPE.values()),
}
SINAIS = {}

# Preenchidos em main(). JA_VISTAS evita baixar de novo o detalhe de vaga conhecida;
# AVISOS junta problemas que não derrubam a fonte (uma busca que falhou).
JA_VISTAS = set()
AVISOS = []


def conhecida(fonte, id_):
    return f"{fonte}:{id_}" in JA_VISTAS


PRESENCIAL_NA_DESCRICAO = re.compile(r"\bon-?site\b|\bin-?office\b|\bhybrid\b|h[ií]brid[oa]|presencial|\d\s*(x|vezes|dias?)\s*(por|na|/)\s*semana", re.I)


# ---------- Configuração ----------

def sem_acento(texto):
    texto = unicodedata.normalize("NFKD", texto or "")
    return texto.encode("ascii", "ignore").decode("ascii").lower()


def padrao(termos):
    """Lista de termos vira uma expressão. 're:' no começo = expressão regular (sem acento)."""
    partes = []
    for termo in termos or []:
        termo = (termo or "").strip()
        if not termo:
            continue
        if termo.startswith("re:"):
            partes.append(f"(?:{termo[3:]})")
        else:
            corpo = re.escape(sem_acento(termo)).replace(r"\ ", r"[\s\-/]+")
            partes.append(rf"(?<![a-z0-9]){corpo}(?![a-z0-9])")
    return re.compile("|".join(partes), re.I) if partes else None


def carregar_config(caminho=None):
    global CFG, CARGO_SIM, CARGO_NAO, LOCAL_SIM, OUTRA_REGIAO, PAIS, PRESENCIAL_EM, SINAIS
    caminho = Path(caminho) if caminho else CONFIG
    CFG = json.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else {}
    cargos = CFG.get("cargos") or {}
    local = CFG.get("local") or {}
    CARGO_SIM = padrao(cargos.get("incluir"))
    CARGO_NAO = padrao(cargos.get("excluir"))
    LOCAL_SIM = padrao(local.get("aceitos"))
    OUTRA_REGIAO = padrao(local.get("recusados"))
    PAIS = padrao(local.get("pais") or ["brasil", "brazil"])
    PRESENCIAL_EM = padrao(local.get("presencial_em"))
    SINAIS = {nome: re.compile(rx, re.I) for nome, rx in {**SINAIS_PADRAO, **(CFG.get("sinais_extras") or {})}.items()}
    for termo in termos_com_controle(CFG):
        print(f"AVISO config.json: o termo {termo!r} tem caractere invisível. Em JSON, \\b se escreve com duas barras.",
              file=sys.stderr)
    return CFG


def termos_com_controle(valor):
    """Strings do config com caractere de controle (ex.: \\b escrito com uma barra só vira retrocesso)."""
    if isinstance(valor, str):
        return [valor] if any(ord(c) < 32 for c in valor) else []
    if isinstance(valor, dict):
        return [t for v in valor.values() for t in termos_com_controle(v)]
    if isinstance(valor, list):
        return [t for v in valor for t in termos_com_controle(v)]
    return []


# ---------- Utilidades ----------

def baixar(url):
    pedido = urllib.request.Request(url, headers={"User-Agent": "radar-vagas/1.0 (uso pessoal)",
                                                  "Accept": "application/json"})
    with urllib.request.urlopen(pedido, timeout=25) as resposta:
        return json.load(resposta)


def baixar_texto(url, tentativas=3):
    """Baixa com pausa entre pedidos e nova tentativa se o site pedir calma (HTTP 429)."""
    for tentativa in range(tentativas):
        time.sleep(2)
        try:
            pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(pedido, timeout=25) as resposta:
                return resposta.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as erro:
            if erro.code != 429 or tentativa == tentativas - 1:
                raise
            time.sleep(30 * (tentativa + 1))


def texto_puro(conteudo):
    conteudo = html.unescape(conteudo or "")
    conteudo = re.sub(r"<(br|/p|/li|/h\d)[^>]*>", "\n", conteudo, flags=re.I)
    conteudo = re.sub(r"<[^>]+>", " ", conteudo)
    conteudo = re.sub(r"[ \t\xa0]+", " ", conteudo)
    return re.sub(r"\n\s*\n+", "\n", conteudo).strip()[:LIMITE_DESCRICAO]


def cargo_aceito(cargo):
    titulo = sem_acento(html.unescape(cargo or ""))
    titulo = re.sub(r"\((?:a|o|as|os|e|es)\)|/(?:a|as)\b", "", titulo)  # "medico(a) auditor(a)" -> "medico auditor"
    if not CARGO_SIM or not CARGO_SIM.search(titulo):
        return False
    return not (CARGO_NAO and CARGO_NAO.search(titulo))


def local_aceito(local, todas=False, cargo=""):
    """Devolve (aceita, observacao) para um texto de local livre (ATS e agregadores)."""
    if todas:
        return True, "fonte marcada para aceitar todos os locais"
    texto, titulo = sem_acento(local).strip(), sem_acento(cargo)
    if LOCAL_SIM and LOCAL_SIM.search(texto):
        return True, ""
    if OUTRA_REGIAO and OUTRA_REGIAO.search(texto):
        return False, ""
    if not texto or REMOTO_GENERICO.match(texto):
        # Local genérico: o cargo decide ("Sales Engineer - EMEA" fica de fora).
        if OUTRA_REGIAO and OUTRA_REGIAO.search(titulo) and not (LOCAL_SIM and LOCAL_SIM.search(titulo)):
            return False, ""
        return True, "remoto sem região informada: conferir na descrição" if texto else "local não informado: conferir"
    return False, ""


def sinais(descricao):
    anos = [int(n) for n in re.findall(r"(\d{1,2})\+?\s*(?:-\s*\d+\s*)?(?:years|anos)", descricao or "", re.I)
            if int(n) < 20]
    sem = sem_acento(descricao)
    achados = [nome for nome, rx in SINAIS.items() if rx.search(descricao or "") or rx.search(sem)]
    if anos:
        achados.append(f"anos_experiencia:{max(anos)}")
    return achados


def vaga(fonte, id_, empresa, grupo, cargo, local, url, publicada, salario, descricao, obs):
    return {
        "chave": f"{fonte}:{id_}",
        "fonte": fonte,
        "empresa": (empresa or "?").strip(),
        "grupo": grupo,
        "cargo": (cargo or "").strip(),
        "local": (local or "").strip(),
        "url": url,
        "publicada": publicada,
        "salario": salario or "",
        "observacao": obs,
        "sinais": sinais(descricao),
        "descricao": descricao,
    }


def data_iso(valor):
    """Aceita ISO, epoch em segundos ou em milissegundos."""
    if not valor:
        return ""
    if isinstance(valor, (int, float)) or str(valor).isdigit():
        n = int(valor)
        return dt.datetime.fromtimestamp(n / 1000 if n > 10**11 else n).date().isoformat()
    return str(valor)[:10]


# ---------- Gupy ----------

GUPY_URLS = [  # portal público, sem documentação oficial: o primeiro que responder vale
    "https://portal.gupy.io/api/job-search/jobs?{q}",
    "https://employability-portal.gupy.io/api/v1/jobs?{q}",
]
GUPY_PAGINAS = 3  # até 300 vagas por termo


def gupy_pagina(termo, offset):
    erro = None
    for modelo_url in GUPY_URLS:
        params = {"jobName": termo, "limit": 100, "offset": offset}
        try:
            return baixar(modelo_url.format(q=urllib.parse.urlencode(params)))
        except Exception as e:  # tenta o endereço seguinte
            erro = e
    raise RuntimeError(f"Gupy fora do ar ou mudou de endereço ({erro})")


def gupy(termo):
    cfg = CFG.get("gupy") or {}
    janela = int(cfg.get("janela_dias") or 15)
    limite_data = (dt.date.today() - dt.timedelta(days=janela)).isoformat()
    aceita_remoto = (CFG.get("local") or {}).get("aceita_remoto", True)
    lista = []
    for pagina in range(GUPY_PAGINAS):
        dados = gupy_pagina(termo, pagina * 100)
        bloco = (dados.get("data") if isinstance(dados, dict) else dados) or []
        lista += bloco
        if len(bloco) < 100:
            break
    saida = []
    for j in lista:
        cargo = j.get("name") or j.get("title") or ""
        if not cargo_aceito(cargo):
            continue
        publicada = data_iso(j.get("publishedDate") or j.get("published_date"))
        if publicada and publicada < limite_data:
            continue
        modelo = (j.get("workplaceType") or ("remote" if j.get("isRemoteWork") else "")).lower()
        cidade, estado = j.get("city") or "", j.get("state") or ""
        if modelo == "remote":
            if not aceita_remoto:
                continue
        elif PRESENCIAL_EM and not PRESENCIAL_EM.search(sem_acento(cidade or estado)):  # cidade: "sao paulo" não aceita o estado inteiro
            continue
        rotulo = {"remote": "remoto", "hybrid": "híbrido", "on-site": "presencial"}.get(modelo, modelo or "modelo não informado")
        local = ", ".join(filter(None, [cidade, estado])) or "Brasil"
        empresa = j.get("careerPageName") or j.get("companyName") or "?"
        tipo = j.get("type") or ""
        saida.append(vaga("gupy", j.get("id"), empresa, "gupy", cargo, f"{local} ({rotulo})",
                          j.get("jobUrl") or j.get("careerPageUrl"), publicada, "",
                          texto_puro(j.get("description")), f"fonte: Gupy {tipo}".strip()))
    return saida


# ---------- LinkedIn (busca pública, sem login) ----------

# Janela da busca do LinkedIn. O coletor calcula sozinho: dias desde a última coleta
# mais 1 de sobreposição (no mínimo o janela_dias do config, no máximo 14), para não
# perder vagas quando o radar pula um dia (computador desligado, feriado). Para uma
# rodada "do zero", crie dados/proxima_janela_linkedin com o número de dias (ex.: 30):
# o coletor usa uma vez e apaga o arquivo. --janela-linkedin N força na hora.
JANELA_LINKEDIN_DIAS = 2
JANELA_MAXIMA_AUTOMATICA = 14
PAGINAS_LINKEDIN = 4  # até 40 vagas por termo e modo no dia a dia
PAGINAS_LINKEDIN_JANELA_LARGA = 8  # quando a janela passa de 3 dias
AVISO_JANELA = DADOS / "proxima_janela_linkedin"


def dias_desde_ultima_coleta(hoje):
    """Dias desde a última coleta gravada em dados/ (None se for a primeira)."""
    datas = sorted(p.stem[len("novas-"):] for p in DADOS.glob("novas-????-??-??.json") if p.stem[len("novas-"):] < hoje)
    if not datas:
        return None
    return (dt.date.fromisoformat(hoje) - dt.date.fromisoformat(datas[-1])).days


def paginas_linkedin(modo):
    """Um modo pode fixar o número de páginas com "paginas" no config."""
    if modo.get("paginas"):
        return int(modo["paginas"])
    return PAGINAS_LINKEDIN if JANELA_LINKEDIN_DIAS <= 3 else PAGINAS_LINKEDIN_JANELA_LARGA


def linkedin(termo, modo, baixadas=None):
    """Busca pública do LinkedIn (sem login). Só baixa o detalhe das vagas ainda não vistas."""
    baixadas = baixadas if baixadas is not None else set()
    filtros = {"keywords": termo, "location": modo.get("location", "Brazil"),
               "f_TPR": f"r{JANELA_LINKEDIN_DIAS * 86400}"}
    for chave in ("f_WT", "distance", "geoId"):
        if modo.get(chave):
            filtros[chave] = modo[chave]
    obs = f"fonte: LinkedIn, {modo.get('nome', modo.get('location', ''))}"
    remoto = set(str(modo.get("f_WT", "")).replace(" ", "").split(",")) == {"2"}
    cartoes = []
    for n in range(paginas_linkedin(modo)):
        try:
            pagina = baixar_texto("https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?"
                                  + urllib.parse.urlencode({**filtros, "start": n * 10}))
        except urllib.error.HTTPError as erro:
            if n and erro.code == 400:  # passou do fim dos resultados
                break
            raise
        novos = pagina.split("<li>")[1:]
        cartoes += novos
        if len(novos) < 10:
            break
    saida, fora_da_regiao = [], 0
    for cartao in cartoes:
        id_ = re.search(r"jobPosting:(\d+)", cartao)
        cargo = re.search(r'base-search-card__title">\s*(.*?)\s*</h3>', cartao, re.S)
        empresa = re.search(r'base-search-card__subtitle">.*?>\s*(.*?)\s*</a>', cartao, re.S)
        local = re.search(r'job-search-card__location">\s*(.*?)\s*</span>', cartao, re.S)
        data = re.search(r'datetime="([\d-]+)"', cartao)
        if not (id_ and cargo) or not cargo_aceito(html.unescape(cargo.group(1))):
            continue
        cidade = sem_acento(html.unescape(local.group(1))) if local else ""
        na_regiao = not PRESENCIAL_EM or bool(PRESENCIAL_EM.search(cidade))
        # O LinkedIn ignora raio e local com frequência: presencial e híbrido só na região da pessoa.
        if not remoto and not na_regiao:
            fora_da_regiao += 1
            continue
        if conhecida("linkedin", id_.group(1)) or id_.group(1) in baixadas:
            continue
        baixadas.add(id_.group(1))
        try:
            detalhe = baixar_texto(f"https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{id_.group(1)}")
        except Exception as erro:  # sem o detalhe a vaga não entra (nem é marcada): volta na próxima coleta
            AVISOS.append(f"LinkedIn, vaga {id_.group(1)}: detalhe não baixou ({erro})")
            continue
        corpo = re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>', detalhe, re.S)
        # O filtro "remoto" do LinkedIn também deixa passar vaga presencial: confere na descrição.
        if remoto and not na_regiao and PRESENCIAL_NA_DESCRICAO.search(texto_puro(corpo.group(1) if corpo else "")):
            fora_da_regiao += 1
            continue
        saida.append(vaga("linkedin", id_.group(1), html.unescape(empresa.group(1)) if empresa else "?", "linkedin",
                          html.unescape(cargo.group(1)), html.unescape(local.group(1)) if local else modo.get("location", ""),
                          f"https://www.linkedin.com/jobs/view/{id_.group(1)}", data.group(1) if data else "", "",
                          texto_puro(corpo.group(1) if corpo else ""), obs))
    if fora_da_regiao and not saida:
        # Sinal típico de que o LinkedIn ignorou o local da busca e trouxe o país inteiro.
        raise RuntimeError(f"{fora_da_regiao} vaga(s) de '{termo}' vieram de fora da região e foram descartadas. "
                           f"O LinkedIn pode ter ignorado o local '{modo.get('location')}': tente só o nome da cidade "
                           "(ex.: 'Cajamar') ou confira presencial_em")
    return saida


def linkedin_todas(_):
    """Roda as buscas do LinkedIn uma de cada vez, para não ser bloqueado.

    Uma busca que falha vira aviso e as outras continuam; só é erro se todas falharem.
    """
    cfg = CFG.get("linkedin") or {}
    modos = cfg.get("modos") or [{"nome": "Brasil", "location": "Brazil"}]
    termos = cfg.get("termos") or []
    saida, baixadas, falhas = [], set(), []
    for modo in modos:
        for termo in termos:
            try:
                saida.extend(linkedin(termo, modo, baixadas))
            except Exception as erro:
                falhas.append(f"LinkedIn, busca '{termo}' ({modo.get('nome', modo.get('location', ''))}): {erro}")
    if falhas and len(falhas) == len(modos) * len(termos):
        raise RuntimeError(f"todas as {len(falhas)} buscas falharam; primeira: {falhas[0]}")
    AVISOS.extend(falhas)
    return saida


def linkedin_por_ids(ids):
    """Vagas do LinkedIn a partir de IDs (ex.: alertas por e-mail). Não passa pelos filtros: a triagem decide."""
    saida = []
    for id_ in ids:
        pagina = baixar_texto(f"https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{id_}")

        def campo(classe):
            m = re.search(classe + r'[^>]*>\s*(.*?)\s*</', pagina, re.S)
            return html.unescape(m.group(1)).strip() if m else ""

        cargo = campo("top-card-layout__title")
        if not cargo:
            continue
        corpo = re.search(r'show-more-less-html__markup[^>]*>(.*?)</div>', pagina, re.S)
        saida.append(vaga("linkedin", id_, campo("topcard__org-name-link") or "?", "linkedin", cargo,
                          campo("topcard__flavor--bullet") or "Brasil", f"https://www.linkedin.com/jobs/view/{id_}",
                          campo("posted-time-ago__text"), "", texto_puro(corpo.group(1) if corpo else ""),
                          "fonte: alerta do LinkedIn por e-mail"))
    return saida


# ---------- Greenhouse, Lever e Ashby (empresas do config) ----------

def greenhouse(emp):
    dados = baixar(f"https://boards-api.greenhouse.io/v1/boards/{emp['token']}/jobs?content=true")
    saida = []
    for j in dados.get("jobs", []):
        if not cargo_aceito(j.get("title")):
            continue
        local = (j.get("location") or {}).get("name", "")
        ok, obs = local_aceito(local, emp.get("aceitar_todos_locais"), j.get("title"))
        if not ok:
            continue
        saida.append(vaga("greenhouse", j["id"], emp["nome"], emp.get("grupo", ""), j["title"], local,
                          j.get("absolute_url"), (j.get("updated_at") or "")[:10], "",
                          texto_puro(j.get("content")), obs))
    return saida


def lever(emp):
    dados = baixar(f"https://api.lever.co/v0/postings/{emp['token']}?mode=json")
    saida = []
    for j in dados:
        if not cargo_aceito(j.get("text")):
            continue
        cat = j.get("categories") or {}
        so_local = " / ".join(filter(None, [cat.get("location"), ", ".join(cat.get("allLocations") or []), j.get("country")]))
        local = " / ".join(filter(None, [so_local, j.get("workplaceType")]))
        ok, obs = local_aceito(so_local, emp.get("aceitar_todos_locais"), j.get("text"))
        if not ok:
            continue
        listas = "\n".join(f"{l.get('text')}:\n{texto_puro(l.get('content'))}" for l in j.get("lists") or [])
        descricao = texto_puro("\n".join(filter(None, [j.get("descriptionPlain"), listas, j.get("additionalPlain")])))
        faixa = j.get("salaryRange") or {}
        salario = f"{faixa.get('min')}-{faixa.get('max')} {faixa.get('currency')} {faixa.get('interval')}" if faixa else ""
        saida.append(vaga("lever", j["id"], emp["nome"], emp.get("grupo", ""), j["text"], local,
                          j.get("hostedUrl"), data_iso(j.get("createdAt")), salario, descricao, obs))
    return saida


def ashby(emp):
    token = urllib.parse.quote(emp["token"])
    dados = baixar(f"https://api.ashbyhq.com/posting-api/job-board/{token}?includeCompensation=true")
    saida = []
    for j in dados.get("jobs", []):
        if not cargo_aceito(j.get("title")):
            continue
        locais = [j.get("location") or ""] + [s.get("location", "") for s in j.get("secondaryLocations") or []]
        pais = ((j.get("address") or {}).get("postalAddress") or {}).get("addressCountry") or ""
        local = " / ".join(filter(None, locais + [pais, j.get("workplaceType") or ""]))
        ok, obs = local_aceito(" ".join(locais + [pais]), emp.get("aceitar_todos_locais"), j.get("title"))
        if not ok:
            continue
        salario = ((j.get("compensation") or {}).get("compensationTierSummary")) or ""
        saida.append(vaga("ashby", j["id"], emp["nome"], emp.get("grupo", ""), j["title"], local,
                          j.get("jobUrl"), (j.get("publishedAt") or "")[:10], salario,
                          texto_puro(j.get("descriptionPlain") or j.get("descriptionHtml")), obs))
    return saida


ATS = {"greenhouse": greenhouse, "lever": lever, "ashby": ashby}


# ---------- Agregadores de vagas remotas ----------

def himalayas(termo):
    pais = (CFG.get("agregadores") or {}).get("pais_himalayas", "Brazil")
    dados = baixar(f"https://himalayas.app/jobs/api/search?{urllib.parse.urlencode({'q': termo, 'country': pais})}")
    saida = []
    for j in dados.get("jobs", []):
        if not cargo_aceito(j.get("title")):
            continue
        restricoes = j.get("locationRestrictions") or []
        if restricoes and not any(LOCAL_SIM and LOCAL_SIM.search(sem_acento(r)) for r in restricoes):
            continue
        salario = ""
        if j.get("minSalary") or j.get("maxSalary"):
            salario = f"{j.get('minSalary')}-{j.get('maxSalary')} {j.get('currency')} {j.get('salaryPeriod') or ''}".strip()
        saida.append(vaga("himalayas", j.get("guid"), j.get("companyName"), "agregador", j["title"],
                          ", ".join(restricoes) or "Remoto (qualquer país)", j.get("applicationLink") or j.get("guid"),
                          data_iso(j.get("pubDate")), salario, texto_puro(j.get("description")), "fonte: Himalayas"))
    return saida


def remotive(termo):
    dados = baixar(f"https://remotive.com/api/remote-jobs?{urllib.parse.urlencode({'search': termo})}")
    saida = []
    for j in dados.get("jobs", []):
        if not cargo_aceito(j.get("title")):
            continue
        local = j.get("candidate_required_location") or ""
        ok, obs = local_aceito(local, cargo=j.get("title"))
        if not ok:
            continue
        saida.append(vaga("remotive", j.get("id"), j.get("company_name"), "agregador", j["title"], local,
                          j.get("url"), (j.get("publication_date") or "")[:10], j.get("salary"),
                          texto_puro(j.get("description")), "fonte: Remotive " + obs))
    return saida


def getonboard(termo):
    dados = baixar(f"https://www.getonbrd.com/api/v0/search/jobs?{urllib.parse.urlencode({'query': termo, 'per_page': 50})}")
    saida = []
    for j in dados.get("data", []):
        a = j.get("attributes") or {}
        if not cargo_aceito(a.get("title")) or not a.get("remote"):
            continue
        paises = a.get("countries") or []
        if paises and not any((LOCAL_SIM and LOCAL_SIM.search(sem_acento(p))) or REMOTO_GENERICO.match(p) for p in paises):
            continue
        salario = f"{a.get('min_salary')}-{a.get('max_salary')} USD/mês" if (a.get("min_salary") or a.get("max_salary")) else ""
        partes = [a.get("functions"), a.get("description"), a.get("desirable"), a.get("benefits")]
        empresa = j["id"].rsplit("-", 2)[-2] if j["id"].count("-") >= 2 else "?"
        saida.append(vaga("getonboard", j["id"], empresa, "agregador", a["title"], ", ".join(paises) or "Remoto",
                          (j.get("links") or {}).get("public_url"), data_iso(a.get("published_at")), salario,
                          texto_puro("\n".join(filter(None, partes))),
                          "fonte: Get on Board (nome da empresa deduzido do link, conferir)"))
    return saida


def weworkremotely(_):
    import xml.etree.ElementTree as ET
    raiz = ET.fromstring(baixar_texto("https://weworkremotely.com/remote-jobs.rss").encode("utf-8"))
    saida = []
    for item in raiz.iter("item"):
        empresa, _, cargo = (item.findtext("title") or "").partition(": ")
        regiao = " ".join(filter(None, [item.findtext("region"), item.findtext("country")]))
        if not cargo_aceito(cargo) or not local_aceito(regiao, cargo=cargo)[0]:
            continue
        publicada = item.findtext("pubDate") or ""
        try:
            publicada = dt.datetime.strptime(publicada[:16], "%a, %d %b %Y").date().isoformat()
        except ValueError:
            pass
        saida.append(vaga("weworkremotely", item.findtext("guid") or item.findtext("link"), empresa, "agregador",
                          cargo, regiao, item.findtext("link"), publicada, "",
                          texto_puro(item.findtext("description")), "fonte: We Work Remotely"))
    return saida


def remoteok(_):
    dados = baixar("https://remoteok.com/api")
    saida = []
    for j in dados[1:]:
        if not cargo_aceito(j.get("position")):
            continue
        ok, obs = local_aceito(j.get("location") or "", cargo=j.get("position"))
        if not ok:
            continue
        salario = f"{j.get('salary_min')}-{j.get('salary_max')} USD/ano" if (j.get("salary_min") or j.get("salary_max")) else ""
        saida.append(vaga("remoteok", j.get("id"), j.get("company"), "agregador", j["position"],
                          j.get("location") or "Remoto", j.get("url"), (j.get("date") or "")[:10], salario,
                          texto_puro(j.get("description")), "fonte: Remote OK " + obs))
    return saida


AGREGADORES_POR_TERMO = {"himalayas": himalayas, "remotive": remotive, "getonboard": getonboard}
AGREGADORES_GERAIS = {"weworkremotely": weworkremotely, "remoteok": remoteok}
FONTES_AGREGADAS = ("gupy", "linkedin", "himalayas", "remotive", "getonboard", "weworkremotely", "remoteok")


# ---------- Principal ----------

def montar_tarefas(fontes_pedidas=None):
    def quer(nome):
        return not fontes_pedidas or nome in fontes_pedidas

    tarefas = []
    gp = CFG.get("gupy") or {}
    if gp.get("ativo") and quer("gupy"):
        tarefas += [(f"Gupy: {t}", gupy, t) for t in gp.get("termos") or []]
    li = CFG.get("linkedin") or {}
    if li.get("ativo") and quer("linkedin"):
        tarefas.append(("LinkedIn", linkedin_todas, None))
    if quer("empresas"):
        tarefas += [(f"{e['nome']} ({e['ats']})", ATS[e["ats"]], e) for e in CFG.get("empresas") or []
                    if e.get("ats") in ATS and e.get("token")]
    ag = CFG.get("agregadores") or {}
    if quer("agregadores"):
        for nome, func in AGREGADORES_POR_TERMO.items():
            if ag.get(nome):
                tarefas += [(f"{nome}: {t}", func, t) for t in ag.get("termos") or []]
        for nome, func in AGREGADORES_GERAIS.items():
            if ag.get(nome):
                tarefas.append((nome, func, None))
    return tarefas


def normalizar(texto):
    return re.sub(r"[^a-z0-9]+", " ", sem_acento(texto)).strip()


def argumento(nome):
    return sys.argv[sys.argv.index(nome) + 1] if nome in sys.argv and sys.argv.index(nome) + 1 < len(sys.argv) else None


# Ordem de preferência quando a mesma vaga chega por duas fontes no mesmo dia: fica
# a do site da empresa, depois a da Gupy (página da própria empresa), depois a do
# LinkedIn, depois a dos agregadores. A cópia é marcada como vista.
def prioridade(fonte):
    if fonte not in FONTES_AGREGADAS:
        return 0
    return {"gupy": 1, "linkedin": 2}.get(fonte, 3)


# ---------- Histórico: o que o radar já avaliou e o que a pessoa já preparou ----------

def nome_simples(texto):
    """Mesma normalização de proxima_vaga.py: sem parênteses, sem acentos, minúsculas."""
    return normalizar(re.sub(r"\(.*?\)", " ", texto or ""))


def carregar_historico():
    avaliacoes = {}
    for arquivo in sorted((PASTA / "relatorios").glob("????-??-??.json")):
        try:
            dados = json.loads(arquivo.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for v in dados.get("vagas", []):
            avaliacoes.setdefault(nome_simples(v.get("empresa")), []).append({
                "data": dados.get("data") or arquivo.stem,
                "cargo": v.get("cargo"),
                "grupo": v.get("grupo"),
                "pontuacao": (v.get("notas") or {}).get("pontuacao"),
                "motivo": (v.get("motivo_descarte") or v.get("atencao") or "")[:220],
                "link": (v.get("verificacao") or {}).get("link_direto") or v.get("link") or "",
            })
    registro = PASTA / "candidaturas.json"
    try:
        candidaturas = json.loads(registro.read_text(encoding="utf-8")) if registro.exists() else []
    except ValueError:
        candidaturas = []
    pastas = []
    pasta_vagas = PASTA.parent / "vagas"
    if pasta_vagas.exists():
        for p in pasta_vagas.iterdir():
            m = re.match(r"\d{4}-\d{2}-(.+)", p.name)
            if p.is_dir() and m:
                pastas.append((p.name, nome_simples(m.group(1).replace("-", " "))))
    return avaliacoes, candidaturas, pastas


def carregar_cadastro():
    """Empresas já checadas (empresas.json, mantido por empresas.py), pelo nome simplificado."""
    arquivo = PASTA / "empresas.json"
    try:
        dados = json.loads(arquivo.read_text(encoding="utf-8")) if arquivo.exists() else {}
    except ValueError:
        return {}
    lista = dados.get("empresas", []) if isinstance(dados, dict) else dados
    return {nome_simples(e.get("nome")): e for e in lista if isinstance(e, dict) and e.get("nome")}


def anotar_cadastro(v, cadastro):
    """Traz para a vaga o que o cadastro já sabe da empresa (checagem vale 90 dias)."""
    e = cadastro.get(nome_simples(v["empresa"]))
    if e:
        v["empresa_cadastro"] = {k: e[k] for k in ("legitimidade", "reputacao", "aceita_brasil", "checado_em", "evidencia")
                                 if e.get(k)}


def anotar_historico(v, historico):
    """Marca repostagens e vagas já trabalhadas, para a triagem não refazer nem recomendar de novo."""
    avaliacoes, candidaturas, pastas = historico
    empresa, cargo = nome_simples(v["empresa"]), nome_simples(v["cargo"])
    da_empresa = avaliacoes.get(empresa, [])

    def mesmo_cargo(outro):
        outro = nome_simples(outro)
        return bool(cargo and outro) and (cargo == outro or cargo in outro or outro in cargo)

    mesmas = [a for a in da_empresa if mesmo_cargo(a["cargo"])]
    if mesmas:
        v["historico"] = mesmas[-3:]
    outras = [a for a in da_empresa if not mesmo_cargo(a["cargo"])]
    if outras:
        v["outras_vagas_da_empresa"] = [{k: a[k] for k in ("data", "cargo", "grupo", "pontuacao")} for a in outras[-3:]]
    for c in candidaturas:
        chave_empresa, _, chave_cargo = (c.get("chave") or "").partition("|")
        if chave_empresa == empresa and mesmo_cargo(chave_cargo):
            v["candidatura"] = {k: c.get(k) for k in ("status", "data", "obs", "link")}
    # A pasta se chama AAAA-MM-empresa-cargo: basta o nome da empresa abrir o resto.
    achadas = [nome for nome, resto in pastas if empresa and (resto == empresa or resto.startswith(empresa + " "))]
    if achadas:
        v["pasta_em_vagas"] = achadas


FLAGS = {"--sem-marcar": 0, "--dias-desde-ultima": 0, "--linkedin-ids": 1, "--janela-linkedin": 1, "--fontes": 1}


def conferir_argumentos():
    """Para antes de coletar se vier --help ou flag desconhecida (senão a coleta roda e marca vistas)."""
    args, i = sys.argv[1:], 0
    while i < len(args):
        if args[i] not in FLAGS:
            sys.exit(f"Opções: {', '.join(FLAGS)}" + ("" if args[i] in ("-h", "--help") else f" (recebi '{args[i]}')"))
        i += 1 + FLAGS[args[i]]
        if i > len(args):
            sys.exit(f"{args[i - 2]} precisa de um valor")


def main():
    global JANELA_LINKEDIN_DIAS
    sys.stdout.reconfigure(encoding="utf-8")
    conferir_argumentos()
    hoje = dt.date.today().isoformat()
    if "--dias-desde-ultima" in sys.argv:
        # Só informa há quantos dias foi a última coleta (0 se for a primeira), sem coletar nada.
        print(dias_desde_ultima_coleta(hoje) or 0)
        return
    carregar_config()
    if not CFG.get("configurado"):
        sys.exit("O radar ainda não foi configurado. Rode a etapa 4 (/radar) para preencher config.json.")
    marcar = "--sem-marcar" not in sys.argv
    vistas = json.loads(VISTAS.read_text(encoding="utf-8")) if VISTAS.exists() else {}
    JA_VISTAS.update(vistas)

    ids = []
    so_ids = bool(argumento("--linkedin-ids"))
    base = int((CFG.get("linkedin") or {}).get("janela_dias") or 2)
    JANELA_LINKEDIN_DIAS = base
    dias_sem_coleta = dias_desde_ultima_coleta(hoje)
    if so_ids:
        pass
    elif argumento("--janela-linkedin"):
        JANELA_LINKEDIN_DIAS = int(argumento("--janela-linkedin"))
    elif AVISO_JANELA.exists() and marcar:
        JANELA_LINKEDIN_DIAS = int(AVISO_JANELA.read_text().strip() or base)
        AVISO_JANELA.unlink()
        print(f"Janela do LinkedIn ampliada para {JANELA_LINKEDIN_DIAS} dias nesta rodada (aviso de uso único).")
    elif dias_sem_coleta:
        JANELA_LINKEDIN_DIAS = min(max(base, dias_sem_coleta + 1), max(base, JANELA_MAXIMA_AUTOMATICA))
        if dias_sem_coleta > 1:
            print(f"Última coleta há {dias_sem_coleta} dias: janela do LinkedIn em {JANELA_LINKEDIN_DIAS} dias.")

    if so_ids:
        ids = [i for i in re.split(r"[,\s]+", argumento("--linkedin-ids")) if i.isdigit()]
        tarefas = [("Alertas do LinkedIn por e-mail", linkedin_por_ids, ids)]
    else:
        pedidas = set((argumento("--fontes") or "").split(",")) - {""}
        tarefas = montar_tarefas(pedidas)
    if not tarefas:
        sys.exit("Nenhuma fonte ativa em config.json.")

    encontradas, erros = [], []
    with cf.ThreadPoolExecutor(8) as executor:
        futuros = {executor.submit(func, arg): nome for nome, func, arg in tarefas}
        for futuro in cf.as_completed(futuros):
            try:
                encontradas.extend(futuro.result())
            except Exception as erro:  # uma fonte fora do ar não derruba as outras
                erros.append(f"{futuros[futuro]}: {erro}")

    # Fonte preferida primeiro (ver prioridade), para vencer a cópia da mesma vaga.
    encontradas.sort(key=lambda v: prioridade(v["fonte"]))
    novas, vistas_hoje, melhor_fonte = [], set(), {}
    for v in encontradas:
        chave_ct = f"ct:{normalizar(v['empresa'])}|{normalizar(v['cargo'])}|{normalizar(v['local'])[:40]}"
        if v["chave"] in vistas or chave_ct in vistas or chave_ct in vistas_hoje:
            continue
        # A mesma vaga chega pelo site da empresa e pelo LinkedIn ou agregador, com o
        # local escrito de outro jeito: fica só a da fonte preferida.
        empresa_cargo = f"{nome_simples(v['empresa'])}|{nome_simples(v['cargo'])}"
        if melhor_fonte.get(empresa_cargo, 99) < prioridade(v["fonte"]):
            if marcar:
                vistas[v["chave"]] = hoje
                vistas[chave_ct] = hoje
            continue
        melhor_fonte.setdefault(empresa_cargo, prioridade(v["fonte"]))
        vistas_hoje.add(chave_ct)
        novas.append(v)
        if marcar:
            vistas[v["chave"]] = hoje
            vistas[chave_ct] = hoje

    historico = carregar_historico()
    cadastro = carregar_cadastro()
    for v in novas:
        anotar_historico(v, historico)
        anotar_cadastro(v, cadastro)

    limite = (dt.date.today() - dt.timedelta(days=DIAS_MEMORIA)).isoformat()
    vistas = {k: d for k, d in vistas.items() if d >= limite}

    DADOS.mkdir(exist_ok=True)
    arquivo = DADOS / (f"novas-{hoje}.json" if marcar else f"teste-{hoje}.json")
    avisos = list(AVISOS)
    saida = {"data": hoje, "dias_desde_ultima_coleta": dias_sem_coleta, "janela_linkedin_dias": JANELA_LINKEDIN_DIAS}
    desta_rodada = len(novas)
    if arquivo.exists():
        # Segunda rodada no mesmo dia (alertas por e-mail, nova coleta ou novo teste): soma ao que já foi gravado.
        anterior = json.loads(arquivo.read_text(encoding="utf-8"))
        chaves = {v.get("chave") for v in novas}
        novas = [v for v in anterior.get("vagas", []) if v.get("chave") not in chaves] + novas
        erros = anterior.get("erros", []) + erros
        avisos = anterior.get("avisos", []) + avisos
        if so_ids:
            saida.update({k: anterior[k] for k in ("dias_desde_ultima_coleta", "janela_linkedin_dias") if k in anterior})
    saida.update({"erros": sorted(set(erros)), "avisos": sorted(set(avisos)), "vagas": novas})
    arquivo.write_text(json.dumps(saida, ensure_ascii=False, indent=2), encoding="utf-8")
    if marcar:
        temp = VISTAS.with_suffix(".tmp")
        temp.write_text(json.dumps(vistas, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8")
        os.replace(temp, VISTAS)

    print(f"{len(encontradas)} vagas passaram nos filtros, {desta_rodada} novas nesta rodada, "
          f"{len(novas)} no arquivo do dia: {arquivo}")
    por_fonte = {}
    for v in novas:
        por_fonte[v["fonte"]] = por_fonte.get(v["fonte"], 0) + 1
    print("  por fonte: " + (", ".join(f"{f} {n}" for f, n in sorted(por_fonte.items())) or "nenhuma"))
    ja = [v for v in novas if v.get("historico") or v.get("candidatura") or v.get("pasta_em_vagas")]
    if ja:
        print(f"  {len(ja)} com histórico (repostagem, candidatura já registrada ou empresa com pasta em vagas/): ver os campos no arquivo")
    if so_ids:
        print(f"  alertas: {len(ids)} IDs recebidos, {len(ids) - len(encontradas)} já vistos ou sem página")
    else:
        print(f"  dias desde a última coleta: {dias_sem_coleta if dias_sem_coleta is not None else 'primeira coleta'}"
              f" | janela do LinkedIn: {JANELA_LINKEDIN_DIAS} dias")
    for e in sorted(set(erros)):
        print(f"  fonte com erro: {e}")
    for a in sorted(set(avisos)):
        print(f"  aviso: {a}")


if __name__ == "__main__":
    main()
