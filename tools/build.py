#!/usr/bin/env python3
"""
Regenera entrega/ a partir das fontes .dc.html.

O repositório é a fonte da verdade: os .dc.html em repo/ são o original,
e tudo em entrega/ é gerado por este script. Não edite entrega/ à mão.

Renderiza com Chrome headless (Playwright) e injeta as fontes locais de
assets/fonts/, para que o build não dependa de rede nem do Claude Design.

    python3 tools/build.py              # tudo
    python3 tools/build.py livro        # só os alvos que casam com "livro"
    python3 tools/build.py --list       # lista os alvos

Requer: pip install playwright && playwright install chromium
"""
import asyncio
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTES = RAIZ / "assets" / "fonts"
SAIDA = RAIZ / "entrega"

CM = 1 / 2.54  # cm -> polegada

# Margem do miolo e das apostilas, medida no export original (2 cm).
MARGEM_CM = 2.0

# Dois tipos de alvo:
#   "doc"  - corre em várias páginas e leva margem de leitura
#   "peca" - uma página só (capa, certificado, slide): sem margem, e o
#            conteúdo é escalado para caber exato, senão vaza para a 2ª página
ALVOS = [
    ("repo/livro/Livro Completo.dc.html",
     "Livro - miolo (impressao 16x24).pdf", 16 * CM, 24 * CM, "doc"),
    ("repo/grafica/Capa Frente.dc.html",
     "Livro - capa frente (16x24).pdf", 16 * CM, 24 * CM, "peca"),
    ("repo/grafica/Capa Completa.dc.html",
     "Livro - capa aberta para grafica (34,6x24,6).pdf", 34.6 * CM, 24.6 * CM, "peca"),
    ("repo/imersao/Apostila de Estudo.dc.html",
     "Imersao - apostila de estudo.pdf", 21 * CM, 29.7 * CM, "doc"),
    ("repo/imersao/Caderno de Anexos.dc.html",
     "Imersao - caderno de anexos.pdf", 21 * CM, 29.7 * CM, "doc"),
    ("repo/imersao/Certificado.dc.html",
     "Imersao - certificado.pdf", 29.7 * CM, 21 * CM, "peca"),
    ("repo/imersao/Amostra Gratis.dc.html",
     "Divulgacao - amostra gratis.pdf", 21 * CM, 29.7 * CM, "doc"),
    ("repo/imersao/Slides.dc.html",
     "Imersao - slides.pdf", 20.0, 11.25, "deck"),
    ("repo/marca/Design System.dc.html",
     "Marca - design system.pdf", 20.0, 11.25, "deck"),
]


def css_fontes() -> str:
    """As @font-face locais, com caminho absoluto file:// para o Chrome."""
    css = (FONTES / "fonts.css").read_text(encoding="utf-8")
    return css.replace("url('", f"url('file://{FONTES}/")


async def renderizar(pagina, origem: pathlib.Path, destino: pathlib.Path,
                     larg: float, alt: float, tipo: str) -> None:
    erros: list[str] = []
    pagina.on("pageerror", lambda e: erros.append(str(e)))
    await pagina.goto(origem.as_uri(), wait_until="networkidle", timeout=60_000)
    await pagina.add_style_tag(content=css_fontes())
    await pagina.evaluate("document.fonts.ready")
    await pagina.wait_for_timeout(600)
    if erros:
        print(f"      aviso: erro de JS na página — {erros[0][:90]}")

    escala = 1.0
    if tipo == "deck":
        # deck-stage.js também não registra fora do app: cada <section> é um
        # slide de 1920x1080 e precisa virar uma página própria.
        await pagina.add_style_tag(content=(
            "@page{margin:0 !important;}"
            "html,body{margin:0!important;padding:0!important;background:#fff!important;}"
            "section{width:1920px!important;height:1080px!important;overflow:hidden!important;"
            "position:relative!important;break-after:page;page-break-after:always;"
            "transform:none!important;}"
            "section:last-of-type{break-after:auto;page-break-after:auto;}"))
        await pagina.wait_for_timeout(300)
    if tipo == "peca":
        # Mede a peça e escala para caber exatamente na página, para que
        # nenhum pixel sobrando gere uma segunda página em branco.
        caixa = await pagina.evaluate("""() => {
            const el = document.querySelector('x-dc > *') || document.body.firstElementChild;
            if (!el) return null;
            const r = el.getBoundingClientRect();
            return {w: r.width, h: r.height};
        }""")
        if caixa and caixa["w"] and caixa["h"]:
            escala = min(larg * 96 / caixa["w"], alt * 96 / caixa["h"])
            escala = min(max(escala, 0.1), 2.0)
        await pagina.add_style_tag(content=(
            "html,body{margin:0!important;padding:0!important;background:#fff!important;}"
            "@page{margin:0!important;}"))

    # O componente doc-page do projeto não registra fora do Claude Design,
    # e o support.js deixa um "@page{margin:0.5cm}" que vence o parâmetro do
    # Chrome. Impomos a margem por CSS e zeramos a do Playwright.
    if tipo == "doc":
        await pagina.add_style_tag(content=f"@page{{margin:{MARGEM_CM}cm !important;}}")
    margem = "0"
    destino.parent.mkdir(parents=True, exist_ok=True)
    await pagina.pdf(path=str(destino), width=f"{larg}in", height=f"{alt}in",
                     print_background=True, scale=escala,
                     margin={"top": margem, "right": margem,
                             "bottom": margem, "left": margem})


async def main() -> int:
    from playwright.async_api import async_playwright

    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    if "--list" in sys.argv:
        for origem, destino, *_ in ALVOS:
            print(f"{destino:<48} <- {origem}")
        return 0

    alvos = [a for a in ALVOS
             if not args or any(f.lower() in (a[0] + a[1]).lower() for f in args)]
    if not alvos:
        print("Nenhum alvo casou com o filtro.")
        return 1

    falhas = 0
    # .epub e .docx saem das mesmas fontes, sem navegador
    if not args or any(f.lower() in "epub ebook e-book livro" for f in args):
        import epub as _epub
        try:
            print(f"  ->  {_epub.gerar().name}")
        except Exception as exc:                          # noqa: BLE001
            print(f"  !!  epub falhou: {exc}")
            falhas += 1
    import docx as _docx
    _docx.gerar(args[0] if args else "")

    async with async_playwright() as p:
        navegador = await p.chromium.launch(args=["--font-render-hinting=none"])
        pagina = await navegador.new_page(viewport={"width": 1400, "height": 1000})
        for rel, nome, larg, alt, tipo in alvos:
            origem = RAIZ / rel
            if not origem.exists():
                print(f"  !!  fonte não encontrada: {rel}")
                falhas += 1
                continue
            destino = SAIDA / nome
            print(f"  ->  {nome}")
            try:
                await renderizar(pagina, origem, destino, larg, alt, tipo)
            except Exception as exc:                      # noqa: BLE001
                print(f"  !!  falhou: {exc}")
                falhas += 1
        await navegador.close()

    print(f"\n{len(alvos) - falhas}/{len(alvos)} gerados em entrega/")
    return 1 if falhas else 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
