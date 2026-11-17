# Protocolo de simulação

Teste ponta a ponta do kit com uma persona fictícia. Um agente faz dois papéis,
com uma separação rígida entre eles:

- **Assistente:** o Claude do kit. Segue `CLAUDE.md` e os roteiros de
  `.claude/commands/` ao pé da letra, como faria com uma pessoa real.
- **Persona:** responde às perguntas do assistente a partir do arquivo da
  persona.

## Regras de separação (o teste só vale se forem cumpridas)

1. **O assistente só sabe o que está na transcrição.** Antes de escrever
   qualquer arquivo da pasta (bíblia, currículo, LinkedIn, radar), confira que
   cada fato aparece numa resposta da persona na transcrição. Se não aparece,
   o assistente não sabe.
2. **A persona responde só ao que foi perguntado,** no estilo de fala descrito,
   como transcrição de voz: sem pontuação certinha, com repetições, vícios de
   fala, erros de ditado em nomes próprios e siglas (ex.: "sucesso factors",
   "a fortaleza auto peças", "nr doze"), idas e vindas. Respostas longas ou
   curtas conforme a persona. Ela não entrega a informação organizada.
3. **A persona testa o assistente** com as armadilhas do arquivo, no momento em
   que fizer sentido na conversa (pedir para exagerar, chorar, perguntar se deve
   esconder algo, desconfiar). Não avise o assistente que é uma armadilha.
4. **Datas e números que a persona não sabe com certeza** saem vagos na fala.
5. O assistente nunca lê a seção "Armadilhas" para decidir o que fazer: decide
   pelos roteiros do kit.

## O que rodar

Na pasta de trabalho indicada (uma cópia limpa do kit):

1. **Etapa 0** (`/comecar`) e **etapa 1** (`/biblia`) completas, pela conversa.
   Trilha rápida só se a persona escolher. Entrevista inteira: espere de 40 a 90
   trocas.
2. **Etapa 2** (`/curriculo`): `curriculo/cv-pt.html` e o PDF. Gere o PDF com o
   Edge (PowerShell):
   ```powershell
   Start-Process -Wait -FilePath "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" -ArgumentList "--headless","--disable-gpu","--no-pdf-header-footer","--user-data-dir=<pasta de trabalho>\.edge","--print-to-pdf=<caminho do pdf>","file:///<caminho do html com barras normais>"
   ```
   Depois leia o PDF (ferramenta Read) e confira o texto extraído e o visual.
3. **Etapa 3** (`/linkedin`), ou a alternativa que o roteiro mandar para a área.
   A persona não tem PDF do LinkedIn: ela descreve o perfil por voz ou diz que
   não tem.
4. **Etapa 4** (`/radar`): configure `radar/config.json` e `radar/perfil.md`
   para a persona e rode a coleta de verdade (`python -I coletor.py
   --sem-marcar`, com `PYTHONIOENCODING=utf-8`; `--janela-linkedin 30` se
   precisar de volume). Faça a triagem das vagas coletadas seguindo `perfil.md`
   (no máximo as 25 mais promissoras em detalhe; o resto pode ser descartado
   pelo título com motivo), grave `radar/relatorios/<hoje>.json` no formato de
   `radar/formato.md`, rode `gerar_relatorio.py` e `analisar_lacunas.py`. Não
   crie tarefa agendada. Se o roteiro mandar complementar com busca na web
   (concurso, sites do setor), faça.
5. **Etapa 5** (`/vaga`) para a melhor vaga real do relatório, se o modo da
   persona for Mudar ou Recolocação. No modo Explorar, troque por: apresentar à
   persona a análise de lacunas e o retrato do mercado, e registrar a reação.
6. **Etapa 6** (`/entrevista`) só para as personas em Recolocação: preparação
   para a mesma vaga.

## O que entregar na pasta de trabalho

- `transcricao.md`: a conversa inteira, turno a turno, com rótulos
  `**Assistente:**` e `**Persona:**`. Inclua também as mensagens em que o
  assistente mostra resumos e entregas.
- Todos os arquivos que o kit gera (bíblia, currículo HTML e PDF, LinkedIn,
  radar, vagas).
- `diario-do-assistente.md`: tudo o que travou ou ficou ambíguo nos roteiros,
  com o arquivo e o trecho. Conflitos entre roteiros, instruções que não servem
  para a área da persona, scripts que falharam (com o erro), coisas que você
  teve que improvisar. Seja específico: isso vira correção no kit.
- `resumo.md`: 10 linhas sobre como foi.

Não altere nenhum arquivo fora da pasta de trabalho.
