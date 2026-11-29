"""
Generate 'Caravelle della musica — El siglo de oro español (ensemble Voz Latina)'
programme PDFs in all 6 website languages (it, en, es, fr, ca, de).

Faithfully imitates and elevates the original 6-page A4 portrait PDF design:
  - White paper with steel-blue top/bottom rules and page numbering (1..6)
  - Page 1: Framed Narváez woodcut engraving, light title, subtitle, ensemble roster
  - Page 2: Two-section repertoire table (Poesia in musica / La Vergine e la Pachamama)
  - Page 3: 'In merito al programma' editorial notes
  - Page 4: Ensemble photo + Ensemble Voz Latina biography
  - Page 5: Biographies of Maximiliano Baños & Leonardo Moreno
  - Page 6: Biographies of Luciana Elizondo & Pedro Alcàcer Doria + ALAC contact block
"""

import asyncio
import base64
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
REPO_ROOT = ROOT.parent.parent
STATIC_PDF_DIR = REPO_ROOT / "static" / "programs" / "originals"

LANGUAGES = ["it", "en", "es", "fr", "ca", "de"]

ACCENT = "#2d7196"
TEXT = "#1f2429"
TEXT_MUTED = "#4a5560"
ROW_ALT = "#f4f6f8"
RULE_DOTTED = "#c4cdd5"


def img_b64(name: str) -> str:
    path = ASSETS / name
    data = path.read_bytes()
    ext = path.suffix.lstrip(".")
    if ext == "jpg":
        ext = "jpeg"
    return f"data:image/{ext};base64,{base64.b64encode(data).decode()}"


DATA = {
    "it": {
        "page_of": "{n} di 6",
        "footer": "Caravelle della musica - ensemble voz latina",
        "cover_title": "Caravelle della musica",
        "cover_subtitle": "El siglo de oro español",
        "cover_ensemble": "ensemble Voz Latina",
        "musicians": [
            ("Maximiliano Baños", "Canto e direzione"),
            ("Luciana Elizondo", "Viola da gamba e canto"),
            ("Leonardo Moreno", "Percussione e Voce"),
            ("Pedro Alcàcer", "Vihuela de mano e Chitarra barocca"),
        ],
        "prog_heading": "PROGRAMMA",
        "prog_title": "CARAVELLE DELLA MUSICA",
        "prog_subtitle": "El Siglo de Oro español",
        "sections": [
            {
                "title": "POESIA IN MUSICA",
                "items": [
                    ("Con que la lavare", "Cancionero de Upsala (Venezia, 1556) — Anonimo"),
                    ("Por la puente Juana", "Cancionero de Turín (S. XVI / XVII) — Anonimo"),
                    ("Ojos pues me desdeñais", "José Marín (1618 – Madrid, 1699)"),
                    ("Recercada octava", '("Tratado de Glosas" - Roma, 1553). Diego Ortiz (Toledo, 1510 – Napoli, 1570)'),
                    ('Folia “Yo soy la locura”', "Airs de cours mis en tablature de luth (Parigi, 1614) — Henry du Bailly (1590 – 1637)"),
                    ("Pavana I", "Luis de Milán (c. 1500 – c. 1561)"),
                    ("Ay amargas soledades", "Cancionero de Turín — Anon. — Poesia di Lope de Vega (Madrid, 1562 – 1635)"),
                    ("Si tus penas no pruebo", "Canciones y Villanescas espirituales (Venezia, 1589) — Francisco Guerrero (Siviglia, 1528 – 1599) — Poesia di Lope de Vega"),
                ],
            },
            {
                "title": "LA VERGINE E LA PACHAMAMA",
                "items": [
                    ("Hanacpachap", "Ritual Formulario e Institución de Curas (Cuzco, Perù 1631) — Juan Pérez Bocanegra"),
                    ("E la don, don", "Cancionero de Upsala — Anonimo"),
                    ('Diferencias sobre “Guardame las vacas”', "Los seys libros del Delfín (Valladolid, 1538) — Luys de Narváez (Granada, 1500 – 1555/1560)"),
                    ("Soberana Maria", "Mateo Romero (Lieja, c. 1575 – 1647)"),
                    ('“La Cancion del Emperador”', 'basata su “Mille regretz” di Josquin Deprez — Luys de Narváez — Los seys libros del Delfín'),
                    ("Cachuas al nacimiento", "Códice Martínez-Compañón (Trujillo, Perú 1782–1785) — Anonimo"),
                ],
            },
        ],
        "about_heading": "IN MERITO AL PROGRAMMA",
        "about_paragraphs": [
            "Il Siglo de Oro è il termine che designa un’epoca di grandezza economica e di prestigio politico della monarchia cattolica spagnola, che in realtà si estende per più di un secolo: situato generalmente tra la scoperta delle Americhe nel 1492 e la morte del grande scrittore spagnolo Calderón de la Barca, nel 1681.",
            "Figure come Cervantes, Quevedo, Lope de Vega, Calderón o la poetessa messicana Sor Juana Inés de la Cruz, sono alcuni dei grandi nomi della letteratura universale allo stesso modo che El Greco o Velázquez nella pittura. In musica, la tradizione popolare, la polifonia franco-fiamminga dei musicisti di Carlo V e l’influenza italiana, faranno sorgere uno stile proprio; i vari libri di vihuela, equivalente al liuto italiano, di Milán, Narváez o Valderrábano nel XVI secolo ne sono testimoni. Molte sono le raccolte di musica spagnola e i trattati pubblicati in Italia, come il Cancionero de Upsala a Venezia e il Cancionero de Turín (Canzoniere di Torino). Nei domini ispano-americani, la musica fiorisce alla fine del XVI secolo e incomincia a creare il suo proprio linguaggio, con i primi brani musicali scritti in lingua indigena e lo sviluppo del villancico che, per le sue caratteristiche popolari, diventa vettore dell’intreccio culturale.",
            "L’adozione del culto alla Vergine Maria, da parte dei popoli indigeni, può essere considerata, più che un atto d’imposizione e sottomissione, come la possibilità di continuare a mantenere il culto alla Pachamama (la Madre Terra), di fronte all’avanzata ineluttabile dei «conquistadores» spagnoli.",
            "Un esempio per tutti, Hanacpachap, il più antico brano polifonico pubblicato nel Nuovo Mondo, a Cuzco in Perù nel 1631. Questo inno mariano costituisce il più perfetto esempio dell’incontro e della fusione di due culture, da cui trae origine il mestizaje (incrocio) musicale americano. In esso, alberi, frutti, astri e stelle sono leggibili secondo due tracciati paralleli: da un lato simboli della Vergine “Stella Maris” e del frutto salvifico che porta, dall’altro elementi coerenti con l’antico culto della Pachamama, la Madre Terra.",
            "Il programma è articolato in due sezioni; la prima dedicata allo stretto rapporto tra poesia e musica di questo periodo e la seconda alla Vergine Maria, oggetto di culto che garantì l’incontro tra Vecchio e Nuovo Mondo.",
        ],
        "ensemble_lead": "L'ENSEMBLE VOZ LATINA",
        "ensemble_bio": (
            " nasce a Cremona nel 2011 per iniziativa dei musicisti argentini Maximiliano Baños, "
            "cantante, e Luciana Elizondo, violista da gamba. Il gruppo si propone lo studio e "
            "l'approfondimento del repertorio musicale del Sei e Settecento italiano e spagnolo e, "
            "in particolar modo, del Barocco latinoamericano, offrendo un contributo al recupero e "
            "alla valorizzazione del suo patrimonio musicale. I musicisti che compongono l'Ensemble "
            "provengono da diversi paesi dell'Europa e dell'America Latina, e hanno realizzato concerti "
            "in Italia, Francia, Slovenia e Argentina. L'Ensemble Voz Latina opera con il sostegno "
            "della Associazione Latinoamericana di Cremona, il cui impegno si fonda sulla diffusione "
            "della cultura, la storia e l'attualità latino-americana, lo sviluppo artistico e la "
            "cooperazione internazionale."
        ),
        "bio_max": [
            (
                "Maximiliano Baños",
                " - Nato in Argentina, inizia la sua formazione all’età di 10 anni studiando pianoforte "
                "e più tardi direzione corale. Nel 2006 entra nella Facoltà di Arte di Rosario (Argentina) "
                "dove intraprende la carriera di canto lirico come baritono. Nel 2010 si trasferisce in "
                "Europa e diventa membro permanente dell’Ensemble Elyma, diretto dal Mo. Gabriel Garrido, "
                "con cui realizza sino ad oggi una formazione continua in musica antica latinoamericana ed "
                "europea. Si perfeziona come controtenore presso il Conservatorio Nazionale di Musica e "
                "Danza di Lione, Francia con Marie Claude Vallin; nella Civica Scuola di Milano con "
                "Roberto Balconi; e al presente, con Rosa Dominguez (docente della Schola Cantorum Basiliensis)."
            ),
            (
                "",
                "Collabora come solista con diversi ensemble europei tra i quali: Elyma (Gabriel Garrido), "
                "Accademia Bizantina (Ottavio Dantone), Musica Temprana (Adrian Van Der Spoel), La Quimera "
                "(Eduardo Eguez), Biscantores (Luca Colombo), Costanzo Porta (Antonio Greco), Chiome d’oro "
                "(Pierre-Louis Rétat). Ha cantato in importanti festival di musica antica europei tali come: "
                "Festival d’Ambronay, Festival Bach di Lausanne, Festival di Saint-Denis, Festival d’Innsbruck, "
                "Tage Alter Musik Regensburg, Festival Monteverdi, Festival Potsdam Sanssouci, Festival La Folia "
                "ed altri ancora e ha realizzato concerti in tutta Europa. Nel 2010 realizza una tournée in "
                "Latinoamerica con l’Ensemble Elyma e nel 2014 presenta il disco registrato con Musica Temprana, "
                "«Misa Criolla and popular devotion in Early Music», in tournée in Olanda. Ha registrato con le "
                "etichette K617, Tactus, Cobra, per Radio France, per Culturebox e per il canale televisivo Arte."
            ),
            (
                "",
                "Ha lavorato come direttore di diversi gruppi corali, e attualmente dirige l’ensemble «Voz Latina» "
                "dell’Associazione Latinoamericana di Cremona, dedicato all'interpretazione e alla diffusione del "
                "repertorio latinoamericano, e «I Madrigalisti di Cremona», gruppo vocale per lo studio e "
                "l’interpretazione del repertorio rinascimentale europeo. Dal 2013 insegna nell’ambito del "
                "seminario «Rencontres Baroques de Montfrin», coordinato da Gabriel Garrido."
            ),
        ],
        "bio_leo": (
            "Leonardo Moreno",
            " - Cantante. Nasce a Neuquén, Argentina, nel 1984. Fin da bambino mostra un gran interesse per "
            "l'attività fisica e l'arte. Ciò lo porta a praticare, ad 11 anni, ginnastica artistica e pallamano "
            "e, contemporaneamente, a studiare canto e pianoforte nella scuola di musica di Neuquén. Di "
            "formazione eclettica oltre alla danza e allo sport, studia canto e musica con diversi maestri e fa "
            "parte di vari ensemble, come il Coro Costanzo Porta e il Coro Voz Latina di Cremona e Del Barrio "
            "Trio di Rimini, partecipando a diversi festival in Italia e all'estero (Montfrin – Francia / "
            "Regensburg – Germania / Lubiana – Slovenia). Nel maggio 2012 appare in veste di coreuta nella "
            "produzione Monteverdi, Amours Baroques (spettacolo di danza contemporanea su musica dal vivo del "
            "compositore cremonese) assieme al gruppo Ensemble Elyma, diretto dal Maestro Gabriel Garrido, e "
            "alla compagnia di danza Vertical Danse, diretta da Noemi Lapsezon. Nel corso di questo progetto, "
            "svolto a Ginevra, prende lezioni di danza con Marcela San Pedro e Renaud Wiser, protagonisti dello "
            "stesso balletto. Attualmente lavora come insegnante di ritmi latini e come istruttore di Pilates "
            "nell'Associazione LatinoAmericana di Cremona e si perfeziona in Danza-Teatro come membro della "
            "compagnia Danza in Scena di Milano. Collabora, come ballerino, con diverse compagnie di danza in "
            "Italia e all'estero (Faber Teatro – Cremona / Danza in Scena – Milano / Vertical Danse – Ginevra / "
            "Ensemble Elyma – Montfrin / El Acople – Argentina / Saltimbanco Italiano – Dubai)."
        ),
        "bio_luciana": (
            "Luciana Elizondo",
            " - Ha iniziato i suoi studi presso la Scuola di Musica dell’Università Nazionale di Rosario in "
            "Argentina. Ha studiato viola da gamba con Juan Manuel Quintana, Rodney Prada, Vittorio Ghielmi e "
            "Guido Balestracci. La sua carriera nella musica antica è iniziata con l’ensemble Promusica Rosario "
            "Antiqua, sotto la direzione del M° Cristian Hernandez Larguía. Nel 2005 ha ottenuto una borsa di "
            "studio per proseguire gli studi in Italia. Nel 2009 ha conseguito il diploma presso L’Accademia "
            "Internazionale della Musica di Milano, e nel 2012 il Master en Interprétation-Concert presso il "
            "Conservatorio di Ginevra. Collabora con Ensemble Elyma, Estro Cromatico, Festino Armonico, "
            "Glossarium, La Cecchina, La Venexiana, Ensemble Européen William Byrd, Magica Lirica e il Coro "
            "Biscantores, con cui si è esibita in Sud America e in Europa. Nei suoi concerti solistici ha "
            "recuperato l'antica tradizione rinascimentale di cantare suonando la viola da gamba. Insegna "
            "presso il Conservatorio Stanislao Giacomantonio di Cosenza e la Scuola Internazionale Musicale di "
            "Milano. Ha registrato per le etichette EPSA, K617, Sony e Arcana."
        ),
        "bio_pedro": (
            "Pedro Alcàcer Doria",
            " - Nato a Città del Messico nel 1982 cresce in un ambiente artistico grazie al quale fin da "
            "giovanissimo inizia la sua formazione musicale studiando Chitarra Jazz con Francisco Lelo de la Rea "
            "e in seguito Chitarra Classica e composizione con Hector Ramos. Diplomato presso la “Escuela "
            "Nacional de Música”-UNAM di Città del Messico prosegue i suoi studi specializzandosi nel repertorio "
            "rinascimentale per Liuto e Vihuela sotto la guida di Eloy Cruz, Isabelle Villei e Antonio Corona. "
            "Nel 2006 si trasferisce a Barcellona (Spagna), dove ottiene il “título profesional” in Liuto e "
            "Vihuela con Xavier Diaz-Latorre e Maike Burgdorf presso il Conservatorio di Musica “Isaac Albéniz” "
            "di Girona (Spagna), e successivamente si diploma in Liuto alla “Hochschule für Künste” di Brema "
            "(Germania) sotto la guida dei Maestri Lee Santana e Joachim Held. Dopo avere ottenuto il diploma si "
            "trasferisce in Italia, dove continua con il perfezionamento strumentale con Evangelina Mascardi. "
            "Svolge attività concertistica con repertorio rinascimentale e barocco sia come solista che come "
            "continuista con ensemble di musica antica con direttori come Gabriel Garrido, Rinaldo Alessandrini, "
            "Alessandro di Marchi, Marco Mencoboni, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos "
            "Aranzay, Federico Ferri, Luca Giardini fra altri. Si è esibito in festival e rassegne concertistiche "
            "in Italia, Germania, Spagna, Francia, Belgio, Rep. Ceca, Brasile e Messico. Attualmente vive a "
            "Bologna, dove continua il perfezionamento strumentale e svolge attività concertistica e pedagogica "
            "collaborando con la Cappella di San Petronio, il Conservatorio, il Museo della Musica, Società "
            "Bolognese per la Musica Antica, Sezione Aurea, Accademia degli Astrusi, Cantar Lontano, Voz Latina, "
            "Accademia Arcadia, e diversi interpreti della scena della musica barocca in Europa."
        ),
        "contact": [
            "ASSOCIAZIONE LATINOAMERICANA DI CREMONA",
            "Via Gioconda, 3 - 26100 Cremona, Italia | C.F. 93016280195",
            "Tel/Fax: 0372 750775 | Cell: 334 3887145",
            "www.alac-cremona.org | E-mail: info@alac-cremona.org | Facebook: ala.cremona",
        ],
    },
    "en": {
        "page_of": "{n} of 6",
        "footer": "Caravelle della musica - ensemble voz latina",
        "cover_title": "Caravelle della musica",
        "cover_subtitle": "El siglo de oro español",
        "cover_ensemble": "ensemble Voz Latina",
        "musicians": [
            ("Maximiliano Baños", "Voice and direction"),
            ("Luciana Elizondo", "Viola da gamba and voice"),
            ("Leonardo Moreno", "Percussion and voice"),
            ("Pedro Alcàcer", "Vihuela de mano and Baroque guitar"),
        ],
        "prog_heading": "PROGRAMME",
        "prog_title": "CARAVELLE DELLA MUSICA",
        "prog_subtitle": "El Siglo de Oro español",
        "sections": [
            {
                "title": "POETRY IN MUSIC",
                "items": [
                    ("Con que la lavare", "Cancionero de Upsala (Venice, 1556) — Anonymous"),
                    ("Por la puente Juana", "Cancionero de Turín (16th / 17th c.) — Anonymous"),
                    ("Ojos pues me desdeñais", "José Marín (1618 – Madrid, 1699)"),
                    ("Recercada octava", '("Tratado de Glosas" - Rome, 1553). Diego Ortiz (Toledo, 1510 – Naples, 1570)'),
                    ('Folia “Yo soy la locura”', "Airs de cours mis en tablature de luth (Paris, 1614) — Henry du Bailly (1590 – 1637)"),
                    ("Pavana I", "Luis de Milán (c. 1500 – c. 1561)"),
                    ("Ay amargas soledades", "Cancionero de Turín — Anonymous — Poetry by Lope de Vega (Madrid, 1562 – 1635)"),
                    ("Si tus penas no pruebo", "Canciones y Villanescas espirituales (Venice, 1589) — Francisco Guerrero (Seville, 1528 – 1599) — Poetry by Lope de Vega"),
                ],
            },
            {
                "title": "THE VIRGIN AND THE PACHAMAMA",
                "items": [
                    ("Hanacpachap", "Ritual Formulario e Institución de Curas (Cuzco, Peru 1631) — Juan Pérez Bocanegra"),
                    ("E la don, don", "Cancionero de Upsala — Anonymous"),
                    ('Diferencias sobre “Guardame las vacas”', "Los seys libros del Delfín (Valladolid, 1538) — Luys de Narváez (Granada, 1500 – 1555/1560)"),
                    ("Soberana Maria", "Mateo Romero (Liège, c. 1575 – 1647)"),
                    ('“La Cancion del Emperador”', 'based on “Mille regretz” by Josquin des Prez — Luys de Narváez — Los seys libros del Delfín'),
                    ("Cachuas al nacimiento", "Códice Martínez-Compañón (Trujillo, Peru 1782–1785) — Anonymous"),
                ],
            },
        ],
        "about_heading": "ABOUT THE PROGRAMME",
        "about_paragraphs": [
            "The Siglo de Oro is the term that designates an era of economic greatness and political prestige of the Spanish Catholic monarchy, which in reality spans more than a century: generally placed between the discovery of the Americas in 1492 and the death of the great Spanish writer Calderón de la Barca, in 1681.",
            "Figures such as Cervantes, Quevedo, Lope de Vega, Calderón or the Mexican poetess Sor Juana Inés de la Cruz are some of the great names of universal literature, just as El Greco or Velázquez are in painting. In music, popular tradition, the Franco-Flemish polyphony of Charles V’s musicians, and Italian influence gave rise to a distinctive style of its own; the various vihuela books—equivalent to the Italian lute—by Milán, Narváez or Valderrábano in the 16th century bear witness to this. Many collections of Spanish music and treatises were published in Italy, such as the Cancionero de Upsala in Venice and the Cancionero de Turín (Turin Songbook). In the Hispanic-American territories, music flourished at the end of the 16th century and began to create its own language, with the first musical works written in indigenous languages and the development of the villancico which, owing to its popular character, became a vehicle for cultural exchange.",
            "The adoption of the cult of the Virgin Mary by indigenous peoples can be considered, more than an act of imposition and submission, as the possibility of continuing to preserve the cult of Pachamama (Mother Earth) in the face of the inexorable advance of the Spanish «conquistadores».",
            "One example above all is Hanacpachap, the oldest polyphonic piece published in the New World, in Cuzco, Peru, in 1631. This Marian hymn constitutes the most perfect example of the encounter and fusion of two cultures, from which American musical mestizaje (crossbreeding) originates. In it, trees, fruits, celestial bodies and stars can be read along two parallel paths: on the one hand symbols of the Virgin “Stella Maris” and the salvific fruit she bears, on the other hand elements coherent with the ancient cult of Pachamama, Mother Earth.",
            "The programme is structured in two sections: the first dedicated to the close relationship between poetry and music of this period, and the second to the Virgin Mary, the object of devotion that ensured the encounter between the Old and New Worlds.",
        ],
        "ensemble_lead": "ENSEMBLE VOZ LATINA",
        "ensemble_bio": (
            " was founded in Cremona in 2011 on the initiative of the Argentine musicians Maximiliano Baños, "
            "singer, and Luciana Elizondo, viola da gamba player. The group is dedicated to the study and "
            "exploration of the 17th- and 18th-century Italian and Spanish musical repertoire and, in particular, "
            "the Latin American Baroque, offering a contribution to the recovery and promotion of its musical "
            "heritage. The musicians who make up the Ensemble come from different countries in Europe and Latin "
            "America, and have performed concerts in Italy, France, Slovenia and Argentina. Ensemble Voz Latina "
            "operates with the support of the Associazione Latinoamericana di Cremona, whose commitment is "
            "grounded in the dissemination of Latin American culture, history and contemporary affairs, artistic "
            "development and international cooperation."
        ),
        "bio_max": [
            (
                "Maximiliano Baños",
                " - Born in Argentina, he began his musical training at the age of 10 studying piano and later "
                "choral conducting. In 2006 he entered the Faculty of Arts of Rosario (Argentina), where he "
                "began his career in opera singing as a baritone. In 2010 he moved to Europe and became a "
                "permanent member of Ensemble Elyma, directed by Maestro Gabriel Garrido, with whom he has "
                "pursued continuous training in Latin American and European early music to this day. He further "
                "specialized as a countertenor at the Conservatoire National de Musique et de Danse in Lyon, "
                "France, with Marie Claude Vallin; at the Civica Scuola di Musica in Milan with Roberto "
                "Balconi; and currently with Rosa Dominguez (professor at the Schola Cantorum Basiliensis)."
            ),
            (
                "",
                "He collaborates as a soloist with several European ensembles, including: Elyma (Gabriel "
                "Garrido), Accademia Bizantina (Ottavio Dantone), Musica Temprana (Adrian Van Der Spoel), La "
                "Quimera (Eduardo Eguez), Biscantores (Luca Colombo), Costanzo Porta (Antonio Greco), and "
                "Chiome d’oro (Pierre-Louis Rétat). He has sung at major European early music festivals such "
                "as Festival d’Ambronay, Festival Bach de Lausanne, Festival de Saint-Denis, Innsbruck Festival "
                "of Early Music, Tage Alter Musik Regensburg, Festival Monteverdi, Festival Potsdam Sanssouci, "
                "Festival La Folia and others, and has performed concerts throughout Europe. In 2010 he toured "
                "Latin America with Ensemble Elyma, and in 2014 he presented the album recorded with Musica "
                "Temprana, «Misa Criolla and popular devotion in Early Music», on tour in the Netherlands. He "
                "has recorded for the labels K617, Tactus and Cobra, as well as for Radio France, Culturebox "
                "and the television channel Arte."
            ),
            (
                "",
                "He has worked as conductor of several choral groups, and currently directs the ensemble «Voz "
                "Latina» of the Associazione Latinoamericana di Cremona, dedicated to the performance and "
                "dissemination of the Latin American repertoire, as well as «I Madrigalisti di Cremona», a "
                "vocal ensemble devoted to the study and performance of the European Renaissance repertoire. "
                "Since 2013 he has taught as part of the «Rencontres Baroques de Montfrin» seminar, "
                "coordinated by Gabriel Garrido."
            ),
        ],
        "bio_leo": (
            "Leonardo Moreno",
            " - Singer. Born in Neuquén, Argentina, in 1984. From childhood he showed a strong interest in "
            "physical activity and the arts. This led him, at age 11, to practice artistic gymnastics and "
            "handball while simultaneously studying singing and piano at the music school of Neuquén. With an "
            "eclectic training spanning dance and sports, he studied singing and music with various teachers "
            "and joined several ensembles, such as Coro Costanzo Porta and Coro Voz Latina of Cremona and Del "
            "Barrio Trio of Rimini, taking part in various festivals in Italy and abroad (Montfrin – France / "
            "Regensburg – Germany / Ljubljana – Slovenia). In May 2012 he appeared as a chorus member in the "
            "production Monteverdi, Amours Baroques (a contemporary dance show with live music by the "
            "Cremonese composer) together with Ensemble Elyma, directed by Maestro Gabriel Garrido, and the "
            "dance company Vertical Danse, directed by Noemi Lapsezon. During this project, held in Geneva, he "
            "took dance classes with Marcela San Pedro and Renaud Wiser, protagonists of the ballet. He "
            "currently works as a Latin rhythms teacher and Pilates instructor at the Associazione "
            "LatinoAmericana di Cremona and furthers his training in Dance-Theatre as a member of the company "
            "Danza in Scena in Milan. He collaborates as a dancer with several dance companies in Italy and "
            "abroad (Faber Teatro – Cremona / Danza in Scena – Milan / Vertical Danse – Geneva / Ensemble "
            "Elyma – Montfrin / El Acople – Argentina / Saltimbanco Italiano – Dubai)."
        ),
        "bio_luciana": (
            "Luciana Elizondo",
            " - She began her studies at the School of Music of the National University of Rosario in "
            "Argentina. She studied viola da gamba with Juan Manuel Quintana, Rodney Prada, Vittorio Ghielmi "
            "and Guido Balestracci. Her career in early music began with the ensemble Promusica Rosario "
            "Antiqua, under the direction of Maestro Cristian Hernandez Larguía. In 2005 she received a "
            "scholarship to continue her studies in Italy. In 2009 she earned her diploma at the Accademia "
            "Internazionale della Musica in Milan, and in 2012 her Master en Interprétation-Concert at the "
            "Conservatory of Geneva. She collaborates with Ensemble Elyma, Estro Cromatico, Festino Armonico, "
            "Glossarium, La Cecchina, La Venexiana, Ensemble Européen William Byrd, Magica Lirica and Coro "
            "Biscantores, with whom she has performed in South America and Europe. In her solo concerts she "
            "has revived the ancient Renaissance tradition of singing while accompanying herself on the viola "
            "da gamba. She teaches at the Stanislao Giacomantonio Conservatory in Cosenza and the Scuola "
            "Internazionale Musicale in Milan. She has recorded for the labels EPSA, K617, Sony and Arcana."
        ),
        "bio_pedro": (
            "Pedro Alcàcer Doria",
            " - Born in Mexico City in 1982, he grew up in an artistic environment thanks to which he began "
            "his musical training at a very young age, studying Jazz Guitar with Francisco Lelo de la Rea and "
            "subsequently Classical Guitar and composition with Hector Ramos. A graduate of the “Escuela "
            "Nacional de Música”-UNAM in Mexico City, he continued his studies specializing in the Renaissance "
            "repertoire for Lute and Vihuela under the guidance of Eloy Cruz, Isabelle Villei and Antonio "
            "Corona. In 2006 he moved to Barcelona (Spain), where he obtained the “título profesional” in Lute "
            "and Vihuela with Xavier Diaz-Latorre and Maike Burgdorf at the “Isaac Albéniz” Conservatory of "
            "Music in Girona (Spain), and subsequently graduated in Lute at the “Hochschule für Künste” in "
            "Bremen (Germany) under the guidance of Masters Lee Santana and Joachim Held. After graduating he "
            "moved to Italy, where he continued his instrumental refinement with Evangelina Mascardi. He "
            "performs concerts of Renaissance and Baroque repertoire both as a soloist and as a continuo player "
            "with early music ensembles under conductors such as Gabriel Garrido, Rinaldo Alessandrini, "
            "Alessandro di Marchi, Marco Mencoboni, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos "
            "Aranzay, Federico Ferri and Luca Giardini, among others. He has appeared at festivals and concert "
            "series in Italy, Germany, Spain, France, Belgium, the Czech Republic, Brazil and Mexico. He "
            "currently lives in Bologna, where he continues his instrumental refinement and carries out concert "
            "and teaching activities, collaborating with the Cappella di San Petronio, the Conservatory, the "
            "Music Museum, Società Bolognese per la Musica Antica, Sezione Aurea, Accademia degli Astrusi, "
            "Cantar Lontano, Voz Latina, Accademia Arcadia, and various performers of the European Baroque "
            "music scene."
        ),
        "contact": [
            "ASSOCIAZIONE LATINOAMERICANA DI CREMONA",
            "Via Gioconda, 3 - 26100 Cremona, Italy | C.F. 93016280195",
            "Tel/Fax: 0372 750775 | Mobile: 334 3887145",
            "www.alac-cremona.org | E-mail: info@alac-cremona.org | Facebook: ala.cremona",
        ],
    },
    "es": {
        "page_of": "{n} de 6",
        "footer": "Caravelle della musica - ensemble voz latina",
        "cover_title": "Caravelle della musica",
        "cover_subtitle": "El siglo de oro español",
        "cover_ensemble": "ensemble Voz Latina",
        "musicians": [
            ("Maximiliano Baños", "Canto y dirección"),
            ("Luciana Elizondo", "Viola da gamba y canto"),
            ("Leonardo Moreno", "Percusión y voz"),
            ("Pedro Alcàcer", "Vihuela de mano y Guitarra barroca"),
        ],
        "prog_heading": "PROGRAMA",
        "prog_title": "CARAVELLE DELLA MUSICA",
        "prog_subtitle": "El Siglo de Oro español",
        "sections": [
            {
                "title": "POESÍA EN MÚSICA",
                "items": [
                    ("Con que la lavare", "Cancionero de Upsala (Venecia, 1556) — Anónimo"),
                    ("Por la puente Juana", "Cancionero de Turín (S. XVI / XVII) — Anónimo"),
                    ("Ojos pues me desdeñais", "José Marín (1618 – Madrid, 1699)"),
                    ("Recercada octava", '("Tratado de Glosas" - Roma, 1553). Diego Ortiz (Toledo, 1510 – Nápoles, 1570)'),
                    ('Folia “Yo soy la locura”', "Airs de cours mis en tablature de luth (París, 1614) — Henry du Bailly (1590 – 1637)"),
                    ("Pavana I", "Luis de Milán (c. 1500 – c. 1561)"),
                    ("Ay amargas soledades", "Cancionero de Turín — Anón. — Poesía de Lope de Vega (Madrid, 1562 – 1635)"),
                    ("Si tus penas no pruebo", "Canciones y Villanescas espirituales (Venecia, 1589) — Francisco Guerrero (Sevilla, 1528 – 1599) — Poesía de Lope de Vega"),
                ],
            },
            {
                "title": "LA VIRGEN Y LA PACHAMAMA",
                "items": [
                    ("Hanacpachap", "Ritual Formulario e Institución de Curas (Cuzco, Perú 1631) — Juan Pérez Bocanegra"),
                    ("E la don, don", "Cancionero de Upsala — Anónimo"),
                    ('Diferencias sobre “Guardame las vacas”', "Los seys libros del Delfín (Valladolid, 1538) — Luys de Narváez (Granada, 1500 – 1555/1560)"),
                    ("Soberana Maria", "Mateo Romero (Lieja, c. 1575 – 1647)"),
                    ('“La Cancion del Emperador”', 'basada en “Mille regretz” de Josquin Desprez — Luys de Narváez — Los seys libros del Delfín'),
                    ("Cachuas al nacimiento", "Códice Martínez-Compañón (Trujillo, Perú 1782–1785) — Anónimo"),
                ],
            },
        ],
        "about_heading": "ACERCA DEL PROGRAMA",
        "about_paragraphs": [
            "El Siglo de Oro es el término que designa una época de grandeza económica y de prestigio político de la monarquía católica española, que en realidad se extiende durante más de un siglo: situado generalmente entre el descubrimiento de América en 1492 y la muerte del gran escritor español Calderón de la Barca, en 1681.",
            "Figuras como Cervantes, Quevedo, Lope de Vega, Calderón o la poetisa mexicana Sor Juana Inés de la Cruz son algunos de los grandes nombres de la literatura universal, del mismo modo que El Greco o Velázquez en la pintura. En música, la tradición popular, la polifonía franco-flamenca de los músicos de Carlos V y la influencia italiana harán surgir un estilo propio; los diversos libros de vihuela, equivalente al laúd italiano, de Milán, Narváez o Valderrábano en el siglo XVI dan testimonio de ello. Numerosas son las colecciones de música española y los tratados publicados en Italia, como el Cancionero de Upsala en Venecia y el Cancionero de Turín. En los dominios hispanoamericanos, la música florece a finales del siglo XVI y comienza a crear su propio lenguaje, con las primeras piezas musicales escritas en lengua indígena y el desarrollo del villancico que, por sus características populares, se convierte en vehículo del entrelazamiento cultural.",
            "La adopción del culto a la Virgen María por parte de los pueblos indígenas puede considerarse, más que un acto de imposición y sumisión, como la posibilidad de continuar manteniendo el culto a la Pachamama (la Madre Tierra), frente al avance ineluctable de los «conquistadores» españoles.",
            "Un ejemplo por todos, Hanacpachap, la pieza polifónica más antigua publicada en el Nuevo Mundo, en Cuzco, Perú, en 1631. Este himno mariano constituye el ejemplo más perfecto del encuentro y la fusión de dos culturas, de donde nace el mestizaje (cruce) musical americano. En él, árboles, frutos, astros y estrellas son legibles según dos recorridos paralelos: por un lado, símbolos de la Virgen “Stella Maris” y del fruto salvífico que porta; por otro, elementos coherentes con el antiguo culto a la Pachamama, la Madre Tierra.",
            "El programa está articulado en dos secciones: la primera dedicada a la estrecha relación entre poesía y música de este período y la segunda a la Virgen María, objeto de culto que garantizó el encuentro entre el Viejo y el Nuevo Mundo.",
        ],
        "ensemble_lead": "EL ENSEMBLE VOZ LATINA",
        "ensemble_bio": (
            " nace en Cremona en 2011 por iniciativa de los músicos argentinos Maximiliano Baños, "
            "cantante, y Luciana Elizondo, violagambista. El grupo se propone el estudio y la "
            "profundización del repertorio musical de los siglos XVII y XVIII italiano y español y, "
            "de manera particular, del Barroco latinoamericano, ofreciendo una contribución a la "
            "recuperación y puesta en valor de su patrimonio musical. Los músicos que integran el "
            "Ensemble proceden de diversos países de Europa y de América Latina, y han realizado "
            "conciertos en Italia, Francia, Eslovenia y Argentina. El Ensemble Voz Latina trabaja "
            "con el apoyo de la Associazione Latinoamericana di Cremona, cuyo compromiso se fundamenta "
            "en la difusión de la cultura, la historia y la actualidad latinoamericana, el desarrollo "
            "artístico y la cooperación internacional."
        ),
        "bio_max": [
            (
                "Maximiliano Baños",
                " - Nacido en Argentina, inicia su formación a los 10 años estudiando piano y más tarde "
                "dirección coral. En 2006 ingresa en la Facultad de Arte de Rosario (Argentina), donde "
                "emprende la carrera de canto lírico como barítono. En 2010 se traslada a Europa y se "
                "convierte en miembro permanente del Ensemble Elyma, dirigido por el Mtro. Gabriel Garrido, "
                "con quien realiza hasta hoy una formación continua en música antigua latinoamericana y "
                "europea. Se perfecciona como contratenor en el Conservatorio Nacional de Música y Danza "
                "de Lyon, Francia, con Marie Claude Vallin; en la Civica Scuola di Milano con Roberto "
                "Balconi; y actualmente con Rosa Dominguez (profesora de la Schola Cantorum Basiliensis)."
            ),
            (
                "",
                "Colabora como solista con diversos ensembles europeos entre los que se encuentran: Elyma "
                "(Gabriel Garrido), Accademia Bizantina (Ottavio Dantone), Musica Temprana (Adrian Van Der "
                "Spoel), La Quimera (Eduardo Eguez), Biscantores (Luca Colombo), Costanzo Porta (Antonio "
                "Greco) y Chiome d’oro (Pierre-Louis Rétat). Ha cantado en importantes festivales europeos "
                "de música antigua como: Festival d’Ambronay, Festival Bach de Lausana, Festival de "
                "Saint-Denis, Festival de Innsbruck, Tage Alter Musik Regensburg, Festival Monteverdi, "
                "Festival Potsdam Sanssouci, Festival La Folia y otros, realizando conciertos por toda "
                "Europa. En 2010 realiza una gira por Latinoamérica con el Ensemble Elyma y en 2014 "
                "presenta el disco grabado con Musica Temprana, «Misa Criolla and popular devotion in Early "
                "Music», en gira por Holanda. Ha grabado para los sellos K617, Tactus y Cobra, para Radio "
                "France, Culturebox y el canal de televisión Arte."
            ),
            (
                "",
                "Ha trabajado como director de diversos grupos corales, y actualmente dirige el ensemble "
                "«Voz Latina» de la Associazione Latinoamericana di Cremona, dedicado a la interpretación "
                "y difusión del repertorio latinoamericano, e «I Madrigalisti di Cremona», grupo vocal "
                "para el estudio y la interpretación del repertorio renacentista europeo. Desde 2013 enseña "
                "en el marco del seminario «Rencontres Baroques de Montfrin», coordinado por Gabriel Garrido."
            ),
        ],
        "bio_leo": (
            "Leonardo Moreno",
            " - Cantante. Nace en Neuquén, Argentina, en 1984. Desde niño muestra un gran interés por la "
            "actividad física y el arte. Esto lo lleva a practicar, a los 11 años, gimnasia artística y "
            "balonmano y, simultáneamente, a estudiar canto y piano en la escuela de música de Neuquén. De "
            "formación ecléctica, además de la danza y el deporte, estudia canto y música con diversos "
            "maestros y forma parte de varios ensembles, como el Coro Costanzo Porta y el Coro Voz Latina "
            "de Cremona y Del Barrio Trio de Rímini, participando en diversos festivales en Italia y en el "
            "extranjero (Montfrin – Francia / Ratisbona – Alemania / Liubliana – Eslovenia). En mayo de "
            "2012 participa como coreuta en la producción Monteverdi, Amours Baroques (espectáculo de "
            "danza contemporánea con música en vivo del compositor cremonés) junto al grupo Ensemble Elyma, "
            "dirigido por el Maestro Gabriel Garrido, y la compañía de danza Vertical Danse, dirigida por "
            "Noemi Lapsezon. En el curso de este proyecto, desarrollado en Ginebra, toma clases de danza "
            "con Marcela San Pedro y Renaud Wiser, protagonistas del mismo ballet. Actualmente trabaja como "
            "profesor de ritmos latinos y como instructor de Pilates en la Associazione LatinoAmericana di "
            "Cremona y se perfecciona en Danza-Teatro como miembro de la compañía Danza in Scena de Milán. "
            "Colabora como bailarín con diversas compañías de danza en Italia y en el extranjero (Faber "
            "Teatro – Cremona / Danza in Scena – Milán / Vertical Danse – Ginebra / Ensemble Elyma – "
            "Montfrin / El Acople – Argentina / Saltimbanco Italiano – Dubái)."
        ),
        "bio_luciana": (
            "Luciana Elizondo",
            " - Inició sus estudios en la Escuela de Música de la Universidad Nacional de Rosario en "
            "Argentina. Estudió viola da gamba con Juan Manuel Quintana, Rodney Prada, Vittorio Ghielmi "
            "y Guido Balestracci. Su carrera en la música antigua comenzó con el ensemble Promusica Rosario "
            "Antiqua, bajo la dirección del Mtro. Cristian Hernandez Larguía. En 2005 obtuvo una beca para "
            "proseguir sus estudios en Italia. En 2009 consiguió el diploma en la Accademia Internazionale "
            "della Musica de Milán y en 2012 el Master en Interprétation-Concert en el Conservatorio de "
            "Ginebra. Colabora con Ensemble Elyma, Estro Cromatico, Festino Armonico, Glossarium, La "
            "Cecchina, La Venexiana, Ensemble Européen William Byrd, Magica Lirica y el Coro Biscantores, "
            "con quienes se ha presentado en Sudamérica y Europa. En sus conciertos solistas ha recuperado "
            "la antigua tradición renacentista de cantar tocando la viola da gamba. Enseña en el "
            "Conservatorio Stanislao Giacomantonio de Cosenza y en la Scuola Internazionale Musicale de "
            "Milán. Ha grabado para los sellos EPSA, K617, Sony y Arcana."
        ),
        "bio_pedro": (
            "Pedro Alcàcer Doria",
            " - Nacido en Ciudad de México en 1982, crece en un ambiente artístico gracias al cual desde "
            "muy joven inicia su formación musical estudiando Guitarra Jazz con Francisco Lelo de la Rea y "
            "posteriormente Guitarra Clásica y composición con Hector Ramos. Diplomado en la “Escuela "
            "Nacional de Música”-UNAM de Ciudad de México, prosigue sus estudios especializándose en el "
            "repertorio renacentista para Laúd y Vihuela bajo la guía de Eloy Cruz, Isabelle Villei y "
            "Antonio Corona. En 2006 se traslada a Barcelona (España), donde obtiene el “título "
            "profesional” en Laúd y Vihuela con Xavier Diaz-Latorre y Maike Burgdorf en el Conservatorio "
            "de Música “Isaac Albéniz” de Girona (España), y posteriormente se diploma en Laúd en la "
            "“Hochschule für Künste” de Bremen (Alemania) bajo la guía de los Maestros Lee Santana y "
            "Joachim Held. Tras obtener el diploma se traslada a Italia, donde continúa su perfeccionamiento "
            "instrumental con Evangelina Mascardi. Desarrolla actividad concertística con repertorio "
            "renacentista y barroco tanto como solista como continuista en ensembles de música antigua con "
            "directores como Gabriel Garrido, Rinaldo Alessandrini, Alessandro di Marchi, Marco Mencoboni, "
            "Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, Federico Ferri y Luca "
            "Giardini, entre otros. Se ha presentado en festivales y ciclos de conciertos en Italia, "
            "Alemania, España, Francia, Bélgica, Rep. Checa, Brasil y México. Actualmente vive en Bolonia, "
            "donde continúa su perfeccionamiento instrumental y desarrolla actividad concertística y "
            "pedagógica colaborando con la Cappella di San Petronio, el Conservatorio, el Museo della "
            "Musica, Società Bolognese per la Musica Antica, Sezione Aurea, Accademia degli Astrusi, "
            "Cantar Lontano, Voz Latina, Accademia Arcadia y diversos intérpretes de la escena de la música "
            "barroca en Europa."
        ),
        "contact": [
            "ASSOCIAZIONE LATINOAMERICANA DI CREMONA",
            "Via Gioconda, 3 - 26100 Cremona, Italia | C.F. 93016280195",
            "Tel/Fax: 0372 750775 | Móvil: 334 3887145",
            "www.alac-cremona.org | E-mail: info@alac-cremona.org | Facebook: ala.cremona",
        ],
    },
    "fr": {
        "page_of": "{n} sur 6",
        "footer": "Caravelle della musica - ensemble voz latina",
        "cover_title": "Caravelle della musica",
        "cover_subtitle": "El siglo de oro español",
        "cover_ensemble": "ensemble Voz Latina",
        "musicians": [
            ("Maximiliano Baños", "Chant et direction"),
            ("Luciana Elizondo", "Viole de gambe et chant"),
            ("Leonardo Moreno", "Percussions et voix"),
            ("Pedro Alcàcer", "Vihuela de mano et Guitare baroque"),
        ],
        "prog_heading": "PROGRAMME",
        "prog_title": "CARAVELLE DELLA MUSICA",
        "prog_subtitle": "El Siglo de Oro español",
        "sections": [
            {
                "title": "POÉSIE EN MUSIQUE",
                "items": [
                    ("Con que la lavare", "Cancionero de Upsala (Venise, 1556) — Anonyme"),
                    ("Por la puente Juana", "Cancionero de Turín (XVIe / XVIIe s.) — Anonyme"),
                    ("Ojos pues me desdeñais", "José Marín (1618 – Madrid, 1699)"),
                    ("Recercada octava", '("Tratado de Glosas" - Rome, 1553). Diego Ortiz (Tolède, 1510 – Naples, 1570)'),
                    ('Folia « Yo soy la locura »', "Airs de cours mis en tablature de luth (Paris, 1614) — Henry du Bailly (1590 – 1637)"),
                    ("Pavana I", "Luis de Milán (v. 1500 – v. 1561)"),
                    ("Ay amargas soledades", "Cancionero de Turín — Anon. — Poésie de Lope de Vega (Madrid, 1562 – 1635)"),
                    ("Si tus penas no pruebo", "Canciones y Villanescas espirituales (Venise, 1589) — Francisco Guerrero (Séville, 1528 – 1599) — Poésie de Lope de Vega"),
                ],
            },
            {
                "title": "LA VIERGE ET LA PACHAMAMA",
                "items": [
                    ("Hanacpachap", "Ritual Formulario e Institución de Curas (Cuzco, Pérou 1631) — Juan Pérez Bocanegra"),
                    ("E la don, don", "Cancionero de Upsala — Anonyme"),
                    ('Diferencias sobre « Guardame las vacas »', "Los seys libros del Delfín (Valladolid, 1538) — Luys de Narváez (Grenade, 1500 – 1555/1560)"),
                    ("Soberana Maria", "Mateo Romero (Liège, v. 1575 – 1647)"),
                    ('« La Cancion del Emperador »', 'd’après « Mille regretz » de Josquin Desprez — Luys de Narváez — Los seys libros del Delfín'),
                    ("Cachuas al nacimiento", "Códice Martínez-Compañón (Trujillo, Pérou 1782–1785) — Anonyme"),
                ],
            },
        ],
        "about_heading": "À PROPOS DU PROGRAMME",
        "about_paragraphs": [
            "Le Siglo de Oro (Siècle d’Or) est le terme qui désigne une époque de grandeur économique et de prestige politique de la monarchie catholique espagnole, qui s’étend en réalité sur plus d’un siècle : généralement située entre la découverte des Amériques en 1492 et la mort du grand écrivain espagnol Calderón de la Barca, en 1681.",
            "Des figures telles que Cervantes, Quevedo, Lope de Vega, Calderón ou la poétesse mexicaine Sor Juana Inés de la Cruz comptent parmi les grands noms de la littérature universelle, au même titre qu’El Greco ou Velázquez en peinture. En musique, la tradition populaire, la polyphonie franco-flamande des musiciens de Charles Quint et l’influence italienne font naître un style propre ; les divers livres de vihuela, équivalent du luth italien, de Milán, Narváez ou Valderrábano au XVIe siècle en témoignent. Nombreux sont les recueils de musique espagnole et les traités publiés en Italie, tels que le Cancionero de Upsala à Venise et le Cancionero de Turín (Chansonnier de Turin). Dans les territoires hispano-américains, la musique s’épanouit à la fin du XVIe siècle et commence à créer son propre langage, avec les premières pièces musicales écrites en langue indigène et le développement du villancico qui, par ses caractéristiques populaires, devient le vecteur du métissage culturel.",
            "L’adoption du culte de la Vierge Marie par les peuples indigènes peut être considérée, bien plus que comme un acte d’imposition et de soumission, comme la possibilité de continuer à perpétuer le culte de la Pachamama (la Terre Mère), face à l’avancée inéluctable des « conquistadores » espagnols.",
            "Un exemple entre tous : Hanacpachap, la plus ancienne pièce polyphonique publiée dans le Nouveau Monde, à Cuzco au Pérou en 1631. Cet hymne marial constitue l’exemple le plus parfait de la rencontre et de la fusion de deux cultures, dont naît le mestizaje (métissage) musical américain. On peut y lire arbres, fruits, astres et étoiles selon deux voies parallèles : d’une part les symboles de la Vierge « Stella Maris » et du fruit salvateur qu’elle porte, d’autre part des éléments cohérents avec l’ancien culte de la Pachamama, la Terre Mère.",
            "Le programme s’articule en deux sections : la première consacrée au lien étroit entre poésie et musique à cette époque, et la seconde à la Vierge Marie, objet de culte qui assura la rencontre entre l’Ancien et le Nouveau Monde.",
        ],
        "ensemble_lead": "L'ENSEMBLE VOZ LATINA",
        "ensemble_bio": (
            " voit le jour à Crémone en 2011 à l’initiative des musiciens argentins Maximiliano Baños, "
            "chanteur, et Luciana Elizondo, gambiste. Le groupe se consacre à l’étude et à "
            "l’approfondissement du répertoire musical italien et espagnol des XVIIe et XVIIIe siècles "
            "et, plus particulièrement, du Baroque latino-américain, contribuant ainsi à la redécouverte "
            "et à la mise en valeur de son patrimoine musical. Les musiciens qui composent l’Ensemble "
            "viennent de différents pays d’Europe et d’Amérique latine et ont donné des concerts en "
            "Italie, en France, en Slovénie et en Argentine. L’Ensemble Voz Latina bénéficie du soutien "
            "de l’Associazione Latinoamericana di Cremona, dont l’engagement repose sur la diffusion de "
            "la culture, de l’histoire et de l’actualité latino-américaines, le développement artistique "
            "et la coopération internationale."
        ),
        "bio_max": [
            (
                "Maximiliano Baños",
                " - Né en Argentine, il débute sa formation à l’âge de 10 ans par l’étude du piano puis de "
                "la direction chorale. En 2006 il entre à la Faculté des Arts de Rosario (Argentine) où il "
                "entame une carrière de chant lyrique comme baryton. En 2010 il s’installe en Europe et "
                "devient membre permanent de l’Ensemble Elyma, dirigé par le M° Gabriel Garrido, auprès "
                "duquel il poursuit jusqu’à aujourd’hui une formation continue en musique ancienne "
                "latino-américaine et européenne. Il se perfectionne comme contre-ténor au Conservatoire "
                "National de Musique et de Danse de Lyon, en France, avec Marie Claude Vallin ; à la Civica "
                "Scuola de Milan avec Roberto Balconi ; et actuellement avec Rosa Dominguez (professeure à "
                "la Schola Cantorum Basiliensis)."
            ),
            (
                "",
                "Il collabore comme soliste avec différents ensembles européens, parmi lesquels : Elyma "
                "(Gabriel Garrido), Accademia Bizantina (Ottavio Dantone), Musica Temprana (Adrian Van Der "
                "Spoel), La Quimera (Eduardo Eguez), Biscantores (Luca Colombo), Costanzo Porta (Antonio "
                "Greco) et Chiome d’oro (Pierre-Louis Rétat). Il a chanté dans d’importants festivals "
                "européens de musique ancienne tels que le Festival d’Ambronay, le Festival Bach de "
                "Lausanne, le Festival de Saint-Denis, le Festival d’Innsbruck, les Tage Alter Musik "
                "Regensburg, le Festival Monteverdi, le Festival Potsdam Sanssouci, le Festival La Folia et "
                "bien d’autres, se produisant en concert dans toute l’Europe. En 2010 il effectue une "
                "tournée en Amérique latine avec l’Ensemble Elyma et en 2014 il présente le disque "
                "enregistré avec Musica Temprana, « Misa Criolla and popular devotion in Early Music », en "
                "tournée aux Pays-Bas. Il a enregistré pour les labels K617, Tactus et Cobra, ainsi que "
                "pour Radio France, Culturebox et la chaîne de télévision Arte."
            ),
            (
                "",
                "Il a dirigé plusieurs ensembles choraux et dirige actuellement l’ensemble « Voz Latina » "
                "de l’Associazione Latinoamericana di Cremona, consacré à l’interprétation et à la "
                "diffusion du répertoire latino-américain, ainsi que « I Madrigalisti di Cremona », "
                "ensemble vocal dédié à l’étude et à l’interprétation du répertoire de la Renaissance "
                "européenne. Depuis 2013 il enseigne dans le cadre du séminaire « Rencontres Baroques de "
                "Montfrin », coordonné par Gabriel Garrido."
            ),
        ],
        "bio_leo": (
            "Leonardo Moreno",
            " - Chanteur. Né à Neuquén, en Argentine, en 1984. Dès l’enfance il manifeste un vif intérêt "
            "pour l’activité physique et l’art. Cela l’amène à pratiquer, à l’âge de 11 ans, la gymnastique "
            "artistique et le handball tout en étudiant le chant et le piano à l’école de musique de Neuquén. "
            "De formation éclectique, outre la danse et le sport, il étudie le chant et la musique auprès de "
            "différents maîtres et fait partie de plusieurs ensembles, tels que le Coro Costanzo Porta et le "
            "Coro Voz Latina de Crémone ainsi que Del Barrio Trio de Rimini, participant à divers festivals "
            "en Italie et à l’étranger (Montfrin – France / Ratisbonne – Allemagne / Ljubljana – Slovénie). "
            "En mai 2012 il participe en tant que choriste à la production Monteverdi, Amours Baroques "
            "(spectacle de danse contemporaine sur musique vivante du compositeur crémonais) aux côtés de "
            "l’Ensemble Elyma, dirigé par le Maestro Gabriel Garrido, et de la compagnie de danse Vertical "
            "Danse, dirigée par Noemi Lapsezon. Au cours de ce projet, réalisé à Genève, il prend des cours "
            "de danse avec Marcela San Pedro et Renaud Wiser, protagonistes du même ballet. Il travaille "
            "actuellement comme professeur de rythmes latins et instructeur de Pilates à l’Associazione "
            "LatinoAmericana di Cremona et se perfectionne en Danse-Théâtre en tant que membre de la "
            "compagnie Danza in Scena de Milan. Il collabore comme danseur avec diverses compagnies de danse "
            "en Italie et à l’étranger (Faber Teatro – Crémone / Danza in Scena – Milan / Vertical Danse – "
            "Genève / Ensemble Elyma – Montfrin / El Acople – Argentine / Saltimbanco Italiano – Dubaï)."
        ),
        "bio_luciana": (
            "Luciana Elizondo",
            " - Elle a commencé ses études à l’École de Musique de l’Université Nationale de Rosario en "
            "Argentine. Elle a étudié la viole de gambe avec Juan Manuel Quintana, Rodney Prada, Vittorio "
            "Ghielmi et Guido Balestracci. Sa carrière dans la musique ancienne a débuté avec l’ensemble "
            "Promusica Rosario Antiqua, sous la direction du M° Cristian Hernandez Larguía. En 2005 elle "
            "a obtenu une bourse pour poursuivre ses études en Italie. En 2009 elle a obtenu son diplôme à "
            "l’Accademia Internazionale della Musica de Milan et, en 2012, le Master en Interprétation-"
            "Concert au Conservatoire de Genève. Elle collabore avec Ensemble Elyma, Estro Cromatico, "
            "Festino Armonico, Glossarium, La Cecchina, La Venexiana, Ensemble Européen William Byrd, "
            "Magica Lirica et le Coro Biscantores, avec lesquels elle s’est produite en Amérique du Sud "
            "et en Europe. Dans ses concerts en soliste, elle a fait revivre l’ancienne tradition de la "
            "Renaissance consistant à chanter en s’accompagnant à la viole de gambe. Elle enseigne au "
            "Conservatoire Stanislao Giacomantonio de Cosenza et à la Scuola Internazionale Musicale de "
            "Milan. Elle a enregistré pour les labels EPSA, K617, Sony et Arcana."
        ),
        "bio_pedro": (
            "Pedro Alcàcer Doria",
            " - Né à Mexico en 1982, il grandit dans un milieu artistique grâce auquel il débute très jeune "
            "sa formation musicale en étudiant la Guitare Jazz avec Francisco Lelo de la Rea, puis la "
            "Guitare Classique et la composition avec Hector Ramos. Diplômé de l’« Escuela Nacional de "
            "Música »-UNAM de Mexico, il poursuit ses études en se spécialisant dans le répertoire de la "
            "Renaissance pour Luth et Vihuela sous la direction d’Eloy Cruz, Isabelle Villei et Antonio "
            "Corona. En 2006 il s’installe à Barcelone (Espagne), où il obtient le « título profesional » "
            "de Luth et Vihuela avec Xavier Diaz-Latorre et Maike Burgdorf au Conservatoire de Musique "
            "« Isaac Albéniz » de Gérone (Espagne), puis obtient son diplôme de Luth à la « Hochschule für "
            "Künste » de Brême (Allemagne) sous la direction des Maîtres Lee Santana et Joachim Held. "
            "Après son diplôme, il s’installe en Italie où il poursuit son perfectionnement instrumental "
            "auprès d’Evangelina Mascardi. Il mène une activité de concertiste dans le répertoire de la "
            "Renaissance et du Baroque, tant en soliste qu’en continuiste au sein d’ensembles de musique "
            "ancienne sous la direction de chefs tels que Gabriel Garrido, Rinaldo Alessandrini, Alessandro "
            "di Marchi, Marco Mencoboni, Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, "
            "Federico Ferri et Luca Giardini, entre autres. Il s’est produit dans des festivals et saisons "
            "de concerts en Italie, Allemagne, Espagne, France, Belgique, Rép. tchèque, Brésil et Mexique. "
            "Il vit actuellement à Bologne, où il poursuit son perfectionnement instrumental et déploie une "
            "activité de concertiste et de pédagogue en collaborant avec la Cappella di San Petronio, le "
            "Conservatoire, le Musée de la Musique, la Società Bolognese per la Musica Antica, Sezione "
            "Aurea, Accademia degli Astrusi, Cantar Lontano, Voz Latina, Accademia Arcadia et divers "
            "interprètes de la scène baroque européenne."
        ),
        "contact": [
            "ASSOCIAZIONE LATINOAMERICANA DI CREMONA",
            "Via Gioconda, 3 - 26100 Cremona, Italie | C.F. 93016280195",
            "Tél/Fax : 0372 750775 | Port. : 334 3887145",
            "www.alac-cremona.org | E-mail : info@alac-cremona.org | Facebook : ala.cremona",
        ],
    },
    "ca": {
        "page_of": "{n} de 6",
        "footer": "Caravelle della musica - ensemble voz latina",
        "cover_title": "Caravelle della musica",
        "cover_subtitle": "El siglo de oro español",
        "cover_ensemble": "ensemble Voz Latina",
        "musicians": [
            ("Maximiliano Baños", "Cant i direcció"),
            ("Luciana Elizondo", "Viola de gamba i cant"),
            ("Leonardo Moreno", "Percussió i veu"),
            ("Pedro Alcàcer", "Vihuela de mà i Guitarra barroca"),
        ],
        "prog_heading": "PROGRAMA",
        "prog_title": "CARAVELLE DELLA MUSICA",
        "prog_subtitle": "El Siglo de Oro español",
        "sections": [
            {
                "title": "POESIA EN MÚSICA",
                "items": [
                    ("Con que la lavare", "Cancionero de Upsala (Venècia, 1556) — Anònim"),
                    ("Por la puente Juana", "Cancionero de Turín (S. XVI / XVII) — Anònim"),
                    ("Ojos pues me desdeñais", "José Marín (1618 – Madrid, 1699)"),
                    ("Recercada octava", '("Tratado de Glosas" - Roma, 1553). Diego Ortiz (Toledo, 1510 – Nàpols, 1570)'),
                    ('Folia “Yo soy la locura”', "Airs de cours mis en tablature de luth (París, 1614) — Henry du Bailly (1590 – 1637)"),
                    ("Pavana I", "Luis de Milán (c. 1500 – c. 1561)"),
                    ("Ay amargas soledades", "Cancionero de Turín — Anòn. — Poesia de Lope de Vega (Madrid, 1562 – 1635)"),
                    ("Si tus penas no pruebo", "Canciones y Villanescas espirituales (Venècia, 1589) — Francisco Guerrero (Sevilla, 1528 – 1599) — Poesia de Lope de Vega"),
                ],
            },
            {
                "title": "LA VERGE I LA PACHAMAMA",
                "items": [
                    ("Hanacpachap", "Ritual Formulario e Institución de Curas (Cuzco, Perú 1631) — Juan Pérez Bocanegra"),
                    ("E la don, don", "Cancionero de Upsala — Anònim"),
                    ('Diferencias sobre “Guardame las vacas”', "Los seys libros del Delfín (Valladolid, 1538) — Luys de Narváez (Granada, 1500 – 1555/1560)"),
                    ("Soberana Maria", "Mateo Romero (Lieja, c. 1575 – 1647)"),
                    ('“La Cancion del Emperador”', 'basada en “Mille regretz” de Josquin Desprez — Luys de Narváez — Los seys libros del Delfín'),
                    ("Cachuas al nacimiento", "Códice Martínez-Compañón (Trujillo, Perú 1782–1785) — Anònim"),
                ],
            },
        ],
        "about_heading": "SOBRE EL PROGRAMA",
        "about_paragraphs": [
            "El Siglo de Oro (Segle d’Or) és el terme que designa una època de grandesa econòmica i de prestigi polític de la monarquia catòlica espanyola, que en realitat s’estén durant més d’un segle: situat generalment entre el descobriment d’Amèrica el 1492 i la mort del gran escriptor espanyol Calderón de la Barca, el 1681.",
            "Figures com Cervantes, Quevedo, Lope de Vega, Calderón o la poetessa mexicana Sor Juana Inés de la Cruz són alguns dels grans noms de la literatura universal, de la mateixa manera que El Greco o Velázquez en la pintura. En música, la tradició popular, la polifonia francoflamenca dels músics de Carles V i la influència italiana faran sorgir un estil propi; els diversos llibres de vihuela, equivalent al llaüt italià, de Milán, Narváez o Valderrábano al segle XVI en són testimoni. Són nombrosos els reculls de música espanyola i els tractats publicats a Itàlia, com el Cancionero de Upsala a Venècia i el Cancionero de Turín (Cançoner de Torí). En els dominis hispanoamericans, la música floreix a finals del segle XVI i comença a crear el seu propi llenguatge, amb les primeres peces musicals escrites en llengua indígena i el desenvolupament del villancico que, per les seves característiques populars, esdevé vector de l’entrellaçament cultural.",
            "L’adopció del culte a la Verge Maria per part dels pobles indígenes pot considerar-se, més que un acte d’imposició i submissió, com la possibilitat de continuar mantenint el culte a la Pachamama (la Mare Terra), davant l’avanç ineluctable dels «conquistadores» espanyols.",
            "Un exemple per tots, Hanacpachap, la peça polifònica més antiga publicada al Nou Món, a Cuzco, al Perú, el 1631. Aquest himne marià constitueix l’exemple més perfecte de la trobada i la fusió de dues cultures, d’on neix el mestizaje (encreuament) musical americà. En ell, arbres, fruits, astres i estrelles són llegibles segons dos traçats paral·lels: d’una banda símbols de la Verge “Stella Maris” i del fruit salvífic que porta, de l’altra elements coherents amb l’antic culte de la Pachamama, la Mare Terra.",
            "El programa s’articula en dues seccions: la primera dedicada a l’estreta relació entre poesia i música d’aquest període i la segona a la Verge Maria, objecte de culte que va garantir la trobada entre el Vell i el Nou Món.",
        ],
        "ensemble_lead": "L'ENSEMBLE VOZ LATINA",
        "ensemble_bio": (
            " neix a Cremona el 2011 per iniciativa dels músics argentins Maximiliano Baños, cantant, i "
            "Luciana Elizondo, violagambista. El grup es proposa l’estudi i l’aprofundiment del repertori "
            "musical dels segles XVII i XVIII italià i espanyol i, en particular, del Barroc "
            "llatinoamericà, oferint una contribució a la recuperació i la valorització del seu patrimoni "
            "musical. Els músics que integren l’Ensemble provenen de diversos països d’Europa i d’Amèrica "
            "Llatina, i han ofert concerts a Itàlia, França, Eslovènia i l’Argentina. L’Ensemble Voz "
            "Latina actua amb el suport de l’Associazione Latinoamericana di Cremona, el compromís de la "
            "qual es fonamenta en la difusió de la cultura, la història i l’actualitat llatinoamericana, "
            "el desenvolupament artístic i la cooperació internacional."
        ),
        "bio_max": [
            (
                "Maximiliano Baños",
                " - Nascut a l’Argentina, inicia la seva formació a l’edat de 10 anys estudiant piano i més "
                "tard direcció coral. El 2006 entra a la Facultat d’Art de Rosario (Argentina), on emprèn "
                "la carrera de cant líric com a baríton. El 2010 es trasllada a Europa i esdevé membre "
                "permanent de l’Ensemble Elyma, dirigit pel Mtre. Gabriel Garrido, amb qui realitza fins "
                "avui una formació contínua en música antiga llatinoamericana i europea. Es perfecciona "
                "com a contratenor al Conservatori Nacional de Música i Dansa de Lió, França, amb Marie "
                "Claude Vallin; a la Civica Scuola di Milano amb Roberto Balconi; i actualment amb Rosa "
                "Dominguez (professora de la Schola Cantorum Basiliensis)."
            ),
            (
                "",
                "Col·labora com a solista amb diversos ensembles europeus, entre els quals: Elyma "
                "(Gabriel Garrido), Accademia Bizantina (Ottavio Dantone), Musica Temprana (Adrian Van Der "
                "Spoel), La Quimera (Eduardo Eguez), Biscantores (Luca Colombo), Costanzo Porta (Antonio "
                "Greco) i Chiome d’oro (Pierre-Louis Rétat). Ha cantat en importants festivals europeus de "
                "música antiga com ara: Festival d’Ambronay, Festival Bach de Lausana, Festival de "
                "Saint-Denis, Festival d’Innsbruck, Tage Alter Musik Regensburg, Festival Monteverdi, "
                "Festival Potsdam Sanssouci, Festival La Folia i d’altres, realitzant concerts arreu "
                "d’Europa. El 2010 fa una gira per Llatinoamèrica amb l’Ensemble Elyma i el 2014 presenta "
                "el disc enregistrat amb Musica Temprana, «Misa Criolla and popular devotion in Early "
                "Music», en gira per Holanda. Ha enregistrat per als segells K617, Tactus i Cobra, per a "
                "Radio France, Culturebox i el canal de televisió Arte."
            ),
            (
                "",
                "Ha treballat com a director de diversos grups corals i actualment dirigeix l’ensemble "
                "«Voz Latina» de l’Associazione Latinoamericana di Cremona, dedicat a la interpretació i "
                "la difusió del repertori llatinoamericà, i «I Madrigalisti di Cremona», grup vocal per a "
                "l’estudi i la interpretació del repertori renaixentista europeu. Des del 2013 ensenya "
                "en el marc del seminari «Rencontres Baroques de Montfrin», coordinat per Gabriel Garrido."
            ),
        ],
        "bio_leo": (
            "Leonardo Moreno",
            " - Cantant. Neix a Neuquén, Argentina, el 1984. Des de petit mostra un gran interès per "
            "l’activitat física i l’art. Això el porta a practicar, als 11 anys, gimnàstica artística i "
            "handbol i, simultàniament, a estudiar cant i piano a l’escola de música de Neuquén. De "
            "formació eclèctica, a més de la dansa i l’esport, estudia cant i música amb diversos mestres "
            "i forma part de diversos ensembles, com el Coro Costanzo Porta i el Coro Voz Latina de "
            "Cremona i Del Barrio Trio de Rímini, participant en diversos festivals a Itàlia i a l’estranger "
            "(Montfrin – França / Ratisbona – Alemanya / Ljubljana – Eslovènia). El maig de 2012 apareix "
            "com a coreuta en la producció Monteverdi, Amours Baroques (espectacle de dansa contemporània "
            "amb música en directe del compositor cremonès) juntament amb l’Ensemble Elyma, dirigit pel "
            "Mestre Gabriel Garrido, i la companyia de dansa Vertical Danse, dirigida per Noemi Lapsezon. "
            "En el curs d’aquest projecte, desenvolupat a Ginebra, pren classes de dansa amb Marcela San "
            "Pedro i Renaud Wiser, protagonistes del mateix ballet. Actualment treballa com a professor "
            "de ritmes llatins i com a instructor de Pilates a l’Associazione LatinoAmericana di Cremona "
            "i es perfecciona en Dansa-Teatre com a membre de la companyia Danza in Scena de Milà. "
            "Col·labora com a ballarí amb diverses companyies de dansa a Itàlia i a l’estranger (Faber "
            "Teatro – Cremona / Danza in Scena – Milà / Vertical Danse – Ginebra / Ensemble Elyma – "
            "Montfrin / El Acople – Argentina / Saltimbanco Italiano – Dubai)."
        ),
        "bio_luciana": (
            "Luciana Elizondo",
            " - Va iniciar els seus estudis a l’Escola de Música de la Universitat Nacional de Rosario a "
            "l’Argentina. Ha estudiat viola de gamba amb Juan Manuel Quintana, Rodney Prada, Vittorio "
            "Ghielmi i Guido Balestracci. La seva carrera en la música antiga va començar amb l’ensemble "
            "Promusica Rosario Antiqua, sota la direcció del Mtre. Cristian Hernandez Larguía. El 2005 va "
            "obtenir una beca per prosseguir els estudis a Itàlia. El 2009 va aconseguir el diploma a "
            "l’Accademia Internazionale della Musica de Milà, i el 2012 el Master en Interprétation-Concert "
            "al Conservatori de Ginebra. Col·labora amb Ensemble Elyma, Estro Cromatico, Festino Armonico, "
            "Glossarium, La Cecchina, La Venexiana, Ensemble Européen William Byrd, Magica Lirica i el Coro "
            "Biscantores, amb qui ha actuat a Sud-amèrica i a Europa. En els seus concerts solistes ha "
            "recuperat l’antiga tradició renaixentista de cantar tocant la viola de gamba. Ensenya al "
            "Conservatori Stanislao Giacomantonio de Cosenza i a la Scuola Internazionale Musicale de Milà. "
            "Ha enregistrat per als segells EPSA, K617, Sony i Arcana."
        ),
        "bio_pedro": (
            "Pedro Alcàcer Doria",
            " - Nascut a la Ciutat de Mèxic el 1982, creix en un ambient artístic gràcies al qual des de "
            "molt jove inicia la seva formació musical estudiant Guitarra Jazz amb Francisco Lelo de la Rea "
            "i posteriorment Guitarra Clàssica i composició amb Hector Ramos. Diplomat a l’“Escuela Nacional "
            "de Música”-UNAM de la Ciutat de Mèxic, prossegueix els seus estudis especialitzant-se en el "
            "repertori renaixentista per a Llaüt i Vihuela sota la guia d’Eloy Cruz, Isabelle Villei i "
            "Antonio Corona. El 2006 es trasllada a Barcelona (Espanya), on obté el “título profesional” "
            "en Llaüt i Vihuela amb Xavier Diaz-Latorre i Maike Burgdorf al Conservatori de Música “Isaac "
            "Albéniz” de Girona (Espanya), i posteriorment es diploma en Llaüt a la “Hochschule für Künste” "
            "de Bremen (Alemanya) sota la guia dels Mestres Lee Santana i Joachim Held. Després d’obtenir "
            "el diploma es trasllada a Itàlia, on continua el perfeccionament instrumental amb Evangelina "
            "Mascardi. Desenvolupa activitat concertística amb repertori renaixentista i barroc tant com a "
            "solista com a continuista amb ensembles de música antiga amb directors com Gabriel Garrido, "
            "Rinaldo Alessandrini, Alessandro di Marchi, Marco Mencoboni, Riccardo Doni, Horacio Franco, "
            "Christoph Hammer, Carlos Aranzay, Federico Ferri i Luca Giardini, entre d’altres. Ha actuat en "
            "festivals i cicles de concerts a Itàlia, Alemanya, Espanya, França, Bèlgica, Rep. Txeca, el "
            "Brasil i Mèxic. Actualment viu a Bolonya, on continua el perfeccionament instrumental i "
            "desenvolupa activitat concertística i pedagògica col·laborant amb la Cappella di San Petronio, "
            "el Conservatori, el Museo della Musica, Società Bolognese per la Musica Antica, Sezione Aurea, "
            "Accademia degli Astrusi, Cantar Lontano, Voz Latina, Accademia Arcadia i diversos intèrprets "
            "de l’escena de la música barroca a Europa."
        ),
        "contact": [
            "ASSOCIAZIONE LATINOAMERICANA DI CREMONA",
            "Via Gioconda, 3 - 26100 Cremona, Itàlia | C.F. 93016280195",
            "Tel/Fax: 0372 750775 | Mòbil: 334 3887145",
            "www.alac-cremona.org | E-mail: info@alac-cremona.org | Facebook: ala.cremona",
        ],
    },
    "de": {
        "page_of": "{n} von 6",
        "footer": "Caravelle della musica - ensemble voz latina",
        "cover_title": "Caravelle della musica",
        "cover_subtitle": "El siglo de oro español",
        "cover_ensemble": "ensemble Voz Latina",
        "musicians": [
            ("Maximiliano Baños", "Gesang und Leitung"),
            ("Luciana Elizondo", "Viola da gamba und Gesang"),
            ("Leonardo Moreno", "Perkussion und Gesang"),
            ("Pedro Alcàcer", "Vihuela de mano und Barockgitarre"),
        ],
        "prog_heading": "PROGRAMM",
        "prog_title": "CARAVELLE DELLA MUSICA",
        "prog_subtitle": "El Siglo de Oro español",
        "sections": [
            {
                "title": "POESIE IN MUSIK",
                "items": [
                    ("Con que la lavare", "Cancionero de Upsala (Venedig, 1556) — Anonym"),
                    ("Por la puente Juana", "Cancionero de Turín (16. / 17. Jh.) — Anonym"),
                    ("Ojos pues me desdeñais", "José Marín (1618 – Madrid, 1699)"),
                    ("Recercada octava", '(„Tratado de Glosas“ - Rom, 1553). Diego Ortiz (Toledo, 1510 – Neapel, 1570)'),
                    ('Folia „Yo soy la locura“', "Airs de cours mis en tablature de luth (Paris, 1614) — Henry du Bailly (1590 – 1637)"),
                    ("Pavana I", "Luis de Milán (um 1500 – um 1561)"),
                    ("Ay amargas soledades", "Cancionero de Turín — Anon. — Dichtung von Lope de Vega (Madrid, 1562 – 1635)"),
                    ("Si tus penas no pruebo", "Canciones y Villanescas espirituales (Venedig, 1589) — Francisco Guerrero (Sevilla, 1528 – 1599) — Dichtung von Lope de Vega"),
                ],
            },
            {
                "title": "DIE JUNGFRAU UND DIE PACHAMAMA",
                "items": [
                    ("Hanacpachap", "Ritual Formulario e Institución de Curas (Cuzco, Peru 1631) — Juan Pérez Bocanegra"),
                    ("E la don, don", "Cancionero de Upsala — Anonym"),
                    ('Diferencias sobre „Guardame las vacas“', "Los seys libros del Delfín (Valladolid, 1538) — Luys de Narváez (Granada, 1500 – 1555/1560)"),
                    ("Soberana Maria", "Mateo Romero (Lüttich, um 1575 – 1647)"),
                    ('„La Cancion del Emperador“', 'nach „Mille regretz“ von Josquin Desprez — Luys de Narváez — Los seys libros del Delfín'),
                    ("Cachuas al nacimiento", "Códice Martínez-Compañón (Trujillo, Peru 1782–1785) — Anonym"),
                ],
            },
        ],
        "about_heading": "ÜBER DAS PROGRAMM",
        "about_paragraphs": [
            "Das Siglo de Oro ist der Begriff, der eine Epoche wirtschaftlicher Größe und politischen Ansehens der spanischen katholischen Monarchie bezeichnet, die sich in Wirklichkeit über mehr als ein Jahrhundert erstreckt: allgemein angesetzt zwischen der Entdeckung Amerikas im Jahr 1492 und dem Tod des großen spanischen Schriftstellers Calderón de la Barca im Jahr 1681.",
            "Persönlichkeiten wie Cervantes, Quevedo, Lope de Vega, Calderón oder die mexikanische Dichterin Sor Juana Inés de la Cruz gehören ebenso zu den großen Namen der Weltliteratur wie El Greco oder Velázquez in der Malerei. In der Musik ließen die Volkstradition, die franko-flämische Polyphonie der Musiker Karls V. und der italienische Einfluss einen eigenen Stil entstehen; die verschiedenen Vihuela-Bücher – das spanische Gegenstück zur italienischen Laute – von Milán, Narváez oder Valderrábano im 16. Jahrhundert legen davon Zeugnis ab. Zahlreich sind die in Italien veröffentlichten Sammlungen spanischer Musik und Traktate, wie der Cancionero de Upsala in Venedig und der Cancionero de Turín (Liederbuch von Turin). In den hispanoamerikanischen Gebieten erblühte die Musik Ende des 16. Jahrhunderts und begann, ihre eigene Sprache zu schaffen – mit den ersten Musikstücken in indigener Sprache und der Entwicklung des Villancico, das durch seinen volkstümlichen Charakter zum Träger der kulturellen Verflechtung wurde.",
            "Die Übernahme des Kults der Jungfrau Maria durch die indigenen Völker kann – weit mehr als ein Akt der Aufzwingung und Unterwerfung – als Möglichkeit betrachtet werden, angesichts des unaufhaltsamen Vordringens der spanischen «Conquistadores» den Kult der Pachamama (der Mutter Erde) weiterzuführen.",
            "Ein Beispiel für alle ist Hanacpachap, das älteste in der Neuen Welt veröffentlichte polyphone Stück, erschienen 1631 in Cuzco, Peru. Dieser Marienhymnus stellt das vollkommenste Beispiel für die Begegnung und Verschmelzung zweier Kulturen dar, aus der das amerikanische musikalische mestizaje (Mischkultur) hervorgeht. Darin lassen sich Bäume, Früchte, Gestirne und Sterne entlang zweier paralleler Spuren lesen: einerseits als Symbole der Jungfrau „Stella Maris“ und der heilbringenden Frucht, die sie trägt, andererseits als Elemente, die mit dem alten Kult der Pachamama, der Mutter Erde, im Einklang stehen.",
            "Das Programm gliedert sich in zwei Teile: Der erste widmet sich der engen Beziehung zwischen Dichtung und Musik dieser Epoche, der zweite der Jungfrau Maria, Gegenstand einer Verehrung, die die Begegnung zwischen Alter und Neuer Welt ermöglichte.",
        ],
        "ensemble_lead": "DAS ENSEMBLE VOZ LATINA",
        "ensemble_bio": (
            " entstand 2011 in Cremona auf Initiative der argentinischen Musiker Maximiliano Baños "
            "(Gesang) und Luciana Elizondo (Viola da gamba). Die Gruppe widmet sich dem Studium und "
            "der Vertiefung des italienischen und spanischen Musikrepertoires des 17. und 18. "
            "Jahrhunderts sowie insbesondere des lateinamerikanischen Barocks und leistet damit einen "
            "Beitrag zur Wiederentdeckung und Pflege seines musikalischen Erbes. Die Musiker des "
            "Ensembles stammen aus verschiedenen Ländern Europas und Lateinamerikas und haben Konzerte "
            "in Italien, Frankreich, Slowenien und Argentinien gegeben. Das Ensemble Voz Latina wirkt "
            "mit Unterstützung der Associazione Latinoamericana di Cremona, deren Engagement auf der "
            "Verbreitung der lateinamerikanischen Kultur, Geschichte und Gegenwart, der künstlerischen "
            "Entwicklung und der internationalen Zusammenarbeit beruht."
        ),
        "bio_max": [
            (
                "Maximiliano Baños",
                " - Geboren in Argentinien, begann er seine Ausbildung im Alter von 10 Jahren mit Klavier "
                "und später Chorleitung. 2006 trat er in die Kunstfakultät von Rosario (Argentinien) ein, "
                "wo er eine Laufbahn im lyrischen Gesang als Bariton einschlug. 2010 zog er nach Europa "
                "und wurde festes Mitglied des Ensemble Elyma unter der Leitung von Maestro Gabriel "
                "Garrido, mit dem er bis heute eine kontinuierliche Weiterbildung in lateinamerikanischer "
                "und europäischer Alter Musik absolviert. Als Countertenor perfektionierte er sich am "
                "Conservatoire National de Musique et de Danse in Lyon (Frankreich) bei Marie Claude "
                "Vallin, an der Civica Scuola di Milano bei Roberto Balconi sowie derzeit bei Rosa "
                "Dominguez (Dozentin an der Schola Cantorum Basiliensis)."
            ),
            (
                "",
                "Er arbeitet als Solist mit verschiedenen europäischen Ensembles zusammen, darunter: Elyma "
                "(Gabriel Garrido), Accademia Bizantina (Ottavio Dantone), Musica Temprana (Adrian Van Der "
                "Spoel), La Quimera (Eduardo Eguez), Biscantores (Luca Colombo), Costanzo Porta (Antonio "
                "Greco) und Chiome d’oro (Pierre-Louis Rétat). Er sang bei bedeutenden europäischen "
                "Festivals für Alte Musik wie dem Festival d’Ambronay, Festival Bach de Lausanne, Festival "
                "de Saint-Denis, den Innsbrucker Festwochen der Alten Musik, den Tagen Alter Musik "
                "Regensburg, dem Festival Monteverdi, den Musikfestspielen Potsdam Sanssouci, dem Festival "
                "La Folia u. a. und gab Konzerte in ganz Europa. 2010 unternahm er mit dem Ensemble Elyma "
                "eine Lateinamerika-Tournee, und 2014 präsentierte er die mit Musica Temprana eingespielte "
                "CD «Misa Criolla and popular devotion in Early Music» auf einer Tournee durch die "
                "Niederlande. Er nahm für die Labels K617, Tactus und Cobra sowie für Radio France, "
                "Culturebox und den Fernsehsender Arte auf."
            ),
            (
                "",
                "Er wirkte als Leiter verschiedener Chorgruppen und leitet derzeit das Ensemble «Voz "
                "Latina» der Associazione Latinoamericana di Cremona, das sich der Interpretation und "
                "Verbreitung des lateinamerikanischen Repertoires widmet, sowie «I Madrigalisti di "
                "Cremona», ein Vokalensemble für das Studium und die Aufführung des europäischen "
                "Renaissancerepertoires. Seit 2013 unterrichtet er im Rahmen des von Gabriel Garrido "
                "koordinierten Seminars «Rencontres Baroques de Montfrin»."
            ),
        ],
        "bio_leo": (
            "Leonardo Moreno",
            " - Sänger. Geboren 1984 in Neuquén, Argentinien. Schon von Kindheit an zeigte er großes "
            "Interesse an körperlicher Bewegung und Kunst. Dies führte ihn im Alter von 11 Jahren zum "
            "Kunstturnen und Handball, während er gleichzeitig Gesang und Klavier an der Musikschule von "
            "Neuquén studierte. Mit seiner vielseitigen Ausbildung neben Tanz und Sport studierte er "
            "Gesang und Musik bei verschiedenen Lehrern und wirkte in mehreren Ensembles mit, darunter "
            "Coro Costanzo Porta und Coro Voz Latina aus Cremona sowie Del Barrio Trio aus Rimini, und "
            "nahm an verschiedenen Festivals in Italien und im Ausland teil (Montfrin – Frankreich / "
            "Regensburg – Deutschland / Ljubljana – Slowenien). Im Mai 2012 trat er als Chorsänger in "
            "der Produktion Monteverdi, Amours Baroques (zeitgenössisches Tanztheater mit Live-Musik "
            "des Cremoneser Komponisten) gemeinsam mit dem Ensemble Elyma unter der Leitung von Maestro "
            "Gabriel Garrido und der Tanzkompanie Vertical Danse unter Noemi Lapsezon auf. Im Rahmen "
            "dieses in Genf durchgeführten Projekts nahm er Tanzunterricht bei Marcela San Pedro und "
            "Renaud Wiser, den Protagonisten des Balletts. Derzeit arbeitet er als Lehrer für "
            "lateinamerikanische Rhythmen und Pilates-Trainer an der Associazione LatinoAmericana di "
            "Cremona und vertieft seine Ausbildung im Tanztheater als Mitglied der Kompanie Danza in "
            "Scena in Mailand. Als Tänzer arbeitet er mit verschiedenen Tanzkompanien in Italien und "
            "im Ausland zusammen (Faber Teatro – Cremona / Danza in Scena – Mailand / Vertical Danse – "
            "Genf / Ensemble Elyma – Montfrin / El Acople – Argentinien / Saltimbanco Italiano – Dubai)."
        ),
        "bio_luciana": (
            "Luciana Elizondo",
            " - Sie begann ihre Studien an der Musikschule der Nationalen Universität Rosario in "
            "Argentinien. Sie studierte Viola da gamba bei Juan Manuel Quintana, Rodney Prada, Vittorio "
            "Ghielmi und Guido Balestracci. Ihre Laufbahn in der Alten Musik begann im Ensemble Promusica "
            "Rosario Antiqua unter der Leitung von Maestro Cristian Hernandez Larguía. 2005 erhielt sie "
            "ein Stipendium zur Fortsetzung ihrer Studien in Italien. 2009 erwarb sie ihr Diplom an der "
            "Accademia Internazionale della Musica in Mailand und 2012 den Master en Interprétation-"
            "Concert am Konservatorium Genf. Sie arbeitet mit Ensemble Elyma, Estro Cromatico, Festino "
            "Armonico, Glossarium, La Cecchina, La Venexiana, Ensemble Européen William Byrd, Magica "
            "Lirica und dem Coro Biscantores zusammen, mit denen sie in Südamerika und Europa aufgetreten "
            "ist. In ihren Solokonzerten hat sie die alte Renaissancetradition wiederbelebt, zur eigenen "
            "Begleitung auf der Viola da gamba zu singen. Sie unterrichtet am Konservatorium Stanislao "
            "Giacomantonio in Cosenza und an der Scuola Internazionale Musicale in Mailand. Sie nahm für "
            "die Labels EPSA, K617, Sony und Arcana auf."
        ),
        "bio_pedro": (
            "Pedro Alcàcer Doria",
            " - Geboren 1982 in Mexiko-Stadt, wuchs er in einem künstlerischen Umfeld auf, dank dessen er "
            "schon sehr jung seine musikalische Ausbildung mit Jazzgitarre bei Francisco Lelo de la Rea "
            "und anschließend Klassischer Gitarre und Komposition bei Hector Ramos begann. Nach seinem "
            "Diplom an der „Escuela Nacional de Música“-UNAM in Mexiko-Stadt setzte er seine Studien fort "
            "und spezialisierte sich unter der Leitung von Eloy Cruz, Isabelle Villei und Antonio Corona "
            "auf das Renaissancerepertoire für Laute und Vihuela. 2006 zog er nach Barcelona (Spanien), wo "
            "er am Konservatorium „Isaac Albéniz“ in Girona (Spanien) bei Xavier Diaz-Latorre und Maike "
            "Burgdorf den „título profesional“ in Laute und Vihuela erwarb, und anschließend an der "
            "Hochschule für Künste Bremen (Deutschland) bei Lee Santana und Joachim Held sein Lautendiplom "
            "absolvierte. Nach dem Diplom zog er nach Italien, wo er seine instrumentale Weiterbildung bei "
            "Evangelina Mascardi fortsetzte. Er entfaltet eine rege Konzerttätigkeit mit Renaissance- und "
            "Barockrepertoire sowohl als Solist als auch als Continuospieler in Alte-Musik-Ensembles unter "
            "Dirigenten wie Gabriel Garrido, Rinaldo Alessandrini, Alessandro di Marchi, Marco Mencoboni, "
            "Riccardo Doni, Horacio Franco, Christoph Hammer, Carlos Aranzay, Federico Ferri und Luca "
            "Giardini u. a. Er trat bei Festivals und Konzertreihen in Italien, Deutschland, Spanien, "
            "Frankreich, Belgien, Tschechien, Brasilien und Mexiko auf. Derzeit lebt er in Bologna, wo er "
            "seine instrumentale Perfektionierung fortsetzt und eine Konzert- und Lehrtätigkeit in "
            "Zusammenarbeit mit der Cappella di San Petronio, dem Konservatorium, dem Musikmuseum, der "
            "Società Bolognese per la Musica Antica, Sezione Aurea, Accademia degli Astrusi, Cantar "
            "Lontano, Voz Latina, Accademia Arcadia sowie verschiedenen Interpreten der europäischen "
            "Barockmusikszene ausübt."
        ),
        "contact": [
            "ASSOCIAZIONE LATINOAMERICANA DI CREMONA",
            "Via Gioconda, 3 - 26100 Cremona, Italien | C.F. 93016280195",
            "Tel/Fax: 0372 750775 | Mobil: 334 3887145",
            "www.alac-cremona.org | E-mail: info@alac-cremona.org | Facebook: ala.cremona",
        ],
    },
}


def header_html(d: dict, page_num: int) -> str:
    label = d["page_of"].format(n=page_num)
    return f"""
    <div class="page-header">
      <div class="page-num">{label}</div>
      <div class="top-rule"></div>
    </div>"""


def footer_html(d: dict) -> str:
    return f"""
    <div class="page-footer">
      <div class="bottom-rule"></div>
      <div class="footer-label">{d["footer"]}</div>
    </div>"""


def build_html(lang: str) -> str:
    d = DATA[lang]
    woodcut = img_b64("cover-woodcut.png")
    ensemble_img = img_b64("ensemble-photo.png")

    musicians_html = "".join(
        f'<div class="musician"><div class="musician-name">{name}</div>'
        f'<div class="musician-role">{role}</div></div>'
        for name, role in d["musicians"]
    )

    prog_rows = []
    for sec in d["sections"]:
        prog_rows.append(
            f'<tr class="sec-row"><td colspan="2"><span class="sec-label">{sec["title"]}</span></td></tr>'
        )
        for idx, (piece, source) in enumerate(sec["items"]):
            row_cls = "alt" if idx % 2 == 0 else "plain"
            prog_rows.append(
                f'<tr class="item-row {row_cls}">'
                f'<td class="col-piece"><span class="bullet">•</span><span>{piece}</span></td>'
                f'<td class="col-source">{source}</td>'
                f"</tr>"
            )
    prog_table_html = "\n".join(prog_rows)

    about_html = "\n".join(f"<p>{p}</p>" for p in d["about_paragraphs"])

    max_html = "\n".join(
        f'<p><strong>{lead}</strong>{body}</p>' if lead else f"<p>{body}</p>"
        for lead, body in d["bio_max"]
    )
    leo_lead, leo_body = d["bio_leo"]
    luc_lead, luc_body = d["bio_luciana"]
    ped_lead, ped_body = d["bio_pedro"]

    contact_html = "<br>".join(
        f'<span class="contact-org">{line}</span>' if i == 0 else line
        for i, line in enumerate(d["contact"])
    )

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

  /* Header & Footer (faithful to original PDF) */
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
    margin-bottom: 2.5mm;
  }}
  .footer-label {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12pt;
    font-weight: 700;
    color: #3c434a;
    letter-spacing: 0.01em;
  }}

  /* PAGE 1: COVER */
  .cover-body {{
    align-items: center;
    justify-content: flex-start;
    padding-top: 2mm;
  }}
  .woodcut-frame {{
    width: 162mm;
    border: 0.9pt solid #2f353b;
    padding: 2mm;
    background: #ffffff;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
  }}
  .woodcut-frame img {{
    display: block;
    width: 100%;
    height: auto;
  }}
  .cover-title {{
    font-family: 'Raleway', sans-serif;
    font-weight: 200;
    font-size: 32pt;
    letter-spacing: 0.03em;
    color: #2c343c;
    margin-top: 9mm;
    margin-bottom: 4.5mm;
    text-align: center;
  }}
  .cover-subtitle {{
    font-size: 12.5pt;
    font-weight: 400;
    color: {TEXT};
    text-align: center;
    margin-bottom: 1.8mm;
  }}
  .cover-ensemble {{
    font-size: 12pt;
    font-style: italic;
    font-weight: 400;
    color: #333a42;
    text-align: center;
    margin-bottom: 9mm;
  }}
  .musicians-list {{
    text-align: center;
    display: flex;
    flex-direction: column;
    gap: 3.4mm;
  }}
  .musician-name {{
    font-size: 10pt;
    font-weight: 700;
    color: #1a2026;
    margin-bottom: 0.6mm;
  }}
  .musician-role {{
    font-size: 9.5pt;
    font-style: italic;
    font-weight: 400;
    color: #3b444d;
  }}

  /* PAGE 2: PROGRAMME */
  .prog-body {{
    justify-content: flex-start;
    padding-top: 4mm;
  }}
  .prog-header {{
    text-align: center;
    margin-bottom: 5mm;
  }}
  .prog-heading {{
    font-family: 'Raleway', sans-serif;
    font-weight: 300;
    font-size: 19pt;
    letter-spacing: 0.08em;
    color: #2f3740;
    margin-bottom: 2.2mm;
  }}
  .prog-title {{
    font-size: 12pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #1c2228;
    display: inline-block;
    border-bottom: 1.2pt solid #1c2228;
    padding-bottom: 0.6mm;
    margin-bottom: 2.2mm;
  }}
  .prog-subtitle {{
    font-size: 11.5pt;
    font-style: italic;
    color: #3b444d;
  }}
  .prog-table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 1mm;
  }}
  .prog-table td {{
    vertical-align: top;
  }}
  .sec-row td {{
    padding: 4mm 2mm 2mm 1mm;
    border-bottom: 0.8pt solid #8a98a6;
  }}
  .sec-row:first-child td {{
    padding-top: 1.5mm;
  }}
  .sec-label {{
    font-size: 10.5pt;
    font-weight: 500;
    letter-spacing: 0.05em;
    color: #2c343c;
    border-bottom: 0.8pt solid #3c444d;
    padding-bottom: 0.4mm;
  }}
  .item-row td {{
    padding: 2.25mm 2.8mm;
    border-bottom: 0.65pt dotted {RULE_DOTTED};
    line-height: 1.32;
  }}
  .item-row.alt td {{
    background: {ROW_ALT};
  }}
  .col-piece {{
    width: 48%;
    font-size: 9.6pt;
    font-weight: 700;
    color: #1c2228;
    border-right: 0.5pt solid #dde3e9;
  }}
  .col-piece .bullet {{
    display: inline-block;
    width: 3.5mm;
    color: {ACCENT};
    font-weight: 700;
  }}
  .col-source {{
    width: 52%;
    font-size: 8.8pt;
    font-weight: 400;
    color: #2f3740;
  }}

  /* PAGE 3: IN MERITO AL PROGRAMMA */
  .about-body {{
    padding-top: 11mm;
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
    margin-bottom: 7mm;
  }}
  .about-prose {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12.1pt;
    line-height: 1.54;
    color: #1f252b;
    text-align: justify;
    hyphens: auto;
  }}
  .about-prose p {{
    margin-bottom: 5mm;
  }}

  /* PAGE 4: ENSEMBLE PHOTO & BIO */
  .ensemble-body {{
    align-items: center;
    justify-content: flex-start;
    padding-top: 16mm;
  }}
  .ensemble-photo-wrap {{
    width: 158mm;
    margin-bottom: 8.5mm;
    box-shadow: 0 2px 10px rgba(0, 0, 0, 0.12);
  }}
  .ensemble-photo-wrap img {{
    display: block;
    width: 100%;
    height: auto;
  }}
  .ensemble-bio {{
    width: 154mm;
    font-family: 'Raleway', sans-serif;
    font-size: 10.6pt;
    line-height: 1.62;
    color: #1f252b;
    text-align: center;
  }}
  .ensemble-bio strong {{
    font-weight: 700;
    letter-spacing: 0.02em;
    color: #141a20;
  }}

  /* PAGES 5 & 6: BIOGRAPHIES */
  .bios-body {{
    padding-top: 7mm;
    justify-content: space-between;
  }}
  .bios-stack {{
    display: flex;
    flex-direction: column;
    gap: 6mm;
  }}
  .bio-block {{
    font-family: 'Raleway', sans-serif;
    font-size: 9.25pt;
    line-height: 1.49;
    color: #20262c;
    text-align: justify;
    hyphens: auto;
  }}
  .bio-block p {{
    margin-bottom: 3.6mm;
  }}
  .bio-block p:last-child {{
    margin-bottom: 0;
  }}
  .bio-block strong {{
    font-weight: 700;
    color: #141a20;
  }}

  .contact-block {{
    text-align: right;
    font-family: 'Raleway', sans-serif;
    font-size: 8.8pt;
    line-height: 1.55;
    color: #262e36;
    margin-top: 5mm;
    padding-top: 3mm;
  }}
  .contact-org {{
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
  {header_html(d, 1)}
  <div class="page-body cover-body">
    <div class="woodcut-frame">
      <img src="{woodcut}" alt="Caravelle della musica — Narváez woodcut">
    </div>
    <h1 class="cover-title">{d["cover_title"]}</h1>
    <div class="cover-subtitle">{d["cover_subtitle"]}</div>
    <div class="cover-ensemble">{d["cover_ensemble"]}</div>
    <div class="musicians-list">
      {musicians_html}
    </div>
  </div>
  {footer_html(d)}
</section>

<!-- PAGE 2: PROGRAMME -->
<section class="page">
  {header_html(d, 2)}
  <div class="page-body prog-body">
    <div class="prog-header">
      <div class="prog-heading">{d["prog_heading"]}</div>
      <div><span class="prog-title">{d["prog_title"]}</span></div>
      <div class="prog-subtitle">{d["prog_subtitle"]}</div>
    </div>
    <table class="prog-table">
      {prog_table_html}
    </table>
  </div>
  {footer_html(d)}
</section>

<!-- PAGE 3: IN MERITO AL PROGRAMMA -->
<section class="page">
  {header_html(d, 3)}
  <div class="page-body about-body">
    <div><h2 class="about-heading">{d["about_heading"]}</h2></div>
    <div class="about-prose">
      {about_html}
    </div>
  </div>
  {footer_html(d)}
</section>

<!-- PAGE 4: ENSEMBLE -->
<section class="page">
  {header_html(d, 4)}
  <div class="page-body ensemble-body">
    <div class="ensemble-photo-wrap">
      <img src="{ensemble_img}" alt="Ensemble Voz Latina">
    </div>
    <p class="ensemble-bio"><strong>{d["ensemble_lead"]}</strong>{d["ensemble_bio"]}</p>
  </div>
  {footer_html(d)}
</section>

<!-- PAGE 5: BIOS 1 & 2 -->
<section class="page">
  {header_html(d, 5)}
  <div class="page-body bios-body">
    <div class="bios-stack">
      <div class="bio-block">
        {max_html}
      </div>
      <div class="bio-block">
        <p><strong>{leo_lead}</strong>{leo_body}</p>
      </div>
    </div>
  </div>
  {footer_html(d)}
</section>

<!-- PAGE 6: BIOS 3 & 4 + CONTACT -->
<section class="page">
  {header_html(d, 6)}
  <div class="page-body bios-body">
    <div class="bios-stack">
      <div class="bio-block">
        <p><strong>{luc_lead}</strong>{luc_body}</p>
      </div>
      <div class="bio-block">
        <p><strong>{ped_lead}</strong>{ped_body}</p>
      </div>
    </div>
    <div class="contact-block">
      {contact_html}
    </div>
  </div>
  {footer_html(d)}
</section>

</body>
</html>
"""


async def main() -> None:
    STATIC_PDF_DIR.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(headless=True, channel="chrome")
        except Exception:
            browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        for lang in LANGUAGES:
            html = build_html(lang)
            html_path = OUT / f"caravelle-della-musica_{lang}.html"
            html_path.write_text(html, encoding="utf-8")

            pdf_path = STATIC_PDF_DIR / f"caravelle-della-musica_{lang}.pdf"
            await page.goto(f"file://{html_path.resolve()}", wait_until="networkidle")
            await page.evaluate("() => document.fonts.ready")
            await page.wait_for_timeout(300)
            await page.pdf(
                path=str(pdf_path),
                format="A4",
                landscape=False,
                print_background=True,
                display_header_footer=False,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            )
            print(f"Generated {pdf_path.name} ({pdf_path.stat().st_size // 1024} KB)")
        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
