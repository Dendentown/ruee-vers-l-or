"""Banque Espagnol 3ème (LV2, programme du cycle 4, niveau A2) :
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

# Banque Espagnol 3ème (LV2, cycle 4, niveau A2) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
TR = lambda fr: f"Comment dit-on « {fr} » en espagnol ?"
SENS = lambda es: f"Que signifie « *{es}* » ?"
QE = lambda es: f"Que veut dire « *{es}* » ?"
BT = lambda fr: f"Quelle est la bonne traduction de « {fr} » ?"
CP = lambda es: f"Quel mot complète la phrase « *{es}* » ?"
IND = lambda v, s: f"Conjugue *{v}* au passé simple (*pretérito indefinido*) avec « *{s}* »."

# ============================================================ RACONTER AU PASSÉ
lot("pas", "Prétérit des verbes en *-ar* : *-é, -aste, -ó, -amos, -asteis, -aron* (*hablé, hablaste, habló…*). L'accent final change le sens : *hablo* (je parle) / *habló* (il parla).", [
    Q(IND("hablar", "yo"), "*hablé*", "*hablo*", "*habló*", "*hablaba*"),
    Q(IND("trabajar", "tú"), "*trabajaste*", "*trabajastes*", "*trabajas*", "*trabajó*"),
    Q(IND("viajar", "ella"), "*viajó*", "*viaja*", "*viajé*", "*viajaba*"),
    Q(IND("visitar", "nosotros"), "*visitamos*", "*visitemos*", "*visitaron*", "*visitábamos*"),
    Q(IND("cantar", "vosotros"), "*cantasteis*", "*cantáis*", "*cantaron*", "*cantastes*"),
    Q(IND("bailar", "ellos"), "*bailaron*", "*bailan*", "*bailasteis*", "*bailó*"),
    Q(IND("llegar", "yo"), "*llegué*", "*llegé*", "*llegó*", "*llego*"),
    Q(IND("empezar", "yo"), "*empecé*", "*empezé*", "*empezó*", "*empiezo*"),
])
lot("pas", "Prétérit des verbes en *-er/-ir* : *-í, -iste, -ió, -imos, -isteis, -ieron* (*comí, comiste, comió…*).", [
    Q(IND("comer", "yo"), "*comí*", "*comé*", "*comió*", "*como*"),
    Q(IND("vivir", "tú"), "*viviste*", "*vivistes*", "*vives*", "*vivió*"),
    Q(IND("beber", "él"), "*bebió*", "*bebe*", "*bebí*", "*bebó*"),
    Q(IND("salir", "nosotros"), "*salimos*", "*salemos*", "*salieron*", "*salgamos*"),
    Q(IND("escribir", "vosotros"), "*escribisteis*", "*escribís*", "*escribieron*", "*escribistes*"),
    Q(IND("aprender", "ellos"), "*aprendieron*", "*aprenden*", "*aprendisteis*", "*aprendió*"),
    Q(IND("leer", "ella"), "*leyó*", "*leió*", "*lee*", "*leí*"),
    Q(IND("abrir", "yo"), "*abrí*", "*abré*", "*abrió*", "*abro*"),
])
lot("pas", "Prétérits irréguliers fréquents : *ser/ir* → *fui, fuiste, fue…* ; *hacer* → *hice, hizo* ; *tener* → *tuve* ; *estar* → *estuve* ; *poder* → *pude*.", [
    Q(IND("ir", "yo"), "*fui*", "*iba*", "*fue*", "*voy*"),
    Q(IND("hacer", "él"), "*hizo*", "*hació*", "*hice*", "*hacía*"),
    Q(IND("tener", "yo"), "*tuve*", "*tení*", "*tuvo*", "*tenía*"),
    Q(IND("estar", "nosotros"), "*estuvimos*", "*estamos*", "*estábamos*", "*estimos*"),
    Q(IND("ser", "ella"), "*fue*", "*fui*", "*era*", "*sió*"),
    Q(IND("poder", "tú"), "*pudiste*", "*podiste*", "*pudo*", "*podías*"),
    Q(IND("decir", "ellos"), "*dijeron*", "*dijieron*", "*decieron*", "*dicen*"),
    Q(IND("venir", "yo"), "*vine*", "*vení*", "*vino*", "*venía*"),
])
IMP = lambda v, s: f"Conjugue *{v}* à l'imparfait avec « *{s}* »."
lot("pas", "Imparfait : *-aba, -abas, -aba, -ábamos, -abais, -aban* (verbes en *-ar*) ; *-ía, -ías, -ía…* (*-er/-ir*). Irréguliers : *ser* (*era*), *ir* (*iba*), *ver* (*veía*).", [
    Q(IMP("jugar", "yo"), "*jugaba*", "*jugué*", "*juegaba*", "*jugía*"),
    Q(IMP("vivir", "nosotros"), "*vivíamos*", "*vivimos*", "*vivábamos*", "*vivíais*"),
    Q(IMP("ser", "ella"), "*era*", "*fue*", "*seía*", "*es*"),
    Q(IMP("ir", "tú"), "*ibas*", "*fuiste*", "*vas*", "*iría*"),
    Q(IMP("tener", "ellos"), "*tenían*", "*tuvieron*", "*tenieron*", "*tienen*"),
    Q(IMP("estudiar", "vosotros"), "*estudiabais*", "*estudiasteis*", "*estudiábais*", "*estudiáis*"),
    Q(IMP("ver", "yo"), "*veía*", "*vi*", "*veo*", "*vía*"),
    Q(IMP("comer", "él"), "*comía*", "*comió*", "*comaba*", "*come*"),
])
PI = lambda es: f"Prétérit ou imparfait ? Complète : « *{es}* »"
lot("pas", "Le prétérit raconte une action terminée et datée (*ayer, en 2010, un día*) ; l'imparfait décrit le décor ou l'habitude (*antes, cuando era niño, siempre*).", [
    Q(PI("Ayer … al cine. (ir, yo)"), "*fui*", "*iba*", "*voy*", "*he ido*"),
    Q(PI("Cuando era niño, … en el campo. (vivir, yo)"), "*vivía*", "*viví*", "*vivo*", "*viviré*"),
    Q(PI("En 1492 Colón … a América. (llegar)"), "*llegó*", "*llegaba*", "*llega*", "*llegará*"),
    Q(PI("Antes mi abuela … mucho. (cocinar)"), "*cocinaba*", "*cocinó*", "*cocina*", "*cocinará*"),
    Q(PI("El sábado pasado … un partido. (ganar, nosotros)"), "*ganamos*", "*ganábamos*", "*ganaremos*", "*ganemos*"),
    Q(PI("De pequeño, siempre … el autobús. (tomar, yo)"), "*tomaba*", "*tomé*", "*tomo*", "*tomaré*"),
    Q(PI("Un día, mi padre … un perro. (comprar)"), "*compró*", "*compraba*", "*compra*", "*comprará*"),
    Q(PI("Hacía sol y los niños … en el parque. (jugar)"), "*jugaban*", "*jugaron*", "*juegan*", "*jugarán*"),
])
lot("pas", "Marqueurs du passé : *ayer* (hier), *anoche* (hier soir), *anteayer* (avant-hier), *la semana pasada*, *hace dos años* (il y a deux ans), *antes* (avant).", [
    Q(SENS("ayer"), "hier", "aujourd'hui", "demain", "avant-hier"),
    Q(SENS("anoche"), "hier soir", "cette nuit à venir", "l'an dernier", "tôt le matin"),
    Q(SENS("anteayer"), "avant-hier", "après-demain", "hier", "la veille de Noël"),
    Q(SENS("la semana pasada"), "la semaine dernière", "la semaine prochaine", "toute la semaine", "en fin de semaine"),
    Q(SENS("hace dos años"), "il y a deux ans", "dans deux ans", "pendant deux ans", "depuis deux ans"),
    Q(SENS("el año pasado"), "l'an dernier", "l'an prochain", "le nouvel an", "chaque année"),
    Q(SENS("de pequeño"), "quand j'étais petit", "un peu", "petit à petit", "de petite taille"),
    Q(SENS("aquel día"), "ce jour-là", "aujourd'hui", "chaque jour", "le jour même"),
])
lot("pas", "Pour raconter : *primero* (d'abord), *luego / después* (ensuite), *al final* (à la fin), *de repente* (soudain), *mientras* (pendant que).", [
    Q(SENS("de repente"), "soudain", "de nouveau", "lentement", "en retard"),
    Q(SENS("al final"), "à la fin", "au début", "finalement pas", "en fin de compte non"),
    Q(SENS("después"), "ensuite", "avant", "pendant", "derrière"),
    Q(SENS("mientras"), "pendant que", "tandis qu'on ment", "jusqu'à ce que", "dès que"),
    Q(SENS("al principio"), "au début", "en principe", "au premier étage", "à la fin"),
    Q(SENS("de nuevo"), "de nouveau", "tout nouveau", "à neuf", "jamais"),
    Q(SENS("por fin"), "enfin", "pour finir la phrase", "par la fin", "afin de"),
    Q(SENS("en cuanto llegué"), "dès que je suis arrivé", "combien je suis arrivé", "quand j'arriverai", "en arrivant demain"),
])
lot("pas", "Lis la phrase en entier : le temps du verbe (prétérit, imparfait, passé composé) et les marqueurs de temps te guident.", [
    Q(SENS("Ayer fuimos a la playa."), "Hier, nous sommes allés à la plage.", "Hier, nous étions à la plage.", "Demain, nous irons à la plage.", "Hier, ils sont allés à la plage."),
    Q(SENS("Cuando era pequeño, tenía un gato."), "Quand j'étais petit, j'avais un chat.", "Quand je serai grand, j'aurai un chat.", "Quand il était petit, il a eu un chat.", "J'étais petit comme un chat."),
    Q(SENS("El verano pasado viajé a Perú."), "L'été dernier, j'ai voyagé au Pérou.", "L'été prochain, je voyagerai au Pérou.", "Chaque été, je voyage au Pérou.", "L'été dernier, il a voyagé au Pérou."),
    Q(SENS("Mis abuelos vivían en un pueblo."), "Mes grands-parents vivaient dans un village.", "Mes grands-parents ont vécu dans un peuple.", "Mes grands-parents vivent dans un village.", "Mes cousins vivaient dans un village."),
    Q(SENS("¿Qué hiciste el fin de semana?"), "Qu'as-tu fait ce week-end ?", "Que feras-tu ce week-end ?", "Que fais-tu le week-end ?", "Qu'a-t-il fait ce week-end ?"),
    Q(SENS("No pude venir porque estaba enfermo."), "Je n'ai pas pu venir parce que j'étais malade.", "Je ne pourrai pas venir car je suis malade.", "Il ne peut pas venir parce qu'il est malade.", "Je ne voulais pas venir car j'étais fatigué."),
    Q(SENS("Nací en 2012."), "Je suis né en 2012.", "J'ai nagé en 2012.", "Il est né en 2012.", "Je suis arrivé en 2012."),
    Q(SENS("Hace tres años que estudio español."), "J'étudie l'espagnol depuis trois ans.", "J'ai étudié l'espagnol il y a trois ans.", "J'étudierai l'espagnol dans trois ans.", "J'ai fait de l'espagnol pendant trois ans."),
])

# ============================================================ PROJETS ET AVENIR
FU = lambda v, s: f"Conjugue *{v}* au futur avec « *{s}* »."
lot("fut", "Futur : infinitif + *-é, -ás, -á, -emos, -éis, -án* (*hablaré, comerás, vivirá…*).", [
    Q(FU("hablar", "yo"), "*hablaré*", "*hablaría*", "*hablé*", "*hablará*"),
    Q(FU("comer", "tú"), "*comerás*", "*comerías*", "*comes*", "*comeras*"),
    Q(FU("vivir", "ella"), "*vivirá*", "*viviría*", "*vivió*", "*vivira*"),
    Q(FU("viajar", "nosotros"), "*viajaremos*", "*viajaríamos*", "*viajamos*", "*viajarán*"),
    Q(FU("estudiar", "vosotros"), "*estudiaréis*", "*estudiaríais*", "*estudiáis*", "*estudiaremos*"),
    Q(FU("trabajar", "ellos"), "*trabajarán*", "*trabajarían*", "*trabajaron*", "*trabajaran*"),
    Q(FU("ser", "yo"), "*seré*", "*sería*", "*fui*", "*será*"),
    Q(FU("ir", "nosotros"), "*iremos*", "*iríamos*", "*vamos*", "*fuimos*"),
])
lot("fut", "Futurs irréguliers : *tener* → *tendré*, *hacer* → *haré*, *poder* → *podré*, *salir* → *saldré*, *decir* → *diré*, *venir* → *vendré*, *poner* → *pondré*, *saber* → *sabré*.", [
    Q(FU("tener", "yo"), "*tendré*", "*teneré*", "*tenré*", "*tuve*"),
    Q(FU("hacer", "tú"), "*harás*", "*hacerás*", "*hacías*", "*harías*"),
    Q(FU("poder", "él"), "*podrá*", "*poderá*", "*pudo*", "*podría*"),
    Q(FU("salir", "nosotros"), "*saldremos*", "*saliremos*", "*salimos*", "*saldríamos*"),
    Q(FU("decir", "yo"), "*diré*", "*deciré*", "*dije*", "*diría*"),
    Q(FU("venir", "ellos"), "*vendrán*", "*venirán*", "*vinieron*", "*vendrían*"),
    Q(FU("poner", "ella"), "*pondrá*", "*ponerá*", "*puso*", "*pondría*"),
    Q(FU("saber", "vosotros"), "*sabréis*", "*saberéis*", "*supisteis*", "*sabríais*"),
])
CD = lambda v, s: f"Conjugue *{v}* au conditionnel avec « *{s}* »."
lot("fut", "Conditionnel : infinitif + *-ía, -ías, -ía, -íamos, -íais, -ían* (*me gustaría*, *podría*). Mêmes radicaux irréguliers qu'au futur (*tendría, haría*).", [
    Q(CD("gustar", "me"), "*me gustaría*", "*me gustará*", "*me gustaba*", "*me gustó*"),
    Q(CD("poder", "tú"), "*podrías*", "*poderías*", "*podrás*", "*podías*"),
    Q(CD("tener", "yo"), "*tendría*", "*tenería*", "*tenía*", "*tendré*"),
    Q(CD("vivir", "nosotros"), "*viviríamos*", "*vivíamos*", "*viviremos*", "*vivimos*"),
    Q(CD("hacer", "él"), "*haría*", "*hacería*", "*hacía*", "*hará*"),
    Q(CD("querer", "yo"), "*querría*", "*quereríá*", "*quería*", "*querré*"),
    Q(CD("ir", "ellos"), "*irían*", "*iban*", "*irán*", "*fueron*"),
    Q(CD("ser", "vosotros"), "*seríais*", "*erais*", "*seréis*", "*fuisteis*"),
])
lot("fut", "Les métiers : *el médico* (médecin), *el abogado* (avocat), *el bombero* (pompier), *el cocinero* (cuisinier), *el enfermero* (infirmier), *el profesor*.", [
    Q(QE("el bombero"), "le pompier", "le bombardier", "le boulanger", "le plombier"),
    Q(QE("el abogado"), "l'avocat (métier)", "l'avocat (fruit)", "l'abbé", "le juge"),
    Q(QE("la enfermera"), "l'infirmière", "la malade", "la gardienne de prison", "la pharmacienne"),
    Q(QE("el cocinero"), "le cuisinier", "le cochon", "le cocher", "le serveur"),
    Q(QE("el camarero"), "le serveur", "le cameraman", "le camarade", "le cuisinier"),
    Q(QE("el albañil"), "le maçon", "l'électricien", "le peintre", "le jardinier"),
    Q(QE("la periodista"), "la journaliste", "la vendeuse de journaux", "la photographe", "la présentatrice météo"),
    Q(QE("el ingeniero"), "l'ingénieur", "l'ingénu", "le mécanicien", "l'informaticien"),
])
lot("fut", "Parler de ses projets : *quiero ser* (je veux être), *me gustaría* (j'aimerais), *pienso* + infinitif (je compte), *cuando sea mayor* (quand je serai grand).", [
    Q(SENS("Cuando sea mayor, seré piloto."), "Quand je serai grand, je serai pilote.", "Quand j'étais petit, j'étais pilote.", "Je suis le pilote le plus âgé.", "Quand il sera grand, il sera pilote."),
    Q(SENS("Me gustaría trabajar en el extranjero."), "J'aimerais travailler à l'étranger.", "J'aime travailler avec des étrangers.", "J'ai travaillé à l'étranger.", "Je vais travailler dans un autre quartier."),
    Q(SENS("Pienso estudiar medicina."), "Je compte étudier la médecine.", "Je pense que la médecine est difficile.", "J'étudie la médecine.", "Je pense au médecin."),
    Q(SENS("Quiero ser profesora."), "Je veux être professeure.", "J'aime ma professeure.", "Je cherche une professeure.", "Je voulais être professeure."),
    Q(SENS("El año que viene iré al instituto."), "L'année prochaine, j'irai au lycée.", "L'année dernière, je suis allé au lycée.", "Cette année, je vais à l'institut.", "Chaque année, je vais au lycée."),
    Q(SENS("Mi sueño es viajar por todo el mundo."), "Mon rêve est de voyager dans le monde entier.", "Mon sommeil est de voyager dans le monde.", "J'ai sommeil après mes voyages.", "Mon rêve est de voir tout le monde."),
    Q(SENS("Dentro de diez años tendré una casa."), "Dans dix ans, j'aurai une maison.", "Il y a dix ans, j'avais une maison.", "Depuis dix ans, j'ai une maison.", "Dans la maison, il y a dix ans."),
    Q(SENS("No sé qué haré después."), "Je ne sais pas ce que je ferai après.", "Je ne sais pas ce que j'ai fait après.", "Je sais ce que je ferai après.", "Je ne sais pas quoi faire maintenant."),
])
lot("fut", "Situer dans l'avenir : *mañana* (demain), *pasado mañana* (après-demain), *la semana que viene* (la semaine prochaine), *dentro de* (dans), *algún día* (un jour).", [
    Q(SENS("pasado mañana"), "après-demain", "avant-hier", "demain matin", "le surlendemain d'hier"),
    Q(SENS("la semana que viene"), "la semaine prochaine", "la semaine dernière", "la semaine qui vient de passer", "toute la semaine"),
    Q(SENS("dentro de un mes"), "dans un mois", "il y a un mois", "depuis un mois", "pendant un mois"),
    Q(SENS("mañana por la mañana"), "demain matin", "ce matin", "chaque matin", "hier matin"),
    Q(SENS("algún día"), "un jour", "aucun jour", "chaque jour", "l'autre jour"),
    Q(SENS("en el futuro"), "à l'avenir", "dans le passé", "en ce moment", "au début"),
    Q(SENS("dentro de poco"), "bientôt", "il y a peu", "à l'intérieur", "peu à peu"),
    Q(SENS("el próximo verano"), "l'été prochain", "l'été dernier", "l'été le plus proche du mien", "cet été"),
])
lot("fut", "Repère le temps : futur (*-ré, -rás, -rá…*), conditionnel (*-ría, -rías…*), futur proche (*ir a* + infinitif).", [
    Q(BT("Demain, il pleuvra."), "*Mañana lloverá.*", "*Mañana llovería.*", "*Mañana llovió.*", "*Mañana llueva.*"),
    Q(BT("J'aimerais voyager au Chili."), "*Me gustaría viajar a Chile.*", "*Me gustará viajar a Chile.*", "*Me gusta viajar a Chile.*", "*Me gustaba viajar a Chile.*"),
    Q(BT("Nous allons partir à 8 h."), "*Vamos a salir a las ocho.*", "*Vamos salir a las ocho.*", "*Iremos a salir a las ocho.*", "*Salimos a las ocho y media.*"),
    Q(BT("Tu pourrais m'aider ?"), "*¿Podrías ayudarme?*", "*¿Podrás ayudarme?*", "*¿Puedes ayudarte?*", "*¿Podías ayudarme?*"),
    Q(BT("Ils seront contents."), "*Estarán contentos.*", "*Estarían contentos.*", "*Serán contentas.*", "*Estaban contentos.*"),
    Q(BT("Je ferai mes devoirs ce soir."), "*Haré los deberes esta noche.*", "*Haría los deberes esta noche.*", "*Hice los deberes esta noche.*", "*Haceré los deberes esta noche.*"),
    Q(BT("À ta place, je dormirais."), "*Yo que tú, dormiría.*", "*Yo que tú, dormiré.*", "*En tu sitio, duermo.*", "*Yo que tú, dormía.*"),
    Q(BT("Un jour, je serai médecin."), "*Algún día seré médico.*", "*Algún día sería médico.*", "*Un día fui médico.*", "*Algún día soy médico.*"),
])
lot("fut", "*Cuando* + subjonctif pour le futur (*cuando sea mayor*), *si* + présent → futur (*si llueve, me quedaré en casa*).", [
    Q(CP("Si … tiempo, iré a la playa. (tener, yo)"), "*tengo*", "*tendré*", "*tuviera*", "*tenga*"),
    Q(CP("Cuando … mayor, seré médico. (ser, yo)"), "*sea*", "*seré*", "*soy*", "*era*"),
    Q(CP("Si llueve, nos … en casa. (quedarse)"), "*quedaremos*", "*quedaríamos*", "*quedamos*", "*quedábamos*"),
    Q(CP("Si estudias, … el examen. (aprobar)"), "*aprobarás*", "*aprobarías*", "*apruebas*", "*aprobaste*"),
    Q(CP("Cuando … a casa, te llamaré. (llegar, yo)"), "*llegue*", "*llegaré*", "*llego*", "*llegué*"),
    Q(CP("Si … dinero, compraré un móvil. (ahorrar, yo)"), "*ahorro*", "*ahorraré*", "*ahorre*", "*ahorraría*"),
    Q(CP("Cuando … el verano, iremos a Chile. (llegar)"), "*llegue*", "*llegará*", "*llega*", "*llegó*"),
    Q(CP("Si no comes, … hambre. (tener)"), "*tendrás*", "*tendrías*", "*tienes*", "*tengas*"),
])

# ============================================================ MÉDIAS, TECHNOLOGIES ET RÉSEAUX
lot("med", "Le numérique : *el móvil* (téléphone portable), *el ordenador* (ordinateur), *la pantalla* (écran), *la contraseña* (mot de passe), *descargar* (télécharger).", [
    Q(QE("el móvil"), "le téléphone portable", "le meuble", "le mobile de la chambre", "la tablette"),
    Q(QE("el ordenador"), "l'ordinateur", "l'ordonnance", "le tableau de bord", "le rangement"),
    Q(QE("la pantalla"), "l'écran", "le pantalon", "la panthère", "le clavier"),
    Q(QE("la contraseña"), "le mot de passe", "le contrat", "la contrefaçon", "l'adresse mail"),
    Q(QE("descargar"), "télécharger", "décharger un camion", "effacer", "envoyer"),
    Q(QE("el ratón"), "la souris", "le rat d'égout", "le râteau", "le raton laveur"),
    Q(QE("el teclado"), "le clavier", "la tablette", "le téléphone fixe", "la touche"),
    Q(QE("subir una foto"), "publier une photo", "subir une photo", "supprimer une photo", "imprimer une photo"),
])
lot("med", "Les réseaux sociaux : *seguir* (suivre), *compartir* (partager), *el seguidor* (l'abonné), *el enlace* (le lien), *etiquetar* (identifier).", [
    Q(SENS("compartir un vídeo"), "partager une vidéo", "comparer une vidéo", "commenter une vidéo", "acheter une vidéo"),
    Q(SENS("Tengo muchos seguidores."), "J'ai beaucoup d'abonnés.", "J'ai beaucoup de suiveurs de mode.", "J'ai beaucoup de sécurité.", "Je suis beaucoup de comptes."),
    Q(SENS("Me han etiquetado en una foto."), "On m'a identifié sur une photo.", "On m'a étiqueté sur une boîte.", "On m'a pris en photo.", "On a supprimé ma photo."),
    Q(SENS("Te mando el enlace."), "Je t'envoie le lien.", "Je te demande le lien.", "Je t'envoie l'enfant.", "Je t'ordonne de lier."),
    Q(SENS("Me gusta tu publicación."), "J'aime ta publication.", "J'aime ta publicité.", "J'aime ta façon de parler.", "J'aime ta photo de profil."),
    Q(SENS("No tengo cobertura."), "Je n'ai pas de réseau.", "Je n'ai pas de couverture.", "Je n'ai plus de batterie.", "Je n'ai pas de forfait."),
    Q(SENS("Se me ha acabado la batería."), "Je n'ai plus de batterie.", "J'ai fini de jouer de la batterie.", "Ma batterie est neuve.", "J'ai acheté une batterie."),
    Q(SENS("Hay que proteger los datos personales."), "Il faut protéger les données personnelles.", "Il faut protéger les dates personnelles.", "Il faut donner ses données.", "Il faut partager ses données."),
])
lot("med", "Les médias : *el periódico* (journal), *la noticia* (la nouvelle), *el telediario* (journal télévisé), *la cadena* (chaîne), *el anuncio* (publicité).", [
    Q(QE("el periódico"), "le journal", "la période", "le magazine mensuel", "le périphérique"),
    Q(QE("la noticia"), "l'information (la nouvelle)", "la notice", "la note", "la nourriture"),
    Q(QE("el telediario"), "le journal télévisé", "le journal intime", "le téléphone", "la télécommande"),
    Q(QE("el anuncio"), "la publicité", "l'année", "l'âne", "l'annuaire"),
    Q(QE("la cadena de televisión"), "la chaîne de télévision", "la cadence de la télévision", "l'écran de télévision", "le cadre de la télévision"),
    Q(QE("la emisora de radio"), "la station de radio", "l'émission de radio", "l'émetteur du gouvernement", "le poste de radio"),
    Q(QE("los titulares"), "les gros titres", "les titulaires", "les tuteurs", "les tiroirs"),
    Q(QE("una noticia falsa"), "une fausse information", "une notice fausse", "une bonne nouvelle", "un faux journal"),
])
OP = lambda es: f"À quoi sert l'expression « *{es}* » ?"
lot("med", "Donner son avis : *creo que*, *pienso que*, *en mi opinión*, *para mí* ; accord : *estoy de acuerdo* ; désaccord : *no estoy de acuerdo*.", [
    Q(OP("En mi opinión…"), "donner son avis", "raconter un souvenir", "décrire une personne", "demander un prix"),
    Q(OP("Estoy de acuerdo."), "dire qu'on est d'accord", "dire qu'on est en retard", "dire qu'on se souvient", "dire qu'on est fatigué"),
    Q(OP("No estoy de acuerdo."), "dire qu'on n'est pas d'accord", "dire qu'on n'est pas prêt", "dire qu'on n'est pas là", "dire qu'on ne se souvient pas"),
    Q(OP("Creo que…"), "donner son avis", "dire qu'on a créé quelque chose", "faire une promesse", "commander au restaurant"),
    Q(OP("Por un lado… por otro lado…"), "présenter deux aspects", "indiquer un chemin", "décrire une maison", "parler de ses voisins"),
    Q(OP("Tienes razón."), "dire à quelqu'un qu'il a raison", "dire à quelqu'un qu'il a tort", "demander une raison", "dire qu'on a une idée"),
    Q(OP("¿Qué opinas?"), "demander l'avis de quelqu'un", "demander l'heure", "demander où l'on est", "demander ce qu'on mange"),
    Q(OP("A mi modo de ver…"), "donner son avis", "parler de sa vue", "décrire sa façon de s'habiller", "expliquer un mode d'emploi"),
])
lot("med", "Avantages et inconvénients : *la ventaja* (avantage), *el inconveniente* (inconvénient), *peligroso* (dangereux), *útil* (utile), *el acoso* (le harcèlement).", [
    Q(QE("la ventaja"), "l'avantage", "la vente", "le vent", "la fenêtre"),
    Q(QE("el inconveniente"), "l'inconvénient", "l'inconnu", "l'incident", "l'inconscient"),
    Q(QE("peligroso"), "dangereux", "poilu", "paresseux", "précieux"),
    Q(QE("útil"), "utile", "inutile", "usé", "outil"),
    Q(QE("el ciberacoso"), "le cyberharcèlement", "le cybercafé", "le piratage", "la cybersécurité"),
    Q(QE("la adicción a las pantallas"), "l'addiction aux écrans", "l'addition des écrans", "l'achat d'écrans", "l'adaptation des écrans"),
    Q(QE("estar enganchado al móvil"), "être accro à son téléphone", "avoir son téléphone accroché", "réparer son téléphone", "être en ligne"),
    Q(QE("perder el tiempo"), "perdre son temps", "être en retard", "ne pas avoir le temps", "passer du bon temps"),
])
lot("med", "Compter le temps : *hace* + durée + *que* (*hace dos horas que juego*) ou *desde hace* (*juego desde hace dos horas*) = depuis ; *llevar* + durée + gérondif.", [
    Q(TR("Je joue depuis deux heures."), "*Juego desde hace dos horas.*", "*Juego hace dos horas.*", "*Jugué desde dos horas.*", "*Juego por dos horas.*"),
    Q(TR("Il y a une heure que je t'attends."), "*Hace una hora que te espero.*", "*Hay una hora que te espero.*", "*Desde una hora te espero.*", "*Hace una hora te esperaré.*"),
    Q(TR("Cela fait trois ans qu'il étudie l'espagnol."), "*Lleva tres años estudiando español.*", "*Lleva tres años estudiar español.*", "*Hace tres años estudió español.*", "*Es tres años que estudia español.*"),
    Q(TR("J'ai un téléphone depuis 2023."), "*Tengo móvil desde 2023.*", "*Tengo móvil hace 2023.*", "*Tengo móvil desde hace 2023.*", "*Tengo móvil por 2023.*"),
    Q(TR("Depuis combien de temps es-tu là ?"), "*¿Cuánto tiempo hace que estás aquí?*", "*¿Cuánto tiempo estás aquí ahora?*", "*¿Desde cuándo eres aquí?*", "*¿Cuánto hace tiempo estás aquí?*"),
    Q(TR("Nous parlons depuis dix minutes."), "*Llevamos diez minutos hablando.*", "*Llevamos diez minutos hablar.*", "*Hablamos hace diez minutos.*", "*Hablamos para diez minutos.*"),
    Q(TR("il y a deux jours"), "*hace dos días*", "*desde dos días*", "*hay dos días*", "*dentro de dos días*"),
    Q(TR("depuis lundi"), "*desde el lunes*", "*hace el lunes*", "*desde hace lunes*", "*por el lunes*"),
])
lot("med", "Les verbes de communication : *enviar / mandar* (envoyer), *llamar* (appeler), *contestar* (répondre), *borrar* (effacer), *buscar* (chercher).", [
    Q(TR("envoyer un message"), "*enviar un mensaje*", "*enviar un masaje*", "*envidiar un mensaje*", "*venir un mensaje*"),
    Q(TR("répondre"), "*contestar*", "*contar*", "*constatar*", "*preguntar*"),
    Q(TR("effacer"), "*borrar*", "*borrachar*", "*bordar*", "*cerrar*"),
    Q(TR("chercher sur internet"), "*buscar en internet*", "*encontrar en internet*", "*chercar en internet*", "*buscar por el internet de*"),
    Q(TR("appeler quelqu'un"), "*llamar a alguien*", "*llevar a alguien*", "*llamar alguien de*", "*llorar a alguien*"),
    Q(TR("se connecter"), "*conectarse*", "*conocerse*", "*contarse*", "*colocarse*"),
    Q(TR("enregistrer un fichier"), "*guardar un archivo*", "*registrar un fichero de*", "*mirar un archivo*", "*grabar un archivador*"),
    Q(TR("imprimer"), "*imprimir*", "*imprimar*", "*empremir*", "*impresar*"),
])
lot("med", "Le vocabulaire de l'image et du son : *el cartel* (l'affiche), *la viñeta* (la vignette de BD), *el cómic*, *la película* (le film), *la canción* (la chanson).", [
    Q(QE("el cartel"), "l'affiche", "le cartable", "la carte", "le cartel de la drogue uniquement"),
    Q(QE("la viñeta"), "la case de bande dessinée", "la vigne", "le vin", "la vignette automobile"),
    Q(QE("la película"), "le film", "la pellicule de poussière", "la peau", "la photo"),
    Q(QE("la canción"), "la chanson", "le canyon", "la cantine", "le canapé"),
    Q(QE("el cortometraje"), "le court-métrage", "le cortège", "la courte durée", "le long-métrage"),
    Q(QE("el personaje"), "le personnage", "la personne célèbre", "le paysage", "le personnel"),
    Q(QE("el bocadillo (en un cómic)"), "la bulle", "le sandwich du héros", "le dessin", "le titre"),
    Q(QE("en primer plano"), "au premier plan", "en premier lieu", "au premier étage", "dans le premier plan de travail"),
])

# ============================================================ ENVIRONNEMENT ET SOCIÉTÉ
lot("env", "L'environnement : *el medio ambiente* (l'environnement), *la contaminación* (la pollution), *reciclar* (recycler), *los residuos* (les déchets), *el calentamiento global*.", [
    Q(QE("el medio ambiente"), "l'environnement", "la moitié de l'ambiance", "le milieu social", "l'atmosphère de la fête"),
    Q(QE("la contaminación"), "la pollution", "la contamination par un virus uniquement", "la conversation", "la consommation"),
    Q(QE("reciclar"), "recycler", "reculer", "réciter", "recevoir"),
    Q(QE("los residuos"), "les déchets", "les résidents", "les résidences", "les restes du repas uniquement"),
    Q(QE("el calentamiento global"), "le réchauffement climatique", "le chauffage central", "le calendrier mondial", "la chaleur de l'été"),
    Q(QE("la sequía"), "la sécheresse", "la séquence", "la secte", "la saison sèche"),
    Q(QE("el incendio forestal"), "le feu de forêt", "l'incendie d'une ferme", "l'incident en forêt", "le garde forestier"),
    Q(QE("las energías renovables"), "les énergies renouvelables", "les énergies rénovées", "les énergies fossiles", "les énergies chères"),
])
lot("env", "Gestes écologiques : *ahorrar* (économiser), *apagar* (éteindre), *tirar* (jeter), *el contenedor* (la poubelle de tri), *la bolsa de plástico* (le sac en plastique).", [
    Q(SENS("Apaga la luz."), "Éteins la lumière.", "Allume la lumière.", "Paie l'électricité.", "Regarde la lumière."),
    Q(SENS("Hay que ahorrar agua."), "Il faut économiser l'eau.", "Il faut boire de l'eau.", "Il faut acheter de l'eau.", "Il faut chauffer l'eau."),
    Q(SENS("No tires basura al suelo."), "Ne jette pas de déchets par terre.", "Ne tire pas sur les déchets.", "Ne mets pas les déchets au sol.", "Ne ramasse pas les déchets."),
    Q(SENS("Separo el vidrio y el papel."), "Je trie le verre et le papier.", "Je sépare la vie et le papier.", "Je recycle les vêtements.", "Je jette le verre et le papier."),
    Q(SENS("Voy al colegio en bici para no contaminar."), "Je vais au collège à vélo pour ne pas polluer.", "Je vais au collège en bus pour ne pas polluer.", "Je vais à l'école à pied pour ne pas me fatiguer.", "Je vais au collège à vélo pour ne pas être en retard."),
    Q(SENS("Evita las bolsas de plástico."), "Évite les sacs en plastique.", "Achète des sacs en plastique.", "Recycle les bouteilles en plastique.", "Évite les plats préparés."),
    Q(SENS("Cierra el grifo."), "Ferme le robinet.", "Ferme la grille.", "Ferme la fenêtre.", "Ouvre le robinet."),
    Q(SENS("Hay que cuidar el planeta."), "Il faut prendre soin de la planète.", "Il faut regarder la planète.", "Il faut cuisiner la planète.", "Il faut explorer la planète."),
])
lot("env", "La nature : *el bosque* (la forêt), *la selva* (la forêt tropicale), *el río* (la rivière), *la especie en peligro de extinción* (l'espèce menacée).", [
    Q(QE("el bosque"), "la forêt", "le bois de chauffage uniquement", "la bosse", "le bouquet"),
    Q(QE("la selva amazónica"), "la forêt amazonienne", "la sève amazonienne", "le fleuve Amazone", "la savane amazonienne"),
    Q(QE("el río"), "la rivière", "le rire", "la rue", "le récif"),
    Q(QE("una especie en peligro de extinción"), "une espèce menacée", "une épice dangereuse", "une espèce disparue depuis longtemps", "une espèce envahissante"),
    Q(QE("el arrecife de coral"), "le récif corallien", "l'arrêt du corail", "le recif de corail mort", "la chorale du récif"),
    Q(QE("la tortuga marina"), "la tortue marine", "la tortilla de mer", "le marin tordu", "la torture marine"),
    Q(QE("la ballena"), "la baleine", "la balle", "le ballon", "le bâillement"),
    Q(QE("el desierto"), "le désert", "le dessert", "le désordre", "le désespoir"),
])
lot("env", "La société : *la igualdad* (l'égalité), *los derechos* (les droits), *la solidaridad*, *el voluntario* (le bénévole), *la pobreza* (la pauvreté).", [
    Q(QE("la igualdad"), "l'égalité", "l'église", "l'égoïsme", "l'identité"),
    Q(QE("los derechos humanos"), "les droits de l'homme", "les directions humaines", "les humains droits", "les devoirs humains"),
    Q(QE("el voluntario"), "le bénévole", "le volontaire forcé", "le volcan", "le vol"),
    Q(QE("la pobreza"), "la pauvreté", "la politesse", "la poésie", "la pollution"),
    Q(QE("una ONG"), "une ONG (organisation non gouvernementale)", "un ongle", "une organisation gouvernementale", "un hôpital"),
    Q(QE("la discriminación"), "la discrimination", "la discussion", "la discrétion", "la distraction"),
    Q(QE("ayudar a los demás"), "aider les autres", "aider demain", "aider les démons", "demander de l'aide"),
    Q(QE("el racismo"), "le racisme", "la race de chien", "la racine", "le rassemblement"),
])
lot("env", "Les migrations : *emigrar* (partir de son pays), *inmigrar* (arriver dans un pays), *la frontera* (la frontière), *el exilio* (l'exil), *buscar una vida mejor*.", [
    Q(QE("la frontera"), "la frontière", "le front", "la fontaine", "la frontalière"),
    Q(QE("emigrar"), "quitter son pays", "arriver dans un pays", "émettre", "imiter"),
    Q(QE("el inmigrante"), "la personne qui arrive dans un pays", "la personne qui quitte son pays", "l'immeuble", "l'imitateur"),
    Q(QE("buscar una vida mejor"), "chercher une vie meilleure", "trouver la meilleure vie", "vivre mieux que les autres", "chercher le meilleur voisin"),
    Q(QE("el exilio"), "l'exil", "l'exemple", "l'excès", "l'existence"),
    Q(QE("el muro"), "le mur", "la mûre", "la mort", "le marais"),
    Q(QE("cruzar la frontera"), "traverser la frontière", "fermer la frontière", "creuser la frontière", "garder la frontière"),
    Q(QE("echar de menos a su familia"), "manquer de sa famille", "chasser sa famille", "avoir trop de famille", "ignorer sa famille"),
])
SB = lambda es: f"Quel verbe au subjonctif complète « *{es}* » ?"
lot("env", "*Es necesario que*, *es importante que*, *quiero que* + subjonctif : *-ar* → *-e* (*hable*), *-er/-ir* → *-a* (*coma, viva*). Irréguliers : *haga, tenga, sea, vaya*.", [
    Q(SB("Es necesario que todos … el agua. (cuidar)"), "*cuiden*", "*cuidan*", "*cuidarán*", "*cuidar*"),
    Q(SB("Quiero que tú … la luz. (apagar)"), "*apagues*", "*apagas*", "*apagarás*", "*apagar*"),
    Q(SB("Es importante que nosotros … (reciclar)"), "*reciclemos*", "*reciclamos*", "*reciclaremos*", "*reciclar*"),
    Q(SB("Mis padres quieren que yo … mucho. (estudiar)"), "*estudie*", "*estudio*", "*estudiaré*", "*estudiar*"),
    Q(SB("Es necesario que … deporte. (hacer, tú)"), "*hagas*", "*haces*", "*harás*", "*hacer*"),
    Q(SB("Ojalá … buen tiempo mañana. (hacer)"), "*haga*", "*hace*", "*hará*", "*hacía*"),
    Q(SB("No quiero que … tarde. (llegar, vosotros)"), "*lleguéis*", "*llegáis*", "*llegaréis*", "*llegasteis*"),
    Q(SB("Es importante que el mundo … más justo. (ser)"), "*sea*", "*es*", "*será*", "*esté*"),
])
lot("env", "*Para* indique le but ou le destinataire (*para proteger*, *para ti*) ; *por* indique la cause, le passage ou l'échange (*por el calor*, *por la calle*, *gracias por*).", [
    Q(CP("Reciclo … proteger el planeta."), "*para*", "*por*", "*de*", "*a*"),
    Q(CP("Gracias … tu ayuda."), "*por*", "*para*", "*de*", "*con*"),
    Q(CP("Este regalo es … ti."), "*para*", "*por*", "*a*", "*de*"),
    Q(CP("Paseamos … el parque."), "*por*", "*para*", "*a*", "*de*"),
    Q(CP("Los ríos se secan … la sequía."), "*por*", "*para*", "*de*", "*con*"),
    Q(CP("Estudio … ser veterinario."), "*para*", "*por*", "*a*", "*de*"),
    Q(CP("Viajo … avión dos veces al año."), "*en*", "*para*", "*a*", "*de*"),
    Q(CP("Lucho … la igualdad."), "*por*", "*para*", "*de*", "*a*"),
])
lot("env", "Lis bien toute la phrase : attention aux faux amis (*la contaminación* = la pollution, *el bosque* = la forêt, *salvar* = sauver).", [
    Q(SENS("Tenemos que salvar los océanos."), "Nous devons sauver les océans.", "Nous devons saluer les océans.", "Nous devons salir les océans.", "Nous devons traverser les océans."),
    Q(SENS("La contaminación del aire es un problema grave."), "La pollution de l'air est un problème grave.", "La contamination de l'air est un petit problème.", "L'air pur est un problème grave.", "La pollution de l'eau est un problème grave."),
    Q(SENS("Cada vez hay menos árboles."), "Il y a de moins en moins d'arbres.", "Chaque fois, il y a moins d'arbres de Noël.", "Il y a de plus en plus d'arbres.", "Il n'y a jamais d'arbres."),
    Q(SENS("Los jóvenes se manifiestan por el clima."), "Les jeunes manifestent pour le climat.", "Les jeunes se moquent du climat.", "Les jeunes manifestent contre le froid.", "Les jeunes mangent pour le climat."),
    Q(SENS("El nivel del mar sube."), "Le niveau de la mer monte.", "Le niveau de la mer baisse.", "Le niveau de la mère est bon.", "La mer subit des changements."),
    Q(SENS("Muchos animales desaparecen."), "Beaucoup d'animaux disparaissent.", "Beaucoup d'animaux apparaissent.", "Peu d'animaux disparaissent.", "Beaucoup d'animaux déménagent."),
    Q(SENS("Es mejor ir a pie que en coche."), "Il vaut mieux aller à pied qu'en voiture.", "C'est mieux d'aller en voiture qu'à pied.", "Il vaut mieux aller à pied en voiture.", "Je préfère la voiture."),
    Q(SENS("Hay que consumir menos."), "Il faut consommer moins.", "Il faut consommer plus.", "Il faut cuisiner moins.", "Il faut se consumer."),
])

# ============================================================ GRAMMAIRE
lot("gra", "*Acabar de* + infinitif = venir de ; *volver a* + infinitif = refaire ; *soler* + infinitif = avoir l'habitude de ; *dejar de* = arrêter de.", [
    Q(TR("Je viens de manger."), "*Acabo de comer.*", "*Vengo de comer.*", "*Acabo comer.*", "*Vuelvo a comer.*"),
    Q(TR("Il recommence à pleuvoir."), "*Vuelve a llover.*", "*Acaba de llover.*", "*Suele llover.*", "*Deja de llover.*"),
    Q(TR("J'ai l'habitude de me lever tôt."), "*Suelo levantarme temprano.*", "*Sólo me levanto temprano.*", "*Acabo de levantarme temprano.*", "*Vuelvo a levantarme temprano.*"),
    Q(TR("Elle a arrêté de fumer."), "*Ha dejado de fumar.*", "*Ha acabado de fumar.*", "*Ha vuelto a fumar.*", "*Suele fumar.*"),
    Q(TR("Nous venons d'arriver."), "*Acabamos de llegar.*", "*Venimos de llegar.*", "*Volvemos a llegar.*", "*Solemos llegar.*"),
    Q(TR("Tu as l'habitude de lire le soir ?"), "*¿Sueles leer por la noche?*", "*¿Solas leer por la noche?*", "*¿Acabas de leer por la noche?*", "*¿Vuelves a leer la noche?*"),
    Q(TR("Je relis le texte."), "*Vuelvo a leer el texto.*", "*Acabo de leer el texto.*", "*Dejo de leer el texto.*", "*Suelo leer el texto.*"),
    Q(TR("Il continue à travailler."), "*Sigue trabajando.*", "*Sigue a trabajar.*", "*Continúa de trabajar.*", "*Vuelve trabajando.*"),
])
IMS = lambda fr: f"Quelle est la bonne traduction de l'ordre « {fr} » ?"
lot("gra", "Impératif : *tú* = forme *él* du présent (*habla*) ; *vosotros* = infinitif en *-d* (*hablad*) ; *usted* = subjonctif (*hable*). À la forme négative : *no* + subjonctif (*no hables*).", [
    Q(IMS("Parle plus fort ! (tú)"), "*¡Habla más alto!*", "*¡Hablas más alto!*", "*¡Hable más alto!*", "*¡Hablar más alto!*"),
    Q(IMS("Écoutez ! (vosotros)"), "*¡Escuchad!*", "*¡Escuchan!*", "*¡Escuchas!*", "*¡Escucháis!*"),
    Q(IMS("Ne parle pas ! (tú)"), "*¡No hables!*", "*¡No habla!*", "*¡No hablas!*", "*¡No hablar tú!*"),
    Q(IMS("Entrez, monsieur. (usted)"), "*Pase, señor.*", "*Pasa, señor.*", "*Pasad, señor.*", "*Pasas, señor.*"),
    Q(IMS("Viens ici ! (tú)"), "*¡Ven aquí!*", "*¡Viene aquí!*", "*¡Vienes aquí!*", "*¡Venga tú aquí!*"),
    Q(IMS("Ne touchez pas ! (vosotros)"), "*¡No toquéis!*", "*¡No tocad!*", "*¡No tocáis!*", "*¡No toquen ustedes!*"),
    Q(IMS("Dis la vérité ! (tú)"), "*¡Di la verdad!*", "*¡Dice la verdad!*", "*¡Dices la verdad!*", "*¡Diga tú la verdad!*"),
    Q(IMS("Asseyez-vous, madame. (usted)"), "*Siéntese, señora.*", "*Siéntate, señora.*", "*Sentaos, señora.*", "*Se sienta, señora.*"),
])
EN = lambda es: f"Où se place le pronom ? Quelle forme est correcte : « {es} » ?"
lot("gra", "Le pronom se soude à la fin de l'infinitif, du gérondif et de l'impératif affirmatif (*dímelo, levantarse, estoy haciéndolo*) ; il se place avant un verbe conjugué.", [
    Q(EN("dis-le-moi (tú)"), "*dímelo*", "*me lo di*", "*lo me di*", "*dilome*"),
    Q(EN("lève-toi (tú)"), "*levántate*", "*te levanta*", "*levantate te*", "*levántese tú*"),
    Q(EN("je veux le voir"), "*quiero verlo*", "*quiero lo ver*", "*lo quiero verlo*", "*quiero ver le*"),
    Q(EN("donne-le-lui (tú)"), "*dáselo*", "*dálelo*", "*se lo da*", "*dalosele*"),
    Q(EN("je suis en train de le faire"), "*estoy haciéndolo*", "*estoy lo haciendo*", "*estoy haciendo le*", "*lo estoy haciéndolo*"),
    Q(EN("ne le fais pas (tú)"), "*no lo hagas*", "*no hazlo*", "*no hágaslo*", "*no lo haz*"),
    Q(EN("asseyez-vous (vosotros)"), "*sentaos*", "*sentados*", "*os sentad*", "*sentados os*"),
    Q(EN("il faut l'acheter"), "*hay que comprarlo*", "*hay que lo comprar*", "*lo hay que comprar*", "*hay que comprar le*"),
])
lot("gra", "Superlatifs : *el más / el menos* + adjectif (*el más alto de la clase*) ; superlatif absolu en *-ísimo* (*rapidísimo* = très très rapide).", [
    Q(TR("le plus grand de la classe"), "*el más alto de la clase*", "*el más alto que la clase*", "*el muy alto de la clase*", "*lo más alto en la clase*"),
    Q(TR("très très beau"), "*guapísimo*", "*muy guapísimo*", "*guapoísimo*", "*más guapo*"),
    Q(TR("la moins chère"), "*la menos cara*", "*la más cara*", "*la menos caro*", "*la poco cara*"),
    Q(TR("très très facile"), "*facilísimo*", "*facilisísimo*", "*muy fácilísimo*", "*facilmente*"),
    Q(TR("le meilleur joueur"), "*el mejor jugador*", "*el más bueno jugador*", "*el más mejor jugador*", "*el jugador mejor de*"),
    Q(TR("la pire idée"), "*la peor idea*", "*la más mala de idea*", "*la más peor idea*", "*la mejor idea*"),
    Q(TR("très très riche"), "*riquísimo*", "*ricísimo*", "*muy riquísimo*", "*más rico*"),
    Q(TR("la ville la plus peuplée"), "*la ciudad más poblada*", "*la ciudad la más poblada*", "*la más ciudad poblada*", "*la ciudad muy poblada*"),
])
REL = lambda es: f"Quel relatif complète « *{es}* » ?"
lot("gra", "*Que* est le relatif le plus courant (qui, que) ; *donde* = où (lieu) ; *quien/quienes* pour des personnes après une préposition ; *cuyo/a* = dont (possession).", [
    Q(REL("El chico … habla es mi primo."), "*que*", "*quien*", "*donde*", "*cuyo*"),
    Q(REL("La ciudad … nací es pequeña."), "*donde*", "*que*", "*quien*", "*cuya*"),
    Q(REL("Es la amiga con … viajo."), "*quien*", "*que*", "*donde*", "*cuya*"),
    Q(REL("El libro … leo es interesante."), "*que*", "*donde*", "*quien*", "*cuyo*"),
    Q(REL("El hombre … coche es rojo vive aquí."), "*cuyo*", "*cuya*", "*que*", "*donde*"),
    Q(REL("Son los profesores con … hablé."), "*quienes*", "*quien*", "*que*", "*cuyos*"),
    Q(REL("La casa … vivo tiene jardín."), "*donde*", "*que*", "*quien*", "*cuya*"),
    Q(REL("La película … vimos era mexicana."), "*que*", "*donde*", "*quien*", "*cuya*"),
])
lot("gra", "*Se* impersonnel = « on » : *se habla español* (on parle espagnol), *se venden pisos* (appartements à vendre), *se puede* (on peut).", [
    Q(SENS("Aquí se habla español."), "Ici, on parle espagnol.", "Ici, il se parle à lui-même.", "Ici, il parle espagnol.", "Ici, on ne parle pas espagnol."),
    Q(SENS("No se puede fumar."), "On ne peut pas fumer.", "Il ne peut pas fumer.", "On peut fumer.", "Il ne veut pas fumer."),
    Q(SENS("Se venden bicicletas."), "Vélos à vendre.", "Il vend son vélo.", "Les vélos se vendent mal.", "On achète des vélos."),
    Q(SENS("¿Cómo se dice « ordinateur » en español?"), "Comment dit-on « ordinateur » en espagnol ?", "Comment se dit-il « ordinateur » ?", "Comment écrit-on « ordinateur » ?", "Qui a dit « ordinateur » ?"),
    Q(SENS("Se come muy bien en este restaurante."), "On mange très bien dans ce restaurant.", "Il se mange très bien.", "Il mange très bien dans ce restaurant.", "On cuisine très bien ici."),
    Q(SENS("Se busca camarero."), "On cherche un serveur.", "Le serveur se cherche.", "Il cherche un serveur.", "Serveur à vendre."),
    Q(SENS("En España se cena tarde."), "En Espagne, on dîne tard.", "En Espagne, il dîne tard.", "En Espagne, on déjeune tôt.", "En Espagne, on se couche tard."),
    Q(SENS("No se sabe nada."), "On ne sait rien.", "Il ne sait rien.", "Il ne se sait pas.", "On sait tout."),
])
lot("gra", "*Ser* ou *estar* avec un adjectif : le sens peut changer ! *ser listo* (intelligent) / *estar listo* (prêt), *ser aburrido* (ennuyeux) / *estar aburrido* (s'ennuyer).", [
    Q(SENS("Estoy listo."), "Je suis prêt.", "Je suis intelligent.", "Je suis lisse.", "Je suis libre."),
    Q(SENS("Es un chico listo."), "C'est un garçon intelligent.", "C'est un garçon prêt.", "C'est un garçon lisse.", "C'est un garçon riche."),
    Q(SENS("La película es aburrida."), "Le film est ennuyeux.", "Le film s'ennuie.", "Le film est fini.", "Le film est long."),
    Q(SENS("Estoy aburrida."), "Je m'ennuie.", "Je suis ennuyeuse.", "Je suis occupée.", "Je suis curieuse."),
    Q(SENS("Es malo."), "Il est méchant.", "Il est malade.", "Il est malheureux.", "Il est mal."),
    Q(SENS("Está malo."), "Il est malade.", "Il est méchant.", "Il est mauvais en maths.", "Il est en colère."),
    Q(SENS("La manzana está verde."), "La pomme n'est pas mûre.", "La pomme est de couleur verte.", "La pomme est pourrie.", "La pomme est sucrée."),
    Q(SENS("Es rico."), "Il est riche.", "C'est délicieux.", "Il rit.", "Il est heureux."),
])
lot("gra", "*Gustar* et les verbes du même type : *me encanta* (j'adore), *me interesa* (ça m'intéresse), *me molesta* (ça me dérange), *me da miedo* (ça me fait peur), *me apetece* (j'ai envie de).", [
    Q(SENS("Me molesta el ruido."), "Le bruit me dérange.", "Le bruit me plaît.", "Je fais du bruit.", "Le bruit m'intéresse."),
    Q(SENS("Me dan miedo las arañas."), "Les araignées me font peur.", "Les araignées m'aiment.", "Je donne peur aux araignées.", "J'ai trouvé des araignées."),
    Q(SENS("No me apetece salir."), "Je n'ai pas envie de sortir.", "Je n'ai pas le droit de sortir.", "Je ne peux pas sortir.", "Je n'aime pas les sorties."),
    Q(SENS("Me interesa la historia."), "L'histoire m'intéresse.", "L'histoire m'ennuie.", "Je raconte une histoire.", "Je m'intéresse à son histoire d'amour."),
    Q(SENS("Le encanta bailar."), "Il adore danser.", "Il chante en dansant.", "Il déteste danser.", "Il est enchanté de danser avec toi."),
    Q(SENS("Nos preocupa el futuro."), "L'avenir nous inquiète.", "Nous préparons l'avenir.", "L'avenir nous occupe.", "Nous ne pensons pas à l'avenir."),
    Q(SENS("¿Te importa cerrar la puerta?"), "Ça te dérange de fermer la porte ?", "C'est important de fermer la porte ?", "Tu importes la porte ?", "Tu peux ouvrir la porte ?"),
    Q(SENS("Me cae bien tu hermano."), "Je trouve ton frère sympathique.", "Ton frère est tombé.", "Ton frère me fait tomber.", "Ton frère me va bien."),
])

# ============================================================ HISTOIRE ET CULTURE
lot("cul", "L'art hispanique : Picasso (*Guernica*, 1937), Dalí (surréalisme), Goya (*El 3 de mayo de 1808*), Frida Kahlo et Diego Rivera (Mexique), Botero (Colombie).", [
    Q("*Guernica* (1937) de Picasso dénonce :", "le bombardement d'une ville basque pendant la guerre civile", "la conquête de l'Amérique", "la Première Guerre mondiale", "une corrida"),
    Q("Diego Rivera est célèbre pour ses grandes :", "peintures murales", "sculptures en bronze", "photographies", "affiches de cinéma"),
    Q("Frida Kahlo a surtout peint :", "des autoportraits", "des paysages marins", "des natures mortes de fleurs uniquement", "des bandes dessinées"),
    Q("Le tableau *El 3 de mayo de 1808* de Goya montre :", "l'exécution de civils espagnols par les soldats de Napoléon", "la découverte de l'Amérique", "un mariage royal", "une fête à Séville"),
    Q("Fernando Botero, peintre colombien, est connu pour ses personnages :", "aux formes très rondes", "très maigres", "en forme de cubes", "invisibles"),
    Q("*La persistencia de la memoria*, avec ses montres molles, est de :", "Salvador Dalí", "Pablo Picasso", "Joan Miró", "Francisco de Goya"),
    Q("Le muralisme mexicain voulait montrer l'histoire du pays :", "au peuple, sur les murs des bâtiments publics", "seulement aux rois", "dans des livres secrets", "à la télévision"),
    Q("Joan Miró était un peintre :", "catalan", "mexicain", "argentin", "cubain"),
])
lot("cul", "L'Espagne au XXe siècle : guerre civile (1936-1939), dictature de Franco (1939-1975), transition démocratique, Constitution de 1978.", [
    Q("La guerre civile espagnole oppose les républicains et :", "les nationalistes de Franco", "les Français", "les musulmans", "les Anglais"),
    Q("En quelle année l'Espagne adopte-t-elle sa Constitution démocratique ?", "1978", "1936", "1945", "1992"),
    Q("Après la mort de Franco, qui devient roi d'Espagne en 1975 ?", "Juan Carlos Ier", "Felipe VI", "Alphonse XIII", "Philippe II"),
    Q("Pendant la dictature de Franco, beaucoup d'Espagnols ont dû :", "partir en exil", "devenir rois", "aller sur la Lune", "voter librement"),
    Q("En 1992, Barcelone a accueilli :", "les Jeux olympiques", "la Coupe du monde de football", "l'Exposition universelle", "les Jeux d'hiver"),
    Q("La même année, en 1992, Séville a accueilli :", "l'Exposition universelle", "les Jeux olympiques", "la Coupe du monde", "le Tour de France"),
    Q("Les « Brigades internationales » étaient des volontaires étrangers venus :", "défendre la République espagnole", "aider Franco", "construire des routes", "visiter l'Espagne"),
    Q("La période qui suit la mort de Franco s'appelle :", "la Transition", "la Reconquête", "le Siècle d'or", "la Renaissance"),
])
lot("cul", "L'Amérique latine au XXe siècle : révolution mexicaine (Zapata, Villa), révolution cubaine (Castro, Che Guevara), dictatures au Chili (Pinochet) et en Argentine.", [
    Q("Emiliano Zapata est un héros de :", "la révolution mexicaine", "la révolution cubaine", "la guerre civile espagnole", "l'indépendance argentine"),
    Q("La révolution cubaine de 1959 a été menée par :", "Fidel Castro", "Pancho Villa", "Simón Bolívar", "Augusto Pinochet"),
    Q("Ernesto « Che » Guevara était d'origine :", "argentine", "cubaine", "mexicaine", "espagnole"),
    Q("Au Chili, la dictature d'Augusto Pinochet commence en :", "1973", "1959", "1910", "1990"),
    Q("En Argentine, les « Mères de la place de Mai » réclamaient :", "leurs enfants disparus pendant la dictature", "la baisse des prix", "un nouveau stade", "le retour du roi"),
    Q("Le slogan *¡Tierra y libertad!* est associé à :", "Emiliano Zapata", "Christophe Colomb", "le roi d'Espagne", "Picasso"),
    Q("La révolution mexicaine commence en :", "1910", "1810", "1959", "1492"),
    Q("La plupart des pays d'Amérique latine sont devenus indépendants de l'Espagne au :", "XIXe siècle", "XVe siècle", "XXe siècle", "XVIIe siècle"),
])
lot("cul", "Les migrations hispaniques : Mexicains vers les États-Unis, Espagnols exilés en 1939 (la *Retirada*) vers la France, Latinos aux États-Unis (*Spanglish*).", [
    Q("La frontière entre le Mexique et les États-Unis est longue d'environ :", "3 000 km", "300 km", "30 km", "30 000 km"),
    Q("En 1939, environ 500 000 républicains espagnols fuient vers la France : c'est :", "la *Retirada*", "la *Reconquista*", "la *Movida*", "la *Siesta*"),
    Q("Le *Spanglish* est :", "un mélange d'espagnol et d'anglais", "une langue des Andes", "un plat mexicain", "une danse cubaine"),
    Q("Aux États-Unis, on appelle souvent les personnes d'origine latino-américaine :", "les *Latinos*", "les *Gauchos*", "les *Gitanos*", "les *Charros*"),
    Q("Le fleuve *Río Bravo* (Rio Grande) sépare en partie :", "le Mexique et les États-Unis", "l'Espagne et la France", "le Chili et l'Argentine", "Cuba et le Mexique"),
    Q("Les *balseros* sont des Cubains qui ont tenté de quitter l'île :", "sur des radeaux", "en avion privé", "à pied", "en train"),
    Q("Dans les années 1960, beaucoup d'Espagnols ont émigré pour travailler :", "en France, en Allemagne et en Suisse", "au Japon", "en Australie uniquement", "en Antarctique"),
    Q("Aux États-Unis, la langue la plus parlée après l'anglais est :", "l'espagnol", "le chinois", "le français", "l'allemand"),
])
lot("cul", "Littérature : Cervantes (*Don Quijote*), García Lorca (poète andalou), Neruda et Gabriela Mistral (Chili, prix Nobel), García Márquez (réalisme magique), Borges (Argentine).", [
    Q("Federico García Lorca est un poète :", "andalou", "mexicain", "chilien", "catalan"),
    Q("Quelle poétesse chilienne a reçu le prix Nobel de littérature en 1945 ?", "Gabriela Mistral", "Frida Kahlo", "Isabel Allende", "Rosalía de Castro"),
    Q("Le « réalisme magique » est associé à :", "Gabriel García Márquez", "Miguel de Cervantes", "Francisco de Goya", "Antonio Gaudí"),
    Q("Jorge Luis Borges est un écrivain :", "argentin", "espagnol", "cubain", "péruvien"),
    Q("*Don Quijote* se bat contre des moulins à vent qu'il prend pour :", "des géants", "des dragons", "des soldats", "des sorciers"),
    Q("Le fidèle écuyer de don Quichotte s'appelle :", "Sancho Panza", "Lazarillo", "Rocinante", "Dulcinea"),
    Q("Mario Vargas Llosa, prix Nobel en 2010, est un écrivain :", "péruvien", "chilien", "colombien", "uruguayen"),
    Q("Isabel Allende, auteure de *La casa de los espíritus*, est :", "chilienne", "mexicaine", "espagnole", "argentine"),
])
lot("cul", "Les fêtes et symboles du Mexique : *Día de Muertos* (calaveras, ofrendas, *papel picado*), *piñata*, *mariachis*, aigle et serpent du drapeau.", [
    Q("Pendant le *Día de Muertos*, on décore les autels avec des :", "*calaveras* en sucre", "sapins de Noël", "œufs de Pâques", "citrouilles d'Halloween uniquement"),
    Q("La *Catrina* est une figure de :", "squelette élégant", "princesse aztèque", "sirène", "sorcière"),
    Q("Sur le drapeau mexicain, on voit un aigle qui dévore :", "un serpent", "un poisson", "un lapin", "un jaguar"),
    Q("La fleur orange typique du *Día de Muertos* est :", "le *cempasúchil*", "la rose", "la tulipe", "le tournesol"),
    Q("Une *piñata* est :", "un objet rempli de bonbons qu'on casse", "un ananas", "un plat de fête", "un costume"),
    Q("La fête de l'indépendance du Mexique se célèbre le :", "16 septembre", "5 mai", "14 juillet", "12 octobre"),
    Q("Le *Día de Muertos* a lieu au début du mois de :", "novembre", "mai", "juillet", "décembre"),
    Q("Les *ofrendas* sont :", "des autels avec des offrandes pour les défunts", "des chansons d'amour", "des danses de guerre", "des marchés de Noël"),
])
lot("cul", "Les peuples autochtones d'aujourd'hui : quechua et aymara (Andes), guarani (Paraguay), mapuche (Chili), nahuatl et maya (Mexique). Des mots espagnols viennent de leurs langues.", [
    Q("Le *quechua*, langue des Incas, est encore parlé surtout :", "dans les Andes", "en Catalogne", "aux Canaries", "à Cuba"),
    Q("Au Paraguay, les deux langues officielles sont l'espagnol et :", "le guarani", "le portugais", "le quechua", "l'anglais"),
    Q("Les *Mapuches* sont un peuple autochtone surtout :", "du Chili et de l'Argentine", "du Mexique", "de l'Espagne", "de Cuba"),
    Q("Le mot *chocolate* vient du :", "nahuatl, la langue des Aztèques", "latin", "arabe", "quechua"),
    Q("Le mot *tomate* vient aussi :", "du nahuatl", "du grec", "de l'anglais", "du basque"),
    Q("Rigoberta Menchú, prix Nobel de la paix 1992, défend les droits des peuples :", "mayas du Guatemala", "basques", "incas du Pérou", "tahitiens"),
    Q("L'*aymara* est une langue parlée surtout :", "en Bolivie et au Pérou", "en Andalousie", "au Mexique", "en Argentine du Sud"),
    Q("Le mot espagnol *huracán* (ouragan) vient de la langue des :", "Taïnos des Caraïbes", "Romains", "Arabes", "Celtes"),
])
lot("cul", "L'Espagne d'aujourd'hui : 17 communautés autonomes, monarchie parlementaire, langues co-officielles (catalan, basque, galicien), membre de l'Union européenne.", [
    Q("Combien l'Espagne compte-t-elle de communautés autonomes ?", "17", "5", "50", "101"),
    Q("Le régime politique de l'Espagne est :", "une monarchie parlementaire", "une république présidentielle", "une dictature", "un empire"),
    Q("Le parlement espagnol s'appelle :", "*las Cortes Generales*", "*el Senado Romano*", "*la Asamblea Nacional de Francia*", "*el Congreso de Viena*"),
    Q("En Catalogne, les langues officielles sont le catalan, l'espagnol et :", "l'occitan aranais", "le portugais", "le basque", "l'italien"),
    Q("Le Pays basque se dit en basque :", "*Euskadi*", "*Galicia*", "*Cataluña*", "*Aragón*"),
    Q("La monnaie de l'Espagne depuis 2002 est :", "l'euro", "la peseta", "le peso", "le franc"),
    Q("Le roi actuel d'Espagne, depuis 2014, est :", "Felipe VI", "Juan Carlos Ier", "Philippe V", "Alphonse XII"),
    Q("La plus grande île de l'archipel des Baléares est :", "Majorque", "Tenerife", "Ibiza", "Grande Canarie"),
])


# ============================================================ BUILD
THEMES = {"pas": ("Raconter au passé", "C0392B"), "fut": ("Projets et avenir", "1F6FA8"),
          "med": ("Médias, technologies et réseaux", "6A4C93"), "env": ("Environnement et société", "2E7D6B"),
          "gra": ("Grammaire", "C77F0A"), "cul": ("Histoire et culture", "8A5A2B")}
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
open(f"{OUT}/espagnol3.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'espagnol', "questions ; fallback:", FALLBACK)
