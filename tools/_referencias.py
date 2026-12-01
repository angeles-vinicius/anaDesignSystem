#!/usr/bin/env python3
"""
Funde as referências do livro e do Apêndice numa lista só, em NBR 6023,
ordenada por sobrenome.

Uso único. Fica no repositório como registro de como a lista foi montada.

Nada aqui é inventado: entradas que chegaram incompletas do material
original continuam incompletas e são marcadas com [a confirmar], para que
a revisão saiba onde olhar em vez de confiar numa referência falsa.
"""
import io
import pathlib
import re

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ALVO = RAIZ / "repo" / "livro" / "Livro Completo.dc.html"

ITEM = ("font-family: 'Jost', sans-serif; font-size: 11px; line-height: 1.55; "
        "text-align: justify; color: #4E544E; margin: 0 0 9px;")
NOTA = ("font-family: 'Jost', sans-serif; font-size: 11.5px; font-style: italic; "
        "line-height: 1.6; color: #6B6F69; margin: 0 0 12px;")

A_CONFIRMAR = ' <span style="color:#9A7B3F;">[a confirmar]</span>'

# (chave de ordenação, texto, incompleta?)
REFS = [
 ("ABREU", "ABREU, Leandro Melo de; TRAEBERT, Eliane. <i>Relação entre tempo de tela e "
  "excesso de peso em crianças de seis anos</i>. Ânima Educação, 2020.", True),
 ("ARAN", "ARÁN, Márcia. <i>Família contemporânea e mudanças de parentalidade</i>. 2003.", True),
 ("AZEVEDO", "AZEVEDO, L. J. C. A transferência na clínica com crianças. "
  "<i>Cadernos UniFOA</i>, 2018.", True),
 ("BIGONI", "BIGONI, B. L.; TREVISOL, M. Brincando com a transferência: um estudo de caso "
  "psicanalítico. <i>Anuário Pesquisa e Extensão Unoesc</i>, 2024.", True),
 ("BLEICHMAR", "BLEICHMAR, Silvia. <i>A fundação do inconsciente: destinos de pulsão, "
  "destinos do sujeito</i>. Porto Alegre: Artes Médicas, 1994.", False),
 ("CINTRA", "CINTRA, Elisa Maria de Ulhôa; FIGUEIREDO, Luís Cláudio. <i>Melanie Klein: "
  "estilo e pensamento</i>. São Paulo: Escuta, 2010.", False),
 ("DOLTO", "DOLTO, Françoise. <i>Psicanálise e pediatria</i>. 4. ed. Rio de Janeiro: LTC, "
  "2004. (Trabalho original publicado em 1971).", False),
 ("FANTONI", "FANTONI, Marcos R.; FULGENCIO, Leopoldo. Anna Freud: uma desenvolvimentista "
  "quase esquecida.", True),
 ("FREUD1917", "FREUD, Sigmund. Luto e melancolia (1917). In: ______. <i>Edição standard "
  "brasileira das obras psicológicas completas de Sigmund Freud</i>. Rio de Janeiro: Imago, "
  "1996. v. 14, p. 245-263.", False),
 ("FREUD1919", "FREUD, Sigmund. Sobre o ensino da psicanálise nas universidades (1919). In: "
  "______. <i>Edição standard brasileira das obras psicológicas completas de Sigmund "
  "Freud</i>. Rio de Janeiro: Imago, 1996. v. 17, p. 185-189.", False),
 ("FREUD1920", "FREUD, Sigmund. Além do princípio de prazer (1920). In: ______. <i>Edição "
  "standard brasileira das obras psicológicas completas de Sigmund Freud</i>. Rio de "
  "Janeiro: Imago, 1996. v. 18, p. 11-75.", False),
 ("FREUDHANS", "FREUD, Sigmund. O pequeno Hans (análise da fobia de um menino de cinco "
  "anos). In: ______. <i>Obras completas, v. 8: O delírio e os sonhos na “Gradiva” de "
  "Jensen, o pequeno Hans e outros textos (1906-1909)</i>. Tradução de Paulo César de "
  "Souza. São Paulo: Companhia das Letras, 2015.", False),
 ("FROMER", "FROMER, L. <i>A transferência na clínica infantil: perspectivas inglesa e "
  "francesa de psicanálise</i>. São Paulo: PUC-SP, 2013.", True),
 ("JERUSALINSKY_A", "JERUSALINSKY, Alfredo (Org.). <i>Dossiê autismo</i>. São Paulo: "
  "Instituto Langage, 2015.", False),
 ("JERUSALINSKY_J", "JERUSALINSKY, Julieta. Que rede nos sustenta no balanço da web? O "
  "sujeito na era das relações virtuais. In: BAPTISTA, Angela; JERUSALINSKY, Julieta "
  "(Org.). <i>Intoxicações eletrônicas: o sujeito na era das relações virtuais</i>. "
  "Salvador: Ágalma, 2017. p. 13-38.", False),
 ("KAES", "KAËS, René. <i>Os espaços psíquicos comuns e partilhados: transmissão e "
  "negatividade</i>. São Paulo: Casa do Psicólogo, 2005.", False),
 ("KLEIN", "KLEIN, Melanie. <i>A psicanálise de crianças</i>. Rio de Janeiro: Imago, 1997. "
  "(Trabalho original publicado em 1932).", False),
 ("LACAN1", "LACAN, Jacques. <i>O seminário, livro 1: os escritos técnicos de Freud "
  "(1953-1954)</i>. Rio de Janeiro: Jorge Zahar, 1986.", False),
 ("LACAN11", "LACAN, Jacques. <i>O seminário, livro 11: os quatro conceitos fundamentais da "
  "psicanálise (1964)</i>. Rio de Janeiro: Jorge Zahar, 1988.", False),
 ("LACANNOTA", "LACAN, Jacques. Nota sobre a criança (1969). In: ______. <i>Outros "
  "escritos</i>. Rio de Janeiro: Jorge Zahar, 2003. p. 369-370.", False),
 ("MANNONI", "MANNONI, Maud. <i>A criança, sua “doença” e os outros</i>. São Paulo: Via "
  "Lettera, 1999. (Trabalho original publicado em 1964).", False),
 ("MARTINS", "MARTINS, M. <i>As novas configurações familiares: novos vínculos "
  "contemporâneos</i>. 2023.", True),
 ("TESSER", "TESSER, E. <i>O diálogo na clínica de linguagem: considerações sobre "
  "transferência e intersubjetividade</i>. São Paulo: PUC-SP, 2012.", True),
 ("TISSERON", "TISSERON, Serge. <i>Enfants sous influence: les écrans rendent-ils les "
  "jeunes violents?</i> Paris: Armand Colin, 2000.", False),
 ("WINNICOTT1951", "WINNICOTT, Donald Woods. Objetos transicionais e fenômenos "
  "transicionais (1951). In: ______. <i>Da pediatria à psicanálise: obras escolhidas</i>. "
  "Rio de Janeiro: Imago, 2000. p. 316-331.", False),
 ("WINNICOTT1956", "WINNICOTT, Donald Woods. A tendência antissocial (1956). In: ______. "
  "<i>Da pediatria à psicanálise: obras escolhidas</i>. Rio de Janeiro: Imago, 2000. "
  "p. 406-416.", False),
 ("WINNICOTT1969", "WINNICOTT, Donald Woods. O uso de um objeto e relacionamento através de "
  "identificações (1969). In: ______. <i>O brincar e a realidade</i>. Rio de Janeiro: "
  "Imago, 1975. p. 121-131.", False),
 ("WINNICOTT1971", "WINNICOTT, Donald Woods. <i>O brincar e a realidade</i>. Rio de "
  "Janeiro: Imago, 1975. (Trabalho original publicado em 1971).", False),
 ("WINNICOTTMUNDO", "WINNICOTT, Donald Woods. <i>A criança e o seu mundo</i>. 7. ed. Rio de "
  "Janeiro: LTC, 2022.", False),
]

# Citadas no corpo sem entrada correspondente. Não inventar: listar.
SEM_ENTRADA = [
    "Cavalcanti et al., 2024", "Costa-Moura, 2015", "Diniz e Amparo, 2025",
    "Dolto, 1991", "Ferreira, 2023", "Freud, 1940", "Guimarães, 2016",
    "Henriques et al., 2024", "Mascarenhas e Trad, 2024", "Moreira, 2018",
    "Roudinesco, 1998", "Sociedade Brasileira de Pediatria, 2019",
    "Tafuri, 2003", "Trindade, 2024", "Vorcaro, 1999",
]


def montar() -> str:
    linhas = [
        f'<p style="{NOTA}">Lista única, em ordem alfabética de sobrenome, formato NBR 6023. '
        f'As entradas marcadas como [a confirmar] chegaram incompletas do material de origem '
        f'e precisam de editora, local ou paginação antes da publicação.</p>'
    ]
    for _, texto, incompleta in sorted(REFS, key=lambda r: r[0]):
        linhas.append(f'<p style="{ITEM}">{texto}{A_CONFIRMAR if incompleta else ""}</p>')
    linhas.append(
        "<div style=\"font-family: 'EB Garamond', serif; font-size: 25px; line-height: 1.2; "
        'color: #2E3330; margin: 30px 0 10px;">Citações sem referência</div>'
    )
    linhas.append(
        f'<p style="{NOTA}">Estas obras são citadas ao longo do texto mas ainda não têm '
        f'entrada completa acima. Precisam ser levantadas ou a citação retirada.</p>'
    )
    linhas.append(f'<p style="{ITEM}">' + "; ".join(SEM_ENTRADA) + ".</p>")
    return "\n".join(linhas) + "\n"


def main() -> int:
    t = io.open(ALVO, encoding="utf-8").read()
    abertura = t.find("Referências</div>")
    if abertura < 0:
        print("Não encontrei a seção Referências.")
        return 1
    ini = t.find(">", t.find("</div>", abertura) + 6) + 1
    ini = t.find("<p ", abertura)
    fim = t.find("break-before: page", abertura)
    fim = t.rfind("<div style=", 0, fim) if fim > 0 else len(t)
    if ini < 0 or fim <= ini:
        print("Não consegui delimitar o corpo da seção.")
        return 1
    novo = t[:ini] + montar() + t[fim:]
    io.open(ALVO, "w", encoding="utf-8").write(novo)
    print(f"{len(REFS)} referências em lista única; "
          f"{sum(1 for r in REFS if r[2])} marcadas [a confirmar]; "
          f"{len(SEM_ENTRADA)} citações sem entrada listadas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
