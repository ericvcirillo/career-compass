# Perfil e regras de triagem do radar de vagas

O agente lê este arquivo antes de avaliar as vagas. Ele é preenchido na etapa 4
(`/radar`) a partir da bíblia e ajustado com o tempo. Tudo que está entre
colchetes é para preencher; as regras gerais já valem como estão.

## Objetivo

`[Em 3 a 5 linhas: o que a pessoa busca agora, com que urgência e o que conta
como uma vaga boa. Ex.: "Recolocação como Analista Financeiro Pleno ou Sênior
nos próximos 2 meses. Prioridade: CLT com salário pelo menos igual ao último.
Aceita PJ se o líquido compensar. Remoto ou híbrido em São Paulo."]`

**Prazo:** `[ex.: quer estar trabalhando até março]`. Quanto mais curto o prazo,
mais o radar aceita vagas "boas o bastante" em vez de só as ideais.

## Régua salarial

Fonte: bíblia, parte 6. Compare sempre na mesma base (bruto mensal CLT) e escreva
no relatório a comparação com o último salário (ex.: "cerca de 1,2x o último").

- **Último salário:** `[R$ X bruto por mês + principais benefícios]`
- **Mínimo aceitável:** `[R$ Y bruto por mês]`
- **Alvo:** `[R$ Z bruto por mês]`

Conversões (estimativas, diga sempre que são estimativas):

- **PJ para CLT equivalente:** um PJ precisa de cerca de 1,3 a 1,5 vez o bruto CLT
  para empatar, porque não tem 13º, férias pagas, FGTS nem benefícios. Use 1,4
  como padrão.
- **Dólar ou euro como contractor (se a pessoa mira vagas de fora):** líquido
  mensal = bruto mensal x câmbio x 0,85. Use a cotação do dia se aparecer numa
  busca; senão, diga qual cotação usou.
- **Sem faixa na vaga:** estime pelo mercado (outras vagas da empresa, Glassdoor,
  pesquisas salariais) e diga a fonte. Estimativa nunca sustenta Top 3 sozinha.

| Faixa | Comparação com o último | Nota de ganho |
|-------|--------------------------|---------------|
| Abaixo do mínimo | menor que o mínimo | descartar, salvo motivo forte escrito |
| Ok | entre o mínimo e o último | baixa |
| Igual ou melhor | 1x a 1,2x | média |
| Salto | 1,2x ou mais | alta |

**Tipo de renda e régua certa:**
- **CLT:** como acima.
- **PJ:** converta o último para base CLT antes de comparar (dividir por 1,4).
  Se o último em base CLT ficar abaixo do mínimo, a régua usa o mínimo como
  piso e a faixa de mercado como referência, não o último.
- **Autônomo** (hora, projeto, consultório): compare valor por hora ou por
  projeto com a faixa de mercado da atividade; vaga CLT só entra se ela aceitar
  CLT.
- **Servidor:** compare também estabilidade e previdência; diga quanto um CLT
  precisa pagar para empatar (estimativa, com a conta).
- **Último salário com mais de 2 anos ou mudança de área:** a referência é a
  faixa de mercado do cargo-alvo (duas fontes), não o último.

**Mínimo acima do último** (quem quer subir): as faixas da tabela passam a ser
abaixo do mínimo (descartar, salvo motivo forte escrito), do mínimo ao alvo
(média) e acima do alvo (alta). Reescreva a tabela acima com os valores dela.

**Faixa de mercado** (preencha com as fontes): `[cargo-alvo: R$ X a Y (fontes);
plano B: R$ X a Y (fontes)]`

## Fontes complementares

Buscas na web que a tarefa diária repete (ex.: "vagas supervisor de produção
São Bernardo do Campo site:indeed.com.br", site de carreiras de empresas-alvo,
editais de concurso). `[preencher na etapa 4]`

Sites de carreira de empresas-alvo não precisam ficar aqui: vão para o cadastro
`empresas.json` e entram no rodízio (ver "Empresas e sinais de golpe").

## Quem é a pessoa (resumo)

`[6 a 10 linhas tiradas da bíblia: cargo e área, anos de experiência, empresas,
domínios fortes, ferramentas, idiomas com nível real, cidade. Fonte completa:
../biblia/biblia.md]`

## Nota 1: qualidade da vaga (0 a 10)

O que a vaga oferece frente ao objetivo. Some os critérios e explique em uma linha.
Quando um dado não estiver na vaga, estime e escreva "estimado".

| Critério | Peso | Como avaliar |
|----------|------|--------------|
| Ganho | 4 | Pela régua acima. Salto = 4. Igual ou melhor = 3. Ok = 1,5. Sem faixa: estimativa de mercado, no máximo 3. |
| Modelo e local | 2 | `[Ex.: remoto = 2; híbrido em São Paulo = 1,5; presencial em São Paulo = 1; outra cidade = 0.]` |
| Empresa | 2 | Boa reputação para trabalhar e financeiramente sólida = 2. Média ou reputação mista = 1,5. Pequena ou desconhecida = 1. Consultoria ou agência com cliente não revelado = 0,5. |
| Carreira | 2 | Cargo-alvo no nível certo = 2. Cargo próximo que desenvolve o caminho = 1,5. Plano B = 1. Função distante = 0,5. |

## Nota 2: match com a experiência (0 a 10)

Quanto a experiência da pessoa cobre o que a vaga pede. Comece em 10, aplique os
descontos e depois os bônus, sem passar de 10. Explique os principais descontos.

`[Escreva as regras a partir da bíblia. Exemplos do formato:]`

- **Função:** `[cargos que ela cobre bem: sem desconto. Cargos próximos: -1.
  Cargos que pedem outra base: -3.]`
- **Setor ou domínio:** `[setores onde ela tem experiência: +1 ou +2. Setores novos
  mas parecidos: sem desconto. Setores muito diferentes: -2.]`
- **Ferramentas e conhecimentos obrigatórios** que ela não tem:
  `[ex.: SAP obrigatório: -2; Excel avançado ela tem: sem desconto]`.
- **Certificação ou registro obrigatório** que ela não tem (CRC, CREA, OAB, CPA,
  PMP etc.): -2 a -4, conforme a vaga.
- **Senioridade:** um nível acima do dela: -1. Dois níveis acima: -3. Um nível
  abaixo: -1 (e pesa na qualidade). Gestão de pessoas obrigatória sem ela ter
  gerido: -3.
- **Idioma:** `[ex.: inglês fluente obrigatório e ela tem intermediário: -3;
  espanhol obrigatório: -4.]`
- **Formação obrigatória** que ela não tem: -2.
- **Local:** exige morar fora da área aceita ou fora do Brasil: descartar.

## Incerteza (0 a 4, desconta da pontuação)

Cada dúvida que pode derrubar a vaga faz ela cair no ranking. Some e limite a 4.

| Dúvida | Desconto |
|--------|----------|
| Não dá para saber se o local ou o modelo servem | 2 |
| Consultoria ou agência com cliente não revelado | 1 |
| Salário não informado (precisou estimar) | 0,5 |
| Modelo de trabalho (remoto, híbrido, presencial) não informado | 0,5 |
| Só aparece em cópia de terceiro (agregador), sem o post da própria empresa | 0,5 |
| Publicada há mais de 30 dias | 0,5 |
| Empresa sem reputação verificável | 0,5 |

## Pontuação final e ranking

**Pontuação = qualidade + match - incerteza** (de 0 a 20). Ordene todos os grupos
por ela.

**Desempate:** cargo-alvo na frente de cargo próximo; depois, maior ganho; depois,
menor incerteza.

## Como analisar: duas etapas

O radar não precisa ser rápido. Precisa não perder vaga boa e não fazer a pessoa
perder tempo com vaga ruim.

**Etapa 1, triagem ampla.** Leia a descrição inteira de cada vaga (o coletor guarda
até 12 mil caracteres; os requisitos costumam vir no fim). Descarte só com motivo
concreto lido na vaga (outra área, local que não serve, nível muito acima ou
abaixo, requisito que a lei ou a profissão exige e ela não tem, como registro
de classe ou formação obrigatória). Outro requisito obrigatório que ela não tem
não descarta: entra com o desconto da Nota 2 e a vaga fica no máximo em Avaliar.
Na dúvida, a vaga vai para a etapa 2: é melhor verificar uma a mais do que perder
uma boa.

**Etapa 2, verificação.** Toda vaga que for para Top 3, Valem a pena ou Avaliar
passa por esta lista antes de entrar no relatório:

1. **Abra a vaga original.** Para Greenhouse, Ashby ou Lever, rode
   `python -I -X utf8 verificar.py --url <link>`. Para vaga de agregador ou do LinkedIn,
   tente `python -I -X utf8 verificar.py --empresa "<Empresa>" --cargo "<cargo>"`. Para
   Gupy e outros sites, use `python -I -X utf8 verificar.py --url <link>`; se a página
   não abrir ou vier sem texto, mande o link ao agente `verificador-vagas`.
2. **Link direto:** use o link do site da própria empresa (ou da página dela na
   Gupy) sempre que existir.
3. **Ainda aberta?** Vaga encerrada vai para descartadas com esse motivo.
4. **Local e modelo:** confirme na descrição completa.
5. **Requisitos:** releia os obrigatórios e refaça as listas de requisitos
   atendidos e não atendidos.
6. **Salário:** da vaga; senão, de outras vagas da empresa; senão, pesquisa de
   mercado, dizendo a fonte.
7. **Formulário:** se der para ver, compare as perguntas eliminatórias com as
   respostas verdadeiras da pessoa (pela bíblia).
8. **Empresa:** rode `python -I -X utf8 empresas.py --checar "<Empresa>"`. Se a
   checagem guardada valer (até 90 dias), use; senão, mande a empresa ao agente
   `checador-empresas` e grave a resposta no cadastro (ver "Empresas e sinais de
   golpe" abaixo).
9. **Golpe:** leia os sinais de golpe do `verificar.py` e do coletor
   (`possivel_golpe`). Confirmado na leitura, a vaga é descartada com o motivo.
10. Refaça as notas e preencha `verificacao` no JSON (ver `formato.md`).

## Empresas e sinais de golpe

O cadastro `empresas.json` (mantido por `empresas.py`) guarda o que já se sabe de
cada empresa: site, página de carreiras, se contrata no Brasil e a checagem de
reputação, com a data. A checagem vale 90 dias, então a mesma empresa não é
pesquisada de novo a cada vaga. O coletor traz o que o cadastro sabe para a vaga,
no campo `empresa_cadastro`.

Como usar a checagem nas notas:

- **Legitimidade `suspeita`**, ou vaga com sinal de golpe confirmado (cobra taxa ou
  compra de kit, entrevista só por WhatsApp ou Telegram, e-mail gratuito em vez do
  domínio da empresa, pede documento ou dados bancários antes da entrevista,
  promessa de ganho fácil): não recebe nota. Vai para descartadas com o motivo
  "possível golpe" e entra numa linha de alerta nas observações. Golpe de vaga é
  comum, principalmente em anúncios de agregador e de rede social.
- **Legitimidade `incerta`** ou vaga `não confirmada` no site da empresa: incerteza
  +1 e no máximo Avaliar.
- **Reputação `ruim`** com muitas avaliações: desconte na qualidade e diga em
  `atencao`. `mista`: só em `atencao`. Nunca desconte por meia dúzia de
  avaliações; diga quantas são.

**Rodízio dos sites de carreira.** Empresas que o coletor não cobre (não usam um
board com API) têm a página de carreiras aberta de tempos em tempos:
`empresas.py --rodizio 5` diz quais abrir hoje, as conferidas há mais tempo
primeiro. A tarefa diária manda essas páginas ao agente `verificador-vagas`. Para
pôr uma empresa no rodízio, acrescente-a ao cadastro (ou peça ao Claude) com a
página de carreiras; `"vigiar": false` tira, `"vigiar": true` força.

## Decisão

`[Calibre os números com a pessoa na etapa 4. Os valores abaixo são um ponto de
partida.]`

- **Top 3 (de 0 a 3 vagas):** cargo-alvo, qualidade 8 ou mais, match 8 ou mais,
  incerteza de no máximo 1, verificada, ainda aberta e com salário publicado
  (salário estimado não basta para Top 3; no máximo Valem a pena). São as que ela não pode
  deixar de aplicar. Dia sem nenhuma é normal.
- **Valem a pena aplicar (até `[8]`):** pontuação 13 ou mais, qualidade 6 ou mais e
  match 6 ou mais, verificada.
- **Avaliar (até 8):** pontuação 10 ou mais com um ponto forte claro, ou que
  depende de um dado que falta (salário, modelo, local).
- **Ganho estimado abaixo do mínimo:** no máximo Avaliar, com o alerta escrito.
- **Descartar:** o resto, com o motivo em poucas palavras (o motivo de verdade,
  não "local ou requisito não serve").

Antes de gravar o relatório, confira cada vaga contra estas regras. Exceção só
com o motivo escrito em `atencao`.

## Repostagens e vagas já trabalhadas

O coletor compara cada vaga nova com os relatórios anteriores, com
`candidaturas.json` e com as pastas de `../vagas/`, e grava o resultado na
própria vaga (em `dados/novas-AAAA-MM-DD.json`). Use esses campos antes de dar
nota:

| Campo | O que significa | O que fazer |
|-------|-----------------|-------------|
| `candidatura` | A pessoa já preparou, enviou ou pulou esta vaga (status e data). | Não entra no ranking nem vira entrada nova. Uma linha em observações. Só fale dela no resumo se algo importante mudou (requisito novo, salário publicado). |
| `pasta_em_vagas` | A empresa tem pasta em `../vagas/` (candidatura feita ou processo em andamento). O nome da pasta diz o cargo. | Se é a mesma vaga, não entra no ranking. Se é outro cargo da mesma empresa, avalie normalmente e cite a pasta no resumo (às vezes é melhor falar com quem já conduz o processo do que se candidatar de novo). |
| `historico` | A empresa já teve uma vaga com o mesmo cargo (ou quase) avaliada. Traz data, grupo, pontuação e motivo. | Compare com a avaliação anterior (o relatório daquele dia tem a entrada completa). Se for a mesma vaga e nada mudou, não grave de novo: junte todas numa linha de observações ("Repostagens sem mudança: ..."). Se a anterior estava recomendada, rode `verificar.py` de novo antes de concluir que nada mudou. Se algo mudou (local, requisitos, salário, formulário), avalie do zero e diga o que mudou. |
| `outras_vagas_da_empresa` | A empresa já apareceu com outro cargo. | Só contexto: o que já se sabe sobre local, salário e contrato dessa empresa. |

Repostagem sem mudança não vira entrada nova porque a fila de candidatura e a
análise de lacunas ficam com a entrada mais recente de cada vaga (uma entrada curta
apagaria a avaliação completa), e porque o relatório do dia deve mostrar só o que
é novo. A comparação é por nome de empresa e cargo, então pode haver falso
positivo; na dúvida, avalie como vaga nova.

## Lições dos processos reais

Leia `../vagas/README.md` (painel e lições) antes de avaliar. Empresa com
processo em andamento não entra no ranking: cite no resumo, dizendo a etapa.

Lições gerais que já valem:

- **Descrição cortada engana.** Agregadores e cópias de terceiros cortam a
  descrição e erram o salário. Antes de recomendar, leia a vaga no site da
  própria empresa.
- **"Remoto" nem sempre é remoto para o Brasil inteiro.** Algumas vagas remotas
  exigem morar perto de um escritório, ou numa lista de países. Confira antes de
  dar nota.
- **Vaga aberta há muito tempo** (mais de 45 dias) pode ser banco de talentos.
  Conta como incerteza e entra na observação.
- **Requisito obrigatório é filtro de verdade.** Quando a vaga diz que o centro
  do papel é algo que a pessoa não tem (um tipo de experiência, uma linguagem,
  um registro), é quase sempre esse o motivo da recusa, por melhor que seja a
  preparação. Desconte no match e diga isso em `atencao`.
- **Vaga recomendada que fica parada fecha.** A fila de candidatura existe para
  isso: o resumo de todo dia diz qual é a próxima da fila.

`[Acrescente aqui as lições de cada processo real, com a empresa entre parênteses.]`

## Empresas que não servem

Descarte direto, com o motivo.

| Empresa | Motivo | Conferido em |
|---------|--------|--------------|
| `[ex.: empresa de onde ela saiu, se ela não quiser voltar]` | | |

## Regras de conduta

- Nunca se candidatar, mandar mensagem, publicar ou entrar em conta de ninguém.
- Não abrir o LinkedIn logado nem sites que pedem login: só as fontes públicas do
  coletor, o `verificar.py` e buscas na web para checar empresa e salário.
- O relatório fica só nesta pasta.
