# Etapa 4: radar de vagas

Objetivo: configurar o radar para o perfil da pessoa, testar, rodar o primeiro
relatório e deixar uma tarefa agendada rodando todo dia. O funcionamento está em
`radar/README.md`.

Precisa da bíblia pronta (principalmente a parte 6, objetivos). O currículo base
ajuda a escrever o "ângulo do currículo" de cada vaga.

## 1. Calibragem com a pessoa (rápida, quase tudo já está na bíblia)

Leia `biblia/biblia.md` e proponha, em vez de perguntar do zero. Confirme uma
coisa por vez:

1. **Cargos que entram:** monte a lista com os cargos-alvo e o plano B da bíblia,
   com as variações de nome que o mercado usa (sinônimos, níveis, inglês). "Vou
   procurar vagas com estes nomes: ... Falta algum? Algum que não faz sentido?"
2. **O que derruba:** níveis que não servem (estágio, júnior, diretor), áreas
   parecidas mas erradas (por exemplo "analista financeiro comercial" para quem é
   de FP&A).
3. **Local:** remoto no Brasil? Para presencial e híbrido, quais cidades?
4. **Contrato e salário:** confirme o último salário, o mínimo e o alvo, e se PJ
   entra.
5. **Volume:** "Prefere receber poucas vagas muito boas ou mais vagas para
   escolher?" Com prazo curto, costuma valer mais volume.
6. **Empresas-alvo** (opcional): empresas que ela gostaria muito de entrar.
7. **Vagas internacionais:** só se a bíblia diz que interessa e o inglês permite.
8. **Alertas do LinkedIn por e-mail** (opcional): se ela já recebe alertas e o
   Gmail estiver conectado ao Claude, a tarefa pode ler esses e-mails (só leitura).

**Cobertura das fontes.** O radar busca na Gupy, no LinkedIn e em empresas
específicas, o que cobre bem vagas de empresa privada (corporativo, varejo,
indústria, saúde privada, serviços). Se o objetivo dela estiver em outro lugar,
diga isso com clareza e combine o complemento:
- **Concurso público:** não está nessas fontes. A tarefa diária pode buscar na
  web os editais abertos para os cargos dela e listar à parte.
- **Área com sites próprios** (vagas de professor, de saúde, de um setor
  específico): descubra quais são e inclua na tarefa diária como busca na web.
- **Autônomo ou freelancer:** o radar serve mais para ler o mercado (o que
  pedem, quanto pagam) do que para achar clientes. Diga isso.

- **Área operacional, varejo e serviços:** Gupy e LinkedIn trazem pouco. Inclua
  na tarefa diária buscas na web no Indeed, InfoJobs, agências e Sine/PAT da
  cidade.
- **Empresas que publicam em Workday, SuccessFactors ou site próprio** (indústria
  farmacêutica, grandes empresas): ponha cada uma no cadastro `radar/empresas.json`
  com a página de carreiras (grave uma lista com `{"nome": ..., "site_carreiras":
  ...}` num arquivo e rode `python -I -X utf8 empresas.py --juntar <arquivo>`). Elas
  entram no rodízio: a tarefa diária abre algumas páginas por dia.

As buscas complementares vão para `radar/perfil.md`, seção "Fontes
complementares", e o texto da tarefa manda repeti-las todo dia. As vagas que elas
acham entram no relatório como as do coletor (fonte `web: <site>`), não só nas
observações. Uma busca que só
funcionou na calibragem e não entra na tarefa deixa o radar cego no dia
seguinte.

**Salário de mercado:** pesquise a faixa do cargo-alvo e do plano B com pelo
menos duas fontes. Se o mínimo dela fica acima do que o mercado paga, avise com
as fontes e ofereça rever o objetivo, em qualquer modo. Se o objetivo mudar,
siga a regra "Mudança de objetivo" do `CLAUDE.md`.

## 2. Preencha os arquivos

- **`radar/config.json`:** cargos (incluir e excluir), local, termos de busca da
  Gupy e do LinkedIn (os 4 a 8 termos mais usados nos títulos de vaga da área),
  modos do LinkedIn (remoto no Brasil e/ou presencial e híbrido na cidade dela),
  agregadores (desligados, a não ser que ela mire vagas internacionais) e
  empresas-alvo. Para cada empresa-alvo, descubra na web se a página de vagas
  usa Greenhouse, Lever ou Ashby e qual é o token (o nome no link). Empresa que
  publica só na Gupy ou no LinkedIn não precisa entrar na lista: essas fontes já
  cobrem. Ao terminar, mude `"configurado"` para `true` e ponha o nome.
- **`radar/perfil.md`:** preencha todos os colchetes a partir da bíblia: objetivo,
  prazo, régua salarial, resumo da pessoa, os critérios de modelo e local, as
  regras de match (o que ela cobre bem, o que é desconto) e os números da
  decisão conforme o volume que ela pediu. Apague os textos de exemplo.
- **`radar/tarefa-agendada.md`:** preencha nome e caminho da pasta.

## 3. Teste a coleta

Na pasta `radar/`, rode `python -I -X utf8 coletor.py --sem-marcar` (ou `python3`). Se
não houver Python, veja "Sem Python" abaixo.

Olhe o resultado:

- **Fonte com erro:** investigue. A Gupy usa o portal público, sem documentação
  oficial; se der erro, baixe a resposta crua, veja o que mudou (endereço,
  parâmetros, nomes dos campos) e ajuste a função `gupy` em `coletor.py`. O
  LinkedIn às vezes bloqueia por excesso de pedidos (HTTP 429): o coletor já
  espera e tenta de novo.
- **Zero vagas:** termos estreitos demais ou filtro de local apertado. Amplie.
- **Centenas de vagas:** termos largos demais. Aperte o `excluir`.
- **Calibre com ela:** mostre uns 15 títulos que vieram (cargo, empresa, local) e
  pergunte quais ela abriria. Ajuste os termos com o que ela disser. Repita até
  a amostra fazer sentido.

## 4. Primeiro relatório

Rode o radar completo uma vez, seguindo o texto de `radar/tarefa-agendada.md`
(coleta de verdade, sem `--sem-marcar`, triagem, verificação, JSON, HTML). Para
a primeira rodada, use uma janela maior do LinkedIn: `--janela-linkedin 30`.

Mostre o resumo e diga para ela abrir `radar/relatorios/index.html` no
navegador. Explique em poucas linhas como ler:

- **Top 3:** aplicar já. Para cada uma, é só pedir "vamos fazer a candidatura da
  vaga X" (etapa `/vaga`).
- **Valem a pena:** aplicar quando der, depois do Top 3.
- **Avaliar:** falta um dado ou tem um bloqueio; vale uma olhada.
- **Fila de candidatura:** as recomendadas de todos os dias que ainda esperam
  por ela. Para pegar a próxima, é só pedir "qual a próxima vaga?"
  (`/proxima-vaga`). Quando ela contar que enviou ou pulou uma vaga, você
  registra, e a fila anda.
- **Descartadas:** ficam registradas para a análise de lacunas.
- **Notas:** qualidade (o que a vaga oferece) + match (quanto a experiência dela
  cobre) - incerteza (o que não deu para confirmar), de 0 a 20.

Pergunte se as notas fazem sentido. Se ela discordar de alguma, ajuste as regras
em `perfil.md` (é para isso que ele existe).

## 5. Agende

- Se esta sessão tiver uma ferramenta de tarefas agendadas, crie a tarefa você
  mesmo: diária, em dia útil, de manhã (pergunte o horário; no modo Explorar,
  uma vez por semana basta), com o texto de
  `radar/tarefa-agendada.md` e acesso a esta pasta. Diga qual horário ficou.
- Se não tiver, explique que a tarefa se cria no app desktop do Claude, na parte
  de tarefas agendadas, colando o texto de `radar/tarefa-agendada.md`, e ofereça
  ajuda passo a passo.
- Lembre: a tarefa precisa do computador ligado e do app do Claude aberto no
  horário.

## Sem Python

Os scripts só precisam do Python 3, sem bibliotecas extras. Se a sessão rodar
num ambiente que já tem Python (por exemplo, uma sandbox do próprio Claude),
use ele. Se precisar instalar no Windows, oriente: Microsoft Store, buscar
"Python 3" e instalar a versão mais recente; depois feche e abra o app do Claude.

## Depois

- A cada processo encerrado, a lição entra em `radar/perfil.md` (seção "Lições
  dos processos reais").
- Uma vez por mês, comente com ela a análise de lacunas: o que estudar para
  destravar mais vagas. Se ela mira caminhos diferentes, rode uma vez por
  caminho (relatórios separados por cargo-alvo). No modo Explorar, esse é o
  principal entregável do radar:
  traga também o retrato do mês (que cargos e faixas salariais apareceram para o
  objetivo dela, o que mudou desde o mês anterior) e, se fizer sentido, sugira
  ajustar os objetivos na bíblia.
- Atualize o Status no `CLAUDE.md`.
