---
name: Ana Paula Carneiro Design System
description: Sistema de design da psicanalista Ana Paula Carneiro, derivado da capa de "Entre o Brincar e o Sintoma" — creme e verde sálvia, EB Garamond + Jost, blocos chapados e formas de brinquedo. Cobre miolo de livro, sobrecapa, site, slides de imersão, impressos e redes sociais. Use para qualquer peça da marca Ana Paula Carneiro ou do livro.
---

# Ana Paula Carneiro Design System

Leia `readme.md` antes de desenhar — ele traz o tom de voz e as regras visuais que não estão nos tokens.

## Uso

Copie os arquivos necessários para o projeto de destino (não referencie esta pasta por caminho externo) e importe o ponto de entrada:

```html
<link rel="stylesheet" href="styles.css">
```

Consuma cor, tipo e espaço apenas por variável CSS, preferindo os apelidos semânticos. Nunca escreva hex à mão.

## Regras que não se negociam

- **Serifa carrega, sans organiza.** EB Garamond em títulos, corpo, citações e números; Jost só em rótulos caixa-alta, navegação, botões e legendas.
- **Régua âmbar 92×3px** entre título e subtítulo — assinatura da marca.
- **Barra sálvia à esquerda**, sangrando topo a base, em toda peça de formato fixo.
- **Raio zero** por padrão; arredondamento só em pílulas e nas formas de brinquedo.
- **Um acento quente por peça**; nunca gradiente; nunca preto puro (mais escuro é #2E3330).
- **Fundo sálvia com texto = `--sage-800`** (`--surface-brand-ink`), texto em `#FFFFFF` = 4,70:1. `--sage-700` só com texto display; `-500`/`-300` nunca recebem texto.
- **Em slide 1920×1080 nada abaixo de 24px** — rótulos usam `--type-label-slide` / `--type-label-slide-sm`, nunca os de escala web.
- **Sem emoji, sem biblioteca de ícones, sem imperativo publicitário.**

## Onde procurar o quê

| Preciso de | Olhe em |
|---|---|
| cor, tipo, espaço, forma, movimento | `tokens/` |
| decisões de fundação com exemplo visual | `guidelines/` |
| botão, campo, cartão, citação, nav, pílula | `components/` |
| página de livro, capa, site, slide, impresso, post | `ui-kit/` |

## Formatos fixos já resolvidos

Miolo 800×1100 · página dupla 1180×820 · sobrecapa 1400×900 · slides 1920×1080 · folder 1200×1600 · certificado 1600×1130 (paisagem) · feed 1080×1080 · story 1080×1920.

## Pendências da marca

Não há logotipo nem fotografia definidos. A assinatura provisória é o nome "Ana Paula Carneiro" em EB Garamond ao lado da barra sálvia. Se precisar de foto, pergunte antes — nenhuma peça atual depende de imagem.
