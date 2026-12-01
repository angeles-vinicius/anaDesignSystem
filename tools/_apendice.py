#!/usr/bin/env python3
"""
Insere o Apêndice da supervisão no miolo, antes da seção Referências.

Uso único — depois de rodar, o conteúdo vive no .dc.html e este script
não precisa ser executado de novo. Fica no repositório como registro de
como o capítulo entrou.
"""
import io
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
ALVO = RAIZ / "repo" / "livro" / "Livro Completo.dc.html"

P = ("font-family: 'EB Garamond', serif; font-size: 13.5px; line-height: 1.65; "
     "text-align: justify; color: #2E3330; margin: 0 0 10px; text-indent: 18px; ")
P0 = P.replace("text-indent: 18px; ", "text-indent: 0; ")
H2 = ("font-family: 'Jost', sans-serif; font-size: 13px; font-weight: 700; "
      "letter-spacing: 0.08em; text-transform: uppercase; color: #5C7A6C; margin: 20px 0 8px;")
H3 = ("font-family: 'EB Garamond', serif; font-size: 17px; font-weight: 600; "
      "color: #2E3330; margin: 18px 0 6px;")
NOTA = ("font-family: 'Jost', sans-serif; font-size: 11.5px; line-height: 1.6; "
        "color: #6B6F69; margin: 0 0 16px; padding: 12px 14px; "
        "border-left: 3px solid #DFAA61; background: #EFEADF;")

ABERTURA = (
    '<div style="break-before: page; padding-top: 60px;">'
    '<div style="font-size: 15px; letter-spacing: 0.22em; text-transform: uppercase; '
    "color: #5C7A6C; font-family: 'Jost', sans-serif; margin-bottom: 14px;\">Apêndice</div>"
    "<div style=\"font-family: 'EB Garamond', serif; font-size: 40px; line-height: 1.1; "
    'color: #2E3330;">A supervisão na clínica psicanalítica infantil contemporânea</div>'
    '<div style="width: 64px; height: 3px; background: #DFAA61; margin-top: 18px;"></div></div>'
)

BLOCOS: list[tuple[str, str]] = [
    ("nota",
     "Este apêndice é dirigido a quem atende. Retoma os cinco casos da Parte 3 — "
     "ansiedade de separação, agressividade escolar, uso de tecnologia, luto e "
     "linguagem — mas de outra posição: ali eles foram narrados por quem conduz o "
     "atendimento; aqui, por quem supervisiona. O deslocamento entre esses dois "
     "olhares é o que este texto pretende transmitir. O leitor que não atende pode "
     "encerrar o livro na Parte 4 sem perda."),

    ("p0",
     "A supervisão clínica ocupa um lugar estruturante no tripé da formação "
     "psicanalítica proposto por Freud (1919/1996) e institucionalizado por Max "
     "Eitingon, articulando-se de modo indissociável à análise pessoal do praticante "
     "e ao estudo teórico contínuo. Quando o campo de atuação se volta para a clínica "
     "com crianças na contemporaneidade, porém, o dispositivo supervisivo ganha "
     "contornos singulares e exige deslocamentos técnicos e éticos em relação ao "
     "modelo clássico dedicado ao atendimento de adultos."),
    ("p",
     "Na clínica infantil, o supervisor não ocupa o lugar de um mestre detentor de um "
     "saber normativo sobre o desenvolvimento, mas o de um terceiro que sustenta a "
     "escuta e o desejo do analista diante das intensidades pulsionais que atravessam "
     "o setting. Como aponta Lacan (1953-1954/1986), o analista opera a partir de sua "
     "posição na transferência; na supervisão, trata-se de decantar o que faz obstáculo "
     "a essa escuta, permitindo que o supervisionando suporte o não saber necessário "
     "para que a verdade subjetiva da criança possa emergir."),

    ("h2", "As especificidades da transferência na clínica com crianças"),
    ("p0",
     "Diferentemente da neurose de transferência clássica observada na clínica com "
     "adultos, a transferência na análise de crianças raramente se estabelece de forma "
     "linear ou circunscrita à dupla analista-paciente. Como evidenciaram Dolto "
     "(1971/2004) e Mannoni (1964/1999), a criança chega ao consultório inserida em uma "
     "trama discursiva familiar que a precede e, muitas vezes, determina o lugar que ela "
     "ocupa no fantasma parental."),
    ("p",
     "A multiplicidade transferencial exige que o analista maneje simultaneamente a "
     "transferência da criança, dos pais ou cuidadores e, frequentemente, das "
     "instituições escolares e equipes médicas. A supervisão funciona como espaço de "
     "decantação para distinguir o que constitui sintoma estrutural da criança — "
     "resposta subjetiva própria — e o que corresponde à demanda ou à angústia dos pais "
     "(LACAN, 1969/2003)."),
    ("p",
     "O atendimento infantil também convoca o corpo, o ato e a regressão de maneira "
     "visceral. Conforme destacou Klein (1932/1997), a criança expressa suas fantasias "
     "inconscientes e angústias mais primitivas diretamente na ação lúdica e na relação "
     "imediata com o analista, frequentemente colocado no lugar de objeto parcial, "
     "parceiro de jogo ou alvo da destrutividade. O espaço supervisivo acolhe aquilo que "
     "escapa à simbolização imediata do analista durante a sessão: os afetos brutos, a "
     "exaustão física, a paralisia diante das atuações infantis."),

    ("h2", "Os desafios do contemporâneo no setting infantil"),
    ("p0",
     "A supervisão contemporânea não pode prescindir de uma leitura crítica das mutações "
     "culturais, tecnológicas e discursivas que moldam as subjetividades na atualidade. O "
     "sintoma infantil responde hoje às novas configurações do laço social, à "
     "hiperconectividade e ao avanço da lógica medicalizante sobre a infância."),
    ("p",
     "Jogos digitais, vídeos e dispositivos móveis deixaram de ser meros objetos externos "
     "para se constituírem como linguagens, próteses narcísicas e defesas psíquicas. "
     "Apoiando-se nas contribuições de Tisseron (2000) sobre a relação com as imagens, a "
     "supervisão auxilia o analista a escutar o brincar mediado pelo digital sem recair em "
     "julgamentos moralistas nem na recusa técnica, buscando discernir qual fantasma, "
     "angústia ou busca de continência se encena na interface virtual."),
    ("p",
     "Pais, escolas e planos de saúde chegam aos consultórios cada vez mais munidos de "
     "siglas e laudos prévios. Como adverte Jerusalinsky (2015), a redução do sofrimento "
     "psíquico infantil a categorias neurobiológicas apaga a história do sujeito. O "
     "supervisor sustenta, junto ao analista em formação, a ética da psicanálise — que "
     "aposta na singularidade e no tempo lógico de compreender — frente à urgência social "
     "por normatização comportamental."),
    ("p",
     "A clínica atual demanda ainda uma escuta desvinculada de modelos normativos rígidos "
     "sobre a família nuclear tradicional, auxiliando o analista a navegar pelas dinâmicas "
     "transferenciais presentes nas guardas compartilhadas, famílias monoparentais, "
     "homoafetivas, recompostas ou mediadas por tecnologias reprodutivas."),

    ("h2", "A escuta do brincar e o espelhamento transferencial"),
    ("p0",
     "Enquanto o relato de uma sessão com adultos apoia-se primordialmente na cadeia "
     "associativa verbal, a transmissão clínica de um atendimento infantil exige que o "
     "analista narre cenas, gestos, desenhos, tonalidades afetivas e silêncios. Para "
     "Winnicott (1971/1975), a psicoterapia ocorre na sobreposição de duas áreas do "
     "brincar — a do paciente e a do terapeuta —, sendo o brincar por si mesmo uma terapia "
     "e o espaço onde a criatividade psíquica se funda."),
    ("p",
     "Na supervisão, observa-se com frequência o fenômeno descrito por Kaës (2005) como "
     "espelhamento transferencial: aquilo que não pôde ser simbolizado no encontro entre a "
     "criança e o analista tende a ser reencenado na relação entre o supervisionando e o "
     "supervisor. Um analista que se apresenta confuso, silenciado ou tomado por uma "
     "urgência de agir durante a supervisão pode estar reproduzindo, por ressonância "
     "inconsciente, exatamente a vivência emocional da criança diante de um ambiente "
     "imprevisível. A supervisão opera, assim, como espaço potencial, devolvendo ao "
     "analista a capacidade de fantasiar, sustentar o paradoxo e construir saídas lúdicas "
     "onde o atendimento parecia estagnado."),

    ("h2", "Cinco recortes clínicos na prática supervisiva"),
    ("p0",
     "Para ilustrar como a supervisão opera frente às demandas atuais da infância, "
     "examinam-se os mesmos cinco casos da Parte 3, agora pelo que cada um deles exigiu do "
     "analista e do seu supervisor."),

    ("h3", "Caso 1 — Ansiedade de separação e a simbolização da ausência"),
    ("p0",
     "A cena clínica. Uma menina de cinco anos recusa-se a entrar na sala sem a mãe, "
     "agarrando-se ao seu corpo em choro intenso e reproduzindo o mesmo impasse na porta da "
     "escola. A analista, pressionada pela mãe a resolver rapidamente a crise para que a "
     "criança não perca o ano letivo, tenta convencer a menina verbalmente a entrar, sem "
     "sucesso."),
    ("p",
     "O trabalho na supervisão. À luz do jogo do Fort-Da descrito por Freud (1920/1996) e "
     "da noção winnicottiana de objeto transicional (WINNICOTT, 1951/2000), a supervisão "
     "evidencia que a analista havia se identificado com a demanda materna de separação "
     "imediata, precipitando a angústia de aniquilamento da criança. Ao deslocar o foco da "
     "separação física forçada para a construção de um espaço intermediário — permitindo "
     "inicialmente a presença da mãe na sala e introduzindo brincadeiras de esconder e "
     "achar objetos —, a criança pôde simbolizar a ausência sem vivê-la como abandono "
     "definitivo."),

    ("h3", "Caso 2 — Agressividade escolar e a sobrevivência do analista"),
    ("p0",
     "A cena clínica. Um menino de oito anos é encaminhado pela escola após episódios "
     "recorrentes de destruição de materiais e agressões a colegas, acompanhado de um "
     "pedido de avaliação neurológica urgente. Nas sessões, atira brinquedos contra as "
     "paredes e ameaça quebrar os objetos do consultório. O analista relata o temor de "
     "perder o controle do setting e a tentação de adotar uma postura pedagógica e "
     "repressiva."),
    ("p",
     "O trabalho na supervisão. Retomando Winnicott (1969/1975) sobre o uso de um objeto e "
     "a tendência antissocial como pedido de socorro ao ambiente (WINNICOTT, 1956/2000), o "
     "supervisor ajuda o analista a compreender que a destrutividade da criança testa a "
     "confiabilidade e a sobrevivência do outro sem retaliação. Ao sustentar limites firmes "
     "e não punitivos — preservando a integridade física de ambos enquanto nomeia a raiva e "
     "o desamparo por trás do ato —, o analista oferece continência psíquica, permitindo "
     "que o ato impulsivo ceda lugar à narrativa lúdica."),

    ("h3", "Caso 3 — Uso excessivo de tecnologia e a tela como defesa"),
    ("p0",
     "A cena clínica. Um pré-adolescente de onze anos passa até dez horas diárias conectado "
     "a jogos eletrônicos competitivos, com isolamento social e irritabilidade extrema "
     "quando os pais tentam retirar o aparelho. Nas sessões, traz o celular e permanece "
     "jogando em silêncio, recusando os jogos da caixa lúdica. A analista traz à supervisão "
     "um sentimento de inutilidade e exclusão, questionando se deveria proibir o uso do "
     "dispositivo durante o horário."),
    ("p",
     "O trabalho na supervisão. Com base nas reflexões de Tisseron (2000) e Jerusalinsky "
     "(2017) sobre o laço social na era digital, a supervisão revela que o sentimento de "
     "exclusão vivido pela analista espelha a solidão do garoto diante de pais absorvidos "
     "por suas próprias telas e exigências laborais. Em vez de interditar o aparelho — o "
     "que repetiria o conflito doméstico —, a analista é orientada a interessar-se pelas "
     "regras, avatares e perigos do jogo, transformando a tela em cena compartilhada. Aos "
     "poucos, os combates virtuais revelam fantasias de fragilidade corporal e medo de "
     "falhar diante das expectativas parentais."),

    ("h3", "Caso 4 — Luto infantil e o não dito familiar"),
    ("p0",
     "A cena clínica. Um menino de seis anos inicia análise após o falecimento súbito do "
     "pai, apresentando terrores noturnos e regressão no controle esfincteriano. Nas "
     "sessões, brinca repetidamente de enterrar bonecos na areia e desenterrá-los, mas a "
     "analista relata sentir um bloqueio afetivo e dificuldade em formular intervenções, "
     "evitando tocar no tema da morte para não traumatizar ainda mais o paciente."),
    ("p",
     "O trabalho na supervisão. A partir das elaborações de Freud (1917/1996) em Luto e "
     "melancolia e da clínica de Dolto (1971/2004) sobre o efeito patogênico dos segredos "
     "familiares, identifica-se que a analista estava capturada pelo pacto de silêncio da "
     "família, que evitava falar do pai falecido na tentativa de poupar o menino. O "
     "supervisor auxilia a analista a elaborar sua própria angústia diante da finitude e a "
     "validar a encenação lúdica da criança, possibilitando que a perda fosse nomeada com "
     "palavras verdadeiras e acessíveis à sua idade, destravando o trabalho de luto."),

    ("h3", "Caso 5 — Dificuldades de linguagem e a constituição do sujeito"),
    ("p0",
     "A cena clínica. Uma criança de três anos e meio chega ao consultório sem desenvolver "
     "fala articulada, comunicando-se apenas por gritos e apontamentos, já com suspeita "
     "diagnóstica. Os pais antecipam imediatamente cada gesto do filho, entregando-lhe "
     "objetos antes que ele precise formular qualquer pedido. Nas sessões, a analista vê-se "
     "rapidamente ocupando o mesmo lugar de intérprete onisciente, antecipando as vontades "
     "da criança durante as brincadeiras."),
    ("p",
     "O trabalho na supervisão. Apoiando-se na concepção lacaniana da constituição do "
     "sujeito no campo do Outro (LACAN, 1964/1988) e nas contribuições de Bleichmar (1994) "
     "sobre a fundação do inconsciente, a supervisão aponta que a antecipação materna — e "
     "contratransferencial da analista — obtura a falta necessária para que o apelo "
     "significante emerja. Orientada a introduzir um intervalo de espera lúdica e um não "
     "entender acolhedor, a analista cria um espaço de ausência no qual a criança é "
     "convocada a produzir seus primeiros fonemas e significantes próprios para alcançar o "
     "outro."),

    ("h2", "A ética da transmissão e o lugar do supervisor"),
    ("p0",
     "Na contemporaneidade, marcada pelo declínio das figuras de autoridade tradicionais e "
     "pela busca incessante por protocolos padronizados, a função do supervisor "
     "psicanalítico reafirma-se como um ato de resistência ética. O supervisor não se "
     "oferece como modelo ideal a ser imitado, mas como interlocutor experiente que "
     "autoriza o supervisionando a sustentar a singularidade de seu próprio estilo "
     "clínico."),
    ("p",
     "Supervisionar na clínica infantil hoje é, em última instância, zelar pela abertura ao "
     "inédito. É garantir que o analista em formação não sucumba à angústia dos pais, à "
     "pressa das instituições escolares ou ao reducionismo das classificações "
     "diagnósticas, preservando o consultório psicanalítico como território protegido onde "
     "a criança possa, enfim, brincar, simbolizar seu sofrimento e advir como sujeito de "
     "desejo e palavra."),
]


def montar() -> str:
    partes = [ABERTURA]
    for tipo, texto in BLOCOS:
        if tipo == "nota":
            partes.append(f'<div style="{NOTA}">{texto}</div>')
        elif tipo == "h2":
            partes.append(f'<div style="{H2}">{texto}</div>')
        elif tipo == "h3":
            partes.append(f'<div style="{H3}">{texto}</div>')
        else:
            partes.append(f'<p style="{P0 if tipo == "p0" else P}">{texto}</p>')
    return "\n".join(partes) + "\n"


def main() -> int:
    t = io.open(ALVO, encoding="utf-8").read()
    if "A supervisão na clínica psicanalítica infantil" in t:
        print("Apêndice já está no arquivo — nada a fazer.")
        return 0
    marca = '<div style="break-before: page; padding-top: 60px;">'
    i = t.find("Referências")
    i = t.rfind(marca, 0, i)
    if i < 0:
        print("Não encontrei a abertura da seção Referências.")
        return 1
    io.open(ALVO, "w", encoding="utf-8").write(t[:i] + montar() + t[i:])
    print(f"Apêndice inserido: {len(BLOCOS)} blocos.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
