"""
Shared UI strings, Pedro Alcàcer's current Berlin biography (6 languages),
and unified Caravelle-style HTML/CSS template for all 6 Solo programme PDFs.
"""

LANGUAGES = ["it", "en", "es", "fr", "ca", "de"]

ACCENT = "#2d7196"
TEXT = "#1f2429"
TEXT_MUTED = "#4a5560"
ROW_ALT = "#f4f6f8"
RULE_DOTTED = "#c4cdd5"

UI = {
    "it": {
        "page_of": "{n} di {total}",
        "prog_heading": "PROGRAMMA",
        "about_heading": "IN MERITO AL PROGRAMMA",
        "bio_heading": "BIOGRAFIA",
        "contact_city": "Berlino, Germania",
        "instruments_note_label": "Strumenti",
    },
    "en": {
        "page_of": "{n} of {total}",
        "prog_heading": "PROGRAMME",
        "about_heading": "ABOUT THE PROGRAMME",
        "bio_heading": "BIOGRAPHY",
        "contact_city": "Berlin, Germany",
        "instruments_note_label": "Instruments",
    },
    "es": {
        "page_of": "{n} de {total}",
        "prog_heading": "PROGRAMA",
        "about_heading": "ACERCA DEL PROGRAMA",
        "bio_heading": "BIOGRAFÍA",
        "contact_city": "Berlín, Alemania",
        "instruments_note_label": "Instrumentos",
    },
    "fr": {
        "page_of": "{n} sur {total}",
        "prog_heading": "PROGRAMME",
        "about_heading": "À PROPOS DU PROGRAMME",
        "bio_heading": "BIOGRAPHIE",
        "contact_city": "Berlin, Allemagne",
        "instruments_note_label": "Instruments",
    },
    "ca": {
        "page_of": "{n} de {total}",
        "prog_heading": "PROGRAMA",
        "about_heading": "SOBRE EL PROGRAMA",
        "bio_heading": "BIOGRAFIA",
        "contact_city": "Berlín, Alemanya",
        "instruments_note_label": "Instruments",
    },
    "de": {
        "page_of": "{n} von {total}",
        "prog_heading": "PROGRAMM",
        "about_heading": "ÜBER DAS PROGRAMM",
        "bio_heading": "BIOGRAFIE",
        "contact_city": "Berlin, Deutschland",
        "instruments_note_label": "Instrumente",
    },
}

PEDRO_BIO = {
    "it": [
        "Nato nel 1982 a Città del Messico, ha iniziato precocemente la sua formazione musicale sotto l’influenza del padre, il musicista jazz catalano Francesc Alcàcer, crescendo in una famiglia creativa. Ha studiato chitarra jazz con Francisco Lelo de la Rea e subito dopo chitarra classica e composizione con Héctor Ramos. Ha completato gli studi di chitarra classica presso la rinomata “Escuela Nacional de Música”-UNAM, proseguendo con docenti di spicco quali Isabelle Villei, Eloy Cruz e Antonio Corona, specializzandosi nel repertorio rinascimentale e barocco.",
        "Nel 2006 si trasferisce a Barcellona, in Spagna, dove consegue il titolo professionale per gli strumenti a corde pizzicate del Rinascimento e del Barocco presso il Conservatorio di Girona con Xavier Díaz-Latorre. Prosegue poi gli studi alla Hochschule für Künste di Brema, diplomandosi in liuto con Joachim Held e Lee Santana.",
        "Ha continuato il perfezionamento strumentale con Evangelina Mascardi in Italia, svolgendo un’intensa attività concertistica come solista e continuista. Ha collaborato con direttori di rilievo quali Gabriel Garrido, Alessandro di Marchi, Marco Mencoboni, Paolo Faldi, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, Gerhard Oppel, Burak Özdemir e altri, esibendosi in prestigiosi festival in Italia, Germania, Spagna, Francia, Repubblica Ceca, Belgio, Paesi Bassi, Brasile e Messico.",
        "Attualmente vive a Berlino e collabora con diverse realtà della musica antica in Europa.",
    ],
    "en": [
        "Born in 1982 in Mexico City, Pedro Alcàcer Doria began his musical education at an early age under the influence of his father, the Catalan jazz musician Francesc Alcàcer, growing up in a creative family. He studied jazz guitar with Francisco Lelo de la Rea and soon afterwards classical guitar and composition with Héctor Ramos. He completed his classical guitar studies at the renowned “Escuela Nacional de Música”-UNAM, continuing with distinguished teachers such as Isabelle Villei, Eloy Cruz, and Antonio Corona, specializing in Renaissance and Baroque repertoire.",
        "In 2006 he moved to Barcelona, Spain, where he obtained his professional diploma in Renaissance and Baroque plucked string instruments at the Conservatory of Girona under Xavier Díaz-Latorre. He then continued his studies at the Hochschule für Künste in Bremen, earning his lute degree with Joachim Held and Lee Santana.",
        "He pursued further instrumental refinement with Evangelina Mascardi in Italy while working intensively as a soloist and continuo player. He has collaborated with renowned conductors including Gabriel Garrido, Alessandro di Marchi, Marco Mencoboni, Paolo Faldi, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, Gerhard Oppel, and Burak Özdemir, performing at prestigious festivals in Italy, Germany, Spain, France, the Czech Republic, Belgium, the Netherlands, Brazil, and Mexico.",
        "He currently lives in Berlin and collaborates with early music ensembles across Europe.",
    ],
    "es": [
        "Nacido en 1982 en Ciudad de México, inició su formación musical a temprana edad bajo la influencia de su padre, el músico de jazz catalán Francesc Alcàcer, creciendo en el seno de una familia creativa. Estudió guitarra jazz con Francisco Lelo de la Rea e inmediatamente después guitarra clásica y composición con Héctor Ramos. Completó sus estudios de guitarra clásica en la reconocida “Escuela Nacional de Música”-UNAM y continuó con destacados maestros como Isabelle Villei, Eloy Cruz y Antonio Corona, especializándose en el repertorio renacentista y barroco.",
        "En 2006 se trasladó a Barcelona, España, donde obtuvo el título profesional en instrumentos de cuerda pulsada del Renacimiento y del Barroco en el Conservatorio de Girona con Xavier Díaz-Latorre. Posteriormente continuó sus estudios en la Hochschule für Künste de Bremen, graduándose en laúd con Joachim Held y Lee Santana.",
        "Continuó su perfeccionamiento instrumental con Evangelina Mascardi en Italia, desarrollando una intensa actividad como solista y continuista. Ha colaborado con destacados directores como Gabriel Garrido, Alessandro di Marchi, Marco Mencoboni, Paolo Faldi, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, Gerhard Oppel y Burak Özdemir, presentándose en prestigiosos festivales de Italia, Alemania, España, Francia, República Checa, Bélgica, Países Bajos, Brasil y México.",
        "Actualmente vive en Berlín y colabora con diversos conjuntos de música antigua en Europa.",
    ],
    "fr": [
        "Né en 1982 à Mexico, Pedro Alcàcer Doria commence très tôt sa formation musicale sous l’influence de son père, le musicien de jazz catalan Francesc Alcàcer, au sein d’une famille créative. Il étudie la guitare jazz avec Francisco Lelo de la Rea, puis très vite la guitare classique et la composition avec Héctor Ramos. Diplômé en guitare classique de la célèbre « Escuela Nacional de Música »-UNAM, il poursuit ses études auprès de professeurs renommés tels qu’Isabelle Villei, Eloy Cruz et Antonio Corona, se spécialisant dans le répertoire de la Renaissance et du Baroque.",
        "En 2006, il s’installe à Barcelone, en Espagne, où il obtient le diplôme professionnel d’instruments à cordes pincées de la Renaissance et du Baroque au Conservatoire de Gérone avec Xavier Díaz-Latorre. Il poursuit ensuite ses études à la Hochschule für Künste de Brême, où il obtient son diplôme de luth auprès de Joachim Held et Lee Santana.",
        "Il perfectionne ensuite son jeu instrumental auprès d’Evangelina Mascardi en Italie, menant une intense activité de soliste et de continuiste. Il a collaboré avec des chefs renommés tels que Gabriel Garrido, Alessandro di Marchi, Marco Mencoboni, Paolo Faldi, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, Gerhard Oppel et Burak Özdemir, se produisant dans de prestigieux festivals en Italie, Allemagne, Espagne, France, République tchèque, Belgique, Pays-Bas, Brésil et Mexique.",
        "Il vit actuellement à Berlin et collabore avec divers ensembles de musique ancienne en Europe.",
    ],
    "ca": [
        "Nascut el 1982 a la Ciutat de Mèxic, va iniciar la seva formació musical de ben jove sota la influència del seu pare, el músic de jazz català Francesc Alcàcer, creixent en una família creativa. Va estudiar guitarra de jazz amb Francisco Lelo de la Rea i tot seguit guitarra clàssica i composició amb Héctor Ramos. Va completar els seus estudis de guitarra clàssica a la reconeguda “Escuela Nacional de Música”-UNAM i va continuar amb mestres destacats com Isabelle Villei, Eloy Cruz i Antonio Corona, especialitzant-se en el repertori renaixentista i barroc.",
        "El 2006 es va traslladar a Barcelona, Espanya, on va obtenir el títol professional d’instruments de corda polsada del Renaixement i del Barroc al Conservatori de Girona amb Xavier Díaz-Latorre. Després va continuar els seus estudis a la Hochschule für Künste de Bremen, on es va diplomar en llaüt amb Joachim Held i Lee Santana.",
        "Va continuar el seu perfeccionament instrumental amb Evangelina Mascardi a Itàlia, desenvolupant una intensa activitat com a solista i continuista. Ha col·laborat amb directors de prestigi com Gabriel Garrido, Alessandro di Marchi, Marco Mencoboni, Paolo Faldi, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, Gerhard Oppel i Burak Özdemir, actuant en prestigiosos festivals a Itàlia, Alemanya, Espanya, França, República Txeca, Bèlgica, Països Baixos, Brasil i Mèxic.",
        "Actualment viu a Berlín i col·labora amb diverses formacions de música antiga arreu d’Europa.",
    ],
    "de": [
        "Geboren 1982 in Mexiko-Stadt, begann Pedro Alcàcer Doria seine musikalische Ausbildung schon früh unter dem Einfluss seines Vaters, des katalanischen Jazzmusikers Francesc Alcàcer, und wuchs in einer kreativen Familie auf. Er studierte Jazzgitarre bei Francisco Lelo de la Rea sowie anschließend klassische Gitarre und Komposition bei Héctor Ramos. Sein Studium der klassischen Gitarre schloss er an der renommierten „Escuela Nacional de Música“-UNAM ab und setzte seine Ausbildung bei namhaften Lehrern wie Isabelle Villei, Eloy Cruz und Antonio Corona mit Schwerpunkt auf dem Renaissance- und Barockrepertoire fort.",
        "2006 zog er nach Barcelona, Spanien, wo er am Konservatorium von Girona bei Xavier Díaz-Latorre das Berufsdiplom für Zupfinstrumente der Renaissance und des Barock erwarb. Anschließend setzte er sein Studium an der Hochschule für Künste in Bremen fort, wo er bei Joachim Held und Lee Santana sein Lautendiplom absolvierte.",
        "Seine instrumentale Weiterbildung vertiefte er bei Evangelina Mascardi in Italien und entfaltete eine rege Konzerttätigkeit als Solist und Continuospieler. Er arbeitete mit bedeutenden Dirigenten wie Gabriel Garrido, Alessandro di Marchi, Marco Mencoboni, Paolo Faldi, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, Gerhard Oppel und Burak Özdemir zusammen und trat bei renommierten Festivals in Italien, Deutschland, Spanien, Frankreich, Tschechien, Belgien, den Niederlanden, Brasilien und Mexiko auf.",
        "Derzeit lebt er in Berlin und arbeitet europaweit mit verschiedenen Ensembles für Alte Musik zusammen.",
    ],
}


def build_solo_html(prog: dict, lang: str, cover_b64: str, portrait_b64: str) -> str:
    ui = UI[lang]
    lp = prog["langs"][lang]
    total_pages = 4

    def header_html(page_num: int) -> str:
        label = ui["page_of"].format(n=page_num, total=total_pages)
        return f"""
        <div class="page-header">
          <div class="page-num">{label}</div>
          <div class="top-rule"></div>
        </div>"""

    footer_left = lp["footer"]
    def footer_html() -> str:
        return f"""
        <div class="page-footer">
          <div class="bottom-rule"></div>
          <div class="footer-row">
            <span class="footer-label">{footer_left}</span>
            <span class="footer-site">www.pedroalcacer.com</span>
          </div>
        </div>"""

    # Count total repertoire rows to auto-tune table spacing for dense programmes (e.g. Danzig 22 items)
    total_items = sum(len(s["items"]) for s in lp["sections"])
    total_secs = len(lp["sections"])
    dense = total_items >= 17 or (total_items + total_secs >= 19)
    very_dense = total_items >= 21

    prog_rows = []
    for sec in lp["sections"]:
        if sec.get("title"):
            prog_rows.append(
                f'<tr class="sec-row"><td colspan="2"><span class="sec-label">{sec["title"]}</span></td></tr>'
            )
        else:
            prog_rows.append('<tr class="spacer-row"><td colspan="2"></td></tr>')
        for idx, (piece, source) in enumerate(sec["items"]):
            row_cls = "alt" if idx % 2 == 0 else "plain"
            prog_rows.append(
                f'<tr class="item-row {row_cls}">'
                f'<td class="col-piece"><span class="bullet">•</span><span>{piece}</span></td>'
                f'<td class="col-source">{source}</td>'
                f"</tr>"
            )
    prog_table_html = "\n".join(prog_rows)

    instruments_note = ""
    if lp.get("instruments_detail"):
        instruments_note = (
            f'<div class="instruments-note">'
            f'<strong>{ui["instruments_note_label"]}:</strong> {lp["instruments_detail"]}'
            f"</div>"
        )

    about_paras = "\n".join(f"<p>{p}</p>" for p in lp["about_paragraphs"])
    about_credit = ""
    if lp.get("about_author"):
        about_credit = f'<div class="about-author">{lp["about_author"]}</div>'

    about_len = sum(len(p) for p in lp["about_paragraphs"])
    about_dense_cls = "about-dense" if about_len > 2900 else ""

    bio_paras = "\n".join(f"<p>{p}</p>" for p in PEDRO_BIO[lang])

    table_cls = "prog-table"
    if very_dense:
        table_cls += " very-dense"
    elif dense:
        table_cls += " dense"

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Raleway:ital,wght@0,200;0,300;0,400;0,500;0,600;0,700;1,300;1,400&display=swap" rel="stylesheet">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{
    width: 210mm;
    background: #ffffff;
    color: {TEXT};
    font-family: 'Raleway', 'Helvetica Neue', Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
  }}

  @page {{
    size: A4 portrait;
    margin: 0;
  }}

  .page {{
    width: 210mm;
    height: 297mm;
    padding: 13mm 20mm 16mm 20mm;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    break-after: page;
    overflow: hidden;
    position: relative;
  }}
  .page:last-child {{
    page-break-after: auto;
    break-after: auto;
  }}

  /* Header & Footer — exact Caravelle design system */
  .page-header {{
    flex: 0 0 auto;
    margin-bottom: 5mm;
  }}
  .page-num {{
    text-align: right;
    font-size: 8.5pt;
    font-weight: 500;
    color: {TEXT_MUTED};
    margin-bottom: 2.2mm;
    letter-spacing: 0.02em;
  }}
  .top-rule {{
    height: 2.6pt;
    background: {ACCENT};
    width: 100%;
  }}

  .page-body {{
    flex: 1 1 auto;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}

  .page-footer {{
    flex: 0 0 auto;
    margin-top: 4mm;
  }}
  .bottom-rule {{
    height: 0.9pt;
    background: {ACCENT};
    width: 100%;
    margin-bottom: 2.4mm;
  }}
  .footer-row {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }}
  .footer-label {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 11.5pt;
    font-weight: 700;
    color: #3c434a;
    letter-spacing: 0.01em;
  }}
  .footer-site {{
    font-family: 'Raleway', sans-serif;
    font-size: 8.5pt;
    font-weight: 500;
    color: {ACCENT};
    letter-spacing: 0.02em;
  }}

  /* PAGE 1: COVER */
  .cover-body {{
    align-items: center;
    justify-content: center;
    padding-bottom: 6mm;
  }}
  .artwork-frame {{
    max-width: 162mm;
    border: 0.9pt solid #2f353b;
    padding: 2mm;
    background: #ffffff;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
  }}
  .artwork-frame img {{
    display: block;
    max-width: 158mm;
    max-height: 118mm;
    width: auto;
    height: auto;
    object-fit: contain;
  }}
  .cover-title {{
    font-family: 'Raleway', sans-serif;
    font-weight: 200;
    font-size: 29pt;
    letter-spacing: 0.03em;
    color: #2c343c;
    margin-top: 10mm;
    margin-bottom: 4mm;
    text-align: center;
    line-height: 1.15;
  }}
  .cover-subtitle {{
    font-size: 11.5pt;
    font-weight: 400;
    color: {TEXT_MUTED};
    text-align: center;
    max-width: 145mm;
    line-height: 1.45;
    margin-bottom: 10mm;
  }}
  .cover-artist-block {{
    text-align: center;
    padding-top: 6mm;
    border-top: 0.7pt dotted {RULE_DOTTED};
    min-width: 90mm;
  }}
  .cover-artist {{
    font-size: 12pt;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #1a2026;
    margin-bottom: 2mm;
  }}
  .cover-instruments {{
    font-size: 11pt;
    font-style: italic;
    font-weight: 400;
    color: #3b444d;
  }}

  /* PAGE 2: PROGRAMME */
  .prog-body {{
    justify-content: flex-start;
    padding-top: 2.5mm;
  }}
  .prog-header {{
    text-align: center;
    margin-bottom: 4.5mm;
  }}
  .prog-heading {{
    font-family: 'Raleway', sans-serif;
    font-weight: 300;
    font-size: 18pt;
    letter-spacing: 0.08em;
    color: #2f3740;
    margin-bottom: 2mm;
  }}
  .prog-title {{
    font-size: 11.5pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #1c2228;
    display: inline-block;
    border-bottom: 1.2pt solid #1c2228;
    padding-bottom: 0.5mm;
    margin-bottom: 1.8mm;
  }}
  .prog-subtitle {{
    font-size: 10.5pt;
    font-style: italic;
    color: #3b444d;
  }}
  .prog-table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 0.5mm;
  }}
  .prog-table td {{
    vertical-align: top;
  }}
  .sec-row td {{
    padding: 3.8mm 2mm 1.8mm 1mm;
    border-bottom: 0.8pt solid #8a98a6;
  }}
  .sec-row:first-child td {{
    padding-top: 1mm;
  }}
  .spacer-row td {{
    height: 2.4mm;
    border-bottom: 0.6pt solid #d8e0e7;
  }}
  .spacer-row:first-child td {{
    height: 0.5mm;
    border-bottom: none;
  }}
  .sec-label {{
    font-size: 10pt;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: #2c343c;
    border-bottom: 0.8pt solid #3c444d;
    padding-bottom: 0.3mm;
  }}
  .item-row td {{
    padding: 2.15mm 2.6mm;
    border-bottom: 0.65pt dotted {RULE_DOTTED};
    line-height: 1.32;
  }}
  .item-row.alt td {{
    background: {ROW_ALT};
  }}
  .col-piece {{
    width: 47%;
    font-size: 9.4pt;
    font-weight: 700;
    color: #1c2228;
    border-right: 0.5pt solid #dde3e9;
  }}
  .col-piece .bullet {{
    display: inline-block;
    width: 3.3mm;
    color: {ACCENT};
    font-weight: 700;
  }}
  .col-source {{
    width: 53%;
    font-size: 8.6pt;
    font-weight: 400;
    color: #2f3740;
  }}

  /* Dense table tuning for 17-22 piece solo programmes */
  .prog-table.dense .sec-row td {{ padding: 2.6mm 2mm 1.2mm 1mm; }}
  .prog-table.dense .item-row td {{ padding: 1.5mm 2.2mm; line-height: 1.24; }}
  .prog-table.dense .col-piece {{ font-size: 8.8pt; }}
  .prog-table.dense .col-source {{ font-size: 8.1pt; }}

  .prog-table.very-dense .sec-row td {{ padding: 2mm 2mm 1mm 1mm; }}
  .prog-table.very-dense .spacer-row td {{ height: 1.8mm; }}
  .prog-table.very-dense .item-row td {{ padding: 1.25mm 2.2mm; line-height: 1.2; }}
  .prog-table.very-dense .col-piece {{ font-size: 8.7pt; }}
  .prog-table.very-dense .col-source {{ font-size: 8.2pt; }}

  .instruments-note {{
    margin-top: auto;
    padding-top: 3.5mm;
    font-size: 8.3pt;
    color: {TEXT_MUTED};
    text-align: center;
    font-style: italic;
  }}

  /* PAGE 3: IN MERITO AL PROGRAMMA */
  .about-body {{
    padding-top: 9mm;
    padding-left: 1mm;
    padding-right: 1mm;
  }}
  .about-heading {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 13.5pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #182026;
    display: inline-block;
    border-bottom: 1.1pt solid #182026;
    padding-bottom: 0.7mm;
    margin-bottom: 6.5mm;
  }}
  .about-prose {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12pt;
    line-height: 1.55;
    color: #1f252b;
    text-align: justify;
    hyphens: auto;
  }}
  .about-prose p {{
    margin-bottom: 4.8mm;
  }}
  .about-prose.about-dense {{
    font-size: 10.75pt;
    line-height: 1.43;
  }}
  .about-prose.about-dense p {{
    margin-bottom: 3.2mm;
  }}
  .about-author {{
    margin-top: 4mm;
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 11pt;
    font-style: italic;
    color: {TEXT_MUTED};
    text-align: right;
  }}

  /* PAGE 4: BIOGRAPHY & CONTACT */
  .bio-body {{
    justify-content: space-between;
    padding-top: 5mm;
  }}
  .bio-top {{
    display: flex;
    flex-direction: column;
    align-items: center;
  }}
  .portrait-wrap {{
    width: 142mm;
    margin-bottom: 7mm;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.14);
  }}
  .portrait-wrap img {{
    display: block;
    width: 100%;
    height: auto;
  }}
  .bio-name-row {{
    width: 100%;
    margin-bottom: 4.5mm;
  }}
  .bio-name {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 14pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #182026;
    display: inline-block;
    border-bottom: 1.1pt solid #182026;
    padding-bottom: 0.5mm;
    margin-right: 4mm;
  }}
  .bio-role {{
    font-size: 10pt;
    font-style: italic;
    color: {ACCENT};
  }}
  .bio-text {{
    font-family: 'Raleway', sans-serif;
    font-size: 9.4pt;
    line-height: 1.54;
    color: #20262c;
    text-align: justify;
    hyphens: auto;
  }}
  .bio-text p {{
    margin-bottom: 3.4mm;
  }}
  .bio-text p:last-child {{
    margin-bottom: 0;
  }}
  .contact-block {{
    text-align: right;
    font-family: 'Raleway', sans-serif;
    font-size: 8.8pt;
    line-height: 1.55;
    color: #262e36;
    margin-top: 4mm;
    padding-top: 3mm;
    border-top: 0.6pt dotted {RULE_DOTTED};
  }}
  .contact-name {{
    font-style: italic;
    font-weight: 600;
    letter-spacing: 0.03em;
    color: #141a20;
  }}
</style>
</head>
<body>

<!-- PAGE 1: COVER -->
<section class="page">
  {header_html(1)}
  <div class="page-body cover-body">
    <div class="artwork-frame">
      <img src="{cover_b64}" alt="{lp['title']}">
    </div>
    <h1 class="cover-title">{lp["title"]}</h1>
    <div class="cover-subtitle">{lp["subtitle"]}</div>
    <div class="cover-artist-block">
      <div class="cover-artist">Pedro Alcàcer Doria</div>
      <div class="cover-instruments">{lp["instruments"]}</div>
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 2: PROGRAMME -->
<section class="page">
  {header_html(2)}
  <div class="page-body prog-body">
    <div class="prog-header">
      <div class="prog-heading">{ui["prog_heading"]}</div>
      <div><span class="prog-title">{lp["title"]}</span></div>
      <div class="prog-subtitle">{lp["instruments"]}</div>
    </div>
    <table class="{table_cls}">
      {prog_table_html}
    </table>
    {instruments_note}
  </div>
  {footer_html()}
</section>

<!-- PAGE 3: IN MERITO AL PROGRAMMA -->
<section class="page">
  {header_html(3)}
  <div class="page-body about-body">
    <div><h2 class="about-heading">{ui["about_heading"]}</h2></div>
    <div class="about-prose {about_dense_cls}">
      {about_paras}
    </div>
    {about_credit}
  </div>
  {footer_html()}
</section>

<!-- PAGE 4: BIOGRAPHY -->
<section class="page">
  {header_html(4)}
  <div class="page-body bio-body">
    <div class="bio-top">
      <div class="portrait-wrap">
        <img src="{portrait_b64}" alt="Pedro Alcàcer Doria">
      </div>
      <div class="bio-name-row">
        <span class="bio-name">PEDRO ALCÀCER DORIA</span>
        <span class="bio-role">{lp["instruments"]}</span>
      </div>
      <div class="bio-text">
        {bio_paras}
      </div>
    </div>
    <div class="contact-block">
      <span class="contact-name">PEDRO ALCÀCER DORIA</span><br>
      {ui["contact_city"]}<br>
      www.pedroalcacer.com &nbsp;|&nbsp; E-mail: palcacer@gmail.com
    </div>
  </div>
  {footer_html()}
</section>

</body>
</html>
"""
