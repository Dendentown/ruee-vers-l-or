"""Banque Espagnol CAPES (programme de la session 2027, devenirenseignant.gouv.fr) :
6 thèmes x 8 types de questions x 8 questions.
Séries A, B, C, D = questions 1-96, 97-192, 193-288, 289-384 (n + 96k = même type de question, autre contenu).
La première réponse de chaque liste est la bonne."""
import json, os, random, re
OUT = "build"
os.makedirs(OUT, exist_ok=True)
HALF = 96
TYPES = []
def qtype(theme, hint, params):
    def deco(fn):
        assert len(params) == 8 and len(set(map(repr, params))) == 8, (fn.__name__, params)
        TYPES.append((theme, fn, params, hint))
        return fn
    return deco
def m(s):
    return f"${s}$"
def es(s):
    """*texte espagnol* -> italique."""
    return re.sub(r"\*(.+?)\*", r"\\emph{\1}", s)
def lot(theme, hint, items):
    for it in items:
        assert len(it) == 5 and len(set(it[1:])) == 4, it
    @qtype(theme, hint, items)
    def _(p):
        return (es(p[0]), es(p[1]), [es(x) for x in p[2:]])

# Banque Espagnol CAPES (programme de la session 2027, devenirenseignant.gouv.fr) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
SENS = lambda es: f"Que signifie « *{es}* » ?"
QE = lambda es: f"Que veut dire « *{es}* » ?"
BT = lambda fr: f"Quelle est la bonne traduction de « {fr} » ?"
CP = lambda es: f"Quel mot complète la phrase « *{es}* » ?"

# ============================================================ LA FIN DU FRANQUISME
lot("fra", "Les dernières années du franquisme (1969-1975) : désignation de Juan Carlos (1969), assassinat de Carrero Blanco (1973), gouvernement Arias Navarro, dernières exécutions (septembre 1975), mort de Franco (20 novembre 1975).", [
    Q("Franco meurt le :", "20 novembre 1975", "22 novembre 1975", "20 décembre 1973", "15 juin 1977"),
    Q("L'amiral Carrero Blanco, président du gouvernement, est tué par ETA à Madrid le :", "20 décembre 1973", "20 novembre 1975", "23 février 1981", "1er avril 1939"),
    Q("L'attentat contre Carrero Blanco porte le nom de code :", "*Operación Ogro*", "*Operación Galaxia*", "*Operación Triunfo*", "*Operación Cóndor*"),
    Q("Qui succède à Carrero Blanco à la présidence du gouvernement ?", "Carlos Arias Navarro", "Adolfo Suárez", "Manuel Fraga", "Leopoldo Calvo-Sotelo"),
    Q("En quelle année Franco désigne-t-il Juan Carlos comme successeur « à titre de roi » ?", "1969", "1975", "1959", "1947"),
    Q("Les dernières exécutions du franquisme (militants d'ETA et du FRAP) ont lieu le :", "27 septembre 1975", "20 novembre 1975", "1er avril 1939", "15 décembre 1976"),
    Q("Le « procès de Burgos » de décembre 1970 juge :", "des militants d'ETA", "des dirigeants de Comisiones Obreras", "des ministres de l'Opus Dei", "des militaires putschistes"),
    Q("La « Marche verte » de novembre 1975 concerne :", "le Sahara espagnol", "les Canaries", "Gibraltar", "la Catalogne"),
])
lot("fra", "Les structures du régime : *el Movimiento Nacional* (parti unique), *las Cortes* franquistes, *los Sindicatos Verticales*, *la Ley Orgánica del Estado* (1967), *el búnker* (les immobilistes).", [
    Q(QE("el búnker"), "le noyau des franquistes immobilistes", "l'abri antiaérien de Franco", "la prison de Carabanchel", "le siège de l'Opus Dei"),
    Q(QE("el Movimiento Nacional"), "l'organisation politique unique du régime", "le mouvement ouvrier clandestin", "un mouvement artistique", "le parti communiste"),
    Q(QE("los sindicatos verticales"), "les syndicats officiels réunissant patrons et ouvriers", "les syndicats clandestins", "les syndicats de cadres", "les corporations de métiers médiévales"),
    Q(QE("los aperturistas"), "les partisans d'une ouverture limitée du régime", "les opposants en exil", "les terroristes d'ETA", "les monarchistes carlistes"),
    Q(QE("los grises"), "la police armée (uniforme gris)", "les retraités", "les fonctionnaires", "les prêtres"),
    Q("Comisiones Obreras (CCOO) était sous Franco :", "un syndicat clandestin lié au PCE", "le syndicat officiel du régime", "un parti monarchiste", "une association patronale"),
    Q("Le « Procès 1001 » (1973) juge :", "des dirigeants de Comisiones Obreras", "des membres d'ETA", "des généraux", "des évêques"),
    Q("L'expression de Franco « *atado y bien atado* » désigne :", "la succession assurée du régime", "la censure de la presse", "la politique économique", "l'alliance avec les États-Unis"),
])
lot("fra", "Le *desarrollismo* (années 1960) : Plan de stabilisation (1959), technocrates de l'Opus Dei, boom touristique, exode rural, émigration vers l'Europe, nouvelles classes moyennes.", [
    Q("Le Plan de stabilisation, tournant libéral de l'économie franquiste, date de :", "1959", "1939", "1975", "1986"),
    Q("Les ministres technocrates des années 1960 étaient souvent liés à :", "l'Opus Dei", "la Phalange de 1933", "le PCE", "ETA"),
    Q(QE("el desarrollismo"), "la croissance économique des années 1960", "le développement durable", "le désarmement", "la décolonisation"),
    Q("Dans les années 1960, une source majeure de devises pour l'Espagne est :", "le tourisme et l'argent des émigrés", "le pétrole", "l'or des Amériques", "l'aide soviétique"),
    Q("Le slogan touristique franquiste des années 1960 était :", "*Spain is different*", "*Viva la diferencia*", "*España para todos*", "*Sol y sombra*"),
    Q("Le scandale financier *Matesa* éclate en :", "1969", "1959", "1975", "1981"),
    Q("L'exode rural des années 1960 conduit beaucoup d'Andalous et d'Estrémègnes vers :", "Madrid, la Catalogne et le Pays basque", "la Galice", "les Canaries", "l'Aragon rural"),
    Q("Le *Seiscientos* (Seat 600) est le symbole :", "de l'accès des classes moyennes à l'automobile", "de l'armée franquiste", "de la guerre civile", "de la Movida"),
])
lot("fra", "L'opposition au franquisme : le PCE (Santiago Carrillo), le PSOE en exil, le « *contubernio de Múnich* » (1962), les étudiants, l'Église post-conciliaire (Tarancón), ETA, le FRAP.", [
    Q("Le secrétaire général du PCE pendant la fin du franquisme est :", "Santiago Carrillo", "Felipe González", "Adolfo Suárez", "Manuel Fraga"),
    Q("La réunion d'opposants à Munich en 1962 a été qualifiée par le régime de :", "*contubernio*", "*cruzada*", "*reconquista*", "*movida*"),
    Q("Le cardinal Tarancón incarne :", "l'Église qui prend ses distances avec le régime", "l'Église la plus franquiste", "l'Opus Dei", "le carlisme"),
    Q("Au congrès de Suresnes (1974), la direction du PSOE revient à :", "Felipe González", "Santiago Carrillo", "Rodolfo Llopis", "Enrique Tierno Galván"),
    Q("Dolores Ibárruri était surnommée :", "*la Pasionaria*", "*la Movida*", "*la Generala*", "*la Roja*"),
    Q("ETA naît à la fin des années :", "1950", "1930", "1970", "1980"),
    Q("La *Junta Democrática* (1974) regroupe autour du PCE :", "des forces d'opposition", "des ministres franquistes", "des militaires", "des banquiers"),
    Q("En 1974, la révolution des Œillets met fin à la dictature :", "au Portugal", "en Grèce", "au Chili", "en Argentine"),
])
lot("fra", "La culture sous le franquisme : la censure (*Ley de Prensa* de Fraga, 1966), le cinéma (Berlanga, Bardem, Saura), la *Nova Cançó* (Raimon, Lluís Llach), l'exil intérieur.", [
    Q("La loi sur la presse de 1966, qui assouplit la censure préalable, est associée au ministre :", "Manuel Fraga", "Carrero Blanco", "Adolfo Suárez", "Arias Navarro"),
    Q("*L'estaca*, chanson symbole de résistance, est de :", "Lluís Llach", "Joan Manuel Serrat", "Raimon", "Paco Ibáñez"),
    Q("La *Nova Cançó* est un mouvement de chanson :", "en catalan", "en basque", "en galicien", "en castillan andalou"),
    Q("*Bienvenido, Mister Marshall* (1953) est un film de :", "Luis García Berlanga", "Carlos Saura", "Pedro Almodóvar", "Luis Buñuel"),
    Q("*Viridiana* de Buñuel (1961) a été :", "interdite en Espagne", "un film de propagande", "le film préféré de Franco", "tournée au Mexique en couleur"),
    Q("*Cría cuervos* (1976) est un film de :", "Carlos Saura", "Berlanga", "Almodóvar", "Amenábar"),
    Q(QE("el exilio interior"), "le repli des intellectuels restés en Espagne", "l'exil en Amérique", "la prison", "l'exode rural"),
    Q("*Tiempo de silencio* (1962), roman de la mise en question du régime, est de :", "Luis Martín-Santos", "Camilo José Cela", "Rafael Chirbes", "Javier Cercas"),
])
lot("fra", "Le vocabulaire de la répression et de la contestation : *la represión*, *la detención*, *el preso político*, *la huelga*, *la manifestación clandestina*, *el estado de excepción*.", [
    Q(QE("el estado de excepción"), "l'état d'urgence (suspension des libertés)", "l'État d'exception culturelle", "l'état de santé", "l'exception juridique"),
    Q(QE("el preso político"), "le prisonnier politique", "le président politique", "la presse politique", "le précis politique"),
    Q(QE("la Dirección General de Seguridad"), "le siège de la police politique (Puerta del Sol)", "la direction de la sécurité routière", "le ministère de l'Armée", "la Banque d'Espagne"),
    Q(QE("el Tribunal de Orden Público (TOP)"), "le tribunal chargé des délits politiques", "le tribunal suprême", "la Cour constitutionnelle", "le tribunal de commerce"),
    Q(QE("la clandestinidad"), "la clandestinité", "la clarté", "la clandestine", "la classe"),
    Q(QE("el chivato"), "le mouchard", "le chevreau", "le gardien", "le complice"),
    Q(QE("la checa / el calabozo"), "le cachot", "le chèque", "la cabane", "le château"),
    Q(QE("la amnistía"), "l'amnistie", "l'amnésie", "l'amitié", "l'armistice"),
])
lot("fra", "Les grandes dates de la guerre et de l'après-guerre pour situer le franquisme : 18 juillet 1936 (soulèvement), 1er avril 1939 (fin de la guerre), 1953 (accords avec les États-Unis), 1955 (entrée à l'ONU).", [
    Q("Le soulèvement militaire qui déclenche la guerre civile a lieu le :", "18 juillet 1936", "14 avril 1931", "1er avril 1939", "20 novembre 1975"),
    Q("Madrid tombe aux mains des troupes franquistes en :", "mars 1939", "juillet 1936", "novembre 1936", "avril 1940"),
    Q("La Seconde République est proclamée le :", "14 avril 1931", "18 juillet 1936", "1er avril 1939", "6 décembre 1978"),
    Q("En 1953, l'Espagne signe des accords militaires avec :", "les États-Unis", "l'URSS", "la France", "le Royaume-Uni"),
    Q("L'Espagne franquiste entre à l'ONU en :", "1955", "1945", "1939", "1977"),
    Q("Le Concordat avec le Vatican, qui renforce l'Église, est signé en :", "1953", "1931", "1978", "1986"),
    Q("Le *Valle de los Caídos* est inauguré en :", "1959", "1939", "1975", "1982"),
    Q("Le titre *La caída de Madrid* fait aussi écho à la chute de la ville en :", "1939", "1808", "1975", "1981"),
])
lot("fra", "Lexique de la dictature, à bien distinguer : *el Caudillo* (Franco), *El Pardo* (sa résidence), *la Cruzada* (la guerre selon le régime), *los vencidos* (les vaincus), *el maquis* (la guérilla).", [
    Q(QE("el Caudillo"), "le titre de Franco (chef)", "le cavalier", "le caudal (débit)", "le chef de la police"),
    Q(QE("El Pardo"), "le palais, résidence de Franco près de Madrid", "le parti de Franco", "une prison", "un journal"),
    Q(QE("la Cruzada"), "la guerre civile vue par le régime comme croisade", "le carrefour", "la croisière", "une procession"),
    Q(QE("los vencidos"), "les vaincus", "les vainqueurs", "les vendus", "les voisins"),
    Q(QE("el maquis"), "la guérilla antifranquiste des montagnes", "le maquillage", "le maquereau", "la machine"),
    Q(QE("el nacionalcatolicismo"), "l'alliance du régime et de l'Église catholique", "le nationalisme basque", "le catholicisme social de gauche", "la laïcité"),
    Q(QE("la autarquía"), "l'autarcie économique des années 1940", "l'autorité", "l'autonomie régionale", "l'autocritique"),
    Q(QE("los años del hambre"), "les années de famine de l'après-guerre", "les années de grève", "les années de prospérité", "les années de la Movida"),
])

# ============================================================ LA TRANSITION DÉMOCRATIQUE
lot("tra", "Chronologie : 22 novembre 1975 (Juan Carlos roi), juillet 1976 (Suárez), 15 décembre 1976 (référendum de la Loi pour la réforme politique), 15 juin 1977 (élections), 6 décembre 1978 (Constitution).", [
    Q("Juan Carlos est proclamé roi le :", "22 novembre 1975", "20 novembre 1975", "6 décembre 1978", "23 février 1981"),
    Q("Adolfo Suárez devient président du gouvernement en :", "juillet 1976", "novembre 1975", "juin 1977", "décembre 1978"),
    Q("La *Ley para la Reforma Política* est approuvée par référendum le :", "15 décembre 1976", "15 juin 1977", "6 décembre 1978", "9 avril 1977"),
    Q("Les premières élections démocratiques depuis 1936 ont lieu le :", "15 juin 1977", "6 décembre 1978", "28 octobre 1982", "15 décembre 1976"),
    Q("La Constitution est approuvée par référendum le :", "6 décembre 1978", "15 juin 1977", "23 février 1981", "1er janvier 1986"),
    Q("Le PSOE de Felipe González gagne les élections avec la majorité absolue en :", "octobre 1982", "juin 1977", "mars 1979", "juin 1986"),
    Q("La tentative de coup d'État du lieutenant-colonel Tejero a lieu le :", "23 février 1981", "20 novembre 1975", "11 mars 2004", "15 juin 1977"),
    Q("L'Espagne entre dans la CEE le :", "1er janvier 1986", "6 décembre 1978", "1er janvier 1999", "1er janvier 1977"),
])
lot("tra", "Les acteurs : Adolfo Suárez (UCD), Juan Carlos Ier, Torcuato Fernández-Miranda (stratège de la réforme), Santiago Carrillo (PCE), Felipe González (PSOE), Manuel Fraga (Alianza Popular).", [
    Q("Le parti centriste d'Adolfo Suárez s'appelle :", "UCD (*Unión de Centro Democrático*)", "AP (*Alianza Popular*)", "PSOE", "CiU"),
    Q("Le parti de droite fondé par Manuel Fraga en 1976 est :", "*Alianza Popular*", "UCD", "PNV", "*Fuerza Nueva*"),
    Q("Torcuato Fernández-Miranda, président des Cortes, est connu pour avoir conçu :", "la réforme « de la loi à la loi »", "le coup d'État de 1981", "la Constitution de 1931", "la Movida"),
    Q("Le roi Juan Carlos s'adresse au pays à la télévision pendant la nuit :", "du 23-F", "de la mort de Franco", "des élections de 1977", "de l'adhésion à l'OTAN"),
    Q("Le successeur d'Adolfo Suárez en 1981 est :", "Leopoldo Calvo-Sotelo", "Felipe González", "Manuel Fraga", "José María Aznar"),
    Q("Josep Tarradellas, président de la Generalitat en exil, revient en 1977 en déclarant :", "« *Ciutadans de Catalunya, ja sóc aquí!* »", "« *Atado y bien atado* »", "« *¡Quieto todo el mundo!* »", "« *España ha dejado de ser católica* »"),
    Q("La phrase « *¡Quieto todo el mundo!* » est prononcée par :", "Antonio Tejero au Congrès", "Adolfo Suárez", "Franco", "Santiago Carrillo"),
    Q("La Pasionaria revient en Espagne en :", "1977", "1975", "1982", "1969"),
])
lot("tra", "Les étapes clés : *Ley para la Reforma Política* (« *harakiri* » des Cortes franquistes), légalisation du PCE (*Sábado Santo Rojo*, 9 avril 1977), *Ley de Amnistía* (octobre 1977), *Pactos de la Moncloa*.", [
    Q("Le PCE est légalisé le 9 avril 1977, jour surnommé :", "*Sábado Santo Rojo*", "*Domingo Sangriento*", "*Viernes Negro*", "*Lunes de Pascua*"),
    Q("Les *Pactos de la Moncloa* (octobre 1977) sont surtout des accords :", "économiques et sociaux", "militaires", "avec l'Église", "avec le Maroc"),
    Q("En approuvant la Loi pour la réforme politique, les Cortes franquistes ont fait :", "leur « *harakiri* »", "leur « *cruzada* »", "un coup d'État", "une révolution"),
    Q("La loi d'amnistie d'octobre 1977 a aussi eu pour effet :", "d'empêcher de juger les crimes du franquisme", "de rétablir la peine de mort", "d'interdire le PCE", "d'expulser les exilés"),
    Q("Le « pacte de l'oubli » (*pacto del olvido*) désigne :", "le consensus tacite pour ne pas solder les comptes du passé", "un traité international", "une loi de 2007", "un accord économique"),
    Q("La transition espagnole est souvent qualifiée de :", "transition « pactée » ou « consensuelle »", "révolution violente", "transition imposée par l'armée", "transition par la guerre"),
    Q("Les « sept pères de la Constitution » (*ponentes*) comptent notamment :", "Manuel Fraga et Jordi Solé Tura", "Franco et Carrero Blanco", "Felipe González et Alfonso Guerra", "Suárez et Juan Carlos"),
    Q("Les statuts d'autonomie du Pays basque et de la Catalogne sont approuvés en :", "1979", "1975", "1986", "1992"),
])
lot("tra", "Les violences de la Transition : massacre d'Atocha (avocats du travail, janvier 1977), attentats d'ETA et des GRAPO, extrême droite, coup d'État du 23-F.", [
    Q("Le massacre d'Atocha (24 janvier 1977) vise :", "des avocats du travail liés au PCE et à CCOO", "des militaires", "des touristes", "des ministres de l'UCD"),
    Q("Les années de plomb de la Transition sont marquées par la violence :", "d'ETA, des GRAPO et de l'extrême droite", "de l'armée française", "des carlistes uniquement", "des syndicats agricoles"),
    Q("Le coup d'État du 23-F échoue notamment grâce :", "à l'intervention télévisée du roi", "à l'armée américaine", "à une grève générale", "à la démission de Tejero"),
    Q("Pendant le 23-F, le général qui fait sortir les chars à Valence est :", "Jaime Milans del Bosch", "Alfonso Armada", "Gutiérrez Mellado", "Francisco Franco"),
    Q("Pendant le 23-F, le vice-président qui tient tête aux putschistes est :", "le général Gutiérrez Mellado", "Manuel Fraga", "Felipe González", "Santiago Carrillo"),
    Q(QE("el ruido de sables"), "la menace de coup d'État militaire", "le bruit des sabots", "une fête militaire", "une danse"),
    Q(QE("el golpismo"), "la tendance putschiste", "le golf", "le gaspillage", "la gourmandise"),
    Q(QE("los años de plomo"), "les années de terrorisme", "les années de crise du plomb", "les années de la Movida", "les années de prospérité"),
])
lot("tra", "La société de la Transition : *el destape* (fin de la censure des corps), *la Movida madrileña*, loi sur le divorce (1981), libération des mœurs, *el desencanto* (désenchantement).", [
    Q(QE("el desencanto"), "la désillusion politique après l'espoir de la Transition", "la fin d'un sort magique", "la déception amoureuse", "le désenchantement religieux"),
    Q(QE("el destape"), "la fin de la censure sur la nudité au cinéma et dans la presse", "l'ouverture des frontières", "la fin du couvre-feu", "le débouchage des bouteilles"),
    Q("La *Movida madrileña* est associée notamment à :", "Pedro Almodóvar et Alaska", "Franco et Carrero Blanco", "Lorca et Machado", "Cervantes et Lope"),
    Q("La loi autorisant le divorce en Espagne date de :", "1981", "1978", "1975", "1932"),
    Q("*El desencanto* (1976), documentaire de Jaime Chávarri, porte sur :", "la famille du poète franquiste Leopoldo Panero", "Franco", "la Movida", "le roi"),
    Q("Le maire de Madrid emblématique de la Movida est :", "Enrique Tierno Galván", "Manuel Fraga", "Adolfo Suárez", "José Luis Garci"),
    Q("La peine de mort est abolie (sauf en temps de guerre) par :", "la Constitution de 1978", "la loi de 1975", "le 23-F", "les Pactos de la Moncloa"),
    Q("Le quotidien *El País*, symbole de la Transition, est fondé en :", "1976", "1939", "1990", "1966"),
])
lot("tra", "La Constitution de 1978 : monarchie parlementaire, État des autonomies (titre VIII), aconfessionnalité, droits fondamentaux ; *nacionalidades y regiones*.", [
    Q("Selon la Constitution de 1978, la forme politique de l'État espagnol est :", "la monarchie parlementaire", "la république fédérale", "la monarchie absolue", "la république présidentielle"),
    Q("Le titre de la Constitution consacré à l'organisation territoriale (les autonomies) est le :", "titre VIII", "titre I", "titre préliminaire", "titre X"),
    Q("La Constitution reconnaît « *el derecho a la autonomía de las nacionalidades y regiones* » dans l'article :", "2", "1", "155", "14"),
    Q("L'article 155, appliqué en 2017, permet à l'État :", "d'intervenir dans une communauté autonome", "de dissoudre l'armée", "de changer de roi", "de déclarer la guerre"),
    Q("Selon la Constitution, l'État espagnol est :", "non confessionnel (*aconfesional*)", "officiellement catholique", "officiellement laïque à la française", "musulman et chrétien"),
    Q("Le *Tribunal Constitucional* est chargé :", "de contrôler la constitutionnalité des lois", "de juger les crimes ordinaires", "d'élire le roi", "de nommer les évêques"),
    Q("Le *Defensor del Pueblo* est :", "le défenseur des droits des citoyens", "le chef de la police", "le président du Sénat", "un avocat de la Couronne"),
    Q("Le Jour de la Constitution, férié en Espagne, est le :", "6 décembre", "12 octobre", "20 novembre", "23 février"),
])
lot("tra", "La Transition dans la mémoire et la fiction : romans (*Los viejos amigos* de Chirbes, *Anatomía de un instante* de Cercas sur le 23-F), séries (*Cuéntame cómo pasó*), débats sur le *régimen del 78*.", [
    Q("*Anatomía de un instante* (2009), récit sur le 23-F, est de :", "Javier Cercas", "Rafael Chirbes", "Almudena Grandes", "Antonio Muñoz Molina"),
    Q("La série télévisée qui raconte la vie d'une famille de 1968 à la démocratie s'appelle :", "*Cuéntame cómo pasó*", "*La casa de papel*", "*Aquí no hay quien viva*", "*Cuéntame un cuento*"),
    Q("L'expression *régimen del 78* est employée par certains critiques pour désigner :", "le système politique issu de la Constitution de 1978", "le franquisme", "la Seconde République", "la monarchie absolue"),
    Q("Dans le documentaire *El silencio de otros* (2018), des victimes du franquisme cherchent justice devant :", "la justice argentine (*querella argentina*)", "la Cour européenne de football", "l'ONU à Genève", "le Vatican"),
    Q("La critique de la Transition par la gauche lui reproche surtout :", "l'impunité des responsables franquistes", "la légalisation du PCE", "l'adhésion à la CEE", "la Constitution elle-même uniquement"),
    Q("Le premier gouvernement socialiste de 1982 est présidé par :", "Felipe González", "Adolfo Suárez", "Santiago Carrillo", "José Luis Rodríguez Zapatero"),
    Q("L'Espagne entre dans l'OTAN en :", "1982", "1975", "1986", "1992"),
    Q("En 1986, un référendum confirme :", "le maintien de l'Espagne dans l'OTAN", "l'entrée dans l'euro", "la monarchie", "la Constitution"),
])
lot("tra", "Lexique politique pour commenter : *la ruptura* (rupture), *la reforma*, *el consenso*, *la legalización*, *los comicios* (élections), *la carta magna* (la Constitution), *el franquismo sociológico*.", [
    Q(QE("la carta magna"), "la Constitution", "la grande lettre", "la charte des droits médiévale uniquement", "le décret royal"),
    Q(QE("los comicios"), "les élections", "les comiques", "les comités", "les commissions"),
    Q(QE("la ruptura pactada"), "la rupture négociée", "la rupture du pacte", "la rupture amoureuse", "le pacte rompu"),
    Q(QE("el consenso"), "le consensus", "le consentement", "le conseil", "le sens commun"),
    Q(QE("el franquismo sociológico"), "la persistance des valeurs franquistes dans la société", "l'étude sociologique de Franco", "le parti franquiste", "la sociologie de l'armée"),
    Q(QE("la reconciliación nacional"), "la réconciliation nationale", "la reconnaissance nationale", "la reconstruction nationale", "la réconciliation familiale"),
    Q(QE("el continuismo"), "la volonté de prolonger le franquisme", "la continuité de la République", "l'esprit de continuité scolaire", "la contestation"),
    Q(QE("la legalización de los partidos"), "la légalisation des partis", "la légitimation des parties", "l'interdiction des partis", "la fusion des partis"),
])

# ============================================================ LA CAÍDA DE MADRID ET LE ROMAN DE LA MÉMOIRE
lot("chi", "*La caída de Madrid* (Anagrama, 2000), de Rafael Chirbes : roman choral qui se déroule à Madrid pendant la journée du 19 novembre 1975, veille de la mort de Franco.", [
    Q("*La caída de Madrid* a été publié pour la première fois en :", "2000", "1975", "2011", "1989"),
    Q("L'action de *La caída de Madrid* se déroule :", "la veille de la mort de Franco, le 19 novembre 1975", "le jour du 23-F", "pendant la guerre civile", "le jour de la Constitution"),
    Q("*La caída de Madrid* est publié par la maison d'édition :", "Anagrama", "Cátedra", "Alfaguara", "Seix Barral"),
    Q("Par sa structure à multiples voix, *La caída de Madrid* est un roman :", "choral (polyphonique)", "épistolaire", "autobiographique", "de chevalerie"),
    Q("La ville où se déroule l'essentiel de *La caída de Madrid* est :", "Madrid", "Valence", "Barcelone", "Séville"),
    Q("Le patriarche de la famille au centre du roman, dont on fête l'anniversaire, est :", "José Ricart", "César Rubio", "Pascual Duarte", "Mario"),
    Q("Le roman entrecroise surtout le destin :", "d'une famille bourgeoise, de policiers, d'étudiants et de militants", "de chevaliers médiévaux", "de conquistadors", "d'émigrés en Argentine"),
    Q("Le titre *La caída de Madrid* joue sur l'idée de :", "la chute d'un régime et d'une époque", "une chute de neige", "une chute de cheval", "la chute d'un avion"),
])
lot("chi", "Rafael Chirbes (1949-2015), romancier valencien : trilogie *La larga marcha* (1996), *La caída de Madrid* (2000), *Los viejos amigos* (2003) ; puis *Crematorio* (2007) et *En la orilla* (2013).", [
    Q("Rafael Chirbes est né en :", "1949", "1936", "1975", "1962"),
    Q("Rafael Chirbes est mort en :", "2015", "2000", "1999", "2022"),
    Q("Chirbes est originaire de la région de :", "Valence", "Galice", "Madrid", "Andalousie"),
    Q("Le roman de Chirbes qui précède *La caída de Madrid* dans sa trilogie est :", "*La larga marcha*", "*Crematorio*", "*En la orilla*", "*Mimoun*"),
    Q("Le roman de Chirbes qui suit *La caída de Madrid* dans sa trilogie est :", "*Los viejos amigos*", "*La larga marcha*", "*Tiempo de silencio*", "*Soldados de Salamina*"),
    Q("*Crematorio* (2007) de Chirbes porte sur :", "la spéculation immobilière sur la côte méditerranéenne", "la guerre civile", "la conquête du Mexique", "la Movida"),
    Q("*En la orilla* (2013) décrit surtout :", "les ravages de la crise de 2008", "le 23-F", "la mort de Franco", "l'exil républicain"),
    Q("L'œuvre de Chirbes est souvent lue comme une chronique critique :", "de l'Espagne du franquisme à la démocratie", "du Siècle d'or", "de l'Amérique latine", "de la Reconquista"),
])
lot("chi", "Narratologie : *el narrador omnisciente / heterodiegético*, *el estilo indirecto libre*, *el monólogo interior*, *la focalización*, *la analepsis* (retour en arrière), *la polifonía*.", [
    Q(QE("el estilo indirecto libre"), "le discours indirect libre", "le style libre de ponctuation", "le dialogue direct", "le résumé"),
    Q(QE("la analepsis"), "le retour en arrière", "l'anticipation", "l'ellipse", "la pause descriptive"),
    Q(QE("la prolepsis"), "l'anticipation", "le retour en arrière", "le prologue", "la parenthèse"),
    Q(QE("la focalización interna"), "le récit vu par un personnage", "le récit vu de l'extérieur", "le narrateur qui sait tout", "le dialogue"),
    Q(QE("el monólogo interior"), "le flux de pensées d'un personnage", "le monologue de théâtre adressé au public", "un discours politique", "une lettre"),
    Q(QE("la polifonía"), "la pluralité des voix", "un chant religieux", "la musique de film", "le dialogue à deux"),
    Q(QE("la elipsis"), "l'ellipse (saut dans le temps)", "l'éclipse", "l'ellipse géométrique uniquement", "la répétition"),
    Q(QE("el narrador homodiegético"), "le narrateur qui est aussi personnage", "le narrateur absent de l'histoire", "l'auteur réel", "le lecteur"),
])
lot("chi", "Le roman de la mémoire en Espagne : Cela (*La familia de Pascual Duarte*, 1942), Martín-Santos (*Tiempo de silencio*, 1962), Delibes (*Cinco horas con Mario*, 1966), Cercas (*Soldados de Salamina*, 2001), Almudena Grandes.", [
    Q("*La familia de Pascual Duarte* (1942) est de :", "Camilo José Cela", "Miguel Delibes", "Rafael Chirbes", "Juan Marsé"),
    Q("*Cinco horas con Mario* (1966) est de :", "Miguel Delibes", "Carmen Martín Gaite", "Juan Goytisolo", "Javier Marías"),
    Q("*Soldados de Salamina* (2001) est de :", "Javier Cercas", "Almudena Grandes", "Rafael Chirbes", "Antonio Muñoz Molina"),
    Q("Almudena Grandes a écrit la série des :", "*Episodios de una guerra interminable*", "*Episodios nacionales*", "*Novelas ejemplares*", "*Sueños*"),
    Q("*El cuarto de atrás* (1978) est un roman de :", "Carmen Martín Gaite", "Ana María Matute", "Rosa Montero", "Mercè Rodoreda"),
    Q("*Los santos inocentes* (1981), sur l'oppression des paysans, est de :", "Miguel Delibes", "Camilo José Cela", "Javier Cercas", "Juan Rulfo"),
    Q("*El Jarama* (1956) est un roman de :", "Rafael Sánchez Ferlosio", "Luis Martín-Santos", "Juan Marsé", "Chirbes"),
    Q("*La plaza del Diamante* (1962), roman catalan sur la guerre et l'après-guerre, est de :", "Mercè Rodoreda", "Carmen Laforet", "Ana María Matute", "Almudena Grandes"),
])
lot("chi", "Les grands thèmes de *La caída de Madrid* et de l'œuvre de Chirbes : la fin d'une époque, l'opportunisme et les fidélités politiques, les classes sociales, la mémoire, l'argent, le désenchantement.", [
    Q(QE("el oportunismo"), "l'opportunisme", "l'optimisme", "l'opportunité", "l'opposition"),
    Q(QE("el cambio de chaqueta"), "le retournement de veste", "le changement de vêtement", "la mue", "le déménagement"),
    Q(QE("la lucha de clases"), "la lutte des classes", "la lutte scolaire", "la classe de lutte", "le combat de boxe"),
    Q(QE("la burguesía"), "la bourgeoisie", "la bourgade", "la bureaucratie", "la bourse"),
    Q(QE("el fin de una época"), "la fin d'une époque", "la fin d'une épopée", "la fin d'une épidémie", "la fin d'une époque glaciaire"),
    Q(QE("la memoria histórica"), "la mémoire historique", "le mémoire d'histoire", "la mémoire courte", "le musée d'histoire"),
    Q(QE("la militancia"), "le militantisme", "la milice", "le service militaire", "le milieu"),
    Q(QE("la herencia del franquismo"), "l'héritage du franquisme", "l'hérésie franquiste", "le testament de Franco uniquement", "la héraldique"),
])
lot("chi", "Pour commenter un extrait romanesque : *el fragmento*, *el personaje*, *el retrato*, *el ritmo*, *el registro* (niveau de langue), *la tensión dramática*, *el desenlace*.", [
    Q(QE("el registro coloquial"), "le registre familier", "le registre officiel", "le registre d'état civil", "le registre soutenu"),
    Q(QE("la tensión dramática"), "la tension dramatique", "la tension artérielle", "l'intention dramatique", "le drame"),
    Q(QE("el retrato"), "le portrait", "la retraite", "le retard", "le rétroviseur"),
    Q(QE("el trasfondo histórico"), "l'arrière-plan historique", "le fond de l'histoire racontée", "le transfert historique", "la tranche historique"),
    Q(QE("la crítica social"), "la critique sociale", "la crise sociale", "la critique littéraire", "la sécurité sociale"),
    Q(QE("el punto de inflexión"), "le tournant", "le point d'inflation", "le point final", "le point de vue"),
    Q(QE("la voz narrativa"), "la voix narrative", "la voie narrative", "le vote du narrateur", "le vocabulaire"),
    Q(QE("el contrapunto"), "le contrepoint", "le contresens", "le contrepoids", "le comptoir"),
])
lot("chi", "Le contexte madrilène de novembre 1975 dans le roman : la *Puerta del Sol* (siège de la police), *la Universidad Complutense* (agitation étudiante), *los partes médicos* (bulletins de santé de Franco), *la agonía*.", [
    Q(QE("los partes médicos"), "les bulletins médicaux", "les parties médicales", "les départs des médecins", "les ordonnances"),
    Q(QE("la agonía"), "l'agonie", "l'agonistique", "l'angoisse", "l'agriculture"),
    Q("En novembre 1975, la Dirección General de Seguridad se trouvait :", "Puerta del Sol", "au palais d'Oriente", "à El Escorial", "à la Moncloa"),
    Q(QE("el velatorio"), "la veillée funèbre", "le vélo", "le voile", "le veilleur de nuit"),
    Q(QE("la incertidumbre"), "l'incertitude", "l'incrédulité", "l'inquiétude", "l'incompétence"),
    Q(QE("el relevo"), "la relève", "le relief", "le relevé", "le rêve"),
    Q(QE("la espera"), "l'attente", "l'espoir", "la sphère", "l'espèce"),
    Q(QE("la consigna"), "le mot d'ordre", "la consigne à bagages", "la signature", "la console"),
])
lot("chi", "Quelques mots fréquents dans les romans sur cette période : *el piso* (appartement), *el despacho* (bureau), *la tertulia* (réunion de discussion), *el sereno* (veilleur de nuit des rues), *la pensión*.", [
    Q(QE("la tertulia"), "la réunion de discussion habituelle", "la tortue", "la tirelire", "la terrasse"),
    Q(QE("el sereno"), "le veilleur de nuit des rues", "le serein", "la sérénade", "le policier"),
    Q(QE("el despacho"), "le bureau", "la dépêche uniquement", "le dépôt", "le déspote"),
    Q(QE("el portero"), "le concierge", "le porteur", "le gardien de but uniquement", "le portier de nuit d'hôtel uniquement"),
    Q(QE("la criada"), "la domestique", "la crieuse", "la créée", "la cravate"),
    Q(QE("el estraperlo"), "le marché noir", "l'escroquerie au jeu uniquement", "la contrebande maritime", "le trafic d'armes"),
    Q(QE("la pensión"), "la pension (petit hôtel)", "la pensée", "la retraite uniquement", "la passion"),
    Q(QE("el pluriempleo"), "le cumul de plusieurs emplois", "le plein emploi", "le chômage", "l'emploi pluriel du verbe"),
])

# ============================================================ AUTRES ŒUVRES DU PROGRAMME
lot("obr", "Antonio de Capmany y de Montpalau (1742-1813), *Centinela contra franceses* (1808) : pamphlet patriotique contre Napoléon au début de la guerre d'Indépendance.", [
    Q("*Centinela contra franceses* est publié en :", "1808", "1898", "1936", "1975"),
    Q("*Centinela contra franceses* appartient au genre :", "du pamphlet patriotique", "du roman picaresque", "de la comédie de mœurs", "de la poésie lyrique"),
    Q("Antonio de Capmany était d'origine :", "catalane", "mexicaine", "cubaine", "galicienne"),
    Q("*Centinela contra franceses* s'oppose à :", "l'invasion napoléonienne", "la monarchie espagnole", "l'Église", "les Anglais"),
    Q("La guerre d'Indépendance espagnole commence en :", "1808", "1810", "1898", "1936"),
    Q("Le soulèvement madrilène du *Dos de Mayo* contre les Français a lieu en :", "1808", "1812", "1823", "1868"),
    Q("La Constitution libérale proclamée à Cadix en 1812 est surnommée :", "*la Pepa*", "*la Pasionaria*", "*la Niña*", "*la Moreneta*"),
    Q("Le frère de Napoléon placé sur le trône d'Espagne en 1808 est :", "Joseph Bonaparte", "Lucien Bonaparte", "Jérôme Bonaparte", "Louis Bonaparte"),
])
lot("obr", "Le contexte de *Centinela contra franceses* : guerre d'Indépendance (1808-1814), *afrancesados* (partisans des Français), *guerrilla*, bataille de Bailén (1808), Cortes de Cadix, Ferdinand VII *el Deseado*, Goya.", [
    Q(QE("los afrancesados"), "les Espagnols favorables aux idées et au régime français", "les Français vivant en Espagne", "les soldats de Napoléon", "les réfugiés en France"),
    Q("Le mot *guerrilla*, passé dans de nombreuses langues, s'est imposé pendant :", "la guerre d'Indépendance contre Napoléon", "la guerre civile", "la conquête de l'Amérique", "la Reconquista"),
    Q("La première grande défaite d'une armée napoléonienne en rase campagne a lieu en 1808 à :", "Bailén", "Trafalgar", "Austerlitz", "Waterloo"),
    Q("Le roi surnommé *el Deseado* pendant la guerre d'Indépendance est :", "Ferdinand VII", "Charles IV", "Joseph Ier", "Isabelle II"),
    Q("Les Cortes qui rédigent la Constitution de 1812 siègent à :", "Cadix", "Madrid", "Séville", "Barcelone"),
    Q("Goya a représenté l'insurrection et la répression de mai 1808 dans deux tableaux peints en :", "1814", "1808", "1823", "1799"),
    Q("Les sièges héroïques de Saragosse et de Gérone ont eu lieu pendant :", "la guerre d'Indépendance", "la guerre civile", "les guerres carlistes", "la guerre de Succession"),
    Q("La guerre d'Indépendance prend fin en :", "1814", "1808", "1820", "1833"),
])
lot("obr", "Rodolfo Usigli (1905-1979), *El gesticulador* : pièce mexicaine (écrite en 1938, créée en 1947) ; César Rubio, professeur d'histoire, se fait passer pour un général révolutionnaire homonyme.", [
    Q("*El gesticulador* est une œuvre :", "théâtrale mexicaine", "romanesque espagnole", "poétique cubaine", "cinématographique argentine"),
    Q("Rodolfo Usigli est un dramaturge :", "mexicain", "espagnol", "cubain", "chilien"),
    Q("Le protagoniste de *El gesticulador* s'appelle :", "César Rubio", "José Ricart", "Heberto Padilla", "Pedro Páramo"),
    Q("Dans la pièce, César Rubio est à l'origine :", "un professeur d'histoire", "un général", "un prêtre", "un paysan"),
    Q("César Rubio usurpe l'identité :", "d'un héros de la Révolution mexicaine portant le même nom", "d'un président américain", "d'un roi d'Espagne", "d'un écrivain célèbre"),
    Q("Le personnage qui enquête sur le général révolutionnaire est un universitaire :", "américain", "français", "espagnol", "russe"),
    Q("*El gesticulador* critique surtout :", "le mensonge et la démagogie de la vie politique mexicaine", "la monarchie espagnole", "la guerre froide", "l'Église catholique"),
    Q("Le contexte historique évoqué par *El gesticulador* est :", "la Révolution mexicaine et ses héritiers", "la guerre d'Indépendance espagnole", "la révolution cubaine", "la conquête"),
])
lot("obr", "Pavel Giroud, *El caso Padilla* (film documentaire, 2022) : l'autocritique forcée du poète cubain Heberto Padilla en 1971, après son recueil *Fuera del juego* (1968).", [
    Q("*El caso Padilla* est :", "un film documentaire", "une pièce de théâtre", "un roman", "un recueil de poèmes"),
    Q("Heberto Padilla était un poète :", "cubain", "mexicain", "espagnol", "argentin"),
    Q("L'autocritique publique forcée de Padilla a lieu en :", "1971", "1959", "1989", "1962"),
    Q("Le recueil de Padilla jugé subversif par le régime s'intitule :", "*Fuera del juego*", "*Canto general*", "*Veinte poemas de amor*", "*Versos sencillos*"),
    Q("L'autocritique de Padilla s'est déroulée devant :", "l'Union des écrivains et artistes de Cuba (UNEAC)", "le Parlement espagnol", "l'ONU", "un tribunal américain"),
    Q("L'affaire Padilla a provoqué la rupture avec la révolution cubaine de nombreux intellectuels, dont :", "Mario Vargas Llosa", "Fidel Castro", "Che Guevara", "Pablo Neruda"),
    Q("L'affaire Padilla pose surtout la question :", "de la liberté de création face au pouvoir", "de la réforme agraire", "de l'indépendance de Cuba", "des relations avec l'Espagne"),
    Q("Le réalisateur Pavel Giroud est :", "cubain", "espagnol", "argentin", "chilien"),
])
lot("obr", "Les axes d'étude liés aux œuvres (programme bac+5) : *Rencontres avec d'autres cultures* (cycle 4), *Identités et échanges* (1re), *Vivre entre générations* (2de), *Mémoire(s)* (LLCE 1re), *Dominations et insoumissions* (LLCE Tle).", [
    Q("« *Dominations et insoumissions* » est la thématique de LLCE espagnol de :", "Terminale", "Première", "Seconde", "cycle 4"),
    Q("« *Mémoire(s) : écrire l'histoire, écrire son histoire* » est un axe de LLCE espagnol de :", "Première", "Terminale", "Seconde", "cycle 3"),
    Q("« *Vivre entre générations* » est un axe de la classe de :", "Seconde", "Terminale", "cycle 4", "Première LLCE"),
    Q("« *Rencontres avec d'autres cultures* » est un thème culturel du :", "cycle 4", "lycée", "cycle 2", "BTS"),
    Q("« *Identités et échanges* » est un axe du programme de LV de :", "Première (et Terminale)", "cycle 4", "cycle 3", "Seconde uniquement"),
    Q("Pour l'oral 1 du CAPES bac+3 (session 2027), le thème de cycle 4 retenu est :", "« Langages »", "« Voyages et migrations »", "« École et société »", "« Rencontres avec d'autres cultures »"),
    Q("Pour l'oral 1 du CAPES bac+3 (session 2027), l'axe de Seconde retenu est :", "« Vivre entre générations »", "« Le passé dans le présent »", "« Sauver la planète »", "« Création et rapport aux arts »"),
    Q("Pour l'écrit 1 du CAPES bac+3 (session 2027), la question de civilisation est :", "« De la fin du franquisme à la Transition démocratique »", "« La conquête de l'Amérique »", "« La guerre civile »", "« Les révolutions latino-américaines »"),
])
lot("obr", "La Révolution mexicaine (1910-1920) : Madero, Zapata (*Tierra y libertad*), Pancho Villa, Carranza, Obregón ; Constitution de 1917 ; le PRI au pouvoir de 1929 à 2000.", [
    Q("La Révolution mexicaine commence contre la dictature de :", "Porfirio Díaz", "Benito Juárez", "Santa Anna", "Lázaro Cárdenas"),
    Q("Le révolutionnaire du Nord, chef de la División del Norte, est :", "Pancho Villa", "Emiliano Zapata", "Venustiano Carranza", "Francisco Madero"),
    Q("La Constitution mexicaine issue de la Révolution date de :", "1917", "1910", "1857", "1929"),
    Q("Le parti qui a gouverné le Mexique sans interruption de 1929 à 2000 est l'ancêtre du :", "PRI", "PAN", "PRD", "Morena"),
    Q("Le président qui nationalise le pétrole mexicain en 1938 est :", "Lázaro Cárdenas", "Porfirio Díaz", "Álvaro Obregón", "Plutarco Elías Calles"),
    Q("Le plan d'Ayala (1911) est le programme agraire de :", "Emiliano Zapata", "Pancho Villa", "Porfirio Díaz", "Madero"),
    Q("Le roman *Los de abajo* (1915), sur la Révolution, est de :", "Mariano Azuela", "Juan Rulfo", "Carlos Fuentes", "Rodolfo Usigli"),
    Q("*La muerte de Artemio Cruz* (1962), sur un révolutionnaire devenu puissant, est de :", "Carlos Fuentes", "Octavio Paz", "Juan Rulfo", "Elena Poniatowska"),
])
lot("obr", "La révolution cubaine : 26 juillet 1953 (Moncada), 1er janvier 1959 (chute de Batista), Baie des Cochons (1961), crise des missiles (1962), *Palabras a los intelectuales* de Fidel Castro (1961).", [
    Q("La révolution cubaine triomphe le :", "1er janvier 1959", "26 juillet 1953", "17 avril 1961", "1er mai 1971"),
    Q("Le dictateur renversé par la révolution cubaine est :", "Fulgencio Batista", "Gerardo Machado", "Rafael Trujillo", "Anastasio Somoza"),
    Q("La formule de Fidel Castro « *Dentro de la Revolución, todo; contra la Revolución, nada* » figure dans :", "*Palabras a los intelectuales* (1961)", "*La historia me absolverá*", "le discours de 1971 sur Padilla", "la Constitution de 1976"),
    Q("L'attaque de la caserne Moncada a lieu le :", "26 juillet 1953", "1er janvier 1959", "13 août 1926", "17 avril 1961"),
    Q("Le débarquement raté de la Baie des Cochons a lieu en :", "1961", "1959", "1962", "1971"),
    Q("La crise des missiles d'octobre 1962 oppose les États-Unis à :", "l'URSS", "la Chine", "l'Espagne", "le Mexique"),
    Q("*La historia me absolverá* est la plaidoirie de :", "Fidel Castro", "Che Guevara", "José Martí", "Heberto Padilla"),
    Q("La période de durcissement culturel à Cuba au début des années 1970 est appelée :", "*el quinquenio gris*", "*el deshielo*", "*la Movida*", "*el destape*"),
])
lot("obr", "Les notions transversales : *el poder* (le pouvoir), *la impostura* (l'imposture), *la autocrítica*, *la propaganda*, *el patriotismo*, *la insumisión*, *el intelectual comprometido*.", [
    Q(QE("la impostura"), "l'imposture", "l'impôt", "l'imposition des mains", "la posture"),
    Q(QE("la autocrítica"), "l'autocritique", "l'autorité", "la critique automobile", "l'autobiographie"),
    Q(QE("la insumisión"), "l'insoumission", "l'insomnie", "l'insertion", "l'inscription"),
    Q(QE("el intelectual comprometido"), "l'intellectuel engagé", "l'intellectuel compromis dans un scandale", "l'intellectuel promis", "le chercheur"),
    Q(QE("el gesticulador"), "celui qui fait de grands gestes, le faiseur (imposteur)", "le gestionnaire", "le geste", "le gesticulateur sportif"),
    Q(QE("el patriotismo"), "le patriotisme", "le patrimoine", "le patronage", "la patrie"),
    Q(QE("el mito"), "le mythe", "le mite", "la mitaine", "le milieu"),
    Q(QE("la dominación"), "la domination", "la dominante", "le domaine", "la donation"),
])

# ============================================================ PROGRAMMES ET DIDACTIQUE
lot("did", "Le CECRL : niveaux A1, A2 (utilisateur élémentaire), B1, B2 (indépendant), C1, C2 (expérimenté). Fin de cycle 4 en LV2 : A2 ; fin de lycée en LVB : B1 ; en LVA : B2.", [
    Q("Le niveau attendu en LV2 (LVB) en fin de cycle 4 est :", "A2", "A1", "B1", "B2"),
    Q("Le niveau attendu en fin de lycée en LVB est :", "B1", "A2", "B2", "C1"),
    Q("Le niveau attendu en fin de lycée en LVA est :", "B2", "B1", "C1", "A2"),
    Q("Les niveaux B1 et B2 du CECRL correspondent à l'utilisateur :", "indépendant", "élémentaire", "expérimenté", "débutant"),
    Q("Le CECRL a été publié par le Conseil de l'Europe en :", "2001", "1989", "2015", "1975"),
    Q("Le volume complémentaire du CECRL (2018-2020) a notamment développé :", "la médiation", "la traduction littéraire", "la phonétique", "la grammaire normative"),
    Q("Les niveaux C1 et C2 correspondent à l'utilisateur :", "expérimenté", "indépendant", "élémentaire", "intermédiaire"),
    Q("En LVA, le niveau attendu en fin de cycle 4 est :", "B1", "A2", "A1", "B2"),
])
lot("did", "Les activités langagières : compréhension de l'oral, compréhension de l'écrit, expression orale en continu, interaction orale, expression écrite, et médiation.", [
    Q("Présenter un exposé sans interruption relève de :", "l'expression orale en continu", "l'interaction orale", "la compréhension de l'oral", "la médiation"),
    Q("Un jeu de rôle à deux relève surtout de :", "l'interaction orale", "l'expression orale en continu", "la compréhension de l'écrit", "l'expression écrite"),
    Q("Expliquer en espagnol à un camarade le contenu d'un document en français relève de :", "la médiation", "la compréhension de l'écrit", "l'expression écrite", "l'interaction"),
    Q("Écouter un podcast et en relever les idées principales relève de :", "la compréhension de l'oral", "la compréhension de l'écrit", "l'expression orale", "la médiation"),
    Q("Rédiger un courriel de réponse relève de :", "l'expression écrite", "l'interaction orale", "la compréhension de l'écrit", "l'expression orale en continu"),
    Q("Combien d'activités langagières le CECRL distingue-t-il couramment au collège et au lycée (avec la médiation) ?", "6", "4", "3", "8"),
    Q("Lire un article et répondre à un questionnaire relève de :", "la compréhension de l'écrit", "l'expression écrite", "la médiation", "l'interaction écrite"),
    Q("Participer à un débat en classe relève de :", "l'interaction orale", "l'expression écrite", "la compréhension de l'oral", "l'expression orale en continu uniquement"),
])
lot("did", "L'approche actionnelle : l'élève est un acteur social qui accomplit des tâches ; la séquence est construite vers une *tarea final* (tâche finale) qui mobilise les acquis.", [
    Q("Dans l'approche actionnelle, l'élève est considéré comme :", "un acteur social qui accomplit des tâches", "un récepteur passif", "un traducteur", "un spectateur"),
    Q("La tâche finale d'une séquence est :", "une production concrète qui mobilise les acquis", "un exercice de grammaire isolé", "une dictée", "un contrôle de vocabulaire uniquement"),
    Q("Une séquence d'espagnol est organisée autour :", "d'une problématique liée à un thème ou un axe culturel", "d'une liste de verbes irréguliers", "d'un manuel suivi page par page", "d'un auteur unique"),
    Q("La *tarea intermedia* sert à :", "préparer progressivement la tâche finale", "remplacer l'évaluation", "occuper la fin d'heure", "punir les élèves"),
    Q("Dans une séance, la phase d'anticipation (avant l'écoute d'un document) sert à :", "faire émettre des hypothèses et activer le lexique", "noter les élèves", "corriger les devoirs", "traduire le document"),
    Q("La différenciation pédagogique consiste à :", "adapter les tâches et les aides aux besoins des élèves", "donner le même exercice à tous sans aide", "séparer filles et garçons", "supprimer l'évaluation"),
    Q("La perspective actionnelle s'appuie sur le :", "CECRL", "programme de 1960", "baccalauréat de 1808", "rapport Langevin-Wallon uniquement"),
    Q("Un document authentique est :", "un document produit pour des locuteurs natifs, non pour la classe", "un document inventé par le professeur", "une traduction", "un exercice de manuel"),
])
lot("did", "L'évaluation : diagnostique (avant), formative (pendant, pour apprendre), sommative (bilan), auto-évaluation, co-évaluation ; grilles critériées par activité langagière.", [
    Q("L'évaluation formative sert surtout à :", "aider l'élève à progresser pendant l'apprentissage", "classer les élèves", "délivrer un diplôme", "sanctionner"),
    Q("L'évaluation sommative intervient :", "en fin de séquence, pour faire le bilan", "avant toute séance", "uniquement à l'oral", "jamais au collège"),
    Q("L'évaluation diagnostique intervient :", "au début, pour connaître les acquis", "à la fin de l'année", "après le bac", "au conseil de classe"),
    Q("Quand les élèves s'évaluent entre eux avec une grille, on parle de :", "co-évaluation", "auto-évaluation", "évaluation sommative", "évaluation externe"),
    Q("Une grille d'évaluation critériée décrit :", "ce qui est attendu à chaque niveau de réussite", "uniquement la note finale", "la liste des élèves", "les fautes d'orthographe"),
    Q("L'épreuve de LV au baccalauréat est évaluée en référence :", "aux niveaux du CECRL", "au nombre de mots connus", "à la note du professeur principal", "au livret de famille"),
    Q("L'erreur, dans une démarche formative, est considérée comme :", "une étape normale de l'apprentissage", "une faute à punir", "un signe d'échec définitif", "un manque de respect"),
    Q("L'auto-évaluation développe surtout :", "l'autonomie et la conscience de ses progrès", "la compétition", "la mémoire visuelle", "la vitesse d'écriture"),
])
lot("did", "Les programmes de cycle 4 (thèmes) : *Langages*, *École et société*, *Voyages et migrations*, *Rencontres avec d'autres cultures*. Les programmes de lycée (axes) : *Identités et échanges*, *Espace privé et espace public*, *Art et pouvoir*, *Citoyenneté et mondes virtuels*…", [
    Q("Lequel est un thème culturel du cycle 4 ?", "« Langages »", "« Art et pouvoir »", "« Fictions et réalités »", "« Dominations et insoumissions »"),
    Q("Lequel est un thème culturel du cycle 4 ?", "« Voyages et migrations »", "« Innovations scientifiques et responsabilité »", "« Territoire et mémoire »", "« Vivre entre générations »"),
    Q("Lequel est un axe du cycle terminal (Première, Terminale) ?", "« Art et pouvoir »", "« Langages »", "« École et société »", "« Rencontres avec d'autres cultures »"),
    Q("Lequel est un axe de Seconde ?", "« Vivre entre générations »", "« Dominations et insoumissions »", "« Langages »", "« Art et pouvoir »"),
    Q("Lequel est un axe du cycle terminal ?", "« Citoyenneté et mondes virtuels »", "« École et société »", "« Voyages et migrations »", "« Le village, le quartier, la ville »"),
    Q("Lequel est un axe de Seconde ?", "« Le passé dans le présent »", "« Fictions et réalités »", "« Langages »", "« Diversité et inclusion »"),
    Q("Lequel est un axe du cycle terminal ?", "« Territoire et mémoire »", "« Les univers professionnels »", "« École et société »", "« Langages »"),
    Q("Lequel est un axe de Seconde ?", "« Sauver la planète, penser les futurs possibles »", "« Innovations scientifiques et responsabilité »", "« Art et pouvoir »", "« Rencontres avec d'autres cultures »"),
])
lot("did", "Les épreuves du CAPES : écrits (composition, traduction, épreuve didactique selon la version du concours) ; oraux (exploitation d'un dossier en lien avec un thème ou un axe, entretien sur la motivation et les valeurs de la République).", [
    Q("L'épreuve d'entretien du CAPES évalue notamment la connaissance :", "des valeurs de la République et du métier", "de la cuisine espagnole", "des règles du football", "de l'histoire de France uniquement"),
    Q("Pour la session 2027, l'écrit 1 du CAPES bac+3 porte sur deux questions : une littéraire et une :", "de civilisation", "de phonétique", "de didactique uniquement", "de traduction automatique"),
    Q("Pour la session 2027 (bac+3), l'œuvre littéraire au programme de l'écrit 1 est :", "*La caída de Madrid* de Rafael Chirbes", "*Don Quijote*", "*El gesticulador*", "*Cien años de soledad*"),
    Q("Le dossier de l'oral 1 associe un extrait d'œuvre du programme à :", "des documents hors programme", "un QCM", "une dictée", "une traduction automatique"),
    Q("Dans l'oral 1, le candidat doit construire :", "une problématique et une exploitation pédagogique", "un résumé en français uniquement", "une liste de vocabulaire", "une biographie de l'auteur"),
    Q("Le *thème* (traduction) consiste à traduire :", "du français vers l'espagnol", "de l'espagnol vers le français", "de l'anglais vers l'espagnol", "un texte ancien en moderne"),
    Q("La *version* consiste à traduire :", "de l'espagnol vers le français", "du français vers l'espagnol", "du latin vers l'espagnol", "un poème en prose"),
    Q("Le site officiel où sont publiés les programmes des concours est :", "devenirenseignant.\\allowbreak gouv.fr", "eduscol.education.fr uniquement", "legifrance.gouv.fr uniquement", "parcoursup.fr"),
])
lot("did", "Pédagogie de l'oral et du lexique : *la toma de palabra* (prise de parole), *la corrección fonética*, *el trabajo en parejas / grupos*, *la reactivación* (réactivation), *la trace écrite*.", [
    Q("La réactivation en début de séance sert à :", "remobiliser ce qui a été vu la séance précédente", "corriger l'interrogation", "faire l'appel", "présenter le programme de l'année"),
    Q("La trace écrite d'une séance doit être :", "courte, claire et construite avec les élèves", "un texte de deux pages", "dictée sans explication", "facultative"),
    Q("Pour développer l'interaction orale, on privilégie :", "le travail en binômes ou en groupes", "la dictée", "le cours magistral", "la copie du tableau"),
    Q("Une consigne efficace en langue étrangère est :", "courte, précise et accompagnée d'un exemple si besoin", "longue et détaillée", "toujours en français", "écrite au dos de la feuille"),
    Q("La correction phonétique porte en espagnol notamment sur :", "la *jota*, la *r* roulée, l'accent tonique", "les voyelles nasales", "le *th* anglais", "les liaisons"),
    Q("La « remédiation » consiste à :", "reprendre les difficultés repérées pour aider à les dépasser", "donner une punition", "refaire le même contrôle", "changer de classe"),
    Q("Faire répéter un énoncé en chœur à toute la classe s'appelle :", "la répétition collective", "la médiation", "l'auto-évaluation", "la différenciation"),
    Q("Une carte mentale (*mapa mental*) sert surtout à :", "organiser le lexique et les idées", "remplacer l'évaluation", "décorer le cahier", "noter les absences"),
])
lot("did", "Les spécialités et options : LLCE espagnol (*Langues, littératures et cultures étrangères*) en Première et Terminale, LVC en Seconde, section européenne, *Bachibac* (double diplôme bac / *bachiller*).", [
    Q("LLCE signifie :", "Langues, littératures et cultures étrangères et régionales", "Langues locales et cultures européennes", "Lecture, langue, culture et écriture", "Langue latine et culture étrangère"),
    Q("Le *Bachibac* permet d'obtenir :", "le baccalauréat et le *bachiller* espagnol", "le bac et un BTS", "un diplôme de traducteur", "le CAPES"),
    Q("L'enseignement de spécialité LLCE se choisit en :", "Première puis Terminale", "Seconde uniquement", "cycle 4", "BTS"),
    Q("Dans une section européenne espagnol, une discipline non linguistique (DNL) est enseignée :", "en partie en espagnol", "en anglais", "uniquement en français", "en latin"),
    Q("La LVC est :", "une troisième langue vivante optionnelle", "une langue obligatoire", "une option de sport", "la langue maternelle"),
    Q("En Terminale LLCE espagnol, la thématique est « *Dominations et insoumissions* » ; en Première, l'une des thématiques est :", "« *Altérité et convivencia* »", "« *Langages* »", "« *Voyages et migrations* »", "« *Sauver la planète* »"),
    Q("Le *Bachibac* existe aussi pour l'italien sous le nom de :", "*EsaBac*", "*AbiBac*", "*Bachibac* italien", "*ItaBac*"),
    Q("L'*AbiBac* concerne :", "l'allemand", "l'espagnol", "l'italien", "le portugais"),
])

# ============================================================ LANGUE ET TRADUCTION
lot("lan", "Les faits de langue : *leísmo* (*le* COD pour une personne masculine), *laísmo* (*la* COI, fautif), *loísmo*, *dequeísmo* (*de que* fautif), *queísmo* (omission fautive de *de*).", [
    Q("« *A Juan le vi ayer* » est un exemple de :", "leísmo (admis pour une personne masculine)", "laísmo", "loísmo", "dequeísmo"),
    Q("« *La dije que viniera* » (à une femme) est un exemple de :", "laísmo (incorrect)", "leísmo", "voseo", "seseo"),
    Q("« *Pienso de que tienes razón* » est un exemple de :", "dequeísmo (incorrect)", "queísmo", "leísmo", "laísmo"),
    Q("« *Me acuerdo que vino* » (au lieu de *me acuerdo de que*) est un exemple de :", "queísmo", "dequeísmo", "loísmo", "seseo"),
    Q("La forme correcte est :", "*Estoy seguro de que viene.*", "*Estoy seguro que de viene.*", "*Estoy seguro de viene.*", "*Estoy de seguro que viene.*"),
    Q("La forme correcte est :", "*Creo que es verdad.*", "*Creo de que es verdad.*", "*Creo de es verdad.*", "*De creo que es verdad.*"),
    Q("La forme correcte est :", "*Le di el libro a María.*", "*La di el libro a María.*", "*Lo di el libro a María.*", "*Les di el libro a María.*"),
    Q("La forme correcte est :", "*Me alegro de que hayas venido.*", "*Me alegro que de hayas venido.*", "*Me alegro de que has venido.*", "*Me alegro de que vendrás.*"),
])
lot("lan", "Les valeurs de *se* : réfléchi (*se lava*), réciproque (*se quieren*), pronominal (*se va*), impersonnel (*se vive bien*), passif réfléchi (*se venden pisos*), *se* = *le* devant *lo* (*se lo doy*).", [
    Q("Dans « *Se venden pisos* », *se* a une valeur :", "de passif réfléchi", "réciproque", "réfléchie", "de COI"),
    Q("Dans « *Juan y Ana se quieren* », *se* a une valeur :", "réciproque", "impersonnelle", "passive", "de COI"),
    Q("Dans « *Se lo doy a mi madre* », *se* remplace :", "*le* (COI) devant *lo*", "un sujet impersonnel", "un réfléchi", "un réciproque"),
    Q("Dans « *Aquí se vive bien* », *se* a une valeur :", "impersonnelle", "réfléchie", "réciproque", "passive avec accord"),
    Q("Dans « *Pedro se lava las manos* », *se* a une valeur :", "réfléchie", "réciproque", "impersonnelle", "de passif"),
    Q("Dans « *Se me olvidaron las llaves* », la construction exprime :", "un événement involontaire", "un ordre", "une réciprocité", "une obligation"),
    Q("Dans « *Se comió toda la tarta* », *se* a une valeur :", "intensive (aspectuelle)", "réciproque", "impersonnelle", "passive"),
    Q("Dans « *Se busca camarero* », *se* a une valeur :", "impersonnelle", "réfléchie", "réciproque", "de COD"),
])
lot("lan", "Les périphrases verbales : *ir a* + inf. (futur proche), *acabar de* (passé récent), *estar* + gér. (déroulement), *llevar* + gér. (durée), *seguir* + gér. (continuité), *ponerse a* (commencer), *volver a* (répétition), *deber de* (probabilité).", [
    Q("« *Debe de tener treinta años* » exprime :", "une probabilité", "une obligation", "un passé récent", "une habitude"),
    Q("« *Debe tener treinta años* » exprime, selon la norme :", "une obligation (mais l'usage la confond souvent avec la probabilité)", "une probabilité uniquement", "un passé récent", "une répétition"),
    Q("« *Se puso a llorar* » signifie :", "il s'est mis à pleurer", "il a fini de pleurer", "il continue à pleurer", "il vient de pleurer"),
    Q("« *Lleva tres años viviendo aquí* » exprime :", "une durée jusqu'au présent", "un futur", "une obligation", "une hypothèse"),
    Q("« *Suele cenar tarde* » exprime :", "une habitude", "une probabilité", "une obligation", "un passé récent"),
    Q("« *Anda diciendo tonterías* » exprime :", "une action répétée et diffuse (péjorative)", "un ordre", "un passé récent", "un futur proche"),
    Q("« *Tengo escritas tres cartas* » insiste sur :", "le résultat accompli", "un futur", "une probabilité", "une habitude"),
    Q("« *Vino a costar mil euros* » signifie :", "cela a coûté environ mille euros", "il est venu payer mille euros", "cela va coûter mille euros", "cela coûtait mille euros chaque jour"),
])
lot("lan", "Version (espagnol → français) : rendre le sens, pas le mot. *Echar de menos* = regretter / manquer ; *quedarse* = rester / devenir ; *soler* = avoir l'habitude ; *hacerse* = devenir.", [
    Q("Meilleure traduction de « *Se quedó ciego.* » :", "Il est devenu aveugle.", "Il est resté aveugle hier.", "Il s'est arrêté aveugle.", "Il a gardé un aveugle."),
    Q("Meilleure traduction de « *Echo de menos a mis padres.* » :", "Mes parents me manquent.", "Je jette moins mes parents.", "Je vois moins mes parents.", "Je chasse mes parents."),
    Q("Meilleure traduction de « *No hace falta que vengas.* » :", "Ce n'est pas la peine que tu viennes.", "Il ne fait pas faute que tu viennes.", "Tu ne dois pas venir.", "Il te manque de venir."),
    Q("Meilleure traduction de « *Le dio vergüenza.* » :", "Il a eu honte.", "Il lui a donné une vergue.", "Il lui a fait honte de vergogne.", "Il s'est vengé."),
    Q("Meilleure traduction de « *Por más que lo intentó, no lo consiguió.* » :", "Il a eu beau essayer, il n'y est pas arrivé.", "Il a essayé plus, il n'a rien eu.", "Pour plus d'essais, il n'a pas réussi.", "Il a réussi à force d'essayer."),
    Q("Meilleure traduction de « *Acababa de salir cuando sonó el teléfono.* » :", "Il venait de sortir quand le téléphone a sonné.", "Il finissait de sortir quand le téléphone sonna.", "Il sortait à la fin quand le téléphone a sonné.", "Il a fini de sortir et le téléphone a sonné."),
    Q("Meilleure traduction de « *A lo mejor llueve.* » :", "Il va peut-être pleuvoir.", "Au mieux, il pleut.", "Il pleut le mieux.", "Il pleuvra sûrement."),
    Q("Meilleure traduction de « *Ya no vive aquí.* » :", "Il n'habite plus ici.", "Il n'habite pas encore ici.", "Il habite déjà ici.", "Il n'a jamais habité ici."),
])
lot("lan", "Thème (français → espagnol) : « ne… que » = *solo / no… más que* ; « c'est… qui » = *es… quien* ; « il y a… que » = *hace… que* ; « dont » = *cuyo / del que* ; « on » = *se* / 3e pl. / *uno*.", [
    Q(BT("Il n'a que deux enfants."), "*Solo tiene dos hijos.*", "*No tiene que dos hijos.*", "*Tiene nada más dos de hijos.*", "*No tiene dos hijos.*"),
    Q(BT("C'est lui qui l'a fait."), "*Fue él quien lo hizo.*", "*Fue él que lo hizo.*", "*Es él lo que lo hizo.*", "*Fue él cuyo lo hizo.*"),
    Q(BT("Il y a dix ans qu'il est parti."), "*Hace diez años que se fue.*", "*Hay diez años que se fue.*", "*Desde diez años se fue.*", "*Hace diez años se iba.*"),
    Q(BT("le pays dont je rêve"), "*el país con el que sueño*", "*el país cuyo sueño*", "*el país dont sueño*", "*el país que sueño de*"),
    Q(BT("On dit qu'il va pleuvoir."), "*Dicen que va a llover.*", "*On dice que va a llover.*", "*Se dicen que va a llover.*", "*Dice que va a llover uno.*"),
    Q(BT("Plus il vieillit, plus il est sage."), "*Cuanto más envejece, más sabio es.*", "*Más envejece, más es sabio de.*", "*Tanto envejece como es sabio.*", "*Cuanto envejece, más sabio.*"),
    Q(BT("Il faut que tu le saches."), "*Es necesario que lo sepas.*", "*Hay que lo sabes.*", "*Es necesario que lo sabes.*", "*Hace falta que lo sabías.*"),
    Q(BT("Je ne m'attendais pas à ce qu'il vienne."), "*No esperaba que viniera.*", "*No esperaba que venga.*", "*No me esperaba a que vendría.*", "*No esperaba que vino.*"),
])
lot("lan", "Concordance et subjonctif : après *como si*, *antes de que*, *sin que*, *para que* (au passé) → subjonctif imparfait ; *aunque* + subjonctif = hypothèse ; *cuando* + subjonctif = futur.", [
    Q(CP("Habla como si lo … todo. (saber)"), "*supiera*", "*sabe*", "*sepa*", "*sabría*"),
    Q(CP("Se marchó sin que nadie lo … (notar)"), "*notara*", "*note*", "*notaba*", "*notó*"),
    Q(CP("Te lo dije para que lo … (saber, tú)"), "*supieras*", "*sepas ayer*", "*sabías*", "*sabrás*"),
    Q(CP("Cuando … la carta, avísame. (recibir, tú)"), "*recibas*", "*recibes*", "*recibirás*", "*recibieras*"),
    Q(CP("Aunque me lo … mil veces, no lo creeré. (jurar, tú)"), "*jures*", "*juras*", "*jurarás*", "*juraste*"),
    Q(CP("Le pidió que no … a nadie. (decírselo)"), "*se lo dijera*", "*se lo diga ayer*", "*se lo decía*", "*se lo diría*"),
    Q(CP("Si lo … sabido, no habría venido. (haber, yo)"), "*hubiera*", "*habría*", "*había*", "*haya*"),
    Q(CP("No hay nadie que lo … hacer. (poder)"), "*pueda*", "*puede*", "*podrá*", "*podía*"),
])
lot("lan", "Phonétique et orthographe : l'accent tonique, les monosyllabes à accent diacritique (*tú/tu, él/el, sí/si, más/mas, té/te, sé/se, dé/de*), *aún* (encore) / *aun* (même).", [
    Q("Dans « *Él dice que sí* », les accents sur *él* et *sí* indiquent :", "le pronom personnel et l'adverbe d'affirmation", "une faute d'orthographe", "l'interrogation", "une diphtongue"),
    Q("La phrase correcte est :", "*Aún no ha llegado.*", "*Aun no ha llegado.*", "*Áun no ha llegado.*", "*Aún no há llegado.*"),
    Q("La phrase correcte est :", "*Quiero más té.*", "*Quiero mas te.*", "*Quiero más te.*", "*Quiero mas té.*"),
    Q("La phrase correcte est :", "*No sé si vendrá.*", "*No se si vendrá.*", "*No sé sí vendrá.*", "*No se sí vendrá.*"),
    Q("Depuis la réforme de la RAE (2010), *solo* (adverbe) s'écrit en principe :", "sans accent", "toujours avec accent", "avec un tréma", "en italique"),
    Q("Le mot *examen* au pluriel s'écrit :", "*exámenes*", "*examenes*", "*exámenés*", "*examénes*"),
    Q("Le mot *carácter* au pluriel s'écrit :", "*caracteres*", "*carácteres*", "*caractéres*", "*caracterés*"),
    Q("Le *ceceo*, en Andalousie, consiste à prononcer :", "le *s* comme un *z* (interdental)", "le *z* comme un *s*", "le *ll* comme un *y*", "le *j* comme un *h*"),
])
lot("lan", "Les variétés de l'espagnol : *voseo* (Río de la Plata, Amérique centrale), *seseo* (Amérique, Canaries, Andalousie), *yeísmo* (*ll* = *y*), *ustedes* pour la 2e personne du pluriel en Amérique.", [
    Q("Le *yeísmo* consiste à :", "prononcer *ll* et *y* de la même façon", "remplacer *tú* par *vos*", "prononcer le *z* comme un *s*", "supprimer le *d* final"),
    Q("Avec le *voseo* rioplatense, « tu es » se dit :", "*vos sos*", "*vos eres*", "*vos sois*", "*vos es*"),
    Q("Avec le *voseo* rioplatense, l'impératif de *venir* est :", "*vení*", "*ven*", "*venid*", "*venga*"),
    Q("En Amérique latine, la forme *vosotros* est remplacée par :", "*ustedes*", "*vos*", "*nosotros*", "*ellos*"),
    Q("Le *seseo* est généralisé :", "en Amérique hispanique et aux Canaries", "à Madrid", "en Castille du Nord", "au Pays basque"),
    Q("Le *rehilamiento* (*ll / y* prononcés comme « ch » ou « j » français) est typique :", "de Buenos Aires", "de Madrid", "de Mexico", "de Bogota"),
    Q("En Espagne, « ordinateur » se dit *ordenador* ; en Amérique, plutôt :", "*computadora*", "*ordenador*", "*máquina*", "*calculador*"),
    Q("L'institution qui fixe la norme de l'espagnol avec les académies américaines est :", "la *Real Academia Española* (RAE)", "l'*Instituto Cervantes*", "l'Unesco", "l'*Universidad de Salamanca*"),
])


# ============================================================ BUILD
THEMES = {"fra": ("La fin du franquisme", "C0392B"), "tra": ("La Transition démocratique", "1F6FA8"),
          "chi": ("La caída de Madrid et le roman de la mémoire", "2E7D6B"), "obr": ("Œuvres et axes du programme", "6A4C93"),
          "did": ("Programmes et didactique", "C77F0A"), "lan": ("Langue et traduction", "8A5A2B")}
ORDER = list(THEMES)
PER = 8
Q, HINT = {}, {}
FALLBACK = []
for th in ORDER:
    assert len([t for t in TYPES if t[0] == th]) == PER, th
for ti, th in enumerate(ORDER):
    types = [t for t in TYPES if t[0] == th]
    for k, (_, fn, params, hint) in enumerate(types):
        for j in range(2):
            nA = ti * 2 * PER + k * 2 + j + 1
            for si, L_ in enumerate("ABCD"):
                n = nA + si * HALF
                st, ans, dis = fn(params[2 * si + j])
                opts = [ans]
                for d in dis:
                    if d not in opts:
                        opts.append(d)
                    if len(opts) == 4:
                        break
                if len(opts) < 4:
                    mm = re.fullmatch(r"\$(-?\d+)\$", ans)
                    if mm:
                        for dlt in (1, -1, 2, -2, 3):
                            c = m(str(int(mm.group(1)) + dlt))
                            if c not in opts:
                                opts.append(c); FALLBACK.append(n)
                            if len(opts) == 4:
                                break
                assert len(opts) == 4, (n, ans, dis)
                Q[n] = (th, L_, st, opts)
                HINT[n] = TYPES.index((th, fn, params, hint))
for n in range(1, HALF + 1):
    assert len({(Q[n + si * HALF][2], tuple(sorted(Q[n + si * HALF][3]))) for si in range(4)}) == 4, n

KEY = []
tex = [r"""\documentclass{article}
\usepackage[paperwidth=16cm,paperheight=14cm,margin=0cm]{geometry}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}
\usepackage{mathpazo}\usepackage{amsmath,amssymb}
\usepackage[most]{tcolorbox}
\pagestyle{empty}\setlength{\parindent}{0pt}
"""]
for th, (lab, col) in THEMES.items():
    tex.append(rf"\definecolor{{c{th}}}{{HTML}}{{{col}}}")
tex.append(r"\begin{document}")
for n in sorted(Q):
    th, serie, st, opts = Q[n]
    st = st.replace(" ?", "~?").replace(" :", "~:").replace("« ", "«~").replace(" »", "~»").replace("%", r"\%").replace(r"\\%", r"\%")
    st = st.replace(r"\,\%", r"\,\%")
    rng = random.Random(n * 17 + 4)
    perm = [0, 1, 2, 3]
    rng.shuffle(perm)
    shown = [opts[i] for i in perm]
    good = "abcd"[perm.index(0)]
    KEY.append([n, th, good, opts[0], HINT[n]])
    lab = THEMES[th][0]
    num = n if n <= HALF else f"{(n - 1) % HALF + 1} {'ABCD'[(n - 1) // HALF]}"
    shown = [o.replace("%", r"\%").replace(r"\\%", r"\%") for o in shown]
    ob = lambda i: (rf"\begin{{tcolorbox}}[enhanced,nobeforeafter,width=7.1cm,height=2.1cm,valign=center,colback=c{th}!6,colframe=c{th},arc=2.5mm,boxrule=0.9pt,left=3mm]"
                    rf"{{\Large\bfseries\color{{c{th}}}{'abcd'[i]})}}\quad\begin{{minipage}}[c]{{5.3cm}}\raggedright{'\\Large' if len(shown[i]) < 26 else '\\large'} {shown[i]}\end{{minipage}}\end{{tcolorbox}}")
    tex.append(rf"""\begin{{tcolorbox}}[enhanced,width=16cm,height=14cm,colback=white,colframe=c{th},boxrule=2pt,arc=0mm,
left=6mm,right=6mm,top=0mm,bottom=4mm,sharp corners,
overlay={{\fill[c{th}] (frame.north west) rectangle ([yshift=-1.25cm]frame.north east);
\node[anchor=west,text=white,font=\sffamily\bfseries\LARGE] at ([xshift=5mm,yshift=-0.62cm]frame.north west) {{Question {num}}};
\node[anchor=east,text=white,font=\sffamily\itshape\large] at ([xshift=-5mm,yshift=-0.62cm]frame.north east) {{{lab}}};}}]
\vspace*{{1.75cm}}
\begin{{minipage}}[t][6.9cm][c]{{\linewidth}}{'\\LARGE' if len(st) < 150 else '\\Large'}\centering
\begin{{minipage}}{{0.95\linewidth}}\raggedright\linespread{{1.25}}\selectfont {st}\end{{minipage}}
\end{{minipage}}

\vfill
{ob(0)}\hfill{ob(1)}\par\vspace{{2.5mm}}
{ob(2)}\hfill{ob(3)}
\end{{tcolorbox}}
\newpage""")
tex.append(r"\end{document}")
open(f"{OUT}/espagnolC.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'espagnol', "questions ; fallback:", FALLBACK)
