#!/usr/bin/env python3
"""
Acrescenta a Parte 5 (supervisão) à apostila da imersão e troca as
referências dela pela mesma lista unificada do livro.

Na apostila o texto é mais curto que no Apêndice do livro: aqui ele serve
de apoio a uma aula, não de leitura corrida. Os cinco casos entram
condensados, seguidos das linhas de anotação que a apostila já usa.

Uso único. Fica no repositório como registro.
"""
import io
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ALVO = RAIZ / "repo" / "imersao" / "Apostila de Estudo.dc.html"

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from _referencias import REFS, SEM_ENTRADA  # noqa: E402

J = "font-family:'Jost', sans-serif;"
G = "font-family:'EB Garamond', serif;"
P = f"{G} font-size:12.5px; line-height:1.7; text-align:justify; color:#2E3330; margin:0 0 9px;"
H2 = (f"{J} font-size:11.5px; font-weight:700; letter-spacing:0.08em; "
      "text-transform:uppercase; color:#5C7A6C; margin:18px 0 7px;")
ITEM = f"{J} font-size:10.5px; line-height:1.55; text-align:justify; color:#4E544E; margin:0 0 8px;"
NOTA = f"{J} font-size:10.5px; font-style:italic; line-height:1.55; color:#6B6F69; margin:0 0 10px;"

ABERTURA = (
    '<div style="break-before: page; padding-top: 40px; margin-bottom: 22px;">'
    f'<div style="{J} font-size:13px; letter-spacing:0.22em; text-transform:uppercase; '
    'color:#5C7A6C; margin-bottom:10px;">Apostila de estudo</div>'
    f'<div style="{G} font-size:34px; line-height:1.1; color:#2E3330;">'
    'Parte 5 — A Supervisão na Clínica Infantil</div>'
    '<div style="width:64px; height:3px; background:#DFAA61; margin-top:14px;"></div></div>'
)

NESTA_PARTE = [
    "O lugar da supervisão na formação",
    "Transferência múltipla: criança, pais, instituições",
    "O contemporâneo no setting: telas, laudos, novas famílias",
    "Espelhamento transferencial",
    "Os cinco casos relidos pela supervisão",
    "A ética da transmissão",
]

CORPO = [
    ("p", "A supervisão sustenta o tripé da formação psicanalítica ao lado da análise "
          "pessoal e do estudo teórico. Na clínica com crianças, porém, ela exige "
          "deslocamentos próprios: o supervisor não é o mestre que sabe sobre o "
          "desenvolvimento, mas o terceiro que sustenta a escuta do analista diante do que "
          "o setting infantil mobiliza."),

    ("h2", "Transferência múltipla"),
    ("p", "A transferência da criança raramente se circunscreve à dupla analista-paciente. "
          "A criança chega inserida numa trama familiar que a precede e que muitas vezes "
          "determina o lugar que ela ocupa no fantasma dos pais. O analista maneja ao mesmo "
          "tempo a transferência da criança, a dos pais e, com frequência, a da escola e da "
          "equipe médica. A supervisão serve para separar o que é sintoma da criança do que "
          "é angústia dos pais."),

    ("h2", "O contemporâneo no setting"),
    ("p", "Telas deixaram de ser objeto externo e passaram a funcionar como linguagem e "
          "defesa. Laudos e siglas chegam antes da criança. Famílias se organizam fora do "
          "modelo nuclear. A supervisão ajuda o analista a escutar isso sem moralismo e sem "
          "recusa técnica — e a resistir à pressa por normatização comportamental."),

    ("h2", "Espelhamento transferencial"),
    ("p", "O que não pôde ser simbolizado entre a criança e o analista tende a reaparecer "
          "entre o analista e o supervisor. Um supervisionando confuso, silenciado ou tomado "
          "pela urgência de agir pode estar reproduzindo a vivência da própria criança. "
          "Reconhecer isso é parte do trabalho."),

    ("h2", "Os cinco casos, relidos"),
    ("nota", "São os mesmos casos da Parte 3, agora pelo que cada um exigiu do analista."),
    ("p", "<b>Ansiedade de separação.</b> A analista havia se identificado com a demanda "
          "materna de separação imediata. O trabalho foi construir um espaço intermediário — "
          "a mãe na sala, brincadeiras de esconder e achar — para que a ausência pudesse ser "
          "simbolizada em vez de vivida como abandono."),
    ("p", "<b>Agressividade escolar.</b> A destrutividade testava a sobrevivência do outro "
          "sem retaliação. Limites firmes e não punitivos, com a raiva e o desamparo "
          "nomeados, permitiram que o ato cedesse lugar à narrativa lúdica."),
    ("p", "<b>Uso excessivo de tecnologia.</b> O sentimento de exclusão da analista espelhava "
          "a solidão do garoto. Em vez de interditar o aparelho, interessar-se pelo jogo "
          "transformou a tela em cena compartilhada."),
    ("p", "<b>Luto infantil.</b> A analista estava capturada pelo pacto de silêncio da "
          "família. Elaborar a própria angústia diante da finitude permitiu nomear a perda "
          "com palavras acessíveis à criança."),
    ("p", "<b>Dificuldades de linguagem.</b> A antecipação dos pais — repetida pela analista "
          "— obturava a falta necessária ao apelo. Introduzir espera e um “não entender” "
          "acolhedor abriu espaço para os primeiros significantes."),

    ("h2", "A ética da transmissão"),
    ("p", "O supervisor não se oferece como modelo a ser imitado, mas autoriza o "
          "supervisionando a sustentar o próprio estilo clínico. Supervisionar na clínica "
          "infantil é zelar pela abertura ao inédito: que o analista não sucumba à angústia "
          "dos pais, à pressa da escola ou ao reducionismo diagnóstico."),
]

ANOTACOES = (
    '<div style="break-inside:avoid; background:#F4F0E7; padding:22px 24px; margin:26px 0 10px;">'
    f'<div style="{J} font-size:11px; font-weight:700; letter-spacing:0.14em; '
    'text-transform:uppercase; color:#5C7A6C; margin-bottom:14px;">'
    'Anotações — Parte 5 — A Supervisão na Clínica Infantil</div>'
    + '<div style="height:1px; background:rgba(46,51,48,0.16); margin:20px 0;"></div>' * 7
    + "</div>"
)


def secao() -> str:
    partes = [ABERTURA,
              '<div style="background:#FBF8F1; border:1px solid rgba(46,51,48,0.14); '
              'padding:20px 24px; margin-bottom:24px;">'
              f'<div style="{J} font-size:11px; font-weight:700; letter-spacing:0.14em; '
              'text-transform:uppercase; color:#5C7A6C; margin-bottom:10px;">Nesta parte</div>'
              f'<ol style="{G} font-size:12.5px; line-height:1.5; color:#2E3330; margin:0; '
              'padding-left:20px;">'
              + "".join(f'<li style="margin-bottom:5px;">{x}</li>' for x in NESTA_PARTE)
              + "</ol></div>"]
    for tipo, txt in CORPO:
        if tipo == "h2":
            partes.append(f'<div style="{H2}">{txt}</div>')
        elif tipo == "nota":
            partes.append(f'<div style="{NOTA}">{txt}</div>')
        else:
            partes.append(f'<p style="{P}">{txt}</p>')
    partes.append(ANOTACOES)
    return "\n".join(partes)


def referencias() -> str:
    linhas = [f'<p style="{NOTA}">Lista única, em ordem alfabética de sobrenome, formato '
              f'NBR 6023. As entradas marcadas [a confirmar] vieram incompletas do material '
              f'de origem.</p>']
    for _, texto, incompleta in sorted(REFS, key=lambda r: r[0]):
        marca = ' <span style="color:#9A7B3F;">[a confirmar]</span>' if incompleta else ""
        linhas.append(f'<p style="{ITEM}">{texto}{marca}</p>')
    linhas.append(f'<div style="{G} font-size:21px; line-height:1.2; color:#2E3330; '
                  'margin:26px 0 8px; border-left:4px solid #A8BEB2; padding-left:12px;">'
                  "Citações sem referência</div>")
    linhas.append(f'<p style="{NOTA}">Citadas no texto, ainda sem entrada completa acima.</p>')
    linhas.append(f'<p style="{ITEM}">' + "; ".join(SEM_ENTRADA) + ".</p>")
    return "\n".join(linhas)


def main() -> int:
    t = io.open(ALVO, encoding="utf-8").read()
    if "Parte 5 — A Supervisão" in t:
        print("Parte 5 já está na apostila — nada a fazer.")
        return 0

    # 1. seção nova, logo antes da abertura de Referências
    marca_ref = ">Referências</div>"
    i = t.find(marca_ref)
    if i < 0:
        print("Não achei a seção Referências da apostila.")
        return 1
    abre = t.rfind('<div style="break-before: page', 0, i)
    t = t[:abre] + secao() + t[abre:]

    # 2. corpo das referências trocado pela lista unificada
    i = t.find(marca_ref)
    ini = t.find("<p ", i)
    fim = t.find('<div style="break-before: page', i)
    if ini < 0 or fim <= ini:
        print("Não consegui delimitar o corpo das referências.")
        return 1
    t = t[:ini] + referencias() + t[fim:]

    io.open(ALVO, "w", encoding="utf-8").write(t)
    print(f"Parte 5 inserida ({len(CORPO)} blocos) e {len(REFS)} referências unificadas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
