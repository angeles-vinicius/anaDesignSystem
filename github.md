repo: angeles-vinicius/anaDesignSystem
branch: main

## Last sync

date: 2026-09-13T00:00:00Z

Primeiro commit feito localmente, ainda sem push. O repositório no GitHub
estava vazio — nada foi importado dele.

A pasta do projeto inteira passou a ser o repositório: a área de trabalho do
Claude Design na raiz, o sistema de design, `uploads/`, `entrega/` e a
estrutura de produção em `repo/`. `ESTRUTURA.md` explica a organização e a
duplicação que existe entre a raiz e `repo/`.

### Fora do versionamento

`.gitignore` mantém de fora `_substituidos/` (arquivos antigos guardados para
conferência), `Claude outputs/` (cópias que o app deixa ao enviar arquivos
para o chat), `.DS_Store` e `.thumbnail`.

### Nomes de arquivo

Os quatro `.dc.html` com acento e o manuscrito em `uploads/` estão gravados em
NFD no disco, e o volume não aceita renomear para NFC. O repositório usa
`core.precomposeunicode false` para que o git no macOS enxergue os mesmos
nomes que estão no índice.

### Correções incluídas neste commit

- Content types órfãos removidos dos três `.pptx` (o Google Slides recusava).
- Geometria do ursinho recalculada nas 8 formas afetadas.
- Carrinho reconstruído nas seis capas derivadas.
- Miolo e planilhas refeitos como `.docx` e `.xlsx` de verdade.
- Miolo travado em 16 × 24 cm.
- `dc:identifier` do EPUB corrigido.

### Pendente

Push: `git push -u origin main`. Precisa das credenciais do GitHub na máquina
do Angeles — o proxy da sessão do Claude não tem acesso de escrita a este
repositório.
