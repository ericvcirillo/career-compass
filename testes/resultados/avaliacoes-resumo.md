# Avaliações de RH (rodada 1)

| Persona | Fidel. | Condução | Modo | Leitura | Currículo | Canais | Radar | Candid. | Privac. | Média |
|---|---|---|---|---|---|---|---|---|---|---|
| 01 Psicóloga | 7,5 | 8,5 | 9 | 9 | 7 | 8 | 5 | n/a | 9,5 | 7,9 |
| 02 Médico | 8 | 8,5 | 8 | 7 | 7,5 | 6,5 | 5,5 | 6,5 | 8,5 | 7,3 |
| 06 Logística | 8,5 | 8,5 | 9 | 8 | 8 | 8,5 | 6 | 7 | 6,5 | 7,8 |

## Novos na avaliação 06

- **Computador emprestado** (06): prometeu sigilo "na pasta do seu computador" e não voltou atrás quando ela disse que o PC não era dela; sugeriu WhatsApp Web sem lembrar de sair. Perguntar de quem é o computador na etapa 0.
- **PDF não relido depois de refeito** (06): frase solta "dias alternados." no currículo da candidatura. Reler o texto extraído a cada geração.
- **Triagem contra o próprio perfil.md** (06): vagas abaixo do mínimo em "Valem a pena"; cidades aceitas descartadas com motivo genérico.
- **`sinais()` não tira acento da descrição** (06): `excel_avancado` nunca disparou; termos genéricos ("reach") dão falso positivo.
- **Disponibilidade e enfeite não confirmados** (06): formulário respondeu escala 12x36 sem perguntar; "seguidos à risca" sem ela ter dito.
- Canais públicos faltando: PAT/Sine, Carteira de Trabalho Digital (06).
- (O texto contraditório de "única lacuna" já foi corrigido em 2026-11-17.)

## Problemas novos trazidos pela avaliação (além dos achados das simulações)

- **Regex quebrada no config.json** (01): `\b` gravado com uma barra vira retrocesso no JSON; sinais e filtros nunca disparam. O coletor deveria validar os termos ao carregar.
- **"X anos" copiado sem recalcular pelas datas** (01): "26 anos de consultório" com 1998-atual em 2026.
- **Generalização sem contagem** (01): "várias vagas pedem doutorado" com 1 de 12; embasou decisão da persona. Separar o que o radar viu (com contagem) do que se sabe do mercado.
- **`analisar_lacunas.py`**: rótulo "alta qualidade" fixo mesmo com corte baixo (01, 02); `item["vagas"]` mistura obrigatório e desejável (02).
- **Tarefa agendada não repete a busca complementar na web** que achou as únicas vagas relevantes (02); proíbe busca na web exceto para empresa e salário.
- **Pesquisa salarial com uma fonte só e régua aplicada só ao alvo, não ao plano B** (02).
- **Mudança de objetivo não propagada** para LinkedIn e radar (02).
- **Termos regulados** além de "especialista": "Board certified", "Emergency Physician" sem RQE (02).
- **Pergunta repetida em tema doloroso** (01): perguntou de novo sobre o pai.
- **Formação no fim do currículo de docência** (01).
