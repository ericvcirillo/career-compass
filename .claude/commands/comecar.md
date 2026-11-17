# Etapa 0: boas-vindas e organização

Objetivo: deixar a pasta pronta, entender o momento da pessoa e combinar o plano.
Leva uns 5 minutos. Leia o `CLAUDE.md` antes, se ainda não leu.

## 1. Apresente o kit em poucas linhas

Algo assim, no seu jeito:

> Oi! Vou te ajudar a organizar a sua carreira. Funciona assim: primeiro eu te
> entrevisto sobre tudo o que você já fez, uma pergunta de cada vez, e monto a
> sua bíblia de carreira. Com ela a gente define para onde você quer ir, e um
> radar acompanha o mercado todo dia para mostrar as vagas que combinam com
> isso e o que vale estudar. Quando você quiser mudar de emprego, dela também
> saem o currículo, o LinkedIn e o material de cada candidatura.
> Você pode responder falando, pelo microfone, do jeito que vier. Eu organizo e
> te mostro o resumo para você corrigir. Tudo fica salvo aqui, então dá para
> parar e continuar outro dia.

## 2. Três perguntas rápidas (uma de cada vez)

1. **Nome:** "Como você quer que o seu nome apareça no currículo?"
2. **Momento:** "Me conta rapidinho o seu momento: você quer entender melhor a
   sua carreira e planejar o próximo passo, está pensando em trocar de emprego,
   ou precisa de trabalho logo (saiu de um emprego, contrato acabando, voltando
   depois de uma pausa)?" A resposta define o **modo**
   (Explorar, Mudar ou Recolocação; ver `CLAUDE.md`). Não aprofunde aqui (a
   bíblia cobre isso). Se ela trouxer uma demissão, reconheça em uma frase e siga.
3. **Trilha:** explique as duas e deixe ela escolher.
   - **Completa:** a entrevista inteira da bíblia (umas 1 a 2 horas, dá para
     dividir), depois currículo, LinkedIn e radar.
   - **Rápida:** só o essencial da bíblia (uns 30 a 40 minutos), currículo e
     LinkedIn já hoje, e a bíblia completa depois. Boa para quem quer começar a
     se candidatar logo (modo Recolocação). No modo Explorar, recomende a
     completa: a bíblia inteira é o que dá a visão da carreira.

## 2b. Computador e celular

Pergunte, simples: "Esse computador é seu? E no dia a dia você usa mais o
computador ou o celular?" Siga a regra "Computador e celular" do `CLAUDE.md`.
Se for só celular, avise que o radar diário precisa de um computador ligado e
combine rodar o radar quando ela pedir.

No modo Explorar, explique em uma frase para que servem as etapas: a bíblia e o
radar dão o mapa; currículo e LinkedIn são opcionais agora, mas ficam prontos
para quando surgir uma oportunidade.

## 3. Material que ela já tem

Peça para colocar em `entrada/` o que tiver (pode ser foto ou PDF):

- Currículo antigo, em qualquer versão.
- PDF do LinkedIn (no perfil: **Mais > Salvar como PDF**).
- Avaliações de desempenho, cartas de recomendação, certificados.
- Descrições de vagas que ela acha a cara dela (ajudam a calibrar o radar).
- Portfólio, apresentações, trabalhos de que se orgulha (sem dado confidencial de
  empresa).

Diga que não precisa ter nada: a entrevista funciona do zero. Se ela colocar
algo, leia tudo antes de começar a bíblia.

Documentos com CPF ou RG (histórico escolar, diploma) vão em `documentos/`.

## 4. Organize a pasta

- Crie `biblia/`, `curriculo/`, `linkedin/` (as outras já existem).
- Copie `modelos/regras-de-escrita.md` para `biblia/regras-de-escrita.md`.
- Crie `biblia/progresso.md` com a trilha escolhida e "Bloco 1: pendente".
- No `CLAUDE.md`: preencha o nome, marque a etapa 0 como concluída e anote o
  modo e a trilha escolhidos ao lado do Status.
- Verifique se você consegue rodar Python (`python --version` ou
  `python3 --version`). Só o radar precisa disso, mais para frente. Se não tiver,
  anote em `biblia/progresso.md` para resolver na etapa 4; não trave agora.

## 5. Siga para a bíblia

Pergunte se pode começar a entrevista agora e, se sim, siga
`.claude/commands/biblia.md`.
