"""Banque Espagnol 2nde (LV2, programme de seconde, niveau A2/B1) :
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

# Banque Espagnol 2nde (LV2, programme du lycée, niveau A2/B1) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
TR = lambda fr: f"Comment dit-on « {fr} » en espagnol ?"
SENS = lambda es: f"Que signifie « *{es}* » ?"
QE = lambda es: f"Que veut dire « *{es}* » ?"
BT = lambda fr: f"Quelle est la bonne traduction de « {fr} » ?"
CP = lambda es: f"Quel mot complète la phrase « *{es}* » ?"

# ============================================================ GÉNÉRATIONS ET RAPPORT AUX AUTRES
lot("gen", "Les générations : *los mayores / los ancianos* (les personnes âgées), *la juventud* (la jeunesse), *la brecha generacional* (le fossé entre générations), *convivir* (vivre ensemble).", [
    Q(QE("la brecha generacional"), "le fossé entre les générations", "la brèche dans un mur", "la génération spontanée", "la retraite anticipée"),
    Q(QE("los ancianos"), "les personnes âgées", "les anciens élèves", "les ancêtres disparus", "les ancres"),
    Q(QE("la juventud"), "la jeunesse", "la justice", "la joie", "le jeu"),
    Q(QE("convivir"), "vivre ensemble", "convaincre", "inviter", "survivre"),
    Q(QE("la jubilación"), "la retraite", "la jubilation", "le jubilé", "l'anniversaire"),
    Q(QE("los nietos"), "les petits-enfants", "les neveux", "les enfants uniques", "les arrière-grands-parents"),
    Q(QE("la residencia de ancianos"), "la maison de retraite", "la résidence secondaire", "l'hôpital", "la résidence universitaire"),
    Q(QE("el bisabuelo"), "l'arrière-grand-père", "le grand-oncle", "le beau-père", "le parrain"),
])
lot("gen", "La famille élargie : *el suegro* (beau-père, père du conjoint), *el padrastro* (beau-père, nouveau mari de la mère), *el cuñado* (beau-frère), *el sobrino* (neveu), *el ahijado* (filleul).", [
    Q(QE("el sobrino"), "le neveu", "le cousin", "le parrain", "le petit-fils"),
    Q(QE("la suegra"), "la belle-mère (mère du conjoint)", "la sœur aînée", "la grand-tante", "la marraine"),
    Q(QE("el cuñado"), "le beau-frère", "le cousin germain", "le voisin", "le demi-frère"),
    Q(QE("el padrastro"), "le beau-père (nouveau mari de la mère)", "le parrain", "le grand-père paternel", "le père adoptif d'un animal"),
    Q(QE("el hijo único"), "l'enfant unique", "le fils préféré", "le seul fils d'une famille nombreuse", "l'unique cousin"),
    Q(QE("la madrina"), "la marraine", "la belle-mère", "la mère", "la tante"),
    Q(QE("los gemelos"), "les jumeaux", "les frères aînés", "les cousins", "les gémissements"),
    Q(QE("una familia monoparental"), "une famille monoparentale", "une famille nombreuse", "une famille recomposée", "une famille sans enfants"),
])
lot("gen", "Le caractère : *cariñoso* (affectueux), *testarudo* (têtu), *mimado* (gâté), *maleducado* (mal élevé), *comprensivo* (compréhensif), *egoísta*.", [
    Q(QE("cariñoso"), "affectueux", "cher", "charismatique", "carré"),
    Q(QE("testarudo"), "têtu", "testé", "intelligent", "tête en l'air"),
    Q(QE("mimado"), "gâté", "mimé", "mignon", "mince"),
    Q(QE("maleducado"), "mal élevé", "mal éduqué à l'école seulement", "malheureux", "maladroit"),
    Q(QE("comprensivo"), "compréhensif", "compris", "compressé", "complet"),
    Q(QE("despistado"), "distrait", "dépisté", "désespéré", "dépité"),
    Q(QE("orgulloso"), "fier", "orgueilleux uniquement en mal", "furieux", "honteux"),
    Q(QE("travieso"), "espiègle", "travailleur", "triste", "traversé"),
])
lot("gen", "Les relations : *llevarse bien con* (bien s'entendre avec), *discutir* (se disputer), *hacer las paces* (se réconcilier), *echar de menos* (manquer), *confiar en* (faire confiance).", [
    Q(SENS("Me llevo bien con mi hermana."), "Je m'entends bien avec ma sœur.", "J'emmène ma sœur.", "Je ressemble à ma sœur.", "Je me dispute avec ma sœur."),
    Q(SENS("Discuto mucho con mis padres."), "Je me dispute souvent avec mes parents.", "Je discute calmement avec mes parents.", "Je parle peu à mes parents.", "Je sors beaucoup avec mes parents."),
    Q(SENS("Hicimos las paces."), "Nous nous sommes réconciliés.", "Nous avons fait la paix du monde.", "Nous avons fait les pâtes.", "Nous nous sommes séparés."),
    Q(SENS("Echo de menos a mi abuelo."), "Mon grand-père me manque.", "Je chasse mon grand-père.", "Je vois moins mon grand-père.", "Mon grand-père me déteste."),
    Q(SENS("Confío en mis amigos."), "Je fais confiance à mes amis.", "Je confie mes amis.", "Je me confie à mes amis.", "Je me méfie de mes amis."),
    Q(SENS("Me pongo nervioso cuando me gritan."), "Je deviens nerveux quand on me crie dessus.", "Je mets mes nerfs quand on crie.", "Je suis toujours nerveux.", "Je crie quand je suis nerveux."),
    Q(SENS("Mis padres me dejan salir."), "Mes parents me laissent sortir.", "Mes parents me quittent.", "Mes parents m'empêchent de sortir.", "Mes parents sortent sans moi."),
    Q(SENS("Nos peleamos por tonterías."), "Nous nous disputons pour des bêtises.", "Nous nous battons pour la tonne.", "Nous rions de nos bêtises.", "Nous jouons à des jeux idiots."),
])
DEV = lambda fr: f"Quelle traduction de « devenir » convient : « {fr} » ?"
lot("gen", "« Devenir » : *ponerse* (changement passager : *se puso rojo*), *volverse* (changement profond : *se volvió loco*), *hacerse* (par effort : *se hizo médico*), *llegar a ser* (aboutissement).", [
    Q(DEV("Il est devenu tout rouge."), "*Se puso rojo.*", "*Se hizo rojo.*", "*Llegó a ser rojo.*", "*Devino rojo.*"),
    Q(DEV("Elle est devenue médecin."), "*Se hizo médica.*", "*Se puso médica.*", "*Se volvió médica.*", "*Devenía médica.*"),
    Q(DEV("Il est devenu fou."), "*Se volvió loco.*", "*Se hizo loco.*", "*Llegó a ser loco.*", "*Se puso loco para siempre.*"),
    Q(DEV("Je deviens nerveux."), "*Me pongo nervioso.*", "*Me hago nervioso.*", "*Llego a ser nervioso.*", "*Devengo nervioso.*"),
    Q(DEV("Il est devenu président."), "*Llegó a ser presidente.*", "*Se puso presidente.*", "*Se volvió presidente.*", "*Devino en presidente.*"),
    Q(DEV("Elle est devenue triste."), "*Se puso triste.*", "*Se hizo triste.*", "*Llegó a ser triste.*", "*Devenía triste.*"),
    Q(DEV("Ils sont devenus riches (en travaillant)."), "*Se hicieron ricos.*", "*Se pusieron ricos.*", "*Se volvieron ricos de repente.*", "*Devinieron ricos.*"),
    Q(DEV("Il est devenu égoïste."), "*Se volvió egoísta.*", "*Se puso egoísta.*", "*Se hizo egoísta por trabajo.*", "*Devenía egoísta.*"),
])
lot("gen", "Exprimer ses sentiments : *me alegro de* (je me réjouis), *me da pena* (ça me fait de la peine), *tengo ganas de* (j'ai envie de), *me da vergüenza* (j'ai honte), *estoy harto* (j'en ai marre).", [
    Q(SENS("Estoy harto."), "J'en ai marre.", "Je suis rassasié.", "Je suis fatigué de manger.", "Je suis heureux."),
    Q(SENS("Me da vergüenza."), "J'ai honte.", "Ça me venge.", "J'ai peur.", "Ça me donne envie."),
    Q(SENS("Tengo ganas de verte."), "J'ai envie de te voir.", "J'ai gagné de te voir.", "Je dois te voir.", "J'ai peur de te voir."),
    Q(SENS("Me alegro de que vengas."), "Je suis content que tu viennes.", "Je suis triste que tu viennes.", "J'espère que tu viendras.", "Je t'invite à venir."),
    Q(SENS("Me da pena."), "Ça me fait de la peine.", "Ça me fait mal.", "Ça me donne de la peine au travail.", "Ça me fait rire."),
    Q(SENS("Estoy agobiado."), "Je suis débordé.", "Je suis agacé par un chien.", "Je suis ravi.", "Je suis en avance."),
    Q(SENS("Me siento solo."), "Je me sens seul.", "Je m'assieds seul.", "Je suis le seul.", "Je me sens bien."),
    Q(SENS("¡Qué ilusión!"), "Quelle joie !", "Quelle illusion !", "Quelle déception !", "Quelle surprise désagréable !"),
])
lot("gen", "Le portrait physique : *el pelo rizado / liso* (cheveux frisés / raides), *las pecas* (taches de rousseur), *la barba* (barbe), *el bigote* (moustache), *las arrugas* (rides).", [
    Q(QE("el pelo rizado"), "les cheveux frisés", "les cheveux raides", "les cheveux rasés", "les cheveux roux"),
    Q(QE("las pecas"), "les taches de rousseur", "les poches sous les yeux", "les péchés", "les cils"),
    Q(QE("las arrugas"), "les rides", "les rues", "les cicatrices", "les grains de beauté"),
    Q(QE("el bigote"), "la moustache", "la barbe", "le bigoudi", "le sourcil"),
    Q(QE("calvo"), "chauve", "calme", "chaud", "barbu"),
    Q(QE("el pelo liso"), "les cheveux raides", "les cheveux lisses et frisés", "les cheveux bouclés", "les cheveux longs"),
    Q(QE("las cejas"), "les sourcils", "les cils", "les joues", "les lèvres"),
    Q(QE("de estatura media"), "de taille moyenne", "d'âge moyen", "de poids moyen", "de niveau moyen"),
])
lot("gen", "Traduire « on » : *se* + verbe (*se dice*), la 3e personne du pluriel (*dicen que*), *uno* (*uno nunca sabe*) ou *nosotros* (*en casa comemos a las dos*).", [
    Q(BT("On dit que les jeunes ne lisent plus."), "*Dicen que los jóvenes ya no leen.*", "*On dice que los jóvenes no leen más.*", "*Se dicen que los jóvenes no leen.*", "*Dice que los jóvenes ya no leen.*"),
    Q(BT("On ne sait jamais."), "*Uno nunca sabe.*", "*On nunca sabe.*", "*No se sabe nunca de.*", "*Sabemos nunca.*"),
    Q(BT("Chez moi, on mange à 14 h."), "*En casa comemos a las dos.*", "*En casa se come a dos.*", "*En casa on come a las dos.*", "*En casa comen a las catorce de la tarde.*"),
    Q(BT("On vend des maisons."), "*Se venden casas.*", "*Se vende casas.*", "*On venden casas.*", "*Venden se casas.*"),
    Q(BT("Ici, on vit bien."), "*Aquí se vive bien.*", "*Aquí se viven bien.*", "*Aquí on vive bien.*", "*Aquí vive bien uno de.*"),
    Q(BT("On m'a volé mon téléphone."), "*Me han robado el móvil.*", "*Se me ha robado el móvil.*", "*On me ha robado el móvil.*", "*Me ha robado el móvil.*"),
    Q(BT("On frappe à la porte."), "*Llaman a la puerta.*", "*Se llama a la puerta.*", "*On llama a la puerta.*", "*Llama a la puerta uno.*"),
    Q(BT("On peut entrer ?"), "*¿Se puede entrar?*", "*¿Puede entrar?*", "*¿On puede entrar?*", "*¿Se pueden entrar?*"),
])

# ============================================================ VILLE, VILLAGE ET QUARTIER
lot("vil", "La ville : *el barrio* (le quartier), *las afueras* (la périphérie), *el casco antiguo* (la vieille ville), *el rascacielos* (le gratte-ciel), *el atasco* (l'embouteillage).", [
    Q(QE("el barrio"), "le quartier", "la barrière", "le baril", "le bar"),
    Q(QE("las afueras"), "la périphérie", "les affaires", "le dehors d'une maison", "les foires"),
    Q(QE("el casco antiguo"), "la vieille ville", "le vieux casque", "le château fort", "l'ancien quartier d'affaires"),
    Q(QE("el rascacielos"), "le gratte-ciel", "l'antenne", "le ciel couvert", "le raz-de-marée"),
    Q(QE("el atasco"), "l'embouteillage", "l'attaque", "l'accident", "le parking"),
    Q(QE("la acera"), "le trottoir", "l'acier", "la rue piétonne", "le carrefour"),
    Q(QE("el semáforo"), "le feu de circulation", "le sémaphore du port", "le panneau stop", "le rond-point"),
    Q(QE("los vecinos"), "les voisins", "les vices", "les habitants du village voisin uniquement", "les vecteurs"),
])
lot("vil", "Le village et la campagne : *el pueblo* (le village), *el campo* (la campagne), *la granja* (la ferme), *el campesino* (le paysan), *la despoblación* (l'exode rural).", [
    Q(QE("el pueblo"), "le village", "le peuple uniquement", "la population", "la place publique"),
    Q(QE("el campo"), "la campagne", "le camp militaire uniquement", "le champion", "la cabane"),
    Q(QE("la granja"), "la ferme", "la grange uniquement", "la grenade", "la grande ville"),
    Q(QE("el campesino"), "le paysan", "le campeur", "le champion", "le cuisinier"),
    Q(QE("la España vaciada"), "l'Espagne rurale qui se vide", "l'Espagne en vacances", "l'Espagne désertique du sud", "l'Espagne des villes"),
    Q(QE("la cosecha"), "la récolte", "la cuisine", "la côte", "la chose"),
    Q(QE("el huerto"), "le potager", "le verger d'agrumes uniquement", "la colline", "le hangar"),
    Q(QE("el rebaño"), "le troupeau", "le ruban", "la rebelle", "la rivière"),
])
VC = lambda es: f"Quel est l'avantage ou l'inconvénient exprimé : « *{es}* » ?"
lot("vil", "Comparer la ville et la campagne : *hay más oportunidades*, *la vida es más tranquila*, *hay mucho ruido*, *el transporte público*, *el aire puro*.", [
    Q(SENS("En la ciudad hay más oportunidades de trabajo."), "En ville, il y a plus d'offres de travail.", "En ville, il y a moins de travail.", "En ville, on travaille plus.", "En ville, il y a plus de chômage."),
    Q(SENS("En el campo la vida es más tranquila."), "À la campagne, la vie est plus calme.", "À la campagne, la vie est plus chère.", "À la campagne, la vie est plus triste.", "Dans le camp, la vie est tranquille."),
    Q(SENS("Hay demasiado ruido."), "Il y a trop de bruit.", "Il y a trop de rues.", "Il y a trop de ruines.", "Il n'y a pas assez de bruit."),
    Q(SENS("El aire está contaminado."), "L'air est pollué.", "L'air est pur.", "L'air est chaud.", "L'air est humide."),
    Q(SENS("Faltan servicios en los pueblos."), "Il manque des services dans les villages.", "Les villages ont trop de services.", "Les services sont faux dans les villages.", "Les villages manquent de serviettes."),
    Q(SENS("Los alquileres son muy caros."), "Les loyers sont très chers.", "Les locations de voiture sont chères.", "Les achats sont très chers.", "Les alcools sont très chers."),
    Q(SENS("Se tarda mucho en llegar al centro."), "On met longtemps pour arriver au centre.", "On arrive tard au centre.", "Le centre ferme tard.", "On arrive vite au centre."),
    Q(SENS("Todo el mundo se conoce."), "Tout le monde se connaît.", "Tout le monde est connu.", "Le monde entier connaît le village.", "Personne ne se connaît."),
])
lot("vil", "Le logement : *el piso* (l'appartement), *el alquiler* (le loyer), *el inquilino* (le locataire), *compartir piso* (être en colocation), *la vivienda* (le logement).", [
    Q(QE("el piso"), "l'appartement (ou l'étage)", "la piscine", "le pied", "la piste"),
    Q(QE("el alquiler"), "le loyer", "l'alcool", "l'algue", "l'achat"),
    Q(QE("el inquilino"), "le locataire", "le propriétaire", "l'inquisiteur", "l'invité"),
    Q(QE("compartir piso"), "être en colocation", "partager un étage avec un voisin", "comparer des appartements", "acheter un appartement"),
    Q(QE("la vivienda"), "le logement", "la viande", "la vie", "la vitrine"),
    Q(QE("el ascensor"), "l'ascenseur", "l'escalier", "l'escalator", "l'ascension"),
    Q(QE("el portero"), "le gardien d'immeuble", "le porteur", "la porte", "le facteur"),
    Q(QE("una chabola"), "un bidonville / une baraque", "un chalet", "une cabane de plage", "une maison de luxe"),
])
lot("vil", "Exprimer la cause : *porque* (parce que), *como* en tête de phrase (comme), *ya que / puesto que* (puisque), *debido a* (en raison de), *gracias a* (grâce à).", [
    Q(CP("… vivo lejos, tomo el autobús."), "*Como*", "*Porque*", "*Para*", "*Pero*"),
    Q(CP("No salgo … llueve."), "*porque*", "*como*", "*para que*", "*aunque*"),
    Q(CP("… a la crisis, muchos jóvenes emigran."), "*Debido*", "*Gracias*", "*Porque*", "*Como*"),
    Q(CP("… que estás aquí, ayúdame."), "*Ya*", "*Como*", "*Porque*", "*Aunque*"),
    Q(CP("Aprobé … a tu ayuda."), "*gracias*", "*debido*", "*porque*", "*como*"),
    Q(CP("… que no tienes coche, te llevo yo."), "*Puesto*", "*Como*", "*Porque*", "*Para*"),
    Q(CP("Se mudaron al campo … el ruido."), "*por*", "*para*", "*como*", "*ya*"),
    Q(CP("… era tarde, nos fuimos."), "*Como*", "*Porque*", "*Para*", "*Pues que*"),
])
lot("vil", "Exprimer l'opposition : *pero* (mais), *sin embargo* (cependant), *aunque* (bien que, même si), *en cambio* (en revanche), *sino* (mais, après une négation).", [
    Q(CP("No vivo en Madrid … en Sevilla."), "*sino*", "*pero*", "*aunque*", "*sin embargo*"),
    Q(CP("Me gusta la ciudad, … prefiero el campo."), "*pero*", "*sino*", "*aunque no*", "*porque*"),
    Q(CP("… hace frío, salgo a correr."), "*Aunque*", "*Sino*", "*Pero*", "*Porque*"),
    Q(CP("Mi hermano es alto; yo, en …, soy bajo."), "*cambio*", "*embargo*", "*contra*", "*vez*"),
    Q(CP("Es caro; sin …, lo compro."), "*embargo*", "*cambio*", "*duda*", "*aunque*"),
    Q(CP("No es mi primo … mi hermano."), "*sino*", "*pero*", "*sin embargo*", "*aunque*"),
    Q(CP("Estudié mucho, … no aprobé."), "*pero*", "*sino*", "*aunque no*", "*porque*"),
    Q(CP("… viva lejos, vendré a tu fiesta."), "*Aunque*", "*Sino*", "*Pero*", "*Como*"),
])
lot("vil", "Les commerces et services : *el ayuntamiento* (la mairie), *el ambulatorio / centro de salud* (centre médical), *correos* (la poste), *la ferretería* (la quincaillerie), *la papelería*.", [
    Q(QE("correos"), "la poste", "les courriels", "les cours", "le coureur"),
    Q(QE("la ferretería"), "la quincaillerie", "la ferronnerie d'art uniquement", "la ferme", "la boucherie"),
    Q(QE("la papelería"), "la papeterie", "le papier peint", "la boulangerie", "la librairie"),
    Q(QE("el centro de salud"), "le centre médical", "le centre de loisirs", "le salon de beauté", "le centre-ville"),
    Q(QE("la frutería"), "le marchand de fruits", "la friterie", "le marché couvert", "la fromagerie"),
    Q(QE("la carnicería"), "la boucherie", "le carnaval", "la charcuterie fine", "la carrosserie"),
    Q(QE("la peluquería"), "le salon de coiffure", "la peluche", "la pelouse", "la pâtisserie"),
    Q(QE("el polideportivo"), "le complexe sportif", "le commissariat", "le centre polyvalent", "le policier"),
])
lot("vil", "Traduis mot à mot puis vérifie le sens : les temps (présent, passé, futur) et les personnes doivent correspondre.", [
    Q(BT("J'ai grandi dans un petit village."), "*Crecí en un pueblo pequeño.*", "*Creé en un pueblo pequeño.*", "*Crezco en un pueblo pequeño.*", "*Crecí en una ciudad grande.*"),
    Q(BT("Mon quartier a beaucoup changé."), "*Mi barrio ha cambiado mucho.*", "*Mi barrio ha cambiado muy.*", "*Mi barrio es cambiado mucho.*", "*Mi barrio cambiará mucho.*"),
    Q(BT("Il y a de moins en moins d'habitants."), "*Hay cada vez menos habitantes.*", "*Hay más y más habitantes.*", "*Hay de menos en menos habitantes.*", "*Hay cada vez más habitaciones.*"),
    Q(BT("Les jeunes partent vers les villes."), "*Los jóvenes se van a las ciudades.*", "*Los jóvenes parten las ciudades.*", "*Los jóvenes vienen de las ciudades.*", "*Los jóvenes se van al campo.*"),
    Q(BT("J'aimerais vivre au bord de la mer."), "*Me gustaría vivir a orillas del mar.*", "*Me gusta vivir al borde de la madre.*", "*Me gustaría vivir en la mar de bien.*", "*Me gustaría vivir en la montaña.*"),
    Q(BT("La vieille ville est piétonne."), "*El casco antiguo es peatonal.*", "*La ciudad vieja es peatón.*", "*El casco antiguo está paseando.*", "*La ciudad antigua es de coches.*"),
    Q(BT("Il faut améliorer les transports."), "*Hay que mejorar el transporte.*", "*Hay que mejor el transporte.*", "*Tiene que mejorar el transporte de.*", "*Hay que empeorar el transporte.*"),
    Q(BT("Nous avons déménagé l'an dernier."), "*Nos mudamos el año pasado.*", "*Nos movimos el año pasado.*", "*Mudamos el año pasado de casa de.*", "*Nos mudaremos el año que viene.*"),
])

# ============================================================ LE MONDE DU TRAVAIL
lot("tra", "Le travail : *el empleo* (l'emploi), *el paro* (le chômage), *el sueldo* (le salaire), *la empresa* (l'entreprise), *contratar* (embaucher), *despedir* (licencier).", [
    Q(QE("el paro"), "le chômage", "la parade", "la pause", "la paire"),
    Q(QE("el sueldo"), "le salaire", "le sol", "le solde", "le sommeil"),
    Q(QE("la empresa"), "l'entreprise", "l'empreinte", "l'emprise", "l'impression"),
    Q(QE("contratar"), "embaucher", "contrarier", "contracter un rhume", "contester"),
    Q(QE("despedir"), "licencier", "dépenser", "dépecer", "prendre la poussière"),
    Q(QE("el jefe"), "le chef", "le juge", "le gérant de la boutique uniquement", "le collègue"),
    Q(QE("el horario"), "l'horaire", "l'horreur", "l'horloge", "l'honoraire"),
    Q(QE("la huelga"), "la grève", "la houle", "le jeu", "le bruit"),
])
lot("tra", "Chercher un emploi : *el currículum*, *la entrevista de trabajo* (l'entretien d'embauche), *la carta de presentación* (lettre de motivation), *las prácticas* (le stage), *solicitar* (postuler).", [
    Q(QE("la entrevista de trabajo"), "l'entretien d'embauche", "l'entrevue secrète", "le contrat de travail", "la fiche de paie"),
    Q(QE("las prácticas"), "le stage", "les pratiques religieuses", "les exercices de maths", "les règles"),
    Q(QE("solicitar un puesto"), "postuler à un poste", "solliciter un poste de police", "quitter un poste", "occuper un poste"),
    Q(QE("la carta de presentación"), "la lettre de motivation", "la carte de visite", "le menu du restaurant", "la carte d'identité"),
    Q(QE("la experiencia laboral"), "l'expérience professionnelle", "l'expérience de laboratoire", "le travail scolaire", "l'expérience de la vie"),
    Q(QE("un trabajo a tiempo parcial"), "un travail à temps partiel", "un travail temporaire mal payé", "un travail partiel de vacances", "un travail à plein temps"),
    Q(QE("el contrato indefinido"), "le CDI", "le contrat indéfini et flou", "le CDD", "le contrat d'intérim"),
    Q(QE("buscar trabajo"), "chercher du travail", "trouver du travail", "quitter son travail", "faire son travail"),
])
lot("tra", "Les qualités professionnelles : *responsable*, *puntual* (ponctuel), *trabajador* (travailleur), *creativo*, *saber trabajar en equipo* (savoir travailler en équipe), *el don de gentes* (le sens du contact).", [
    Q(QE("ser puntual"), "être ponctuel", "être pointilleux", "être ponctuellement absent", "être poli"),
    Q(QE("saber trabajar en equipo"), "savoir travailler en équipe", "savoir équiper un travail", "travailler seul", "savoir jouer au foot"),
    Q(QE("tener don de gentes"), "avoir le sens du contact", "faire des dons aux gens", "être gentil", "avoir beaucoup de gens chez soi"),
    Q(QE("ser trabajador"), "être travailleur", "être un travailleur sans emploi", "être fatigué", "être traître"),
    Q(QE("ser resolutivo"), "savoir résoudre les problèmes", "être résolument contre", "être rebelle", "être reposant"),
    Q(QE("tener iniciativa"), "avoir de l'initiative", "être initié", "avoir des initiales", "être inactif"),
    Q(QE("ser exigente"), "être exigeant", "être exigu", "être excellent", "être existentiel"),
    Q(QE("dominar idiomas"), "maîtriser des langues", "dominer les idiots", "enseigner les langues", "traduire des livres"),
])
lot("tra", "Les métiers (suite) : *el fontanero* (plombier), *el abogado* (avocat), *el arquitecto*, *el agricultor*, *el funcionario* (fonctionnaire), *el autónomo* (indépendant).", [
    Q(QE("el fontanero"), "le plombier", "le fontainier de jardin", "le pompier", "le fondeur"),
    Q(QE("el funcionario"), "le fonctionnaire", "le fonctionnement", "le fondateur", "le banquier"),
    Q(QE("el autónomo"), "le travailleur indépendant", "l'automobiliste", "le robot", "l'auteur"),
    Q(QE("el agricultor"), "l'agriculteur", "l'aiguilleur", "l'agent", "le jardinier municipal"),
    Q(QE("el dependiente"), "le vendeur", "la personne dépendante", "le dépensier", "le dentiste"),
    Q(QE("el cartero"), "le facteur", "le cartographe", "le cartier", "le caissier"),
    Q(QE("el carpintero"), "le menuisier", "le charpentier de marine uniquement", "le carreleur", "le carrossier"),
    Q(QE("la azafata"), "l'hôtesse de l'air", "la secrétaire", "l'assistante", "la serveuse"),
])
lot("tra", "L'obligation et le conseil : *deber* + infinitif (devoir moral), *tener que* (obligation), *hay que* (impersonnel), *es necesario* / *conviene* + infinitif.", [
    Q(BT("Tu devrais travailler plus."), "*Deberías trabajar más.*", "*Debes de trabajar más mañana.*", "*Tienes trabajar más.*", "*Deberás trabajar más de.*"),
    Q(BT("Il faut être ponctuel."), "*Hay que ser puntual.*", "*Hay ser puntual.*", "*Tiene que es puntual.*", "*Es que ser puntual.*"),
    Q(BT("Je dois envoyer mon CV."), "*Tengo que enviar mi currículum.*", "*Tengo enviar mi currículum.*", "*Hay que envío mi currículum.*", "*Debo que enviar mi currículum.*"),
    Q(BT("Il vaut mieux se préparer."), "*Conviene prepararse.*", "*Conviene se preparar.*", "*Vale más se prepara.*", "*Es mejor que prepararse de.*"),
    Q(BT("Nous devons respecter les horaires."), "*Debemos respetar los horarios.*", "*Debemos de respetamos los horarios.*", "*Tenemos respetar los horarios.*", "*Hay que respetamos los horarios.*"),
    Q(BT("Il est nécessaire d'apprendre des langues."), "*Es necesario aprender idiomas.*", "*Es necesario de aprender idiomas.*", "*Necesita que aprender idiomas.*", "*Es necesaria aprender idiomas.*"),
    Q(BT("Vous ne devez pas arriver en retard."), "*No debéis llegar tarde.*", "*No debéis llegáis tarde.*", "*No tenéis llegar tarde.*", "*No hay que llegáis tarde.*"),
    Q(BT("On doit porter un uniforme."), "*Hay que llevar uniforme.*", "*On debe llevar uniforme.*", "*Se debe de lleva uniforme.*", "*Hay llevar uniforme.*"),
])
lot("tra", "L'entretien d'embauche : questions fréquentes au vouvoiement (*usted*) : *¿Por qué quiere trabajar aquí?*, *¿Cuáles son sus puntos fuertes?*", [
    Q(SENS("¿Por qué quiere trabajar con nosotros?"), "Pourquoi voulez-vous travailler avec nous ?", "Pourquoi voulons-nous travailler ?", "Pourquoi travaillez-vous ici ?", "Quand voulez-vous commencer ?"),
    Q(SENS("¿Cuáles son sus puntos fuertes?"), "Quels sont vos points forts ?", "Quels sont vos points faibles ?", "Combien de points avez-vous ?", "Où sont vos ponts ?"),
    Q(SENS("¿Tiene experiencia?"), "Avez-vous de l'expérience ?", "As-tu fait une expérience ?", "A-t-il de l'expérience ?", "Avez-vous un diplôme ?"),
    Q(SENS("¿Cuándo puede empezar?"), "Quand pouvez-vous commencer ?", "Quand avez-vous commencé ?", "Combien voulez-vous gagner ?", "Pouvez-vous commencer maintenant ?"),
    Q(SENS("Le llamaremos la semana que viene."), "Nous vous appellerons la semaine prochaine.", "Nous l'avons appelé la semaine dernière.", "Appelez-nous la semaine prochaine.", "Il vous appellera cette semaine."),
    Q(SENS("¿Cuánto quiere ganar?"), "Combien voulez-vous gagner ?", "Combien voulez-vous dépenser ?", "Combien de temps voulez-vous rester ?", "Voulez-vous gagner ?"),
    Q(SENS("Siéntese, por favor."), "Asseyez-vous, s'il vous plaît.", "Assieds-toi, s'il te plaît.", "Levez-vous, s'il vous plaît.", "Sentez, s'il vous plaît."),
    Q(SENS("Me considero una persona responsable."), "Je me considère comme une personne responsable.", "Je considère les personnes responsables.", "On me considère comme responsable.", "Je cherche une personne responsable."),
])
lot("tra", "L'avenir du travail : *el teletrabajo* (télétravail), *la inteligencia artificial*, *la precariedad* (la précarité), *los trabajos basura* (petits boulots mal payés), *la conciliación* (équilibre vie pro / vie perso).", [
    Q(QE("el teletrabajo"), "le télétravail", "le travail à la télévision", "le téléphone de bureau", "le travail lointain à l'étranger"),
    Q(QE("la precariedad"), "la précarité", "la précision", "la prière", "la priorité"),
    Q(QE("un trabajo basura"), "un petit boulot mal payé", "un travail de ramassage des ordures uniquement", "un travail bien payé", "un travail de bureau"),
    Q(QE("la conciliación laboral"), "l'équilibre entre vie professionnelle et vie privée", "la réconciliation entre collègues", "le conseil des prud'hommes", "la réunion de travail"),
    Q(QE("la inteligencia artificial"), "l'intelligence artificielle", "l'intelligence d'un artiste", "l'intelligence naturelle", "l'art intelligent"),
    Q(QE("la jornada laboral"), "la journée de travail", "le journal du travail", "le jour férié", "la semaine de travail"),
    Q(QE("los mileuristas"), "ceux qui gagnent environ mille euros par mois", "les millionnaires", "les militaires", "ceux qui ont mille amis"),
    Q(QE("el emprendedor"), "l'entrepreneur", "l'emprunteur", "l'employé", "l'empereur"),
])
lot("tra", "*Llevar* + durée + gérondif (cela fait… que), *seguir* + gérondif (continuer à), *ir* + gérondif (progressivement), *acabar* + gérondif (finir par).", [
    Q(TR("Cela fait deux ans qu'il travaille ici."), "*Lleva dos años trabajando aquí.*", "*Lleva dos años trabajar aquí.*", "*Hace dos años trabajó aquí.*", "*Está dos años trabajando aquí.*"),
    Q(TR("Elle continue à chercher du travail."), "*Sigue buscando trabajo.*", "*Sigue a buscar trabajo.*", "*Continúa de buscar trabajo.*", "*Lleva buscar trabajo.*"),
    Q(TR("Peu à peu, le village se vide."), "*El pueblo se va vaciando.*", "*El pueblo va a vaciarse ayer.*", "*El pueblo sigue vaciado.*", "*El pueblo se vacía poco poco.*"),
    Q(TR("Il a fini par accepter."), "*Acabó aceptando.*", "*Acabó de aceptar.*", "*Terminó a aceptar.*", "*Acabó aceptar.*"),
    Q(TR("Nous attendons depuis une heure."), "*Llevamos una hora esperando.*", "*Llevamos una hora esperar.*", "*Esperamos hace una hora.*", "*Estamos una hora esperando.*"),
    Q(TR("Tu continues à étudier ?"), "*¿Sigues estudiando?*", "*¿Sigues a estudiar?*", "*¿Continúas de estudiar?*", "*¿Llevas estudiar?*"),
    Q(TR("Les prix augmentent peu à peu."), "*Los precios van subiendo.*", "*Los precios van a subir ayer.*", "*Los precios siguen subir.*", "*Los precios suben poco poco.*"),
    Q(TR("Cela fait trois mois que je cherche."), "*Llevo tres meses buscando.*", "*Llevo tres meses buscar.*", "*Hace tres meses busqué.*", "*Estoy tres meses buscando.*"),
])

# ============================================================ SUBJONCTIF ET CONDITIONS
SB = lambda v, s: f"Conjugue *{v}* au subjonctif présent avec « *{s}* »."
lot("sub", "Subjonctif présent : les verbes en *-ar* prennent un *e* (*hable, hables…*), les verbes en *-er/-ir* un *a* (*coma, viva…*). On part de la 1re personne du présent : *tengo → tenga*.", [
    Q(SB("hablar", "yo"), "*hable*", "*hablo*", "*habla*", "*hablara*"),
    Q(SB("comer", "tú"), "*comas*", "*comes*", "*comías*", "*comieras*"),
    Q(SB("vivir", "ella"), "*viva*", "*vive*", "*vivía*", "*vivió*"),
    Q(SB("tener", "yo"), "*tenga*", "*tiene*", "*tena*", "*tuviera*"),
    Q(SB("hacer", "nosotros"), "*hagamos*", "*hacemos*", "*hacamos*", "*hiciéramos*"),
    Q(SB("decir", "ellos"), "*digan*", "*dicen*", "*decan*", "*dijeran*"),
    Q(SB("poder", "tú"), "*puedas*", "*puedes*", "*podas*", "*pudieras*"),
    Q(SB("salir", "vosotros"), "*salgáis*", "*salís*", "*saláis*", "*salierais*"),
])
lot("sub", "Subjonctifs irréguliers à connaître : *ser → sea*, *ir → vaya*, *estar → esté*, *saber → sepa*, *haber → haya*, *dar → dé*, *ver → vea*.", [
    Q(SB("ser", "yo"), "*sea*", "*soy*", "*sia*", "*fuera*"),
    Q(SB("ir", "tú"), "*vayas*", "*vas*", "*ias*", "*fueras*"),
    Q(SB("estar", "él"), "*esté*", "*está*", "*esta*", "*estuviera*"),
    Q(SB("saber", "nosotros"), "*sepamos*", "*sabemos*", "*sabamos*", "*supiéramos*"),
    Q(SB("haber", "ella"), "*haya*", "*ha*", "*habe*", "*hubiera*"),
    Q(SB("dar", "yo"), "*dé*", "*doy*", "*da*", "*diera*"),
    Q(SB("ver", "ellos"), "*vean*", "*ven*", "*vian*", "*vieran*"),
    Q(SB("querer", "tú"), "*quieras*", "*quieres*", "*queras*", "*quisieras*"),
])
SI = lambda es: f"Indicatif ou subjonctif ? Complète : « *{es}* »"
lot("sub", "Subjonctif après un souhait, un ordre, un sentiment ou un doute (*quiero que, espero que, me alegra que, no creo que*) ; indicatif après une certitude (*creo que, sé que, es verdad que*).", [
    Q(SI("Quiero que (tú) … conmigo. (venir)"), "*vengas*", "*vienes*", "*venir*", "*vendrás*"),
    Q(SI("Creo que mañana … (llover)"), "*lloverá*", "*llueva*", "*lloviera*", "*llover*"),
    Q(SI("No creo que … razón. (tener, él)"), "*tenga*", "*tiene*", "*tendrá*", "*tener*"),
    Q(SI("Espero que (vosotros) … bien. (estar)"), "*estéis*", "*estáis*", "*estar*", "*estaréis*"),
    Q(SI("Sé que (tú) … la verdad. (decir)"), "*dices*", "*digas*", "*dijeras*", "*decir*"),
    Q(SI("Me alegra que (ella) … aquí. (estar)"), "*esté*", "*está*", "*estará*", "*estar*"),
    Q(SI("Es verdad que el clima … (cambiar)"), "*cambia*", "*cambie*", "*cambiara*", "*cambiar*"),
    Q(SI("Te pido que me … (ayudar, tú)"), "*ayudes*", "*ayudas*", "*ayudarás*", "*ayudar*"),
])
lot("sub", "Subjonctif après *para que* (pour que), *antes de que* (avant que), *sin que* (sans que), *cuando* + futur, *ojalá* (pourvu que), *quizás* (peut-être).", [
    Q(CP("Te lo explico para que lo … (entender, tú)"), "*entiendas*", "*entiendes*", "*entender*", "*entenderás*"),
    Q(CP("Ojalá … buen tiempo. (hacer)"), "*haga*", "*hace*", "*hará*", "*hacer*"),
    Q(CP("Cuando … mayor, viajaré. (ser, yo)"), "*sea*", "*soy*", "*seré*", "*fui*"),
    Q(CP("Sal antes de que … (llover)"), "*llueva*", "*llueve*", "*lloverá*", "*llovió*"),
    Q(CP("Se fue sin que nadie lo … (ver)"), "*viera*", "*ve*", "*vio*", "*verá*"),
    Q(CP("Cuando … a casa, te escribiré. (llegar, yo)"), "*llegue*", "*llego*", "*llegaré*", "*llegué*"),
    Q(CP("Habla más alto para que te … (oír, ellos)"), "*oigan*", "*oyen*", "*oirán*", "*oír*"),
    Q(CP("Ojalá … la lotería. (ganar, nosotros)"), "*ganemos*", "*ganamos*", "*ganaremos*", "*ganar*"),
])
IS = lambda v, s: f"Conjugue *{v}* au subjonctif imparfait avec « *{s}* »."
lot("sub", "Subjonctif imparfait : on part du prétérit à la 3e personne du pluriel (*hablaron, tuvieron*), on enlève *-ron* et on ajoute *-ra, -ras, -ra, -ramos, -rais, -ran*.", [
    Q(IS("hablar", "yo"), "*hablara*", "*hablaría*", "*hablaba*", "*hable*"),
    Q(IS("tener", "tú"), "*tuvieras*", "*tendrías*", "*tenías*", "*tengas*"),
    Q(IS("ser", "él"), "*fuera*", "*sería*", "*era*", "*sea*"),
    Q(IS("poder", "nosotros"), "*pudiéramos*", "*podríamos*", "*podíamos*", "*podamos*"),
    Q(IS("hacer", "ellos"), "*hicieran*", "*harían*", "*hacían*", "*hagan*"),
    Q(IS("vivir", "yo"), "*viviera*", "*viviría*", "*vivía*", "*viva*"),
    Q(IS("decir", "vosotros"), "*dijerais*", "*diríais*", "*decíais*", "*digáis*"),
    Q(IS("estar", "ella"), "*estuviera*", "*estaría*", "*estaba*", "*esté*"),
])
lot("sub", "L'hypothèse : *si* + subjonctif imparfait → conditionnel (*si tuviera dinero, viajaría*). Jamais de conditionnel ni de subjonctif présent après *si* !", [
    Q(CP("Si … dinero, viajaría. (tener, yo)"), "*tuviera*", "*tendría*", "*tenga*", "*tengo*"),
    Q(CP("Si fuera rico, … una casa. (comprar, yo)"), "*compraría*", "*comprara*", "*compre*", "*compraré*"),
    Q(CP("Si … tiempo, te ayudaría. (tener, yo)"), "*tuviera*", "*tendría*", "*tenga*", "*tuve*"),
    Q(CP("Si pudieras, ¿qué …? (hacer, tú)"), "*harías*", "*hicieras*", "*hagas*", "*harás*"),
    Q(CP("Si … en Madrid, iríamos al Prado. (estar, nosotros)"), "*estuviéramos*", "*estaríamos*", "*estemos*", "*estamos*"),
    Q(CP("Si hablaras español, … más amigos. (tener)"), "*tendrías*", "*tuvieras*", "*tengas*", "*tienes*"),
    Q(CP("Si … presidente, cambiaría muchas cosas. (ser, yo)"), "*fuera*", "*sería*", "*sea*", "*soy*"),
    Q(CP("Si llueve mañana, no … (salir, nosotros)"), "*saldremos*", "*saliéramos*", "*salgamos*", "*saldríamos*"),
])
CC = lambda es: f"Concordance des temps : complète « *{es}* »"
lot("sub", "Concordance des temps : verbe principal au présent ou au futur → subjonctif présent ; au passé ou au conditionnel → subjonctif imparfait (*quería que vinieras*).", [
    Q(CC("Quiero que vengas. → Quería que …"), "*vinieras*", "*vengas*", "*vendrías*", "*venías*"),
    Q(CC("Me pide que estudie. → Me pidió que …"), "*estudiara*", "*estudie*", "*estudiaría*", "*estudiaba*"),
    Q(CC("Es necesario que salgamos. → Era necesario que …"), "*saliéramos*", "*salgamos*", "*saldríamos*", "*salíamos*"),
    Q(CC("Espero que lo sepas. → Esperaba que lo …"), "*supieras*", "*sepas*", "*sabrías*", "*sabías*"),
    Q(CC("Me gustaría que me … (llamar, tú)"), "*llamaras*", "*llames*", "*llamarías*", "*llamas*"),
    Q(CC("Te dije que … la puerta. (cerrar, tú)"), "*cerraras*", "*cierres*", "*cerrarías*", "*cerrabas*"),
    Q(CC("Prefiero que no … (fumar, vosotros)"), "*fuméis*", "*fumarais*", "*fumáis*", "*fumaríais*"),
    Q(CC("No creía que … tan tarde. (ser)"), "*fuera*", "*sea*", "*es*", "*sería*"),
])
lot("sub", "*Aunque* + indicatif = bien que (fait réel) ; *aunque* + subjonctif = même si (hypothèse). *Como si* (comme si) + subjonctif imparfait.", [
    Q(SENS("Aunque llueve, salgo."), "Bien qu'il pleuve, je sors.", "Même s'il pleuvait, je sortirais.", "S'il pleut, je ne sors pas.", "Il pleut, donc je sors."),
    Q(SENS("Aunque llueva, saldré."), "Même s'il pleut, je sortirai.", "Bien qu'il pleuve, je suis sorti.", "S'il pleut, je ne sortirai pas.", "Il pleut et je sors."),
    Q(SENS("Habla como si fuera el jefe."), "Il parle comme s'il était le chef.", "Il parle comme le chef.", "Il parle parce qu'il est le chef.", "Il parlera quand il sera le chef."),
    Q(SENS("Ojalá estuvieras aquí."), "Si seulement tu étais là.", "Pourvu que tu sois là demain.", "Tu étais là, heureusement.", "Tu seras peut-être là."),
    Q(SENS("Quizás venga mañana."), "Il viendra peut-être demain.", "Il est venu peut-être hier.", "Il vient sûrement demain.", "Il ne viendra pas demain."),
    Q(SENS("Por mucho que estudie, no aprueba."), "Il a beau étudier, il ne réussit pas.", "Il étudie beaucoup donc il réussit.", "Il n'étudie pas assez.", "Il étudie pour réussir."),
    Q(SENS("Lo haré cuando tenga tiempo."), "Je le ferai quand j'aurai le temps.", "Je le fais quand j'ai le temps.", "Je l'ai fait quand j'avais le temps.", "Je le ferais si j'avais le temps."),
    Q(SENS("No es que no quiera, es que no puedo."), "Ce n'est pas que je ne veuille pas, c'est que je ne peux pas.", "Je ne veux pas et je ne peux pas.", "Je veux mais je ne sais pas.", "Il ne veut pas parce qu'il ne peut pas."),
])

# ============================================================ GRAMMAIRE ET LANGUE
lot("gra", "Le passé composé (*he hecho*) s'emploie pour une période pas terminée (*hoy, este año, ya, todavía no*) ; le prétérit (*hice*) pour une période terminée (*ayer, en 2010*).", [
    Q(CP("Este año … mucho. (viajar, yo)"), "*he viajado*", "*viajé*", "*viajaba*", "*viajaría*"),
    Q(CP("En 2015 … a Perú. (ir, nosotros)"), "*fuimos*", "*hemos ido*", "*íbamos*", "*iremos*"),
    Q(CP("¿Todavía no … los deberes? (hacer, tú)"), "*has hecho*", "*hiciste*", "*hacías*", "*harías*"),
    Q(CP("Ayer … un libro. (leer, yo)"), "*leí*", "*he leído*", "*leía*", "*leeré*"),
    Q(CP("Esta mañana … tarde. (levantarse, yo)"), "*me he levantado*", "*me levanté anoche*", "*me levantaba*", "*me levantaré*"),
    Q(CP("Cervantes … en 1616. (morir)"), "*murió*", "*ha muerto*", "*moría*", "*morirá*"),
    Q(CP("Ya … la película. (ver, nosotros)"), "*hemos visto*", "*vimos ayer*", "*veíamos*", "*veremos*"),
    Q(CP("El mes pasado … de casa. (mudarse, ellos)"), "*se mudaron*", "*se han mudado*", "*se mudaban*", "*se mudarán*"),
])
PQP = lambda v, s: f"Conjugue *{v}* au plus-que-parfait avec « *{s}* »."
lot("gra", "Plus-que-parfait : *haber* à l'imparfait (*había, habías, había, habíamos, habíais, habían*) + participe passé : *había comido* (j'avais mangé).", [
    Q(PQP("comer", "yo"), "*había comido*", "*he comido*", "*habré comido*", "*hube comer*"),
    Q(PQP("salir", "tú"), "*habías salido*", "*has salido*", "*habrías salido*", "*habías salí*"),
    Q(PQP("ver", "ella"), "*había visto*", "*había veído*", "*ha visto*", "*habría visto*"),
    Q(PQP("llegar", "nosotros"), "*habíamos llegado*", "*hemos llegado*", "*habíamos llegando*", "*habremos llegado*"),
    Q(PQP("hacer", "vosotros"), "*habíais hecho*", "*habíais hacido*", "*habéis hecho*", "*habríais hecho*"),
    Q(PQP("decir", "ellos"), "*habían dicho*", "*habían decido*", "*han dicho*", "*habrían dicho*"),
    Q(PQP("escribir", "yo"), "*había escrito*", "*había escribido*", "*he escrito*", "*habría escrito*"),
    Q(PQP("volver", "él"), "*había vuelto*", "*había volvido*", "*ha vuelto*", "*habrá vuelto*"),
])
DI = lambda es: f"Passe au discours indirect : « *{es}* »"
lot("gra", "Discours indirect au passé : présent → imparfait, futur → conditionnel, prétérit → plus-que-parfait, impératif → subjonctif imparfait (*me dijo que viniera*).", [
    Q(DI("« Tengo hambre. » → Dijo que …"), "*tenía hambre*", "*tiene hambre*", "*tuviera hambre*", "*tendrá hambre*"),
    Q(DI("« Vendré mañana. » → Dijo que …"), "*vendría al día siguiente*", "*vendrá mañana*", "*viniera mañana*", "*venía ayer*"),
    Q(DI("« Ven aquí. » → Me dijo que …"), "*fuera allí*", "*voy aquí*", "*vendría aquí*", "*iba allí*"),
    Q(DI("« Perdí el tren. » → Explicó que …"), "*había perdido el tren*", "*pierde el tren*", "*perdería el tren*", "*perdiera el tren*"),
    Q(DI("« Estoy cansada. » → Dijo que …"), "*estaba cansada*", "*está cansada*", "*estuviera cansada*", "*estaría cansada*"),
    Q(DI("« No habléis. » → Nos pidió que no …"), "*habláramos*", "*hablemos*", "*hablábamos*", "*hablaríamos*"),
    Q(DI("« Iremos a la playa. » → Dijeron que …"), "*irían a la playa*", "*irán a la playa*", "*fueran a la playa*", "*iban a la playa ayer*"),
    Q(DI("« ¿Quieres venir? » → Me preguntó si …"), "*quería venir*", "*quiere venir*", "*quisiera venir*", "*querrá venir*"),
])
lot("gra", "Le gérondif : *-ando* (verbes en *-ar*), *-iendo* (*-er/-ir*). Irréguliers : *leyendo, oyendo, durmiendo, pidiendo, diciendo, yendo*.", [
    Q("Quel est le gérondif de *leer* ?", "*leyendo*", "*leiendo*", "*leendo*", "*leído*"),
    Q("Quel est le gérondif de *dormir* ?", "*durmiendo*", "*dormiendo*", "*duermiendo*", "*dormido*"),
    Q("Quel est le gérondif de *decir* ?", "*diciendo*", "*deciendo*", "*dijiendo*", "*dicho*"),
    Q("Quel est le gérondif de *ir* ?", "*yendo*", "*iendo*", "*vayendo*", "*ido*"),
    Q("Quel est le gérondif de *pedir* ?", "*pidiendo*", "*pediendo*", "*pidando*", "*pedido*"),
    Q("Quel est le gérondif de *oír* ?", "*oyendo*", "*oiendo*", "*oíendo*", "*oído*"),
    Q("Quel est le gérondif de *trabajar* ?", "*trabajando*", "*trabajiendo*", "*trabajendo*", "*trabajado*"),
    Q("Quel est le gérondif de *venir* ?", "*viniendo*", "*veniendo*", "*vengando*", "*venido*"),
])
TL = lambda fr: f"Comment traduire « {fr} » ?"
lot("gra", "Pièges de traduction : « il y a » (temps) = *hace* ; « depuis » = *desde / desde hace* ; « pendant » = *durante* ; « dans » (temps) = *dentro de* ; « ne… que » = *solo*.", [
    Q(TL("il y a dix ans"), "*hace diez años*", "*hay diez años*", "*desde diez años*", "*dentro de diez años*"),
    Q(TL("dans dix ans"), "*dentro de diez años*", "*en diez años después*", "*hace diez años*", "*desde diez años*"),
    Q(TL("depuis 2020"), "*desde 2020*", "*desde hace 2020*", "*hace 2020*", "*durante 2020*"),
    Q(TL("depuis trois jours"), "*desde hace tres días*", "*desde tres días*", "*hace tres días que de*", "*durante tres días ya*"),
    Q(TL("pendant les vacances"), "*durante las vacaciones*", "*mientras las vacaciones*", "*pendiente las vacaciones*", "*desde las vacaciones*"),
    Q(TL("Je n'ai que dix euros."), "*Solo tengo diez euros.*", "*No tengo que diez euros.*", "*Tengo nada más que diez euros de.*", "*No tengo diez euros.*"),
    Q(TL("Il vient d'arriver."), "*Acaba de llegar.*", "*Viene de llegar.*", "*Viene a llegar.*", "*Llega de acabar.*"),
    Q(TL("de plus en plus"), "*cada vez más*", "*de más en más*", "*más y más de*", "*cada más vez*"),
])
lot("gra", "Accents : les mots terminés par une voyelle, *n* ou *s* portent l'accent sur l'avant-dernière syllabe ; sinon sur la dernière. Toute exception porte un accent écrit (*canción, árbol, médico*).", [
    Q("Quel mot est bien accentué ?", "*canción*", "*cancion*", "*cánción*", "*cancíon*"),
    Q("Quel mot est bien accentué ?", "*árbol*", "*arbol*", "*arból*", "*árból*"),
    Q("Quel mot est bien accentué ?", "*médico*", "*medico*", "*medíco*", "*medicó*"),
    Q("Quel mot est bien accentué ?", "*ciudad*", "*ciudád*", "*cíudad*", "*ciúdad*"),
    Q("Quel mot est bien accentué ?", "*fácil*", "*facil*", "*facíl*", "*fácíl*"),
    Q("Quel mot est bien accentué ?", "*examen*", "*exámen*", "*examén*", "*éxamen*"),
    Q("Quel mot est bien accentué ?", "*teléfono*", "*telefono*", "*telefóno*", "*télefono*"),
    Q("Quel mot est bien accentué ?", "*jóvenes*", "*jovenes*", "*jovénes*", "*jovenés*"),
])
lot("gra", "Pronoms personnels après une préposition : *para mí*, *contigo* (avec toi), *conmigo* (avec moi), *sin ti*, *entre tú y yo*.", [
    Q(TR("avec moi"), "*conmigo*", "*con mí*", "*con yo*", "*con me*"),
    Q(TR("avec toi"), "*contigo*", "*con ti*", "*con tú*", "*con te*"),
    Q(TR("pour moi"), "*para mí*", "*para mi*", "*para yo*", "*para me*"),
    Q(TR("sans toi"), "*sin ti*", "*sin tú*", "*sin te*", "*sin tí*"),
    Q(TR("entre toi et moi"), "*entre tú y yo*", "*entre ti y mí*", "*entre te y me*", "*entre tú y mí*"),
    Q(TR("avec lui-même"), "*consigo*", "*con él mismo de*", "*con se*", "*con sí mismo de*"),
    Q(TR("selon moi"), "*según yo*", "*según mí*", "*según me*", "*según mío*"),
    Q(TR("à côté de nous"), "*a nuestro lado*", "*al lado de nos*", "*a lado nosotros*", "*a nos lado*"),
])
lot("gra", "*Ser* + participe = passif (*fue construido por*) ; *estar* + participe = résultat, état (*está cerrado*). Le participe s'accorde avec le sujet.", [
    Q(CP("La Alhambra … construida por los musulmanes."), "*fue*", "*estuvo*", "*ha*", "*hubo*"),
    Q(CP("La tienda … cerrada los domingos."), "*está*", "*es*", "*ha*", "*hay*"),
    Q(CP("El Quijote … escrito por Cervantes."), "*fue*", "*estuvo*", "*había*", "*ha*"),
    Q(CP("Las ventanas … abiertas."), "*están*", "*son*", "*han*", "*hay*"),
    Q(CP("América … descubierta por los europeos en 1492."), "*fue*", "*estuvo*", "*era*", "*ha*"),
    Q(CP("Estoy cansado: la mesa ya … puesta."), "*está*", "*es*", "*ha*", "*hay*"),
    Q(CP("Los ladrones … detenidos por la policía."), "*fueron*", "*estuvieron*", "*han*", "*eran*"),
    Q(CP("El problema ya … resuelto."), "*está*", "*es*", "*ha*", "*hay*"),
])

# ============================================================ LE PASSÉ DANS LE PRÉSENT
lot("cul", "Al-Andalus (711-1492) : présence musulmane en péninsule Ibérique ; Cordoue (Mezquita), Grenade (Alhambra), Séville (Giralda). Coexistence de chrétiens, juifs et musulmans.", [
    Q("Comment s'appelle la péninsule Ibérique sous domination musulmane ?", "*al-Ándalus*", "*Hispania*", "*Castilla*", "*Aragón*"),
    Q("En quelle année les musulmans arrivent-ils dans la péninsule Ibérique ?", "711", "1492", "1212", "476"),
    Q("La *Giralda* de Séville était à l'origine :", "le minaret d'une mosquée", "un phare", "une prison", "un château royal"),
    Q("Au Xe siècle, la grande capitale d'al-Andalus est :", "Cordoue", "Madrid", "Barcelone", "Bilbao"),
    Q("Le mot *Reconquista* désigne :", "la reprise de la péninsule par les royaumes chrétiens", "la conquête de l'Amérique", "la guerre civile", "la colonisation de l'Afrique"),
    Q("Beaucoup de mots espagnols commençant par *al-* (*almohada, azúcar, aceite*) viennent :", "de l'arabe", "du latin", "du grec", "du basque"),
    Q("En 1492, les Rois catholiques expulsent aussi :", "les juifs qui refusent de se convertir", "les Français", "les Portugais", "les Romains"),
    Q("L'expression « Espagne des trois cultures » désigne la coexistence des :", "chrétiens, juifs et musulmans", "Celtes, Romains et Grecs", "Basques, Catalans et Galiciens", "Aztèques, Mayas et Incas"),
])
lot("cul", "La conquête de l'Amérique : Colomb (1492), Cortés et Moctezuma (Mexique, 1519-1521), Pizarro et Atahualpa (Pérou, 1532), Bartolomé de las Casas défend les Indiens.", [
    Q("Quel empereur aztèque a rencontré Hernán Cortés ?", "Moctezuma", "Atahualpa", "Pachacútec", "Cuauhtémoc"),
    Q("Quel empereur inca a été capturé par Pizarro ?", "Atahualpa", "Moctezuma", "Túpac Amaru II", "Huitzilopochtli"),
    Q("Bartolomé de las Casas est connu pour avoir :", "dénoncé les violences faites aux Indiens", "conquis le Pérou", "découvert le Pacifique", "fondé Buenos Aires"),
    Q("La *Malinche* était :", "l'interprète amérindienne de Cortés", "la reine d'Espagne", "une déesse maya", "le bateau de Colomb"),
    Q("Les trois navires de Colomb en 1492 sont la *Pinta*, la *Niña* et la :", "*Santa María*", "*Victoria*", "*Esperanza*", "*Trinidad*"),
    Q("Les Européens ont apporté en Amérique des maladies comme :", "la variole", "le paludisme d'Asie", "la grippe aviaire", "la peste bubonique uniquement"),
    Q("L'Amérique a apporté à l'Europe :", "la pomme de terre, la tomate et le cacao", "le blé, le riz et le café", "la vigne et l'olivier", "le thé et les épices"),
    Q("Le traité de Tordesillas (1494) partage le Nouveau Monde entre l'Espagne et :", "le Portugal", "la France", "l'Angleterre", "les Pays-Bas"),
])
lot("cul", "La mémoire historique en Espagne : guerre civile, dictature, *Ley de Memoria Histórica* (2007), le *Valle de los Caídos* (Cuelgamuros), les fosses communes.", [
    Q("La loi de « mémoire historique » espagnole date de :", "2007", "1975", "1939", "1992"),
    Q("Le monument franquiste du *Valle de los Caídos* a été renommé :", "Cuelgamuros", "Alhambra", "El Escorial", "Montserrat"),
    Q("La *Ley de Memoria Histórica* cherche surtout à :", "reconnaître les victimes de la guerre civile et de la dictature", "fêter la victoire de Franco", "construire des stades", "changer le drapeau"),
    Q("Les restes de Franco ont été retirés du *Valle de los Caídos* en :", "2019", "1975", "1995", "2007"),
    Q("En Espagne, des associations cherchent encore les disparus enterrés dans :", "des fosses communes", "des musées", "des cathédrales", "des châteaux"),
    Q("Le « pacte de l'oubli » après Franco désigne :", "la volonté de ne pas juger le passé pendant la Transition", "un traité avec la France", "une loi sur l'école", "un accord sportif"),
    Q("La ville basque bombardée en 1937 par l'aviation allemande est :", "Guernica", "Bilbao", "Saint-Sébastien", "Vitoria"),
    Q("Les « enfants de la guerre » (*niños de la guerra*) espagnols ont été envoyés notamment :", "en URSS, en France et au Mexique", "en Australie", "au Japon", "en Antarctique"),
])
lot("cul", "Dictatures en Amérique latine : Pinochet (Chili, 1973-1990), junte argentine (1976-1983), Stroessner (Paraguay) ; la mémoire des *desaparecidos*.", [
    Q("Qui était le président chilien renversé par le coup d'État de 1973 ?", "Salvador Allende", "Augusto Pinochet", "Fidel Castro", "Juan Perón"),
    Q("Les *desaparecidos* sont :", "les opposants disparus pendant les dictatures", "les émigrés partis en Europe", "les joueurs de foot retraités", "les touristes perdus"),
    Q("La dernière dictature militaire argentine a duré de :", "1976 à 1983", "1939 à 1975", "1910 à 1920", "1990 à 2000"),
    Q("Les *Abuelas de Plaza de Mayo* cherchent :", "leurs petits-enfants volés pendant la dictature", "un logement", "un travail", "des terres agricoles"),
    Q("Au Chili, le référendum de 1988 a dit « non » à :", "Pinochet", "la démocratie", "l'Espagne", "l'Union européenne"),
    Q("Víctor Jara, chanteur assassiné en 1973, était :", "chilien", "argentin", "espagnol", "mexicain"),
    Q("Au Paraguay, le dictateur Alfredo Stroessner a gouverné de 1954 à :", "1989", "1960", "2010", "1975"),
    Q("Le rapport argentin sur les disparus s'intitule :", "*Nunca más*", "*Cien años de soledad*", "*Tierra y libertad*", "*Hasta siempre*"),
])
lot("cul", "Le patrimoine : *El Escorial* (Philippe II), Tolède (« ville des trois cultures »), Salamanque (université de 1218), Saint-Jacques-de-Compostelle, Ségovie (aqueduc romain).", [
    Q("Quel roi a fait construire le monastère de l'*Escorial* ?", "Philippe II", "Ferdinand d'Aragon", "Juan Carlos Ier", "Charles III"),
    Q("La ville de Ségovie est célèbre pour son :", "aqueduc romain", "gratte-ciel", "port de pêche", "volcan"),
    Q("L'université de Salamanque, l'une des plus anciennes d'Europe, a été fondée en :", "1218", "1492", "1810", "1978"),
    Q("Tolède est surnommée la ville :", "des trois cultures", "des cent clochers", "lumière", "éternelle"),
    Q("Le chemin de Saint-Jacques (*Camino de Santiago*) est :", "un pèlerinage vers la Galice", "une course cycliste", "une route commerciale vers l'Amérique", "une autoroute moderne"),
    Q("Le Siècle d'or espagnol (*Siglo de Oro*) correspond surtout aux :", "XVIe et XVIIe siècles", "XIXe et XXe siècles", "Xe et XIe siècles", "XXIe siècle"),
    Q("Charles Quint régnait sur un empire « sur lequel le soleil ne se couchait jamais » au :", "XVIe siècle", "XIXe siècle", "Xe siècle", "XXe siècle"),
    Q("Les peintures de la grotte d'Altamira (Cantabrie) datent :", "de la Préhistoire", "de l'époque romaine", "du Moyen Âge", "du XIXe siècle"),
])
lot("cul", "Les indépendances américaines (XIXe siècle) : Hidalgo et le *Grito de Dolores* (Mexique, 1810), Bolívar et San Martín (Amérique du Sud), Martí (Cuba, 1898).", [
    Q("Le *Grito de Dolores* (1810) lance l'indépendance :", "du Mexique", "de l'Argentine", "de Cuba", "du Pérou"),
    Q("Le prêtre qui a lancé le *Grito de Dolores* est :", "Miguel Hidalgo", "Simón Bolívar", "José Martí", "Bartolomé de las Casas"),
    Q("José de San Martín a libéré notamment :", "l'Argentine, le Chili et le Pérou", "le Mexique et Cuba", "l'Espagne", "le Venezuela uniquement"),
    Q("La Bolivie doit son nom à :", "Simón Bolívar", "un fleuve", "un roi d'Espagne", "un volcan"),
    Q("José Martí est un héros de l'indépendance de :", "Cuba", "l'Équateur", "la Colombie", "Porto Rico"),
    Q("En 1898, l'Espagne perd ses dernières colonies d'Amérique, Cuba et Porto Rico, face :", "aux États-Unis", "à la France", "au Mexique", "à l'Angleterre"),
    Q("Le rêve de Bolívar était :", "d'unir l'Amérique du Sud", "de devenir roi d'Espagne", "de conquérir l'Afrique", "de fonder une colonie en Asie"),
    Q("La Grande Colombie de Bolívar regroupait la Colombie, le Venezuela, l'Équateur et :", "le Panama", "le Chili", "le Mexique", "l'Argentine"),
])
lot("cul", "Les traditions vivantes : *la Semana Santa* (processions), *los Sanfermines*, *el Camino de Santiago*, *el flamenco* (patrimoine de l'Unesco), *las Fallas*.", [
    Q("Pendant la *Semana Santa*, les membres des confréries défilent :", "en processions avec des statues religieuses", "en costumes de super-héros", "en courant devant des taureaux", "à vélo"),
    Q("Le flamenco est inscrit au patrimoine immatériel de l'Unesco depuis :", "2010", "1492", "1936", "1978"),
    Q("Les *pasos* de la Semaine sainte sont :", "de grands chars portant des statues", "des pas de danse", "des passeports", "des gâteaux"),
    Q("La *corrida* fait aujourd'hui débat en Espagne surtout à cause de :", "la souffrance des animaux", "son prix", "la météo", "les horaires"),
    Q("Les *Fallas* de Valence se terminent par la *cremà*, c'est-à-dire :", "la crémation des figures", "un concours de crème", "un défilé de chars fleuris", "une bataille d'eau"),
    Q("Le *Camino de Santiago* se termine à la cathédrale de :", "Saint-Jacques-de-Compostelle", "Tolède", "Séville", "Burgos"),
    Q("La *romería* est :", "un pèlerinage festif vers un sanctuaire", "une course de chevaux", "un plat de riz", "un concert de rock"),
    Q("Le *Día de la Hispanidad* commémore :", "l'arrivée de Colomb en Amérique", "la fin de la guerre civile", "la Constitution de 1978", "la prise de Grenade"),
])
lot("cul", "Sources du passé : *el patrimonio* (le patrimoine), *la herencia* (l'héritage), *las raíces* (les racines), *el recuerdo* (le souvenir), *la memoria*, *el testimonio* (le témoignage).", [
    Q(QE("la herencia cultural"), "l'héritage culturel", "l'hérésie culturelle", "le hérisson", "la culture héroïque"),
    Q(QE("las raíces"), "les racines", "les raisins", "les raisons", "les rayons"),
    Q(QE("el recuerdo"), "le souvenir", "le record", "le recul", "la récolte"),
    Q(QE("el testimonio"), "le témoignage", "le testament", "le test", "le témoin oculaire uniquement"),
    Q(QE("el patrimonio"), "le patrimoine", "le patron", "la patrie", "la patinoire"),
    Q(QE("los antepasados"), "les ancêtres", "les années passées", "les antiquités", "les passants"),
    Q(QE("la huella"), "la trace", "l'huile", "la houle", "l'œillet"),
    Q(QE("olvidar"), "oublier", "obliger", "obtenir", "ouvrir"),
])


# ============================================================ BUILD
THEMES = {"gen": ("Générations et rapport aux autres", "C0392B"), "vil": ("Ville, village et quartier", "1F6FA8"),
          "tra": ("Le monde du travail", "2E7D6B"), "sub": ("Subjonctif et hypothèses", "6A4C93"),
          "gra": ("Grammaire et langue", "C77F0A"), "cul": ("Le passé dans le présent", "8A5A2B")}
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
open(f"{OUT}/espagnol2.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'espagnol', "questions ; fallback:", FALLBACK)
