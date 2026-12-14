# Radar de vagas

Agente diário que procura vagas no perfil da pessoa, dá notas para cada uma
(qualidade da vaga, match com a experiência e um desconto por incerteza), lista os
requisitos que ela preenche e os que não preenche, e gera um relatório em HTML com
resumo, Top 3, vagas que valem a pena, Avaliar e descartadas. Ele não se
candidata a nada.

**Para ler:** abra `relatorios/index.html` no navegador. Ele lista todos os dias e
as análises de lacunas.

**Para configurar:** etapa 4 do kit (`/radar`).

## Como funciona

1. `coletor.py` consulta as fontes ligadas em `config.json`, filtra por cargo e
   local e grava as vagas que ainda não tinham aparecido em
   `dados/novas-AAAA-MM-DD.json`.
2. A tarefa agendada (texto em `tarefa-agendada.md`) roda o coletor, avalia cada
   vaga com as regras de `perfil.md`, verifica as melhores e grava
   `relatorios/AAAA-MM-DD.json` no formato de `formato.md`.
3. `gerar_relatorio.py` transforma o JSON em `relatorios/AAAA-MM-DD.html` e
   atualiza `relatorios/index.html`.
4. Uma vez por mês, a tarefa roda também `analisar_lacunas.py`.

## Fila de candidatura

Vaga recomendada que fica parada fecha. Por isso o radar guarda uma fila: todas as
vagas de Top 3, Valem a pena e Avaliar de qualquer dia, menos as que já estão em
`candidaturas.json` (preparadas, enviadas, puladas, fechadas) e as de empresas com
pasta em `../vagas/`. Todo relatório mostra a fila, e o resumo diz qual é a
próxima.

Para pegar a próxima vaga, é só pedir ao Claude "qual a próxima vaga?" (ou
`/proxima-vaga`). Ele roda `proxima_vaga.py`, confere se a vaga segue aberta e
monta a candidatura. Quando você contar que enviou, pulou ou foi chamada, ele
registra.

## Repostagens

Empresas repostam a mesma vaga com outro número. O coletor compara cada vaga nova
com os relatórios anteriores, com `candidaturas.json` e com `../vagas/`, e marca na
própria vaga o que já se sabe. A tarefa não reavalia o que nada mudou: anota numa
linha das observações.

## Janela do LinkedIn

O coletor busca no LinkedIn as vagas publicadas desde a última coleta, mais um dia
de folga (no mínimo o `janela_dias` do config, no máximo 14 dias). Se o computador
ficou desligado no fim de semana, a segunda-feira cobre os dias perdidos. Para uma
rodada larga, como a primeira, use `--janela-linkedin 30`.

## Análise de lacunas

Cada vaga avaliada, inclusive as descartadas, guarda os requisitos que a pessoa
não preenche, com uma tag padronizada (por exemplo "Inglês fluente", "Power BI",
"SAP"). `analisar_lacunas.py` junta as vagas de alta qualidade do período,
independente do match, e mostra:

- **O que destravaria mais vagas:** requisitos que são a única lacuna obrigatória
  de uma vaga boa. É o estudo com retorno mais rápido.
- **O que mais falta e dá para estudar:** ranking dos requisitos (obrigatório pesa
  mais que desejável).
- **Bloqueios estruturais:** local, senioridade e tempo de experiência, que não se resolvem estudando.
- **Vagas boas que você já alcança:** alta qualidade sem lacuna obrigatória.

Para rodar quando quiser: `python -I -X utf8 analisar_lacunas.py --dias 30 --qualidade 7`

## Empresas, golpes e rodízio

O cadastro `empresas.json` guarda o que o radar já sabe de cada empresa: site,
página de carreiras, se contrata no Brasil e a checagem de reputação (se a empresa
é real e como é trabalhar lá), com a data. A checagem vale 90 dias, então a mesma
empresa não é pesquisada de novo a cada vaga.

- **Checagem:** quem pesquisa é o agente `checador-empresas`, num modelo mais
  barato. A tarefa pergunta ao `empresas.py --checar` quais empresas precisam de
  checagem e grava a resposta com `--juntar`.
- **Golpes:** o coletor e o `verificar.py` marcam sinais de vaga falsa (cobra taxa,
  entrevista só por WhatsApp, e-mail gratuito, pede documento ou dados bancários).
  Golpe confirmado não entra nos recomendados e aparece como alerta.
- **Rodízio:** empresas que não usam um board com API têm a página de carreiras
  aberta de tempos em tempos pelo agente `verificador-vagas`, 5 por dia, as
  conferidas há mais tempo primeiro. As empresas recomendadas nos relatórios
  entram sozinhas no cadastro (`--semear`).

## Fontes

| Fonte | O que traz | Liga em `config.json` |
|-------|-----------|------------------------|
| Gupy | Portal público com vagas de milhares de empresas brasileiras, a maioria CLT. | `gupy.ativo` |
| LinkedIn | Busca pública de vagas, sem login, por termo e por local (remoto, presencial, híbrido). Os termos de uso do LinkedIn proíbem coleta automática: veja "Privacidade" no README principal antes de deixar ligado. | `linkedin.ativo` |
| Empresas-alvo | APIs públicas de Greenhouse, Lever e Ashby das empresas listadas. | `empresas` |
| Agregadores remotos | Himalayas, Remotive, Get on Board, We Work Remotely e Remote OK (vagas remotas internacionais). | `agregadores` |
| Alertas do LinkedIn no Gmail | Opcional. A tarefa lê (só leitura) os alertas por e-mail e roda `--linkedin-ids`. | texto da tarefa |

Os sites mudam sem aviso. Quando uma fonte para de funcionar, o coletor continua
com as outras e lista a que deu erro. Aí é só pedir para o Claude olhar o que
mudou e ajustar o `coletor.py`. A fonte da Gupy usa o portal público, sem
documentação oficial: se ela aparecer com erro na primeira coleta, é o primeiro
lugar para olhar.

## Arquivos

| Arquivo | O que é |
|---------|---------|
| `config.json` | Cargos, locais, fontes, termos de busca e empresas-alvo. |
| `perfil.md` | Objetivo, régua salarial, resumo da pessoa e regras de nota, verificação e decisão. |
| `formato.md` | Formato do JSON do relatório e regras dos requisitos (tags e categorias). |
| `tarefa-agendada.md` | Texto da tarefa diária. |
| `coletor.py` | Coleta. `python -I -X utf8 coletor.py --sem-marcar` testa sem gravar o histórico (grava em `dados/teste-AAAA-MM-DD.json`). |
| `proxima_vaga.py` | Fila de candidatura: a próxima vaga, se ainda está aberta, e o registro de status (`--marcar "<link ou empresa>" --status enviada`). |
| `candidaturas.json` | Registro do que já foi feito com cada vaga recomendada (criado na primeira marcação; fora do git). |
| `empresas.py` | Cadastro de empresas (`empresas.json`): `--checar "A, B"` diz quais precisam de checagem de reputação, `--rodizio 5` lista as páginas de carreira para abrir hoje, `--semear` traz as empresas recomendadas dos relatórios, `--juntar arquivo.json` grava o que os agentes devolveram. |
| `empresas.json` | O cadastro: site, página de carreiras, se contrata no Brasil, legitimidade e reputação com a data da checagem (vale 90 dias). |
| `verificar.py` | Verificação de uma vaga: link direto, descrição completa, salário, perguntas do formulário (Greenhouse, Ashby, Lever) e texto da página para outros sites. |
| `gerar_relatorio.py` | Gera o HTML do dia e o índice a partir do JSON. |
| `analisar_lacunas.py` | Análise de lacunas. `--tags` lista as tags de requisito já usadas. |
| `vistas.json` | Vagas já vistas nos últimos 120 dias, para não repetir (criado na primeira coleta). |
| `dados/` | Coletas brutas do dia. |
| `relatorios/` | Um JSON e um HTML por dia, o índice e as análises de lacunas. |

Todos os scripts usam só a biblioteca padrão do Python 3.

## Relatórios

| Data | Relatório |
|------|-----------|
