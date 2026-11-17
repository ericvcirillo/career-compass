# Etapa 2: currículo base

Objetivo: o currículo "mestre" em HTML e PDF, gerado da bíblia. É a base que o
gerador de candidatura (`/vaga`) adapta para cada vaga.

## Antes de escrever

Leia nesta ordem:

1. `biblia/biblia.md` (fonte de verdade)
2. `biblia/regras-de-escrita.md`
3. `modelos/cv-modelo.html` (estrutura e design a manter)

Se a bíblia tiver `[A CONFIRMAR]` em algo que vai para o currículo (datas,
cargos, números), pergunte antes.

## Convenções da área

Currículo bom em tecnologia não é currículo bom em enfermagem, docência, direito
ou chão de fábrica. Antes de montar, pesquise o que recrutadores da área dela no
Brasil esperam e diga em uma linha o que encontrou. Exemplos:

- **Saúde, direito, engenharia, contabilidade, psicologia:** registro de classe
  logo abaixo do nome.
- **Carreira acadêmica e pesquisa:** link do Lattes; publicações e orientações
  ganham seção própria; pode passar de duas páginas.
- **Áreas criativas:** link do portfólio no topo; currículo mais curto.
- **Operação, logística, indústria, manutenção:** CNH e categoria, NRs e
  certificações técnicas com validade, disponibilidade de turno.
- **Varejo, atendimento e serviços:** disponibilidade de horário e de escala.
- **Concurso público:** o formato costuma vir no edital.

Troque, acrescente ou remova seções do modelo conforme a área. O que não muda
são as regras de escrita e o "nunca invente".

## Decisões rápidas com a pessoa

- **Foco do currículo base:** o cargo-alvo principal da parte 6 da bíblia. Se
  ela mira dois caminhos bem diferentes (por exemplo, analista de dados e
  analista financeiro), proponha duas versões base, uma por caminho.
- **Inglês:** se ela tem inglês para entrevista e mira vagas em inglês ou
  empresas internacionais, faça também `cv-en.html`. Senão, só o português.

## Como montar

Parta de `modelos/cv-modelo.html`, mantendo CSS, tipografia e hierarquia. Os
comentários no modelo explicam cada seção.

- **Cabeçalho:** nome, linha de posicionamento (cargo-alvo e 2 ou 3 áreas fortes,
  em caixa alta curta) e contato (cidade e estado, telefone, e-mail, LinkedIn,
  site ou portfólio se houver). Sem CPF, RG, endereço completo, foto, idade ou
  estado civil.
- **Resumo:** 3 a 5 linhas. Quem ela é profissionalmente, o que entrega e o
  diferencial, com 1 ou 2 números da bíblia.
- **Experiência:** do mais recente ao mais antigo. Empresa, datas (Mmm/AAAA),
  cargo. De 3 a 6 bullets nos empregos recentes, 2 ou 3 nos antigos, uma linha
  ou nada nos muito antigos e fora da área. Cada bullet com o que ela fez e, se
  houver, o resultado. Comece pelos bullets mais fortes para o cargo-alvo.
  Varie o começo das frases.
- **Projeto em destaque:** só se a bíblia tiver um case forte (parte 3). Senão,
  remova a seção.
- **Competências:** linhas por categoria, com o que é verdadeiro e relevante para
  o cargo-alvo. Idiomas com o nível real.
- **Formação** e, se houver, **cursos e certificações** relevantes e válidos.
- **Palavras-chave:** os sistemas de triagem (Gupy e similares) e os
  recrutadores procuram os termos do cargo-alvo. Use os que são verdadeiros para
  ela dentro do texto (resumo, bullets, competências), com o nome que o mercado
  usa. Não faça lista solta de palavras no rodapé: recrutador percebe e
  desconfia.

**Tamanho:** uma página para até uns 5 anos de experiência, duas para mais que
isso. Mais de duas só onde a área espera (carreira acadêmica, por exemplo).

## Casos que pedem cuidado

Sempre sem mentir datas nem apagar fatos que o recrutador vai conferir:

- **Pausa de carreira:** entra como uma linha na experiência, na posição da data
  ("Pausa de carreira, 2019 a 2024: cuidado da família; voluntariada em X;
  curso de Y"). Sem pedir desculpa, sem detalhe íntimo.
- **Empregos curtos:** pode agrupar freelas e trabalhos curtos parecidos numa
  linha ("Freelancer de tráfego pago, 2021 a 2022, 7 clientes"). Terceirizada:
  "Cielo (via empresa X)". Omitir um emprego é escolha dela, desde que não deixe
  buraco que ela não saiba explicar na entrevista.
- **Idade:** currículo não leva idade nem foto. Empregos muito antigos podem
  virar uma linha ("Antes de 2006: oficinas e ferramentaria"); o ano de
  formação pode sair. Nunca mude datas.
- **Curso trancado ou incompleto:** "Engenharia de Produção, FEI (3 semestres
  cursados)" ou fora do currículo, como ela preferir. Nunca de um jeito que
  pareça em andamento ou concluído.
- **Mudança de área:** traduza a experiência para a linguagem do cargo novo sem
  aumentar escala nem trocar a natureza do trabalho ("planejei aulas para 280
  alunos" pode virar "desenhei trilhas de aprendizagem para 280 alunos"; não
  vira "pesquisa com usuários"). Projeto de curso ou conceitual leva o rótulo
  ("projeto do curso EBAC, conceitual") e vem com o link do portfólio.
- **Só o ano:** quando ela não sabe o mês, use só o ano nas duas pontas, de
  forma consistente.
- **Profissões regulamentadas:** registro (CRM e RQE, CRP, OAB, CREA, COREN...)
  logo abaixo do nome, com número e estado. Título de especialista só com o
  registro correspondente.
- **Área operacional:** uma página, mesmo com muitos anos de experiência.
- **Busca discreta:** se ela está empregada e não quer que a empresa saiba,
  combine o que pode aparecer.
- **Contato:** sem telefone e e-mail o currículo não pode ser enviado. Ajude a
  criar um e-mail profissional se ela não tiver.

## Salvar e gerar o PDF

- `curriculo/cv-pt.html` (e `curriculo/cv-en.html`, se fizer).
- PDF com o nome dela: `curriculo/Nome_Sobrenome_CV.pdf` (e `..._CV_EN.pdf`).
  Siga `modelos/gerar-pdf.md`.
- Confira o PDF: número de páginas, nenhuma linha cortada entre páginas, nenhum
  `{{marcador}}` ou comentário sobrando.

## Revisão final (faça antes de mostrar)

Faça a conferência do `CLAUDE.md` e, além dela:

- Todo fato está na bíblia? Algum número sem origem?
- Regras de escrita cumpridas (sem emojis, sem travessões, sem adjetivos vazios)?
- Cargos e datas batem com a bíblia?
- Um recrutador que lê só o topo (10 segundos) entende o que ela faz e para qual
  vaga serve?

## Entrega

Mostre: o caminho do PDF, um resumo das escolhas (foco, o que entrou em
destaque, o que ficou de fora e por quê) e pergunte se quer ajustes. Depois
atualize o Status no `CLAUDE.md` e proponha o LinkedIn (`/linkedin`).
