# Estrutura da pasta

Projeto de *Entre o Brincar e o Sintoma*, de Ana Paula Carneiro: o livro, o
e-book, os materiais da imersão e o sistema de design que os sustenta.

O `readme.md` desta pasta descreve o **sistema de design** (cores, tipografia,
tom de voz, o que não fazer). Este arquivo descreve **onde estão as coisas**.

---

## Como a pasta está organizada

A pasta tem duas naturezas misturadas, e vale saber qual é qual.

**Área de trabalho (raiz).** É onde o projeto é editado no Claude Design. Os
arquivos `.dc.html` soltos na raiz são as telas abertas no app; `support.js`,
`doc-page.js` e `deck-stage.js` são o runtime que faz elas renderizarem no
navegador; `styles.css` encadeia os tokens; `SKILL.md` orienta o app. Os
arquivos se referenciam por caminho relativo, então essa disposição plana
precisa continuar como está para o projeto abrir.

**Área de produção (`repo/`).** É a mesma coisa arrumada em pastas por
finalidade, com os arquivos finais gerados. É o que se entrega.

| Caminho | O que é |
|---|---|
| `*.dc.html` (raiz) | Telas do Claude Design: capas, slides, formatos, plano de lançamento |
| `tokens/` `components/` `guidelines/` `ui-kit/` | Fontes do sistema de design |
| `design-system/` | Os mesmos arquivos reunidos numa pasta só |
| `assets/` | Formas geométricas reutilizáveis e o logo do Instituto Lótus |
| `capas/` | As sete opções de capa estudadas; a aprovada foi a 1a |
| `uploads/` | Material recebido: manuscrito original, fotos, prints, plano de ação |
| `entrega/` | Pacote fechado de distribuição — veja `entrega/LEIA-ME.txt` |
| `repo/` | Estrutura de produção — veja `repo/README.md` |
| `github.md` | Registro de sincronização com este repositório |

---

## A capa é a fonte de tudo

`CapaBase.dc.html` é a arte aprovada: os blocos de cor, a caixa do título, e o
par carrinho ocre + ursinho verde alinhados pela base. Toda capa derivada — do
miolo, da apostila, do caderno de anexos, da amostra, da capa aberta da gráfica
— repete esse mesmo desenho.

Se a arte mudar, ela muda aí primeiro, e as derivadas precisam acompanhar.
Já aconteceu de não acompanharem: as derivadas ficaram com uma versão antiga do
bloco, só com o ursinho, e o carrinho sumiu de todas as capas sem que ninguém
percebesse por um tempo.

---

## Arquivos repetidos

Três pastas guardam cópias idênticas do sistema de design: os arquivos soltos
na raiz (`tokens/`, `components/`, `guidelines/`, `ui-kit/`, `styles.css`,
`readme.md`), a pasta `design-system/`, e `repo/design-system/`. O pacote de
entrega também existe duas vezes: `entrega/` e `repo/entrega/`. Vários
`.dc.html` da raiz são byte a byte iguais aos de `repo/`.

Isso é intencional só em parte — a raiz precisa da disposição plana para o
Claude Design abrir o projeto, e `repo/` precisa da disposição por finalidade
para fazer sentido como entrega. Mas o efeito colateral é real: editar uma
cópia e esquecer a outra faz as versões divergirem em silêncio.

Enquanto conviverem, a regra é: **a raiz é a fonte, `repo/` é o espelho.**
Editar na raiz, depois copiar para `repo/`.

---

## Formatos oficiais

| | |
|---|---|
| Livro | 16 × 24 cm, sangria 3 mm |
| Capa aberta | 34,6 × 24,6 cm (lombada provisória de 2 cm) |
| Apostila e caderno | A4 retrato |
| Certificado | A4 paisagem |
| Slides | 1920 × 1080 px |
| Post | 1080 × 1350 px |

---

## Pendências

- **ISBN** — solicitar à Câmara Brasileira do Livro.
- **Ficha catalográfica (CIP)** — com o ISBN em mãos, qualquer bibliotecário
  com CRB faz em um dia. Há uma página reservada no miolo.
- **Lombada** — a largura depende do número final de páginas e da gramatura do
  papel. Confirmar com a gráfica antes de fechar a capa aberta.
- **Textos em aberto** — dedicatória, agradecimentos e apresentação estão no
  miolo com o texto entre colchetes.
- **Referências** — conferir `repo/livro/Referencias a confirmar.xlsx`.
- **Logotipo e fotografia** — o sistema de design assume os dois e nenhum
  existe ainda.
