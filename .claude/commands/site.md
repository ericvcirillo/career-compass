# Etapa 7: site pessoal (opcional)

Objetivo: uma página pública que apresenta a pessoa a recrutadores e gestores,
com o currículo para baixar. Antes de construir, decida com ela se vale a pena.

## 1. Vale a pena?

Faz mais diferença em áreas onde mostrar trabalho conta: tecnologia, design,
marketing, comunicação, produto, dados, consultoria, quem tem projetos ou
portfólio. Em áreas onde o processo é quase todo por currículo e Gupy, o LinkedIn
bem feito costuma bastar.

Diga a sua leitura em duas linhas, com base na bíblia, e deixe ela decidir. Se
não for agora, marque a etapa como "pulada" no `CLAUDE.md`.

## 2. Conteúdo (da bíblia, em primeira pessoa)

- **Topo:** nome, posicionamento em uma linha, uma frase de impacto, botões
  "Baixar currículo" e "LinkedIn".
- **Sobre:** a trajetória em um ou dois parágrafos.
- **Projetos ou cases:** se houver (parte 3 da bíblia), cada um no formato
  "o problema" e "o que eu fiz", com resultado. Só o que a bíblia sustenta.
- **Experiência:** linha do tempo enxuta.
- **Competências.**
- **Contato:** e-mail e LinkedIn. Telefone, só se ela quiser.

Nunca entra: a parte 6 da bíblia (objetivos, salário, motivo da saída), dados de
cliente sob sigilo, CPF, endereço. Nada de "estou procurando emprego" no site,
a não ser que ela peça.

Bilíngue (PT e EN, com um botão de troca) só se ela mira vagas em inglês.

## 3. Formato e visual

- Padrão: **uma página só**, `site/index.html`, autocontida (HTML e CSS no mesmo
  arquivo, sem bibliotecas), rápida e boa no celular. Com o currículo em
  `site/cv.pdf` e, se ela quiser, uma foto em `site/foto.jpg` (rosto, fundo
  neutro).
- Visual sóbrio e profissional, com a mesma linha do currículo: tipografia
  limpa, preto e cinzas, muito espaço em branco, um único tom de destaque se ela
  quiser cor. Nada de efeitos chamativos.
- SEO básico: `<title>` com nome e cargo, descrição, e uma imagem de
  compartilhamento se der.
- Se ela já tem gosto definido (um site que admira), use como referência.
- Se ela for de tecnologia e quiser algo maior (várias páginas, bilíngue com
  rotas, gerador de site), proponha e combine antes.

Siga `biblia/regras-de-escrita.md`. Mostre a página pronta antes de publicar.

## 4. Publicar

Ofereça as opções e ajude no passo a passo da que ela escolher (os serviços mudam
de tela com frequência; confira na hora):

- **Netlify Drop:** a mais simples. Ela entra em app.netlify.com/drop e arrasta a
  pasta `site/`. Sai um endereço gratuito, que dá para renomear depois de criar a
  conta.
- **Vercel** ou **GitHub Pages:** boas para quem já tem conta ou é de tecnologia.
- **Domínio próprio** (nome.com.br ou nome.com): opcional, pago por ano.
  Registro.br para .com.br.

Depois de publicar: link no LinkedIn (Destaques e seção de contato) e no
cabeçalho do currículo.

## 5. Manutenção

Quando a bíblia ou o currículo mudarem (cargo novo, projeto novo), atualize o site
também e publique de novo.
