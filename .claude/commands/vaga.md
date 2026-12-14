# Etapa 5: candidatura para uma vaga

Use quando a pessoa colar uma descrição de vaga, mandar um link, ou pedir "vamos
fazer a candidatura da vaga X do radar". Saída: uma pasta por vaga em `vagas/`,
com o currículo adaptado e tudo o que ela precisa para se candidatar.

Se ela pedir "a próxima vaga" sem dizer qual, rode antes, na pasta `radar/`,
`python -I -X utf8 proxima_vaga.py`. Mostre a escolhida e as alternativas (cargo, empresa,
pontuação, há quantos dias espera, se segue aberta) e confirme qual fazer. Se ela
não quiser uma vaga, registre com `--status pulada` e o motivo em `--obs`.

## 1. Leia as fontes antes de qualquer coisa

1. `biblia/biblia.md` (fonte de verdade)
2. `biblia/regras-de-escrita.md`
3. `curriculo/cv-pt.html` (ou `cv-en.html`, se a vaga for em inglês): é a base a
   adaptar, com o design a manter.
4. `vagas/README.md`: processos em andamento e lições.

Se ela mandou só o link, leia a vaga na web (ou com `radar/verificar.py --url`).
Se a vaga veio do radar, use também o que está no relatório (notas, requisitos,
verificação).

## 2. Analise a vaga e dê um veredito honesto

Identifique:

- Cargo, senioridade, modelo, local, contrato e salário (se houver).
- Requisitos obrigatórios e desejáveis.
- Palavras-chave (as que a vaga repete e as do título).
- O que a empresa mais valoriza e o tom (startup, corporativo, internacional).

Mostre em poucas linhas: o que ela atende, o que não atende (obrigatório ou
desejável) e um veredito: **vale aplicar**, **vale aplicar sabendo do risco X**, ou
**não vale o esforço porque Y**. A decisão é dela. Se for aplicar, siga.

## 3. Adapte o currículo (adaptar, não reescrever)

Parta do currículo base e:

- Ajuste a linha de posicionamento para refletir o título da vaga, dentro da
  verdade.
- Reescreva o foco do resumo para o que a vaga mais valoriza.
- Reordene os bullets: os mais relevantes para a vaga primeiro. Pode trocar a
  redação de um bullet para usar o termo da vaga, desde que o fato seja o mesmo.
- Puxe da bíblia entregas que ficaram fora do currículo base e que pesam para esta
  vaga.
- Use as palavras-chave da vaga que forem verdadeiras para ela dentro do texto
  (resumo, bullets, competências), com o mesmo nome que a vaga usa.
- Nunca acrescente ferramenta, experiência ou número que não esteja na bíblia. Se
  a vaga pede algo que ela talvez tenha e não está na bíblia, pergunte.

Mantenha o design, as regras de escrita e o tamanho (1 ou 2 páginas).

## 4. Monte o resto da candidatura

Crie `vagas/AAAA-MM-empresa-cargo/` (minúsculas, com hífen) com:

- `cv.html` e o PDF `Nome_Sobrenome_CV_Empresa.pdf` (siga `modelos/gerar-pdf.md`).
- `candidatura.md`, a partir de `modelos/candidatura-modelo.md`:
  - link da vaga, data, canal;
  - **respostas do formulário**, campo a campo, com a resposta verdadeira (se a
    vaga estiver na Gupy ou num site com perguntas, liste as que conseguir ver;
    senão, as perguntas típicas: pretensão, disponibilidade, como soube da vaga,
    por que busca algo novo);
  - **pretensão salarial:** um número com a justificativa (faixa da vaga, mercado,
    o último salário e o mínimo da bíblia). Diga quando for estimativa;
  - **carta ou mensagem de apresentação** curta (quando a vaga pede, ou para mandar
    ao recrutador no LinkedIn): por que esta vaga, 2 ou 3 provas da bíblia, e uma
    frase honesta sobre a principal lacuna, se houver;
  - **mensagem para o recrutador ou para alguém de dentro** (opcional): 3 a 5
    linhas para o LinkedIn.

## 4b. Conferência da candidatura

- Toda resposta do formulário que depende dela (disponibilidade, escala,
  horário, viagem, mudança, nível de ferramenta) e que ela não disse: pergunte
  antes. Não responda "sim" por ela.
- **Vaga presencial:** pergunte como ela chega (transporte público, fretado,
  carro), quanto tempo leva e se o horário e a escala servem, antes de
  recomendar. Turno que começa cedo ou termina tarde com deslocamento longo é
  risco a dizer.
- **Pretensão salarial:** pense no pacote, não só no salário base (bônus, PLR,
  carro, previdência, plano de saúde, vale), e diga o que a pesquisa cobriu.
  Compare com o mínimo da bíblia e com a faixa de
  mercado (duas fontes). Se a pretensão ficar abaixo do mínimo dela ou fora do
  mercado, diga isso.
- Gere o PDF e faça a conferência do `CLAUDE.md`: texto extraído relido inteiro,
  principalmente se você cortou texto para caber.

## 5. Mostre e ajuste

Apresente:

1. Um resumo das adaptações (o que mudou no currículo e por quê).
2. As palavras-chave incluídas.
3. Os pontos de atenção do formulário (perguntas que podem eliminar).

Pergunte se quer ajustes. Lembre que quem envia é ela.

## 6. Registre

Acrescente a vaga no painel de `vagas/README.md` (data, empresa, vaga, canal,
etapa, status). Se a vaga veio do radar, registre também na fila, na pasta
`radar/`: `python -I -X utf8 proxima_vaga.py --marcar "<link>" --status preparada`.
Quando ela contar que enviou, atualize os dois (`--status enviada`). Quando for
chamada para entrevista, siga `.claude/commands/entrevista.md` (`--status
em-processo`); quando for recusada, `--status reprovada` com a etapa em `--obs`.

Se, no meio da candidatura, surgir um fato novo sobre a carreira dela (uma
ferramenta que ela usou e não estava na bíblia, por exemplo), atualize a bíblia
também.
