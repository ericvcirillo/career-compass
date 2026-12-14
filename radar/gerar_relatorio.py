"""Gera o relatório do dia em HTML a partir de relatorios/AAAA-MM-DD.json.

Uso:
    python gerar_relatorio.py AAAA-MM-DD   gera relatorios/AAAA-MM-DD.html e o índice
    python gerar_relatorio.py --indice     só refaz relatorios/index.html

O formato do JSON está em formato.md. Só usa a biblioteca padrão do Python.
"""

import json
import sys
from html import escape
from pathlib import Path

PASTA = Path(__file__).resolve().parent
RELATORIOS = PASTA / "relatorios"

GRUPOS = [
    ("top3", "Top 3", "As vagas que você não pode deixar de aplicar."),
    ("vale", "Valem a pena aplicar", "Passam no filtro de esforço, com algum ponto a confirmar."),
    ("avaliar", "Avaliar", "Um ponto forte claro, mas falta um dado ou existe um bloqueio."),
    ("descartada", "Descartadas", "Fora do perfil, abaixo do mínimo ou com um bloqueio."),
]
CATEGORIAS = {
    "idioma": "Idioma", "tecnica": "Conhecimento técnico", "ferramenta": "Ferramenta ou sistema",
    "dominio": "Setor ou domínio", "certificacao": "Certificação ou registro", "formacao": "Formação",
    "senioridade": "Senioridade", "experiencia": "Experiência", "gestao": "Gestão de pessoas", "local": "Local", "outro": "Outro",
    # categorias antigas, aceitas para não quebrar relatórios já gravados
    "codigo": "Código", "cloud-infra": "Cloud e infra", "dados": "Dados", "seguranca": "Segurança", "vendas": "Vendas",
}
FUNCOES = {"alvo": "Cargo-alvo", "adjacente": "Cargo próximo", "outra": "Outra função",
           "pre-venda": "Pré-venda", "pos-venda": "Pós-venda"}
MODELOS = {"remoto": "Remoto", "hibrido": "Híbrido", "presencial": "Presencial", "campo": "Campo ou regional", "nao-informado": "Modelo não informado"}

ESTILO = """
:root{--bg:#f6f7f9;--card:#fff;--ink:#14171c;--muted:#5b6472;--line:#e3e6ea;--soft:#f0f2f5;
--accent:#2357c6;--ok:#16794a;--ok-bg:#e7f5ee;--no:#b3261e;--no-bg:#fbeceb;--warn:#8a5a00;--warn-bg:#fdf3dc;
--top:#2357c6;--vale:#16794a;--avaliar:#8a5a00;--descartada:#6b7280;color-scheme:light}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0f1216;--card:#171b21;--ink:#e8eaed;
--muted:#9aa3ae;--line:#2a3039;--soft:#1e232a;--accent:#7aa2ff;--ok:#5fd39a;--ok-bg:#15291f;--no:#ff8a80;
--no-bg:#2c1716;--warn:#f2c35b;--warn-bg:#2b2412;--top:#7aa2ff;--vale:#5fd39a;--avaliar:#f2c35b;
--descartada:#9aa3ae;color-scheme:dark}}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:16px}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif}
a{color:var(--accent)}
.wrap{max-width:1180px;margin:0 auto;padding:24px 16px 64px;display:grid;grid-template-columns:230px 1fr;gap:32px}
nav.indice{position:sticky;top:16px;align-self:start}
nav.indice h2{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 8px}
nav.indice ol{list-style:none;margin:0;padding:0}
nav.indice a{display:flex;justify-content:space-between;gap:8px;padding:6px 10px;border-radius:8px;
text-decoration:none;color:var(--ink)}
nav.indice a:hover{background:var(--soft)}
nav.indice .n{color:var(--muted);font-variant-numeric:tabular-nums}
nav.indice ol ol a{padding-left:22px;font-size:13px;color:var(--muted)}
.volta{display:inline-block;margin-top:16px;font-size:13px}
header.topo h1{font-size:28px;margin:0 0 4px}
header.topo p{margin:0;color:var(--muted)}
.contadores{display:flex;flex-wrap:wrap;gap:10px;margin:18px 0 8px}
.contador{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 14px;min-width:120px}
.contador b{display:block;font-size:22px;font-variant-numeric:tabular-nums}
.contador span{font-size:12px;color:var(--muted)}
section{margin-top:40px}
section>h2{font-size:21px;margin:0 0 2px;display:flex;align-items:center;gap:10px}
section>h2 .bola{width:10px;height:10px;border-radius:50%}
section>.sub{color:var(--muted);margin:0 0 16px}
.resumo{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px}
.resumo p{margin:0 0 10px}.resumo p:last-child{margin:0}
.vaga{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--cor);border-radius:14px;
padding:18px 20px;margin-bottom:16px}
.vaga h3{margin:0;font-size:18px}.vaga h3 small{color:var(--muted);font-weight:500}
.cab{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;flex-wrap:wrap}
.selos{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}
.selo{font-size:12px;padding:2px 8px;border-radius:999px;background:var(--soft);color:var(--muted);border:1px solid var(--line)}
.selo.forte{background:var(--ok-bg);color:var(--ok);border-color:transparent}
.selo.alerta{background:var(--warn-bg);color:var(--warn);border-color:transparent}
.notas{display:flex;gap:6px;align-items:stretch}
.nota{text-align:center;background:var(--soft);border-radius:10px;padding:6px 10px;min-width:62px}
.nota b{display:block;font-size:17px;font-variant-numeric:tabular-nums}
.nota span{font-size:11px;color:var(--muted)}
.nota.total{background:var(--cor);color:#fff}.nota.total span{color:rgba(255,255,255,.85)}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .nota.total{color:#0f1216}
:root:not([data-theme=light]) .nota.total span{color:rgba(15,18,22,.75)}}
dl.info{display:grid;grid-template-columns:150px 1fr;gap:6px 14px;margin:16px 0 0}
dl.info dt{color:var(--muted);font-size:13px}dl.info dd{margin:0}
.reqs{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:16px}
.req{border-radius:12px;padding:12px 14px}
.req h4{margin:0 0 8px;font-size:13px;text-transform:uppercase;letter-spacing:.05em}
.req ul{margin:0;padding-left:18px}.req li{margin:3px 0}
.req.sim{background:var(--ok-bg)}.req.sim h4{color:var(--ok)}
.req.nao{background:var(--no-bg)}.req.nao h4{color:var(--no)}
.verif{margin-top:12px;border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.verif h4{margin:0 0 8px;font-size:13px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
.verif ul{margin:0;padding:0;list-style:none}.verif li{margin:5px 0;display:flex;gap:8px;align-items:baseline}
.st{font-size:11px;font-weight:700;padding:1px 7px;border-radius:999px;white-space:nowrap}
.st.ok{background:var(--ok-bg);color:var(--ok)}.st.alerta{background:var(--warn-bg);color:var(--warn)}
.st.bloqueio{background:var(--no-bg);color:var(--no)}.st.neutro{background:var(--soft);color:var(--muted)}
.req .tag{font-size:11px;color:var(--muted);white-space:nowrap}
.req .obr{font-size:11px;font-weight:600;color:var(--no)}
.justif{margin-top:12px;font-size:13px;color:var(--muted)}
.justif summary{cursor:pointer}
.justif p{margin:6px 0}
.botao{display:inline-block;margin-top:14px;padding:7px 14px;border-radius:9px;background:var(--accent);
color:#fff;text-decoration:none;font-weight:600;font-size:14px}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]) .botao{color:#0f1216}}
table{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
th,td{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top;font-size:14px}
th{background:var(--soft);font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--muted)}
td.num{font-variant-numeric:tabular-nums;white-space:nowrap}
tr:last-child td{border-bottom:0}
.lista-obs{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 20px 14px 36px}
.lista-obs li{margin:6px 0}
.vazio{color:var(--muted);font-style:italic}
.rodape{margin-top:48px;font-size:12px;color:var(--muted)}
@media (max-width:860px){.wrap{grid-template-columns:1fr;gap:12px}nav.indice{position:static}
dl.info{grid-template-columns:1fr}dl.info dt{margin-top:6px}.reqs{grid-template-columns:1fr}
.tabela{overflow-x:auto}}
"""


def e(texto):
    return escape("" if texto is None or texto is False else str(texto))


def fmt(numero):
    if numero is None or numero == "":
        return "?"
    numero = float(numero)
    return f"{numero:.1f}".replace(".", ",").replace(",0", "")


def data_br(iso):
    ano, mes, dia = iso.split("-")
    return f"{dia}/{mes}/{ano}"


def pagina(titulo, corpo, indice):
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)}</title><style>{ESTILO}</style></head>
<body><div class="wrap"><nav class="indice">{indice}</nav><main>{corpo}</main></div></body></html>"""


def selos(v):
    itens = []
    if v.get("grupo") != "descartada":
        if v.get("verificacao"):
            itens.append('<span class="selo forte">Verificada</span>')
        else:
            itens.append('<span class="selo alerta">Não verificada</span>')
    if v.get("funcao"):
        classe = "forte" if v["funcao"] in ("alvo", "pre-venda") else ""
        itens.append(f'<span class="selo {classe}">{e(FUNCOES.get(v["funcao"], v["funcao"]))}</span>')
    if v.get("modelo"):
        classe = "forte" if v["modelo"] == "remoto" else ("alerta" if v["modelo"] != "hibrido" else "")
        itens.append(f'<span class="selo {classe}">{e(MODELOS.get(v["modelo"], v["modelo"]))}</span>')
    moeda = v.get("moeda")
    if moeda:
        classe = "alerta" if moeda == "nao-informada" else ""
        rotulo = "Moeda não informada" if moeda == "nao-informada" else moeda
        itens.append(f'<span class="selo {classe}">{e(rotulo)}</span>')
    if v.get("multiplo_atual"):
        itens.append(f'<span class="selo forte">{e(v["multiplo_atual"])}</span>')
    if v.get("fonte"):
        itens.append(f'<span class="selo">{e(v["fonte"])}</span>')
    return f'<div class="selos">{"".join(itens)}</div>'


def bloco_notas(n):
    n = n or {}
    incerteza = n.get("incerteza")
    return f"""<div class="notas">
<div class="nota"><b>{fmt(n.get("qualidade"))}</b><span>qualidade</span></div>
<div class="nota"><b>{fmt(n.get("match"))}</b><span>match</span></div>
<div class="nota"><b>{"-" + fmt(incerteza) if incerteza else "0"}</b><span>incerteza</span></div>
<div class="nota total"><b>{fmt(n.get("pontuacao"))}</b><span>de 20</span></div></div>"""


def bloco_requisitos(v):
    sim = "".join(f"<li>{e(r)}</li>" for r in v.get("requisitos_atende") or []) or '<li class="vazio">Não listado</li>'
    itens_nao = []
    for r in v.get("requisitos_nao_atende") or []:
        if isinstance(r, str):
            r = {"requisito": r}
        obr = '<span class="obr">obrigatório</span> ' if r.get("obrigatorio") else ""
        tag = f' <span class="tag">{e(CATEGORIAS.get(r.get("categoria"), r.get("categoria") or ""))}</span>' if r.get("categoria") else ""
        itens_nao.append(f"<li>{obr}{e(r.get('requisito'))}{tag}</li>")
    nao = "".join(itens_nao) or '<li class="vazio">Nenhum relevante</li>'
    return f"""<div class="reqs">
<div class="req sim"><h4>Você preenche</h4><ul>{sim}</ul></div>
<div class="req nao"><h4>Você não preenche</h4><ul>{nao}</ul></div></div>"""


STATUS = {"ok": "ok", "confirmado": "ok", "alerta": "alerta", "incerto": "alerta", "bloqueio": "bloqueio",
          "bloqueado": "bloqueio", "nao-verificado": "neutro"}


def pill(status, rotulo=None):
    classe = STATUS.get(status or "nao-verificado", "neutro")
    return f'<span class="st {classe}">{e(rotulo or status or "não verificado")}</span>'


def bloco_verificacao(v):
    ver = v.get("verificacao")
    if not ver:
        return ""
    itens = []
    link = ver.get("link_direto")
    itens.append(f"<li>{pill('ok' if link else 'alerta', 'link direto' if link else 'sem link direto')} "
                 f"<span>{f'<a href={chr(34)}{e(link)}{chr(34)} target=_blank rel=noopener>{e(link)}</a>' if link else 'Só em agregador ou LinkedIn.'}</span></li>")
    itens.append(f"<li>{pill(ver.get('brasil'), 'local ' + (ver.get('brasil') or 'não verificado'))} <span>{e(ver.get('brasil_evidencia'))}</span></li>")
    fonte = ver.get("salario_fonte") or "não informado"
    status_sal = "ok" if fonte == "da vaga" else ("alerta" if fonte != "não informado" else "neutro")
    itens.append(f"<li>{pill(status_sal, 'salário: ' + fonte)} <span>{e(ver.get('salario_evidencia'))}</span></li>")
    if ver.get("contrato"):
        itens.append(f"<li>{pill('neutro', 'contrato')} <span>{e(ver['contrato'])}</span></li>")
    if ver.get("aberta_ha_dias") is not None:
        dias = ver["aberta_ha_dias"]
        itens.append(f"<li>{pill('alerta' if dias > 45 else 'ok', f'aberta há {dias} dias')} <span>"
                     f"{'Vaga antiga: pode estar perto de fechar ou ser banco de candidatos.' if dias > 45 else 'Recente.'}</span></li>")
    for q in ver.get("formulario") or []:
        itens.append(f"<li>{pill(q.get('risco'), 'formulário')} <span><b>{e(q.get('pergunta'))}</b> "
                     f"Sua resposta: {e(q.get('sua_resposta'))}</span></li>")
    emp = ver.get("empresa") or {}
    if emp:
        ruim = emp.get("legitimidade") in ("incerta", "suspeita") or emp.get("reputacao") == "ruim"
        boa = emp.get("legitimidade") in ("real", "provavelmente real") and emp.get("reputacao") in ("boa", "mista", "sem informação")
        rotulo = f"empresa: {emp.get('legitimidade') or 'não checada'}, reputação {emp.get('reputacao') or 'não checada'}"
        itens.append(f"<li>{pill('alerta' if ruim else ('ok' if boa else 'neutro'), rotulo)} "
                     f"<span>{e(emp.get('evidencia'))}{(' (' + e(emp['fonte']) + ')') if emp.get('fonte') else ''}</span></li>")
    for sinal in ver.get("sinais_de_golpe") or []:
        itens.append(f"<li>{pill('alerta', 'possível golpe')} <span>{e(sinal)}</span></li>")
    if ver.get("observacao"):
        itens.append(f"<li>{pill('neutro', 'nota')} <span>{e(ver['observacao'])}</span></li>")
    return f'<div class="verif"><h4>Verificação</h4><ul>{"".join(itens)}</ul></div>'


def cartao(v, numero, grupo):
    linhas = [
        ("Local e contrato", v.get("local_contrato")),
        ("Ganho", v.get("ganho")),
        ("Por que é imperdível" if grupo == "top3" else ("Ponto forte" if grupo == "avaliar" else "Por que vale"), v.get("por_que")),
        ("Por que não está no Top 3", v.get("por_que_nao_top3") if grupo == "vale" else ""),
        ("Atenção", v.get("atencao")),
        ("Ângulo do currículo", v.get("angulo_curriculo")),
    ]
    info = "".join(f"<dt>{e(r)}</dt><dd>{e(t)}</dd>" for r, t in linhas if t)
    j = v.get("justificativas") or {}
    justif = "".join(f"<p><b>{e(r)}:</b> {e(j.get(k))}</p>" for k, r in
                     (("qualidade", "Qualidade"), ("match", "Match"), ("incerteza", "Incerteza")) if j.get(k))
    justif_html = f'<details class="justif"><summary>Como as notas foram dadas</summary>{justif}</details>' if justif else ""
    link = f'<a class="botao" href="{e(v.get("link"))}" target="_blank" rel="noopener">Abrir a vaga</a>' if v.get("link") else ""
    prefixo = f"{numero}. " if grupo == "top3" else ""
    return f"""<article class="vaga" id="{grupo}-{numero}">
<div class="cab"><div><h3>{prefixo}{e(v.get("cargo"))} <small>· {e(v.get("empresa"))}</small></h3>{selos(v)}</div>
{bloco_notas(v.get("notas"))}</div>
<dl class="info">{info}</dl>{bloco_requisitos(v)}{bloco_verificacao(v)}{justif_html}{link}</article>"""


def tabela_descartadas(vagas):
    if not vagas:
        return '<p class="vazio">Nenhuma vaga descartada.</p>'
    linhas = []
    for v in vagas:
        n = v.get("notas") or {}
        lacunas = ", ".join((r.get("tag") or r.get("requisito")) if isinstance(r, dict) else r
                            for r in v.get("requisitos_nao_atende") or [])
        link = f'<a href="{e(v.get("link"))}" target="_blank" rel="noopener">abrir</a>' if v.get("link") else ""
        linhas.append(f"""<tr><td><b>{e(v.get("cargo"))}</b><br>{e(v.get("empresa"))}</td>
<td class="num">{fmt(n.get("qualidade"))}</td><td class="num">{fmt(n.get("match"))}</td>
<td>{e(v.get("motivo_descarte"))}</td><td>{e(lacunas)}</td><td>{link}</td></tr>""")
    return f"""<div class="tabela"><table><thead><tr><th>Vaga</th><th>Qualidade</th><th>Match</th>
<th>Motivo</th><th>Requisitos que faltam</th><th></th></tr></thead><tbody>{"".join(linhas)}</tbody></table></div>"""


def fila_de_candidatura(data):
    """Vagas recomendadas em qualquer dia que ainda esperam uma ação da pessoa.

    Usa a mesma fila de proxima_vaga.py: tira o que está em candidaturas.json e as
    empresas com pasta em ../vagas/. Mostra também o que foi preparado e ainda não foi
    marcado como enviado. É a situação no momento em que o HTML é gerado.
    """
    import datetime as dt
    sys.path.insert(0, str(PASTA))  # funciona com python -I
    import proxima_vaga as pv

    hoje = dt.date.today()

    def dias(iso):
        try:
            return (hoje - dt.date.fromisoformat(iso)).days
        except (TypeError, ValueError):
            return None

    registro, pastas = pv.carregar_registro(), pv.empresas_com_pasta()
    fila = [v for v in pv.todas_as_vagas() if v.get("grupo") in pv.ORDEM_GRUPO
            and not pv.no_registro(v, registro) and not pv.tem_pasta(v, pastas)]
    fila.sort(key=lambda v: (pv.ORDEM_GRUPO[v["grupo"]], -float((v.get("notas") or {}).get("pontuacao") or 0)))
    fortes = [v for v in fila if v["grupo"] in ("top3", "vale")]
    avaliar = [v for v in fila if v["grupo"] == "avaliar"]
    preparadas = [c for c in registro if c.get("status") == "preparada"]
    if not (fortes or avaliar or preparadas):
        return ""

    def curto(texto, limite=110):
        texto = str(texto)
        return texto if len(texto) <= limite else texto[:limite].rsplit(" ", 1)[0] + "..."

    def linha(v):
        idade = dias(v.get("primeira_vez"))
        novo = ' <span class="st ok">hoje</span>' if v.get("data_relatorio") == data else ""
        link = pv.link_de(v)
        abrir = f'<a href="{e(link)}" target="_blank" rel="noopener">abrir</a>' if link else ""
        return f"""<tr><td><b>{e(v.get("cargo"))}</b><br>{e(v.get("empresa"))}{novo}</td>
<td>{e(pv.NOME_GRUPO.get(v["grupo"], v["grupo"]))}</td><td class="num">{fmt((v.get("notas") or {}).get("pontuacao"))}</td>
<td>{e(curto(v.get("ganho") or "não informado"))}</td><td class="num">{f"há {idade} dia{'s' if idade > 1 else ''}" if idade else "hoje"}</td><td>{abrir}</td></tr>"""

    partes = []
    if fortes:
        partes.append(f"""<div class="tabela"><table><thead><tr><th>Vaga</th><th>Grupo</th><th>Pontos</th><th>Ganho</th>
<th>No radar</th><th></th></tr></thead><tbody>{"".join(linha(v) for v in fortes)}</tbody></table></div>""")
    else:
        partes.append('<p class="vazio">Nenhuma vaga de Top 3 ou Valem a pena esperando candidatura.</p>')
    notas = []
    if avaliar:
        nomes = ", ".join(f"{v.get('empresa')} ({fmt((v.get('notas') or {}).get('pontuacao'))})" for v in avaliar[:6])
        notas.append(f"Em Avaliar, sem decisão: {len(avaliar)} vagas. As de maior pontuação: {nomes}.")
    for c in preparadas:
        idade = dias(c.get("data"))
        notas.append(f"Preparada e sem envio registrado: {c.get('cargo')}, {c.get('empresa')}"
                     f"{f' (há {idade} dia' + ('s' if idade > 1 else '') + ')' if idade else ''}. Se já enviou, é só avisar o Claude.")
    if notas:
        partes.append(f'<ul class="lista-obs" style="margin-top:12px">{"".join(f"<li>{e(n)}</li>" for n in notas)}</ul>')
    return f"""<section id="fila"><h2>Fila de candidatura</h2>
<p class="sub">Vagas recomendadas que ainda esperam você, na ordem em que o Claude vai sugerir quando você pedir a próxima vaga. Situação em {hoje.strftime("%d/%m/%Y")}.</p>
{"".join(partes)}</section>"""


def gerar(data):
    dados = json.loads((RELATORIOS / f"{data}.json").read_text(encoding="utf-8"))
    vagas = dados.get("vagas") or []
    por_grupo = {g: [v for v in vagas if v.get("grupo") == g] for g, _, _ in GRUPOS}
    for g in por_grupo:
        por_grupo[g].sort(key=lambda v: -float((v.get("notas") or {}).get("pontuacao") or
                                               (v.get("notas") or {}).get("qualidade") or 0))

    cont = dados.get("contagens") or {}
    contadores = [(cont.get("novas", len(vagas)), "vagas novas"), (cont.get("unicas", len(vagas)), "depois de juntar duplicatas")]
    contadores += [(len(por_grupo[g]), titulo) for g, titulo, _ in GRUPOS]
    contadores_html = "".join(f'<div class="contador"><b>{e(n)}</b><span>{e(t)}</span></div>' for n, t in contadores)

    resumo = "".join(f"<p>{e(p)}</p>" for p in str(dados.get("resumo") or "").split("\n") if p.strip())
    corpo = [f"""<header class="topo"><h1>Radar de vagas: {data_br(data)}</h1>
<p>Notas de 0 a 10 para qualidade e match, menos a incerteza, numa pontuação de 0 a 20.</p></header>
<div class="contadores">{contadores_html}</div>
<section id="resumo"><h2>Resumo</h2><div class="resumo">{resumo or '<p class="vazio">Sem resumo.</p>'}</div></section>"""]

    indice = ['<h2>Nesta página</h2><ol><li><a href="#resumo">Resumo</a></li>']
    for g, titulo, sub in GRUPOS:
        lista = por_grupo[g]
        cor = f"var(--{'top' if g == 'top3' else g})"
        sub_indice = ""
        if g != "descartada" and lista:
            sub_indice = "<ol>" + "".join(
                f'<li><a href="#{g}-{i}">{e(v.get("empresa"))}<span class="n">{fmt((v.get("notas") or {}).get("pontuacao"))}</span></a></li>'
                for i, v in enumerate(lista, 1)) + "</ol>"
        indice.append(f'<li><a href="#{g}">{e(titulo)}<span class="n">{len(lista)}</span></a>{sub_indice}</li>')
        if g == "descartada":
            conteudo = tabela_descartadas(lista)
        elif lista:
            conteudo = "".join(cartao(v, i, g).replace('class="vaga"', f'class="vaga" style="--cor:{cor}"', 1)
                               for i, v in enumerate(lista, 1))
        else:
            conteudo = '<p class="vazio">Nenhuma vaga neste grupo hoje.</p>'
        corpo.append(f"""<section id="{g}"><h2><span class="bola" style="background:{cor}"></span>{e(titulo)}</h2>
<p class="sub">{e(sub)}</p>{conteudo}</section>""")

    mercado = dados.get("mercado") or []
    if mercado:
        itens = "".join(
            f"<li><b>{e(m.get('titulo'))}</b>: {e(m.get('texto'))}"
            + (f' <span class="fonte">(fonte: {e(m.get("fonte"))})</span>' if m.get("fonte") else "") + "</li>"
            for m in mercado)
        corpo.append(f"""<section id="mercado"><h2>Retrato do mercado</h2>
<p class="sub">O que se sabe do mercado para o seu objetivo, além das vagas de hoje. Cada item diz a fonte e quantas vagas sustentam a conclusão.</p>
<ul class="lista-obs">{itens}</ul></section>""")
        indice.append('<li><a href="#mercado">Retrato do mercado</a></li>')
    try:
        fila = fila_de_candidatura(data)
    except Exception as erro:  # a fila é um extra: não pode derrubar o relatório
        fila = ""
        print(f"Aviso: a fila de candidatura não foi gerada ({erro}).")
    if fila:
        corpo.append(fila)
        indice.append('<li><a href="#fila">Fila de candidatura</a></li>')

    obs = list(dados.get("observacoes") or [])
    erros = dados.get("fontes_com_erro") or []
    obs.append("Fontes com erro: " + (", ".join(erros) if erros else "nenhuma."))
    corpo.append(f"""<section id="observacoes"><h2>Observações</h2>
<ul class="lista-obs">{"".join(f"<li>{e(o)}</li>" for o in obs)}</ul></section>
<p class="rodape">Gerado pelo radar de vagas a partir de {e(data)}.json. O radar nunca se candidata nem fala com ninguém.</p>""")
    indice.append('<li><a href="#observacoes">Observações</a></li></ol><a class="volta" href="index.html">Todos os relatórios</a>')

    saida = RELATORIOS / f"{data}.html"
    saida.write_text(pagina(f"Radar de vagas {data_br(data)}", "".join(corpo), "".join(indice)), encoding="utf-8")
    return saida


def gerar_indice():
    linhas = []
    for arquivo in sorted(RELATORIOS.glob("????-??-??.json"), reverse=True):
        dados = json.loads(arquivo.read_text(encoding="utf-8"))
        vagas = dados.get("vagas") or []
        conta = {g: sum(1 for v in vagas if v.get("grupo") == g) for g, _, _ in GRUPOS}
        melhores = sorted((v for v in vagas if v.get("grupo") in ("top3", "vale")),
                          key=lambda v: -float((v.get("notas") or {}).get("pontuacao") or 0))[:3]
        destaque = "; ".join(f"{v.get('cargo')}, {v.get('empresa')}" for v in melhores) or "nenhuma vaga acima do corte"
        data = arquivo.stem
        linhas.append(f"""<tr><td><a href="{data}.html"><b>{data_br(data)}</b></a></td>
<td class="num">{(dados.get("contagens") or {}).get("novas", len(vagas))}</td><td class="num">{conta["top3"]}</td>
<td class="num">{conta["vale"]}</td><td class="num">{conta["avaliar"]}</td><td>{e(destaque)}</td></tr>""")
    lacunas = sorted(RELATORIOS.glob("lacunas-*.html"), reverse=True)
    lacunas_html = "".join(f'<li><a href="{a.name}">Análise de lacunas de {data_br(a.stem.replace("lacunas-", "")[:10])}{" (corte " + a.stem.split("-q")[1] + ")" if "-q" in a.stem else ""}</a></li>'
                           for a in lacunas) or '<li class="vazio">Ainda não gerada. Rode analisar_lacunas.py.</li>'
    corpo = f"""<header class="topo"><h1>Radar de vagas</h1>
<p>Um relatório por dia. As notas e os requisitos de cada vaga ficam guardados para a análise de lacunas.</p></header>
<section id="relatorios"><h2>Relatórios</h2><div class="tabela"><table><thead><tr><th>Data</th><th>Novas</th>
<th>Top 3</th><th>Valem a pena</th><th>Avaliar</th><th>Destaques</th></tr></thead>
<tbody>{"".join(linhas) or '<tr><td colspan="6" class="vazio">Nenhum relatório ainda.</td></tr>'}</tbody></table></div></section>
<section id="lacunas"><h2>Análise de lacunas</h2><ul class="lista-obs">{lacunas_html}</ul></section>"""
    indice = '<h2>Radar</h2><ol><li><a href="#relatorios">Relatórios</a></li><li><a href="#lacunas">Análise de lacunas</a></li></ol>'
    (RELATORIOS / "index.html").write_text(pagina("Radar de vagas", corpo, indice), encoding="utf-8")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    RELATORIOS.mkdir(exist_ok=True)
    if len(sys.argv) > 1 and sys.argv[1] in ("-h", "--help"):
        sys.exit("Uso: gerar_relatorio.py [dados/AAAA-MM-DD.json | --indice]")
    if len(sys.argv) > 1 and sys.argv[1] != "--indice":
        print(f"Relatório: {gerar(sys.argv[1])}")
    gerar_indice()
    print(f"Índice: {RELATORIOS / 'index.html'}")


if __name__ == "__main__":
    main()
