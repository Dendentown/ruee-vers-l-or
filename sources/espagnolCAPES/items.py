# Banque Espagnol CAPES (programme de la session 2027, devenirenseignant.gouv.fr) : thèmes du programme bac+3 (session 2027), 48 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
SENS = lambda es: f"Que signifie « *{es}* » ?"
QE = lambda es: f"Que veut dire « *{es}* » ?"
BT = lambda fr: f"Quelle est la bonne traduction de « {fr} » ?"
CP = lambda es: f"Quel mot complète la phrase « *{es}* » ?"

THEMES = {"lit": ("Littérature : La caída de Madrid (Chirbes)", "2E7D6B"), "civ": ("Civilisation : fin du franquisme et Transition", "C0392B"),
          "lng": ("Langages (cycle 4)", "1F6FA8"), "gen": ("Vivre entre générations (Seconde)", "C77F0A")}

# ============================================================ LITTÉRATURE
lot("lit", "*La caída de Madrid* (Anagrama, 2000), de Rafael Chirbes : roman choral qui se déroule à Madrid pendant la journée du 19 novembre 1975, veille de la mort de Franco.", [
    Q("*La caída de Madrid* a été publié pour la première fois en :", "2000", "1975", "2011", "1989"),
    Q("L'action de *La caída de Madrid* se déroule :", "la veille de la mort de Franco, le 19 novembre 1975", "le jour du 23-F", "pendant la guerre civile", "le jour de la Constitution"),
    Q("*La caída de Madrid* est publié par la maison d'édition :", "Anagrama", "Cátedra", "Alfaguara", "Seix Barral"),
    Q("Par sa structure à multiples voix, *La caída de Madrid* est un roman :", "choral (polyphonique)", "épistolaire", "autobiographique", "de chevalerie"),
    Q("La ville où se déroule l'essentiel de *La caída de Madrid* est :", "Madrid", "Valence", "Barcelone", "Séville"),
    Q("Le patriarche de la famille au centre du roman, dont on fête l'anniversaire, est :", "José Ricart", "César Rubio", "Pascual Duarte", "Mario"),
    Q("Le roman entrecroise surtout le destin :", "d'une famille bourgeoise, de policiers, d'étudiants et de militants", "de chevaliers médiévaux", "de conquistadors", "d'émigrés en Argentine"),
    Q("Le titre *La caída de Madrid* joue sur l'idée de :", "la chute d'un régime et d'une époque", "une chute de neige", "une chute de cheval", "la chute d'un avion"),
])
lot("lit", "Rafael Chirbes (1949-2015), romancier valencien : trilogie *La larga marcha* (1996), *La caída de Madrid* (2000), *Los viejos amigos* (2003) ; puis *Crematorio* (2007) et *En la orilla* (2013).", [
    Q("Rafael Chirbes est né en :", "1949", "1936", "1975", "1962"),
    Q("Rafael Chirbes est mort en :", "2015", "2000", "1999", "2022"),
    Q("Chirbes est originaire de la région de :", "Valence", "Galice", "Madrid", "Andalousie"),
    Q("Le roman de Chirbes qui précède *La caída de Madrid* dans sa trilogie est :", "*La larga marcha*", "*Crematorio*", "*En la orilla*", "*Mimoun*"),
    Q("Le roman de Chirbes qui suit *La caída de Madrid* dans sa trilogie est :", "*Los viejos amigos*", "*La larga marcha*", "*Tiempo de silencio*", "*Soldados de Salamina*"),
    Q("*Crematorio* (2007) de Chirbes porte sur :", "la spéculation immobilière sur la côte méditerranéenne", "la guerre civile", "la conquête du Mexique", "la Movida"),
    Q("*En la orilla* (2013) décrit surtout :", "les ravages de la crise de 2008", "le 23-F", "la mort de Franco", "l'exil républicain"),
    Q("L'œuvre de Chirbes est souvent lue comme une chronique critique :", "de l'Espagne du franquisme à la démocratie", "du Siècle d'or", "de l'Amérique latine", "de la Reconquista"),
])
lot("lit", "Narratologie : *el narrador omnisciente / heterodiegético*, *el estilo indirecto libre*, *el monólogo interior*, *la focalización*, *la analepsis* (retour en arrière), *la polifonía*.", [
    Q(QE("el estilo indirecto libre"), "le discours indirect libre", "le style libre de ponctuation", "le dialogue direct", "le résumé"),
    Q(QE("la analepsis"), "le retour en arrière", "l'anticipation", "l'ellipse", "la pause descriptive"),
    Q(QE("la prolepsis"), "l'anticipation", "le retour en arrière", "le prologue", "la parenthèse"),
    Q(QE("la focalización interna"), "le récit vu par un personnage", "le récit vu de l'extérieur", "le narrateur qui sait tout", "le dialogue"),
    Q(QE("el monólogo interior"), "le flux de pensées d'un personnage", "le monologue de théâtre adressé au public", "un discours politique", "une lettre"),
    Q(QE("la polifonía"), "la pluralité des voix", "un chant religieux", "la musique de film", "le dialogue à deux"),
    Q(QE("la elipsis"), "l'ellipse (saut dans le temps)", "l'éclipse", "l'ellipse géométrique uniquement", "la répétition"),
    Q(QE("el narrador homodiegético"), "le narrateur qui est aussi personnage", "le narrateur absent de l'histoire", "l'auteur réel", "le lecteur"),
])
lot("lit", "Le roman de la mémoire en Espagne : Cela (*La familia de Pascual Duarte*, 1942), Martín-Santos (*Tiempo de silencio*, 1962), Delibes (*Cinco horas con Mario*, 1966), Cercas (*Soldados de Salamina*, 2001), Almudena Grandes.", [
    Q("*La familia de Pascual Duarte* (1942) est de :", "Camilo José Cela", "Miguel Delibes", "Rafael Chirbes", "Juan Marsé"),
    Q("*Cinco horas con Mario* (1966) est de :", "Miguel Delibes", "Carmen Martín Gaite", "Juan Goytisolo", "Javier Marías"),
    Q("*Soldados de Salamina* (2001) est de :", "Javier Cercas", "Almudena Grandes", "Rafael Chirbes", "Antonio Muñoz Molina"),
    Q("Almudena Grandes a écrit la série des :", "*Episodios de una guerra interminable*", "*Episodios nacionales*", "*Novelas ejemplares*", "*Sueños*"),
    Q("*El cuarto de atrás* (1978) est un roman de :", "Carmen Martín Gaite", "Ana María Matute", "Rosa Montero", "Mercè Rodoreda"),
    Q("*Los santos inocentes* (1981), sur l'oppression des paysans, est de :", "Miguel Delibes", "Camilo José Cela", "Javier Cercas", "Juan Rulfo"),
    Q("*El Jarama* (1956) est un roman de :", "Rafael Sánchez Ferlosio", "Luis Martín-Santos", "Juan Marsé", "Chirbes"),
    Q("*La plaza del Diamante* (1962), roman catalan sur la guerre et l'après-guerre, est de :", "Mercè Rodoreda", "Carmen Laforet", "Ana María Matute", "Almudena Grandes"),
])
lot("lit", "Les grands thèmes de *La caída de Madrid* et de l'œuvre de Chirbes : la fin d'une époque, l'opportunisme et les fidélités politiques, les classes sociales, la mémoire, l'argent, le désenchantement.", [
    Q(QE("el oportunismo"), "l'opportunisme", "l'optimisme", "l'opportunité", "l'opposition"),
    Q(QE("el cambio de chaqueta"), "le retournement de veste", "le changement de vêtement", "la mue", "le déménagement"),
    Q(QE("la lucha de clases"), "la lutte des classes", "la lutte scolaire", "la classe de lutte", "le combat de boxe"),
    Q(QE("la burguesía"), "la bourgeoisie", "la bourgade", "la bureaucratie", "la bourse"),
    Q(QE("el fin de una época"), "la fin d'une époque", "la fin d'une épopée", "la fin d'une épidémie", "la fin d'une époque glaciaire"),
    Q(QE("la memoria histórica"), "la mémoire historique", "le mémoire d'histoire", "la mémoire courte", "le musée d'histoire"),
    Q(QE("la militancia"), "le militantisme", "la milice", "le service militaire", "le milieu"),
    Q(QE("la herencia del franquismo"), "l'héritage du franquisme", "l'hérésie franquiste", "le testament de Franco uniquement", "la héraldique"),
])
lot("lit", "Pour commenter un extrait romanesque : *el fragmento*, *el personaje*, *el retrato*, *el ritmo*, *el registro* (niveau de langue), *la tensión dramática*, *el desenlace*.", [
    Q(QE("el registro coloquial"), "le registre familier", "le registre officiel", "le registre d'état civil", "le registre soutenu"),
    Q(QE("la tensión dramática"), "la tension dramatique", "la tension artérielle", "l'intention dramatique", "le drame"),
    Q(QE("el retrato"), "le portrait", "la retraite", "le retard", "le rétroviseur"),
    Q(QE("el trasfondo histórico"), "l'arrière-plan historique", "le fond de l'histoire racontée", "le transfert historique", "la tranche historique"),
    Q(QE("la crítica social"), "la critique sociale", "la crise sociale", "la critique littéraire", "la sécurité sociale"),
    Q(QE("el punto de inflexión"), "le tournant", "le point d'inflation", "le point final", "le point de vue"),
    Q(QE("la voz narrativa"), "la voix narrative", "la voie narrative", "le vote du narrateur", "le vocabulaire"),
    Q(QE("el contrapunto"), "le contrepoint", "le contresens", "le contrepoids", "le comptoir"),
])
lot("lit", "Le contexte madrilène de novembre 1975 dans le roman : la *Puerta del Sol* (siège de la police), *la Universidad Complutense* (agitation étudiante), *los partes médicos* (bulletins de santé de Franco), *la agonía*.", [
    Q(QE("los partes médicos"), "les bulletins médicaux", "les parties médicales", "les départs des médecins", "les ordonnances"),
    Q(QE("la agonía"), "l'agonie", "l'agonistique", "l'angoisse", "l'agriculture"),
    Q("En novembre 1975, la Dirección General de Seguridad se trouvait :", "Puerta del Sol", "au palais d'Oriente", "à El Escorial", "à la Moncloa"),
    Q(QE("el velatorio"), "la veillée funèbre", "le vélo", "le voile", "le veilleur de nuit"),
    Q(QE("la incertidumbre"), "l'incertitude", "l'incrédulité", "l'inquiétude", "l'incompétence"),
    Q(QE("el relevo"), "la relève", "le relief", "le relevé", "le rêve"),
    Q(QE("la espera"), "l'attente", "l'espoir", "la sphère", "l'espèce"),
    Q(QE("la consigna"), "le mot d'ordre", "la consigne à bagages", "la signature", "la console"),
])
lot("lit", "Quelques mots fréquents dans les romans sur cette période : *el piso* (appartement), *el despacho* (bureau), *la tertulia* (réunion de discussion), *el sereno* (veilleur de nuit des rues), *la pensión*.", [
    Q(QE("la tertulia"), "la réunion de discussion habituelle", "la tortue", "la tirelire", "la terrasse"),
    Q(QE("el sereno"), "le veilleur de nuit des rues", "le serein", "la sérénade", "le policier"),
    Q(QE("el despacho"), "le bureau", "la dépêche uniquement", "le dépôt", "le déspote"),
    Q(QE("el portero"), "le concierge", "le porteur", "le gardien de but uniquement", "le portier de nuit d'hôtel uniquement"),
    Q(QE("la criada"), "la domestique", "la crieuse", "la créée", "la cravate"),
    Q(QE("el estraperlo"), "le marché noir", "l'escroquerie au jeu uniquement", "la contrebande maritime", "le trafic d'armes"),
    Q(QE("la pensión"), "la pension (petit hôtel)", "la pensée", "la retraite uniquement", "la passion"),
    Q(QE("el pluriempleo"), "le cumul de plusieurs emplois", "le plein emploi", "le chômage", "l'emploi pluriel du verbe"),
])

# ============================================================ CIVILISATION
lot("civ", "Les dernières années du franquisme (1969-1975) : désignation de Juan Carlos (1969), assassinat de Carrero Blanco (1973), gouvernement Arias Navarro, dernières exécutions (septembre 1975), mort de Franco (20 novembre 1975).", [
    Q("Franco meurt le :", "20 novembre 1975", "22 novembre 1975", "20 décembre 1973", "15 juin 1977"),
    Q("L'amiral Carrero Blanco, président du gouvernement, est tué par ETA à Madrid le :", "20 décembre 1973", "20 novembre 1975", "23 février 1981", "1er avril 1939"),
    Q("L'attentat contre Carrero Blanco porte le nom de code :", "*Operación Ogro*", "*Operación Galaxia*", "*Operación Triunfo*", "*Operación Cóndor*"),
    Q("Qui succède à Carrero Blanco à la présidence du gouvernement ?", "Carlos Arias Navarro", "Adolfo Suárez", "Manuel Fraga", "Leopoldo Calvo-Sotelo"),
    Q("En quelle année Franco désigne-t-il Juan Carlos comme successeur « à titre de roi » ?", "1969", "1975", "1959", "1947"),
    Q("Les dernières exécutions du franquisme (militants d'ETA et du FRAP) ont lieu le :", "27 septembre 1975", "20 novembre 1975", "1er avril 1939", "15 décembre 1976"),
    Q("Le « procès de Burgos » de décembre 1970 juge :", "des militants d'ETA", "des dirigeants de Comisiones Obreras", "des ministres de l'Opus Dei", "des militaires putschistes"),
    Q("La « Marche verte » de novembre 1975 concerne :", "le Sahara espagnol", "les Canaries", "Gibraltar", "la Catalogne"),
])
lot("civ", "Les structures du régime : *el Movimiento Nacional* (parti unique), *las Cortes* franquistes, *los Sindicatos Verticales*, *la Ley Orgánica del Estado* (1967), *el búnker* (les immobilistes).", [
    Q(QE("el búnker"), "le noyau des franquistes immobilistes", "l'abri antiaérien de Franco", "la prison de Carabanchel", "le siège de l'Opus Dei"),
    Q(QE("el Movimiento Nacional"), "l'organisation politique unique du régime", "le mouvement ouvrier clandestin", "un mouvement artistique", "le parti communiste"),
    Q(QE("los sindicatos verticales"), "les syndicats officiels réunissant patrons et ouvriers", "les syndicats clandestins", "les syndicats de cadres", "les corporations de métiers médiévales"),
    Q(QE("los aperturistas"), "les partisans d'une ouverture limitée du régime", "les opposants en exil", "les terroristes d'ETA", "les monarchistes carlistes"),
    Q(QE("los grises"), "la police armée (uniforme gris)", "les retraités", "les fonctionnaires", "les prêtres"),
    Q("Comisiones Obreras (CCOO) était sous Franco :", "un syndicat clandestin lié au PCE", "le syndicat officiel du régime", "un parti monarchiste", "une association patronale"),
    Q("Le « Procès 1001 » (1973) juge :", "des dirigeants de Comisiones Obreras", "des membres d'ETA", "des généraux", "des évêques"),
    Q("L'expression de Franco « *atado y bien atado* » désigne :", "la succession assurée du régime", "la censure de la presse", "la politique économique", "l'alliance avec les États-Unis"),
])
lot("civ", "Le *desarrollismo* (années 1960) : Plan de stabilisation (1959), technocrates de l'Opus Dei, boom touristique, exode rural, émigration vers l'Europe, nouvelles classes moyennes.", [
    Q("Le Plan de stabilisation, tournant libéral de l'économie franquiste, date de :", "1959", "1939", "1975", "1986"),
    Q("Les ministres technocrates des années 1960 étaient souvent liés à :", "l'Opus Dei", "la Phalange de 1933", "le PCE", "ETA"),
    Q(QE("el desarrollismo"), "la croissance économique des années 1960", "le développement durable", "le désarmement", "la décolonisation"),
    Q("Dans les années 1960, une source majeure de devises pour l'Espagne est :", "le tourisme et l'argent des émigrés", "le pétrole", "l'or des Amériques", "l'aide soviétique"),
    Q("Le slogan touristique franquiste des années 1960 était :", "*Spain is different*", "*Viva la diferencia*", "*España para todos*", "*Sol y sombra*"),
    Q("Le scandale financier *Matesa* éclate en :", "1969", "1959", "1975", "1981"),
    Q("L'exode rural des années 1960 conduit beaucoup d'Andalous et d'Estrémègnes vers :", "Madrid, la Catalogne et le Pays basque", "la Galice", "les Canaries", "l'Aragon rural"),
    Q("Le *Seiscientos* (Seat 600) est le symbole :", "de l'accès des classes moyennes à l'automobile", "de l'armée franquiste", "de la guerre civile", "de la Movida"),
])
lot("civ", "L'opposition au franquisme : le PCE (Santiago Carrillo), le PSOE en exil, le « *contubernio de Múnich* » (1962), les étudiants, l'Église post-conciliaire (Tarancón), ETA, le FRAP.", [
    Q("Le secrétaire général du PCE pendant la fin du franquisme est :", "Santiago Carrillo", "Felipe González", "Adolfo Suárez", "Manuel Fraga"),
    Q("La réunion d'opposants à Munich en 1962 a été qualifiée par le régime de :", "*contubernio*", "*cruzada*", "*reconquista*", "*movida*"),
    Q("Le cardinal Tarancón incarne :", "l'Église qui prend ses distances avec le régime", "l'Église la plus franquiste", "l'Opus Dei", "le carlisme"),
    Q("Au congrès de Suresnes (1974), la direction du PSOE revient à :", "Felipe González", "Santiago Carrillo", "Rodolfo Llopis", "Enrique Tierno Galván"),
    Q("Dolores Ibárruri était surnommée :", "*la Pasionaria*", "*la Movida*", "*la Generala*", "*la Roja*"),
    Q("ETA naît à la fin des années :", "1950", "1930", "1970", "1980"),
    Q("La *Junta Democrática* (1974) regroupe autour du PCE :", "des forces d'opposition", "des ministres franquistes", "des militaires", "des banquiers"),
    Q("En 1974, la révolution des Œillets met fin à la dictature :", "au Portugal", "en Grèce", "au Chili", "en Argentine"),
])
lot("civ", "La culture sous le franquisme : la censure (*Ley de Prensa* de Fraga, 1966), le cinéma (Berlanga, Bardem, Saura), la *Nova Cançó* (Raimon, Lluís Llach), l'exil intérieur.", [
    Q("La loi sur la presse de 1966, qui assouplit la censure préalable, est associée au ministre :", "Manuel Fraga", "Carrero Blanco", "Adolfo Suárez", "Arias Navarro"),
    Q("*L'estaca*, chanson symbole de résistance, est de :", "Lluís Llach", "Joan Manuel Serrat", "Raimon", "Paco Ibáñez"),
    Q("La *Nova Cançó* est un mouvement de chanson :", "en catalan", "en basque", "en galicien", "en castillan andalou"),
    Q("*Bienvenido, Mister Marshall* (1953) est un film de :", "Luis García Berlanga", "Carlos Saura", "Pedro Almodóvar", "Luis Buñuel"),
    Q("*Viridiana* de Buñuel (1961) a été :", "interdite en Espagne", "un film de propagande", "le film préféré de Franco", "tournée au Mexique en couleur"),
    Q("*Cría cuervos* (1976) est un film de :", "Carlos Saura", "Berlanga", "Almodóvar", "Amenábar"),
    Q(QE("el exilio interior"), "le repli des intellectuels restés en Espagne", "l'exil en Amérique", "la prison", "l'exode rural"),
    Q("*Tiempo de silencio* (1962), roman de la mise en question du régime, est de :", "Luis Martín-Santos", "Camilo José Cela", "Rafael Chirbes", "Javier Cercas"),
])
lot("civ", "Le vocabulaire de la répression et de la contestation : *la represión*, *la detención*, *el preso político*, *la huelga*, *la manifestación clandestina*, *el estado de excepción*.", [
    Q(QE("el estado de excepción"), "l'état d'urgence (suspension des libertés)", "l'État d'exception culturelle", "l'état de santé", "l'exception juridique"),
    Q(QE("el preso político"), "le prisonnier politique", "le président politique", "la presse politique", "le précis politique"),
    Q(QE("la Dirección General de Seguridad"), "le siège de la police politique (Puerta del Sol)", "la direction de la sécurité routière", "le ministère de l'Armée", "la Banque d'Espagne"),
    Q(QE("el Tribunal de Orden Público (TOP)"), "le tribunal chargé des délits politiques", "le tribunal suprême", "la Cour constitutionnelle", "le tribunal de commerce"),
    Q(QE("la clandestinidad"), "la clandestinité", "la clarté", "la clandestine", "la classe"),
    Q(QE("el chivato"), "le mouchard", "le chevreau", "le gardien", "le complice"),
    Q(QE("la checa / el calabozo"), "le cachot", "le chèque", "la cabane", "le château"),
    Q(QE("la amnistía"), "l'amnistie", "l'amnésie", "l'amitié", "l'armistice"),
])
lot("civ", "Lexique de la dictature, à bien distinguer : *el Caudillo* (Franco), *El Pardo* (sa résidence), *la Cruzada* (la guerre selon le régime), *los vencidos* (les vaincus), *el maquis* (la guérilla).", [
    Q(QE("el Caudillo"), "le titre de Franco (chef)", "le cavalier", "le caudal (débit)", "le chef de la police"),
    Q(QE("El Pardo"), "le palais, résidence de Franco près de Madrid", "le parti de Franco", "une prison", "un journal"),
    Q(QE("la Cruzada"), "la guerre civile vue par le régime comme croisade", "le carrefour", "la croisière", "une procession"),
    Q(QE("los vencidos"), "les vaincus", "les vainqueurs", "les vendus", "les voisins"),
    Q(QE("el maquis"), "la guérilla antifranquiste des montagnes", "le maquillage", "le maquereau", "la machine"),
    Q(QE("el nacionalcatolicismo"), "l'alliance du régime et de l'Église catholique", "le nationalisme basque", "le catholicisme social de gauche", "la laïcité"),
    Q(QE("la autarquía"), "l'autarcie économique des années 1940", "l'autorité", "l'autonomie régionale", "l'autocritique"),
    Q(QE("los años del hambre"), "les années de famine de l'après-guerre", "les années de grève", "les années de prospérité", "les années de la Movida"),
])
lot("civ", "Chronologie : 22 novembre 1975 (Juan Carlos roi), juillet 1976 (Suárez), 15 décembre 1976 (référendum de la Loi pour la réforme politique), 15 juin 1977 (élections), 6 décembre 1978 (Constitution).", [
    Q("Juan Carlos est proclamé roi le :", "22 novembre 1975", "20 novembre 1975", "6 décembre 1978", "23 février 1981"),
    Q("Adolfo Suárez devient président du gouvernement en :", "juillet 1976", "novembre 1975", "juin 1977", "décembre 1978"),
    Q("La *Ley para la Reforma Política* est approuvée par référendum le :", "15 décembre 1976", "15 juin 1977", "6 décembre 1978", "9 avril 1977"),
    Q("Les premières élections démocratiques depuis 1936 ont lieu le :", "15 juin 1977", "6 décembre 1978", "28 octobre 1982", "15 décembre 1976"),
    Q("La Constitution est approuvée par référendum le :", "6 décembre 1978", "15 juin 1977", "23 février 1981", "1er janvier 1986"),
    Q("Le PSOE de Felipe González gagne les élections avec la majorité absolue en :", "octobre 1982", "juin 1977", "mars 1979", "juin 1986"),
    Q("La tentative de coup d'État du lieutenant-colonel Tejero a lieu le :", "23 février 1981", "20 novembre 1975", "11 mars 2004", "15 juin 1977"),
    Q("L'Espagne entre dans la CEE le :", "1er janvier 1986", "6 décembre 1978", "1er janvier 1999", "1er janvier 1977"),
])
lot("civ", "Les acteurs : Adolfo Suárez (UCD), Juan Carlos Ier, Torcuato Fernández-Miranda (stratège de la réforme), Santiago Carrillo (PCE), Felipe González (PSOE), Manuel Fraga (Alianza Popular).", [
    Q("Le parti centriste d'Adolfo Suárez s'appelle :", "UCD (*Unión de Centro Democrático*)", "AP (*Alianza Popular*)", "PSOE", "CiU"),
    Q("Le parti de droite fondé par Manuel Fraga en 1976 est :", "*Alianza Popular*", "UCD", "PNV", "*Fuerza Nueva*"),
    Q("Torcuato Fernández-Miranda, président des Cortes, est connu pour avoir conçu :", "la réforme « de la loi à la loi »", "le coup d'État de 1981", "la Constitution de 1931", "la Movida"),
    Q("Le roi Juan Carlos s'adresse au pays à la télévision pendant la nuit :", "du 23-F", "de la mort de Franco", "des élections de 1977", "de l'adhésion à l'OTAN"),
    Q("Le successeur d'Adolfo Suárez en 1981 est :", "Leopoldo Calvo-Sotelo", "Felipe González", "Manuel Fraga", "José María Aznar"),
    Q("Josep Tarradellas, président de la Generalitat en exil, revient en 1977 en déclarant :", "« *Ciutadans de Catalunya, ja sóc aquí!* »", "« *Atado y bien atado* »", "« *¡Quieto todo el mundo!* »", "« *España ha dejado de ser católica* »"),
    Q("La phrase « *¡Quieto todo el mundo!* » est prononcée par :", "Antonio Tejero au Congrès", "Adolfo Suárez", "Franco", "Santiago Carrillo"),
    Q("La Pasionaria revient en Espagne en :", "1977", "1975", "1982", "1969"),
])
lot("civ", "Les étapes clés : *Ley para la Reforma Política* (« *harakiri* » des Cortes franquistes), légalisation du PCE (*Sábado Santo Rojo*, 9 avril 1977), *Ley de Amnistía* (octobre 1977), *Pactos de la Moncloa*.", [
    Q("Le PCE est légalisé le 9 avril 1977, jour surnommé :", "*Sábado Santo Rojo*", "*Domingo Sangriento*", "*Viernes Negro*", "*Lunes de Pascua*"),
    Q("Les *Pactos de la Moncloa* (octobre 1977) sont surtout des accords :", "économiques et sociaux", "militaires", "avec l'Église", "avec le Maroc"),
    Q("En approuvant la Loi pour la réforme politique, les Cortes franquistes ont fait :", "leur « *harakiri* »", "leur « *cruzada* »", "un coup d'État", "une révolution"),
    Q("La loi d'amnistie d'octobre 1977 a aussi eu pour effet :", "d'empêcher de juger les crimes du franquisme", "de rétablir la peine de mort", "d'interdire le PCE", "d'expulser les exilés"),
    Q("Le « pacte de l'oubli » (*pacto del olvido*) désigne :", "le consensus tacite pour ne pas solder les comptes du passé", "un traité international", "une loi de 2007", "un accord économique"),
    Q("La transition espagnole est souvent qualifiée de :", "transition « pactée » ou « consensuelle »", "révolution violente", "transition imposée par l'armée", "transition par la guerre"),
    Q("Les « sept pères de la Constitution » (*ponentes*) comptent notamment :", "Manuel Fraga et Jordi Solé Tura", "Franco et Carrero Blanco", "Felipe González et Alfonso Guerra", "Suárez et Juan Carlos"),
    Q("Les statuts d'autonomie du Pays basque et de la Catalogne sont approuvés en :", "1979", "1975", "1986", "1992"),
])
lot("civ", "Les violences de la Transition : massacre d'Atocha (avocats du travail, janvier 1977), attentats d'ETA et des GRAPO, extrême droite, coup d'État du 23-F.", [
    Q("Le massacre d'Atocha (24 janvier 1977) vise :", "des avocats du travail liés au PCE et à CCOO", "des militaires", "des touristes", "des ministres de l'UCD"),
    Q("Les années de plomb de la Transition sont marquées par la violence :", "d'ETA, des GRAPO et de l'extrême droite", "de l'armée française", "des carlistes uniquement", "des syndicats agricoles"),
    Q("Le coup d'État du 23-F échoue notamment grâce :", "à l'intervention télévisée du roi", "à l'armée américaine", "à une grève générale", "à la démission de Tejero"),
    Q("Pendant le 23-F, le général qui fait sortir les chars à Valence est :", "Jaime Milans del Bosch", "Alfonso Armada", "Gutiérrez Mellado", "Francisco Franco"),
    Q("Pendant le 23-F, le vice-président qui tient tête aux putschistes est :", "le général Gutiérrez Mellado", "Manuel Fraga", "Felipe González", "Santiago Carrillo"),
    Q(QE("el ruido de sables"), "la menace de coup d'État militaire", "le bruit des sabots", "une fête militaire", "une danse"),
    Q(QE("el golpismo"), "la tendance putschiste", "le golf", "le gaspillage", "la gourmandise"),
    Q(QE("los años de plomo"), "les années de terrorisme", "les années de crise du plomb", "les années de la Movida", "les années de prospérité"),
])
lot("civ", "La société de la Transition : *el destape* (fin de la censure des corps), *la Movida madrileña*, loi sur le divorce (1981), libération des mœurs, *el desencanto* (désenchantement).", [
    Q(QE("el desencanto"), "la désillusion politique après l'espoir de la Transition", "la fin d'un sort magique", "la déception amoureuse", "le désenchantement religieux"),
    Q(QE("el destape"), "la fin de la censure sur la nudité au cinéma et dans la presse", "l'ouverture des frontières", "la fin du couvre-feu", "le débouchage des bouteilles"),
    Q("La *Movida madrileña* est associée notamment à :", "Pedro Almodóvar et Alaska", "Franco et Carrero Blanco", "Lorca et Machado", "Cervantes et Lope"),
    Q("La loi autorisant le divorce en Espagne date de :", "1981", "1978", "1975", "1932"),
    Q("*El desencanto* (1976), documentaire de Jaime Chávarri, porte sur :", "la famille du poète franquiste Leopoldo Panero", "Franco", "la Movida", "le roi"),
    Q("Le maire de Madrid emblématique de la Movida est :", "Enrique Tierno Galván", "Manuel Fraga", "Adolfo Suárez", "José Luis Garci"),
    Q("La peine de mort est abolie (sauf en temps de guerre) par :", "la Constitution de 1978", "la loi de 1975", "le 23-F", "les Pactos de la Moncloa"),
    Q("Le quotidien *El País*, symbole de la Transition, est fondé en :", "1976", "1939", "1990", "1966"),
])
lot("civ", "La Constitution de 1978 : monarchie parlementaire, État des autonomies (titre VIII), aconfessionnalité, droits fondamentaux ; *nacionalidades y regiones*.", [
    Q("Selon la Constitution de 1978, la forme politique de l'État espagnol est :", "la monarchie parlementaire", "la république fédérale", "la monarchie absolue", "la république présidentielle"),
    Q("Le titre de la Constitution consacré à l'organisation territoriale (les autonomies) est le :", "titre VIII", "titre I", "titre préliminaire", "titre X"),
    Q("La Constitution reconnaît « *el derecho a la autonomía de las nacionalidades y regiones* » dans l'article :", "2", "1", "155", "14"),
    Q("L'article 155, appliqué en 2017, permet à l'État :", "d'intervenir dans une communauté autonome", "de dissoudre l'armée", "de changer de roi", "de déclarer la guerre"),
    Q("Selon la Constitution, l'État espagnol est :", "non confessionnel (*aconfesional*)", "officiellement catholique", "officiellement laïque à la française", "musulman et chrétien"),
    Q("Le *Tribunal Constitucional* est chargé :", "de contrôler la constitutionnalité des lois", "de juger les crimes ordinaires", "d'élire le roi", "de nommer les évêques"),
    Q("Le *Defensor del Pueblo* est :", "le défenseur des droits des citoyens", "le chef de la police", "le président du Sénat", "un avocat de la Couronne"),
    Q("Le Jour de la Constitution, férié en Espagne, est le :", "6 décembre", "12 octobre", "20 novembre", "23 février"),
])
lot("civ", "La Transition dans la mémoire et la fiction : romans (*Los viejos amigos* de Chirbes, *Anatomía de un instante* de Cercas sur le 23-F), séries (*Cuéntame cómo pasó*), débats sur le *régimen del 78*.", [
    Q("*Anatomía de un instante* (2009), récit sur le 23-F, est de :", "Javier Cercas", "Rafael Chirbes", "Almudena Grandes", "Antonio Muñoz Molina"),
    Q("La série télévisée qui raconte la vie d'une famille de 1968 à la démocratie s'appelle :", "*Cuéntame cómo pasó*", "*La casa de papel*", "*Aquí no hay quien viva*", "*Cuéntame un cuento*"),
    Q("L'expression *régimen del 78* est employée par certains critiques pour désigner :", "le système politique issu de la Constitution de 1978", "le franquisme", "la Seconde République", "la monarchie absolue"),
    Q("Dans le documentaire *El silencio de otros* (2018), des victimes du franquisme cherchent justice devant :", "la justice argentine (*querella argentina*)", "la Cour européenne de football", "l'ONU à Genève", "le Vatican"),
    Q("La critique de la Transition par la gauche lui reproche surtout :", "l'impunité des responsables franquistes", "la légalisation du PCE", "l'adhésion à la CEE", "la Constitution elle-même uniquement"),
    Q("Le premier gouvernement socialiste de 1982 est présidé par :", "Felipe González", "Adolfo Suárez", "Santiago Carrillo", "José Luis Rodríguez Zapatero"),
    Q("L'Espagne entre dans l'OTAN en :", "1982", "1975", "1986", "1992"),
    Q("En 1986, un référendum confirme :", "le maintien de l'Espagne dans l'OTAN", "l'entrée dans l'euro", "la monarchie", "la Constitution"),
])
lot("civ", "Lexique politique pour commenter : *la ruptura* (rupture), *la reforma*, *el consenso*, *la legalización*, *los comicios* (élections), *la carta magna* (la Constitution), *el franquismo sociológico*.", [
    Q(QE("la carta magna"), "la Constitution", "la grande lettre", "la charte des droits médiévale uniquement", "le décret royal"),
    Q(QE("los comicios"), "les élections", "les comiques", "les comités", "les commissions"),
    Q(QE("la ruptura pactada"), "la rupture négociée", "la rupture du pacte", "la rupture amoureuse", "le pacte rompu"),
    Q(QE("el consenso"), "le consensus", "le consentement", "le conseil", "le sens commun"),
    Q(QE("el franquismo sociológico"), "la persistance des valeurs franquistes dans la société", "l'étude sociologique de Franco", "le parti franquiste", "la sociologie de l'armée"),
    Q(QE("la reconciliación nacional"), "la réconciliation nationale", "la reconnaissance nationale", "la reconstruction nationale", "la réconciliation familiale"),
    Q(QE("el continuismo"), "la volonté de prolonger le franquisme", "la continuité de la République", "l'esprit de continuité scolaire", "la contestation"),
    Q(QE("la legalización de los partidos"), "la légalisation des partis", "la légitimation des parties", "l'interdiction des partis", "la fusion des partis"),
])

# ============================================================ LANGAGES
lot("lng", "Les variétés de l'espagnol : *voseo* (Río de la Plata, Amérique centrale), *seseo* (Amérique, Canaries, Andalousie), *yeísmo* (*ll* = *y*), *ustedes* pour la 2e personne du pluriel en Amérique.", [
    Q("Le *yeísmo* consiste à :", "prononcer *ll* et *y* de la même façon", "remplacer *tú* par *vos*", "prononcer le *z* comme un *s*", "supprimer le *d* final"),
    Q("Avec le *voseo* rioplatense, « tu es » se dit :", "*vos sos*", "*vos eres*", "*vos sois*", "*vos es*"),
    Q("Avec le *voseo* rioplatense, l'impératif de *venir* est :", "*vení*", "*ven*", "*venid*", "*venga*"),
    Q("En Amérique latine, la forme *vosotros* est remplacée par :", "*ustedes*", "*vos*", "*nosotros*", "*ellos*"),
    Q("Le *seseo* est généralisé :", "en Amérique hispanique et aux Canaries", "à Madrid", "en Castille du Nord", "au Pays basque"),
    Q("Le *rehilamiento* (*ll / y* prononcés comme « ch » ou « j » français) est typique :", "de Buenos Aires", "de Madrid", "de Mexico", "de Bogota"),
    Q("En Espagne, « ordinateur » se dit *ordenador* ; en Amérique, plutôt :", "*computadora*", "*ordenador*", "*máquina*", "*calculador*"),
    Q("L'institution qui fixe la norme de l'espagnol avec les académies américaines est :", "la *Real Academia Española* (RAE)", "l'*Instituto Cervantes*", "l'Unesco", "l'*Universidad de Salamanca*"),
])

# ============================================================ CIVILISATION (suite)
lot("civ", "Les autonomies pendant la Transition : retour de Tarradellas (1977), statuts de Sau (Catalogne) et de Guernica (Pays basque) en 1979, référendum andalou du 28 février 1980 ; 17 communautés autonomes.", [
    Q("En rentrant d'exil en 1977, Josep Tarradellas lance depuis Barcelone :", "« *Ciutadans de Catalunya, ja sóc aquí* »", "« *No pasarán* »", "« *Puedo prometer y prometo* »", "« *Atado y bien atado* »"),
    Q("Le statut d'autonomie de la Catalogne de 1979 est appelé :", "le *Estatut de Sau*", "le *Estatuto de Guernica*", "le *Pacto de la Moncloa*", "la *Ley de Amnistía*"),
    Q("Le statut d'autonomie du Pays basque de 1979 est appelé :", "le *Estatuto de Guernica*", "le *Estatut de Sau*", "le *Estatuto de Santiago*", "le *Fuero Juzgo*"),
    Q("Le 28 février 1980, jour de son référendum d'autonomie, est devenu la fête :", "de l'Andalousie", "de la Catalogne", "de la Galice", "de Madrid"),
    Q("Aujourd'hui, l'Espagne compte :", "17 communautés autonomes et 2 villes autonomes", "50 communautés autonomes", "5 communautés autonomes", "12 régions sans autonomie"),
    Q(QE("el lehendakari"), "le président du gouvernement basque", "le roi", "le président de la Generalitat", "le maire de Bilbao"),
    Q("Le gouvernement autonome de la Galice s'appelle :", "*la Xunta*", "*la Generalitat*", "*el Cabildo*", "*la Diputación del Reino*"),
    Q("La grande manifestation catalane de la *Diada* (11 septembre) qui réclame l'autonomie a lieu en :", "1977", "1939", "1992", "2017"),
])

# ============================================================ LANGAGES (cycle 4)
lot("lng", "Les langues d'Espagne : le castillan, langue officielle de l'État (article 3 de la Constitution) ; langues coofficielles : catalan (et valencien), galicien, basque (euskera), aranais.", [
    Q("D'après l'article 3 de la Constitution de 1978, la langue officielle de l'État est :", "le castillan", "le catalan", "le latin", "le basque"),
    Q("La langue coofficielle du Pays basque est :", "*el euskera*", "*el gallego*", "*el bable*", "*el aranés*"),
    Q("Le basque se distingue des autres langues d'Espagne car :", "il n'est pas une langue indo-européenne", "il dérive du latin", "il s'écrit en caractères arabes", "il n'est plus parlé"),
    Q("La langue la plus proche du portugais est :", "le galicien", "le catalan", "le basque", "l'aranais"),
    Q("L'aranais, coofficiel en Catalogne, est une variété :", "de l'occitan", "du basque", "du castillan", "du portugais"),
    Q("Dans la Communauté valencienne, la langue coofficielle s'appelle officiellement :", "*el valenciano*", "*el euskera*", "*el gallego*", "*el bable*"),
    Q("Sous le franquisme, les langues régionales étaient :", "réprimées dans la vie publique", "obligatoires à l'école", "seules langues officielles", "enseignées à l'université uniquement"),
    Q("« Bonjour » se dit *Bon dia* en :", "catalan", "basque", "galicien", "castillan"),
])
lot("lng", "Les langues amérindiennes : quechua (Empire inca, Pérou, Bolivie), guarani (coofficiel au Paraguay), nahuatl (Aztèques, Mexique), aymara (lac Titicaca), maya (Yucatán, Guatemala), mapudungun (Mapuches, Chili).", [
    Q("La langue de l'Empire inca, encore parlée au Pérou et en Bolivie, est :", "le quechua", "le nahuatl", "le guarani", "le maya"),
    Q("Le pays où le guarani est langue officielle aux côtés de l'espagnol est :", "le Paraguay", "le Mexique", "le Chili", "Cuba"),
    Q("La langue des Aztèques (*mexicas*) est :", "le nahuatl", "le quechua", "l'aymara", "le mapudungun"),
    Q("Le mapudungun est la langue des :", "Mapuches du Chili et d'Argentine", "Mayas du Yucatán", "Incas du Pérou", "Taïnos des Antilles"),
    Q("L'aymara est surtout parlé autour du lac :", "Titicaca", "Nicaragua", "Maracaibo", "Atitlán"),
    Q("Le pays qui reconnaît 36 langues indigènes comme officielles, avec l'espagnol, est :", "la Bolivie", "l'Espagne", "l'Argentine", "l'Uruguay"),
    Q("Les langues mayas sont surtout parlées :", "au Guatemala et dans le sud du Mexique", "en Patagonie", "dans les Andes du Pérou", "aux Canaries"),
    Q("Le *Popol Vuh* est un texte sacré :", "maya (k'iche')", "inca", "aztèque", "guarani"),
])
lot("lng", "Les emprunts de l'espagnol : au nahuatl (*chocolate, tomate, aguacate, cacahuete*), au taïno (*huracán, canoa, hamaca, barbacoa*), au quechua (*papa, cancha, cóndor*), à l'arabe (*almohada, aceite, azúcar, ojalá*).", [
    Q("Le mot *chocolate* vient :", "du nahuatl", "de l'arabe", "du latin", "du basque"),
    Q("Le mot *huracán* vient :", "du taïno (Antilles)", "du nahuatl", "de l'arabe", "de l'anglais"),
    Q("Le mot *papa* (pomme de terre, en Amérique) vient :", "du quechua", "de l'arabe", "du grec", "du taïno"),
    Q("Le mot *almohada* (oreiller) vient :", "de l'arabe", "du nahuatl", "du quechua", "du latin"),
    Q("Le mot *ojalá* vient d'une expression arabe qui signifie :", "« si Dieu le veut »", "« bonjour »", "« au revoir »", "« merci »"),
    Q("Le mot *aguacate* (avocat) vient :", "du nahuatl", "du quechua", "du taïno", "de l'arabe"),
    Q("Le mot *hamaca* (hamac) vient :", "du taïno", "de l'arabe", "du nahuatl", "du basque"),
    Q("Le mot *aceite* (huile) vient :", "de l'arabe", "du latin", "du quechua", "du taïno"),
])
lot("lng", "La langue espagnole dans le monde : environ 500 millions de locuteurs natifs ; le Mexique, premier pays hispanophone ; la RAE (1713, « *Limpia, fija y da esplendor* »), l'Instituto Cervantes (1991), la grammaire de Nebrija (1492).", [
    Q("Le premier pays hispanophone du monde par le nombre de locuteurs est :", "le Mexique", "l'Espagne", "l'Argentine", "la Colombie"),
    Q("L'espagnol compte environ :", "500 millions de locuteurs natifs", "50 millions", "5 milliards", "100 000"),
    Q("La devise de la *Real Academia Española* est :", "« *Limpia, fija y da esplendor* »", "« *Plus ultra* »", "« *Tanto monta* »", "« *Libertad, igualdad, fraternidad* »"),
    Q("La *Real Academia Española* a été fondée en :", "1713", "1492", "1978", "1898"),
    Q("La première grammaire du castillan, publiée en 1492, est l'œuvre de :", "Antonio de Nebrija", "Miguel de Cervantes", "Alfonso X", "Lope de Vega"),
    Q("L'institution publique espagnole qui diffuse la langue et la culture dans le monde (1991) est :", "l'*Instituto Cervantes*", "la *Casa de Velázquez*", "la RAE", "l'*Institut Ramon Llull*"),
    Q("Le prix littéraire le plus prestigieux de langue espagnole est :", "le *Premio Cervantes*", "le *Premio Planeta*", "le *Premio Goya*", "le *Premio Nadal*"),
    Q("Le pays où l'espagnol est la langue maternelle de dizaines de millions d'habitants sans être officiel au niveau fédéral est :", "les États-Unis", "le Brésil", "le Portugal", "le Maroc"),
])
lot("lng", "Le *spanglish* et les anglicismes : *parquear* (*aparcar, estacionar*), *lonche* (*almuerzo*), *troca* (*camión*), *marqueta* (*mercado*), *rufo* (*techo*) ; l'espagnol des États-Unis.", [
    Q("Le *spanglish* est :", "un mélange d'espagnol et d'anglais parlé aux États-Unis", "un dialecte des Canaries", "l'espagnol des Philippines", "l'argot de Madrid"),
    Q("En *spanglish*, *parquear* correspond à l'espagnol standard :", "*aparcar / estacionar*", "*pasear*", "*parar*", "*parecer*"),
    Q("En *spanglish*, *troca* correspond à l'espagnol standard :", "*camión*", "*tren*", "*trozo*", "*tienda*"),
    Q("En *spanglish*, *lonche* correspond à l'espagnol standard :", "*almuerzo*", "*luna*", "*lancha*", "*leche*"),
    Q("En *spanglish*, *marqueta* correspond à l'espagnol standard :", "*mercado*", "*marca*", "*maleta*", "*mantequilla*"),
    Q("L'expression *spanglish* « *vacunar la carpeta* » signifie en espagnol standard :", "*aspirar la alfombra*", "*vacunar al niño*", "*cerrar la carpeta*", "*lavar el coche*"),
    Q("La RAE recommande de remplacer *e-mail* par :", "*correo electrónico*", "*carta*", "*mensaje de texto*", "*buzón*"),
    Q("La RAE recommande de remplacer *software* par :", "*programa informático*", "*ordenador*", "*pantalla*", "*teclado*"),
])
lot("lng", "Le langage de la peinture : Velázquez (*Las meninas*, 1656), Goya (*El 3 de mayo de 1808*), Picasso (*Guernica*, 1937), Dalí (*La persistencia de la memoria*), Frida Kahlo (*Las dos Fridas*), Diego Rivera (muralisme), Botero.", [
    Q("*Las meninas* (1656) est un tableau de :", "Velázquez", "Goya", "El Greco", "Murillo"),
    Q("*El 3 de mayo de 1808 en Madrid* (*Los fusilamientos*) est un tableau de :", "Goya", "Velázquez", "Picasso", "Sorolla"),
    Q("*Guernica* (1937), exposé au musée Reina Sofía, est l'œuvre de :", "Picasso", "Dalí", "Miró", "Goya"),
    Q("*La persistencia de la memoria*, avec ses montres molles, est de :", "Dalí", "Miró", "Picasso", "Botero"),
    Q("*Las dos Fridas* est un autoportrait de :", "Frida Kahlo", "Remedios Varo", "Leonora Carrington", "Maruja Mallo"),
    Q("Le muralisme mexicain est représenté notamment par :", "Diego Rivera", "Fernando Botero", "Joaquín Sorolla", "Francisco de Zurbarán"),
    Q("Le peintre colombien connu pour ses figures aux volumes exagérés est :", "Fernando Botero", "Diego Rivera", "Wifredo Lam", "Joan Miró"),
    Q("*El entierro del conde de Orgaz*, à Tolède, est de :", "El Greco", "Velázquez", "Goya", "Ribera"),
])
lot("lng", "Le langage du cinéma et de la bande dessinée : Buñuel (*Un perro andaluz*), Almodóvar, Guillermo del Toro, Alfonso Cuarón ; Quino (*Mafalda*), Ibáñez (*Mortadelo y Filemón*) ; *la viñeta*, *el bocadillo*, *el guion*, *el rodaje*.", [
    Q("*Mafalda* est une bande dessinée de :", "Quino (Argentine)", "Ibáñez (Espagne)", "Hergé (Belgique)", "Goscinny (France)"),
    Q("*Mortadelo y Filemón* est une bande dessinée de :", "Francisco Ibáñez", "Quino", "Max", "Paco Roca"),
    Q(QE("la viñeta"), "la case d'une bande dessinée", "la vignette automobile", "la vigne", "la bulle"),
    Q(QE("el bocadillo") + " (en bande dessinée)", "la bulle", "la case", "la planche", "le dessinateur"),
    Q(QE("el rodaje"), "le tournage d'un film", "le scénario", "le montage", "la projection"),
    Q("*Un perro andaluz* (1929) est un film de :", "Luis Buñuel et Salvador Dalí", "Pedro Almodóvar", "Carlos Saura", "Guillermo del Toro"),
    Q("*El laberinto del fauno* (2006) est un film de :", "Guillermo del Toro", "Alfonso Cuarón", "Alejandro Amenábar", "Pedro Almodóvar"),
    Q("*Roma* (2018), en noir et blanc, est un film de :", "Alfonso Cuarón", "Alejandro González Iñárritu", "Luis Buñuel", "Icíar Bollaín"),
])
lot("lng", "Les codes sociaux et le langage du corps : *dar dos besos*, *tutear / tratar de usted*, *la sobremesa*, le dîner tardif, *el piropo*, le geste « *¡ojo!* », « *¡Que aproveche!* ».", [
    Q("En Espagne, pour saluer un ami, on fait en général :", "*dos besos*", "un seul baiser", "trois baisers", "une révérence"),
    Q(QE("tutear"), "tutoyer", "tuer", "téléphoner", "tousser"),
    Q(QE("tratar de usted"), "vouvoyer", "traiter quelqu'un mal", "soigner", "négocier"),
    Q(QE("la sobremesa"), "le moment passé à table à discuter après le repas", "le dessert", "la nappe", "le buffet"),
    Q("En Espagne, on dîne en général vers :", "21 h ou 22 h", "18 h", "17 h", "minuit passé toujours"),
    Q(QE("el piropo"), "un compliment adressé dans la rue", "un pourboire", "un toast", "une insulte"),
    Q("Le geste de tirer la paupière inférieure avec l'index accompagne l'interjection :", "*¡Ojo!* (attention !)", "*¡Olé!*", "*¡Salud!*", "*¡Basta!*"),
    Q("« Bon appétit » se dit couramment :", "*¡Que aproveche!*", "*¡Salud!*", "*¡Buen viaje!*", "*¡Enhorabuena!*"),
])
lot("lng", "Le langage de la musique et de la danse : flamenco (Andalousie, Unesco 2010), tango (Río de la Plata, Carlos Gardel), mariachi (Mexique), cumbia (Colombie), son (Cuba), reggaeton (Porto Rico), cueca (Chili).", [
    Q("Le flamenco est né :", "en Andalousie", "en Galice", "en Argentine", "au Mexique"),
    Q("Le tango est né :", "sur les rives du Río de la Plata (Buenos Aires, Montevideo)", "à Séville", "à La Havane", "à Mexico"),
    Q("Carlos Gardel est une légende :", "du tango", "du flamenco", "de la salsa", "du mariachi"),
    Q("Le mariachi est une musique traditionnelle :", "du Mexique", "du Pérou", "de Cuba", "d'Espagne"),
    Q("La cumbia est une musique et une danse surtout associées à :", "la Colombie", "l'Espagne", "l'Argentine", "le Chili"),
    Q("Le reggaeton s'est développé surtout à :", "Porto Rico", "Madrid", "Buenos Aires", "Lima"),
    Q("La danse nationale du Chili est :", "la *cueca*", "la *sardana*", "la *jota*", "la *muñeira*"),
    Q("Dans le flamenco, *el cante* désigne :", "le chant", "la danse", "la guitare", "les claquements de mains"),
])
lot("lng", "Le langage des médias : *el periódico*, *la portada* (la une), *el titular*, *el bulo* (fausse nouvelle), *la prensa del corazón*, *la tertulia*, *las redes sociales* ; *El País* fondé en 1976.", [
    Q(QE("la portada") + " (d'un journal)", "la une", "la porte", "la dernière page", "l'abonnement"),
    Q(QE("el titular"), "le gros titre d'un article", "le titulaire d'un compte", "le journaliste", "l'éditorial"),
    Q(QE("un bulo"), "une fausse nouvelle", "un bulletin", "une bulle", "un scoop vérifié"),
    Q(QE("la prensa del corazón"), "la presse people", "la presse médicale", "la presse sportive", "la presse religieuse"),
    Q(QE("una tertulia") + " (à la radio ou à la télévision)", "un débat entre chroniqueurs", "un jeu télévisé", "un dessin animé", "une publicité"),
    Q("Le quotidien *El País*, symbole de la Transition, est fondé en :", "1976", "1936", "1956", "1996"),
    Q(QE("hacerse viral"), "se diffuser massivement sur internet", "tomber malade", "devenir célèbre au cinéma", "se faire vacciner"),
    Q(QE("el locutor"), "le présentateur de radio", "le locataire", "le lecteur de journal", "le photographe"),
])
lot("lng", "Les jeux de langue : *los refranes* (proverbes), *los trabalenguas* (virelangues), *las greguerías* de Ramón Gómez de la Serna (« humour + métaphore »).", [
    Q("« *Más vale tarde que nunca* » signifie :", "mieux vaut tard que jamais", "le temps, c'est de l'argent", "après la pluie le beau temps", "qui ne risque rien n'a rien"),
    Q("« *A quien madruga, Dios le ayuda* » correspond à :", "l'avenir appartient à ceux qui se lèvent tôt", "aide-toi, le ciel t'aidera", "la nuit porte conseil", "rien ne sert de courir"),
    Q("« *Perro ladrador, poco mordedor* » correspond à :", "chien qui aboie ne mord pas", "qui aime bien châtie bien", "les chiens ne font pas des chats", "chat échaudé craint l'eau froide"),
    Q("« *Dime con quién andas y te diré quién eres* » correspond à :", "dis-moi qui tu fréquentes, je te dirai qui tu es", "qui se ressemble s'assemble toujours", "loin des yeux, loin du cœur", "on n'est jamais si bien servi que par soi-même"),
    Q("« *En boca cerrada no entran moscas* » invite à :", "savoir se taire", "manger lentement", "ouvrir les fenêtres", "dire toujours la vérité"),
    Q(QE("un trabalenguas"), "un virelangue", "un traducteur", "une langue morte", "un dictionnaire"),
    Q("Les *greguerías* sont l'invention de :", "Ramón Gómez de la Serna", "Federico García Lorca", "Miguel de Unamuno", "Gloria Fuertes"),
    Q("« *No por mucho madrugar amanece más temprano* » correspond à :", "rien ne sert de courir, il faut partir à point", "l'avenir appartient à ceux qui se lèvent tôt", "le jour se lève à l'est", "il faut battre le fer tant qu'il est chaud"),
])

# ============================================================ VIVRE ENTRE GÉNÉRATIONS (Seconde)
lot("gen", "La famille : *los abuelos, los nietos, los bisabuelos, el yerno, la nuera, los suegros, los parientes* (faux ami : la parenté, pas les parents), *los padres*.", [
    Q(QE("los nietos"), "les petits-enfants", "les neveux", "les grands-parents", "les enfants"),
    Q(QE("los bisabuelos"), "les arrière-grands-parents", "les grands-parents", "les beaux-parents", "les oncles"),
    Q(QE("el yerno"), "le gendre", "le beau-père", "le beau-frère", "le cousin"),
    Q(QE("la nuera"), "la belle-fille (épouse du fils)", "la belle-mère", "la nièce", "la marraine"),
    Q(QE("los suegros"), "les beaux-parents", "les grands-parents", "les sœurs", "les voisins"),
    Q(QE("los parientes"), "les membres de la famille (la parenté)", "les parents (père et mère)", "les patients", "les amis"),
    Q("« Les parents » (père et mère) se dit :", "*los padres*", "*los parientes*", "*los abuelos*", "*los padrinos*"),
    Q(QE("el hermanastro"), "le demi-frère", "le frère jumeau", "le frère aîné", "le beau-frère"),
])
lot("gen", "Les générations littéraires : la *Generación del 98* (Unamuno, Machado, Baroja, Azorín, Valle-Inclán), la *Generación del 27* (Lorca, Alberti, Cernuda, Guillén, Aleixandre), le *Boom* latino-américain (García Márquez, Vargas Llosa, Cortázar, Fuentes).", [
    Q("La *Generación del 98* doit son nom à :", "la perte de Cuba, de Porto Rico et des Philippines en 1898", "la naissance de Lorca", "la fin de la guerre civile", "l'entrée dans l'Union européenne"),
    Q("La *Generación del 27* doit son nom à :", "l'hommage au poète Góngora pour le tricentenaire de sa mort", "un coup d'État", "la fondation de la RAE", "l'exposition de Séville"),
    Q("Federico García Lorca appartient à :", "la *Generación del 27*", "la *Generación del 98*", "le *Boom*", "la *Movida*"),
    Q("Miguel de Unamuno appartient à :", "la *Generación del 98*", "la *Generación del 27*", "le *Boom*", "la *Generación del 50*"),
    Q("Le poète de la *Generación del 27* qui reçoit le prix Nobel en 1977 est :", "Vicente Aleixandre", "Rafael Alberti", "Luis Cernuda", "Jorge Guillén"),
    Q("*Cien años de soledad* (1967), sommet du *Boom*, est de :", "Gabriel García Márquez", "Mario Vargas Llosa", "Julio Cortázar", "Carlos Fuentes"),
    Q("*Rayuela* (1963) est un roman de :", "Julio Cortázar", "Gabriel García Márquez", "Juan Rulfo", "Carlos Fuentes"),
    Q("Antonio Machado, auteur de *Campos de Castilla*, appartient à :", "la *Generación del 98*", "la *Generación del 27*", "le *Boom*", "la *Generación del 50*"),
])
lot("gen", "Mémoire et transmission : en Argentine, les *Madres* et les *Abuelas de Plaza de Mayo* (dictature de 1976-1983, *desaparecidos*, *nietos restituidos*) ; en Espagne, lois de mémoire (2007, 2022) et exhumations.", [
    Q("Les *Abuelas de Plaza de Mayo* recherchent :", "leurs petits-enfants enlevés sous la dictature", "leurs maris exilés", "les trésors de l'État", "des soldats morts aux Malouines"),
    Q("La dernière dictature militaire argentine a duré de :", "1976 à 1983", "1939 à 1975", "1973 à 1990", "1959 à 1989"),
    Q("Le symbole des *Madres de Plaza de Mayo* est :", "le foulard blanc", "l'œillet rouge", "le ruban jaune", "la colombe"),
    Q(QE("los desaparecidos"), "les personnes enlevées et assassinées en secret par la dictature", "les émigrés", "les morts de la guerre civile au combat", "les déserteurs"),
    Q("Les *nietos restituidos* sont :", "des enfants volés sous la dictature qui ont retrouvé leur véritable identité", "des petits-enfants héritiers", "des enfants adoptés à l'étranger", "des orphelins de guerre espagnols"),
    Q("En Espagne, la *Ley de Memoria Histórica* date de :", "2007", "1977", "1992", "2022"),
    Q("En Espagne, la *Ley de Memoria Democrática* date de :", "2022", "2007", "1978", "2011"),
    Q("La dépouille de Franco a été exhumée du *Valle de los Caídos* en :", "2019", "1975", "2007", "1982"),
])
lot("gen", "Le *Día de Muertos* au Mexique (1er et 2 novembre, Unesco 2008) : *la ofrenda*, *el altar*, *el pan de muerto*, *el cempasúchil*, *las calaveritas de azúcar*, *la Catrina* de José Guadalupe Posada.", [
    Q("Le *Día de Muertos* est célébré au Mexique les :", "1er et 2 novembre", "24 et 25 décembre", "5 et 6 janvier", "15 et 16 septembre"),
    Q(QE("la ofrenda"), "l'autel d'offrandes dédié aux défunts", "le cercueil", "la messe", "le cimetière"),
    Q("La fleur orange qui guide les âmes est :", "*el cempasúchil*", "*la rosa*", "*el clavel*", "*la buganvilla*"),
    Q("*La Catrina*, squelette élégant, a été créée par le graveur :", "José Guadalupe Posada", "Diego Rivera", "Frida Kahlo", "Rufino Tamayo"),
    Q("*Las calaveritas de azúcar* sont :", "des petites têtes de mort en sucre", "des bonbons à la menthe", "des gâteaux de Noël", "des masques en papier"),
    Q("Le *Día de Muertos* est inscrit au patrimoine immatériel de l'Unesco depuis :", "2008", "1968", "1998", "2018"),
    Q("Le film d'animation qui a popularisé le *Día de Muertos* en 2017 est :", "*Coco*", "*Encanto*", "*Ratatouille*", "*Vaiana*"),
    Q("Le *Día de Muertos* exprime surtout :", "le lien entre les vivants et leurs ancêtres disparus", "la peur de la mort", "la fin des récoltes uniquement", "l'indépendance du pays"),
])
lot("gen", "Les jeunes en Espagne : *los ninis* (ni études ni emploi), *los mileuristas*, l'émancipation tardive (vers 30 ans), un chômage des jeunes parmi les plus élevés d'Europe, le mouvement *15-M* (2011, *los indignados*).", [
    Q(QE("un nini"), "un jeune qui n'étudie pas et ne travaille pas", "un enfant gâté", "un bébé", "un jeune très diplômé"),
    Q(QE("un mileurista"), "un jeune salarié qui gagne environ 1 000 euros par mois", "un millionnaire", "un militaire", "un retraité"),
    Q("En Espagne, les jeunes quittent le domicile familial en moyenne vers :", "30 ans", "18 ans", "22 ans", "40 ans"),
    Q(QE("emanciparse"), "quitter le foyer familial et devenir autonome", "se marier", "émigrer", "faire grève"),
    Q("Le mouvement des *indignados* est né à Madrid le :", "15 mai 2011", "23 février 1981", "11 mars 2004", "20 novembre 1975"),
    Q("Le mouvement *15-M* a occupé à Madrid :", "la *Puerta del Sol*", "le *Parque del Retiro*", "le *Santiago Bernabéu*", "le *Palacio Real*"),
    Q("Le chômage des jeunes en Espagne est :", "parmi les plus élevés d'Europe", "le plus bas d'Europe", "inexistant", "égal à celui des retraités"),
    Q(QE("la generación perdida"), "la génération de jeunes sacrifiée par la crise", "la génération de la guerre civile", "les jeunes partis en vacances", "les enfants adoptés"),
])
lot("gen", "Le vieillissement : l'Espagne a l'une des espérances de vie les plus longues du monde (environ 83 ans) et une fécondité très basse (environ 1,1 à 1,2 enfant par femme) ; *la jubilación*, *los mayores*, *la España vaciada*.", [
    Q("L'espérance de vie en Espagne est d'environ :", "83 ans", "65 ans", "73 ans", "95 ans"),
    Q("La fécondité en Espagne est d'environ :", "1,1 à 1,2 enfant par femme", "3 enfants par femme", "2,5 enfants par femme", "5 enfants par femme"),
    Q(QE("la jubilación"), "la retraite", "la jubilation", "le jubilé", "le chômage"),
    Q(QE("los mayores"), "les personnes âgées", "les maires", "les adultes", "les majeurs uniquement"),
    Q(QE("la España vaciada"), "l'Espagne rurale qui se dépeuple", "l'Espagne après la crise financière", "les plages en hiver", "les villes la nuit"),
    Q(QE("una residencia de ancianos"), "une maison de retraite", "une résidence étudiante", "un hôpital pour enfants", "une auberge de jeunesse"),
    Q(QE("la tasa de natalidad"), "le taux de natalité", "la taxe de Noël", "la tasse de lait", "le taux de mortalité"),
    Q(QE("cuidar a los abuelos"), "s'occuper des grands-parents", "rendre visite aux grands-parents", "écouter les grands-parents", "hériter des grands-parents"),
])
lot("gen", "Œuvres sur les générations : *La casa de Bernarda Alba* (Lorca), *Cinco horas con Mario* (Delibes), *Cien años de soledad* (les Buendía), *Como agua para chocolate* (Esquivel), *La lengua de las mariposas* (Rivas), *Volver* (Almodóvar), *Alcarràs* (Carla Simón).", [
    Q("Dans *La casa de Bernarda Alba* (1936), la mère impose à ses filles :", "huit ans de deuil", "un mariage immédiat", "l'exil en Amérique", "d'entrer au couvent"),
    Q("*Cinco horas con Mario* (1966) de Delibes est :", "le monologue d'une veuve devant le corps de son mari", "un roman de guerre", "un récit de voyage", "une pièce comique"),
    Q("*Cien años de soledad* raconte l'histoire de plusieurs générations de la famille :", "Buendía", "Alba", "Ruiz", "Pérez"),
    Q("Dans *Como agua para chocolate*, Tita, la fille cadette, doit selon la tradition :", "s'occuper de sa mère jusqu'à sa mort au lieu de se marier", "hériter du ranch", "partir étudier à Mexico", "épouser le fils du voisin"),
    Q("*La lengua de las mariposas* raconte la relation entre le jeune Moncho et :", "son vieux maître d'école, don Gregorio", "son grand-père", "un prêtre", "un soldat"),
    Q("Le film *Alcarràs* (Carla Simón, Ours d'or 2022) montre une famille :", "de cultivateurs de pêches menacée d'expulsion", "de pêcheurs galiciens", "de mineurs asturiens", "d'émigrés en Allemagne"),
    Q("*Volver* (2006) de Pedro Almodóvar se déroule entre Madrid et :", "la Manche", "la Galice", "l'Andalousie", "les Canaries"),
    Q("L'auteur de *La lengua de las mariposas* est :", "Manuel Rivas", "Miguel Delibes", "Javier Cercas", "Carmen Martín Gaite"),
])
lot("gen", "Le lexique de la transmission et du conflit : *la brecha generacional* (fossé), *el relevo generacional*, *la herencia*, *heredar*, *el legado*, *criar*, *la crianza*, *el choque generacional*.", [
    Q(QE("la brecha generacional"), "le fossé entre les générations", "la brèche dans un mur", "la naissance d'une génération", "le divorce"),
    Q(QE("el relevo generacional"), "le passage de témoin d'une génération à l'autre", "le réveil", "la retraite anticipée", "le recensement"),
    Q(QE("heredar"), "hériter", "habiter", "héberger", "hésiter"),
    Q(QE("la herencia"), "l'héritage", "l'herbe", "l'hérésie", "l'horloge"),
    Q(QE("criar a los hijos"), "élever ses enfants", "crier sur ses enfants", "créer une famille", "inscrire ses enfants"),
    Q(QE("el legado"), "le legs, ce que l'on transmet", "le légat", "la loi", "le légume"),
    Q(QE("el choque generacional"), "le conflit entre générations", "un accident de voiture", "un choc électrique", "la réunion de famille"),
    Q(QE("transmitir valores"), "transmettre des valeurs", "transmettre une maladie", "émettre à la radio", "vendre des biens"),
])
lot("gen", "Les âges de la vie : *la infancia / la niñez*, *la adolescencia*, *la juventud*, *la madurez*, *la vejez*, *la tercera edad* ; *la quinceañera* (fête des 15 ans), *la mayoría de edad* (18 ans).", [
    Q(QE("la niñez"), "l'enfance", "la naissance", "la nièce", "la nuit"),
    Q(QE("la vejez"), "la vieillesse", "la veille", "la vérité", "la vengeance"),
    Q(QE("la tercera edad"), "le troisième âge", "la troisième année", "le tiers-monde", "la troisième fois"),
    Q("La *quinceañera* est une grande fête célébrée en Amérique latine pour :", "les 15 ans d'une jeune fille", "15 ans de mariage", "la quinzaine de Pâques", "le 15 août"),
    Q(QE("la mayoría de edad"), "la majorité (l'âge adulte légal)", "la plupart des âges", "l'âge du maire", "le grand âge"),
    Q(QE("un treintañero"), "un trentenaire", "un treize-ans", "un trentième", "un tricheur"),
    Q(QE("la madurez"), "l'âge mûr", "la maladie", "la marée", "la mairie"),
    Q(QE("envejecer"), "vieillir", "envier", "envoyer", "rajeunir"),
])
lot("gen", "Comparer hier et aujourd'hui : l'imparfait pour l'habitude (*Cuando mi abuelo era niño, iba a pie*), *soler* à l'imparfait (*solía*), *ya no* (ne… plus), *todavía / aún* (encore), *antes / hoy en día*.", [
    Q(CP("Cuando mi abuela era joven, … a la escuela a pie."), "*iba*", "*fue*", "*va*", "*irá*"),
    Q(CP("Antes la gente … cartas; hoy en día manda mensajes."), "*escribía*", "*escribió*", "*escribe*", "*escriba*"),
    Q("« Mon grand-père avait l'habitude de lire le journal » se dit :", "*Mi abuelo solía leer el periódico*", "*Mi abuelo suele leyó el periódico*", "*Mi abuelo soló leer el periódico*", "*Mi abuelo sabía de leer el periódico*"),
    Q("« Les jeunes ne regardent plus la télévision » se dit :", "*Los jóvenes ya no ven la tele*", "*Los jóvenes todavía ven la tele*", "*Los jóvenes no ven más que la tele*", "*Los jóvenes aún no vieron la tele*"),
    Q("« Ma grand-mère travaille encore » se dit :", "*Mi abuela todavía trabaja*", "*Mi abuela ya no trabaja*", "*Mi abuela nunca trabaja*", "*Mi abuela trabajaba ya*"),
    Q(QE("hoy en día"), "de nos jours", "aujourd'hui seulement à midi", "le jour même", "chaque jour"),
    Q(CP("En aquella época no … internet."), "*había*", "*hubo*", "*hay*", "*haya*"),
    Q("Pour une habitude passée, on emploie surtout :", "le *pretérito imperfecto*", "le *pretérito indefinido*", "le futur", "le subjonctif présent"),
])
lot("gen", "Les noms de famille : deux *apellidos* (en général d'abord celui du père, puis celui de la mère ; ordre libre depuis 2017), on les garde après le mariage ; *el nombre de pila*, *el padrino / la madrina*.", [
    Q("En Espagne, chaque personne porte en général :", "deux noms de famille", "un seul nom de famille", "trois noms de famille", "aucun nom de famille"),
    Q("Dans « Gabriel García Márquez », *García* est :", "le premier nom de son père", "le nom de sa mère", "un deuxième prénom", "le nom de son village"),
    Q("Depuis 2017, en Espagne, l'ordre des deux noms de famille :", "peut être choisi par les parents", "est imposé par le père", "est tiré au sort", "a été supprimé"),
    Q("En Espagne, une femme qui se marie :", "garde ses noms de famille", "prend obligatoirement le nom de son mari", "perd son deuxième prénom", "change de nationalité"),
    Q(QE("el nombre de pila"), "le prénom", "le surnom", "le nom de jeune fille", "le nom de baptême d'un bateau"),
    Q(QE("la madrina"), "la marraine", "la matrone", "la mariée", "la maîtresse"),
    Q(QE("el apodo"), "le surnom", "le prénom", "le nom de famille", "l'apôtre"),
    Q("Dans « Federico García Lorca », le nom de famille de sa mère est :", "Lorca", "García", "Federico", "aucun"),
])
lot("gen", "Exil et descendants : *la Retirada* (1939, environ 450 000 réfugiés en France), les *niños de la guerra* envoyés en URSS, le *Winnipeg* de Neruda (Chili), l'accueil au Mexique (Lázaro Cárdenas), la « *Ley de nietos* » (2022), l'émigration des années 1960.", [
    Q("*La Retirada* désigne :", "l'exode des républicains espagnols vers la France en 1939", "la retraite des troupes françaises en 1813", "la fin de la Transition", "le départ du roi en 1931"),
    Q("Le navire *Winnipeg*, affrété par Pablo Neruda en 1939, emmène des républicains espagnols vers :", "le Chili", "le Mexique", "l'Argentine", "Cuba"),
    Q("Le président mexicain qui accueille massivement les exilés républicains est :", "Lázaro Cárdenas", "Benito Juárez", "Porfirio Díaz", "Emiliano Zapata"),
    Q("Les « *niños de Rusia* » sont :", "des enfants républicains évacués en URSS pendant la guerre civile", "des enfants russes installés en Espagne", "des élèves d'une école russe de Madrid", "des réfugiés de 1989"),
    Q("La « *Ley de nietos* » (loi de mémoire démocratique, 2022) permet aux descendants d'exilés :", "d'obtenir la nationalité espagnole", "de récupérer des terres", "de toucher une pension", "de voter aux élections locales seulement"),
    Q("Dans les années 1960, de nombreux Espagnols émigrent pour travailler surtout vers :", "l'Allemagne, la France et la Suisse", "l'Australie", "le Japon", "l'Inde"),
    Q("Environ combien de républicains passent en France lors de *la Retirada* ?", "450 000", "4 500", "45 000", "4,5 millions"),
    Q("Les enfants et petits-enfants d'émigrés qui reviennent vivre en Espagne sont parfois appelés :", "*retornados*", "*indianos*", "*afrancesados*", "*moriscos*"),
])
