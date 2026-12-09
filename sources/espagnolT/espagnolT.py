"""Banque Espagnol Terminale (LV2, cycle terminal, niveau B1/B2) :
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

# Banque Espagnol Terminale (LV2, cycle terminal, niveau B1/B2) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
TR = lambda fr: f"Comment dit-on « {fr} » en espagnol ?"
SENS = lambda es: f"Que signifie « *{es}* » ?"
QE = lambda es: f"Que veut dire « *{es}* » ?"
BT = lambda fr: f"Quelle est la bonne traduction de « {fr} » ?"
CP = lambda es: f"Quel mot complète la phrase « *{es}* » ?"

# ============================================================ FICTIONS ET RÉALITÉS
lot("fic", "Le vocabulaire du récit : *el narrador* (narrateur), *el protagonista*, *la trama* (l'intrigue), *el desenlace* (le dénouement), *el relato* (le récit), *el cuento* (le conte, la nouvelle).", [
    Q(QE("el desenlace"), "le dénouement", "le déroulement", "le décor", "le désordre"),
    Q(QE("la trama"), "l'intrigue", "le tram", "la trame de fond uniquement", "le traumatisme"),
    Q(QE("el cuento"), "le conte, la nouvelle", "le compte", "le comptoir", "le coin"),
    Q(QE("el relato"), "le récit", "le relais", "le relief", "la relation"),
    Q(QE("el protagonista"), "le personnage principal", "le protecteur", "le prototype", "le figurant"),
    Q(QE("el narrador omnisciente"), "le narrateur qui sait tout", "le narrateur menteur", "le narrateur personnage", "le narrateur absent"),
    Q(QE("el desarrollo"), "le développement", "le désarroi", "le désordre", "le déroulé du générique"),
    Q(QE("el planteamiento"), "l'exposition (début de l'histoire)", "la plantation", "l'atterrissage", "la plainte"),
])
lot("fic", "Le réalisme magique mêle le quotidien et le merveilleux comme si c'était normal : García Márquez (*Cien años de soledad*, Macondo), Isabel Allende, Juan Rulfo (*Pedro Páramo*).", [
    Q("Le village imaginaire de *Cien años de soledad* s'appelle :", "Macondo", "Comala", "Santa María", "Vetusta"),
    Q("*Pedro Páramo* de Juan Rulfo se déroule dans le village de :", "Comala", "Macondo", "Lima", "Guernica"),
    Q("La famille de *Cien años de soledad* s'appelle :", "les Buendía", "les Trueba", "les Alba", "les Páramo"),
    Q("Dans le réalisme magique, les événements surnaturels sont présentés :", "comme ordinaires", "comme des rêves", "comme des mensonges", "comme de la science-fiction"),
    Q("*La casa de los espíritus* est un roman de :", "Isabel Allende", "Gabriel García Márquez", "Laura Esquivel", "Pablo Neruda"),
    Q("*Como agua para chocolate* (Laura Esquivel) mêle l'histoire d'amour et :", "la cuisine", "la guerre spatiale", "le football", "la musique rock"),
    Q("Gabriel García Márquez a reçu le prix Nobel de littérature en :", "1982", "1945", "2010", "1967"),
    Q("Jorge Luis Borges est célèbre pour ses nouvelles fantastiques comme :", "*El Aleph*", "*Don Quijote*", "*La Celestina*", "*Platero y yo*"),
])
lot("fic", "Les genres : *la novela* (le roman), *la poesía*, *el teatro*, *el ensayo* (l'essai), *la novela negra* (le polar), *la ciencia ficción*, *la autobiografía*.", [
    Q(QE("la novela negra"), "le roman policier", "le roman noir de deuil", "la nouvelle tragique", "le roman d'horreur uniquement"),
    Q(QE("el ensayo"), "l'essai", "l'ensemble", "l'essuyage", "le rêve"),
    Q(QE("la obra de teatro"), "la pièce de théâtre", "l'œuvre d'art", "le travail au théâtre", "le chef-d'œuvre"),
    Q(QE("el poemario"), "le recueil de poèmes", "le poète", "la poésie orale", "la rime"),
    Q(QE("la novela picaresca"), "le roman picaresque (héros pauvre et rusé)", "le roman pittoresque", "le roman à piquer", "le roman d'amour"),
    Q("Le premier roman picaresque espagnol est :", "*Lazarillo de Tormes*", "*Don Quijote*", "*La Celestina*", "*Cien años de soledad*"),
    Q(QE("el microrrelato"), "le très court récit", "le microscope", "le récit de science", "le microphone"),
    Q(QE("la autobiografía"), "l'autobiographie", "la biographie d'une voiture", "l'autoportrait", "l'auteur"),
])
lot("fic", "Les procédés : *la metáfora*, *la comparación* (*como*), *la ironía*, *la hipérbole* (exagération), *la anáfora* (répétition en début de vers), *la personificación*.", [
    Q("« *Tus ojos son dos luceros* » est :", "une métaphore", "une comparaison avec « como »", "une anaphore", "une ironie"),
    Q("« *Es fuerte como un toro* » est :", "une comparaison", "une métaphore", "une hyperbole", "une personnification"),
    Q("« *Te lo he dicho mil veces* » est :", "une hyperbole", "une anaphore", "une métaphore", "une litote"),
    Q("« *El viento canta* » est :", "une personnification", "une comparaison", "une ironie", "une hyperbole"),
    Q(QE("la anáfora"), "la répétition d'un mot en début de vers ou de phrase", "la fin d'un poème", "le contraire d'une métaphore", "une rime"),
    Q(QE("la ironía"), "dire le contraire de ce qu'on pense", "parler de fer", "exagérer", "répéter"),
    Q(QE("el tono"), "le ton", "la tonne", "le thon", "le tome"),
    Q(QE("el recurso estilístico"), "le procédé stylistique", "le recours en justice", "la ressource naturelle", "le style vestimentaire"),
])
lot("fic", "Le vocabulaire de l'imaginaire : *el sueño* (le rêve), *la pesadilla* (le cauchemar), *la locura* (la folie), *el fantasma*, *la ilusión* (espoir, joie), *el engaño* (la tromperie).", [
    Q(QE("la pesadilla"), "le cauchemar", "la pesée", "le péché", "la paresse"),
    Q(QE("la locura"), "la folie", "la location", "la louange", "la lourdeur"),
    Q(QE("el engaño"), "la tromperie", "l'engagement", "l'engin", "l'ennui"),
    Q(QE("la ilusión"), "l'espoir enthousiaste", "seulement le tour de magie", "la désillusion", "l'illumination"),
    Q(QE("soñar despierto"), "rêver éveillé", "dormir debout", "se réveiller en sursaut", "rêver de dormir"),
    Q(QE("el fantasma"), "le fantôme", "le fantasme uniquement", "la fanfare", "le fanatique"),
    Q(QE("inverosímil"), "invraisemblable", "inversé", "invisible", "inévitable"),
    Q(QE("desvanecerse"), "s'évanouir, disparaître", "se dévaloriser", "se dévoiler", "se défendre"),
])
lot("fic", "Don Quichotte, héros de Cervantes (1605 et 1615) : un hidalgo qui, à force de lire des romans de chevalerie, se prend pour un chevalier errant.", [
    Q("Don Quichotte devient fou à force de lire :", "des romans de chevalerie", "des journaux", "la Bible", "des poèmes d'amour"),
    Q("Le cheval de Don Quichotte s'appelle :", "Rocinante", "Babieca", "Platero", "Bucéphale"),
    Q("La dame imaginaire de Don Quichotte s'appelle :", "Dulcinea del Toboso", "Celestina", "Bernarda Alba", "Isabel"),
    Q("Don Quichotte vient de la région de :", "la Manche", "l'Andalousie", "la Galice", "la Catalogne"),
    Q("Sancho Panza représente surtout :", "le bon sens réaliste", "l'idéalisme", "la folie", "la noblesse"),
    Q("La première partie de *Don Quijote* est publiée en :", "1605", "1492", "1789", "1898"),
    Q("L'adjectif « quichottesque » (*quijotesco*) qualifie quelqu'un :", "d'idéaliste qui défend des causes perdues", "de très riche", "de méchant", "de paresseux"),
    Q("*Don Quijote* est souvent considéré comme :", "le premier roman moderne", "le premier poème espagnol", "une pièce de théâtre", "un livre d'histoire"),
])
lot("fic", "Le théâtre et la poésie : Lorca (*Romancero gitano*, *Bodas de sangre*), Machado (*Caminante, no hay camino*), Neruda (*Veinte poemas de amor*), Calderón (*La vida es sueño*).", [
    Q("« *Caminante, no hay camino, se hace camino al andar* » est un vers de :", "Antonio Machado", "Pablo Neruda", "Lorca", "Cervantes"),
    Q("*La vida es sueño* est une pièce de :", "Calderón de la Barca", "Lope de Vega", "Lorca", "Unamuno"),
    Q("*Bodas de sangre* est une tragédie de :", "Federico García Lorca", "Antonio Machado", "Miguel Hernández", "Tirso de Molina"),
    Q("*Veinte poemas de amor y una canción desesperada* est de :", "Pablo Neruda", "Gabriela Mistral", "Octavio Paz", "Rubén Darío"),
    Q("Le personnage de *Don Juan*, séducteur, apparaît dans *El burlador de Sevilla* de :", "Tirso de Molina", "Cervantes", "Lorca", "Borges"),
    Q("*Platero y yo* de Juan Ramón Jiménez raconte l'amitié du poète avec :", "un âne", "un chien", "un cheval", "un oiseau"),
    Q("Le poète nicaraguayen Rubén Darío est le grand représentant du :", "modernisme", "surréalisme", "réalisme magique", "baroque"),
    Q("Le Mexicain Octavio Paz a reçu le prix Nobel en :", "1990", "1945", "1982", "2010"),
])
lot("fic", "Fiction et réalité : *verosímil* (vraisemblable), *ficticio*, *real*, *el testimonio* (témoignage), *la crónica*, *la memoria*, *basado en hechos reales* (inspiré de faits réels).", [
    Q(QE("basado en hechos reales"), "inspiré de faits réels", "basé sur des faits royaux", "entièrement inventé", "tiré d'un rêve"),
    Q(QE("verosímil"), "vraisemblable", "véridique certainement", "invraisemblable", "vérifié"),
    Q(QE("ficticio"), "fictif", "fixé", "factice et cassé", "fictionnel et vrai"),
    Q(QE("la crónica"), "la chronique", "la maladie chronique uniquement", "la chronologie", "la couronne"),
    Q(QE("la novela histórica"), "le roman historique", "le roman hystérique", "l'histoire romaine", "le manuel d'histoire"),
    Q(QE("el punto de vista"), "le point de vue", "le point de vente", "la vue de près", "le point final"),
    Q(QE("los hechos"), "les faits", "les fées", "les haies", "les échecs"),
    Q(QE("inventar"), "inventer", "inventorier", "éventer", "investir"),
])

# ============================================================ INNOVATIONS SCIENTIFIQUES ET RESPONSABILITÉ
lot("sci", "La science : *el avance científico* (le progrès), *el investigador* (le chercheur), *la investigación* (la recherche), *el descubrimiento* (la découverte), *el invento* (l'invention).", [
    Q(QE("el investigador"), "le chercheur", "l'investisseur", "l'enquêteur uniquement", "l'inventeur de jeux"),
    Q(QE("la investigación"), "la recherche", "l'investiture", "l'investissement", "l'invention"),
    Q(QE("el descubrimiento"), "la découverte", "le découragement", "la description", "le découpage"),
    Q(QE("el invento"), "l'invention", "l'inventaire", "le vent", "l'invité"),
    Q(QE("el laboratorio"), "le laboratoire", "le labour", "le labyrinthe", "le lavabo"),
    Q(QE("el avance científico"), "le progrès scientifique", "l'avance d'argent", "l'avant-scène", "la science-fiction"),
    Q(QE("la vacuna"), "le vaccin", "la vache", "la vacance", "le vide"),
    Q(QE("el ensayo clínico"), "l'essai clinique", "la clinique d'essai", "l'essai littéraire", "le cliché"),
])
lot("sci", "La bioéthique : *la clonación*, *la manipulación genética*, *la eutanasia* (légalisée en Espagne en 2021), *la reproducción asistida*, *los transgénicos* (OGM).", [
    Q(QE("los transgénicos"), "les OGM", "les transports génériques", "les transferts de gènes humains uniquement", "les traitements"),
    Q(QE("la clonación"), "le clonage", "la clôture", "le clown", "la cloche"),
    Q(QE("la manipulación genética"), "la manipulation génétique", "la manipulation d'un génie", "la manifestation", "le génie civil"),
    Q("L'Espagne a légalisé l'euthanasie en :", "2021", "1978", "2005", "1992"),
    Q(QE("el donante de órganos"), "le donneur d'organes", "le donateur d'orgues", "l'organiste", "le receveur"),
    Q(QE("la reproducción asistida"), "la procréation médicalement assistée", "la reproduction d'un tableau", "l'assistance sociale", "la photocopie"),
    Q(QE("los límites éticos"), "les limites éthiques", "les limites étiquetées", "les limites ethniques", "les frontières"),
    Q(QE("el comité de ética"), "le comité d'éthique", "le comité des fêtes", "le comité d'entreprise", "le comité étiquette"),
])
lot("sci", "Le numérique et l'IA : *la inteligencia artificial*, *el algoritmo*, *los datos* (les données), *el robot*, *la automatización*, *el ciberataque*, *la realidad virtual*.", [
    Q(QE("el algoritmo"), "l'algorithme", "le logarithme", "l'algue", "le rythme"),
    Q(QE("la automatización"), "l'automatisation", "l'automobile", "l'autonomie", "l'autorisation"),
    Q(QE("el ciberataque"), "la cyberattaque", "le cybercafé", "la cyberculture", "l'attaque d'un robot"),
    Q(QE("la realidad virtual"), "la réalité virtuelle", "la réalité virale", "la vertu réelle", "la réalité augmentée uniquement"),
    Q(QE("la brecha digital"), "la fracture numérique", "la brèche dans un doigt", "le bug informatique", "la porte numérique"),
    Q(QE("el aprendizaje automático"), "l'apprentissage automatique", "l'apprentissage de la conduite", "l'automate", "l'apprenti"),
    Q(QE("sustituir a los humanos"), "remplacer les humains", "substituer les huîtres", "soutenir les humains", "imiter les humains"),
    Q(QE("el reconocimiento facial"), "la reconnaissance faciale", "la reconnaissance de dette", "le maquillage", "la façade"),
])
lot("sci", "La santé : *la sanidad pública* (système de santé public), *la esperanza de vida* (espérance de vie), *la pandemia*, *el contagio*, *la cura* (la guérison), *el tratamiento*.", [
    Q(QE("la esperanza de vida"), "l'espérance de vie", "l'espoir d'une vie meilleure", "le sens de la vie", "la vie d'espérance"),
    Q(QE("la sanidad pública"), "le système de santé public", "la santé publique uniquement mentale", "l'hygiène des rues", "la salle publique"),
    Q(QE("la cura"), "la guérison, le traitement", "le curé", "la cure de repos uniquement", "la cour"),
    Q(QE("el contagio"), "la contagion", "le contact", "le contenu", "le comptage"),
    Q(QE("la enfermedad"), "la maladie", "l'infirmerie", "l'enfermement", "l'enfance"),
    Q(QE("el sistema inmunológico"), "le système immunitaire", "le système immobilier", "le système monétaire", "le système nerveux"),
    Q(QE("la mascarilla"), "le masque (sanitaire)", "le mascara", "la mascotte", "le masque de carnaval uniquement"),
    Q(QE("el confinamiento"), "le confinement", "la confiance", "la confiture", "la confirmation"),
])
lot("sci", "L'environnement : *el cambio climático*, *las emisiones de CO2*, *la huella de carbono*, *la transición energética*, *el desarrollo sostenible* (développement durable).", [
    Q(QE("la huella de carbono"), "l'empreinte carbone", "la trace de charbon", "le carbone fossile", "l'huile de carbone"),
    Q(QE("el desarrollo sostenible"), "le développement durable", "le développement soutenu par l'État", "le soutien au développement", "le développement rapide"),
    Q(QE("la transición energética"), "la transition énergétique", "le transport d'énergie", "la transmission électrique", "l'énergie de transition"),
    Q(QE("los combustibles fósiles"), "les combustibles fossiles", "les fossiles combustibles uniquement", "les fusils", "les carburants verts"),
    Q(QE("el deshielo"), "la fonte des glaces", "le déshonneur", "la glace", "le déluge"),
    Q(QE("la deforestación"), "la déforestation", "la déformation", "la défense de la forêt", "la reforestation"),
    Q(QE("la sobreexplotación"), "la surexploitation", "l'explosion", "l'exploitation durable", "la surenchère"),
    Q(QE("los paneles solares"), "les panneaux solaires", "les paniers solaires", "les panels de sol", "les éoliennes"),
])
lot("sci", "Grands scientifiques hispaniques : Santiago Ramón y Cajal (neurones, Nobel 1906), Severo Ochoa (Nobel 1959), Margarita Salas (biologie), Isaac Peral (sous-marin).", [
    Q("Santiago Ramón y Cajal est célèbre pour ses travaux sur :", "les neurones", "les planètes", "les volcans", "les ordinateurs"),
    Q("Isaac Peral a conçu un des premiers :", "sous-marins", "avions", "téléphones", "trains à vapeur"),
    Q("Margarita Salas était une scientifique espagnole spécialiste de :", "la biologie moléculaire", "l'astronomie", "la géologie", "l'architecture"),
    Q("Ramón y Cajal a reçu le prix Nobel de médecine en :", "1906", "1959", "1992", "2010"),
    Q("Juan de la Cierva a inventé :", "l'autogire (ancêtre de l'hélicoptère)", "le téléphone", "la machine à vapeur", "le moteur électrique"),
    Q("Le Mexicain Mario Molina a reçu le prix Nobel de chimie en 1995 pour ses travaux sur :", "la couche d'ozone", "les volcans", "les vaccins", "les robots"),
    Q("Le *Chupa Chups* et la serpillière (*fregona*) sont des inventions :", "espagnoles", "mexicaines", "argentines", "cubaines"),
    Q("Le stylo à bille a été développé par l'Argentin d'origine hongroise :", "László Bíró", "Isaac Peral", "Severo Ochoa", "Ramón y Cajal"),
])
lot("sci", "Peser le pour et le contre : *por un lado… por otro*, *si bien* (même si), *no obstante* (néanmoins), *conviene* (il convient), *cabe destacar* (il faut souligner).", [
    Q(SENS("no obstante"), "néanmoins", "non obstiné", "sans obstacle", "pas encore"),
    Q(SENS("si bien"), "bien que, même si", "si bien sûr", "très bien", "aussi bien"),
    Q(SENS("cabe destacar que"), "il faut souligner que", "il tient dans la tête que", "on peut détacher que", "il est clair que non"),
    Q(SENS("en cuanto a"), "quant à", "en combien", "dès que", "autant que"),
    Q(SENS("de hecho"), "en fait", "défait", "d'ailleurs non", "de fait accompli uniquement"),
    Q(SENS("por otra parte"), "par ailleurs", "pour une autre partie", "par une autre porte", "de l'autre côté de la rue"),
    Q(SENS("es más"), "qui plus est", "c'est la mer", "c'est mieux", "c'est moins"),
    Q(SENS("por ende"), "par conséquent", "par la fin", "pour toujours", "en dessous"),
])
lot("sci", "Exprimer la crainte et l'espoir : *temer que* + subjonctif, *tener miedo de que*, *esperar que* + subjonctif, *confiar en que*, *ojalá*.", [
    Q(CP("Temo que la tecnología nos … (controlar)"), "*controle*", "*controla*", "*controlará*", "*controlar*"),
    Q(CP("Espero que la ciencia … una cura. (encontrar)"), "*encuentre*", "*encuentra*", "*encontrará*", "*encontrar*"),
    Q(CP("Tenía miedo de que la máquina … (fallar)"), "*fallara*", "*falle*", "*fallaba*", "*fallará*"),
    Q(CP("Confío en que todo … bien. (salir)"), "*salga*", "*sale*", "*saliera*", "*salir*"),
    Q(CP("Me preocupa que los robots … nuestro trabajo. (quitar)"), "*quiten*", "*quitan*", "*quitarán*", "*quitar*"),
    Q(CP("Esperaban que la vacuna … eficaz. (ser)"), "*fuera*", "*sea*", "*era*", "*será*"),
    Q(CP("Ojalá la IA nos … a vivir mejor. (ayudar)"), "*ayude*", "*ayuda*", "*ayudará*", "*ayudar*"),
    Q(CP("Temíamos que … demasiado tarde. (ser)"), "*fuera*", "*sea*", "*es*", "*será*"),
])

# ============================================================ TERRITOIRE ET MÉMOIRE
lot("ter", "Territoire : *la frontera*, *el territorio*, *la soberanía* (souveraineté), *el desplazado* (déplacé), *la tierra* (terre, patrie), *el paisaje* (paysage), *el arraigo* (enracinement).", [
    Q(QE("la soberanía"), "la souveraineté", "la sobriété", "la sombre histoire", "la superbe"),
    Q(QE("el desplazado"), "la personne déplacée", "le déplacement de meubles", "le déplaisant", "le dépassé"),
    Q(QE("el arraigo"), "l'enracinement", "l'arrogance", "l'arrivée", "l'arrière"),
    Q(QE("el paisaje"), "le paysage", "le pays", "le passage", "le paysan"),
    Q(QE("la reivindicación territorial"), "la revendication territoriale", "la vengeance territoriale", "la réunion territoriale", "le territoire réservé"),
    Q(QE("los pueblos originarios"), "les peuples autochtones", "les villages d'origine uniquement", "les originaux", "les premiers colons"),
    Q(QE("la independencia"), "l'indépendance", "l'indépendant uniquement", "l'indifférence", "l'indemnité"),
    Q(QE("el conflicto armado"), "le conflit armé", "le conflit d'armoire", "l'armée", "la paix armée"),
])
lot("ter", "Mémoire : *recordar* (se souvenir), *conmemorar*, *el monumento*, *las víctimas*, *los desaparecidos*, *la reparación*, *la reconciliación*, *pasar página* (tourner la page).", [
    Q(QE("pasar página"), "tourner la page", "passer une page", "lire un livre", "sauter un chapitre"),
    Q(QE("conmemorar"), "commémorer", "commenter", "commander", "communiquer"),
    Q(QE("la reparación"), "la réparation (des victimes)", "la répartition", "la préparation", "la repartie"),
    Q(QE("la reconciliación"), "la réconciliation", "la reconnaissance", "la reconstitution", "la conciliation fiscale"),
    Q(QE("la memoria colectiva"), "la mémoire collective", "le mémoire de groupe", "la collection de souvenirs", "la mémoire courte"),
    Q(QE("el olvido"), "l'oubli", "l'olivier", "le vide", "l'ovale"),
    Q(QE("la fosa común"), "la fosse commune", "la fausse communauté", "le fossé commun", "la tombe familiale"),
    Q(QE("exhumar"), "exhumer", "enterrer", "exhorter", "exiler"),
])
lot("ter", "Les peuples autochtones et leurs luttes : Mapuches (Chili), Zapatistes (Chiapas, 1994), Aymaras (Bolivie, Evo Morales), Rigoberta Menchú (Mayas, Guatemala).", [
    Q("L'Armée zapatiste de libération nationale (EZLN) s'est soulevée en 1994 au :", "Chiapas (Mexique)", "Chili", "Pérou", "Pays basque"),
    Q("Evo Morales, premier président d'origine autochtone de Bolivie, est :", "aymara", "mapuche", "maya", "guarani"),
    Q("Les Mapuches revendiquent des terres surtout :", "au Chili et en Argentine", "au Mexique", "en Espagne", "à Cuba"),
    Q("Rigoberta Menchú a reçu le prix Nobel de la paix en :", "1992", "1982", "2005", "1975"),
    Q("La *Pachamama* est, dans les Andes :", "la Terre-Mère", "une danse", "un plat", "une montagne précise"),
    Q("La Bolivie se définit dans sa Constitution comme un État :", "plurinational", "monarchique", "fédéral européen", "colonial"),
    Q("Le *buen vivir* (*sumak kawsay*) est un principe :", "d'harmonie avec la nature et la communauté", "de consommation maximale", "de compétition", "militaire"),
    Q("Le sous-commandant Marcos était le porte-parole :", "des zapatistes", "des Mapuches", "des Incas", "des Brigades internationales"),
])
lot("ter", "Mémoire espagnole : *la Guerra Civil* (1936-1939), *el franquismo*, *la Transición*, *la Ley de Memoria Democrática* (2022), *los niños robados*, *el exilio republicano*.", [
    Q("La loi espagnole de « mémoire démocratique » date de :", "2022", "1978", "1939", "2000"),
    Q("Les « *niños robados* » sont des bébés :", "volés à leurs familles sous le franquisme et après", "nés pendant les Jeux olympiques", "partis en vacances", "adoptés au Mexique légalement"),
    Q("Le poète Antonio Machado est mort en exil en 1939 à :", "Collioure (France)", "Mexico", "Buenos Aires", "Paris"),
    Q("Le Mexique du président Lázaro Cárdenas a accueilli :", "de nombreux républicains espagnols exilés", "Franco", "les rois d'Espagne", "les Brigades internationales en 1980"),
    Q("La *Transición* aboutit à :", "la Constitution démocratique de 1978", "la dictature", "la guerre civile", "la monarchie absolue"),
    Q("Le coup d'État manqué du 23 février 1981 est appelé :", "*el 23-F*", "*la Movida*", "*el 15-M*", "*la Diada*"),
    Q("La *Movida madrileña* des années 1980 est :", "un mouvement culturel de liberté après Franco", "une manifestation contre l'Europe", "une loi agricole", "une fête religieuse"),
    Q("Le camp d'Argelès-sur-Mer a accueilli en 1939 :", "les réfugiés républicains espagnols", "les touristes espagnols", "l'armée de Franco", "les rois d'Espagne"),
])
lot("ter", "Frontières et conflits en Amérique latine : Mexique / États-Unis, guerre des Malouines (*las Malvinas*, 1982), conflit armé en Colombie (accord de paix FARC 2016).", [
    Q("En 1982, l'Argentine et le Royaume-Uni s'affrontent pour :", "les îles Malouines", "les Canaries", "les Galápagos", "Cuba"),
    Q("L'accord de paix entre le gouvernement colombien et les FARC a été signé en :", "2016", "1990", "1975", "2022"),
    Q("Le Mexique a perdu près de la moitié de son territoire au profit des États-Unis en :", "1848", "1492", "1910", "1959"),
    Q("La Californie, le Texas et le Nouveau-Mexique ont appartenu :", "au Mexique", "à l'Espagne uniquement au XXe siècle", "au Canada", "à la France"),
    Q("La *Ciudad Juárez* est une ville mexicaine frontalière d'*El Paso*, aux :", "États-Unis", "Guatemala", "Belize", "Cuba"),
    Q("Le Chili a gagné la guerre du Pacifique (1879-1884) contre le Pérou et :", "la Bolivie", "l'Argentine", "l'Équateur", "l'Espagne"),
    Q("Depuis cette guerre, la Bolivie n'a plus :", "d'accès à la mer", "de capitale", "de montagnes", "de frontières"),
    Q("Le canal de Panama a été rendu au Panama par les États-Unis en :", "1999", "1914", "1945", "2010"),
])
lot("ter", "La ville et l'espace : *la ciudad dormitorio* (ville-dortoir), *el éxodo rural*, *la España vaciada*, *la periferia*, *las villas miseria* (bidonvilles argentins), *las favelas* (Brésil).", [
    Q(QE("la España vaciada"), "l'Espagne rurale qui se dépeuple", "l'Espagne en vacances", "l'Espagne des villes", "l'Espagne sans eau"),
    Q(QE("las villas miseria"), "les bidonvilles (Argentine)", "les villas de luxe", "les villages de montagne", "les villes misérables d'Espagne uniquement"),
    Q(QE("la ciudad dormitorio"), "la ville-dortoir", "la ville qui dort", "le quartier des hôtels", "la ville historique"),
    Q(QE("la despoblación"), "le dépeuplement", "la dépollution", "la déportation", "la dépopularité"),
    Q(QE("la urbanización"), "l'urbanisation (ou lotissement)", "l'urbanité", "l'urgence", "l'université"),
    Q(QE("el barrio marginal"), "le quartier défavorisé", "le quartier en marge du fleuve", "le quartier d'affaires", "le centre historique"),
    Q(QE("la periferia"), "la périphérie", "la péripétie", "le périphérique", "la perfidie"),
    Q(QE("el campo y la ciudad"), "la campagne et la ville", "le camp et la cité", "le champ et la cité antique", "le stade et la ville"),
])
lot("ter", "Les régions et les nationalismes en Espagne : Catalogne (*la Diada*, référendum de 2017), Pays basque (fin d'ETA en 2018), Galice ; *el independentismo*.", [
    Q("En 2017, la Catalogne organise un référendum sur :", "l'indépendance", "l'euro", "la monarchie", "la corrida"),
    Q("La *Diada* est la fête nationale de :", "la Catalogne", "la Galice", "l'Andalousie", "Madrid"),
    Q("L'organisation basque ETA a annoncé sa dissolution en :", "2018", "1975", "1992", "2001"),
    Q(QE("el independentismo"), "le mouvement indépendantiste", "l'indépendance personnelle", "l'indifférence", "l'individualisme"),
    Q("La *Diada* se célèbre le :", "11 septembre", "12 octobre", "6 décembre", "1er mai"),
    Q("La langue co-officielle de la Galice est :", "le galicien", "le basque", "le catalan", "l'asturien"),
    Q("Les communautés autonomes ont été créées par :", "la Constitution de 1978", "Franco", "les Rois catholiques", "l'Union européenne"),
    Q("*Senyera* est le nom du drapeau :", "catalan", "basque", "galicien", "andalou"),
])
lot("ter", "Le patrimoine naturel : *la Amazonía*, *los Andes*, *la Patagonia*, *los parques nacionales* (Doñana, Torres del Paine), *la biodiversidad*.", [
    Q("Le parc national de *Doñana*, grande zone humide, est en :", "Andalousie", "Galice", "Catalogne", "Castille"),
    Q("Le parc *Torres del Paine* se trouve en :", "Patagonie chilienne", "Andalousie", "Mexique", "Colombie"),
    Q("Le plus haut sommet des Amériques, l'*Aconcagua*, est en :", "Argentine", "Chili", "Pérou", "Équateur"),
    Q("Le *Teide*, plus haut sommet d'Espagne, est un volcan situé :", "aux Canaries", "dans les Pyrénées", "en Sierra Nevada", "aux Baléares"),
    Q(QE("la biodiversidad"), "la biodiversité", "la bibliothèque", "la biographie", "la diversité culturelle"),
    Q("Le glacier *Perito Moreno* se trouve en :", "Argentine", "Espagne", "Bolivie", "Mexique"),
    Q("La forêt amazonienne couvre notamment le Brésil, le Pérou, la Colombie et :", "l'Équateur", "le Chili", "l'Uruguay", "Cuba"),
    Q("Les îles Galápagos ont inspiré à Darwin la théorie de :", "l'évolution", "la gravitation", "la relativité", "l'électricité"),
])

# ============================================================ CITOYENNETÉ ET MONDES VIRTUELS
lot("cit", "La démocratie : *el ciudadano*, *los derechos y deberes* (droits et devoirs), *el compromiso* (l'engagement), *la participación*, *el voto*, *la corrupción*, *la transparencia*.", [
    Q(QE("el compromiso"), "l'engagement", "le compromis uniquement", "la promesse de mariage", "la compression"),
    Q(QE("los deberes cívicos"), "les devoirs civiques", "les devoirs scolaires", "les dettes civiles", "les débats"),
    Q(QE("la corrupción"), "la corruption", "la correction", "la course", "la corrosion"),
    Q(QE("la transparencia"), "la transparence", "le transport", "la transpiration", "la tranquillité"),
    Q(QE("el sufragio universal"), "le suffrage universel", "la souffrance universelle", "l'univers des suffrages", "le vote des femmes uniquement"),
    Q(QE("la participación ciudadana"), "la participation citoyenne", "la part du citoyen", "la ville participative", "la citation"),
    Q(QE("los partidos políticos"), "les partis politiques", "les matchs politiques", "les départs politiques", "les parties de cartes"),
    Q(QE("la desigualdad"), "l'inégalité", "la désignation", "le désir", "la dégradation"),
])
lot("cit", "Les mondes virtuels : *el internauta*, *el influencer*, *el avatar*, *el metaverso*, *los videojuegos*, *la identidad digital*, *el anonimato*.", [
    Q(QE("el internauta"), "l'internaute", "l'interne", "l'astronaute", "l'internat"),
    Q(QE("el anonimato"), "l'anonymat", "l'animal", "l'antonyme", "l'année"),
    Q(QE("la identidad digital"), "l'identité numérique", "l'empreinte digitale", "l'identité du doigt", "la carte d'identité"),
    Q(QE("el metaverso"), "le métavers", "le méta-vers de poésie", "le métal", "le verso"),
    Q(QE("los videojuegos"), "les jeux vidéo", "les vidéos de jeux uniquement", "les jeux de vide", "les juges vidéo"),
    Q(QE("la adicción"), "l'addiction", "l'addition", "l'adoption", "l'adaptation"),
    Q(QE("el perfil falso"), "le faux profil", "le profil faux d'un visage", "le profil bas", "le portrait"),
    Q(QE("navegar por internet"), "naviguer sur internet", "faire du bateau", "nager sur internet", "négocier en ligne"),
])
lot("cit", "La désinformation : *las noticias falsas / los bulos* (fake news), *verificar* (vérifier), *la fuente* (la source), *el sesgo* (le biais), *la manipulación*, *el espíritu crítico*.", [
    Q(QE("los bulos"), "les fausses informations", "les bulles", "les boules", "les bulletins de vote"),
    Q(QE("verificar la fuente"), "vérifier la source", "vérifier la fontaine", "vérifier la fonte", "vérifier la force"),
    Q(QE("el sesgo"), "le biais", "le sexe", "le sens", "le seuil"),
    Q(QE("el espíritu crítico"), "l'esprit critique", "l'esprit critiqué", "le critique de cinéma", "l'esprit de contradiction uniquement"),
    Q(QE("difundir"), "diffuser", "défendre", "diffamer", "fondre"),
    Q(QE("viral"), "viral", "virtuel", "virile", "véritable"),
    Q(QE("la posverdad"), "la post-vérité", "la vérité d'après", "le post-scriptum", "la vérité vraie"),
    Q(QE("contrastar la información"), "recouper l'information", "contraster les couleurs", "contredire l'information", "copier l'information"),
])
lot("cit", "Mouvements citoyens : *el 15-M* (indignés, 2011), *la marea verde* (droit à l'avortement, Argentine 2020), *Ni una menos* (contre les féminicides), *Fridays for Future*.", [
    Q("Le mouvement *15-M* (2011) est aussi appelé le mouvement des :", "indignés", "gilets jaunes", "zapatistes", "étudiants de 68"),
    Q("*Ni una menos* est un mouvement contre :", "les violences faites aux femmes", "la pollution", "la corrida", "les impôts"),
    Q("La *marea verde* argentine a obtenu en 2020 :", "la légalisation de l'avortement", "le droit de vote", "l'indépendance", "un nouveau président"),
    Q("La couleur symbole de la *marea verde* est :", "le vert", "le violet", "le rouge", "le jaune"),
    Q("La place madrilène occupée par les indignés en 2011 est :", "la Puerta del Sol", "la Plaza Mayor de Salamanca", "la place de Mai", "le Zócalo"),
    Q("Le *Zócalo*, grande place de rassemblement, se trouve à :", "Mexico", "Madrid", "Lima", "Buenos Aires"),
    Q(QE("una huelga general"), "une grève générale", "un général en grève", "une guerre générale", "une généralisation"),
    Q(QE("la desobediencia civil"), "la désobéissance civile", "la désobligeance", "l'obéissance civile", "la désolation"),
])
lot("cit", "L'engagement : *comprometerse con una causa*, *el voluntariado* (bénévolat), *luchar por* (lutter pour), *denunciar* (dénoncer), *alzar la voz* (élever la voix).", [
    Q(QE("comprometerse con una causa"), "s'engager pour une cause", "se compromettre avec une cause", "se promettre une cause", "causer des problèmes"),
    Q(QE("el voluntariado"), "le bénévolat", "la volonté", "le volontaire forcé", "la volaille"),
    Q(QE("alzar la voz"), "élever la voix", "aller voir", "baisser la voix", "lâcher la voix"),
    Q(QE("luchar por la igualdad"), "lutter pour l'égalité", "lutter contre l'égalité", "lutter à égalité", "s'égaliser"),
    Q(QE("dar la cara"), "assumer, faire face", "donner un visage", "gifler", "se maquiller"),
    Q(QE("hacerse oír"), "se faire entendre", "se faire or", "faire un bruit", "écouter"),
    Q(QE("el activista"), "le militant", "l'acteur", "l'activité", "l'actionnaire"),
    Q(QE("sensibilizar"), "sensibiliser", "sentir", "se sentir sensible", "sensibiliser la peau"),
])
lot("cit", "Les médias numériques : *la prensa digital*, *el periodismo ciudadano*, *el pódcast*, *la libertad de prensa*, *la censura*, *el clic*, *la suscripción*.", [
    Q(QE("el periodismo ciudadano"), "le journalisme citoyen", "le périodique de la ville", "le journal municipal", "le journaliste de la ville"),
    Q(QE("la libertad de prensa"), "la liberté de la presse", "la liberté de presser", "la presse libre uniquement gratuite", "la liberté d'imprimerie"),
    Q(QE("la suscripción"), "l'abonnement", "la souscription bancaire", "la suspicion", "la suspension"),
    Q(QE("el titular"), "le gros titre", "le titulaire", "le tuteur", "le titre de film"),
    Q(QE("la portada"), "la une (première page)", "la portée", "la porte", "le portail"),
    Q(QE("el reportaje"), "le reportage", "le rapport", "la reportée", "le repos"),
    Q(QE("la entrevista"), "l'interview", "l'entrevue secrète", "l'entrée", "l'entracte"),
    Q(QE("la tirada"), "le tirage", "la tirade", "le tir", "la tirelire"),
])
lot("cit", "Discours rapporté au passé : *dijo que* + imparfait / conditionnel / plus-que-parfait ; *pidió que* + subjonctif imparfait ; *preguntó si* + indicatif.", [
    Q(CP("El ministro dijo que … medidas. (tomar, él)"), "*tomaría*", "*tomará*", "*tome*", "*tomó mañana*"),
    Q(CP("Los manifestantes pidieron que el gobierno los … (escuchar)"), "*escuchara*", "*escuche*", "*escuchaba*", "*escuchará*"),
    Q(CP("La periodista preguntó si … pruebas. (haber)"), "*había*", "*hubiera*", "*habría habido*", "*haya*"),
    Q(CP("Explicó que ya … la noticia. (leer, ella)"), "*había leído*", "*ha leído*", "*leerá*", "*lea*"),
    Q(CP("Nos aconsejó que … las fuentes. (verificar, nosotros)"), "*verificáramos*", "*verifiquemos*", "*verificamos*", "*verificaremos*"),
    Q(CP("Afirmó que la situación … grave. (ser)"), "*era*", "*fuera*", "*sea*", "*será*"),
    Q(CP("Me prometió que … al día siguiente. (venir, él)"), "*vendría*", "*vendrá*", "*venga*", "*viniera*"),
    Q(CP("Les ordenó que … (callarse)"), "*se callaran*", "*se callan*", "*se callarán*", "*se callen ayer*"),
])
lot("cit", "Pour un débat : *estoy a favor de / en contra de*, *desde mi punto de vista*, *hay que tener en cuenta que*, *no cabe duda de que* (il ne fait aucun doute que).", [
    Q(SENS("no cabe duda de que"), "il ne fait aucun doute que", "il n'y a pas de place pour le doute dans la boîte", "il faut douter que", "on ne sait pas si"),
    Q(SENS("estoy en contra de"), "je suis contre", "je suis à côté de", "je suis tout contre", "je suis en train de"),
    Q(SENS("desde mi punto de vista"), "de mon point de vue", "depuis ma fenêtre", "à partir de ma vue", "depuis le point"),
    Q(SENS("hay que tener en cuenta que"), "il faut tenir compte du fait que", "il faut raconter que", "il faut avoir un compte", "il faut compter sur"),
    Q(SENS("lo que está en juego"), "ce qui est en jeu", "ce qui est en train de jouer", "le jeu en cours", "ce qui est juste"),
    Q(SENS("a mi juicio"), "à mon avis", "à mon procès", "à mon jugement dernier", "à ma juste valeur"),
    Q(SENS("dicho de otro modo"), "autrement dit", "dit d'une autre mode", "comme on dit", "dit autrement par un autre"),
    Q(SENS("en definitiva"), "en définitive", "définitivement non", "en défi", "par définition uniquement"),
])

# ============================================================ TRADUCTION ET GRAMMAIRE
lot("tra", "Traduire « on » : *se* impersonnel, 3e personne du pluriel, *uno*, *la gente*, *nosotros* selon le contexte. « On m'a dit » = *me dijeron / me han dicho*.", [
    Q(BT("On m'a dit que tu partais."), "*Me dijeron que te ibas.*", "*Se me dijo que te vas de.*", "*On me dijo que te ibas.*", "*Me dijo que te irías ayer.*"),
    Q(BT("On ne peut pas tout savoir."), "*Uno no puede saberlo todo.*", "*On no puede saber todo.*", "*No se pueden saber todo de.*", "*No puedo saberlo todo uno.*"),
    Q(BT("En Espagne, on mange tard."), "*En España se come tarde.*", "*En España on come tarde.*", "*En España se comen tarde.*", "*En España comes tarde.*"),
    Q(BT("On construit un hôpital."), "*Se construye un hospital.*", "*Se construyen un hospital.*", "*On construye un hospital.*", "*Construye un hospital uno.*"),
    Q(BT("On vend des voitures."), "*Se venden coches.*", "*Se vende coches.*", "*On venden coches.*", "*Venden se coches.*"),
    Q(BT("On frappe à la porte."), "*Llaman a la puerta.*", "*Se llama a la puerta.*", "*On llama a la puerta.*", "*Uno llama la puerta.*"),
    Q(BT("Les gens disent que…"), "*La gente dice que…*", "*La gente dicen que…*", "*Las gentes dice que…*", "*Gentes dicen de que…*"),
    Q(BT("On y va ?"), "*¿Vamos?*", "*¿Se va?*", "*¿On va?*", "*¿Uno va?*"),
])
lot("tra", "Traduire « devenir » : *ponerse* (passager), *volverse* (profond), *hacerse* (effort, choix), *llegar a ser* (aboutissement), *convertirse en* (+ nom, transformation).", [
    Q(BT("La ville est devenue un symbole."), "*La ciudad se convirtió en un símbolo.*", "*La ciudad se puso un símbolo.*", "*La ciudad devino símbolo de.*", "*La ciudad se hizo en un símbolo.*"),
    Q(BT("Il est devenu pâle."), "*Se puso pálido.*", "*Se hizo pálido.*", "*Llegó a ser pálido.*", "*Se convirtió pálido.*"),
    Q(BT("Elle est devenue avocate."), "*Se hizo abogada.*", "*Se puso abogada.*", "*Se volvió en abogada.*", "*Devino abogada de.*"),
    Q(BT("Il est devenu méfiant."), "*Se volvió desconfiado.*", "*Se puso en desconfiado.*", "*Se hizo desconfiado por estudios.*", "*Llegó desconfiado.*"),
    Q(BT("Il est devenu ministre."), "*Llegó a ser ministro.*", "*Se puso ministro.*", "*Se volvió ministro.*", "*Se convirtió ministro.*"),
    Q(BT("L'eau est devenue de la glace."), "*El agua se convirtió en hielo.*", "*El agua se puso hielo.*", "*El agua se hizo en hielo.*", "*El agua llegó hielo.*"),
    Q(BT("Je deviens fou !"), "*¡Me vuelvo loco!*", "*¡Me pongo loco para siempre!*", "*¡Me hago loco!*", "*¡Llego a ser loco!*"),
    Q(BT("Ils sont devenus amis."), "*Se hicieron amigos.*", "*Se pusieron amigos.*", "*Se volvieron en amigos.*", "*Llegaron amigos.*"),
])
lot("tra", "Pièges : *hace* (il y a + durée passée), *dentro de* (dans + durée future), *desde hace* (depuis + durée), *llevar* + durée, *volver a* (re-), *acabar de* (venir de).", [
    Q(BT("Il a recommencé à travailler."), "*Ha vuelto a trabajar.*", "*Ha recomenzado trabajar.*", "*Ha acabado de trabajar.*", "*Vuelve trabajando.*"),
    Q(BT("Je viens de le voir."), "*Acabo de verlo.*", "*Vengo de verlo.*", "*Lo vengo a ver.*", "*Acabo verlo.*"),
    Q(BT("Cela fait un an que j'habite ici."), "*Llevo un año viviendo aquí.*", "*Hago un año que vivo aquí.*", "*Hay un año que vivo aquí.*", "*Llevo un año vivir aquí.*"),
    Q(BT("Elle est partie il y a deux heures."), "*Se fue hace dos horas.*", "*Se fue hay dos horas.*", "*Se fue desde dos horas.*", "*Se fue dentro de dos horas.*"),
    Q(BT("Nous reviendrons dans une semaine."), "*Volveremos dentro de una semana.*", "*Volveremos en una semana pasada.*", "*Volveremos hace una semana.*", "*Volvemos desde una semana.*"),
    Q(BT("Il pleut depuis hier."), "*Llueve desde ayer.*", "*Llueve hace ayer.*", "*Llueve desde hace ayer.*", "*Llovía dentro de ayer.*"),
    Q(BT("Il continue à pleuvoir."), "*Sigue lloviendo.*", "*Sigue a llover.*", "*Continúa de llover.*", "*Vuelve lloviendo.*"),
    Q(BT("Je relis ta lettre."), "*Vuelvo a leer tu carta.*", "*Releo de tu carta.*", "*Acabo de leer tu carta.*", "*Vuelvo leyendo tu carta.*"),
])
lot("tra", "Traduire « dont » : *cuyo/a/os/as* (possession, accord avec ce qui suit), *del que / de la que / de los que* (de + relatif), *de quien* (personne).", [
    Q(BT("l'auteur dont je lis les livres"), "*el autor cuyos libros leo*", "*el autor del que leo sus libros*", "*el autor cuyo libros leo*", "*el autor dont leo los libros*"),
    Q(BT("le film dont je t'ai parlé"), "*la película de la que te hablé*", "*la película cuya te hablé*", "*la película que te hablé de*", "*la película cuyo te hablé*"),
    Q(BT("la femme dont le fils est médecin"), "*la mujer cuyo hijo es médico*", "*la mujer cuya hijo es médico*", "*la mujer de la que el hijo es médico*", "*la mujer que su hijo es médico*"),
    Q(BT("l'ami dont je me souviens"), "*el amigo del que me acuerdo*", "*el amigo cuyo me acuerdo*", "*el amigo que me acuerdo*", "*el amigo dont me acuerdo*"),
    Q(BT("la ville dont les rues sont étroites"), "*la ciudad cuyas calles son estrechas*", "*la ciudad cuyos calles son estrechas*", "*la ciudad que sus calles son estrechas*", "*la ciudad de la que calles son estrechas*"),
    Q(BT("les problèmes dont nous parlons"), "*los problemas de los que hablamos*", "*los problemas cuyos hablamos*", "*los problemas que hablamos*", "*los problemas de que los hablamos*"),
    Q(BT("ce dont j'ai besoin"), "*lo que necesito*", "*de lo que necesito*", "*cuyo necesito*", "*el que necesito de*"),
    Q(BT("l'homme dont la voiture est rouge"), "*el hombre cuyo coche es rojo*", "*el hombre cuya coche es rojo*", "*el hombre que su coche es rojo*", "*el hombre del que coche es rojo*"),
])
lot("tra", "Traduire au passé, la concordance des temps : verbe principal au passé → subjonctif imparfait (*quería que vinieras*), conditionnel → subjonctif imparfait (*me gustaría que fueras*).", [
    Q(BT("Je voulais que tu viennes."), "*Quería que vinieras.*", "*Quería que vengas.*", "*Quería que vendrías.*", "*Quise que venías.*"),
    Q(BT("J'aimerais que tu sois là."), "*Me gustaría que estuvieras aquí.*", "*Me gustaría que estés aquí.*", "*Me gustaría que estarías aquí.*", "*Me gusta que estuvieras aquí.*"),
    Q(BT("Il était nécessaire qu'ils partent."), "*Era necesario que se fueran.*", "*Era necesario que se vayan.*", "*Es necesario que se fueran.*", "*Era necesario que se irían.*"),
    Q(BT("Elle m'a demandé de l'aider."), "*Me pidió que la ayudara.*", "*Me pidió que la ayude.*", "*Me preguntó de ayudarla.*", "*Me pidió ayudarla de.*"),
    Q(BT("Nous attendions qu'il pleuve."), "*Esperábamos que lloviera.*", "*Esperábamos que llueva.*", "*Esperábamos que llovería.*", "*Esperamos que llovía.*"),
    Q(BT("Je doutais qu'il dise la vérité."), "*Dudaba que dijera la verdad.*", "*Dudaba que diga la verdad.*", "*Dudaba que decía la verdad.*", "*Dudo que dijera la verdad ayer.*"),
    Q(BT("Il faudrait que nous parlions."), "*Haría falta que habláramos.*", "*Haría falta que hablemos.*", "*Hace falta que hablaríamos.*", "*Habría que hablamos.*"),
    Q(BT("Il est parti sans que je le voie."), "*Se fue sin que lo viera.*", "*Se fue sin que lo vea.*", "*Se fue sin que lo veía.*", "*Se fue sin verlo yo de.*"),
])
lot("tra", "Les tournures emphatiques : *lo* + adjectif (*lo importante* = ce qui est important), *lo* + adjectif + *que* (*lo difícil que es* = combien c'est difficile), *lo de* (l'affaire de).", [
    Q(BT("Le plus important, c'est la santé."), "*Lo más importante es la salud.*", "*El más importante es la salud.*", "*La más importante es la salud de.*", "*Lo importante más es salud.*"),
    Q(BT("Tu ne sais pas combien c'est difficile."), "*No sabes lo difícil que es.*", "*No sabes cuánto difícil es.*", "*No sabes el difícil que es.*", "*No sabes lo que difícil es.*"),
    Q(BT("ce qui est bien, c'est que…"), "*lo bueno es que…*", "*el bueno es que…*", "*lo bien es que de…*", "*que bueno es lo que…*"),
    Q(BT("l'histoire d'hier (ce qui s'est passé)"), "*lo de ayer*", "*el de ayer*", "*la de ayer historia*", "*lo que ayer de*"),
    Q(BT("Le pire, c'est d'attendre."), "*Lo peor es esperar.*", "*El peor es esperar.*", "*Lo más peor es esperar.*", "*La peor es esperar de.*"),
    Q(BT("Tu verras comme c'est beau."), "*Verás lo bonito que es.*", "*Verás cómo bonito es.*", "*Verás el bonito que es.*", "*Verás lo que bonito es.*"),
    Q(BT("ce qui est curieux"), "*lo curioso*", "*el curioso*", "*lo que curioso*", "*la curiosa cosa de*"),
    Q(BT("Le mieux serait de partir."), "*Lo mejor sería irse.*", "*El mejor sería irse.*", "*Lo mejor será irse ayer.*", "*Lo más bien sería irse.*"),
])
lot("tra", "Ne pas traduire mot à mot : « avoir lieu » = *tener lugar*, « faire attention » = *tener cuidado*, « avoir raison » = *tener razón*, « faire peur » = *dar miedo*, « faire semblant » = *fingir*.", [
    Q(BT("La réunion a eu lieu hier."), "*La reunión tuvo lugar ayer.*", "*La reunión hubo lugar ayer.*", "*La reunión tuvo sitio ayer.*", "*La reunión hizo lugar ayer.*"),
    Q(BT("Fais attention !"), "*¡Ten cuidado!*", "*¡Haz atención!*", "*¡Pon cuidado!*", "*¡Haz cuidado!*"),
    Q(BT("Tu as raison."), "*Tienes razón.*", "*Eres razón.*", "*Tienes la razón de.*", "*Haces razón.*"),
    Q(BT("Les orages me font peur."), "*Las tormentas me dan miedo.*", "*Las tormentas me hacen miedo.*", "*Las tormentas me tienen miedo.*", "*Tengo miedo a las tormentas de.*"),
    Q(BT("Il fait semblant de dormir."), "*Finge dormir.*", "*Hace semblante de dormir.*", "*Hace como dormir de.*", "*Parece de dormir.*"),
    Q(BT("Ça vaut la peine."), "*Vale la pena.*", "*Vale la peine.*", "*Hace la pena.*", "*Tiene la pena.*"),
    Q(BT("Il fait nuit."), "*Es de noche.*", "*Hace noche.*", "*Hay noche.*", "*Está noche.*"),
    Q(BT("J'ai envie de dormir."), "*Tengo ganas de dormir.*", "*Tengo envidia de dormir.*", "*Tengo gana dormir.*", "*Me envidia dormir.*"),
])
lot("tra", "Le gérondif et la simultanéité : *al* + infinitif (en, au moment où : *al llegar* = en arrivant), gérondif = manière (*aprendo leyendo*), *mientras* + indicatif.", [
    Q(BT("En arrivant, j'ai vu le problème."), "*Al llegar, vi el problema.*", "*En llegando, vi el problema.*", "*A llegar, vi el problema.*", "*Llegado, vi el problema de.*"),
    Q(BT("On apprend en lisant."), "*Se aprende leyendo.*", "*Se aprende en leyendo.*", "*Se aprende al leído.*", "*Se aprende a leyendo.*"),
    Q(BT("En sortant, ferme la porte."), "*Al salir, cierra la puerta.*", "*En saliendo, cierra la puerta.*", "*Saliendo de, cierra la puerta.*", "*Al saliendo, cierra la puerta.*"),
    Q(BT("Il est arrivé en courant."), "*Llegó corriendo.*", "*Llegó en corriendo.*", "*Llegó al correr de.*", "*Llegó a correr.*"),
    Q(BT("Pendant que tu dors, je travaille."), "*Mientras duermes, trabajo.*", "*Mientras que duermas, trabajo.*", "*Durante duermes, trabajo.*", "*Mientras dormiendo, trabajo.*"),
    Q(BT("En voyant cela, elle a pleuré."), "*Al ver eso, lloró.*", "*En viendo eso, lloró.*", "*Viéndolo eso de, lloró.*", "*Al viendo eso, lloró.*"),
    Q(BT("Elle parle en souriant."), "*Habla sonriendo.*", "*Habla en sonriendo.*", "*Habla al sonreír de.*", "*Habla sonrisa.*"),
    Q(BT("En travaillant, tu réussiras."), "*Trabajando, aprobarás.*", "*En trabajando, aprobarás.*", "*Al trabajado, aprobarás.*", "*Trabajar, aprobarás.*"),
])

# ============================================================ ANALYSER UN DOCUMENT
lot("ana", "Présenter un document : *se trata de* (il s'agit de), *un fragmento / extracto* (un extrait), *publicado en* (publié dans), *el autor pretende* (l'auteur cherche à), *el tema principal*.", [
    Q(SENS("Se trata de un fragmento de una novela."), "Il s'agit d'un extrait de roman.", "Il traite un fragment de nouvelle.", "C'est un roman fragmenté.", "On traite d'une nouvelle."),
    Q(SENS("el tema principal"), "le thème principal", "le temps principal", "le principal témoin", "la tête principale"),
    Q(SENS("El autor pretende denunciar…"), "L'auteur cherche à dénoncer…", "L'auteur prétend dénoncer… (faussement)", "L'auteur dénonce prétendument…", "L'auteur a peur de dénoncer…"),
    Q(SENS("una viñeta humorística"), "un dessin humoristique", "une vigne drôle", "une vignette de voiture", "un humoriste"),
    Q(SENS("un artículo de prensa"), "un article de presse", "un article de pressing", "un objet pressé", "un artiste de presse"),
    Q(SENS("publicado en 2015"), "publié en 2015", "public en 2015", "publicité de 2015", "publication prévue en 2015"),
    Q(SENS("el cartel"), "l'affiche", "le cartel de drogue uniquement", "la carte", "le cartable"),
    Q(SENS("la portada de una revista"), "la couverture d'un magazine", "la portée d'une revue", "la porte d'une revue", "le portrait d'une revue"),
])
lot("ana", "Analyser : *el autor subraya / destaca* (souligne), *pone de relieve* (met en relief), *critica*, *denuncia*, *ironiza sobre*, *hace hincapié en* (insiste sur).", [
    Q(SENS("hace hincapié en"), "insiste sur", "fait un pied de nez à", "fait un saut sur", "s'appuie sur un pied"),
    Q(SENS("pone de relieve"), "met en relief", "pose en relais", "met en relève", "dépose en relief"),
    Q(SENS("subraya"), "souligne", "sous-estime", "suggère", "supprime"),
    Q(SENS("ironiza sobre"), "ironise sur", "irrite sur", "repasse sur", "insiste sur"),
    Q(SENS("refleja"), "reflète", "réfléchit (pense)", "refroidit", "reflue"),
    Q(SENS("plantea una pregunta"), "pose une question", "plante une question", "répond à une question", "plaint une question"),
    Q(SENS("pone en tela de juicio"), "remet en question", "met sur la toile du juge", "juge la toile", "met en jugement une étoffe"),
    Q(SENS("cabe preguntarse"), "on peut se demander", "il faut demander pardon", "la question tient", "on se demande dans la tête"),
])
lot("ana", "Le point de vue et le ton : *irónico*, *humorístico*, *dramático*, *nostálgico*, *crítico*, *pesimista / optimista*, *conmovedor* (émouvant).", [
    Q(QE("conmovedor"), "émouvant", "commode", "mouvementé", "conventionnel"),
    Q(QE("un tono nostálgico"), "un ton nostalgique", "un ton nasal", "un ton nouveau", "un ton noble"),
    Q(QE("un tono burlón"), "un ton moqueur", "un ton brûlant", "un ton bureaucratique", "un ton bourru"),
    Q(QE("desgarrador"), "déchirant", "désagréable", "garde-fou", "décoiffant"),
    Q(QE("esperanzador"), "porteur d'espoir", "désespérant", "espacé", "spatial"),
    Q(QE("inquietante"), "inquiétant", "inquiet", "indiscret", "intéressant"),
    Q(QE("sarcástico"), "sarcastique", "sacré", "sarcophage", "sanglant"),
    Q(QE("objetivo"), "objectif", "objet", "obligé", "obstiné"),
])
lot("ana", "Structurer : *en primer lugar*, *a continuación* (ensuite), *luego*, *por último* (enfin), *para concluir*, *en resumen*. Comparer : *mientras que* (alors que), *al igual que* (de même que).", [
    Q(SENS("a continuación"), "ensuite", "en continu", "à la suite d'un accident", "continuellement"),
    Q(SENS("por último"), "enfin", "par l'ultime erreur", "pour le dernier", "à la fin du film"),
    Q(SENS("mientras que"), "alors que (opposition)", "pendant que je mens", "jusqu'à ce que", "tant que"),
    Q(SENS("al igual que"), "de même que", "à l'égal de", "égal à", "à l'église"),
    Q(SENS("para concluir"), "pour conclure", "pour conclave", "pour inclure", "pour exclure"),
    Q(SENS("en otras palabras"), "en d'autres termes", "dans d'autres paroles de chanson", "par d'autres mots-clés", "en autre parole"),
    Q(SENS("dicho esto"), "cela dit", "c'est dit", "dicton", "ce qui est dit est fait"),
    Q(SENS("a modo de ejemplo"), "à titre d'exemple", "à la mode exemplaire", "par mode d'emploi", "comme modèle"),
])
lot("ana", "Décrire une image (bac) : *en primer plano*, *en segundo plano*, *al fondo*, *en la parte superior / inferior*, *a la izquierda / derecha*, *destaca* (ressort).", [
    Q(SENS("en segundo plano"), "au second plan", "en deuxième place", "dans un second temps", "au deuxième étage"),
    Q(SENS("en la parte superior"), "dans la partie supérieure", "dans la meilleure partie", "au supermarché", "en haut de gamme"),
    Q(SENS("en la parte inferior"), "dans la partie inférieure", "dans la partie intérieure", "en enfer", "dans la partie pire"),
    Q(SENS("destaca"), "ressort, se détache", "détache", "détecte", "déteste"),
    Q(SENS("llama la atención"), "attire l'attention", "appelle à l'attention de la police", "fait attention", "appelle quelqu'un"),
    Q(SENS("el título"), "le titre", "le titulaire", "le tutoiement", "le titre de transport"),
    Q(SENS("los colores apagados"), "les couleurs ternes", "les couleurs apaisées", "les couleurs vives", "les couleurs éteintes au feu"),
    Q(SENS("la leyenda"), "la légende", "la lecture", "la légende urbaine uniquement", "la loi"),
])
lot("ana", "Les verbes d'opinion à varier : *opinar*, *considerar*, *estimar*, *sostener* (soutenir une idée), *afirmar*, *dudar de* (douter), *rechazar* (rejeter).", [
    Q(QE("sostener que"), "soutenir que", "soustraire que", "sortir que", "se taire"),
    Q(QE("dudar de"), "douter de", "durer de", "dédaigner", "duper"),
    Q(QE("rechazar"), "rejeter", "rechercher", "réchauffer", "recharger"),
    Q(QE("estimar que"), "estimer que", "aimer que", "s'étirer", "étouffer"),
    Q(QE("matizar"), "nuancer", "mater", "matraquer", "maquiller"),
    Q(QE("compartir una opinión"), "partager un avis", "comparer une opinion", "compartimenter", "comprendre une opinion"),
    Q(QE("defender una postura"), "défendre une position", "défendre une posture de yoga", "défendre une poste", "déposer une plainte"),
    Q(QE("cuestionar"), "remettre en question", "questionner un suspect uniquement", "quémander", "cuisiner"),
])
lot("ana", "Les notions du programme (axes) : *Identidades e intercambios*, *Espacio privado y espacio público*, *Arte y poder*, *Ciudadanía y mundos virtuales*, *Ficciones y realidades*, *Innovaciones científicas*, *Diversidad e inclusión*, *Territorio y memoria*.", [
    Q("Un texte sur les *desaparecidos* argentins illustre surtout l'axe :", "*Territorio y memoria*", "*Innovaciones científicas*", "*Mundos virtuales*", "*Espacio privado*"),
    Q("Un article sur l'intelligence artificielle illustre surtout l'axe :", "*Innovaciones científicas y responsabilidad*", "*Arte y poder*", "*Territorio y memoria*", "*Ficciones y realidades*"),
    Q("*Guernica* de Picasso illustre bien l'axe :", "*Arte y poder*", "*Mundos virtuales*", "*Espacio privado*", "*Innovaciones científicas*"),
    Q("Un extrait de *Cien años de soledad* illustre surtout l'axe :", "*Ficciones y realidades*", "*Ciudadanía*", "*Innovaciones*", "*Espacio público*"),
    Q("Un document sur les *bulos* sur les réseaux sociaux illustre l'axe :", "*Ciudadanía y mundos virtuales*", "*Arte y poder*", "*Territorio y memoria*", "*Ficciones y realidades*"),
    Q("Un texte sur l'intégration des personnes handicapées illustre l'axe :", "*Diversidad e inclusión*", "*Arte y poder*", "*Innovaciones científicas*", "*Territorio y memoria*"),
    Q("Un témoignage d'un migrant à Ceuta illustre l'axe :", "*Identidades e intercambios*", "*Arte y poder*", "*Mundos virtuales*", "*Innovaciones científicas*"),
    Q("Un document sur le *techo de cristal* illustre l'axe :", "*Espacio privado y espacio público*", "*Ficciones y realidades*", "*Arte y poder*", "*Territorio y memoria*"),
])
lot("ana", "Exprimer la nuance : *es posible que* + subjonctif, *puede que* + subjonctif (il se peut que), *quizás / tal vez* + subjonctif (doute) ou indicatif (presque sûr), *a lo mejor* + indicatif.", [
    Q(CP("Puede que el autor … razón. (tener)"), "*tenga*", "*tiene*", "*tendrá*", "*tener*"),
    Q(CP("A lo mejor … mañana. (llover)"), "*llueve*", "*llueva*", "*lloviera*", "*llover*"),
    Q(CP("Es posible que la situación … (cambiar)"), "*cambie*", "*cambia*", "*cambiará*", "*cambiar*"),
    Q(CP("Tal vez el periodista … exagerando. (estar)"), "*esté*", "*estar*", "*estuviera ayer*", "*estaré*"),
    Q(CP("Es probable que los jóvenes … más. (participar)"), "*participen*", "*participan*", "*participarán*", "*participar*"),
    Q(CP("No es seguro que … verdad. (ser)"), "*sea*", "*es*", "*será*", "*fue*"),
    Q(CP("Es cierto que … problemas. (haber)"), "*hay*", "*haya*", "*hubiera*", "*haber*"),
    Q(CP("Dudo que la ley … algo. (cambiar)"), "*cambie*", "*cambia*", "*cambiará*", "*cambió*"),
])


# ============================================================ BUILD
THEMES = {"fic": ("Fictions et réalités", "C0392B"), "sci": ("Innovations scientifiques et responsabilité", "1F6FA8"),
          "ter": ("Territoire et mémoire", "2E7D6B"), "cit": ("Citoyenneté et mondes virtuels", "6A4C93"),
          "tra": ("Traduction et grammaire", "C77F0A"), "ana": ("Analyser un document", "8A5A2B")}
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
open(f"{OUT}/espagnolT.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'espagnol', "questions ; fallback:", FALLBACK)
