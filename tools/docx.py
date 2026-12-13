#!/usr/bin/env python3
"""
Gera os .docx a partir dos .dc.html, para quem precisa revisar o texto no
Word ou no Google Docs.

O arquivo de impressão é sempre o PDF. Estes .docx existem para revisão e
comentários: o texto é o mesmo, a diagramação não é a do impresso.

Chamado por tools/build.py — não precisa ser rodado à mão.
"""
from __future__ import annotations

import html
import pathlib
import subprocess
import sys
import tempfile

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "entrega"

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from epub import _blocos  # noqa: E402

ALVOS = [
    ("repo/livro/Livro Completo.dc.html", "Livro - miolo (revisao).docx",
     "Entre o Brincar e o Sintoma"),
    ("repo/imersao/Apostila de Estudo.dc.html", "Imersao - apostila de estudo (revisao).docx",
     "Apostila de estudo"),
    ("repo/imersao/Caderno de Anexos.dc.html", "Imersao - caderno de anexos (revisao).docx",
     "Caderno de anexos"),
    ("repo/imersao/Amostra Gratis.dc.html", "Divulgacao - amostra gratis (revisao).docx",
     "Amostra grátis"),
]

NIVEL = {"h1": "#", "h2": "##", "h3": "###"}


def _markdown(fonte: pathlib.Path, titulo: str) -> str:
    linhas = [f"% {titulo}", "% Ana Paula Carneiro", ""]
    for tipo, txt in _blocos(fonte.read_text(encoding="utf-8")):
        txt = html.unescape(txt)
        txt = txt.replace("<i>", "*").replace("</i>", "*")
        txt = txt.replace("<b>", "**").replace("</b>", "**")
        txt = txt.replace("<em>", "*").replace("</em>", "*")
        txt = txt.replace("<strong>", "**").replace("</strong>", "**")
        if tipo in NIVEL:
            linhas += ["", f"{NIVEL[tipo]} {txt}", ""]
        elif tipo in ("cit", "nota"):
            linhas += ["", f"> {txt}", ""]
        else:
            linhas += [txt, ""]
    return "\n".join(linhas)


def gerar(filtro: str = "") -> list[pathlib.Path]:
    feitos = []
    for rel, nome, titulo in ALVOS:
        if filtro and filtro.lower() not in (rel + nome).lower():
            continue
        fonte = RAIZ / rel
        if not fonte.exists():
            print(f"  !!  fonte não encontrada: {rel}")
            continue
        destino = SAIDA / nome
        destino.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8",
                                         delete=False) as tmp:
            tmp.write(_markdown(fonte, titulo))
            caminho_md = tmp.name
        try:
            subprocess.run(["pandoc", caminho_md, "-o", str(destino),
                            "--toc", "--toc-depth=2",
                            "--metadata", "lang=pt-BR",
                            "--metadata", "toc-title=Sumário"],
                           check=True, capture_output=True)
            print(f"  ->  {nome}")
            feitos.append(destino)
        except subprocess.CalledProcessError as exc:
            print(f"  !!  falhou {nome}: {exc.stderr.decode()[:120]}")
        finally:
            pathlib.Path(caminho_md).unlink(missing_ok=True)
    return feitos


if __name__ == "__main__":
    gerar(sys.argv[1] if len(sys.argv) > 1 else "")
