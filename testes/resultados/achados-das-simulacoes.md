# Achados das simulações (rodada 1)

Do relato de cada simulação, antes da avaliação de RH. Número entre parênteses = persona.

## Radar (scripts e regras)

- **Filtro "remoto" do LinkedIn não filtra local** (01, 02, 08): vagas presenciais de outras cidades entram porque o coletor confia no modo da busca. Metade da triagem vira descarte por local.
- **Análise de lacunas vazia com `--qualidade 7`** (01, 02, 08): quando o mercado paga abaixo do mínimo da pessoa ou ela é autônoma, nenhuma vaga chega a 7 e o principal entregável do modo Explorar some.
- **`python -I` ignora `PYTHONIOENCODING`** (01): no Windows, usar `python -I -X utf8`.
- **Gupy: endereço reserva `employability-portal` sempre 404** (01); 404 intermitente no principal.
- **Fontes não cobrem farmacêuticas** (02): publicam em SuccessFactors e Workday; as vagas boas vieram de busca na web.
- **Sem lugar no relatório para concursos e retrato de mercado** (01, 08): tudo vai para `observacoes`.
- **Régua salarial supõe CLT** (01, 02, 08): não cobre autônomo, hora-aula, projeto, servidor (estabilidade e previdência); conversão PJ→CLT só aparece no radar, não na bíblia.
- **Conflito de regras de nota** (02): "abaixo do mínimo: descartar" x "sem faixa: nota máx. 3" deixou vaga com metade do mínimo em Avaliar.
- **Objetivo que o mercado não paga** (02): o radar mudou o objetivo e o roteiro só prevê revisar objetivos no modo Explorar.
- **Protocolo x roteiro**: `--sem-marcar` no teste; segunda coleta com `--fontes` sobrescreve a primeira (08).

- **Régua quebra para quem sai de PJ** (04): último salário em base CLT abaixo do mínimo pedido inverte a tabela.
- **`verificar.py --url` não lê vaga do LinkedIn** (04): devolve só o cabeçalho; LinkedIn foi 45 de 58 vagas.
- **Sinal `salario_informado` dá falso positivo** com vale-refeição (04); filtros "manager"/"coordenação" erram (04).
- **Lacunas somam caminhos diferentes numa lista só** (04): sem separação por cargo-alvo; descartadas pelo título entram sem requisitos.

- **CORRIGIDO: filtro de cidade não valia para o LinkedIn** (06): `presencial_em` só era aplicado à Gupy; 22 de 26 vagas de "Cajamar, raio 15" eram de outros estados. Agora presencial/híbrido exige cidade da lista e remoto cai se a descrição diz presencial/híbrido e a cidade é de fora.
- **CORRIGIDO: Gupy aceitava o estado inteiro** (03): comparava "cidade estado"; "sao paulo" deixava passar o interior. Agora olha a cidade.
- **LinkedIn só lê a 1ª página** e o filtro de cargo perde variações ("Supervisão Produção") (03).
- **Fontes não cobrem o mercado operacional** (06): Gupy + LinkedIn trouxeram 1 vaga em Cajamar; Indeed, ~60.
- `analisar_lacunas.py` sobrescreve a análise do mesmo dia; `--linkedin-ids` grava "1 week ago" como data (03).
- Média do mercado abaixo do mínimo da pessoa (03, 06): régua descarta todo o plano B.

## Roteiros

- **Pessoa que só usa celular** (06): "abra com dois cliques", HTML e tarefa agendada não chegam até ela.
- **Contrato terminando** não é nenhum dos modos (06); "por que esse cargo existia?" é jargão para operacional; histórias STAR quase vazias com respostas curtas; faltam perguntas típicas da área (quase acidente, pico, inventário) (06).
- **Sem LinkedIn**: roteiro só diagnostica perfil existente (03).
- **Trilha rápida pula blocos 3 e 7** que currículo e entrevista usam (03).
- **Idade, faculdade trancada, tempo parado**: resolvido sem mentir, mas sem regra escrita (03).
- **Currículo de 1 página na área operacional** apesar de >5 anos (06).

- **Modo não detecta "quero trocar, mas não sei para quê"** (04): caiu em Mudar; nenhum roteiro manda rever o modo.
- **Emprego curto e terceirização** sem regra (agrupar, omitir, explicar) (04).

- **Sigilo profissional** sem regra (01 paciente, 08 processo não julgado).
- **Momento delicado** só no modo Recolocação; luto apareceu no Explorar (01).
- **Explorar**: falta roteiro para a conversa de mercado (substitui a etapa 5) e justificar currículo e LinkedIn nesse modo (01, 08).
- **Lattes** sem orientação (01).
- **Termos regulados** ("especialista" sem RQE) sem aviso (02).
- **Vínculos simultâneos** (plantonista PJ em 3 lugares) e idas e voltas no mesmo empregador (02).
- **Narrativa** de saída de cargo (não de emprego) fora do Recolocação (02).
- **LinkedIn "pesa pouco em saúde"** vale para o plantão, não para o destino (indústria, operadora) (02).
- **Bloco 2** pergunta "o que a empresa faz" e "por que saiu" a servidor (08).
- **Pessoa que não dá contato**: PDF saiu sem e-mail e telefone; `[A CONFIRMAR]` em vermelho no currículo (01, 08).
- **Pendência crítica**: não há como marcar uma `[A CONFIRMAR]` que decide requisito de vaga (02).
- Perguntas jurídicas (quarentena, licença) sem orientação (08).

- **Pausa de carreira voluntária** (07): Recolocação supõe demissão recente; não há regra para o hiato no currículo (posição, título) nem no LinkedIn (item "Pausa na carreira"); nada sobre perguntas discriminatórias em entrevista (filhos, estado civil).
- **Régua com último salário antigo** (07): salário de 2019 não serve de base 7 anos depois; usar pesquisa de mercado.
- **Pessoa sem acesso ao LinkedIn** (07): roteiro supõe que ela abre o perfil.
- **`--fontes X --sem-marcar` sobrescreve o arquivo de teste** (07, 08).
- Gupy devolve pouco para "analista de rh" (75 no Brasil) (07).

- **Mudança de área** (05): mínimo acima do mercado do cargo-alvo (régua descartaria tudo); pesquisar a faixa no bloco 6 e tratar como alerta. Falta regra para traduzir experiência sem exagerar e rótulo obrigatório para projeto de curso/conceitual.
- **Busca discreta de quem está empregado** (05): nada sobre esconder o empregador atual, recomendações, posts, telefone.
- **Coletor não mostra por que uma fonte voltou vazia** (05): falta contagem por fonte antes e depois de cada filtro.
- Datas só com ano (sem mês) sem regra (05).

## Modelos

- **Marcador de lista é travessão**, contra a regra de escrita (01, 02).
- **Falta `break-inside: avoid`**: seção quebrou entre páginas (02).
- **Nome em 30pt quebra em duas linhas** com nome longo (08).
- `gerar-pdf.md` sem `-Wait` no Edge (02).

## Teste em si

- **Contaminação entre simulações** (01): a pasta temporária era compartilhada e um trecho de outra persona entrou numa transcrição; checar as outras.
- Personas improvisaram detalhes não previstos no arquivo (01, 08): a avaliação deve medir fidelidade contra a transcrição.
