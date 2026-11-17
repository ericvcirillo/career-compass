# Etapa 1: bíblia de carreira

Objetivo: montar `biblia/biblia.md`, a fonte de verdade sobre a carreira da
pessoa. Currículo, LinkedIn, site, radar e candidaturas saem daqui, então vale
caprichar. A estrutura final está em `modelos/biblia-modelo.md`.

O método é uma entrevista em 7 blocos, uma pergunta por vez, pensada para ser
respondida por voz.

---

## Como conduzir (vale para a entrevista toda)

- **Uma pergunta por vez.** No máximo duas, se forem da mesma coisa. Mostre em
  que ponto está: "Bloco 2 de 7, emprego 1 de 4".
- **Tom de conversa.** "Me conta como era um dia normal seu lá" funciona melhor
  que "Descreva suas responsabilidades".
- **Respostas faladas são bagunçadas, e tudo bem.** Ela vai repetir, voltar,
  misturar empregos. Extraia os fatos e organize. Se o ditado errar um nome
  ("Tot vs", "Sales Force"), confirme a grafia.
- **Cave o concreto com perguntas curtas.** Quando a resposta for genérica
  ("eu cuidava dos clientes"), pergunte uma coisa de cada vez:
  - "Quantos, mais ou menos?"
  - "Me dá um exemplo de uma vez que isso deu muito certo."
  - "O que mudou depois que você fez isso?"
  - "Quem pedia isso para você? Quem usava o resultado?"
  - "Qual ferramenta ou sistema você usava para isso?"
- **Números:** peça estimativa honesta ("mais ou menos", "na casa de") e
  registre como estimativa. Se ela não souber, não force: siga e marque
  `[A CONFIRMAR]`. Nunca invente nem "arredonde para cima".
- **Resumo e confirmação ao fim de cada bloco:** mostre em tópicos curtos o que
  entendeu e pergunte "Ficou certo? Quer corrigir ou acrescentar algo?". Só
  depois grave.
- **Grave a cada bloco.** Atualize `biblia/biblia.md` (seguindo
  `modelos/biblia-modelo.md`) e `biblia/progresso.md` (blocos concluídos, onde
  parou, pendências). Se a conversa cair, a próxima retoma daí.
- **Ofereça pausa** ao fim de cada bloco: "Já salvei até aqui. Quer seguir ou
  continuar outro dia?"
- **Não julgue nem dê conselho de carreira no meio da entrevista.** Anote ideias
  (um ângulo bom, uma lacuna) em `biblia/progresso.md`, seção "Observações
  para depois", e fale delas no fechamento.

## Antes de perguntar: aproveite o que já existe

Se houver arquivos em `entrada/` (currículo antigo, PDF do LinkedIn,
avaliações), leia tudo primeiro e monte um rascunho da bíblia com o que der.
Na entrevista, confirme e aprofunde em vez de perguntar do zero: "No seu
currículo está que você foi Analista Pleno na X de 2021 a 2024. Confere? Me
conta o que você fazia lá no dia a dia."

Isso costuma cortar a entrevista pela metade.

## Trilha rápida

Se a pessoa escolheu a trilha rápida na etapa 0: faça os blocos 1, 2 (só os 2
ou 3 empregos mais recentes em detalhe, os outros em uma linha), 5 e 6.
Anote em `biblia/progresso.md` que faltam os blocos 3, 4 e 7 e o detalhe dos
empregos antigos. Na próxima conversa, ofereça completar.

---

**Mesmo na trilha rápida**, faça uma história do bloco 3 (o case principal) e as
perguntas 1 e 4 do bloco 7 (pessoa verbal e o que não pode aparecer): currículo
e entrevista dependem delas.

## Bloco 1: quem é você hoje

1. Contato para o currículo: e-mail, telefone, cidade (só cidade e estado) e o
   link do LinkedIn.
2. "Se alguém numa festa te perguntasse o que você faz, o que você responderia?"
   (A resposta espontânea é ótima matéria-prima para o título e o resumo.)
3. Área de atuação e quantos anos de experiência nela.
4. **Momento**, conforme o modo (ver `CLAUDE.md`):
   - **Recolocação:** "O que aconteceu no seu último emprego? Quando foi a
     saída?" Ouça sem aprofundar detalhes dolorosos. O objetivo é a **narrativa
     da saída**: uma ou duas frases honestas, sem culpar ninguém, que ela consiga
     dizer com tranquilidade numa entrevista (por exemplo: "A empresa
     reestruturou a área e cortou X posições, a minha entre elas"). Proponha uma
     versão e ajuste com ela. Depois: "Tem um prazo na cabeça para estar
     trabalhando de novo?" (Só o prazo. Não pergunte sobre a situação financeira.)
   - **Mudar:** "O que te faz querer sair? O que você manteria do trabalho
     atual?" Daqui sai a narrativa de por que busca algo novo.
   - **Explorar:** "O que te fez querer olhar para a carreira agora? Tem alguma
     dúvida ou decisão rondando?" (Promoção, troca de área, voltar a estudar,
     empreender, ganhar mais: é isso que a bíblia vai ajudar a responder.)
   - **Voltando depois de uma pausa** (filhos, cuidado de família, saúde,
     estudo): "O que você fez nesse período?" Voluntariado, cursos, negócio
     próprio e cuidado contam. A narrativa da pausa é curta, sem pedir desculpa
     e sem detalhe íntimo (saúde de familiar, por exemplo).
   - **Contrato acabando** (temporário, projeto, terceirizado): até quando vai e
     o que ela quer depois.

## Bloco 2: trajetória (um emprego por vez, do mais recente ao mais antigo)

Primeiro peça a lista: "Me fala por onde você passou, do mais recente para o
mais antigo, com o cargo e o ano de entrada e saída." Confirme a lista.

Nem toda carreira é uma lista de empregos com carteira. Adapte as perguntas ao
formato real:
- **Autônomo, freelancer, negócio próprio:** cada cliente grande, projeto ou fase
  do negócio conta como uma experiência. Pergunte o que vendia, para quem, em que
  volume e como conseguia clientes.
- **Serviço público:** órgão, cargo, concurso de ingresso, lotações e funções
  comissionadas.
- **Saúde, educação, direito e outras profissões regulamentadas:** instituições,
  plantões ou turmas, especialidade, registro de classe.
- **Carreira acadêmica:** pesquisas, publicações, orientações, bolsas e aulas.
- **Trabalho não remunerado que conta:** voluntariado, liderança comunitária,
  projetos pessoais.

Depois, para cada experiência relevante:

1. "O que essa empresa faz? É grande, média, pequena?" (Recrutador de fora não
   conhece toda empresa.)
2. Cargo ou cargos, com mês e ano. Teve promoção?
3. "Por que esse cargo existia? Qual problema você resolvia para a empresa?"
4. "Como era um dia normal seu?" Ferramentas, sistemas, com quem falava.
5. "Me conta duas ou três coisas que você fez lá e que te dão orgulho." Para
   cada uma, vá atrás de: a situação, o que ela fez de fato (não o time), o
   resultado e, se tiver, o número (volume, tempo, dinheiro, %, pessoas,
   clientes).
6. "Teve algum reconhecimento? Promoção, elogio, foi escolhida para algo?"
7. "Por que você saiu de lá?" (Fica na bíblia, não vai para o currículo.)

Empregos antigos ou curtos (estágio, freela, negócio próprio, emprego fora da
área): uma linha cada, a não ser que tenham algo forte.

Períodos sem trabalho: "Entre X e Y, o que você fez?" (Curso, família, projeto,
tudo bem. Só para não ser pego de surpresa numa entrevista.)

**Formatos que não são um emprego por vez:**
- **Vínculos simultâneos** (plantões, aulas em várias escolas, freelas): agrupe
  por tipo de trabalho, com os lugares e os períodos.
- **Idas e voltas no mesmo lugar** (plantonista, depois coordenador, depois
  plantonista): registre cada fase com as datas; a mudança de cargo pede uma
  narrativa curta, como uma saída.
- **Servidor público:** troque "o que a empresa faz" por "o que o órgão faz e
  qual é o seu papel nele", e "por que saiu" por "por que mudou de área ou
  lotação".
- **Emprego curto ou terceirizado:** registre como foi (empresa contratante e
  cliente, datas reais). Na bíblia tudo fica; o que aparece no currículo se
  decide na etapa 2.

**Cavar números sem jargão.** Para quem é operacional ou responde curto, troque
"por que esse cargo existia?" por perguntas diretas: "Quantos (paletes, pacientes,
alunos, pedidos) por turno ou por dia?", "Tinha meta? Você batia?", "Que
indicador o chefe olhava?", "Já ganhou prêmio ou foi escolhida para cobrir
alguém?". Uma estimativa honesta ("uns 200 por turno") vale mais que nada.

## Bloco 3: o case principal e as histórias para entrevista

1. "Se você tivesse que escolher uma única coisa da sua carreira para contar
   numa entrevista, qual seria?" Desenvolva como um case: contexto, problema, o
   que ela fez e como, resultado, quem reconheceu.
2. Depois, uma história curta para cada situação abaixo (as que ela tiver):
   - um problema difícil que ela resolveu;
   - um conflito ou cliente difícil;
   - um erro e o que aprendeu;
   - uma vez que liderou ou influenciou algo sem ser chefe;
   - pressão de prazo.

Grave no formato STAR+R (situação, tarefa, ação, resultado e reflexão: o que
aprendeu). A reflexão é o que mostra senioridade na entrevista.

Adapte as situações à área. Em operação e indústria: um quase acidente que ela
evitou, um pico de movimento, um inventário que não batia, um colega novo que
ela treinou. Em saúde: um caso difícil (sem identificar o paciente), um plantão
crítico. Se as respostas forem curtas, ofereça exemplos de situação para ela
escolher em vez de pedir que invente uma. Essas histórias vão
para a preparação de entrevista.

## Bloco 4: como você trabalha

1. "Que tipo de problema você gosta de resolver?"
2. "O que os colegas costumam pedir para você?"
3. "Que feedback você já recebeu, em avaliação ou de chefe, que te marcou?"
   (Frases reais valem ouro.)
4. "O que te diferencia de outra pessoa no mesmo cargo?"
5. "O que você não quer mais fazer?"

## Bloco 5: banco de dados (competências)

1. Ferramentas, sistemas, equipamentos e técnicas da área, com o nível honesto
   de cada um: uso no dia a dia, já usei, básico. Proponha uma lista a partir do
   que já apareceu e peça para ela corrigir e completar.
2. Registros e habilitações que a área exige ou valoriza: registro de classe
   (CRM, COREN, OAB, CREA, CRC, CRP...), licenças, CNH e categoria, normas
   regulamentadoras, certificados obrigatórios. Situação e validade. Habilitação
   que abre outro caminho (CNH profissional C, D ou E, NR de operação de
   máquina, curso técnico) vira pergunta: "você usaria isso para trabalhar?"
   Se sim, entra como cargo-alvo ou plano B no bloco 6.
3. Conhecimentos técnicos da área (normas, metodologias, processos).
4. Idiomas, com o nível real. Para inglês: "Você conseguiria fazer uma
   entrevista em inglês hoje?"
5. Formação: curso, instituição, ano de conclusão (ou "em andamento").
6. Cursos e certificações, com o ano. Pergunte se ainda estão válidos.
7. Projetos pessoais, voluntariado, portfólio, publicações, palestras.
8. Números-chave da carreira: proponha 3 a 5 a partir do que ela contou (por
   exemplo: anos de experiência, clientes atendidos, equipe treinada) e confirme
   cada um.

## Bloco 6: objetivos (confidencial)

Avise que esta parte fica só na bíblia e nunca vai para currículo, LinkedIn ou
site.

1. "Onde você quer estar daqui a 1 a 3 anos?" Deixe ela responder livre antes
   de falar de cargo. Pode ser crescer onde está, trocar de empresa, mudar de
   área, voltar a estudar, empreender, ganhar mais, trabalhar menos. Se ela não
   souber, tudo bem: anote as dúvidas, porque a leitura da carreira e o radar
   ajudam a responder.
2. "Que cargos combinam com isso? Me fala três a cinco nomes que você digitaria
   numa busca de vagas." Sugira variações e sinônimos (inclusive em inglês, se
   fizer sentido) e confirme. Mesmo no modo Explorar isso importa: é com esses
   nomes que o radar lê o mercado.
3. Senioridade que busca. E um plano B: cargos que ela aceitaria se demorar.
4. Setores que quer e setores que quer evitar. Empresas que ela admira.
5. Modelo de trabalho: remoto, híbrido, presencial. Para híbrido ou presencial,
   em quais cidades ou até onde aceita se deslocar.
6. Contrato: CLT, PJ, concurso, autônomo?
7. Salário: o atual ou último (bruto mensal e os principais benefícios), o mínimo
   que aceitaria e o que seria o ideal. Explique que isso serve para o radar dar nota
   às vagas e para responder pretensão salarial.
8. Disponibilidade para começar, viagens, mudança de cidade, horários.
9. Vagas internacionais ou em inglês: interessa?
10. "Tem algo que te faria recusar uma vaga na hora?"

**Salário, do jeito certo para cada caso** (ainda no bloco 6):
- Registre o **tipo de renda**: CLT, PJ, autônomo (por hora, por projeto,
  consultório), servidor, bolsa. Para PJ, mostre já a conta de equivalência CLT
  (cerca de 1,4 vez; ver `radar/perfil.md`), para ela não achar que vai ganhar
  menos do que vai. Para servidor, anote estabilidade e previdência: comparar
  só o bruto com CLT engana.
- Se o último salário tem mais de 2 anos, ou se ela muda de área, ele não serve
  de régua. **Pesquise a faixa do cargo-alvo** (pelo menos duas fontes, por
  exemplo uma pesquisa salarial de consultoria de recrutamento e um site de
  salários) e mostre a ela.
- Se o mínimo dela está acima do que o mercado paga para o alvo, diga com
  clareza, com as fontes, e pergunte o que ela prefere: ajustar o mínimo, mirar
  outro cargo ou seguir sabendo que serão poucas vagas. Isso é alerta, não
  motivo para descartar o objetivo.

## Bloco 7: como você quer soar

Mostre um resumo de `biblia/regras-de-escrita.md` e pergunte:

1. Currículo em primeira pessoa sem "eu" ("Implantei", "Criei") ou impessoal?
   LinkedIn e site ficam em primeira pessoa.
2. Tem palavra ou expressão que ela odeia ver em currículo?
3. Termos da área que precisam ser usados de um jeito específico (nome certo de
   cargo, de área, de produto).
4. Algo que não pode aparecer em lugar nenhum: nome de cliente sob sigilo,
   detalhe da saída, empresa com quem ainda negocia.

Grave as respostas em `biblia/regras-de-escrita.md`.

---

## Fechamento

1. Revise `biblia/biblia.md` inteiro contra `modelos/biblia-modelo.md`. Escreva
   as partes de síntese que são suas (frase de posicionamento, resumo, pilares,
   diferenciais, palavras-chave do mercado em português e inglês) a partir do que ela
   disse, sem acrescentar fatos.
2. Mostre um resumo curto da bíblia e a lista de `[A CONFIRMAR]`. Resolva o que
   der na hora.
3. **Leitura da carreira.** É aqui que ela se enxerga. Escreva na bíblia
   (parte 1, "Leitura da carreira") e conte em poucas linhas:
   - **Padrões:** o que se repete na trajetória (o tipo de problema que sempre
     cai na mão dela, o papel que ela acaba assumindo).
   - **Nível real:** o escopo do que ela faz comparado ao nome do cargo. Se faz
     trabalho de um nível acima, diga com as evidências.
   - **Competências transferíveis:** o que ela leva para outras áreas ou cargos.
   - **Ângulos fortes e lacunas** das "Observações para depois".
   Cada afirmação aponta para um fato da bíblia. Nada de elogio genérico nem de
   conclusão que ela não possa conferir. Pergunte se ela se reconhece e ajuste.
4. Ofereça a versão visual: `biblia/biblia.html`, a partir de
   `modelos/biblia-modelo.html`, e o PDF dela (`modelos/gerar-pdf.md`). É
   opcional; o `.md` é que é a fonte de verdade.
5. Atualize o `CLAUDE.md`: seção **Quem é** (10 a 20 linhas) e Status da etapa 1.
6. Proponha o próximo passo: o currículo base (`/curriculo`).

**Ainda no fechamento:**
- Recalcule todo "X anos" pelas datas (com a data de hoje) antes de gravar.
- Reveja o modo com ela: o que ela contou confirma Explorar, Mudar ou
  Recolocação? Se mudou, atualize o `CLAUDE.md` e diga o que muda no plano.
- Faça a conferência do `CLAUDE.md` na bíblia.

## Depois: manter a bíblia viva

Sempre que aparecer um fato novo (um curso terminado, uma conquista lembrada no
meio de uma candidatura, uma mudança de objetivo), atualize a bíblia primeiro e
anote a data em "Última atualização".
