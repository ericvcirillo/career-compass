# Formato dos dados do relatório

O agente grava `relatorios/AAAA-MM-DD.json` neste formato e depois roda
`python -I -X utf8 gerar_relatorio.py AAAA-MM-DD`, que gera `relatorios/AAAA-MM-DD.html` e
atualiza `relatorios/index.html`. A análise de lacunas (`analisar_lacunas.py`) lê
todos os JSONs, então notas e requisitos precisam estar preenchidos em todas as
vagas lidas, inclusive nas descartadas. Vaga descartada só pelo título ou pelo
local, sem ler a descrição: `notas` vazio (`{}`), listas de requisitos vazias e o
motivo em `motivo_descarte`. Nunca invente nota para preencher.

```json
{
  "data": "2026-11-10",
  "resumo": "Texto curto falando direto com a pessoa, começando com \"Olá, [nome].\" Diga quantas vagas valem a pena hoje e qual é a melhor, em duas ou três frases.",
  "contagens": {"novas": 42, "unicas": 38},
  "fontes_com_erro": [],
  "observacoes": ["Uma observação por item."],
  "vagas": [
    {
      "grupo": "top3",
      "cargo": "Analista de FP&A Sênior",
      "empresa": "Empresa Exemplo",
      "link": "https://...",
      "fonte": "gupy",
      "funcao": "alvo",
      "local_contrato": "Híbrido em São Paulo (3x por semana), CLT",
      "modelo": "hibrido",
      "moeda": "BRL",
      "ganho": "R$ 9.000 a 11.000 por mês + PLR (da vaga)",
      "multiplo_atual": "cerca de 1,1x a 1,3x o último",
      "notas": {"qualidade": 8, "match": 9, "incerteza": 0.5, "pontuacao": 16.5},
      "justificativas": {
        "qualidade": "uma linha",
        "match": "uma linha",
        "incerteza": "uma linha ou vazio"
      },
      "por_que": "Por que é imperdível ou por que vale (Top 3 e Valem a pena) ou o ponto forte (Avaliar)",
      "por_que_nao_top3": "Só em Valem a pena",
      "atencao": "Riscos",
      "angulo_curriculo": "O que destacar no currículo para esta vaga",
      "motivo_descarte": "Só em descartadas, poucas palavras",
      "requisitos_atende": ["Fechamento mensal e budget", "Excel avançado"],
      "requisitos_nao_atende": [
        {"requisito": "Power BI avançado", "tag": "Power BI", "categoria": "ferramenta", "obrigatorio": false}
      ]
    }
  ]
}
```

## Retrato do mercado (opcional, importante no modo Explorar)

Lista `mercado` no nível de cima do JSON, uma entrada por conclusão:

```json
"mercado": [
  {"titulo": "Faixa salarial do cargo-alvo", "texto": "R$ 6.500 a 8.000 em Campinas; 4 de 11 vagas publicaram faixa.", "fonte": "vagas de hoje + Robert Half 2026"},
  {"titulo": "Concursos", "texto": "Edital da Receita Federal previsto para dez/2026.", "fonte": "site da banca"}
]
```

Cada `texto` diz quantas vagas ou fontes sustentam a conclusão.

## Verificação (obrigatória em Top 3, Valem a pena e Avaliar)

Cada vaga desses grupos leva um objeto `verificacao`, preenchido com o que a
etapa 2 de `perfil.md` encontrou:

```json
"verificacao": {
  "link_direto": "https://empresa.gupy.io/job/...",
  "brasil": "confirmado",
  "brasil_evidencia": "Vaga publicada pela própria empresa, híbrida em São Paulo",
  "salario_fonte": "da vaga",
  "salario_evidencia": "Faixa publicada na descrição",
  "contrato": "CLT",
  "aberta_ha_dias": 6,
  "formulario": [
    {"pergunta": "Possui CRC ativo?", "sua_resposta": "Não", "risco": "alerta"}
  ],
  "empresa": {"legitimidade": "real", "reputacao": "mista", "evidencia": "Glassdoor 3,8 (210 avaliações); demissões em 03/2026", "fonte": "cadastro de 10/12/2026"},
  "sinais_de_golpe": [],
  "observacao": "Verificada em 10/11/2026."
}
```

- **brasil:** use para dizer se o **local e o modelo servem**: `confirmado`
  (servem, com evidência), `incerto` (não dá para saber) ou `bloqueado` (não
  servem; a vaga vai para descartadas).
- **salario_fonte:** `da vaga`, `outras vagas da empresa`, `pesquisa de mercado`,
  `estimado` ou `não informado`.
- **formulario:** só as perguntas eliminatórias (local, disponibilidade, formação,
  registro profissional, anos, idioma, salário), com a resposta verdadeira da
  pessoa (pela bíblia) e o risco: `ok`, `alerta` (pode pesar contra) ou
  `bloqueio` (a resposta verdadeira elimina). Se o formulário não estiver
  visível, deixe a lista vazia e diga isso em `observacao`.
- **empresa:** o que o cadastro (`empresas.json`) ou o agente `checador-empresas`
  disse da empresa: `legitimidade` (real, provavelmente real, incerta, suspeita),
  `reputacao` (boa, mista, ruim, sem informação), `evidencia` com a fonte e, em
  `fonte`, de onde veio ("cadastro de DD/MM/AAAA" ou "checada hoje").
- **sinais_de_golpe:** os sinais que o `verificar.py`, o coletor (sinal
  `possivel_golpe`) ou o `verificador-vagas` acharam e que a leitura confirmou,
  com o trecho. Lista vazia se nenhum. Vaga com golpe confirmado não fica nos
  recomendados: vai para descartadas com o motivo e entra numa linha de
  `observacoes` como alerta.
- Descartadas não levam `verificacao`.

## Repostagens, registro e avisos do coletor

- Vaga com `candidatura` (já está em `candidaturas.json`), ou com `historico` e
  sem nenhuma mudança em relação à avaliação anterior: não vira entrada em
  "vagas". Entra numa linha de `observacoes` ("Repostagens sem mudança: Empresa
  (cargo, grupo anterior em DD/MM); ...").
- Vaga com `historico` em que algo mudou: entrada completa, com as notas novas, o
  mesmo nome de empresa e de cargo da entrada anterior (para substituir a antiga
  na fila e na análise de lacunas) e o que mudou em `atencao` ou `motivo_descarte`.
- `contagens` pode levar `"repostagens": N` (quantas das novas eram repostagens
  ou já estavam no registro).
- `avisos` do coletor (uma busca que falhou, detalhe que não baixou) vão para
  `observacoes`, numa linha só. `erros` vão para `fontes_com_erro`.

A seção "Fila de candidatura" do HTML não vem do JSON: `gerar_relatorio.py` monta
na hora, com os relatórios de todos os dias, `candidaturas.json` e as pastas de
`../vagas/`.

## Valores fechados

- **grupo:** `top3`, `vale`, `avaliar`, `descartada`.
- **funcao:** `alvo` (cargo-alvo), `adjacente` (cargo próximo ou plano B), `outra`.
- **modelo:** `remoto`, `hibrido`, `presencial`, `campo` (atuação externa numa região: representante, MSL, vendedor externo, técnico de campo), `nao-informado`.
- **moeda:** `BRL`, `USD`, `EUR`, `outra`, `nao-informada`.
- **categoria** (requisitos não atendidos): `idioma`, `tecnica`, `ferramenta`,
  `dominio`, `certificacao`, `formacao`, `senioridade`, `experiencia` (tempo ou
  vivência que não se estuda, como "3 anos liderando equipe"), `gestao`, `local`,
  `outro`. Uma tag por coisa: "conduzir pesquisa clínica" (experiencia) e "ler
  estudos clínicos" (tecnica, se resolve com curso) são tags diferentes.
- **fonte:** a do coletor (`gupy`, `linkedin`, ...) ou, para vaga achada nas
  buscas complementares, `web: <site>` (ex.: `web: infojobs`). Vaga da web entra
  no relatório como qualquer outra; se só deu para ler um resumo, isso conta como
  incerteza.

## Regras para os requisitos

- Liste de 3 a 8 requisitos em cada lista, tirados da descrição da vaga (o que ela
  pede de fato), não do que seria bom ter.
- **tag** é um nome curto e padronizado para somar entre dias e vagas. Use sempre o
  mesmo nome para a mesma coisa ("Inglês fluente", "Power BI", "SAP", "CRC ativo",
  "Gestão de pessoas", "5+ anos na função"). Antes de criar uma tag nova, veja as
  já usadas: `python -I -X utf8 analisar_lacunas.py --tags`.
- **obrigatorio:** `true` quando a vaga diz que é obrigatório ou é o centro do
  papel; `false` quando é desejável.
- Descartadas também levam notas e requisitos (pode ser mais curto, de 2 a 4 por
  lista). Vagas de área totalmente diferente podem ter só a nota de qualidade e o
  motivo.
