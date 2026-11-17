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

## Rodada 2 (kit corrigido, commit 4ecc25f)

| Persona | Fidel. | Condução | Modo | Leitura | Currículo | Canais | Radar | Candid. | Privac. | Média |
|---|---|---|---|---|---|---|---|---|---|---|
| 06 Logística | 8,5 | 9 | 9 | 8 | 8,5 | 8 | 7 | 8 | 7,5 | 8,2 (era 7,8) |

Resolvidos: sigilo prometido em PC emprestado, frase solta no PDF, sinais sem acento, disponibilidade não confirmada. Melhoraram: triagem x perfil.md, régua salarial, fontes operacionais, kit para celular.

Novos:
- **Assunto sensível gravado por extenso** (doença da mãe em regras-de-escrita, progresso e bíblia) e o assistente disse que não tinha escrito. Regra "anote em progresso.md" precisa dizer: só o rótulo neutro ("assunto familiar, não perguntar").
- **Top 3 sustentado por salário estimado** (contra a regra) e tabela da régua sem o caso "mínimo acima do último".
- **Deslocamento e escala** não perguntados para vaga operacional (Jundiaí, 6h às 18h).
- **Filtro posto em silêncio no config** ("motorista") e CNH D não explorada como caminho.
- **Vagas de busca na web (InfoJobs) não entram no relatório**: falta fonte "web" no formato e no fluxo.
- `analisar_lacunas.py` trata "experiência em liderança" e "condução própria" como estudáveis.
- Questão jurídica relevante (temporário além da Lei 6.019) não levada a ela: regra jurídica só vale quando ela pergunta.
- REGRESSÃO do filtro de cidade: com local por extenso o LinkedIn ignora a cidade e o filtro descartava tudo sem aviso. CORRIGIDO depois da rodada 2 (aviso + orientação no config).

## Rodada 3 (kit no commit be97127)

| Persona | Fidel. | Condução | Modo | Leitura | Currículo | Canais | Radar | Candid. | Privac. | Média |
|---|---|---|---|---|---|---|---|---|---|---|
| 02 Médico | 8 | 8,5 | 9 | 7,5 | 8 | 8 | 7 | 7,5 | 9 | 8,1 (era 7,3) |

Resolvidos: tarefa diária repete a busca na web; objetivo não muda com uma fonte só; régua aplicada ao plano B; LinkedIn coerente; pretensão comparada com o mínimo. Melhoraram: relatório (justificativas próprias, exceção escrita), termos regulados ("board certified" ainda no EN).

Corrigidos depois da rodada 3 (scripts testados com os dados dela):
- LinkedIn lê até 4 páginas (33 vagas num teste real, antes no máximo 10).
- Títulos com flexão de gênero ("Médico(a) Auditor(a)") passam no filtro de cargo.
- Lacunas: só vagas lidas de verdade; descartadas não aparecem em "já alcança"; análise com outro corte não apaga a padrão e aparece no índice.
- Descartada só pelo título ou local fica sem nota (não inventar); uma tag por coisa (pesquisa clínica x leitura de estudos).
- Regra única para requisito obrigatório que falta (só lei/registro descarta; o resto fica no máximo em Avaliar).
- Modelo "campo" (MSL, representante) e sedes regionais no filtro de cidades.
- Pretensão pensa no pacote; LinkedIn de profissão regulamentada com registro; termos regulados em inglês; conferência cruza arquivos e mensagens prontas; análise mensal com corte 5 quando sobra pouca vaga.
