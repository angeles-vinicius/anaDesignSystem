#!/usr/bin/env python3
"""
Gera o e-book .epub a partir de repo/livro/Livro Completo.dc.html.

O .dc.html é a fonte; este script traduz os blocos de estilo inline em
XHTML semântico (h1/h2/h3/p) e remonta o pacote EPUB 3 mantendo a capa, o
style.css e os metadados do e-book original.

Chamado por tools/build.py — não precisa ser rodado à mão.
"""
from __future__ import annotations

import html
import pathlib
import re
import uuid
import zipfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
FONTE = RAIZ / "repo" / "livro" / "Livro Completo.dc.html"
ANTIGO = RAIZ / "arquivo-morto" / "E-book - Entre o Brincar e o Sintoma.epub"
ANTIGO_ALT = RAIZ / "entrega" / "E-book - Entre o Brincar e o Sintoma.epub"
SAIDA = RAIZ / "entrega" / "E-book - Entre o Brincar e o Sintoma.epub"

TITULO = "Entre o Brincar e o Sintoma"
AUTORA = "Ana Paula Carneiro"

CSS = """body{font-family:Georgia,serif;color:#2E3330;line-height:1.6;margin:1em;}
h1{font-size:1.55em;font-weight:normal;border-bottom:3px solid #DFAA61;padding-bottom:0.3em;margin:0 0 1em;}
h2{font-size:1.2em;font-weight:normal;margin-top:1.5em;color:#2E3330;}
h3{font-size:0.9em;text-transform:uppercase;letter-spacing:0.06em;color:#5C7A6C;margin-top:1.3em;}
p{text-align:justify;margin:0 0 0.8em;text-indent:1.2em;}
p.cit{font-style:italic;color:#4E544E;text-indent:0;}
p.ref{font-size:0.88em;color:#4E544E;text-indent:0;}
p.nota{font-style:italic;color:#4E544E;text-indent:0;border-left:3px solid #DFAA61;padding-left:0.8em;}
.cover{margin:0;padding:0;text-align:center;}
.cover img{max-width:100%;height:auto;}
"""

CREDITOS = f"""<h1>Créditos</h1>
<p class="ref">© 2026 {AUTORA}. Todos os direitos reservados.</p>
<p class="ref">{TITULO} — clínica infantil na perspectiva psicanalítica contemporânea.</p>
<p class="ref">Edição da autora.</p>
<p class="ref">{AUTORA} é psicanalista formada pelo Instituto Lótus de Psicanálise
(CBO 2515.50 · reg. 2515.50/07109).</p>
"""


def _texto(bruto: str) -> str:
    """Tira as tags que sobram, preservando ênfase."""
    t = re.sub(r"<br\s*/?>", " ", bruto)
    t = re.sub(r"<span[^>]*>|</span>", "", t)
    t = re.sub(r"<(?!/?(i|b|em|strong)\b)[^>]+>", "", t)
    return re.sub(r"\s+", " ", t).strip()


def _blocos(fonte: str) -> list[tuple[str, str]]:
    """Percorre o .dc.html e devolve (tipo, texto) na ordem do documento."""
    saida: list[tuple[str, str]] = []
    padrao = re.compile(r"<(p|div)\b([^>]*)>(.*?)</\1>", re.S)
    for m in padrao.finditer(fonte):
        attrs, corpo = m.group(2), m.group(3)
        if "<p " in corpo or "<div " in corpo:
            continue  # contêiner: os filhos aparecem sozinhos
        txt = _texto(corpo)
        if not txt:
            continue
        estilo = attrs
        if "font-size: 40px" in estilo:
            saida.append(("h1", txt))
        elif "font-size: 25px" in estilo:
            saida.append(("h2", txt))
        elif "font-size: 17px" in estilo:
            saida.append(("h2", txt))
        elif "text-transform: uppercase" in estilo and "font-size: 13px" in estilo:
            saida.append(("h3", txt))
        elif "border-left: 3px solid #DFAA61" in estilo:
            saida.append(("nota", txt))
        elif "font-size: 11px" in estilo:
            saida.append(("ref", txt))
        elif "font-style: italic" in estilo:
            saida.append(("cit", txt))
        else:
            saida.append(("p", txt))
    return saida


# Títulos dos pré-textuais: no miolo impresso eles usam o estilo de subtítulo,
# mas num e-book cada um precisa ser um capítulo próprio para aparecer no sumário.
PRE_TEXTUAIS = {"dedicatória", "agradecimentos", "apresentação"}

# Instruções editoriais que existem só para a versão impressa.
EDITORIAIS = ("ficha catalográfica", "espaço reservado", "cole aqui", "solicite em",
              "lombada", "entradas marcadas", "lista única, em ordem")


def _capitulos(blocos: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """Quebra em capítulos a cada h1. Devolve (título, xhtml do corpo)."""
    caps: list[tuple[str, list[str]]] = []
    for tipo, txt in blocos:
        if tipo == "h3" and txt.strip().lower() in PRE_TEXTUAIS:
            tipo = "h1"
        if tipo == "h1":
            if txt.strip() == "Introdução":
                txt = "Parte 1 — Introdução"
            caps.append((txt, [f"<h1>{html.escape(txt, quote=False)}</h1>"]))
            continue
        if not caps:
            continue
        if any(e in txt.lower() for e in EDITORIAIS):
            continue
        # a marca [a confirmar] orienta a revisão do impresso; não vai ao leitor
        txt = txt.replace(" [a confirmar]", "")
        seguro = html.escape(txt, quote=False).replace("&lt;i&gt;", "<i>")
        seguro = seguro.replace("&lt;/i&gt;", "</i>").replace("&lt;b&gt;", "<b>")
        seguro = seguro.replace("&lt;/b&gt;", "</b>")
        if tipo in ("h2", "h3"):
            caps[-1][1].append(f"<{tipo}>{seguro}</{tipo}>")
        elif tipo in ("cit", "ref", "nota"):
            caps[-1][1].append(f'<p class="{tipo}">{seguro}</p>')
        else:
            caps[-1][1].append(f"<p>{seguro}</p>")
    return [(t, "\n".join(c)) for t, c in caps]


def _pagina(titulo: str, corpo: str) -> bytes:
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="pt-BR" lang="pt-BR">'
        f"<head><title>{html.escape(titulo)}</title>"
        '<link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
        f"<body>{corpo}</body></html>"
    ).encode("utf-8")


def _capa_png() -> bytes | None:
    for origem in (ANTIGO, ANTIGO_ALT):
        if origem.exists():
            with zipfile.ZipFile(origem) as z:
                if "OEBPS/cover.png" in z.namelist():
                    return z.read("OEBPS/cover.png")
    png = RAIZ / "entrega" / "E-book - capa 1600x2400.png"
    return png.read_bytes() if png.exists() else None


def gerar() -> pathlib.Path:
    fonte = FONTE.read_text(encoding="utf-8")
    caps = [("Créditos", CREDITOS)] + _capitulos(_blocos(fonte))

    capa = _capa_png()
    uid = uuid.uuid5(uuid.NAMESPACE_URL, "anacarneiro.psi/entre-o-brincar-e-o-sintoma")

    itens, spine, nav = [], [], []
    if capa:
        itens.append('<item id="cover-image" href="cover.png" media-type="image/png" '
                     'properties="cover-image"/>')
        itens.append('<item id="cover" href="cover.xhtml" '
                     'media-type="application/xhtml+xml"/>')
        spine.append('<itemref idref="cover" linear="yes"/>')
    for n, (titulo, _) in enumerate(caps, 1):
        itens.append(f'<item id="chap{n}" href="chapter{n}.xhtml" '
                     'media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="chap{n}"/>')
        nav.append(f'<li><a href="chapter{n}.xhtml">{html.escape(titulo)}</a></li>')

    opf = (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="bookid" '
        'version="3.0" xml:lang="pt-BR">\n<metadata '
        'xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
        f'<dc:identifier id="bookid">urn:uuid:{uid}</dc:identifier>\n'
        f"<dc:title>{TITULO}</dc:title>\n<dc:creator>{AUTORA}</dc:creator>\n"
        "<dc:language>pt-BR</dc:language>\n<dc:publisher>Edição da autora</dc:publisher>\n"
        "<dc:date>2026</dc:date>\n<dc:description>Clínica infantil na perspectiva "
        "psicanalítica contemporânea. Fundamentos, primeira entrevista, observação do "
        "brincar, cinco casos clínicos e um apêndice sobre supervisão.</dc:description>\n"
        "<dc:subject>Psicanálise</dc:subject>\n<dc:subject>Clínica infantil</dc:subject>\n"
        '<meta property="dcterms:modified">2026-12-01T00:00:00Z</meta>\n'
        + ('<meta name="cover" content="cover-image"/>\n' if capa else "")
        + "</metadata>\n<manifest>\n"
        '<item id="css" href="style.css" media-type="text/css"/>\n'
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" '
        'properties="nav"/>\n'
        + "\n".join(itens)
        + "\n</manifest>\n<spine>\n" + "\n".join(spine) + "\n</spine>\n</package>"
    )

    navdoc = _pagina("Sumário", '<nav xmlns:epub="http://www.idpf.org/2007/ops" '
                                'epub:type="toc"><h1>Sumário</h1><ol>'
                                + "".join(nav) + "</ol></nav>")

    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(SAIDA, "w") as z:
        z.writestr("mimetype", "application/epub+zip", zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml",
                   '<?xml version="1.0" encoding="utf-8"?>\n<container version="1.0" '
                   'xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles>'
                   '<rootfile full-path="OEBPS/content.opf" '
                   'media-type="application/oebps-package+xml"/></rootfiles></container>')
        z.writestr("OEBPS/content.opf", opf)
        z.writestr("OEBPS/style.css", CSS)
        z.writestr("OEBPS/nav.xhtml", navdoc)
        if capa:
            z.writestr("OEBPS/cover.png", capa)
            z.writestr("OEBPS/cover.xhtml",
                       _pagina(TITULO, '<div class="cover">'
                                       f'<img src="cover.png" alt="{TITULO}"/></div>'))
        for n, (titulo, corpo) in enumerate(caps, 1):
            z.writestr(f"OEBPS/chapter{n}.xhtml", _pagina(titulo, corpo))

    return SAIDA


if __name__ == "__main__":
    caminho = gerar()
    print(f"  ->  {caminho.name}")
