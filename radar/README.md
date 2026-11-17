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
4. No dia 1 de cada mês, a tarefa roda também `analisar_lacunas.py`.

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

## Fontes

| Fonte | O que traz | Liga em `config.json` |
|-------|-----------|------------------------|
| Gupy | Portal público com vagas de milhares de empresas brasileiras, a maioria CLT. | `gupy.ativo` |
| LinkedIn | Busca pública de vagas, sem login, por termo e por local (remoto, presencial, híbrido). | `linkedin.ativo` |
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
