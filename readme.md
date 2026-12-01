# Ana Paula Carneiro — sistema de design

Sistema visual da psicanalista **Ana Paula Carneiro**, derivado da capa aprovada de *Entre o Brincar e o Sintoma* (opção 1a). A capa fixou três coisas que o resto do sistema apenas estende: uma paleta de creme e verde sálvia com acentos quentes, o par tipográfico EB Garamond + Jost, e um vocabulário de blocos chapados e formas de brinquedo.

Serve tanto o livro (miolo, sobrecapa) quanto a marca em volta dele: site, imersões, impressos e redes sociais.

## Como usar

Todo arquivo importa um único ponto de entrada:

```html
<link rel="stylesheet" href="styles.css">
```

`styles.css` encadeia os seis arquivos de token em `tokens/`. Consuma sempre pelas variáveis CSS — nunca escreva um hex à mão. Prefira os apelidos semânticos (`--text-body`, `--surface-card`, `--accent-rule`) aos nomes de rampa (`--ink-700`, `--paper-100`, `--amber-500`): a rampa pode ser recalibrada, o apelido não muda de papel.

As duas famílias vêm do Google Fonts, carregadas por `tokens/fonts.css`. Não há binários para distribuir.

## Tom de voz

A voz da Ana é clínica e acolhedora ao mesmo tempo, e trata o leitor por *você*. Ela afirma sem prometer resultado.

**Escreva assim**
- Frases curtas e declarativas. `Fazer terapia é um ato de coragem.`
- O enquadre dito com números, não com adjetivos: `Sessões de 50 minutos, uma vez por semana.`
- Cuidado formulado como orientação prática: `É importante que você encontre um ambiente em que tenha privacidade.`
- Sentence case em títulos e rótulos. Sem ponto final em títulos.

**Evite**
- Jargão psicanalítico sem tradução em material voltado a pais.
- Promessa de cura, prazo ou resultado.
- Imperativo publicitário (`transforme sua vida`), superlativo, exclamação.
- Emoji — não fazem parte da marca.

O sintoma nunca é tratado como defeito a corrigir. Nos textos institucionais, o brincar aparece como linguagem, não como distração.

## Fundações visuais

**Cor.** Creme é o fundo padrão; sálvia é a cor da marca; um único acento quente por peça. A rampa sálvia tem uma divisão de trabalho rígida: `--sage-500` e `--sage-300` são decorativas (barras, blocos, formas) e **não recebem texto**; `--sage-700` só carrega texto em escala display (branco sobre ela dá 3,71:1); qualquer fundo sálvia que tenha rótulo, botão ou texto corrido usa `--sage-800` / `--surface-brand-ink`, onde branco puro atinge 4,70:1. Texto pequeno sobre sálvia vai em `#FFFFFF` — nunca em tinta esmaecida tipo `#DCE7E1`, que reprova em contraste. A régua âmbar de 92×3px que separa título de subtítulo é a assinatura mais reconhecível do sistema — use-a, não a substitua por linha cinza. Nunca combine dois acentos em gradiente, e nunca use preto puro: a tinta mais escura é `--ink-900` (#2E3330).

**Escala.** Os rótulos `--type-label` (13px) e `--type-label-sm` (11px) são de tela e impresso pequeno. Em artboard de slide (1920×1080) nada fica abaixo de 24px: use `--type-label-slide` (32px) e `--type-label-slide-sm` (28px).

**Tipografia.** EB Garamond carrega o sentido — títulos, corpo de texto, citações, números grandes, o nome da autora. Jost organiza — rótulos em caixa alta com tracking largo, navegação, botões, legendas, interface. Não inverta os papéis: título em Jost ou corpo de livro em sans quebram o sistema. Caixa alta existe só nos rótulos.

**Forma.** Raio padrão é zero. Blocos de cor sangram nas bordas e se alinham em faixa, como na capa. Arredondamento é reservado às pílulas e às quatro peças de brinquedo (círculo, triângulo, quadrado, circunferência), que se alinham pela base, nunca giram e nunca recebem sombra. Sombra só em página flutuando sobre a mesa (`--shadow-page`) e elevação leve de cartão.

**Estrutura.** A barra sálvia à esquerda, sangrando de topo a base, é o elemento estrutural recorrente — aparece na capa, no miolo, nos slides, no site e nos impressos, com espessura proporcional à peça (34px em 1200px de largura).

**Movimento.** Discreto: opacidade e deslocamentos de 1–2px, 180ms. Sem bounce, sem escala.

## Iconografia

O sistema não usa biblioteca de ícones. No lugar deles, as quatro formas geométricas de brinquedo funcionam como marcadores, e as figuras do carrinho e do ursinho (em `components/toy-figures.card.html`) servem como selo ilustrativo. Se um ícone de interface for inevitável, use traço de 1.5px, ponta reta e a cor `--sage-700`.

Não existe logotipo. Enquanto não houver, a assinatura da marca é o nome **Ana Paula Carneiro** em EB Garamond regular, sentence case, ao lado da barra sálvia.

## O que tem aqui

**`tokens/`** — cor, tipografia, espaçamento, forma, movimento e fontes.

**`guidelines/`** — 16 cards de fundação: as cinco famílias de cor, cinco cards de tipografia, três de espaçamento e três da assinatura de marca (barra de lombada, régua de acento, formas de brinquedo).

**`components/`** — botões, campos de formulário, cartão de capítulo, citação, etiquetas e pílulas, navegação, grade de fatos da sessão e as figuras de brinquedo.

**`ui-kit/`** — telas completas: abertura de capítulo e página dupla do miolo, sobrecapa com lombada e contracapa, home e agendamento do site, quatro modelos de slide (título, seção, conteúdo, citação), folder e certificado da imersão, e três formatos de rede social (post de citação, anúncio do livro, story).

## Pendências

Duas coisas que este sistema assume e ainda não existem: um **logotipo** e **fotografia real**. Nenhuma peça aqui depende de foto — se entrarem fotos, defina antes o tratamento (recorte, temperatura, se recebem ou não sobreposição de cor). Os textos das telas são de exemplo, escritos no tom da marca; substitua pelo conteúdo final antes de publicar.
