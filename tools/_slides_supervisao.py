#!/usr/bin/env python3
"""
Acrescenta dois slides de supervisão ao deck da imersão, antes do
encerramento, e ajusta o roteiro do dia para refletir o bloco novo.

De propósito, os slides novos não declaram carga horária: o roteiro atual
descreve quatro blocos de 2 h (8 h no total) e o certificado passou a dizer
4 h. Enquanto isso não for decidido, nada aqui afirma um número.

Uso único. Fica no repositório como registro.
"""
import io
import pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ALVO = RAIZ / "repo" / "imersao" / "Slides.dc.html"

FAIXAS = (
    '<div style="position: absolute; left: 0; top: 0; right: 0; height: 22px; '
    'background: #A8BEB2;"></div>'
    '<div style="position: absolute; left: 0; top: 0; width: 420px; height: 22px; '
    'background: #DFAA61;"></div>'
)

CARTAO = ('<div style="background: #F4F0E7; padding: 40px 42px; display: flex; '
          'flex-direction: column; gap: 16px;">'
          "<div style=\"font-family: 'EB Garamond', serif; font-size: 44px; "
          'color: #2E3330;">{t}</div>'
          '<div style="font-size: 28px; font-weight: 300; line-height: 1.5; '
          'color: #4E544E;">{d}</div></div>')

DIVISOR = (
    '<section data-label="Parte 5" data-screen-label="14" '
    'data-speaker-notes="Bloco de supervisão. Lembrar que os casos são os mesmos da Parte 3, '
    'agora pela posição de quem supervisiona." '
    "style=\"background: #FBF8F1; font-family: 'Jost', sans-serif; overflow: hidden;\">"
    '<div style="position: absolute; left: 150px; top: 120px; right: 150px; display: flex; '
    'flex-direction: column; gap: 40px;">'
    '<div style="display: flex; flex-direction: column; gap: 16px;">'
    '<div style="font-size: 24px; letter-spacing: 0.2em; text-transform: uppercase; '
    'color: #5C7A6C;">Bloco 5 · supervisão</div>'
    "<div style=\"font-family: 'EB Garamond', serif; font-size: 64px; line-height: 1.08; "
    'color: #2E3330;">Quem escuta quem escuta</div>'
    '<div style="width: 96px; height: 4px; background: #DFAA61;"></div></div>'
    '<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 28px;">'
    + CARTAO.format(t="Transferência múltipla",
                    d="A criança, os pais, a escola, a equipe médica. Separar o sintoma da "
                      "criança da angústia de quem a traz.")
    + CARTAO.format(t="O contemporâneo",
                    d="Telas como linguagem e defesa; laudos que chegam antes da criança; "
                      "famílias fora do modelo nuclear.")
    + CARTAO.format(t="Espelhamento",
                    d="O que não se simbolizou na sessão reaparece na supervisão. O analista "
                      "confuso pode estar repetindo a criança.")
    + CARTAO.format(t="Ética da transmissão",
                    d="O supervisor não é modelo a imitar: autoriza o analista a sustentar o "
                      "próprio estilo clínico.")
    + "</div></div></section>"
)

CASO = ('<div style="background: #F4F0E7; padding: 34px 36px; display: flex; '
        'flex-direction: column; gap: 12px;">'
        "<div style=\"font-family: 'EB Garamond', serif; font-size: 38px; "
        'color: #2E3330;">{t}</div>'
        '<div style="font-size: 25px; font-weight: 300; line-height: 1.5; '
        'color: #4E544E;">{d}</div></div>')

CASOS = (
    '<section data-label="Os cinco casos na supervisão" data-screen-label="15" '
    'data-speaker-notes="Retomar rapidamente: em cada caso, o que travou foi algo do analista, '
    'não da criança." '
    "style=\"background: #F4F0E7; font-family: 'Jost', sans-serif; overflow: hidden;\">"
    + FAIXAS +
    '<div style="position: absolute; left: 150px; top: 110px; right: 150px; display: flex; '
    'flex-direction: column; gap: 32px;">'
    '<div style="display: flex; flex-direction: column; gap: 14px;">'
    '<div style="font-size: 24px; letter-spacing: 0.2em; text-transform: uppercase; '
    'color: #5C7A6C;">Os mesmos cinco casos</div>'
    "<div style=\"font-family: 'EB Garamond', serif; font-size: 58px; line-height: 1.08; "
    'color: #2E3330;">O que travou era do analista</div>'
    '<div style="width: 96px; height: 4px; background: #DFAA61;"></div></div>'
    '<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 22px;">'
    + CASO.format(t="Separação",
                  d="A analista havia assumido a pressa da mãe. Faltava espaço intermediário.")
    + CASO.format(t="Agressividade",
                  d="A destrutividade testava a sobrevivência do outro, não pedia punição.")
    + CASO.format(t="Tecnologia",
                  d="O sentimento de exclusão da analista espelhava a solidão do garoto.")
    + CASO.format(t="Luto",
                  d="A analista estava dentro do pacto de silêncio da família.")
    + CASO.format(t="Linguagem",
                  d="Antecipar o pedido da criança fecha o espaço onde a fala nasceria.")
    + "</div></div></section>"
)


def main() -> int:
    t = io.open(ALVO, encoding="utf-8").read()
    if 'data-label="Parte 5"' in t:
        print("Slides de supervisão já estão no deck — nada a fazer.")
        return 0

    i = t.find('<section data-label="Encerramento"')
    if i < 0:
        print("Não achei o slide de encerramento.")
        return 1
    t = t[:i] + DIVISOR + "\n" + CASOS + "\n  " + t[i:]

    # encerramento passa a ser o 16º
    t = t.replace('data-label="Encerramento" data-screen-label="13"',
                  'data-label="Encerramento" data-screen-label="16"')

    # roteiro do dia: eram quatro blocos, agora são cinco
    t = t.replace("Quatro blocos, dois intervalos", "Cinco blocos, dois intervalos")
    marca = '<div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 28px;">'
    i = t.find(marca, t.find('data-label="Roteiro do dia"'))
    fim = t.find("</div>\n    </div>", i)
    if fim < 0:
        fim = t.find("</section>", i)
    novo = ('<div style="background: #F4F0E7; padding: 40px 42px; display: flex; '
            'flex-direction: column; gap: 14px;">'
            '<div style="font-size: 22px; letter-spacing: 0.18em; text-transform: uppercase; '
            'color: #5C7A6C;">Bloco 5</div>'
            "<div style=\"font-family: 'EB Garamond', serif; font-size: 44px; line-height: "
            '1.14; color: #2E3330;">Supervisão</div>'
            '<div style="font-size: 26px; font-weight: 300; line-height: 1.55; '
            'color: #4E544E;">Os cinco casos relidos da posição de quem supervisiona.</div>'
            "</div>")
    t = t[:fim] + novo + t[fim:]

    io.open(ALVO, "w", encoding="utf-8").write(t)
    print("2 slides de supervisão inseridos; roteiro passa a cinco blocos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
