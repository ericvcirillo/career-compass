"""Cadastro de empresas do radar: reputação guardada e rodízio dos sites de carreira.

O cadastro (empresas.json) guarda, para cada empresa que o radar já encontrou, o
site, a página de carreiras, se ela contrata no Brasil e o resultado da checagem
de reputação (feita pelo agente checador-empresas), com a data. Assim a mesma
empresa não é pesquisada de novo a cada vaga: a checagem vale por 90 dias.

Ele também organiza o rodízio dos sites de carreira que o coletor não cobre (a
empresa não usa Greenhouse, Lever, Ashby ou outro board com API): a cada rodada,
algumas páginas são abertas, as que estão há mais tempo sem conferir primeiro.

Uso (de dentro de radar/):
    python -I -X utf8 empresas.py                       resumo do cadastro
    python -I -X utf8 empresas.py --ver "Empresa"       mostra o que se sabe da empresa
    python -I -X utf8 empresas.py --checar "A, B, C"    diz quais dessas empresas precisam de
                                                        checagem (nova ou vencida) e mostra a
                                                        checagem guardada das demais
    python -I -X utf8 empresas.py --rodizio 5           as N páginas de carreira para abrir hoje
    python -I -X utf8 empresas.py --semear              acrescenta as empresas recomendadas nos
                                                        relatórios que ainda não estão no cadastro
    python -I -X utf8 empresas.py --juntar arquivo.json grava no cadastro uma lista de empresas
                                                        (as respostas dos agentes, já em JSON)

Só usa a biblioteca padrão do Python.
"""

import datetime as dt
import json
import os
import re
import sys
import unicodedata
from pathlib import Path

PASTA = Path(__file__).resolve().parent
CADASTRO = PASTA / "empresas.json"
VALIDADE_CHECAGEM = 90  # dias
INTERVALO_RODIZIO = 7  # uma página de carreiras não volta ao rodízio antes disso
GRUPOS_RECOMENDADOS = ("top3", "vale", "avaliar")

CAMPOS = {
    "nome": "Nome da empresa, como aparece nas vagas.",
    "site": "Site oficial, ou null se não confirmado.",
    "site_carreiras": "Página de carreiras ou board da empresa, ou null.",
    "coberta": "Preenchido pelo script: 'ats:token' quando o coletor já busca a empresa por API.",
    "pais": "País da sede, como diz o site ou a imprensa; 'não informado' se não achou.",
    "aceita_brasil": "sim | nao | incerto: se contrata quem mora no Brasil.",
    "vigiar": "Opcional. true = sempre entra no rodízio; false = nunca; sem o campo = entra se não for coberta e aceitar o Brasil.",
    "carreiras_conferido": "AAAA-MM-DD da última vez que a página de carreiras foi aberta no rodízio.",
    "legitimidade": "Do checador-empresas: real | provavelmente real | incerta | suspeita.",
    "reputacao": "Do checador-empresas: boa | mista | ruim | sem informação.",
    "evidencia": "Uma ou duas linhas com a fonte (nota e número de avaliações, demissões com data, sinais de golpe).",
    "checado_em": "AAAA-MM-DD da última checagem de reputação; vence em 90 dias.",
    "adicionada": "AAAA-MM-DD em que entrou no cadastro.",
    "notas": "Fatos curtos: o que faz, padrão de contratação, idiomas.",
}


def hoje():
    return dt.date.today().isoformat()


def chave(nome):
    """Mesma normalização do coletor: sem parênteses, sem acentos, minúsculas."""
    texto = re.sub(r"\(.*?\)", " ", nome or "")
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", texto).strip()


def carregar():
    if not CADASTRO.exists():
        return []
    dados = json.loads(CADASTRO.read_text(encoding="utf-8"))
    return dados.get("empresas", []) if isinstance(dados, dict) else dados


def gravar(empresas):
    empresas.sort(key=lambda e: chave(e.get("nome")))
    temp = CADASTRO.with_suffix(".tmp")
    temp.write_text(json.dumps({"_campos": CAMPOS, "empresas": empresas}, ensure_ascii=False, indent=1),
                    encoding="utf-8")
    os.replace(temp, CADASTRO)


def cobertas():
    """Empresas que o coletor já busca por API (config.json ou fontes.json)."""
    saida = {}
    for nome_arquivo in ("config.json", "fontes.json"):
        arquivo = PASTA / nome_arquivo
        if not arquivo.exists():
            continue
        try:
            dados = json.loads(arquivo.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for e in dados.get("empresas") or []:
            if isinstance(e, dict) and e.get("nome") and e.get("ats") and e.get("token"):
                saida[chave(e["nome"])] = f"{e['ats']}:{e['token']}"
    return saida


def achar(empresas, nome):
    alvo = chave(nome)
    return next((e for e in empresas if chave(e.get("nome")) == alvo), None)


def vencida(e):
    if not e or not e.get("checado_em"):
        return True
    try:
        return (dt.date.today() - dt.date.fromisoformat(e["checado_em"])).days > VALIDADE_CHECAGEM
    except ValueError:
        return True


def resumo_checagem(e):
    partes = [f"legitimidade {e.get('legitimidade') or 'não checada'}",
              f"reputação {e.get('reputacao') or 'não checada'}",
              f"aceita o Brasil: {e.get('aceita_brasil') or 'não informado'}"]
    texto = f"{e['nome']}: " + ", ".join(partes) + f" (checada em {e.get('checado_em') or 'nunca'})"
    if e.get("evidencia"):
        texto += f"\n    {e['evidencia']}"
    return texto


def no_rodizio(e, cob):
    if e.get("vigiar") is False:
        return False
    if e.get("vigiar") is True:
        return True
    return chave(e.get("nome")) not in cob and e.get("aceita_brasil") != "nao"


def cmd_resumo(empresas):
    cob = cobertas()
    checadas = [e for e in empresas if e.get("checado_em")]
    print(f"{len(empresas)} empresas no cadastro, {len(checadas)} com checagem de reputação "
          f"({sum(1 for e in checadas if vencida(e))} vencidas).")
    print(f"No rodízio de sites de carreira: {sum(1 for e in empresas if no_rodizio(e, cob))}. "
          f"Cobertas pelo coletor: {sum(1 for e in empresas if chave(e.get('nome')) in cob)}.")
    suspeitas = [e["nome"] for e in empresas if e.get("legitimidade") == "suspeita"]
    if suspeitas:
        print("Suspeitas: " + ", ".join(suspeitas))


def cmd_ver(empresas, nome):
    e = achar(empresas, nome)
    if not e:
        print(f"{nome}: não está no cadastro.")
        return
    print(json.dumps(e, ensure_ascii=False, indent=1))


def cmd_checar(empresas, nomes):
    """Separa as empresas que precisam de checagem das que já têm uma válida."""
    pedir, guardadas, vistas = [], [], set()
    for nome in [n.strip() for n in re.split(r"[,;\n]", nomes) if n.strip()]:
        if chave(nome) in vistas:
            continue
        vistas.add(chave(nome))
        e = achar(empresas, nome)
        (pedir if vencida(e) else guardadas).append(e if e and not vencida(e) else {"nome": nome})
    print("== Mandar para o checador-empresas (sem checagem ou vencida):")
    print("\n".join(f"- {e['nome']}" for e in pedir) or "- nenhuma")
    print("\n== Checagem guardada (vale por 90 dias, não pesquise de novo):")
    print("\n".join(f"- {resumo_checagem(e)}" for e in guardadas) or "- nenhuma")


def cmd_rodizio(empresas, n):
    cob = cobertas()
    limite = (dt.date.today() - dt.timedelta(days=INTERVALO_RODIZIO)).isoformat()
    fila = [e for e in empresas if no_rodizio(e, cob) and (e.get("carreiras_conferido") or "") < limite]
    fila.sort(key=lambda e: (e.get("carreiras_conferido") or "", chave(e.get("nome"))))
    print(f"== Páginas de carreira para abrir hoje ({min(n, len(fila))} de {len(fila)} no rodízio):")
    for e in fila[:n]:
        quando = e.get("carreiras_conferido") or "nunca"
        print(f"- {e['nome']} | {e.get('site_carreiras') or 'página não conhecida: procure por <nome> careers'}"
              f" | conferida: {quando}")
    if not fila:
        print("- nenhuma (todas conferidas nos últimos 7 dias, cobertas pelo coletor ou fora do rodízio)")


def cmd_semear(empresas):
    """Acrescenta as empresas das vagas recomendadas nos relatórios (Top 3, Vale a pena, Avaliar)."""
    novas = []
    for arquivo in sorted((PASTA / "relatorios").glob("????-??-??.json")):
        try:
            dados = json.loads(arquivo.read_text(encoding="utf-8"))
        except ValueError:
            continue
        for v in dados.get("vagas", []):
            nome = (v.get("empresa") or "").strip()
            if v.get("grupo") not in GRUPOS_RECOMENDADOS or not nome or nome == "?":
                continue
            if achar(empresas, nome):
                continue
            empresas.append({"nome": nome, "site": None, "site_carreiras": None, "aceita_brasil": "incerto",
                             "adicionada": dados.get("data") or arquivo.stem,
                             "notas": f"Recomendada no relatório de {dados.get('data') or arquivo.stem}."})
            novas.append(nome)
    if novas:
        marcar_cobertas(empresas)
        gravar(empresas)
    print(f"{len(novas)} empresa(s) nova(s) no cadastro" + (": " + ", ".join(novas) if novas else "."))


def marcar_cobertas(empresas):
    cob = cobertas()
    for e in empresas:
        if chave(e.get("nome")) in cob:
            e["coberta"] = cob[chave(e.get("nome"))]
        else:
            e.pop("coberta", None)


def cmd_juntar(empresas, caminho):
    """Grava uma lista de empresas (objetos com os campos de CAMPOS). Campo ausente não apaga o que já havia."""
    try:
        entrada = json.loads(Path(caminho).read_text(encoding="utf-8"))
    except (OSError, ValueError) as erro:
        sys.exit(f"Não consegui ler {caminho}: {erro}")
    if isinstance(entrada, dict):
        entrada = entrada.get("empresas", [entrada])
    novas, atualizadas = [], []
    for item in entrada:
        if not isinstance(item, dict) or not item.get("nome"):
            continue
        item = {k: v for k, v in item.items() if k in CAMPOS and v not in (None, "")}
        if item.get("legitimidade") or item.get("reputacao"):
            item.setdefault("checado_em", hoje())
        if item.get("carreiras_conferido") in (True, "hoje"):
            item["carreiras_conferido"] = hoje()
        atual = achar(empresas, item["nome"])
        if atual:
            atual.update({k: v for k, v in item.items() if k != "nome"})
            atualizadas.append(atual["nome"])
        else:
            item.setdefault("adicionada", hoje())
            empresas.append(item)
            novas.append(item["nome"])
    marcar_cobertas(empresas)
    gravar(empresas)
    print(f"Cadastro gravado: {len(novas)} nova(s), {len(atualizadas)} atualizada(s).")
    suspeitas = [e["nome"] for e in entrada if isinstance(e, dict) and e.get("legitimidade") == "suspeita"]
    if suspeitas:
        print("Atenção, suspeitas: " + ", ".join(suspeitas))


def argumento(nome, padrao=None):
    if nome in sys.argv:
        i = sys.argv.index(nome)
        return sys.argv[i + 1] if i + 1 < len(sys.argv) and not sys.argv[i + 1].startswith("--") else padrao
    return None


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    comandos = {"--ver", "--checar", "--rodizio", "--semear", "--juntar"}
    pedidos = [a for a in sys.argv[1:] if a.startswith("-")]
    if any(a not in comandos for a in pedidos):
        sys.exit(__doc__)
    empresas = carregar()
    if "--ver" in sys.argv:
        cmd_ver(empresas, argumento("--ver") or sys.exit("Diga a empresa: --ver \"Empresa\""))
    elif "--checar" in sys.argv:
        cmd_checar(empresas, argumento("--checar") or sys.exit("Diga as empresas: --checar \"A, B\""))
    elif "--rodizio" in sys.argv:
        n = argumento("--rodizio", "5")
        cmd_rodizio(empresas, int(n) if str(n).isdigit() else 5)
    elif "--semear" in sys.argv:
        cmd_semear(empresas)
    elif "--juntar" in sys.argv:
        cmd_juntar(empresas, argumento("--juntar") or sys.exit("Diga o arquivo: --juntar arquivo.json"))
    else:
        cmd_resumo(empresas)


if __name__ == "__main__":
    main()
