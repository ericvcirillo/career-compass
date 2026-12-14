# Etapa 6: entrevista

Use quando ela for chamada para uma entrevista ou para qualquer etapa de um
processo: call com recrutador, vídeo gravado, conversa com o gestor, case,
dinâmica, entrevista técnica. Tudo fica na pasta da vaga, em
`vagas/<AAAA-MM-empresa-cargo>/`. Se a vaga não passou pela etapa 5, crie a pasta
agora.

A ideia central: ela chega sabendo da empresa e do domínio mais do que o
esperado, com histórias reais prontas, com uma prova concreta para a principal
fraqueza, e sai de cada etapa com uma análise do que aconteceu. Nem tudo cabe em
todo processo: proponha o que der no tempo que ela tem, nesta ordem de valor.

| O que | Quando vale | Arquivo |
|-------|-------------|---------|
| Diário do processo | Sempre | `processo.md` |
| Artigo de estudo | Sempre (é o material principal) | `estudo-<empresa>.html` |
| Casos prontos | Sempre | `preparacao.md` |
| Estudo de domínio novo | A vaga pede um conhecimento que ela não tem | `estudo-<assunto>.html` |
| Case de prova | Há uma fraqueza clara e alguns dias até a conversa | `case/` |
| Treino pelo celular | Sempre que der | `treino-claude.md` |
| Audiobook | Ela prefere ouvir, ou tem trajeto longo | `audio/` |
| Gravação e análise | Toda conversa ao vivo, com consentimento | `gravacoes/` |

## 1. Diário do processo

Crie `processo.md` a partir de `modelos/processo-modelo.md` e preencha o que já se
sabe: canal, contatos, etapa, data e formato da próxima conversa. Atualize o
painel em `vagas/README.md` e, se a vaga veio do radar, registre na fila (na pasta
`radar/`): `python -I -X utf8 proxima_vaga.py --marcar "<link>" --status em-processo`.

Leia o convite com atenção: quem conduz, quanto tempo, o formato, os temas que
citam. Se faltar alguma coisa (duração, com quem, se tem parte técnica), sugira
uma pergunta curta para ela mandar ao recrutador.

## 2. O artigo de estudo

É o material principal: um texto só, bom de ler no celular, com tudo o que ela
precisa saber antes da conversa. Use `modelos/estudo-modelo.html` (já tem o
desenho, o índice, a barra de progresso, a contagem regressiva e o checklist) e
grave como `estudo-<empresa>.html`.

Pesquise na web e cite as fontes: site da empresa, notícias recentes, rodadas de
investimento, Glassdoor ou equivalente, posts de quem trabalha lá, a própria vaga.
Os capítulos do modelo:

1. **Em 2 minutos:** o resumo para quem só tem 2 minutos.
2. **A empresa em uma página:** história, números com fonte, clientes, cultura.
3. **O problema que ela resolve:** começa por uma cena concreta do cliente.
4. **Como o produto funciona:** em passos, do zero.
5. **O que o cargo faz:** o que está escrito na vaga e o que é dedução (marcados
   como tal), como o sucesso deve ser medido.
6. **Onde ela encaixa:** cada requisito importante com a prova da bíblia.
7. **Pontos de atenção, com a resposta pronta:** cada lacuna e a resposta
   honesta, já escrita para falar.
8. **A conversa:** formato, pitch de 60 a 90 segundos, perguntas prováveis.
9. **Perguntas dela e checklist de véspera.**
10. **Autoteste e glossário.**

O que faz o texto ser bom de ler: escrito como uma boa matéria de revista, em
segunda pessoa, frases curtas, cada capítulo abrindo com algo concreto (uma cena,
um número), jargão explicado na primeira vez, e toda informação sobre a empresa
terminando numa ponte com a história dela. O modelo tem essas regras no
comentário do topo.

Para ela ler no celular: se esta sessão publica páginas (artefatos do Claude),
publique como página privada e mande o link. Senão, diga onde está o arquivo e
que ele abre em qualquer navegador (dá para mandar para si mesma no WhatsApp ou
por e-mail e abrir no celular).

## 3. Estudo de domínio novo (quando a lacuna é conhecimento)

Quando a vaga pede um conhecimento que ela não tem (um tipo de sistema, uma área
de negócio, uma regulação, uma ferramenta), faça um segundo artigo, no mesmo
modelo, só sobre isso. Não é para virar especialista em dias: é para conversar com
propriedade, fazer boas perguntas e mostrar que ela entende onde o cargo encosta
no assunto. A estrutura que funciona:

1. **O que é, do zero:** sem supor nada, com exemplos do dia a dia.
2. **Um dia (ou um mês) na vida de quem usa:** a rotina antes e depois da solução.
3. **O mínimo de teoria:** só as 4 ou 5 ideias que a conversa vai usar.
4. **Vocabulário:** os termos que vão aparecer, cada um numa linha.
5. **Um exemplo trabalhado de ponta a ponta:** um caso concreto passando por todo
   o fluxo.
6. **Onde dá errado e como se previne:** é o que separa quem pensou no assunto de
   quem só leu a vaga.
7. **Sua ponte:** em cada parte, onde a experiência dela já toca o assunto.
8. **Frases prontas** (em inglês ou espanhol, se a conversa for em outro idioma).
9. **Autoteste** (perguntas com a resposta escondida) e **checklist**.

Na conversa, a postura é honesta: "isso é novo para mim, e foi o que eu estudei
para esta conversa", seguida de algo que mostre que estudou de verdade.

## 4. Os casos prontos

Entrevista de verdade pede casos com detalhe, e entrevista em vídeo gravado (às
vezes avaliada com ajuda de IA) aprofunda tudo o que fica vago: uma frase solta
vira a próxima pergunta. Monte com ela, em `preparacao.md`, de 3 a 4 casos reais
da bíblia ligados aos requisitos da vaga. Cada caso em cinco partes:

| Parte | O que escrever |
|-------|----------------|
| Contexto | Uma frase: onde, o quê, o prazo. Cliente sem nome ("um banco grande"). |
| O que ela fez com as próprias mãos | Separado do que foi do time. É o que mais perguntam. |
| Um problema e como resolveu | Concreto, com a decisão que ela tomou. |
| Resultado | Um número que ela sabe de verdade. Se não houver número do cliente, use o que é dela e é verdade (prazo, quantidade, retrabalho evitado). |
| Ponte para a vaga | Uma frase ligando o caso ao que a vaga pede. |

Se ela não lembra um detalhe, a regra é não inventar: deixe em branco e pergunte
de novo outro dia (ou ela procura nos e-mails e documentos antigos). Saber antes
quais números ela tem é metade da preparação.

`preparacao.md` também guarda: a narrativa (por que saiu ou por que busca algo
novo, a frase da bíblia), o pitch, as
perguntas prováveis com o rumo de cada resposta, as perguntas dela, a logística e
a pretensão salarial (com piso e até onde negociar). A pretensão fica só aqui, não
no artigo.

## 5. Case de prova para a fraqueza (mesmo sem pedirem)

Quando há uma fraqueza clara (um requisito que ela não tem, uma objeção que o
recrutador já levantou, um domínio novo), a melhor resposta é uma prova, não uma
promessa. Proponha construir, em 1 a 3 dias, uma coisa pequena e real que mostre a
habilidade em ação, mesmo que a empresa não tenha pedido case nenhum. Exemplos
por área:

- **Dados ou finanças:** uma análise com dados públicos, com as perguntas de
  negócio, o modelo e as conclusões, publicada como página ou PDF.
- **Produto, operações, implantação:** o plano dos primeiros 90 dias para o cargo,
  ou o desenho do processo do cliente com os riscos e como medir.
- **Comercial ou pré-venda:** um discovery simulado, uma demo gravada ou uma
  proposta para um cliente fictício do segmento da empresa.
- **Técnico:** um protótipo funcionando, pequeno, com um README que explica as
  decisões.
- **Marketing, conteúdo, design:** uma peça ou campanha para o produto da empresa.
- **Saúde, educação, serviço público:** um protocolo, um plano de aula ou de
  atendimento, ou uma proposta de melhoria de um fluxo que a vaga cita, com base
  em fontes públicas.
- **Operações e logística:** o mapa de um processo com os gargalos e uma proposta
  simples de indicador e de melhoria.

Regras:

- **Tem que ser verdade e ser dela.** Usar IA para construir é ok, desde que ela
  entenda e saiba defender cada número e cada decisão. Diga no próprio case o que
  a IA fez e o que ela fez.
- **Nada confidencial.** Nenhum dado, cliente ou documento de empregador atual ou
  anterior. Dados públicos ou fictícios, avisados como tal.
- **Pequeno e terminado** vale mais que grande e pela metade.
- **Como usar:** mostrar na conversa ("preparei isso para entender melhor o
  problema de vocês"), ou mandar o link ao recrutador depois de uma objeção. Se
  for mostrar na tela, teste antes (tela, rede, login) e tenha plano B (print ou
  vídeo gravado).
- Depois do processo, o case entra no portfólio (site, LinkedIn) se fizer sentido.

Guarde em `case/`, dentro da pasta da vaga, e registre na bíblia como projeto (com
a data), porque passa a ser parte da história dela.

## 6. Treino

### Pelo celular, num Projeto do Claude

Crie `treino-claude.md` com duas partes, para ela montar um Projeto no app do
Claude e treinar em qualquer lugar, inclusive por voz:

- **Parte 1, instruções do projeto** (para colar no campo de instruções): você é
  o coach de preparação para a entrevista de [cargo] na [empresa]; use os
  arquivos como fonte de verdade e nunca invente experiência; quando ela disser
  "simulado", conduza como o entrevistador real daquela etapa, uma pergunta por
  vez, espere a resposta e dê um feedback curto (o que foi bom, o que melhorar,
  uma versão melhor da resposta); cobre detalhe quando a resposta ficar vaga, como
  um entrevistador faria; respostas curtas, porque ela vai treinar pelo celular.
  Se a vaga for em outro idioma, o simulado é nesse idioma, com correção do que
  for relevante.
- **Parte 2, contexto** (para subir como arquivo, junto com o PDF do currículo
  enviado e o artigo de estudo): a situação do processo, a empresa, a vaga, os
  casos prontos, a narrativa e as perguntas prováveis.

### Audiobook (opcional)

Para quem prefere ouvir, ou tem trajeto longo: transforme o material em 5 a 8
faixas MP3 (25 a 40 minutos no total), com narração em português e as frases para
ela falar em inglês numa segunda voz, se a conversa for em inglês.

1. Escreva um roteiro por faixa em `audio/roteiro/NN-assunto.txt`. A primeira
   linha (`# Título`) vira o nome do arquivo e não é lida. Parágrafos separados por
   linha em branco. Parágrafo que começa com `EN:` sai na voz em inglês, um pouco
   mais lenta, para ela repetir.
2. Escreva para o ouvido: frases curtas, números por extenso quando ajudar, nada
   de tabela ou seta, uma ideia por frase, e repita o essencial no fim da faixa.
   Uma ordem que funciona: como vai ser a conversa, o pitch, a empresa, o domínio
   novo, as perguntas difíceis com a resposta, os casos e as perguntas dela.
3. **Pretensão salarial e dados pessoais ficam fora do áudio:** o texto passa pelo
   serviço de voz da Microsoft.
4. Instale uma vez: `pip install edge-tts` e o ffmpeg (`winget install ffmpeg`).
   Depois rode: `python -X utf8 ferramentas/gerar_audio.py "vagas/<processo>/audio" --album "<Empresa>"`.
   Leva de 5 a 15 minutos. Para refazer só algumas faixas: `--so 03 06`.
5. Diga onde ficaram os MP3 e que você gerou mas não ouviu: se ela achar uma
   palavra estranha, corrija o roteiro e regere só aquela faixa.

## 7. Perguntas que não deveriam ser feitas

Perguntas sobre filhos, plano de engravidar, estado civil, religião, idade ou
saúde são discriminatórias, mas ainda acontecem. Prepare com ela uma resposta
curta que volte ao trabalho ("Minha rotina está organizada para esta vaga; o
que posso contar é como eu...") e deixe claro que ela não é obrigada a
responder. Se ela quiser, ajude a anotar o que aconteceu (a gravação, se houver,
ajuda).

## 8. Entrevista em vídeo gravado

Algumas empresas mandam perguntas para ela gravar sozinha, com cronômetro. Na
preparação:

- Normalmente dá para ler a pergunta antes de começar a gravar, e às vezes
  regravar. Confira na tela inicial da plataforma e grave o clipe de teste.
- As perguntas costumam ser mais específicas que os temas do convite: tenha os
  casos prontos com detalhe.
- Pode haver pergunta de acompanhamento gerada a partir da resposta anterior. Dizer
  menos e com precisão.
- Logo depois de enviar, anote as perguntas exatas no `processo.md`. Elas dizem o
  que a próxima etapa vai querer aprofundar.

## 9. Gravar a conversa e analisar depois

A conversa ao vivo é o melhor material de treino que existe, e a memória dela
some em poucas horas. Proponha gravar e analisar.

**Consentimento primeiro.** Grave só com o entrevistador sabendo: no começo, ela
pergunta "Posso gravar a conversa só para as minhas anotações?". Se a pessoa
preferir que não, não grave, e use o plano B abaixo. Muitas plataformas (Zoom,
Meet, Teams) avisam todos quando alguém grava. A gravação é só dela: nunca
publicar nem compartilhar.

**Como gravar:**

- Conversa online: a gravação da própria plataforma, se ela tiver permissão, ou
  um gravador de tela no computador (no Windows, a Ferramenta de Captura grava a
  tela com áudio; o OBS Studio é gratuito).
- Conversa por telefone ou presencial: o gravador de voz do celular, com o mesmo
  consentimento.
- Guarde em `vagas/<processo>/gravacoes/`, com a data no nome.

**Plano B, sem gravação:** em até 30 minutos depois da conversa, ela dita tudo o
que lembra, de qualquer jeito, pelo microfone do app do Claude: as perguntas, o
que respondeu, o que o entrevistador comentou, o que ficou estranho. Você organiza.

**Transcrever:** o script transcreve no próprio computador, sem mandar o áudio
para nenhum serviço. Instale uma vez: `pip install faster-whisper`. Depois:
`python -X utf8 ferramentas/transcrever.py "vagas/<processo>/gravacoes/<arquivo>"`.
Ele grava o `.txt` ao lado do áudio, com o tempo de cada trecho. Na primeira vez,
baixa o modelo de transcrição (algumas centenas de MB).

**Analisar:** leia a transcrição inteira e grave `gravacoes/analise-AAAA-MM-DD.md`
com:

1. **As perguntas exatas** que fizeram, em ordem, e quanto tempo ela levou em cada
   resposta.
2. **O que funcionou:** respostas com estrutura, prova e número.
3. **O que ficou vago ou longo**, com uma versão melhor de cada resposta, usando
   só fatos da bíblia.
4. **Consistência:** números, datas e cargos que ela disse, comparados com a bíblia
   e o currículo. Se ela disse algo diferente, aponte e combine como corrigir (no
   follow-up, se for importante).
5. **Vícios de fala** que se repetem ("né", "tipo", "basicamente") e o ritmo, sem
   exagero: só o que atrapalha.
6. **Sinais do entrevistador:** o que ele aprofundou, o que pareceu preocupar, o
   que ele contou sobre o time e o cargo, as próximas etapas e o prazo.
7. **O que ela prometeu mandar ou fazer.**
8. **Para a próxima etapa:** o que estudar, que caso preparar melhor, que pergunta
   deve voltar.

Depois: um resumo da etapa na linha do tempo do `processo.md`, as perguntas novas
no `preparacao.md` e no `treino-claude.md`, e um rascunho de agradecimento (passo 10).
Os treinos também podem ser gravados e analisados do mesmo jeito: um simulado
gravado no celular e transcrito mostra o que ela não percebe falando.

## 10. Depois de cada etapa

- Registre no `processo.md` no mesmo dia.
- Pergunte sempre, na própria conversa, quais são as próximas etapas e o prazo.

**Follow-up e agradecimento** (sempre rascunho; quem envia é ela):
- Depois de cada entrevista, ofereça uma mensagem curta de agradecimento, em até
  24 horas, com um ponto específico da conversa e, se ela prometeu algo, o envio.
- Sem retorno 10 dias depois do prazo combinado (ou da candidatura), ofereça um
  follow-up curto. No máximo dois por processo.

## 11. Quando o processo terminar (com ou sem aprovação)

- Preencha "O que funcionou", "O que deu errado" e "Lições" no `processo.md`.
  Se houve recusa, registre a etapa e o motivo que deram, e no radar:
  `python -I -X utf8 proxima_vaga.py --marcar "<link>" --status reprovada --obs "<etapa e motivo>"`.
- Leve as lições mais importantes para a seção "Lições" de `vagas/README.md` e,
  se mudarem a forma de escolher vagas, para `radar/perfil.md`.
- Se o recrutador gostou do perfil mas a vaga não deu certo, anote o contato:
  recrutador que guarda o perfil é canal para a próxima vaga.
- Apague as gravações que não forem mais úteis; a análise escrita já guarda o que
  importa.
- Se for aprovada: ajude a avaliar a proposta (salário, benefícios, contrato) contra a
  régua da bíblia, e depois a atualizar bíblia, currículo e LinkedIn com o cargo
  novo.
