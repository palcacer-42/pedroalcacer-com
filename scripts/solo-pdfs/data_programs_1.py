"""
Solo programme definitions (Part 1 of 2):
  1. bologna-liutistica   (from Proposte Italiano/solo/Programa Bologna liutistica.pdf)
  2. danzig-manuskript    (from static/programs/originals/danzig-manuskript.pdf)
  3. dos-peninsulas       (from Propuestas pdf/solo/Sul sitio/Due peninsole It Lt-Cht.pdf)
"""


def _bologna_sections(liuto: str, tiorba: str, ven: str, rom: str, bol: str) -> list:
    return [
        {
            "title": liuto,
            "items": [
                ("Fantasia", f"Francesco Canova da Milano — Intavolatura di Lauto ({ven}, 1546)"),
                ("Ballo alemano", f"Giovanni Antonio Terzi — Libro di intavolatura di Liuto ({ven}, 1599)"),
                ("Toccata de l’autore", f"Giovanni Antonio Terzi — Libro di intavolatura di Liuto ({ven}, 1599)"),
                ("In te Domine speravi à 6 (Claudio Correggio)", f"Giovanni Antonio Terzi — Libro di intavolatura di Liuto ({ven}, 1599)"),
                ("Passamezo per duro", f"Giovanni Antonio Terzi — Libro di intavolatura di Liuto ({ven}, 1599)"),
            ],
        },
        {
            "title": tiorba,
            "items": [
                ("Toccata in sol minore", f"Alessandro Piccinini — Intavolatura di liuto, et di chitarrone ({bol}, 1623)"),
                ("Partite sopra quest’aria francese detta l’Alemana", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Toccata, corrente e gagliarda in sol maggiore", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Partite sopra la fola aria romanesca", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Arpeggiata", f"Giovanni Girolamo Kapsberger ({rom}, 1616)"),
                ("Toccata prima", f"Giovanni Girolamo Kapsberger ({rom}, 1616)"),
                ("Kapsberger", f"Giovanni Girolamo Kapsberger ({rom}, 1616)"),
                ("Passamezzo", f"Giovanni Girolamo Kapsberger ({rom}, 1616)"),
                ("Canario", f"Giovanni Girolamo Kapsberger ({rom}, 1616)"),
            ],
        },
    ]


def _danzig_sections(anon: str) -> list:
    return [
        {
            "title": "",
            "items": [
                ("Preludium", f"{anon} / Nani di Milano"),
                ("Courante", "Robert Ballard"),
                ("Bolouina", "Vincenzo Bernia"),
                ("Sarabanda", "Alessandro Piccinini"),
                ("Ballet", anon),
                ("Volte", anon),
                ("Bergamasco", anon),
            ],
        },
        {
            "title": "",
            "items": [
                ("Courante", "Robert Ballard"),
                ("Courante", "René Saman"),
                ("Courante", "Jean Perrichon"),
                ("Courante", "Gautier"),
                ("Galliard", anon),
            ],
        },
        {
            "title": "",
            "items": [
                ("Fantasia", anon),
                ("Balletto de Florenza", anon),
                ("Courante del balletto", anon),
                ("A lieta vita", "Giovanni Giacomo Gastoldi"),
            ],
        },
        {
            "title": "",
            "items": [
                ("Fortune my Foe", "John Dowland"),
                ("Courante of the Prince of England", "Robert Johnson"),
                ("Passamezzo & Galliard in countertenor", "Emmanuel Adrianssen"),
            ],
        },
        {
            "title": "",
            "items": [
                ("Fantasia", anon),
                ("Mal sims", anon),
                ("Courante", anon),
                ("Duola", anon),
            ],
        },
    ]


def _dos_peninsulas_sections(
    lute_sec: str, guit_sec: str, ven: str, sev: str, rom: str, bol: str, zar: str, found_mx: str
) -> list:
    return [
        {
            "title": lute_sec,
            "items": [
                ("5 Fantasie", f"Francesco Canova da Milano ({ven}, 1546)"),
                ("Fantasía · Pavana de Alexandre · Romanesca", f"Alonso de Mudarra ({sev}, 1546)"),
                ("Toccata", f"Giovanni Girolamo Kapsberger ({rom}, 1616)"),
                ("Passacaglia · Aria di sarabanda", f"Alessandro Piccinini ({bol}, 1623)"),
            ],
        },
        {
            "title": guit_sec,
            "items": [
                ("Suite en La menor (Preludio, Allemanda, Zarabanda, Giga, Burlesca)", f"Santiago de Murcia — Passacalles y obras ({found_mx})"),
                ("Pasacalle sobre la D", f"Gaspar Sanz — Instrucción de música sobre la guitarra ({zar}, 1674)"),
                ("Tarantella", f"Santiago de Murcia — Códice Saldívar ({found_mx})"),
                ("Fandango", f"Santiago de Murcia — Códice Saldívar ({found_mx})"),
                ("Canario", f"Gaspar Sanz ({zar}, 1674)"),
            ],
        },
    ]


PROGRAMS_PART_1 = [
    {
        "slug": "bologna-liutistica",
        "asset": "bologna-liutistica.jpg",
        "web_image": "/images/programs/bolognaliutistica.avif",
        "weight": 1,
        "langs": {
            "it": {
                "title": "La Bologna liutistica",
                "subtitle": "La nascita di un linguaggio strumentale nella Bologna del Cinque e Seicento — Musiche nella collezione della Biblioteca Internazionale della Musica di Bologna",
                "description": "Liuto rinascimentale e tiorba — Musiche del Cinque e Seicento nella collezione della Biblioteca della Musica di Bologna",
                "instruments": "Liuto rinascimentale e Tiorba",
                "footer": "La Bologna liutistica - Pedro Alcàcer",
                "sections": _bologna_sections("LIUTO RINASCIMENTALE", "TIORBA", "Venezia", "Roma", "Bologna"),
                "about_paragraphs": [
                    "La Bologna liutistica esplora la nascita e la maturazione di un linguaggio strumentale autonomo tra il Cinquecento e il Seicento, attingendo alle edizioni conservate presso il Museo Internazionale e Biblioteca della Musica di Bologna — uno dei patrimoni bibliografici più ricchi al mondo per la musica antica.",
                    "Nella prima parte, il liuto rinascimentale traccia il percorso dalla perfezione contrappuntistica di Francesco Canova da Milano — il «Divino» — fino all’esuberanza virtuosistica e alle intavolature polifoniche di Giovanni Antonio Terzi, che fonde danze, toccate e trascrizioni vocali come l’In te Domine speravi a sei voci di Claudio Merulo (Correggio).",
                    "La seconda parte è dedicata alla tiorba, strumento simbolo della nuova estetica seicentesca. Accanto alle arditezze armoniche e ritmiche di Giovanni Girolamo Kapsberger — dall’Arpeggiata alla Toccata prima, fino al brillante Canario — risplende l’opera del bolognese Alessandro Piccinini (1623), protagonista della vita musicale cittadina e innovatore della scrittura per chitarrone, tra toccate, danze e grandi cicli di variazioni sull’Alemana e sulla Romanesca.",
                ],
            },
            "en": {
                "title": "La Bologna liutistica",
                "subtitle": "The birth of an instrumental language in 16th- and 17th-century Bologna — Music from the collection of the International Museum and Library of Music of Bologna",
                "description": "Renaissance lute and theorbo — 16th- and 17th-century music from the Bologna Music Library collection",
                "instruments": "Renaissance Lute and Theorbo",
                "footer": "La Bologna liutistica - Pedro Alcàcer",
                "sections": _bologna_sections("RENAISSANCE LUTE", "THEORBO", "Venice", "Rome", "Bologna"),
                "about_paragraphs": [
                    "La Bologna liutistica explores the birth and flowering of an independent instrumental language across the 16th and 17th centuries, drawing directly on editions preserved in the International Museum and Library of Music of Bologna — one of the world’s richest historical collections of early music.",
                    "In the first part, the Renaissance lute traces the arc from the contrapuntal mastery of Francesco Canova da Milano — «Il Divino» — to the dazzling virtuosity and polyphonic intabulations of Giovanni Antonio Terzi, who weaves together dances, toccatas, and vocal transcriptions such as Claudio Merulo’s six-voice In te Domine speravi.",
                    "The second part is devoted to the theorbo, the emblem of the new 17th-century aesthetic. Alongside the harmonic boldness and rhythmic energy of Giovanni Girolamo Kapsberger — from the Arpeggiata and Toccata prima to the sparkling Canario — stands the work of Bolognese master Alessandro Piccinini (1623), a central figure of the city’s musical life and pioneer of chitarrone writing, moving between toccatas, dances, and expansive variation sets on the Alemana and Romanesca.",
                ],
            },
            "es": {
                "title": "La Bologna liutistica",
                "subtitle": "El nacimiento de un lenguaje instrumental en la Bolonia de los siglos XVI y XVII — Músicas de la colección de la Biblioteca Internacional de la Música de Bolonia",
                "description": "Laúd renacentista y tiorba — Músicas de los siglos XVI y XVII en la colección de la Biblioteca de la Música de Bolonia",
                "instruments": "Laúd renacentista y Tiorba",
                "footer": "La Bologna liutistica - Pedro Alcàcer",
                "sections": _bologna_sections("LAÚD RENACENTISTA", "TIORBA", "Venecia", "Roma", "Bolonia"),
                "about_paragraphs": [
                    "La Bologna liutistica explora el nacimiento y la maduración de un lenguaje instrumental autónomo entre los siglos XVI y XVII, a partir de ediciones conservadas en el Museo Internacional y Biblioteca de la Música de Bolonia, uno de los acervos bibliográficos más ricos del mundo para la música antigua.",
                    "En la primera parte, el laúd renacentista traza el recorrido desde la perfección contrapuntística de Francesco Canova da Milano — «El Divino» — hasta el virtuosismo y las intabulaciones polifónicas de Giovanni Antonio Terzi, quien entrelaza danzas, tocatas y transcripciones vocales como el In te Domine speravi a seis voces de Claudio Merulo (Correggio).",
                    "La segunda parte está dedicada a la tiorba, instrumento emblemático de la nueva estética del siglo XVII. Junto a la audacia armónica y rítmica de Giovanni Girolamo Kapsberger — desde la Arpeggiata y la Toccata prima hasta el brillante Canario — resplandece la obra del boloñés Alessandro Piccinini (1623), figura esencial de la vida musical de la ciudad e innovador de la escritura para chitarrone, entre tocatas, danzas y grandes ciclos de variaciones sobre la Alemana y la Romanesca.",
                ],
            },
            "fr": {
                "title": "La Bologna liutistica",
                "subtitle": "La naissance d’un langage instrumental dans la Bologne des XVIe et XVIIe siècles — Musiques de la collection de la Bibliothèque Internationale de la Musique de Bologne",
                "description": "Luth Renaissance et théorbe — Musiques des XVIe et XVIIe siècles de la Bibliothèque de la Musique de Bologne",
                "instruments": "Luth Renaissance et Théorbe",
                "footer": "La Bologna liutistica - Pedro Alcàcer",
                "sections": _bologna_sections("LUTH RENAISSANCE", "THÉORBE", "Venise", "Rome", "Bologne"),
                "about_paragraphs": [
                    "La Bologna liutistica explore la naissance et l’épanouissement d’un langage instrumental autonome entre les XVIe et XVIIe siècles, à partir des éditions conservées au Musée International et Bibliothèque de la Musique de Bologne, l’un des fonds anciens les plus riches au monde.",
                    "Dans la première partie, le luth Renaissance retrace le chemin qui mène de la perfection contrapuntique de Francesco Canova da Milano — « Il Divino » — à la virtuosité et aux intabulations polyphoniques de Giovanni Antonio Terzi, mêlant danses, toccatas et transcriptions vocales comme l’In te Domine speravi à six voix de Claudio Merulo (Correggio).",
                    "La seconde partie est consacrée au théorbe, instrument emblématique de la nouvelle esthétique du XVIIe siècle. Aux côtés des audaces harmoniques et rythmiques de Giovanni Girolamo Kapsberger — de l’Arpeggiata et de la Toccata prima jusqu’au brillant Canario — rayonne l’œuvre du Bolonais Alessandro Piccinini (1623), figure majeure de la vie musicale de la ville et pionnier de l’écriture pour chitarrone, entre toccatas, danses et grands cycles de variations sur l’Alemana et la Romanesca.",
                ],
            },
            "ca": {
                "title": "La Bologna liutistica",
                "subtitle": "El naixement d’un llenguatge instrumental a la Bolonya dels segles XVI i XVII — Músiques de la col·lecció de la Biblioteca Internacional de la Música de Bolonya",
                "description": "Llaüt renaixentista i tiorba — Músiques dels segles XVI i XVII de la Biblioteca de la Música de Bolonya",
                "instruments": "Llaüt renaixentista i Tiorba",
                "footer": "La Bologna liutistica - Pedro Alcàcer",
                "sections": _bologna_sections("LLAÜT RENAIXENTISTA", "TIORBA", "Venècia", "Roma", "Bolonya"),
                "about_paragraphs": [
                    "La Bologna liutistica explora el naixement i la maduració d’un llenguatge instrumental autònom entre els segles XVI i XVII, a partir d’edicions conservades al Museu Internacional i Biblioteca de la Música de Bolonya, un dels fons patrimonials més rics del món per a la música antiga.",
                    "A la primera part, el llaüt renaixentista traça el recorregut des de la perfecció contrapuntística de Francesco Canova da Milano — «El Diví» — fins al virtuosisme i les intabulacions polifòniques de Giovanni Antonio Terzi, que combina danses, tocates i transcripcions vocals com l’In te Domine speravi a sis veus de Claudio Merulo (Correggio).",
                    "La segona part està dedicada a la tiorba, instrument emblemàtic de la nova estètica del segle XVII. Al costat de l’audàcia harmònica i rítmica de Giovanni Girolamo Kapsberger — des de l’Arpeggiata i la Toccata prima fins al brillant Canario — brilla l’obra del bolonyès Alessandro Piccinini (1623), protagonista de la vida musical de la ciutat i innovador de l’escriptura per a chitarrone, entre tocates, danses i grans cicles de variacions sobre l’Alemana i la Romanesca.",
                ],
            },
            "de": {
                "title": "La Bologna liutistica",
                "subtitle": "Die Geburt einer Instrumentalsprache im Bologna des 16. und 17. Jahrhunderts — Musik aus der Sammlung der Internationalen Musikbibliothek Bologna",
                "description": "Renaissancelaute und Theorbe — Musik des 16. und 17. Jahrhunderts aus der Sammlung der Musikbibliothek Bologna",
                "instruments": "Renaissancelaute und Theorbe",
                "footer": "La Bologna liutistica - Pedro Alcàcer",
                "sections": _bologna_sections("RENAISSANCELAUTE", "THEORBE", "Venedig", "Rom", "Bologna"),
                "about_paragraphs": [
                    "La Bologna liutistica erkundet die Entstehung und Entfaltung einer eigenständigen Instrumentalsprache im 16. und 17. Jahrhundert anhand von Drucken aus dem Museo Internazionale e Biblioteca della Musica in Bologna — einer der weltweit bedeutendsten Sammlungen für Alte Musik.",
                    "Im ersten Teil zeichnet die Renaissancelaute den Weg von der kontrapunktischen Vollkommenheit Francesco Canova da Milanos — „Il Divino“ — bis zur Virtuosität und den polyphonen Intavolierungen Giovanni Antonio Terzis nach, der Tänze, Toccaten und Vokalbearbeitungen wie Claudio Merulos sechsstimmiges In te Domine speravi miteinander verbindet.",
                    "Der zweite Teil ist der Theorbe gewidmet, dem Sinnbild der neuen Ästhetik des 17. Jahrhunderts. Neben der harmonischen Kühnheit und rhythmischen Kraft Giovanni Girolamo Kapsbergers — von der Arpeggiata und der Toccata prima bis zum funkelnden Canario — steht das Werk des Bologneser Meisters Alessandro Piccinini (1623), einer Schlüsselfigur des städtischen Musiklebens und Wegbereiters der Chitarrone-Literatur, zwischen Toccaten, Tänzen und großen Variationszyklen über die Alemana und Romanesca.",
                ],
            },
        },
    },
    {
        "slug": "danzig-manuskript",
        "asset": "danzig-manuskript.jpg",
        "web_image": "/images/programs/danzig-manuskript.png",
        "weight": 2,
        "langs": {
            "it": {
                "title": "Il Manoscritto di Danzica",
                "subtitle": "Un’eco europea del Rinascimento — Musiche dalla Staatsbibliothek di Berlino",
                "description": "Un’eco europea del Rinascimento — Liuto rinascimentale",
                "instruments": "Liuto rinascimentale",
                "footer": "Il Manoscritto di Danzica - Pedro Alcàcer",
                "sections": _danzig_sections("Anonimo"),
                "about_paragraphs": [
                    "Il programma è composto da brani tratti dal Manoscritto di Danzica, una preziosa fonte conservata presso la Staatsbibliothek di Berlino. L’ignoto compilatore trascrisse musiche provenienti dal repertorio polacco, francese, inglese, tedesco, olandese, italiano, ungherese e spagnolo, dando vita a un programma vario, colorato e di straordinaria bellezza.",
                    "Il Manoscritto di Danzica rappresenta una testimonianza fondamentale della musica rinascimentale e raccoglie una straordinaria ricchezza di brani per liuto. L’autore sconosciuto ha compiuto un lavoro ammirevole trascrivendo opere di diversi paesi ed epoche, offrendoci un vivido ritratto della varietà, della bellezza e del mondo sonoro del Rinascimento europeo.",
                    "Tutti i brani di questo programma sono scritti per il liuto e ne mettono in luce la grande versatilità. Nel Rinascimento il liuto era uno strumento amatissimo, scelto da innumerevoli compositori per le loro opere; i pezzi presentati si distinguono per il loro carattere estremamente vario e illustrano la pluralità di stili e tecniche dell’epoca.",
                    "L’auspicio è che possiate apprezzare questo percorso e che esso vi offra uno sguardo sul mondo ricco e multiforme della musica rinascimentale, attraverso una selezione pensata tanto per gli appassionati conoscitori quanto per chi si avvicina per la prima volta a questo repertorio.",
                ],
            },
            "en": {
                "title": "The Danzig Manuscript",
                "subtitle": "A European echo of the Renaissance — Music from the Berlin State Library",
                "description": "A European echo of the Renaissance — Renaissance lute",
                "instruments": "Renaissance Lute",
                "footer": "The Danzig Manuscript - Pedro Alcàcer",
                "sections": _danzig_sections("Anonymous"),
                "about_paragraphs": [
                    "This programme consists of pieces from the Danzig Manuscript, a remarkable source preserved in the Berlin State Library (Staatsbibliothek zu Berlin). Its unknown compiler transcribed music from the Polish, French, English, German, Dutch, Italian, Hungarian, and Spanish repertoires, creating a rich, colourful, and wonderfully varied musical tapestry.",
                    "The Danzig Manuscript is an important source for Renaissance music and contains a wealth of works for the lute. The anonymous compiler accomplished an impressive feat by gathering pieces from many different countries and eras, revealing the diversity and beauty of Renaissance music and offering us a vivid glimpse into the musical world of that time.",
                    "All the works in this programme are written for the lute and showcase the extraordinary versatility of the instrument. During the Renaissance, the lute was a deeply cherished instrument chosen by countless composers; the pieces presented here differ greatly in character and display the wide range of styles and techniques cultivated in Renaissance music.",
                    "It is our hope that you enjoy this programme and that it offers you insight into the rich and multifaceted world of Renaissance music, through a selection curated to appeal both to connoisseurs and to newcomers discovering this repertoire for the first time.",
                ],
            },
            "es": {
                "title": "El Manuscrito de Danzig",
                "subtitle": "Un eco europeo del Renacimiento — Músicas de la Biblioteca Estatal de Berlín",
                "description": "Un eco europeo del Renacimiento — Laúd renacentista",
                "instruments": "Laúd renacentista",
                "footer": "El Manuscrito de Danzig - Pedro Alcàcer",
                "sections": _danzig_sections("Anónimo"),
                "about_paragraphs": [
                    "El programa se compone de piezas procedentes del Manuscrito de Danzig, una valiosa fuente conservada en la Biblioteca Estatal de Berlín (Staatsbibliothek zu Berlin). Su autor desconocido transcribió obras de los repertorios polaco, francés, inglés, alemán, neerlandés, italiano, húngaro y español, creando un programa diverso, colorido y de gran belleza.",
                    "El Manuscrito de Danzig es una fuente esencial para la música del Renacimiento y reúne una gran abundancia de piezas para laúd. El compilador anónimo realizó una labor admirable al transcribir obras de distintos países y épocas, mostrando la variedad y la belleza de la música renacentista y abriéndonos una ventana al universo musical de su tiempo.",
                    "Todas las piezas de este programa están escritas para laúd y ponen de relieve la enorme versatilidad de este instrumento. Durante el Renacimiento, el laúd fue un instrumento sumamente apreciado, elegido por numerosos compositores para sus obras; las piezas reunidas aquí son muy diversas entre sí y muestran los múltiples estilos y técnicas de la música renacentista.",
                    "Esperamos que disfruten de este programa y que les brinde una mirada al rico y variado mundo de la música del Renacimiento, a través de una selección concebida tanto para conocedores como para quienes se acercan por primera vez a este repertorio.",
                ],
            },
            "fr": {
                "title": "Le Manuscrit de Danzig",
                "subtitle": "Un écho européen de la Renaissance — Musiques de la Bibliothèque d’État de Berlin",
                "description": "Un écho européen de la Renaissance — Luth Renaissance",
                "instruments": "Luth Renaissance",
                "footer": "Le Manuscrit de Danzig - Pedro Alcàcer",
                "sections": _danzig_sections("Anonyme"),
                "about_paragraphs": [
                    "Ce programme se compose de pièces issues du Manuscrit de Danzig, une précieuse source conservée à la Bibliothèque d’État de Berlin (Staatsbibliothek zu Berlin). Son compilateur inconnu a transcrit des œuvres des répertoires polonais, français, anglais, allemand, néerlandais, italien, hongrois et espagnol, offrant un programme d’une richesse, d’une couleur et d’une beauté remarquables.",
                    "Le Manuscrit de Danzig constitue une source majeure pour la musique de la Renaissance et renferme une abondance d’œuvres pour le luth. L’auteur anonyme a accompli un travail impressionnant en rassemblant des pièces issues de pays et d’époques variés, témoignant de la diversité et de la splendeur de la musique de la Renaissance et nous donnant un aperçu vivant du monde musical de son temps.",
                    "Toutes les pièces de ce programme sont écrites pour le luth et mettent en lumière la grande polyvalence de cet instrument. À la Renaissance, le luth était un instrument très prisé, choisi par d’innombrables compositeurs ; les œuvres présentées ici se distinguent par leur grande variété et illustrent la richesse des styles et des techniques de la musique renaissante.",
                    "Nous espérons que vous apprécierez ce programme et qu’il vous ouvrira les portes du monde riche et foisonnant de la musique de la Renaissance, à travers une sélection pensée aussi bien pour les connaisseurs que pour ceux qui découvrent ce répertoire.",
                ],
            },
            "ca": {
                "title": "El Manuscrit de Danzig",
                "subtitle": "Un ressò europeu del Renaixement — Músiques de la Biblioteca Estatal de Berlín",
                "description": "Un ressò europeu del Renaixement — Llaüt renaixentista",
                "instruments": "Llaüt renaixentista",
                "footer": "El Manuscrit de Danzig - Pedro Alcàcer",
                "sections": _danzig_sections("Anònim"),
                "about_paragraphs": [
                    "El programa consta de peces procedents del Manuscrit de Danzig, una font valuosa conservada a la Biblioteca Estatal de Berlín (Staatsbibliothek zu Berlin). El seu compilador desconegut va transcriure obres dels repertoris polonès, francès, anglès, alemany, neerlandès, italià, hongarès i espanyol, creant un programa divers, acolorit i d’una gran bellesa.",
                    "El Manuscrit de Danzig és una font fonamental per a la música del Renaixement i aplega una gran riquesa de peces per a llaüt. L’autor anònim va fer una tasca admirable transcrivint obres de diferents països i èpoques, mostrant la diversitat i la bellesa de la música renaixentista i oferint-nos una mirada viva al món musical d’aquell temps.",
                    "Totes les peces d’aquest programa són escrites per a llaüt i posen en relleu la gran versatilitat d’aquest instrument. Al Renaixement, el llaüt era un instrument molt estimat i triat per nombrosos compositors; les peces seleccionades són molt diverses entre si i reflecteixen els diferents estils i tècniques de la música renaixentista.",
                    "Esperem que gaudiu d’aquest programa i que us ofereixi una finestra al món ric i variat de la música del Renaixement, amb una selecció pensada tant per a coneixedors com per a qui descobreix aquest repertori per primera vegada.",
                ],
            },
            "de": {
                "title": "Danzig Manuskript",
                "subtitle": "Ein europäisches Echo der Renaissance — Musik aus der Staatsbibliothek zu Berlin",
                "description": "Ein europäisches Echo der Renaissance — Renaissancelaute",
                "instruments": "Renaissancelaute",
                "footer": "Danzig Manuskript - Pedro Alcàcer",
                "sections": _danzig_sections("Anonym"),
                "about_paragraphs": [
                    "Das Programm besteht aus Stücken aus dem Danzig Manuskript, einer Quelle, die sich in der Staatsbibliothek zu Berlin befindet. Der unbekannte Autor hat Stücke aus dem polnischen, französischen, englischen, deutschen, niederländischen, italienischen, ungarischen und spanischen Repertoire transkribiert, was ein vielfältiges, buntes und wunderschönes Programm schafft.",
                    "Das Danzig Manuskript ist eine wichtige Quelle für Renaissancemusik und enthält eine Fülle von Stücken für die Laute. Der unbekannte Autor hat eine beeindruckende Arbeit geleistet, indem er Stücke aus verschiedenen Ländern und Epochen transkribiert hat. Dies zeigt die Vielfalt und Schönheit der Renaissancemusik und gibt uns einen Einblick in die musikalische Welt dieser Zeit.",
                    "Die Stücke in diesem Programm sind alle für die Laute geschrieben und zeigen die Vielseitigkeit dieses Instruments. Die Laute war in der Renaissancezeit ein sehr beliebtes Instrument und wurde von vielen Komponisten für ihre Werke verwendet. Die Stücke in diesem Programm sind alle sehr unterschiedlich und zeigen die verschiedenen Stile und Techniken, die in der Renaissancemusik verwendet wurden.",
                    "Ich hoffe, dass Sie dieses Programm genießen werden und dass es Ihnen einen Einblick in die reiche und vielfältige Welt der Renaissancemusik gibt. Wir haben uns bemüht, eine Auswahl an Stücken zu präsentieren, die sowohl für Kenner als auch für Neulinge auf dem Gebiet der Renaissancemusik interessant sind.",
                ],
            },
        },
    },
    {
        "slug": "dos-peninsulas",
        "asset": "dos-peninsulas.jpg",
        "web_image": "/images/programs/dospeninsulas.avif",
        "weight": 3,
        "langs": {
            "it": {
                "title": "Due penisole",
                "subtitle": "Due penisole in tre secoli per due strumenti — Recital di Liuto rinascimentale e Chitarra barocca",
                "description": "Due penisole in tre secoli — Liuto rinascimentale e chitarra barocca",
                "instruments": "Liuto rinascimentale e Chitarra barocca",
                "footer": "Due penisole - Pedro Alcàcer",
                "sections": _dos_peninsulas_sections(
                    "LIUTO A 8 ORDINI", "CHITARRA BAROCCA A 5 ORDINI",
                    "Venezia", "Siviglia", "Roma", "Bologna", "Saragozza", "ca. 1730, Guanajuato, Messico"
                ),
                "about_paragraphs": [
                    "Due penisole in tre secoli per due strumenti mette in dialogo l’Italia e la Spagna lungo quasi duecento anni di musica per strumenti a pizzico, dal pieno Rinascimento fino al tardo Barocco ispano-americano.",
                    "Il liuto rinascimentale a otto ordini apre il viaggio con le cinque Fantasie di Francesco Canova da Milano (Venezia, 1546) e l’eloquenza iberica di Alonso de Mudarra (Siviglia, 1546), per poi attraversare il primo Seicento italiano attraverso la Toccata di Giovanni Girolamo Kapsberger (Roma, 1616) e le raffinate danze di Alessandro Piccinini (Bologna, 1623).",
                    "Nella seconda parte entra in scena la chitarra barocca a cinque ordini, protagonista del vibrante passaggio fra Spagna e Nuovo Mondo: dalla celebre Instrucción di Gaspar Sanz (Saragozza, 1674) alle pagine di Santiago de Murcia contenute nei manoscritti ritrovati a Guanajuato, in Messico — tra cui la Suite in la minore, la Tarantella e il travolgente Fandango.",
                ],
            },
            "en": {
                "title": "Dos peninsulas",
                "subtitle": "Two peninsulas across three centuries for two instruments — Recital for Renaissance Lute and Baroque Guitar",
                "description": "Two peninsulas across three centuries — Renaissance lute and Baroque guitar",
                "instruments": "Renaissance Lute and Baroque Guitar",
                "footer": "Dos peninsulas - Pedro Alcàcer",
                "sections": _dos_peninsulas_sections(
                    "8-COURSE RENAISSANCE LUTE", "5-COURSE BAROQUE GUITAR",
                    "Venice", "Seville", "Rome", "Bologna", "Zaragoza", "ca. 1730, Guanajuato, Mexico"
                ),
                "about_paragraphs": [
                    "Two Peninsulas across Three Centuries for Two Instruments places Italy and Spain in vivid dialogue across nearly two hundred years of plucked-string music, from the High Renaissance to the late Hispanic-American Baroque.",
                    "The eight-course Renaissance lute opens the journey with five Fantasias by Francesco Canova da Milano (Venice, 1546) and the Iberian eloquence of Alonso de Mudarra (Seville, 1546), before moving into early 17th-century Italy through Giovanni Girolamo Kapsberger’s Toccata (Rome, 1616) and the refined dances of Alessandro Piccinini (Bologna, 1623).",
                    "The second half welcomes the five-course Baroque guitar, capturing the vibrant exchange between Spain and the New World: from Gaspar Sanz’s landmark Instrucción (Zaragoza, 1674) to works by Santiago de Murcia preserved in manuscripts rediscovered in Guanajuato, Mexico — including the Suite in A minor, the Tarantella, and the exuberant Fandango.",
                ],
            },
            "es": {
                "title": "Dos penínsulas",
                "subtitle": "Dos penínsulas en tres siglos para dos instrumentos — Recital de Laúd renacentista y Guitarra barroca",
                "description": "Dos penínsulas en tres siglos — Laúd renacentista y guitarra barroca",
                "instruments": "Laúd renacentista y Guitarra barroca",
                "footer": "Dos penínsulas - Pedro Alcàcer",
                "sections": _dos_peninsulas_sections(
                    "LAÚD RENACENTISTA DE 8 ÓRDENES", "GUITARRA BARROCA DE 5 ÓRDENES",
                    "Venecia", "Sevilla", "Roma", "Bolonia", "Zaragoza", "ca. 1730, Guanajuato, México"
                ),
                "about_paragraphs": [
                    "Dos penínsulas en tres siglos para dos instrumentos pone en diálogo a Italia y España a lo largo de casi doscientos años de música para cuerda pulsada, desde el pleno Renacimiento hasta el Barroco tardío hispanoamericano.",
                    "El laúd renacentista de ocho órdenes abre el recorrido con cinco Fantasías de Francesco Canova da Milano (Venecia, 1546) y la elocuencia ibérica de Alonso de Mudarra (Sevilla, 1546), adentrándose luego en el primer Seicento italiano a través de la Toccata de Giovanni Girolamo Kapsberger (Roma, 1616) y las refinadas danzas de Alessandro Piccinini (Bolonia, 1623).",
                    "En la segunda parte toma protagonismo la guitarra barroca de cinco órdenes, testigo del vibrante intercambio entre España y el Nuevo Mundo: desde la célebre Instrucción de Gaspar Sanz (Zaragoza, 1674) hasta las páginas de Santiago de Murcia conservadas en los manuscritos hallados en Guanajuato, México, entre ellas la Suite en la menor, la Tarantella y el apasionado Fandango.",
                ],
            },
            "fr": {
                "title": "Deux péninsules",
                "subtitle": "Deux péninsules en trois siècles pour deux instruments — Récital de Luth Renaissance et Guitare baroque",
                "description": "Deux péninsules en trois siècles — Luth Renaissance et guitare baroque",
                "instruments": "Luth Renaissance et Guitare baroque",
                "footer": "Deux péninsules - Pedro Alcàcer",
                "sections": _dos_peninsulas_sections(
                    "LUTH RENAISSANCE À 8 CHŒURS", "GUITARE BAROQUE À 5 CHŒURS",
                    "Venise", "Séville", "Rome", "Bologne", "Saragosse", "v. 1730, Guanajuato, Mexique"
                ),
                "about_paragraphs": [
                    "Deux péninsules en trois siècles pour deux instruments met l’Italie et l’Espagne en dialogue à travers près de deux cents ans de musique pour cordes pincées, de la Haute Renaissance jusqu’au Baroque tardif hispano-américain.",
                    "Le luth Renaissance à huit chœurs ouvre le voyage avec cinq Fantaisies de Francesco Canova da Milano (Venise, 1546) et l’éloquence ibérique d’Alonso de Mudarra (Séville, 1546), avant de traverser le premier XVIIe siècle italien avec la Toccata de Giovanni Girolamo Kapsberger (Rome, 1616) et les danses raffinées d’Alessandro Piccinini (Bologne, 1623).",
                    "Dans la seconde partie entre en scène la guitare baroque à cinq chœurs, reflet du vibrant échange entre l’Espagne et le Nouveau Monde : de la célèbre Instrucción de Gaspar Sanz (Saragosse, 1674) aux pages de Santiago de Murcia conservées dans les manuscrits retrouvés à Guanajuato, au Mexique — dont la Suite en la mineur, la Tarantella et le fougueux Fandango.",
                ],
            },
            "ca": {
                "title": "Dues penínsules",
                "subtitle": "Dues penínsules en tres segles per a dos instruments — Recital de Llaüt renaixentista i Guitarra barroca",
                "description": "Dues penínsules en tres segles — Llaüt renaixentista i guitarra barroca",
                "instruments": "Llaüt renaixentista i Guitarra barroca",
                "footer": "Dues penínsules - Pedro Alcàcer",
                "sections": _dos_peninsulas_sections(
                    "LLAÜT RENAIXENTISTA DE 8 ORDRES", "GUITARRA BARROCA DE 5 ORDRES",
                    "Venècia", "Sevilla", "Roma", "Bolonya", "Saragossa", "ca. 1730, Guanajuato, Mèxic"
                ),
                "about_paragraphs": [
                    "Dues penínsules en tres segles per a dos instruments posa en diàleg Itàlia i Espanya al llarg de gairebé dos-cents anys de música per a corda polsada, des del ple Renaixement fins al Barroc tardà hispanoamericà.",
                    "El llaüt renaixentista de vuit ordres obre el viatge amb cinc Fantasies de Francesco Canova da Milano (Venècia, 1546) i l’eloqüència ibèrica d’Alonso de Mudarra (Sevilla, 1546), per endinsar-se després en el primer segle XVII italià amb la Toccata de Giovanni Girolamo Kapsberger (Roma, 1616) i les refinades danses d’Alessandro Piccinini (Bolonya, 1623).",
                    "A la segona part pren el protagonisme la guitarra barroca de cinc ordres, testimoni del vibrant intercanvi entre Espanya i el Nou Món: des de la cèlebre Instrucción de Gaspar Sanz (Saragossa, 1674) fins a les pàgines de Santiago de Murcia conservades als manuscrits trobats a Guanajuato, Mèxic — entre les quals la Suite en la menor, la Tarantella i el vibrant Fandango.",
                ],
            },
            "de": {
                "title": "Zwei Halbinseln",
                "subtitle": "Zwei Halbinseln in drei Jahrhunderten für zwei Instrumente — Konzert für Renaissancelaute und Barockgitarre",
                "description": "Zwei Halbinseln in drei Jahrhunderten — Renaissancelaute und Barockgitarre",
                "instruments": "Renaissancelaute und Barockgitarre",
                "footer": "Zwei Halbinseln - Pedro Alcàcer",
                "sections": _dos_peninsulas_sections(
                    "8-CHÖRIGE RENAISSANCELAUTE", "5-CHÖRIGE BAROCKGITARRE",
                    "Venedig", "Sevilla", "Rom", "Bologna", "Saragossa", "um 1730, Guanajuato, Mexiko"
                ),
                "about_paragraphs": [
                    "Zwei Halbinseln in drei Jahrhunderten für zwei Instrumente bringt Italien und Spanien in einen lebendigen Dialog über fast zweihundert Jahre Zupfmusik — von der Hochrenaissance bis zum späten hispanoamerikanischen Barock.",
                    "Die achtchörige Renaissancelaute eröffnet die Reise mit fünf Fantasien von Francesco Canova da Milano (Venedig, 1546) und der iberischen Ausdruckskraft Alonso de Mudarras (Sevilla, 1546), bevor sie mit Giovanni Girolamo Kapsbergers Toccata (Rom, 1616) und den feinen Tänzen Alessandro Piccininis (Bologna, 1623) in das frühe italienische 17. Jahrhundert führt.",
                    "Im zweiten Teil tritt die fünfchörige Barockgitarre in den Mittelpunkt und spiegelt den lebhaften Austausch zwischen Spanien und der Neuen Welt wider: von Gaspar Sanz’ berühmter Instrucción (Saragossa, 1674) bis zu den Werken Santiago de Murcias aus den in Guanajuato (Mexiko) wiederentdeckten Handschriften — darunter die Suite in a-Moll, die Tarantella und der mitreißende Fandango.",
                ],
            },
        },
    },
]
