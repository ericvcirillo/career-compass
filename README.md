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
4. **When it's time to move.** Tailored resume (HTML/PDF, PT and EN), LinkedIn
   rewrite, form answers and cover letter per opening, and interview prep. All
   generated from the bible.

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
- Python 3 for the job radar (standard library only).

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
- **Candidaturas:** você escolhe uma vaga e recebe o currículo adaptado, a carta
  e as respostas do formulário.
- **Preparação de entrevista** para cada processo, com um treino que dá para
  fazer pelo celular.
- **Site pessoal** (opcional, só se fizer sentido na sua área).

## Do que você precisa

- O [Claude Code](https://claude.com/claude-code), de preferência no app desktop
  do Claude.
- Tempo para a entrevista da bíblia: umas 1 a 2 horas no total. Dá para dividir
  em vários dias; o Claude salva o progresso e retoma de onde parou.
- Python 3 para o radar (sem bibliotecas extras). O Claude te ajuda a instalar
  se precisar.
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
| 5 | Candidatura para uma vaga | `/vaga` | `vagas/<empresa-cargo>/` |
| 6 | Entrevista | `/entrevista` | Preparação e treino do processo |
| 7 | Site pessoal (opcional) | `/site` | `site/` |

Quem não está procurando emprego agora pode parar na etapa 4: a bíblia, os
objetivos e o radar já dão o mapa. As etapas 5 e 6 ficam para quando fizer
sentido.

## Privacidade

- Tudo fica nesta pasta, no seu computador. O `.gitignore` já impede que a sua
  bíblia, currículos, candidaturas e documentos sejam enviados se você usar git.
- O Claude nunca se candidata, nunca manda mensagem e nunca entra nas suas
  contas (LinkedIn, e-mail, Gupy). Ele prepara; quem envia é você.
- A parte de objetivos e salário da bíblia é só sua: não vai para currículo,
  LinkedIn nem site.
- Documentos com CPF ou RG (histórico escolar, por exemplo) ficam em
  `documentos/` e nunca são publicados.

## Estrutura

| Pasta | O que é |
|-------|---------|
| `CLAUDE.md` | Instruções que o Claude lê em toda conversa: papel, regras e status. |
| `.claude/commands/` | Roteiro de cada etapa (viram os atalhos `/etapa`). |
| `modelos/` | Modelos da bíblia, do currículo, da candidatura e as regras de escrita. |
| `radar/` | Scripts do radar (coleta, verificação, relatório e análise de lacunas). |
| `entrada/`, `documentos/`, `vagas/` | Onde entra o seu material e saem as candidaturas. |

## Licença

MIT. Use, adapte e compartilhe.
