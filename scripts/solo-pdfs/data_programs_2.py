"""
Solo programme definitions (Part 2 of 2):
  4. tanyer-de-gala          (from Proposte Italiano/solo/TanyerdeGala-Italiano.pdf)
  5. tres-territorios        (from Proposte Italiano/solo/Programma concerto tre territori.pdf)
  6. una-storia-fra-le-corde (from Proposte Italiano/solo/Palcacer-dallavihalchit.pdf)
"""


def _tanyer_sections(
    vih_sec: str, guit_sec: str, ven: str, sev: str, val: str, vall: str, zar: str, found_mx: str
) -> list:
    return [
        {
            "title": vih_sec,
            "items": [
                ("Ricercar 3", f"Francesco Canova da Milano — Intabulatura de lauto ({ven}, 1546)"),
                ("Fantasia para desenvolver las manos", f"Alonso de Mudarra — Tres libros de música en cifras ({sev}, 1546)"),
                ("Fantasia 2", f"Luys Milán — El Maestro ({val}, 1536)"),
                ("Ricercar 3", f"Marco dall’Aquila — Intabulatura de lauto ({ven}, 1546)"),
                ("Mille regretz", f"Luys de Narváez — Los seys libros del Delfín ({vall}, 1538)"),
                ("Pavana 4", f"Luys Milán — El Maestro ({val}, 1536)"),
                ("Romanesca", f"Alonso de Mudarra — Tres libros de música en cifras ({sev}, 1546)"),
                ("Por otra parte / Romanesca", f"Luys de Narváez — Los seys libros del Delfín ({vall}, 1538)"),
                ("Fantasia 33", f"Francesco Canova da Milano — Intabulatura de lauto ({ven}, 1546)"),
                ("Baxa de contrapunto", f"Luys de Narváez — Los seys libros del Delfín ({vall}, 1538)"),
                ("Fantasia 7 · Fantasia 7 (2do tono) · Guárdame las vacas", f"Luys de Narváez — Los seys libros del Delfín ({vall}, 1538)"),
            ],
        },
        {
            "title": guit_sec,
            "items": [
                ("Fandango", f"Santiago de Murcia — Códice Saldívar ({found_mx})"),
                ("Pasacalle sobre la D", f"Gaspar Sanz — Instrucción de música sobre la guitarra ({zar}, 1674)"),
                ("Tarantella", f"Santiago de Murcia — Códice Saldívar ({found_mx})"),
                ("Pavana por la D", f"Gaspar Sanz — Instrucción de música sobre la guitarra ({zar}, 1674)"),
                ("Folias Españolas", f"Santiago de Murcia — Códice Saldívar ({found_mx})"),
                ("Canario", f"Gaspar Sanz — Instrucción de música sobre la guitarra ({zar}, 1674)"),
            ],
        },
    ]


def _tres_territorios_sections(
    guit_sec: str, tiorba_sec: str, zar: str, found_mx: str, bol: str, mod: str
) -> list:
    return [
        {
            "title": guit_sec,
            "items": [
                ("Fandango", f"Santiago de Murcia — Códice Saldívar ({found_mx})"),
                ("Pavana por la D", f"Gaspar Sanz — Instrucción de música sobre la guitarra ({zar}, 1674)"),
                ("Pasacalle sobre la D", f"Gaspar Sanz — Instrucción de música sobre la guitarra ({zar}, 1674)"),
                ("Tarantella", f"Santiago de Murcia — Códice Saldívar ({found_mx})"),
                ("Folias Españolas", f"Santiago de Murcia — Códice Saldívar ({found_mx})"),
            ],
        },
        {
            "title": tiorba_sec,
            "items": [
                ("Toccata V", f"Alessandro Piccinini — Intavolatura di liuto, et di chitarrone ({bol}, 1623)"),
                ("Corrente", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Gagliarda", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Toccata cromatica", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Folia", f"Bellerofonte Castaldi — Capricci a 2 stromenti, cioè tiorba e tiorbino ({mod}, 1622)"),
                ("Toccata VIII", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Partite su l’Alemana", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Partite su la Romanesca", f"Alessandro Piccinini ({bol}, 1623)"),
            ],
        },
    ]


def _una_storia_sections(
    vih_sec: str, lute_sec: str, chit_sec: str, sev: str, vall: str, val: str, ven: str, bol: str, bologna_note: str
) -> list:
    return [
        {
            "title": vih_sec,
            "items": [
                ("Fantasia para desenvolver las manos", f"Alonso de Mudarra — Tres libros de música en cifras ({sev}, 1546)"),
                ("Fantasia del quarto tono", f"Alonso de Mudarra ({sev}, 1546)"),
                ("Mille regretz", f"Luys de Narváez — Los seys libros del Delfín ({vall}, 1538)"),
                ("Pavana 4", f"Luys Milán — El Maestro ({val}, 1536)"),
                ("Romanesca", f"Alonso de Mudarra ({sev}, 1546)"),
                ("Soneto lombardo", f"Enríquez de Valderrábano — Silva de sirenas ({vall}, 1547)"),
                ("Baxa de contrapunto", f"Luys de Narváez ({vall}, 1538)"),
                ("Fantasía I (4to libro) · Benedictus (de Josquin)", f"Luys de Narváez ({vall}, 1538)"),
            ],
        },
        {
            "title": lute_sec,
            "items": [
                ("Toccata de l’autore", f"Giovanni Antonio Terzi — Libro di intavolatura di Liuto ({ven}, 1599; {bologna_note})"),
                ("Balletto Francese", f"Giovanni Antonio Terzi ({ven}, 1599)"),
                ("Ballo alemano", f"Giovanni Antonio Terzi ({ven}, 1599)"),
                ("Passamezo per duro", f"Giovanni Antonio Terzi ({ven}, 1599)"),
            ],
        },
        {
            "title": chit_sec,
            "items": [
                ("Toccata, corrente e gagliarda in sol maggiore", f"Alessandro Piccinini — Libro di intavolatura di Liuto et di chitarrone ({bol}, 1623)"),
                ("Toccata in sol minore", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Partite sopra quest’aria francese detta l’Alemana", f"Alessandro Piccinini ({bol}, 1623)"),
                ("Partite sopra la fola aria romanesca", f"Alessandro Piccinini ({bol}, 1623)"),
            ],
        },
    ]


PROGRAMS_PART_2 = [
    {
        "slug": "tanyer-de-gala",
        "asset": "tanyer-de-gala.jpg",
        "web_image": "/images/programs/tanyerdegala.avif",
        "weight": 4,
        "langs": {
            "it": {
                "title": "Tanyer de gala",
                "subtitle": "Vihuela de mano e Chitarra barocca nel Siglo de Oro spagnolo",
                "description": "Vihuela e chitarra barocca nel Siglo de Oro spagnolo",
                "instruments": "Vihuela de mano e Chitarra barocca",
                "footer": "Tanyer de gala - Pedro Alcàcer",
                "sections": _tanyer_sections(
                    "VIHUELA DE MANO", "CHITARRA BAROCCA",
                    "Venezia", "Siviglia", "Valencia", "Valladolid", "Saragozza", "ca. 1730, Guanajuato, Messico"
                ),
                "about_paragraphs": [
                    "Il secolo XVI è considerato il «periodo d’oro» della polifonia vocale: le opere di Willaert, Lassus e Palestrina sono testimonianze inequivocabili dello splendore artistico dell’epoca. Nella Penisola Iberica si susseguirono generazioni di compositori di altissimo livello quali Morales, Guerrero e Victoria, il cui successo internazionale testimonia una ricchezza culturale da cui derivano gli scritti di Garcilaso de la Vega e Juan de la Cruz, la creatività di Miguel de Cervantes e i dipinti di El Greco. Senza dubbio il repertorio per vihuela deve essere considerato uno dei gioielli del Rinascimento musicale ispanico.",
                    "La vihuela de mano, sviluppata probabilmente a partire dalla vihuela de arco, è lo strumento solista più emblematico e rappresentativo del Siglo de Oro, anche se la sua storia si sviluppa lungo un arco temporale relativamente breve: non si conserva infatti nessun testimone del repertorio specifico per vihuela precedente alla prima metà del Cinquecento, mentre già all’alba del XVII secolo lo strumento iniziò a essere abbandonato in favore della chitarra.",
                    "Fra i tañedores (suonatori di vihuela) si trovavano musicisti professionisti e dilettanti, figure legate tanto alla nobiltà quanto al clero e alla borghesia. Confermano questa diversità gli scarsi dettagli biografici dei vihuelistas conosciuti: Luys de Milán — cortigiano di spirito umanista residente a Valencia —, Alonso Mudarra — canonico dell’imponente cattedrale di Siviglia — e Diego Pisador — amministratore della città di Salamanca e tañedor dilettante.",
                    "Nonostante le sensibili differenze tra vihuela e liuto — lo strumento a corde pizzicate più diffuso nel Rinascimento — i due repertori sono interscambiabili da un punto di vista pratico (circostanza documentata anche dalle fonti storiche), dato che entrambi utilizzano lo stesso schema intervallare per l’accordatura e impiegano la «tablatura», un sistema pratico di notazione che indica dove collocare le dita sullo strumento, a differenza della partitura che riporta invece le note da eseguire. L’evoluzione del repertorio di entrambi gli strumenti è stata determinata da una trasformazione avvenuta alla fine del XV secolo: la sostituzione del plettro con la pratica di pizzicare con le dita, così da facilitare la realizzazione di un linguaggio polifonico e contrappuntistico vicino a quello tipico della musica vocale del periodo.",
                    "Composte da autori italiani, le opere per liuto che dialogano all’interno del programma mettono in risalto il forte legame fra i due repertori e sono essenziali per la comprensione della letteratura per vihuela e della realtà culturale della Penisola Iberica. I legami fra le due culture si rafforzarono ai tempi della conquista della Sardegna e di Napoli ad opera di Alfonso «il Magnanimo» (1393–1458) e durante il papato del valenzano Rodrigo Borgia (1492–1503), e sono testimoniati dalla Calata alla Spagnola di Joan Ambrosio Dalza, stampata a Venezia nel 1508.",
                    "Il nucleo principale del repertorio per vihuela è formato da sette volumi, impressi fra il 1536 e il 1576 nelle città più importanti del Regno di Castiglia e della Corona Catalano-Aragonese. In realtà ciò che è arrivato fino a noi costituisce solo una piccola parte dell’effettivo repertorio: come è accaduto per tanta musica del passato, la maggior parte delle composizioni per questo strumento non furono mai trascritte o date alle stampe poiché, per la prassi esecutiva del tempo, anche la musica per vihuela era legata soprattutto all’improvvisazione e raramente veniva messa sul foglio. Ma il poco che resta è comunque sufficiente a raccontarci di una civiltà musicale raffinatissima, unione forse inarrivabile di sapienza contrappuntistica e raffinata dolcezza melodica.",
                ],
                "about_author": "Sergi Zauner — Barcellona, 2010",
            },
            "en": {
                "title": "Tanyer de gala",
                "subtitle": "Vihuela de mano and Baroque Guitar in the Spanish Golden Age",
                "description": "Vihuela and Baroque guitar in the Spanish Golden Age",
                "instruments": "Vihuela de mano and Baroque Guitar",
                "footer": "Tanyer de gala - Pedro Alcàcer",
                "sections": _tanyer_sections(
                    "VIHUELA DE MANO", "BAROQUE GUITAR",
                    "Venice", "Seville", "Valencia", "Valladolid", "Zaragoza", "ca. 1730, Guanajuato, Mexico"
                ),
                "about_paragraphs": [
                    "The 16th century is considered the “golden age” of vocal polyphony: the works of Willaert, Lassus, and Palestrina stand as unmistakable testimony to the artistic splendour of the era. On the Iberian Peninsula, generations of composers of the highest calibre followed one another — Morales, Guerrero, and Victoria — whose international acclaim reflects a cultural richness that also produced the writings of Garcilaso de la Vega and San Juan de la Cruz, the genius of Miguel de Cervantes, and the paintings of El Greco. Without question, the vihuela repertoire must be counted among the jewels of the Hispanic musical Renaissance.",
                    "The vihuela de mano, probably developed from the bowed vihuela de arco, is the most emblematic solo instrument of the Siglo de Oro, even though its flowering unfolded over a relatively brief span: no dedicated repertoire survives from before the first half of the 16th century, and already at the dawn of the 17th century the instrument began to be superseded by the Baroque guitar.",
                    "Among the tañedores (vihuela players) were both professional and amateur musicians linked equally to the nobility, the clergy, and the urban bourgeoisie. The sparse biographical records of the known vihuelistas confirm this diversity: Luys de Milán, a humanist courtier in Valencia; Alonso Mudarra, canon of the imposing cathedral of Seville; and Diego Pisador, municipal administrator of Salamanca and amateur tañedor.",
                    "Despite the notable physical differences between the vihuela and the lute — the most widespread plucked instrument of the Renaissance — their repertoires are practically interchangeable (a fact documented in historical sources), as both share the same intervallic tuning and employ tablature, a practical notation showing where to place the fingers on the fingerboard rather than abstract pitches. The evolution of both repertoires was shaped by a decisive transformation at the end of the 15th century: replacing the plectrum with finger-plucking, enabling a polyphonic and contrapuntal language close to the vocal music of the period.",
                    "Written by Italian masters, the lute works woven into the programme highlight the close bond between the two repertoires and are essential to understanding both vihuela literature and Iberian cultural life. Ties between the two cultures deepened with the conquest of Sardinia and Naples by Alfonso “the Magnanimous” (1393–1458) and during the papacy of the Valencian Rodrigo Borgia (1492–1503), as attested by Joan Ambrosio Dalza’s Calata alla Spagnola, printed in Venice in 1508.",
                    "The core of the vihuela repertoire consists of seven printed volumes published between 1536 and 1576 in the major cities of the Kingdom of Castile and the Crown of Aragon. In truth, what has come down to us represents only a small fraction of the repertoire actually played: as with so much early music, most compositions were never written down or printed because, in keeping with the performance practice of the age, vihuela music was rooted above all in improvisation. Yet the little that survives is more than enough to reveal a supremely refined musical civilization, an almost unrivalled union of contrapuntal mastery and delicate melodic sweetness.",
                ],
                "about_author": "Sergi Zauner — Barcelona, 2010",
            },
            "es": {
                "title": "Tanyer de gala",
                "subtitle": "Vihuela de mano y Guitarra barroca en el Siglo de Oro español",
                "description": "Vihuela y guitarra barroca en el Siglo de Oro español",
                "instruments": "Vihuela de mano y Guitarra barroca",
                "footer": "Tanyer de gala - Pedro Alcàcer",
                "sections": _tanyer_sections(
                    "VIHUELA DE MANO", "GUITARRA BARROCA",
                    "Venecia", "Sevilla", "Valencia", "Valladolid", "Zaragoza", "ca. 1730, Guanajuato, México"
                ),
                "about_paragraphs": [
                    "El siglo XVI es considerado el «período de oro» de la polifonía vocal: las obras de Willaert, Lassus y Palestrina son testimonios inequívocos del esplendor artístico de la época. En la Península Ibérica se sucedieron generaciones de compositores de altísimo nivel como Morales, Guerrero y Victoria, cuyo éxito internacional atestigua una riqueza cultural de la que nacen los escritos de Garcilaso de la Vega y san Juan de la Cruz, la creatividad de Miguel de Cervantes y las pinturas de El Greco. Sin duda, el repertorio para vihuela debe considerarse una de las joyas del Renacimiento musical hispánico.",
                    "La vihuela de mano, desarrollada probablemente a partir de la vihuela de arco, es el instrumento solista más emblemático y representativo del Siglo de Oro, aunque su historia transcurre en un arco temporal relativamente breve: no se conserva ningún testimonio específico anterior a la primera mitad del siglo XVI, mientras que ya en los albores del siglo XVII el instrumento comenzó a ser abandonado en favor de la guitarra.",
                    "Entre los tañedores (intérpretes de vihuela) se encontraban músicos profesionales y aficionados, figuras vinculadas tanto a la nobleza como al clero y la burguesía. Confirman esta diversidad los escasos datos biográficos de los vihuelistas conocidos: Luys de Milán — cortesano de espíritu humanista residente en Valencia —, Alonso Mudarra — canónigo de la imponente catedral de Sevilla — y Diego Pisador — administrador de la ciudad de Salamanca y tañedor aficionado.",
                    "A pesar de las sensibles diferencias entre la vihuela y el laúd — el instrumento de cuerda pulsada más difundido del Renacimiento —, ambos repertorios son intercambiables desde el punto de vista práctico (circunstancia documentada también en las fuentes históricas), pues ambos emplean el mismo esquema interválico de afinación y utilizan la tablatura, un sistema práctico que indica dónde colocar los dedos en el instrumento en lugar de las notas escritas en partitura. La evolución de ambos repertorios vino marcada por una transformación de finales del siglo XV: la sustitución del plectro por la pulsación con los dedos, facilitando un lenguaje polifónico y contrapuntístico próximo al de la música vocal de la época.",
                    "Compuestas por autores italianos, las obras para laúd que dialogan en el programa subrayan el estrecho vínculo entre ambos repertorios y resultan esenciales para comprender la literatura vihuelística y la realidad cultural de la Península Ibérica. Los lazos entre ambas culturas se fortalecieron con la conquista de Cerdeña y Nápoles por Alfonso «el Magnánimo» (1393–1458) y durante el papado del valenciano Rodrigo Borgia (1492–1503), y quedan testimoniados en la Calata alla Spagnola de Joan Ambrosio Dalza, impresa en Venecia en 1508.",
                    "El núcleo principal del repertorio para vihuela está formado por siete volúmenes impresos entre 1536 y 1576 en las ciudades más importantes del Reino de Castilla y de la Corona Catalano-Aragonesa. En realidad, lo que ha llegado hasta nosotros constituye solo una pequeña parte del repertorio real: como ocurrió con tanta música del pasado, la mayoría de las composiciones nunca fueron transcritas ni impresas, pues la música para vihuela estaba íntimamente ligada a la improvisación. Sin embargo, lo poco que subsiste basta para revelarnos una civilización musical refinadísima, unión casi inalcanzable de sabiduría contrapuntística y delicada dulzura melódica.",
                ],
                "about_author": "Sergi Zauner — Barcelona, 2010",
            },
            "fr": {
                "title": "Tanyer de gala",
                "subtitle": "Vihuela de mano et Guitare baroque dans le Siècle d’Or espagnol",
                "description": "Vihuela et guitare baroque dans le Siècle d’Or espagnol",
                "instruments": "Vihuela de mano et Guitare baroque",
                "footer": "Tanyer de gala - Pedro Alcàcer",
                "sections": _tanyer_sections(
                    "VIHUELA DE MANO", "GUITARE BAROQUE",
                    "Venise", "Séville", "Valence", "Valladolid", "Saragosse", "v. 1730, Guanajuato, Mexique"
                ),
                "about_paragraphs": [
                    "Le XVIe siècle est considéré comme l’« âge d’or » de la polyphonie vocale : les œuvres de Willaert, Lassus et Palestrina témoignent sans équivoque de la splendeur artistique de l’époque. Dans la péninsule Ibérique se succédèrent des générations de compositeurs de premier plan tels que Morales, Guerrero et Victoria, dont le rayonnement international reflète une richesse culturelle qui vit également naître les écrits de Garcilaso de la Vega et de Jean de la Croix, le génie de Miguel de Cervantes et les tableaux d’El Greco. Le répertoire pour vihuela compte sans nul doute parmi les joyaux de la Renaissance musicale hispanique.",
                    "La vihuela de mano, probablement issue de la vihuela de arco, est l’instrument soliste le plus emblématique du Siècle d’Or, bien que son histoire se déroule sur une période relativement brève : aucun témoignage spécifique antérieur à la première moitié du XVIe siècle ne nous est parvenu, et dès l’aube du XVIIe siècle l’instrument commença à être délaissé au profit de la guitare.",
                    "Parmi les tañedores (joueurs de vihuela) figuraient musiciens professionnels et amateurs issus aussi bien de la noblesse que du clergé et de la bourgeoisie. Les rares éléments biographiques connus confirment cette diversité : Luys de Milán, courtisan humaniste à Valence ; Alonso Mudarra, chanoine de l’imposante cathédrale de Séville ; et Diego Pisador, administrateur de Salamanque et tañedor amateur.",
                    "Malgré les différences sensibles entre la vihuela et le luth — l’instrument à cordes pincées le plus répandu de la Renaissance —, les deux répertoires sont pratiquement interchangeables (fait attesté par les sources historiques), car tous deux partagent le même accord et recourent à la tablature, système pratique indiquant la position des doigts plutôt que les hauteurs de notes. L’évolution des deux répertoires fut déterminée par une transformation majeure à la fin du XVe siècle : le remplacement du plectre par le jeu aux doigts, rendant possible un langage polyphonique et contrapuntique proche de la musique vocale de l’époque.",
                    "Écrites par des maîtres italiens, les pièces pour luth qui dialoguent au sein du programme soulignent le lien profond entre les deux répertoires et sont essentielles pour comprendre la littérature de la vihuela et la vie culturelle ibérique. Les liens entre les deux cultures se renforcèrent lors de la conquête de la Sardaigne et de Naples par Alphonse « le Magnanime » (1393–1458) et sous le pontificat du Valencien Rodrigo Borgia (1492–1503), comme en témoigne la Calata alla Spagnola de Joan Ambrosio Dalza, imprimée à Venise en 1508.",
                    "Le noyau principal du répertoire pour vihuela se compose de sept volumes imprimés entre 1536 et 1576 dans les grandes villes du Royaume de Castille et de la Couronne d’Aragon. En réalité, ce qui nous est parvenu ne représente qu’une infime part du répertoire joué : comme pour tant de musiques anciennes, la plupart des œuvres ne furent jamais notées ni imprimées car la musique de vihuela reposait avant tout sur l’improvisation. Le peu qui subsiste suffit néanmoins à révéler une civilisation musicale d’un raffinement extrême, alliance presque inégalée de science contrapuntique et de douceur mélodique.",
                ],
                "about_author": "Sergi Zauner — Barcelone, 2010",
            },
            "ca": {
                "title": "Tanyer de gala",
                "subtitle": "Vihuela de mà i Guitarra barroca al Segle d’Or espanyol",
                "description": "Vihuela i guitarra barroca al Segle d’Or espanyol",
                "instruments": "Vihuela de mà i Guitarra barroca",
                "footer": "Tanyer de gala - Pedro Alcàcer",
                "sections": _tanyer_sections(
                    "VIHUELA DE MÀ", "GUITARRA BARROCA",
                    "Venècia", "Sevilla", "València", "Valladolid", "Saragossa", "ca. 1730, Guanajuato, Mèxic"
                ),
                "about_paragraphs": [
                    "El segle XVI és considerat el «període d’or» de la polifonia vocal: les obres de Willaert, Lassus i Palestrina són testimonis inequívocs de l’esplendor artística de l’època. A la Península Ibèrica es van succeir generacions de compositors d’altíssim nivell com Morales, Guerrero i Victoria, l’èxit internacional dels quals testimonia una riquesa cultural d’on neixen els escrits de Garcilaso de la Vega i Joan de la Creu, la creativitat de Miguel de Cervantes i les pintures d’El Greco. Sens dubte, el repertori per a vihuela ha de ser considerat una de les joies del Renaixement musical hispànic.",
                    "La vihuela de mà, desenvolupada probablement a partir de la vihuela d’arc, és l’instrument solista més emblemàtic i representatiu del Segle d’Or, tot i que la seva història es desenvolupa en un arc temporal relativament breu: no es conserva cap testimoni específic anterior a la primera meitat del segle XVI, mentre que ja a l’alba del segle XVII l’instrument va començar a ser abandonat en favor de la guitarra.",
                    "Entre els tañedores (intèrprets de vihuela) hi havia músics professionals i aficionats vinculats tant a la noblesa com al clergat i la burgesia. Confirmen aquesta diversitat les escasses dades biogràfiques dels vihuelistes coneguts: Lluís del Milà — cortesà d’esperit humanista resident a València —, Alonso Mudarra — canonge de la imponent catedral de Sevilla — i Diego Pisador — administrador de la ciutat de Salamanca i tañedor aficionat.",
                    "Malgrat les sensibles diferències entre vihuela i llaüt — l’instrument de corda polsada més estès del Renaixement —, tots dos repertoris són intercanviables des d’un punt de vista pràctic (fet documentat també a les fonts històriques), ja que comparteixen el mateix esquema intervel·lar d’afinació i empren la «tabulatura», un sistema pràctic que indica on col·locar els dits sobre l’instrument a diferència de la partitura. L’evolució d’ambdós repertoris va venir determinada per una transformació de finals del segle XV: la substitució del plectre per la pulsació amb els dits, facilitant un llenguatge polifònic i contrapuntístic proper al de la música vocal del període.",
                    "Compostes per autors italians, les obres per a llaüt que dialoguen dins del programa posen en relleu el fort lligam entre tots dos repertoris i són essencials per comprendre la literatura per a vihuela i la realitat cultural de la Península Ibèrica. Els vincles entre totes dues cultures es van enfortir arran de la conquesta de Sardenya i Nàpols per Alfons «el Magnànim» (1393–1458) i durant el papat del valencià Roderic de Borja (1492–1503), i queden testimoniats per la Calata alla Spagnola de Joan Ambrosio Dalza, impresa a Venècia el 1508.",
                    "El nucli principal del repertori per a vihuela el formen set volums impresos entre els anys 1536 i 1576 a les ciutats més importants del Regne de Castella i la Corona Catalano-Aragonesa. En realitat, el que ha arribat fins a nosaltres és només una petita part del repertori efectiu: com va passar amb tanta música antiga, la major part de les composicions no van ser mai transcrites ni impreses perquè la música de vihuela era lligada sobretot a la improvisació. Però el poc que resta és suficient per parlar-nos d’una civilització musical refinadíssima, unió gairebé inassolible de saviesa contrapuntística i dolçor melòdica.",
                ],
                "about_author": "Sergi Zauner — Barcelona, 2010",
            },
            "de": {
                "title": "Tanyer de gala",
                "subtitle": "Vihuela de mano und Barockgitarre im spanischen Siglo de Oro",
                "description": "Vihuela und Barockgitarre im spanischen Siglo de Oro",
                "instruments": "Vihuela de mano und Barockgitarre",
                "footer": "Tanyer de gala - Pedro Alcàcer",
                "sections": _tanyer_sections(
                    "VIHUELA DE MANO", "BAROCKGITARRE",
                    "Venedig", "Sevilla", "Valencia", "Valladolid", "Saragossa", "um 1730, Guanajuato, Mexiko"
                ),
                "about_paragraphs": [
                    "Das 16. Jahrhundert gilt als das „Goldene Zeitalter“ der Vokalpolyphonie: Die Werke von Willaert, Lassus und Palestrina sind unmissverständliche Zeugnisse des künstlerischen Glanzes jener Epoche. Auf der Iberischen Halbinsel folgten Generationen herausragender Komponisten wie Morales, Guerrero und Victoria, deren internationaler Ruhm von einem kulturellen Reichtum zeugt, aus dem auch die Schriften von Garcilaso de la Vega und Juan de la Cruz, das Schaffen von Miguel de Cervantes und die Gemälde von El Greco hervorgingen. Ohne Zweifel zählt das Vihuela-Repertoire zu den kostbarsten Juwelen der hispanischen Musikrenaissance.",
                    "Die Vihuela de mano, wahrscheinlich aus der gestrichenen Vihuela de arco hervorgegangen, ist das sinnbildlichste Soloinstrument des Siglo de Oro, auch wenn sich ihre Geschichte über eine vergleichsweise kurze Zeitspanne erstreckt: Vor der ersten Hälfte des 16. Jahrhunderts ist kein eigenständiges Repertoire erhalten, und bereits zu Beginn des 17. Jahrhunderts wurde das Instrument zunehmend von der Barockgitarre abgelöst.",
                    "Unter den Tañedores (Vihuela-Spielern) fanden sich sowohl Berufsmusiker als auch Liebhaber aus Adel, Klerus und Bürgertum. Die spärlichen biografischen Angaben zu den bekannten Vihuelistas bestätigen diese Vielfalt: Luys de Milán, ein humanistisch geprägter Höfling in Valencia; Alonso Mudarra, Domherr an der gewaltigen Kathedrale von Sevilla; und Diego Pisador, Stadtverwalter in Salamanca und dilettierender Tañedor.",
                    "Trotz der deutlichen Unterschiede zwischen Vihuela und Laute — dem verbreitetsten Zupfinstrument der Renaissance — sind beide Repertoires praktisch austauschbar (was auch historische Quellen belegen), da sie dieselbe Intervallstimmung teilen und die Tabulatur verwenden, ein praktisches Griffschrift-System, das die Fingerpositionen statt der Tonhöhen anzeigt. Die Entwicklung beider Repertoires wurde von einem entscheidenden Wandel Ende des 15. Jahrhunderts geprägt: dem Übergang vom Plektrum zum Fingeranschlag, der eine polyphone und kontrapunktische Sprache nahe an der Vokalmusik ermöglichte.",
                    "Die im Programm erklingenden Lautenwerke italienischer Meister unterstreichen die enge Verbindung beider Repertoires und sind unverzichtbar für das Verständnis der Vihuela-Literatur wie der iberischen Kultur. Die Beziehungen zwischen beiden Kulturen vertieften sich seit der Eroberung Sardiniens und Neapels durch Alfons „den Großmütigen“ (1393–1458) sowie unter dem Pontifikat des Valencianers Rodrigo Borgia (1492–1503) und finden ihren Ausdruck in Joan Ambrosio Dalzas 1508 in Venedig gedruckter Calata alla Spagnola.",
                    "Den Kern des Vihuela-Repertoires bilden sieben Drucke, die zwischen 1536 und 1576 in den bedeutendsten Städten Kastiliens und der Krone von Aragón erschienen. Tatsächlich stellt das Überlieferte nur einen kleinen Ausschnitt des einst gespielten Repertoires dar: Wie bei so vieler Musik der Vergangenheit wurde der größte Teil nie niedergeschrieben oder gedruckt, da die Vihuela-Musik vor allem von der Improvisation lebte. Doch schon das Wenige, das erhalten blieb, zeugt von einer höchst verfeinerten Musikkultur — einer kaum erreichbaren Verbindung von kontrapunktischer Kunst und melodischer Anmut.",
                ],
                "about_author": "Sergi Zauner — Barcelona, 2010",
            },
        },
    },
    {
        "slug": "tres-territorios",
        "asset": "tres-territorios.jpg",
        "web_image": "/images/programs/tresterritorios.avif",
        "weight": 5,
        "langs": {
            "it": {
                "title": "Tre territori, lo stesso gusto",
                "subtitle": "Messico, Spagna e Italia — Recital di Chitarra barocca e Tiorba",
                "description": "Messico, Spagna e Italia: tre territori, lo stesso gusto — Chitarra barocca e tiorba",
                "instruments": "Chitarra barocca e Tiorba",
                "footer": "Tre territori, lo stesso gusto - Pedro Alcàcer",
                "sections": _tres_territorios_sections(
                    "CHITARRA BAROCCA", "TIORBA",
                    "Saragozza", "ca. 1730, Guanajuato, Messico", "Bologna", "Modena"
                ),
                "about_paragraphs": [
                    "«Messico, Spagna e Italia: tre territori, lo stesso gusto» mette in luce il sorprendente filo estetico che unì tre mondi geograficamente lontani tra il XVII e il XVIII secolo attraverso il suono della chitarra barocca e della tiorba.",
                    "La prima parte è affidata alla chitarra barocca, dove le celebri pagine spagnole di Gaspar Sanz (Instrucción de música sobre la guitarra española, Saragozza 1674) dialogano con le danze di Santiago de Murcia conservate nel Códice Saldívar, riscoperto a Guanajuato, in Messico: Fandango, Tarantella e Folias Españolas testimoniano come forme iberiche, italiane e ispano-americane si intrecciassero con naturalezza sulle cinque corde della chitarra.",
                    "Nella seconda parte la tiorba ci conduce nel cuore dell’Emilia seicentesca, fra la Bologna di Alessandro Piccinini (Intavolatura di liuto, et di chitarrone, 1623) e la Modena di Bellerofonte Castaldi (Capricci a 2 stromenti, 1622): toccate cromatiche, danze di corte, una visionaria Folia e grandi cicli di partite sull’Alemana e sulla Romanesca rivelano il comune gusto per il virtuosismo, l’affetto e la variazione.",
                ],
            },
            "en": {
                "title": "Tres territorios",
                "subtitle": "Mexico, Spain and Italy: Three Territories, One Taste — Baroque Guitar and Theorbo",
                "description": "Mexico, Spain and Italy: three territories, one taste — Baroque guitar and theorbo",
                "instruments": "Baroque Guitar and Theorbo",
                "footer": "Tres territorios - Pedro Alcàcer",
                "sections": _tres_territorios_sections(
                    "BAROQUE GUITAR", "THEORBO",
                    "Zaragoza", "ca. 1730, Guanajuato, Mexico", "Bologna", "Modena"
                ),
                "about_paragraphs": [
                    "“Mexico, Spain and Italy: Three Territories, One Taste” traces the remarkable aesthetic thread linking three distant worlds across the 17th and 18th centuries through the voices of the Baroque guitar and the theorbo.",
                    "The first half features the Baroque guitar, pairing Spanish landmarks by Gaspar Sanz (Instrucción de música sobre la guitarra española, Zaragoza 1674) with vibrant dances by Santiago de Murcia preserved in the Códice Saldívar rediscovered in Guanajuato, Mexico: Fandango, Tarantella, and Folias Españolas show how Iberian, Italian, and Hispanic-American idioms mingled seamlessly across the guitar’s five courses.",
                    "In the second half, the theorbo carries us into 17th-century Emilia, between Alessandro Piccinini’s Bologna (Intavolatura di liuto, et di chitarrone, 1623) and Bellerofonte Castaldi’s Modena (Capricci a 2 stromenti, 1622): chromatic toccatas, courtly dances, a striking Folia, and expansive sets of variations on the Alemana and Romanesca reveal a shared delight in virtuosity, expressive affect, and variation.",
                ],
            },
            "es": {
                "title": "Tres territorios, el mismo gusto",
                "subtitle": "México, España e Italia — Recital de Guitarra barroca y Tiorba",
                "description": "México, España e Italia: tres territorios, el mismo gusto — Guitarra barroca y tiorba",
                "instruments": "Guitarra barroca y Tiorba",
                "footer": "Tres territorios - Pedro Alcàcer",
                "sections": _tres_territorios_sections(
                    "GUITARRA BARROCA", "TIORBA",
                    "Zaragoza", "ca. 1730, Guanajuato, México", "Bolonia", "Módena"
                ),
                "about_paragraphs": [
                    "«México, España e Italia: tres territorios, el mismo gusto» revela el sorprendente hilo estético que unió a tres mundos geográficamente distantes entre los siglos XVII y XVIII a través del sonido de la guitarra barroca y la tiorba.",
                    "La primera parte está dedicada a la guitarra barroca, donde las célebres páginas españolas de Gaspar Sanz (Instrucción de música sobre la guitarra española, Zaragoza 1674) dialogan con las danzas de Santiago de Murcia conservadas en el Códice Saldívar, descubierto en Guanajuato, México: Fandango, Tarantella y Folías Españolas muestran cómo las formas ibéricas, italianas e hispanoamericanas se entrelazaban con naturalidad en los cinco órdenes de la guitarra.",
                    "En la segunda parte, la tiorba nos traslada al corazón de la Emilia del siglo XVII, entre la Bolonia de Alessandro Piccinini (Intavolatura di liuto, et di chitarrone, 1623) y la Módena de Bellerofonte Castaldi (Capricci a 2 stromenti, 1622): tocatas cromáticas, danzas cortesanas, una visionaria Folia y grandes ciclos de partidas sobre la Alemana y la Romanesca ponen de manifiesto un gusto compartido por el virtuosismo, el afecto y la variación.",
                ],
            },
            "fr": {
                "title": "Trois territoires, un même goût",
                "subtitle": "Mexique, Espagne et Italie — Récital de Guitare baroque et Théorbe",
                "description": "Mexique, Espagne et Italie : trois territoires, un même goût — Guitare baroque et théorbe",
                "instruments": "Guitare baroque et Théorbe",
                "footer": "Trois territoires - Pedro Alcàcer",
                "sections": _tres_territorios_sections(
                    "GUITARE BAROQUE", "THÉORBE",
                    "Saragosse", "v. 1730, Guanajuato, Mexique", "Bologne", "Modène"
                ),
                "about_paragraphs": [
                    "« Mexique, Espagne et Italie : trois territoires, un même goût » met en lumière le remarquable fil esthétique qui relia trois mondes géographiquement éloignés aux XVIIe et XVIIIe siècles à travers la guitare baroque et le théorbe.",
                    "La première partie est confiée à la guitare baroque, où les célèbres pages espagnoles de Gaspar Sanz (Instrucción de música sobre la guitarra española, Saragosse 1674) dialoguent avec les danses de Santiago de Murcia conservées dans le Códice Saldívar, redécouvert à Guanajuato, au Mexique : Fandango, Tarantella et Folias Españolas illustrent la rencontre naturelle des formes ibériques, italiennes et hispano-américaines.",
                    "Dans la seconde partie, le théorbe nous conduit au cœur de l’Émilie du XVIIe siècle, entre la Bologne d’Alessandro Piccinini (Intavolatura di liuto, et di chitarrone, 1623) et la Modène de Bellerofonte Castaldi (Capricci a 2 stromenti, 1622) : toccatas chromatiques, danses de cour, une Folia saisissante et de vastes cycles de variations sur l’Alemana et la Romanesca révèlent un goût commun pour la virtuosité, l’affect et la variation.",
                ],
            },
            "ca": {
                "title": "Tres territoris, el mateix gust",
                "subtitle": "Mèxic, Espanya i Itàlia — Recital de Guitarra barroca i Tiorba",
                "description": "Mèxic, Espanya i Itàlia: tres territoris, el mateix gust — Guitarra barroca i tiorba",
                "instruments": "Guitarra barroca i Tiorba",
                "footer": "Tres territoris - Pedro Alcàcer",
                "sections": _tres_territorios_sections(
                    "GUITARRA BARROCA", "TIORBA",
                    "Saragossa", "ca. 1730, Guanajuato, Mèxic", "Bolonya", "Mòdena"
                ),
                "about_paragraphs": [
                    "«Mèxic, Espanya i Itàlia: tres territoris, el mateix gust» posa en relleu el sorprenent fil estètic que va unir tres mons geogràficament distants entre els segles XVII i XVIII a través del so de la guitarra barroca i la tiorba.",
                    "La primera part és confiada a la guitarra barroca, on les cèlebres pàgines espanyoles de Gaspar Sanz (Instrucción de música sobre la guitarra española, Saragossa 1674) dialoguen amb les danses de Santiago de Murcia conservades al Códice Saldívar, redescobert a Guanajuato, Mèxic: Fandango, Tarantella i Folias Españolas mostren com les formes ibèriques, italianes i hispanoamericanes s’entrellaçaven amb naturalitat.",
                    "A la segona part, la tiorba ens condueix al cor de l’Emília del segle XVII, entre la Bolonya d’Alessandro Piccinini (Intavolatura di liuto, et di chitarrone, 1623) i la Mòdena de Bellerofonte Castaldi (Capricci a 2 stromenti, 1622): tocates cromàtiques, danses cortesanes, una visionària Folia i grans cicles de variacions sobre l’Alemana i la Romanesca revelen un gust compartit pel virtuosisme, l’afecte i la variació.",
                ],
            },
            "de": {
                "title": "Drei Territorien, derselbe Geschmack",
                "subtitle": "Mexiko, Spanien und Italien — Konzert für Barockgitarre und Theorbe",
                "description": "Mexiko, Spanien und Italien: drei Territorien, derselbe Geschmack — Barockgitarre und Theorbe",
                "instruments": "Barockgitarre und Theorbe",
                "footer": "Drei Territorien - Pedro Alcàcer",
                "sections": _tres_territorios_sections(
                    "BAROCKGITARRE", "THEORBE",
                    "Saragossa", "um 1730, Guanajuato, Mexiko", "Bologna", "Modena"
                ),
                "about_paragraphs": [
                    "„Mexiko, Spanien und Italien: drei Territorien, derselbe Geschmack“ zeichnet den faszinierenden ästhetischen Faden nach, der im 17. und 18. Jahrhundert drei geografisch weit entfernte Welten im Klang von Barockgitarre und Theorbe miteinander verband.",
                    "Der erste Teil gehört der Barockgitarre, auf der Gaspar Sanz’ spanische Schlüsselwerke (Instrucción de música sobre la guitarra española, Saragossa 1674) in Dialog treten mit den Tänzen Santiago de Murcias aus dem in Guanajuato (Mexiko) wiederentdeckten Códice Saldívar: Fandango, Tarantella und Folias Españolas zeigen, wie iberische, italienische und hispanoamerikanische Formen mühelos ineinandergriffen.",
                    "Im zweiten Teil führt die Theorbe ins Herz der Emilia des 17. Jahrhunderts, zwischen Alessandro Piccininis Bologna (Intavolatura di liuto, et di chitarrone, 1623) und Bellerofonte Castaldis Modena (Capricci a 2 stromenti, 1622): chromatische Toccaten, höfische Tänze, eine ausdrucksstarke Folia sowie große Partitenzyklen über Alemana und Romanesca offenbaren eine gemeinsame Vorliebe für Virtuosität, Affekt und Variation.",
                ],
            },
        },
    },
    {
        "slug": "una-storia-fra-le-corde",
        "asset": "una-storia-fra-le-corde.jpg",
        "web_image": "/images/programs/unastoria.avif",
        "weight": 6,
        "langs": {
            "it": {
                "title": "Una storia fra le corde…",
                "subtitle": "Dalla Vihuela al Chitarrone — Costruendo ponti fra la Spagna del Cinquecento e la Bologna d’inizio Seicento",
                "description": "Dalla Vihuela al Chitarrone — Vihuela, liuto rinascimentale e chitarrone",
                "instruments": "Vihuela, Liuto rinascimentale e Chitarrone",
                "instruments_detail": "Vihuela (Ivo Magherini, Brema 2006) · Liuto rinascimentale (Cezar Mateus, New Jersey 2014) · Chitarrone (Robert Lundberg, Portland 1982)",
                "footer": "Una storia fra le corde… - Pedro Alcàcer",
                "sections": _una_storia_sections(
                    "VIHUELA", "LIUTO RINASCIMENTALE", "CHITARRONE",
                    "Siviglia", "Valladolid", "Valencia", "Venezia", "Bologna", "Biblioteca di Bologna"
                ),
                "about_paragraphs": [
                    "Una storia fra le corde — Dalla Vihuela al Chitarrone costruisce un ponte ideale tra la Spagna del Cinquecento e la Bologna d’inizio Seicento, seguendo attraverso tre strumenti storici l’evoluzione del gusto, del contrappunto e della retorica strumentale.",
                    "Il percorso prende avvio con la vihuela de mano e i grandi maestri del Rinascimento iberico — Luys Milán (Valencia, 1536), Luys de Narváez (Valladolid, 1538), Alonso de Mudarra (Siviglia, 1546) ed Enríquez de Valderrábano (Valladolid, 1547) — alternando fantasie, danze, differenze e intavolature vocali come il celebre Mille regretz e il Benedictus di Josquin.",
                    "Attraverso il liuto rinascimentale di Giovanni Antonio Terzi (Venezia, 1599, nell’esemplare conservato a Bologna), il viaggio approda infine alla sonorità maestosa del chitarrone di Alessandro Piccinini (Bologna, 1623), dove toccate, correnti, gagliarde e grandi partite sull’Alemana e sulla Romanesca suggellano il passaggio dal Rinascimento alla nuova sensibilità barocca.",
                ],
            },
            "en": {
                "title": "Una storia fra le corde…",
                "subtitle": "From the Vihuela to the Chitarrone — Building bridges between 16th-century Spain and early 17th-century Bologna",
                "description": "From the Vihuela to the Chitarrone — Vihuela, Renaissance lute and chitarrone",
                "instruments": "Vihuela, Renaissance Lute and Chitarrone",
                "instruments_detail": "Vihuela (Ivo Magherini, Bremen 2006) · Renaissance Lute (Cezar Mateus, New Jersey 2014) · Chitarrone (Robert Lundberg, Portland 1982)",
                "footer": "Una storia fra le corde… - Pedro Alcàcer",
                "sections": _una_storia_sections(
                    "VIHUELA", "RENAISSANCE LUTE", "CHITARRONE",
                    "Seville", "Valladolid", "Valencia", "Venice", "Bologna", "Bologna Music Library"
                ),
                "about_paragraphs": [
                    "A Story Among the Strings — From the Vihuela to the Chitarrone builds a bridge between 16th-century Spain and early 17th-century Bologna, tracing the evolution of musical taste, counterpoint, and instrumental rhetoric across three historical plucked instruments.",
                    "The journey opens with the vihuela de mano and the great masters of the Iberian Renaissance — Luys Milán (Valencia, 1536), Luys de Narváez (Valladolid, 1538), Alonso de Mudarra (Seville, 1546), and Enríquez de Valderrábano (Valladolid, 1547) — weaving together fantasias, dances, variations, and vocal intabulations such as the celebrated Mille regretz and Josquin’s Benedictus.",
                    "Passing through the Renaissance lute of Giovanni Antonio Terzi (Venice, 1599, preserved in the Bologna library), the programme arrives at the majestic voice of Alessandro Piccinini’s chitarrone (Bologna, 1623), where toccatas, correnti, gagliarde, and grand variation sets on the Alemana and Romanesca mark the threshold from the Renaissance into the Baroque.",
                ],
            },
            "es": {
                "title": "Una storia fra le corde…",
                "subtitle": "De la Vihuela al Chitarrone — Tendiendo puentes entre la España del siglo XVI y la Bolonia de inicios del XVII",
                "description": "De la Vihuela al Chitarrone — Vihuela, laúd renacentista y chitarrone",
                "instruments": "Vihuela, Laúd renacentista y Chitarrone",
                "instruments_detail": "Vihuela (Ivo Magherini, Bremen 2006) · Laúd renacentista (Cezar Mateus, Nueva Jersey 2014) · Chitarrone (Robert Lundberg, Portland 1982)",
                "footer": "Una storia fra le corde… - Pedro Alcàcer",
                "sections": _una_storia_sections(
                    "VIHUELA", "LAÚD RENACENTISTA", "CHITARRONE",
                    "Sevilla", "Valladolid", "Valencia", "Venecia", "Bolonia", "Biblioteca de Bolonia"
                ),
                "about_paragraphs": [
                    "Una historia entre las cuerdas — De la Vihuela al Chitarrone tiende un puente entre la España del siglo XVI y la Bolonia de principios del XVII, siguiendo a través de tres instrumentos históricos la evolución del gusto, el contrapunto y la retórica instrumental.",
                    "El recorrido comienza con la vihuela de mano y los grandes maestros del Renacimiento ibérico — Luys Milán (Valencia, 1536), Luys de Narváez (Valladolid, 1538), Alonso de Mudarra (Sevilla, 1546) y Enríquez de Valderrábano (Valladolid, 1547) — alternando fantasías, danzas, diferencias e intabulaciones vocales como el célebre Mille regretz y el Benedictus de Josquin.",
                    "A través del laúd renacentista de Giovanni Antonio Terzi (Venecia, 1599, conservado en la biblioteca de Bolonia), el viaje desemboca en la sonoridad majestuosa del chitarrone de Alessandro Piccinini (Bolonia, 1623), donde tocatas, correntes, gallardas y grandes partidas sobre la Alemana y la Romanesca sellan el paso del Renacimiento a la nueva sensibilidad barroca.",
                ],
            },
            "fr": {
                "title": "Una storia fra le corde…",
                "subtitle": "De la Vihuela au Chitarrone — Jeter des ponts entre l’Espagne du XVIe siècle et la Bologne du début du XVIIe",
                "description": "De la Vihuela au Chitarrone — Vihuela, luth Renaissance et chitarrone",
                "instruments": "Vihuela, Luth Renaissance et Chitarrone",
                "instruments_detail": "Vihuela (Ivo Magherini, Brême 2006) · Luth Renaissance (Cezar Mateus, New Jersey 2014) · Chitarrone (Robert Lundberg, Portland 1982)",
                "footer": "Una storia fra le corde… - Pedro Alcàcer",
                "sections": _una_storia_sections(
                    "VIHUELA", "LUTH RENAISSANCE", "CHITARRONE",
                    "Séville", "Valladolid", "Valence", "Venise", "Bologne", "Bibliothèque de Bologne"
                ),
                "about_paragraphs": [
                    "Une histoire entre les cordes — De la Vihuela au Chitarrone jette un pont entre l’Espagne du XVIe siècle et la Bologne du début du XVIIe siècle, suivant à travers trois instruments historiques l’évolution du goût, du contrepoint et de la rhétorique instrumentale.",
                    "Le parcours s’ouvre avec la vihuela de mano et les grands maîtres de la Renaissance ibérique — Luys Milán (Valence, 1536), Luys de Narváez (Valladolid, 1538), Alonso de Mudarra (Séville, 1546) et Enríquez de Valderrábano (Valladolid, 1547) — mêlant fantaisies, danses, variations et intabulations vocales comme le célèbre Mille regretz et le Benedictus de Josquin.",
                    "En passant par le luth Renaissance de Giovanni Antonio Terzi (Venise, 1599, conservé à la bibliothèque de Bologne), le voyage aboutit à la sonorité majestueuse du chitarrone d’Alessandro Piccinini (Bologne, 1623), où toccatas, courantes, gaillardes et grands cycles de variations sur l’Alemana et la Romanesca marquent le passage de la Renaissance au Baroque.",
                ],
            },
            "ca": {
                "title": "Una storia fra le corde…",
                "subtitle": "De la Vihuela al Chitarrone — Construint ponts entre l’Espanya del segle XVI i la Bolonya d’inicis del XVII",
                "description": "De la Vihuela al Chitarrone — Vihuela, llaüt renaixentista i chitarrone",
                "instruments": "Vihuela, Llaüt renaixentista i Chitarrone",
                "instruments_detail": "Vihuela (Ivo Magherini, Bremen 2006) · Llaüt renaixentista (Cezar Mateus, Nova Jersey 2014) · Chitarrone (Robert Lundberg, Portland 1982)",
                "footer": "Una storia fra le corde… - Pedro Alcàcer",
                "sections": _una_storia_sections(
                    "VIHUELA", "LLAÜT RENAIXENTISTA", "CHITARRONE",
                    "Sevilla", "Valladolid", "València", "Venècia", "Bolonya", "Biblioteca de Bolonya"
                ),
                "about_paragraphs": [
                    "Una història entre les cordes — De la Vihuela al Chitarrone construeix un pont entre l’Espanya del segle XVI i la Bolonya d’inicis del XVII, resseguint a través de tres instruments històrics l’evolució del gust, el contrapunt i la retòrica instrumental.",
                    "El recorregut s’inicia amb la vihuela de mà i els grans mestres del Renaixement ibèric — Lluís del Milà (València, 1536), Luys de Narváez (Valladolid, 1538), Alonso de Mudarra (Sevilla, 1546) i Enríquez de Valderrábano (Valladolid, 1547) — alternant fantasies, danses, diferències i intabulacions vocals com el cèlebre Mille regretz i el Benedictus de Josquin.",
                    "A través del llaüt renaixentista de Giovanni Antonio Terzi (Venècia, 1599, conservat a la biblioteca de Bolonya), el viatge arriba finalment a la sonoritat majestuosa del chitarrone d’Alessandro Piccinini (Bolonya, 1623), on tocates, correntes, gallardes i grans partides sobre l’Alemana i la Romanesca segellen el pas del Renaixement cap a la nova sensibilitat barroca.",
                ],
            },
            "de": {
                "title": "Una storia fra le corde…",
                "subtitle": "Von der Vihuela zum Chitarrone — Brücken zwischen dem Spanien des 16. und dem Bologna des frühen 17. Jahrhunderts",
                "description": "Von der Vihuela zum Chitarrone — Vihuela, Renaissancelaute und Chitarrone",
                "instruments": "Vihuela, Renaissancelaute und Chitarrone",
                "instruments_detail": "Vihuela (Ivo Magherini, Bremen 2006) · Renaissancelaute (Cezar Mateus, New Jersey 2014) · Chitarrone (Robert Lundberg, Portland 1982)",
                "footer": "Una storia fra le corde… - Pedro Alcàcer",
                "sections": _una_storia_sections(
                    "VIHUELA", "RENAISSANCELAUTE", "CHITARRONE",
                    "Sevilla", "Valladolid", "Valencia", "Venedig", "Bologna", "Musikbibliothek Bologna"
                ),
                "about_paragraphs": [
                    "Eine Geschichte zwischen den Saiten — Von der Vihuela zum Chitarrone schlägt eine Brücke zwischen dem Spanien des 16. und dem Bologna des frühen 17. Jahrhunderts und verfolgt über drei historische Zupfinstrumente die Entwicklung von Geschmack, Kontrapunkt und instrumentaler Rhetorik.",
                    "Die Reise beginnt mit der Vihuela de mano und den großen Meistern der iberischen Renaissance — Luys Milán (Valencia, 1536), Luys de Narváez (Valladolid, 1538), Alonso de Mudarra (Sevilla, 1546) und Enríquez de Valderrábano (Valladolid, 1547) — zwischen Fantasien, Tänzen, Variationen und Vokalintavolierungen wie dem berühmten Mille regretz und Josquins Benedictus.",
                    "Über die Renaissancelaute Giovanni Antonio Terzis (Venedig, 1599, aufbewahrt in der Bibliothek von Bologna) mündet der Weg schließlich in den majestätischen Klang von Alessandro Piccininis Chitarrone (Bologna, 1623), wo Toccaten, Correnti, Gagliarde und große Partiten über Alemana und Romanesca den Übergang von der Renaissance zum Barock besiegeln.",
                ],
            },
        },
    },
]
