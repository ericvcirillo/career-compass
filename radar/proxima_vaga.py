"""Escolhe a próxima vaga para a pessoa se candidatar.

Junta todas as vagas recomendadas nos relatórios do radar (Top 3, Valem a pena e
Avaliar), tira as que já estão em `candidaturas.json` (já preparadas, enviadas,
puladas ou fechadas) e as de empresas com pasta em `../vagas/`, ordena pelo grupo
e pela pontuação e confere se a melhor ainda está aberta.

Uso:
    python -I proxima_vaga.py                 # a melhor vaga disponível + 4 alternativas
    python -I proxima_vaga.py --todas         # lista todas as disponíveis
    python -I proxima_vaga.py --sem-conferir  # não consulta os sites (mais rápido)
    python -I proxima_vaga.py --json          # saída em JSON
    python -I proxima_vaga.py --marcar "<link ou empresa>" --status preparada --obs "CV e respostas prontos"

Status do registro (todos tiram a vaga da fila):
    preparada    a candidatura foi montada (currículo, respostas do formulário)
    enviada      a pessoa enviou a candidatura
    pulada       a pessoa não quis se candidatar
    fechada      a vaga não está mais aberta
    em-processo  virou processo seletivo (também é pego pela pasta em vagas/)
    reprovada    a empresa recusou; diga em --obs a etapa em que parou (triagem,
                 RH, gestor, técnica, final) e o motivo, se souber
"""

import argparse
import base64
import datetime as dt
import json
import os
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # funciona com python -I
from coletor import baixar, baixar_texto  # noqa: E402
from verificar import pela_url, slug_variantes, tentar, ashby_vagas  # noqa: E402

PASTA = Path(__file__).resolve().parent
RELATORIOS = PASTA / "relatorios"
REGISTRO = PASTA / "candidaturas.json"
VAGAS = PASTA.parent / "vagas"
ORDEM_GRUPO = {"top3": 0, "vale": 1, "avaliar": 2}
NOME_GRUPO = {"top3": "Top 3", "vale": "Vale a pena", "avaliar": "Avaliar"}
STATUS = ["preparada", "enviada", "pulada", "fechada", "em-processo", "reprovada"]


def normalizar(texto):
    """Sem parênteses, sem acentos, minúsculas (igual ao nome_simples do coletor)."""
    texto = re.sub(r"\(.*?\)", " ", texto or "")
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z0-9]+", " ", texto).strip()


def chave(empresa, cargo):
    return f"{normalizar(empresa)}|{normalizar(cargo)}"


def link_de(vaga):
    return ((vaga.get("verificacao") or {}).get("link_direto") or vaga.get("link") or "").strip()


def carregar_registro():
    if not REGISTRO.exists():
        return []
    return json.loads(REGISTRO.read_text(encoding="utf-8"))


def salvar_registro(itens):
    temp = REGISTRO.with_suffix(".tmp")
    temp.write_text(json.dumps(itens, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(temp, REGISTRO)


def empresas_com_pasta():
    """Restos dos nomes das pastas AAAA-MM-empresa-cargo de vagas/ (empresa e cargo juntos)."""
    if not VAGAS.exists():
        return set()
    nomes = set()
    for p in VAGAS.iterdir():
        m = re.match(r"\d{4}-\d{2}-(.+)", p.name)
        if p.is_dir() and m:
            nomes.add(normalizar(m.group(1).replace("-", " ")))
    return nomes


def todas_as_vagas():
    """Uma entrada por vaga; o relatório mais recente vence (notas e grupo atualizados)."""
    vagas = {}
    for arquivo in sorted(RELATORIOS.glob("????-??-??.json")):
        try:
            dados = json.loads(arquivo.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for v in dados.get("vagas", []):
            k = chave(v.get("empresa"), v.get("cargo"))
            anterior = vagas.get(k)
            v = dict(v, data_relatorio=dados.get("data") or arquivo.stem, chave=k,
                     links={link_de(v), v.get("link") or ""} - {""})
            v["primeira_vez"] = anterior["primeira_vez"] if anterior else v["data_relatorio"]
            if anterior:
                v["links"] |= anterior["links"]
            vagas[k] = v
    return list(vagas.values())


def no_registro(vaga, registro):
    for item in registro:
        if item.get("chave") == vaga["chave"] or (item.get("link") and item["link"] in vaga["links"]):
            return item
    return None


def tem_pasta(vaga, pastas):
    empresa = normalizar(vaga.get("empresa"))
    return any(empresa and (p == empresa or p.startswith(empresa + " ")) for p in pastas)


# ---------- Conferir se ainda está aberta ----------

def existe(url, texto=False):
    """True se a vaga responde, False em 404/410, e deixa subir qualquer outro erro (rede, 5xx)."""
    try:
        (baixar_texto if texto else baixar)(url)
        return True
    except urllib.error.HTTPError as erro:
        if erro.code in (404, 410):
            return False
        raise


def conferir_gupy(codigo, cargo):
    """O link da Gupy traz o número da vaga em base64. Se a busca pública ainda lista
    esse número, a vaga está aberta. Se não lista, não prova que fechou (a busca
    devolve no máximo 100 vagas por nome): devolve None e o resto da conferência segue."""
    try:
        dados = json.loads(base64.urlsafe_b64decode(codigo + "=" * (-len(codigo) % 4)))
        id_vaga = str(dados.get("jobId") or "")
    except Exception:
        return None
    if not id_vaga or not cargo:
        return None
    url = "https://portal.gupy.io/api/job-search/jobs?" + urllib.parse.urlencode({"jobName": cargo, "limit": 100, "offset": 0})
    lista = tentar(baixar, url)
    if lista and any(str(j.get("id")) == id_vaga for j in lista.get("data") or []):
        return "aberta", "Gupy (a vaga segue na busca pública)"
    return None


def conferir(vaga):
    """Devolve ("aberta" | "fechada" | "nao-conferida", detalhe)."""
    link = link_de(vaga)
    if not link:
        return "nao-conferida", "vaga sem link"
    try:
        vagas_ats, _ = pela_url(link)
        if not vagas_ats:
            m = re.search(r"gh_jid=(\d+)", link)
            if m:
                for token in slug_variantes(vaga.get("empresa", "").split("(")[0]):
                    if tentar(baixar, f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs/{m.group(1)}"):
                        return "aberta", f"Greenhouse ({token})"
                return "nao-conferida", "link com gh_jid, mas o board não foi achado"
        if vagas_ats:
            alvo = vagas_ats[0]
            if alvo["ats"] == "greenhouse":
                url = f"https://boards-api.greenhouse.io/v1/boards/{alvo['token']}/jobs/{alvo['id']}"
                return ("aberta", "Greenhouse") if existe(url) else ("fechada", "Greenhouse não tem mais a vaga")
            if alvo["ats"] == "lever":
                url = f"https://api.lever.co/v0/postings/{alvo['token']}/{alvo['id']}"
                return ("aberta", "Lever") if existe(url) else ("fechada", "Lever não tem mais a vaga")
            if alvo["ats"] == "ashby":
                lista = ashby_vagas(alvo["token"])
                if lista is None:
                    return "nao-conferida", "board Ashby não respondeu"
                aberta = any(v["id"] == alvo["id"] for v in lista)
                return ("aberta", "Ashby") if aberta else ("fechada", "Ashby não tem mais a vaga")
            if alvo["ats"] == "bamboohr":
                try:
                    dados = baixar(f"https://{alvo['token']}.bamboohr.com/careers/{alvo['id']}/detail")
                except urllib.error.HTTPError as erro:
                    if erro.code in (404, 410):
                        return "fechada", "BambooHR não tem mais a vaga"
                    raise
                status = ((dados.get("result") or {}).get("jobOpening") or {}).get("jobOpeningStatus", "")
                return ("aberta", "BambooHR") if status.lower() == "open" else ("fechada", f"BambooHR: {status or 'sem status'}")
            return "nao-conferida", f"{alvo['ats']} sem conferência automática"
        m = re.search(r"linkedin\.com/jobs/view/(\d+)", link)
        if m:
            try:
                pagina = baixar_texto(f"https://www.linkedin.com/jobs-guest/jobs/api/jobPosting/{m.group(1)}")
            except urllib.error.HTTPError as erro:
                if erro.code in (404, 410):
                    return "fechada", "LinkedIn não tem mais a vaga"
                raise
            if re.search(r"No longer accepting applications|closed-job|Não aceita mais candidaturas", pagina, re.I):
                return "fechada", "LinkedIn: não aceita mais candidaturas"
            if "top-card-layout__title" not in pagina:
                return "nao-conferida", "LinkedIn não mostrou a vaga"
            return "aberta", "LinkedIn"
        m = re.search(r"\.gupy\.io/job/([A-Za-z0-9_=-]+)", link)
        if m:
            estado = conferir_gupy(m.group(1), vaga.get("cargo") or "")
            if estado:
                return estado
        # Gupy sem resposta e sites próprios: só dá para saber com certeza quando a página sumiu.
        if not existe(link, texto=True):
            return "fechada", "a página da vaga não existe mais"
        return "nao-conferida", "a página abre, mas o site não diz se a vaga segue aberta: confira no link"
    except Exception as erro:  # rede, site fora do ar
        return "nao-conferida", f"erro ao conferir: {erro}"


# ---------- Saída ----------

def resumo(vaga, estado=None):
    n = vaga.get("notas") or {}
    linha = {
        "grupo": vaga.get("grupo"),
        "pontuacao": n.get("pontuacao"),
        "empresa": vaga.get("empresa"),
        "cargo": vaga.get("cargo"),
        "link": link_de(vaga),
        "relatorio": vaga.get("data_relatorio"),
        "primeira_vez": vaga.get("primeira_vez"),
        "dias_desde_primeira_vez": (dt.date.today() - dt.date.fromisoformat(vaga["primeira_vez"])).days,
        "ganho": vaga.get("ganho"),
        "multiplo_atual": vaga.get("multiplo_atual"),
    }
    if estado:
        linha["aberta"], linha["conferencia"] = estado
    return linha


def quando(dias):
    return "hoje" if not dias else f"há {dias} dia{'s' if dias > 1 else ''}"


def imprimir(linha, titulo=None):
    if titulo:
        print(f"\n== {titulo} ==")
    print(f"{linha['empresa']} | {linha['cargo']}")
    print(f"  {NOME_GRUPO.get(linha['grupo'], linha['grupo'])}, pontuação {linha['pontuacao']} "
          f"(relatório de {linha['relatorio']}, visto pela primeira vez {quando(linha['dias_desde_primeira_vez'])})")
    print(f"  Ganho: {linha.get('ganho') or 'não informado'} ({linha.get('multiplo_atual') or 'múltiplo não informado'})")
    if "aberta" in linha:
        print(f"  Situação: {linha['aberta']} ({linha['conferencia']})")
    print(f"  Link: {linha['link']}")


def marcar(alvo, status, obs):
    if status not in STATUS:
        sys.exit(f"Status inválido: {status}. Use um de: {', '.join(STATUS)}")
    vagas = todas_as_vagas()
    alvo_n = normalizar(alvo)
    achadas = [v for v in vagas if alvo in v["links"] or alvo_n == v["chave"]
               or (alvo_n and alvo_n in v["chave"])]
    if not achadas:
        sys.exit(f"Nenhuma vaga dos relatórios bate com: {alvo}")
    if len(achadas) > 1:
        exatas = [v for v in achadas if alvo in v["links"] or alvo_n == v["chave"]]
        if len(exatas) != 1:
            print("Mais de uma vaga bate; use o link:")
            for v in achadas:
                print(f"  {v['empresa']} | {v['cargo']} | {link_de(v)}")
            sys.exit(1)
        achadas = exatas
    v = achadas[0]
    registro = [i for i in carregar_registro() if i.get("chave") != v["chave"]]
    registro.append({"chave": v["chave"], "empresa": v.get("empresa"), "cargo": v.get("cargo"), "link": link_de(v),
                     "status": status, "data": dt.date.today().isoformat(), "obs": obs or ""})
    salvar_registro(registro)
    print(f"Registrado: {v['empresa']} | {v['cargo']} -> {status}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--todas", action="store_true", help="lista todas as vagas disponíveis")
    ap.add_argument("--sem-conferir", action="store_true", help="não consulta os sites para ver se a vaga está aberta")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--marcar", help="link, empresa ou 'empresa cargo' da vaga a registrar")
    ap.add_argument("--status", default="preparada", help="|".join(STATUS))
    ap.add_argument("--obs", default="")
    ap.add_argument("--alternativas", type=int, default=4)
    args = ap.parse_args()

    if args.marcar:
        marcar(args.marcar, args.status, args.obs)
        return

    registro = carregar_registro()
    pastas = empresas_com_pasta()
    fila, fora = [], []
    for v in todas_as_vagas():
        if v.get("grupo") not in ORDEM_GRUPO:
            continue
        item = no_registro(v, registro)
        if item:
            fora.append((v, item["status"]))
        elif tem_pasta(v, pastas):
            fora.append((v, "empresa com pasta em vagas/"))
        else:
            fila.append(v)
    # Grupo, depois pontuação; no empate, a mais recente primeiro.
    fila.sort(key=lambda v: (ORDEM_GRUPO[v["grupo"]], -float((v.get("notas") or {}).get("pontuacao") or 0),
                             -int(v["data_relatorio"].replace("-", ""))))

    escolhida, alternativas, fechadas = None, [], []
    limite = len(fila) if args.todas else 1 + args.alternativas
    for v in fila:
        if escolhida and len(alternativas) >= limite - 1:
            break
        estado = None if args.sem_conferir else conferir(v)
        if estado and estado[0] == "fechada":
            fechadas.append(resumo(v, estado))
            registro.append({"chave": v["chave"], "empresa": v.get("empresa"), "cargo": v.get("cargo"), "link": link_de(v),
                             "status": "fechada", "data": dt.date.today().isoformat(), "obs": estado[1]})
            continue
        if escolhida is None:
            escolhida = resumo(v, estado)
        else:
            alternativas.append(resumo(v, estado))
    if fechadas:
        salvar_registro(registro)

    saida = {"escolhida": escolhida, "alternativas": alternativas, "fechadas_agora": fechadas,
             "na_fila": len(fila) - len(fechadas), "fora_da_fila": len(fora)}
    if args.json:
        print(json.dumps(saida, ensure_ascii=False, indent=2))
        return
    if not escolhida:
        print("Nenhuma vaga disponível: todas as recomendadas já estão no registro, com pasta em vagas/ ou fechadas.")
    else:
        imprimir(escolhida, "Próxima vaga")
        for i, a in enumerate(alternativas):
            imprimir(a, "Alternativas" if i == 0 else None)
    for i, f in enumerate(fechadas):
        imprimir(f, "Fechadas agora (registradas como fechada)" if i == 0 else None)
    print(f"\nNa fila: {saida['na_fila']} | fora da fila (registro ou pasta em vagas/): {saida['fora_da_fila']}")


if __name__ == "__main__":
    main()
