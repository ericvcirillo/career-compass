"""Análise de lacunas: o que estudar para ter acesso às melhores vagas.

Lê todos os relatorios/AAAA-MM-DD.json, fica com as vagas de alta qualidade
(independente do match) e soma os requisitos que a pessoa não preenche.

Uso:
    python analisar_lacunas.py                      últimos 30 dias, qualidade 7 ou mais
    python analisar_lacunas.py --dias 60 --qualidade 8
    python analisar_lacunas.py --tags               lista as tags já usadas (para padronizar)

Saída: relatorios/lacunas-AAAA-MM-DD.html (e atualiza o índice).
"""

import argparse
import datetime as dt
import json
import sys
from collections import defaultdict
from html import escape
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))  # funciona também com python -I
import gerar_relatorio as g  # noqa: E402

RELATORIOS = g.RELATORIOS
# Lacunas que não se resolvem estudando: ficam fora de "o que estudar".
ESTRUTURAIS = {"local", "senioridade", "experiencia"}


def carregar(dias):
    limite = (dt.date.today() - dt.timedelta(days=dias)).isoformat()
    vagas, datas = [], []
    for arquivo in sorted(RELATORIOS.glob("????-??-??.json")):
        if arquivo.stem < limite:
            continue
        datas.append(arquivo.stem)
        for v in json.loads(arquivo.read_text(encoding="utf-8")).get("vagas") or []:
            v["_data"] = arquivo.stem
            vagas.append(v)
    return vagas, datas


def lacunas_de(v):
    saida = []
    for r in v.get("requisitos_nao_atende") or []:
        if isinstance(r, str):
            r = {"requisito": r}
        tag = (r.get("tag") or r.get("requisito") or "").strip()
        if tag:
            saida.append({**r, "tag": tag})
    return saida


def chave_vaga(v):
    return f"{(v.get('empresa') or '').lower()}|{(v.get('cargo') or '').lower()}"


def analisar(vagas, qualidade_min):
    # A mesma vaga pode reaparecer em dias diferentes: conta uma vez, a mais recente.
    unicas = {}
    for v in vagas:
        if v.get("requisitos_atende") or v.get("requisitos_nao_atende"):  # só vaga lida de verdade
            unicas[chave_vaga(v)] = v
    boas = [v for v in unicas.values() if float((v.get("notas") or {}).get("qualidade") or 0) >= qualidade_min]
    if not boas and unicas:
        # Mercado que paga abaixo do mínimo ou pessoa autônoma: nenhuma vaga chega ao corte.
        # Em vez de sair vazio, lê o mercado inteiro e diz isso no relatório.
        print(f"Nenhuma vaga com qualidade {qualidade_min} ou mais: análise feita com todas as {len(unicas)} vagas avaliadas.")
        boas = list(unicas.values())

    por_tag = defaultdict(lambda: {"obrigatorio": 0, "desejavel": 0, "unica": 0, "categoria": "", "vagas": [],
                                   "vagas_obrig": [], "vagas_unica": [], "qualidade": []})
    for v in boas:
        lac = lacunas_de(v)
        obrigatorias = {l["tag"] for l in lac if l.get("obrigatorio")}
        for l in lac:
            item = por_tag[l["tag"]]
            item["categoria"] = item["categoria"] or l.get("categoria") or "outro"
            item["obrigatorio" if l.get("obrigatorio") else "desejavel"] += 1
            if l.get("obrigatorio") and obrigatorias == {l["tag"]}:
                item["unica"] += 1
                item["vagas_unica"].append(v)
            if l.get("obrigatorio"):
                item["vagas_obrig"].append(v)
            item["vagas"].append(v)
            item["qualidade"].append(float((v.get("notas") or {}).get("qualidade") or 0))

    # Peso: obrigatório vale 1, desejável 0,4, e ser a única lacuna da vaga vale mais 1.
    ranking = sorted(por_tag.items(), key=lambda kv: -(kv[1]["obrigatorio"] + 0.4 * kv[1]["desejavel"] + kv[1]["unica"]))
    por_categoria = defaultdict(int)
    for tag, item in por_tag.items():
        por_categoria[item["categoria"]] += item["obrigatorio"]
    sem_lacuna = [v for v in boas if v.get("grupo") not in ("descartada", "descartadas")
                  and not any(l.get("obrigatorio") for l in lacunas_de(v))]
    return boas, ranking, sorted(por_categoria.items(), key=lambda kv: -kv[1]), sem_lacuna


def gerar_html(boas, ranking, categorias, sem_lacuna, datas, qualidade_min):
    e = g.e
    hoje = dt.date.today().isoformat()
    periodo = f"{g.data_br(datas[0])} a {g.data_br(datas[-1])}" if datas else "sem relatórios"
    total = max(len(boas), 1)
    estudaveis = [(t, i) for t, i in ranking if i["categoria"] not in ESTRUTURAIS]
    estruturais = [(t, i) for t, i in ranking if i["categoria"] in ESTRUTURAIS]

    linhas = []
    for tag, item in estudaveis[:30]:
        exemplos = sorted(item["vagas"], key=lambda v: -float((v.get("notas") or {}).get("qualidade") or 0))[:4]
        exemplos_html = "; ".join(f"{e(v.get('cargo'))}, {e(v.get('empresa'))}" for v in exemplos)
        media = sum(item["qualidade"]) / len(item["qualidade"])
        linhas.append(f"""<tr><td><b>{e(tag)}</b><br><span class="tag">{e(g.CATEGORIAS.get(item["categoria"], item["categoria"]))}</span></td>
<td class="num">{item["obrigatorio"]}</td><td class="num">{item["desejavel"]}</td><td class="num">{item["unica"]}</td>
<td class="num">{round(100 * item["obrigatorio"] / total)}%</td><td class="num">{g.fmt(media)}</td><td>{exemplos_html}</td></tr>""")

    destravam = [(t, i) for t, i in estudaveis if i["unica"]][:8]
    destravam_html = "".join(
        f"<li><b>{e(t)}</b>: é a única lacuna obrigatória em {i['unica']} das vagas analisadas, como "
        + "; ".join(f"{e(v.get('cargo'))}, {e(v.get('empresa'))}" for v in i["vagas_unica"][:3]) + ".</li>"
        for t, i in destravam) or '<li class="vazio">Nenhuma vaga com uma lacuna só no período.</li>'

    estruturais_html = "".join(
        f"<li><b>{e(t)}</b>: obrigatório em {i['obrigatorio']} vaga(s) boa(s), como "
        + "; ".join(f"{e(v.get('cargo'))}, {e(v.get('empresa'))}" for v in i["vagas_obrig"][:3]) + ".</li>"
        for t, i in estruturais) or '<li class="vazio">Nenhum no período.</li>'
    cat_html = "".join(f'<div class="contador"><b>{n}</b><span>{e(g.CATEGORIAS.get(c, c))}</span></div>' for c, n in categorias)
    sem_html = "".join(f"<li>{e(v.get('cargo'))}, {e(v.get('empresa'))} (qualidade {g.fmt((v.get('notas') or {}).get('qualidade'))}, "
                       f"{g.data_br(v['_data'])})</li>" for v in sem_lacuna) or '<li class="vazio">Nenhuma.</li>'

    corpo = f"""<header class="topo"><h1>Análise de lacunas</h1>
<p>Vagas de qualidade {g.fmt(qualidade_min)} ou mais, independente do match, de {periodo}. Cada vaga conta uma vez.</p></header>
<div class="contadores"><div class="contador"><b>{len(boas)}</b><span>vagas analisadas</span></div>
<div class="contador"><b>{len(sem_lacuna)}</b><span>sem lacuna obrigatória</span></div>
<div class="contador"><b>{len(estudaveis)}</b><span>lacunas que dá para estudar</span></div></div>
<section id="destravam"><h2>O que destravaria mais vagas</h2>
<p class="sub">Requisitos que, sozinhos, separam você de uma vaga boa. É o estudo com retorno mais rápido.</p>
<ul class="lista-obs">{destravam_html}</ul></section>
<section id="ranking"><h2>O que mais falta e dá para estudar</h2>
<p class="sub">Ordem: obrigatório vale 1, desejável 0,4 e ser a única lacuna da vaga vale mais 1.</p>
<div class="tabela"><table><thead><tr><th>Requisito</th><th>Obrigatório</th><th>Desejável</th><th>Única lacuna</th>
<th>% das vagas boas</th><th>Qualidade média</th><th>Exemplos</th></tr></thead>
<tbody>{"".join(linhas) or '<tr><td colspan="7" class="vazio">Sem dados no período.</td></tr>'}</tbody></table></div></section>
<section id="estruturais"><h2>Bloqueios que não se resolvem estudando</h2>
<p class="sub">Local, fuso e anos de experiência. Servem para saber que tipo de vaga evitar.</p>
<ul class="lista-obs">{estruturais_html}</ul></section>
<section id="categorias"><h2>Por categoria</h2><p class="sub">Quantas vezes cada tipo de requisito obrigatório apareceu.</p>
<div class="contadores">{cat_html or '<p class="vazio">Sem dados.</p>'}</div></section>
<section id="acessiveis"><h2>Vagas boas que você já alcança</h2>
<p class="sub">Alta qualidade e nenhum requisito obrigatório faltando.</p><ul class="lista-obs">{sem_html}</ul></section>
<p class="rodape">Gerado em {g.data_br(hoje)} por analisar_lacunas.py a partir de {len(datas)} relatório(s).</p>"""
    indice = """<h2>Nesta página</h2><ol><li><a href="#destravam">O que destravaria mais vagas</a></li>
<li><a href="#ranking">O que mais falta</a></li><li><a href="#estruturais">Bloqueios estruturais</a></li><li><a href="#categorias">Por categoria</a></li>
<li><a href="#acessiveis">Vagas que você já alcança</a></li></ol><a class="volta" href="index.html">Todos os relatórios</a>"""
    sufixo = "" if qualidade_min == 7 else f"-q{g.fmt(qualidade_min)}"
    saida = RELATORIOS / f"lacunas-{hoje}{sufixo}.html"
    saida.write_text(g.pagina("Análise de lacunas", corpo, indice), encoding="utf-8")
    g.gerar_indice()
    return saida


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    p.add_argument("--dias", type=int, default=30)
    p.add_argument("--qualidade", type=float, default=7)
    p.add_argument("--tags", action="store_true")
    a = p.parse_args()
    vagas, datas = carregar(3650 if a.tags else a.dias)
    if a.tags:
        contagem = defaultdict(int)
        for v in vagas:
            for l in lacunas_de(v):
                contagem[(l["tag"], l.get("categoria") or "outro")] += 1
        for (tag, cat), n in sorted(contagem.items(), key=lambda kv: -kv[1]):
            print(f"{n:4d}  {tag}  [{cat}]")
        return
    boas, ranking, categorias, sem_lacuna = analisar(vagas, a.qualidade)
    saida = gerar_html(boas, ranking, categorias, sem_lacuna, datas, a.qualidade)
    print(f"{len(boas)} vagas de qualidade {a.qualidade} ou mais em {len(datas)} relatório(s). Análise: {saida}")
    for tag, item in ranking[:10]:
        print(f"  {tag}: obrigatório em {item['obrigatorio']}, desejável em {item['desejavel']}, única lacuna em {item['unica']}")


if __name__ == "__main__":
    main()
