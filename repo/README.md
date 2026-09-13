# Entre o Brincar e o Sintoma

Clínica infantil na perspectiva psicanalítica contemporânea
**Ana Paula Carneiro** · Psicanalista · Recife, 2026

Repositório de produção do livro, do e-book e dos materiais da imersão
*Atendimento Clínico Infantil na Contemporaneidade*, mais o sistema de design
que os sustenta.

---

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `livro/` | Miolo completo, versão Word e estudos de formato |
| `ebook/` | EPUB pronto para as lojas e a capa em alta resolução |
| `grafica/` | Capa aberta com lombada e sangria, para a gráfica |
| `imersao/` | Apostila, caderno de anexos, amostra grátis, slides e certificado |
| `marca/` | Design system em slides, para entregar a um designer |
| `design-system/` | O sistema em si: tokens, guidelines, componentes e ui-kit |
| `entrega/` | Pacote fechado: cada peça em formato editável do Google e em PDF |

Os arquivos `.dc.html` são as fontes editáveis, feitas no Claude Design. Cada
pasta carrega sua própria cópia do runtime (`support.js`, `doc-page.js`,
`deck-stage.js`) para que abram direto no navegador, sem servidor.

---

## livro/

- **Livro Completo.dc.html** — miolo inteiro, 16 × 24 cm: capa, créditos,
  dedicatória, epígrafe, apresentação, as 4 partes, referências, Anexo A e
  sobre a autora. É a fonte do livro impresso.
- **Miolo - texto completo.docx** — o mesmo conteúdo em Word, com a página já
  configurada em 16 × 24 cm, para revisão de texto.
- **Estudos de formato.dc.html** — explorações de diagramação.
- **Referencias a confirmar.xlsx** — citações do texto sem entrada na
  bibliografia, e entradas a corrigir no formato NBR 6023.

## ebook/

- **Entre o Brincar e o Sintoma.epub** — capa embutida, sumário navegável,
  8 capítulos. Validado no EpubCheck sem erros nem avisos. Aceito na Amazon
  KDP, Google Play Books, Apple Books e Kobo.
- **capa-1600x2400.png** — a miniatura do produto exigida pelas lojas.

## grafica/

- **Capa Completa.dc.html** — contracapa + lombada + capa em um arquivo.
  34,6 × 24,6 cm (livro 16 × 24 cm, lombada 2 cm, sangria 3 mm), com marcas de
  corte e espaço reservado para o código de barras do ISBN.
- **Capa Frente.dc.html** — apenas a frente, 16 × 24 cm.

> **Pendência:** a largura da lombada está provisória em 2 cm. Depende do
> número final de páginas e da gramatura do papel — pedir o valor à gráfica e
> ajustar antes de fechar a arte.

## imersao/

- **Apostila de Estudo.dc.html** — A4. Todo o conteúdo do livro organizado para
  estudo: cada parte abre com a lista das suas seções e fecha com uma página de
  anotações.
- **Caderno de Anexos.dc.html** — as 3 fichas de trabalho, uma por página:
  entrevista com os pais, observação do brincar e orientação de telas.
- **Amostra Gratis.dc.html** — capa + introdução + um caso clínico + chamada
  para o livro. Isca digital.
- **Slides.dc.html** / **Slides.pptx** — 13 slides com notas do apresentador.
- **Certificado.dc.html** / **Certificado.pptx** — A4 paisagem.
- **Controle de alunos e certificados.xlsx** — turma, lista de espera e
  instruções de uso.

## marca/

- **Design System.dc.html** / **Design System.pptx** — paleta com os códigos
  HEX, tipografia, elementos gráficos, formatos oficiais e o que não fazer.
  É o arquivo a entregar a qualquer designer ou gráfica.

## design-system/

O sistema visual em si, consumido pelos arquivos `.dc.html`:

- **`tokens/`** — cor, tipografia, espaçamento, forma, movimento e fontes.
  Encadeados por `styles.css`, o único ponto de entrada.
- **`guidelines/`** — 16 cards de fundação: as cinco famílias de cor, cinco
  cards de tipografia, três de espaçamento e três da assinatura de marca.
- **`components/`** — botões, campos, cartão de capítulo, citação, etiquetas,
  navegação, grade de fatos da sessão e as figuras de brinquedo.
- **`ui-kit/`** — telas completas: miolo, sobrecapa, site, slides, folder,
  certificado e formatos de rede social.

Consuma sempre pelas variáveis CSS — nunca escreva um hex à mão. As duas
famílias tipográficas vêm do Google Fonts; não há binários para distribuir.

## entrega/

Pacote fechado para distribuição. Cada peça em dois formatos: um editável que
sobe para o Google Drive e vira Documentos, Apresentações ou Planilhas, e um
PDF pronto para imprimir ou enviar. `LEIA-ME.txt` descreve arquivo por arquivo.

---

## Identidade visual

**Cores**

| | | |
|---|---|---|
| Papel `#FBF8F1` | Areia `#F4F0E7` | Fundo `#E9E6DF` |
| Verde escuro `#5C7A6C` | Verde urso `#6E8B7E` | Verde médio `#8FA79B` |
| Verde claro `#A8BEB2` | Ocre `#DFAA61` | Rosa `#E7C8C2` |
| Tinta `#2E3330` | | |

Texto branco só sobre verde escuro ou tinta. Nunca preto puro.

**Tipografia** — EB Garamond (títulos e corpo) e Jost (rótulos, legendas e
fichas). Nenhuma terceira família.

**Figuras** — o carrinho ocre e o ursinho verde, alinhados pela base, são a
ilustração da capa e o selo da marca. A forma é sempre a mesma: capa, miolo,
apostila, slides e certificado usam o mesmo desenho. A referência é
`grafica/Capa Frente.dc.html`.

**Formatos** — livro 16 × 24 cm · certificado A4 paisagem · slides
1920 × 1080 px · post 1080 × 1350 px.

---

## Como abrir e exportar

Os arquivos `.dc.html` abrem direto no navegador; para gerar PDF, use o botão
**Exportar** no topo da tela. Os PDFs já exportados estão em `entrega/`.

Para a gráfica, pedir sempre *PDF para impressão* com 3 mm de sangria.
