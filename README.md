# Career Compass

**Your career, told once.** A Claude Code workflow that interviews you about
everything you've done, shows where you really stand, maps the job market
against your goals and tells you what to learn next. Resumes and applications
included, with nothing made up about you.

> The workflow itself speaks Brazilian Portuguese and the job radar ships with
> Brazilian sources (Gupy, LinkedIn and others). It is plain Markdown and Python,
> so adapting it to another language or market is a matter of editing the files.
> [Guia completo em português ↓](#português)

## How it works

1. **Where you are.** A guided interview, one question at a time, by voice if you
   like, turns your history (companies, deliveries, numbers, decisions) into a
   single document: your career bible. Reading your whole story at once tends to
   surface skills you use without noticing and a level your title doesn't show yet.
2. **Where you want to go.** The bible ends with goals in measurable terms: role,
   field, pay range, location, timeframe.
3. **What the market says.** A daily job radar collects openings that match those
   goals, scores each one and, once a month, runs a **skill-gap analysis**: the
   requirements that keep showing up in the best openings and that you don't
   meet yet. That becomes your study list.
4. **When it's time to move.** An application queue that keeps the best
   openings from being forgotten, tailored resume (HTML/PDF, PT and EN), LinkedIn
   rewrite, form answers and cover letter per opening. All generated from the
   bible. Every employer gets a legitimacy and reputation check (cached for 90
   days) and postings with scam signs are flagged, not recommended.
5. **Interview prep that goes past the usual.** A long-form study article built
   to be read on a phone, a crash course when the role needs a field you don't
   know, real stories ready with the numbers you actually have, a small proof
   project for your main weakness, phone practice and an optional audiobook.
   With the interviewer's consent, conversations can be recorded, transcribed
   locally and analyzed for the next round.

## Design principles

- **One source of truth.** Every output comes from the bible, so resume, LinkedIn
  and site never contradict each other.
- **Never invent.** No metric, title or tool that you didn't state. Gaps are
  marked `[A CONFIRMAR]` instead of filled in.
- **Scripts for precision, AI for judgment.** Collecting, filtering and verifying
  openings is Python; reading, scoring and writing is Claude.
- **You stay in control.** It never applies, sends messages or logs into your
  accounts. It prepares; you send.
- **Private by default.** Everything lives in this folder on your machine. Goals,
  salary and personal documents never reach a public output.

## Requirements

- [Claude Code](https://claude.com/claude-code) (desktop app or CLI).
- Python 3 for the job radar (standard library only). Audio and transcription
  are optional and need `edge-tts`, `ffmpeg` and `faster-whisper`.

## Quick start

```bash
git clone https://github.com/<your-user>/career-compass.git
```

Open the folder in Claude Code and type `/comecar`.

---

## Português

**Sua carreira, contada uma vez.** Esta pasta transforma o Claude num assistente
de carreira. Você conversa com ele (pode ser falando), ele organiza a sua
história profissional e, a partir dela, te ajuda a enxergar onde você está, a
definir para onde quer ir e a entender o que o mercado pede. Quando for a hora
de mudar de emprego, ele monta o material de cada candidatura.

Serve tanto para quem está procurando vaga agora quanto para quem só quer
entender a própria carreira e planejar o próximo passo. E serve para qualquer
área: o Claude adapta a entrevista, o currículo e o radar às convenções da sua
profissão (registro de classe, Lattes, portfólio, CNH, concurso), não só ao
mundo corporativo.

## O que você vai ter no final

- **Bíblia de carreira:** um documento com tudo da sua trajetória (empresas,
  entregas, números, competências, objetivos). É a fonte de verdade de todo o
  resto, então você só conta a sua história uma vez. Ler tudo junto costuma
  mostrar coisas que você não via: competências que usa sem perceber, um nível
  acima do seu cargo, um padrão no que você faz melhor.
- **Objetivos:** onde você quer estar daqui a 1 a 3 anos, em termos concretos.
- **Radar de mercado:** uma tarefa que roda todo dia, procura vagas alinhadas ao
  seu objetivo (Gupy, LinkedIn e outras fontes) e dá nota para cada uma. Uma vez
  por mês ele faz a **análise de lacunas**: os requisitos que aparecem nas
  melhores vagas e que você ainda não cobre. Essa é a sua lista do que estudar.
  Ele não se candidata a nada. As fontes cobrem bem empresas privadas; para
  concurso público ou áreas com sites próprios, o Claude complementa com busca
  na web.
- **Currículo base** em PDF (e em inglês, se fizer sentido para você).
- **LinkedIn revisado:** título, Sobre, experiências e competências, prontos para
  copiar e colar.
- **Fila de candidatura:** as vagas boas de todos os dias numa fila só. Você
  pede "qual a próxima vaga?" e o Claude confere se ela ainda está aberta e
  monta a candidatura. Nada de vaga boa esquecida.
- **Candidaturas:** você escolhe uma vaga (ou pega a próxima da fila) e recebe o
  currículo adaptado, a carta e as respostas do formulário.
- **Preparação de entrevista** para cada processo:
  - um **artigo de estudo** bom de ler no celular, com a empresa, o cargo, onde
    você encaixa e as respostas prontas para os seus pontos fracos;
  - um **estudo do zero** quando a vaga pede um assunto que você não domina;
  - os seus **casos prontos**, com detalhe e números verdadeiros;
  - um **case de prova** para a sua principal fraqueza, mesmo quando a empresa
    não pede (é o que mais impressiona);
  - **treino pelo celular** com o Claude e, se quiser, um **audiobook** para
    ouvir no trajeto;
  - **gravação e análise** de cada conversa (com o consentimento do
    entrevistador), para melhorar de uma etapa para a outra.
- **Site pessoal** (opcional, só se fizer sentido na sua área).

## Do que você precisa

- O [Claude Code](https://claude.com/claude-code), de preferência no app desktop
  do Claude.
- Tempo para a entrevista da bíblia: umas 1 a 2 horas no total. Dá para dividir
  em vários dias; o Claude salva o progresso e retoma de onde parou.
- Python 3 para o radar (sem bibliotecas extras). O Claude te ajuda a instalar
  se precisar. O áudio e a transcrição de gravações são opcionais e pedem duas
  instalações a mais, que o Claude também faz com você.
- Se tiver, o seu currículo antigo e o PDF do seu LinkedIn (no seu perfil:
  **Mais > Salvar como PDF**). Coloque na pasta `entrada/`. Isso encurta
  bastante a entrevista.

## Como começar

1. Baixe esta pasta: botão **Code > Download ZIP** no GitHub (ou `git clone`) e
   descompacte onde quiser, por exemplo `Documentos\carreira`.
2. No app do Claude, abra o Claude Code com esta pasta.
3. Escreva **`/comecar`** (ou "Leia o CLAUDE.md e vamos começar").

Daí em diante é conversa. O Claude faz uma pergunta de cada vez.

**Dica: responda falando.** Clique no microfone do app do Claude, ou use
**Windows + H** para ditar em qualquer lugar do Windows. Pode falar solto, fora
de ordem, do jeito que vier: o Claude organiza e te mostra o resumo para você
corrigir.

## As etapas

| # | Etapa | Atalho | O que sai |
|---|-------|--------|-----------|
| 0 | Boas-vindas e organização | `/comecar` | Pasta pronta e o plano |
| 1 | Bíblia de carreira | `/biblia` | `biblia/biblia.md` |
| 2 | Currículo base | `/curriculo` | `curriculo/` (HTML e PDF) |
| 3 | LinkedIn | `/linkedin` | `linkedin/linkedin.md` com os textos prontos |
| 4 | Radar de mercado | `/radar` | Relatório diário e análise de lacunas em `radar/relatorios/` |
| 5 | Candidatura para uma vaga | `/vaga` ou `/proxima-vaga` | `vagas/<empresa-cargo>/` |
| 6 | Entrevista | `/entrevista` | Artigo de estudo, casos, case, treino e análise das conversas |
| 7 | Site pessoal (opcional) | `/site` | `site/` |

Quem não está procurando emprego agora pode parar na etapa 4: a bíblia, os
objetivos e o radar já dão o mapa. As etapas 5 e 6 ficam para quando fizer
sentido.

## Novidades de dezembro de 2026

- **Empresas e golpes:** cada empresa que aparece é checada (se existe, se
  contrata no Brasil, como é trabalhar lá) e a checagem fica guardada por 90 dias.
  Vagas com sinais de golpe (cobram taxa, entrevista só por WhatsApp, pedem
  documento) viram alerta em vez de recomendação. A leitura da web é feita por
  dois agentes num modelo mais barato.
- **Sites de carreira sem API:** entram num rodízio, algumas páginas por dia.
- **Radar:** o LinkedIn cobre sozinho os dias em que o computador ficou desligado
  e não baixa de novo vaga já vista. Vagas repostadas e vagas que você já fez não
  voltam como novidade, e uma vaga que chega por duas fontes aparece uma vez só.
  O salário que só aparece no texto da vaga agora é lido.
- **Fila de candidatura:** `/proxima-vaga` e a seção "Fila de candidatura" em todo
  relatório.
- **Entrevista:** artigo de estudo (`modelos/estudo-modelo.html`), estudo de
  domínio novo, casos prontos, case de prova para a fraqueza, audiobook e
  gravação com transcrição e análise (`ferramentas/`).
- **LinkedIn:** cuidados com o "Buscando emprego" (cargos em português e em
  inglês, não estreitar demais) e com a edição do perfil.

**Se você já tinha começado com uma versão anterior:** baixe esta numa pasta nova
e peça ao Claude, na sua pasta antiga: "Atualize esta pasta com o Career Compass
novo que está em <caminho da pasta nova>, sem mexer na minha bíblia, no meu
currículo, nos meus textos do LinkedIn, nas minhas vagas nem no histórico do
radar". Ele troca os roteiros, os modelos, os scripts e as ferramentas, e junta
as seções novas em `radar/perfil.md`, `radar/formato.md` e
`radar/tarefa-agendada.md` com o que você já tinha preenchido. Depois, ele
atualiza o texto da tarefa agendada.

## Privacidade

- Tudo fica nesta pasta, no seu computador. O `.gitignore` já impede que a sua
  bíblia, currículos, candidaturas e documentos sejam enviados se você usar git.
- O Claude nunca se candidata, nunca manda mensagem e nunca entra nas suas
  contas (LinkedIn, e-mail, Gupy). Ele prepara; quem envia é você.
- A parte de objetivos e salário da bíblia é só sua: não vai para currículo,
  LinkedIn nem site.
- Documentos com CPF ou RG (histórico escolar, por exemplo) ficam em
  `documentos/` e nunca são publicados.
- O radar lê a busca pública de vagas do LinkedIn, sem login e sem a sua conta.
  Mesmo assim, os termos de uso do LinkedIn proíbem coleta automática, inclusive
  de páginas públicas. O risco prático é baixo (o pior que costuma acontecer é o
  LinkedIn recusar os pedidos por um tempo), mas a decisão é sua: para não usar,
  ponha `"ativo": false` na seção `linkedin` do `radar/config.json`. O radar
  segue com a Gupy, as empresas-alvo e os agregadores. Os alertas por e-mail
  (`--linkedin-ids`) também abrem a página da vaga no LinkedIn: desligando, peça
  também para a tarefa não usar essa parte.
- Gravação de entrevista só com o entrevistador sabendo, e fica só com você. A
  transcrição roda no seu computador, sem mandar o áudio para nenhum serviço.

## Estrutura

| Pasta | O que é |
|-------|---------|
| `CLAUDE.md` | Instruções que o Claude lê em toda conversa: papel, regras e status. |
| `.claude/commands/` | Roteiro de cada etapa (viram os atalhos `/etapa`). |
| `modelos/` | Modelos da bíblia, do currículo, da candidatura, do artigo de estudo e as regras de escrita. |
| `radar/` | Scripts do radar (coleta, verificação, relatório, análise de lacunas, fila de candidatura e cadastro de empresas). |
| `ferramentas/` | Audiobook de estudo e transcrição local de gravações. |
| `entrada/`, `documentos/`, `vagas/` | Onde entra o seu material e saem as candidaturas. |

## Licença

MIT. Use, adapte e compartilhe.
