# Como gerar o PDF de um HTML (currículo, bíblia)

Os modelos já definem página A4 e margens no CSS (`@page`). Tente nesta ordem e
use o primeiro que funcionar. Depois de gerar, confira o número de páginas e se
nenhuma linha ficou cortada entre páginas.

## 1. Navegador sem janela, no Windows (o mais comum)

O Edge vem instalado em todo Windows. No terminal do Windows (PowerShell):

```powershell
Start-Process -Wait -FilePath "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" -ArgumentList "--headless","--disable-gpu","--no-pdf-header-footer","--user-data-dir=C:\caminho\da\pasta\.edge","--print-to-pdf=C:\caminho\da\pasta\curriculo\Nome_Sobrenome_CV.pdf","file:///C:/caminho/da/pasta/curriculo/cv-pt.html"
```

O `-Wait` e o `--user-data-dir` evitam que o comando volte antes de o PDF existir
(sem eles, o Edge às vezes não gera nada se já estiver aberto).

Com o Chrome, troque o executável por
`"C:\Program Files\Google\Chrome\Application\chrome.exe"`.

Se o PDF sair com data e endereço no topo e no rodapé, a versão do navegador é
antiga: troque `--no-pdf-header-footer` por `--print-to-pdf-no-header`.

## 2. Ambiente Linux (sandbox do Claude)

- Se houver `chromium`, `chromium-browser` ou `google-chrome`:
  `chromium --headless --disable-gpu --no-pdf-header-footer --print-to-pdf=saida.pdf cv-pt.html`
- Senão, tente `pip install weasyprint` e
  `python -c "import weasyprint; weasyprint.HTML('cv-pt.html').write_pdf('saida.pdf')"`.
  O resultado pode variar um pouco do navegador: confira o visual.

## 3. Manual (sempre funciona)

Peça para a pessoa:

1. Abrir o arquivo `.html` com dois cliques (abre no navegador).
2. Apertar **Ctrl + P**.
3. Em **Destino**, escolher **Salvar como PDF**.
4. Em **Mais configurações**: margens **Padrão**, desmarcar **Cabeçalhos e
   rodapés**, marcar **Gráficos de plano de fundo**.
5. Salvar com o nome indicado, na mesma pasta.

## Conferir o PDF (obrigatório a cada geração)

Todo PDF gerado ou refeito passa por esta conferência antes de ser entregue:

1. **Leia o texto extraído** (ferramenta de leitura de arquivos do Claude, ou
   `pdftotext`). É assim que a Gupy e outros sistemas de triagem veem o currículo.
   Confira: nome e contato como texto, títulos de seção legíveis, cada bullet
   embaixo da sua experiência, nenhuma frase cortada ou solta, nenhum
   `{{marcador}}`, `[A CONFIRMAR]` ou "A PREENCHER" sobrando.
2. **Olhe o visual:** nenhuma seção partida no pé da página, nome em uma linha.
3. **Conte as páginas** (abaixo).

Se você mudou o texto para caber em uma página, releia o texto inteiro de novo:
cortes de última hora são onde aparecem frases soltas.

## Conferir as páginas

Se houver `pypdf` (`pip install pypdf`):
`python -c "import pypdf; print(len(pypdf.PdfReader('saida.pdf').pages))"`.
Senão, peça para a pessoa abrir o PDF e dizer quantas páginas tem.
