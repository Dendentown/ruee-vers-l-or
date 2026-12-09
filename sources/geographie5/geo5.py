"""Banque Géographie 5ème (programme du cycle 4) :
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

# Banque Géographie 5ème (cycle 4) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
VOC = lambda m: f"Que signifie « {m} » ?"

# ============================================================ LA CROISSANCE DÉMOGRAPHIQUE
lot("dem", "Les indicateurs démographiques : natalité (naissances), mortalité (décès), accroissement naturel (naissances - décès), indice de fécondité (enfants par femme), espérance de vie.", [
    Q(VOC("accroissement naturel"), "la différence entre les naissances et les décès", "la hausse des prix", "le nombre de migrants", "la croissance des plantes"),
    Q(VOC("indice de fécondité"), "le nombre moyen d'enfants par femme", "le nombre de naissances par an dans le monde", "le nombre de mariages", "l'âge moyen des mères"),
    Q(VOC("taux de natalité"), "le nombre de naissances pour 1 000 habitants en un an", "le nombre de décès", "le nombre d'enfants par famille riche", "le nombre de nageurs"),
    Q(VOC("taux de mortalité"), "le nombre de décès pour 1 000 habitants en un an", "le nombre de naissances", "l'espérance de vie", "le nombre de malades"),
    Q(VOC("mortalité infantile"), "les décès d'enfants de moins d'un an", "les décès des personnes âgées", "la natalité", "les maladies d'enfance"),
    Q("Un pays a 30 naissances et 10 décès pour 1 000 habitants. Son accroissement naturel est de :", "20 pour 1 000", "40 pour 1 000", "3 pour 1 000", "300 pour 1 000"),
    Q("Pour qu'une population se renouvelle, il faut environ :", "2,1 enfants par femme", "1 enfant par femme", "5 enfants par femme", "0,5 enfant par femme"),
    Q("Si les décès sont plus nombreux que les naissances, l'accroissement naturel est :", "négatif", "positif", "nul obligatoirement", "très fort"),
])
lot("dem", "La transition démographique : passage d'une natalité et d'une mortalité fortes à une natalité et une mortalité faibles ; pendant la transition, la population augmente vite.", [
    Q(VOC("transition démographique"), "le passage de fortes natalité et mortalité à de faibles natalité et mortalité", "un déménagement", "la migration vers les villes", "un changement de gouvernement"),
    Q("Au début de la transition démographique, c'est d'abord :", "la mortalité qui baisse", "la natalité qui baisse", "la natalité qui augmente", "l'espérance de vie qui baisse"),
    Q("Pendant la transition démographique, la population :", "augmente rapidement", "diminue", "reste stable", "disparaît"),
    Q("À la fin de la transition démographique, la croissance de la population est :", "faible", "très forte", "explosive", "toujours négative"),
    Q("La baisse de la mortalité s'explique surtout par :", "les progrès de la médecine, de l'hygiène et de l'alimentation", "les guerres", "le froid", "le tourisme"),
    Q("La baisse de la natalité s'explique notamment par :", "la scolarisation des filles et l'urbanisation", "la hausse de la mortalité", "le manque de villes", "les famines"),
    Q("Les pays d'Europe ont terminé leur transition démographique :", "au XXe siècle", "au Moyen Âge", "en 2050", "jamais"),
    Q("Aujourd'hui, la région la moins avancée dans sa transition démographique est :", "l'Afrique subsaharienne", "l'Europe", "l'Amérique du Nord", "le Japon"),
])
lot("dem", "Les contrastes démographiques : fécondité très forte au Niger (plus de 6 enfants par femme), faible en Europe, très faible en Corée du Sud (moins de 1). Moyenne mondiale : environ 2,3.", [
    Q("Le pays qui a l'un des plus forts indices de fécondité au monde est :", "le Niger", "la France", "le Japon", "le Canada"),
    Q("L'indice de fécondité moyen dans le monde est d'environ :", "2,3 enfants par femme", "6 enfants par femme", "1 enfant par femme", "4 enfants par femme"),
    Q("Le pays qui a l'un des plus faibles indices de fécondité du monde est :", "la Corée du Sud", "le Nigeria", "le Mali", "l'Afghanistan"),
    Q("En France, l'indice de fécondité est d'environ :", "1,7 enfant par femme", "4 enfants par femme", "0,5 enfant par femme", "3 enfants par femme"),
    Q("Une population jeune a :", "une forte part de moins de 20 ans", "une forte part de retraités", "peu d'enfants", "une faible natalité"),
    Q(VOC("vieillissement de la population"), "la hausse de la part des personnes âgées", "la baisse de l'espérance de vie", "l'arrivée de jeunes migrants", "la hausse des naissances"),
    Q("Le pays le plus âgé du monde (forte part de plus de 65 ans) est :", "le Japon", "le Niger", "l'Inde", "le Brésil"),
    Q("Une pyramide des âges à base large indique :", "une population jeune", "une population âgée", "une population qui diminue", "beaucoup de retraités"),
])
lot("dem", "Les politiques démographiques : antinatalistes (Chine, politique de l'enfant unique de 1979 à 2015), natalistes (allocations familiales en France, aides en Europe et en Asie).", [
    Q("La politique de l'enfant unique a été menée en :", "Chine", "Inde", "France", "Nigeria"),
    Q("La politique de l'enfant unique a pris fin en :", "2015", "1979", "1949", "2000"),
    Q(VOC("politique antinataliste"), "une politique qui cherche à réduire les naissances", "une politique qui encourage les naissances", "une politique d'immigration", "une politique de santé"),
    Q(VOC("politique nataliste"), "une politique qui encourage les naissances", "une politique qui limite les naissances", "une politique agricole", "une politique contre les migrations"),
    Q("En France, une mesure nataliste est :", "les allocations familiales", "l'interdiction d'avoir trois enfants", "la fermeture des crèches", "l'impôt sur les enfants"),
    Q("Une conséquence de la politique de l'enfant unique en Chine est :", "un vieillissement rapide et un déséquilibre garçons-filles", "une explosion des naissances", "un rajeunissement", "une hausse de la mortalité infantile"),
    Q("En Inde, l'État a longtemps encouragé :", "la limitation des naissances (planning familial)", "les familles de dix enfants", "l'interdiction du mariage", "l'émigration obligatoire"),
    Q("Aujourd'hui, la Chine cherche plutôt à :", "encourager les naissances", "interdire les naissances", "limiter à un enfant", "réduire l'espérance de vie"),
])
lot("dem", "Les défis d'une population en forte croissance : nourrir, loger, scolariser, soigner, créer des emplois ; mais aussi une population jeune, force de travail.", [
    Q("Un défi pour un pays à forte croissance démographique est de :", "scolariser tous les enfants", "trouver des retraités", "fermer des écoles", "réduire le nombre de jeunes"),
    Q("Une population jeune peut être un atout car elle représente :", "une force de travail importante", "un coût de retraites", "une baisse de la consommation", "une population âgée"),
    Q(VOC("dividende démographique"), "l'avantage économique d'avoir beaucoup d'adultes en âge de travailler", "un impôt", "une prime de naissance", "une baisse de population"),
    Q("Dans un pays qui vieillit, un défi est de :", "financer les retraites et la dépendance", "construire des écoles maternelles", "réduire l'espérance de vie", "augmenter le chômage des jeunes"),
    Q("La population de l'Afrique pourrait atteindre en 2050 environ :", "2,5 milliards d'habitants", "500 millions", "10 milliards", "100 millions"),
    Q("Le pays le plus peuplé d'Afrique, qui dépasse 200 millions d'habitants, est :", "le Nigeria", "l'Afrique du Sud", "le Kenya", "le Maroc"),
    Q("La croissance urbaine rapide entraîne souvent :", "le développement de bidonvilles", "la disparition des villes", "la baisse des loyers", "la fin des embouteillages"),
    Q("Un pays où la population vieillit fait souvent appel :", "à l'immigration de travailleurs", "à l'émigration de ses jeunes", "à la fermeture de ses frontières aux soignants", "à la baisse des retraites à zéro"),
])
lot("dem", "Lire et calculer avec des données démographiques : taux en ‰ (pour mille), évolution en %, doublement d'une population.", [
    Q("Une ville de 200 000 habitants a 4 000 naissances par an. Son taux de natalité est de :", "20 ‰", "2 ‰", "200 ‰", "4 ‰"),
    Q("Un pays de 10 millions d'habitants a 50 000 décès par an. Son taux de mortalité est de :", "5 ‰", "50 ‰", "0,5 ‰", "500 ‰"),
    Q("Une population passe de 2 à 3 millions d'habitants. Elle augmente de :", "50 %", "100 %", "33 %", "150 %"),
    Q("Une population passe de 4 à 8 milliards. Elle a été multipliée par :", "2", "4", "8", "0,5"),
    Q("Natalité 35 ‰ et mortalité 10 ‰ donnent un accroissement naturel de :", "25 ‰", "45 ‰", "3,5 ‰", "10 ‰"),
    Q("Natalité 8 ‰ et mortalité 11 ‰ donnent un accroissement naturel de :", "-3 ‰", "+3 ‰", "19 ‰", "0 ‰"),
    Q("Le symbole ‰ signifie :", "pour mille", "pour cent", "par million", "par jour"),
    Q("Sur 1 000 habitants, 15 naissances correspondent à :", "15 ‰ ou 1,5 %", "15 %", "150 %", "0,15 ‰"),
])
lot("dem", "Les pyramides des âges : à base large (population jeune, pays en développement) ; en « as de pique » ou en urne (population vieillissante, pays développés).", [
    Q(VOC("pyramide des âges"), "un graphique qui montre la répartition de la population par âge et par sexe", "un monument égyptien", "une carte du relief", "un tableau des prix"),
    Q("Dans une pyramide des âges, les hommes sont généralement représentés :", "à gauche", "en haut", "en bas", "au centre"),
    Q("Une pyramide en forme d'urne (base étroite) indique :", "une population vieillissante", "une population très jeune", "une forte natalité", "une forte mortalité infantile"),
    Q("La pyramide du Niger a plutôt la forme :", "d'un triangle à base très large", "d'une urne", "d'un rectangle", "d'une toupie inversée"),
    Q("La pyramide du Japon a plutôt :", "une base étroite et un sommet large", "une base très large", "la forme d'un triangle parfait", "aucune personne âgée"),
    Q("Une encoche dans une pyramide des âges peut s'expliquer par :", "une guerre ou une baisse des naissances", "un jour férié", "une forte natalité", "une bonne récolte"),
    Q("Le sommet d'une pyramide des âges représente :", "les personnes les plus âgées", "les nouveau-nés", "les adultes de 30 ans", "les adolescents"),
    Q("Le *baby-boom* en France correspond à la période :", "1946-1964 environ", "1914-1918", "2000-2010", "1789-1799"),
])
lot("dem", "Repères de population : Inde et Chine (environ 1,4 milliard chacune), États-Unis (environ 340 millions), Indonésie, Pakistan, Nigeria, Brésil (plus de 200 millions chacun).", [
    Q("Les États-Unis comptent environ :", "340 millions d'habitants", "34 millions", "1,4 milliard", "3,4 milliards"),
    Q("Quel pays d'Asie du Sud-Est dépasse 270 millions d'habitants ?", "l'Indonésie", "le Vietnam", "la Thaïlande", "le Laos"),
    Q("Le Brésil compte environ :", "215 millions d'habitants", "21 millions", "2 milliards", "1 milliard"),
    Q("Le Pakistan compte environ :", "240 millions d'habitants", "24 millions", "1,4 milliard", "2,4 milliards"),
    Q("Le Japon compte environ :", "124 millions d'habitants", "12 millions", "1,2 milliard", "500 millions"),
    Q("L'Union européenne compte environ :", "450 millions d'habitants", "45 millions", "1,4 milliard", "4,5 milliards"),
    Q("La Russie compte environ :", "145 millions d'habitants", "1,4 milliard", "14 millions", "450 millions"),
    Q("L'Australie compte environ :", "27 millions d'habitants", "270 millions", "2,7 millions", "1 milliard"),
])

# ============================================================ RICHESSE ET PAUVRETÉ
lot("dev", "Mesurer le développement : PIB par habitant (richesse moyenne), IDH (santé, éducation, revenu, entre 0 et 1), taux d'alphabétisation, accès à l'eau, à l'électricité.", [
    Q(VOC("PIB par habitant"), "la richesse produite dans un pays divisée par le nombre d'habitants", "le nombre d'habitants", "la superficie du pays", "le salaire minimum"),
    Q("L'IDH est un indice compris entre :", "0 et 1", "0 et 100", "1 et 10", "-1 et 1"),
    Q("Un IDH proche de 1 signifie :", "un développement très élevé", "un développement très faible", "un pays très peuplé", "un pays très petit"),
    Q("Le pays au IDH parmi les plus élevés du monde est :", "la Suisse", "le Soudan du Sud", "Haïti", "le Niger"),
    Q("Le PIB par habitant ne montre pas :", "les inégalités à l'intérieur d'un pays", "la richesse moyenne", "la production totale", "la croissance économique"),
    Q(VOC("développement"), "l'amélioration des conditions de vie de la population", "la croissance de la taille d'un pays", "l'augmentation du nombre d'habitants", "la construction de routes uniquement"),
    Q(VOC("taux d'alphabétisation"), "la part de la population qui sait lire et écrire", "le nombre de livres", "le nombre d'écoles", "la part des enseignants"),
    Q("Les indicateurs de santé utilisés pour l'IDH reposent sur :", "l'espérance de vie", "le nombre d'hôpitaux", "le nombre de pharmacies", "le poids moyen"),
])
lot("dev", "La géographie de la richesse : pays développés (Amérique du Nord, Europe, Japon, Australie), pays émergents (Chine, Inde, Brésil, Afrique du Sud — les BRICS), pays les moins avancés (PMA, surtout en Afrique subsaharienne).", [
    Q("Que signifie PMA ?", "pays les moins avancés", "pays membres de l'Afrique", "plus grands marchés agricoles", "politique mondiale agricole"),
    Q("La plupart des PMA se trouvent :", "en Afrique subsaharienne", "en Europe", "en Amérique du Nord", "en Océanie développée"),
    Q("Les BRICS regroupent notamment :", "le Brésil, la Russie, l'Inde, la Chine et l'Afrique du Sud", "la Belgique, la Roumanie, l'Italie", "le Bénin, le Rwanda, l'Inde", "la Bolivie, le Royaume-Uni, le Canada"),
    Q(VOC("pays émergent"), "un pays en forte croissance qui s'intègre à l'économie mondiale", "un pays très pauvre", "une nouvelle île", "un pays en guerre"),
    Q("Un pays du Nord, au sens du développement, est :", "un pays riche et développé", "un pays situé au pôle Nord", "un pays pauvre", "un pays de l'hémisphère Nord uniquement"),
    Q("L'Australie, bien que dans l'hémisphère Sud, fait partie des pays :", "développés", "les moins avancés", "émergents pauvres", "sans IDH"),
    Q("Haïti est le pays le plus pauvre :", "du continent américain", "d'Europe", "d'Asie", "du monde entier, sans exception"),
    Q("La limite Nord-Sud est :", "une ligne imaginaire séparant pays riches et pays pauvres", "l'équateur", "une frontière réelle", "un méridien"),
])
lot("dev", "La pauvreté : pauvreté extrême (vivre avec très peu d'argent par jour), malnutrition, absence d'eau potable, logement précaire, travail des enfants, manque d'accès aux soins.", [
    Q(VOC("pauvreté extrême"), "vivre avec moins que le minimum pour satisfaire ses besoins vitaux", "gagner un salaire moyen", "ne pas partir en vacances", "avoir un petit logement"),
    Q("La pauvreté extrême touche surtout :", "l'Afrique subsaharienne et l'Asie du Sud", "l'Europe du Nord", "l'Amérique du Nord", "le Japon"),
    Q(VOC("travail des enfants"), "le fait de faire travailler des enfants au lieu de les scolariser", "les devoirs à la maison", "les stages scolaires", "les activités sportives"),
    Q("Un des Objectifs de développement durable (ODD) de l'ONU est :", "éliminer la pauvreté", "construire des stades", "augmenter la pollution", "développer le tourisme spatial"),
    Q("Les ODD de l'ONU doivent être atteints d'ici :", "2030", "2000", "2100", "1990"),
    Q("La pauvreté existe aussi dans les pays riches, par exemple :", "les sans-abri et les travailleurs pauvres", "aucune personne", "uniquement les touristes", "les retraités riches"),
    Q(VOC("aide publique au développement"), "l'aide financière des États riches aux pays pauvres", "un prêt bancaire personnel", "une aide entre voisins", "une taxe sur les touristes"),
    Q(VOC("ONG"), "une organisation non gouvernementale (association) qui agit pour une cause", "un ministère", "une entreprise pétrolière", "une armée"),
])
lot("dev", "Les inégalités à toutes les échelles : entre pays, entre régions d'un même pays (Nord-Est et Sud-Ouest de la Chine, Nord et Sud de l'Italie), dans une même ville (quartiers riches et pauvres).", [
    Q("En Chine, les régions les plus riches se trouvent surtout :", "sur la façade littorale de l'Est", "dans l'Ouest désertique", "au Tibet", "en Mongolie intérieure"),
    Q("Au Brésil, la région la plus riche est :", "le Sud-Est (São Paulo, Rio)", "le Nord amazonien", "le Nordeste", "le Centre-Ouest"),
    Q("En Inde, la ville où se côtoient gratte-ciel et immense bidonville est :", "Mumbai", "Paris", "Oslo", "Ottawa"),
    Q("Les inégalités à l'échelle locale se voient dans :", "les quartiers d'une même ville", "les continents", "les océans", "les fuseaux horaires"),
    Q("En Afrique du Sud, les inégalités sont un héritage :", "de l'apartheid", "de la monarchie", "de la guerre froide", "de l'Empire romain"),
    Q("Aux États-Unis, une forte pauvreté touche :", "certains quartiers des grandes villes et zones rurales", "uniquement Hollywood", "aucune région", "uniquement l'Alaska"),
    Q("En Nouvelle-Calédonie, les écarts de revenus sont importants entre :", "le Grand Nouméa et une partie de la Brousse et des îles", "Nouméa et Paris uniquement", "les plages et le lagon", "les saisons"),
    Q("Un indicateur qui mesure les inégalités de revenus est :", "le coefficient de Gini", "l'IDH", "le PIB total", "la densité"),
])
lot("dev", "Les pays émergents : forte croissance économique, industrialisation, exportations, classes moyennes en hausse, mais inégalités et pollution (Chine, Inde, Brésil).", [
    Q("La Chine est surnommée « l'atelier du monde » car :", "elle fabrique une grande partie des produits industriels mondiaux", "elle a beaucoup d'ateliers d'artistes", "elle exporte du pétrole", "elle importe tout"),
    Q("L'Inde est réputée pour ses services informatiques, notamment à :", "Bangalore (Bengaluru)", "Lagos", "Dakar", "Lima"),
    Q("Le Brésil est un grand exportateur de :", "soja, viande, minerai de fer", "pétrole d'Arabie", "riz japonais", "voitures allemandes"),
    Q("Une conséquence de la croissance des pays émergents est :", "l'apparition de nouvelles classes moyennes", "la disparition des villes", "la baisse de la consommation", "la fin des exportations"),
    Q("Un problème des pays émergents est :", "la pollution et les fortes inégalités", "le manque total d'industries", "l'absence de villes", "une population trop âgée partout"),
    Q(VOC("délocalisation"), "le déplacement d'une activité vers un pays où produire coûte moins cher", "un déménagement familial", "la fermeture d'une école", "un changement de nom"),
    Q(VOC("zone économique spéciale"), "une zone qui attire les entreprises étrangères grâce à des avantages", "un parc national", "une zone agricole", "une réserve naturelle"),
    Q("Shenzhen, en Chine, était une zone économique spéciale qui est devenue :", "une métropole de plus de 10 millions d'habitants", "un village de pêcheurs", "un désert", "une réserve naturelle"),
])
lot("dev", "Santé et éducation : vaccins, accès aux soins, médecins par habitant, scolarisation des filles ; ce sont des clés du développement.", [
    Q("La scolarisation des filles a pour effet de :", "faire baisser la fécondité et améliorer la santé des familles", "augmenter la mortalité", "réduire l'espérance de vie", "faire baisser le niveau scolaire"),
    Q("Une maladie qui tue encore beaucoup en Afrique tropicale est :", "le paludisme", "la grippe des pôles", "le scorbut des marins", "la peste noire"),
    Q("Le paludisme est transmis par :", "un moustique", "l'eau de mer", "les chiens", "le froid"),
    Q("L'OMS est l'Organisation mondiale :", "de la santé", "du sport", "du commerce", "de la météo"),
    Q("L'UNICEF s'occupe surtout :", "des enfants", "des forêts", "du pétrole", "des sportifs"),
    Q("Dans les pays pauvres, beaucoup de décès d'enfants sont dus :", "aux diarrhées liées à l'eau insalubre", "aux accidents de ski", "au froid polaire", "aux maladies de vieillesse"),
    Q("Un indicateur de l'accès aux soins est :", "le nombre de médecins pour 10 000 habitants", "le nombre de plages", "le nombre de voitures", "la taille des maisons"),
    Q("La vaccination a permis d'éradiquer dans le monde :", "la variole", "le rhume", "le paludisme", "la grippe"),
])
lot("dev", "Les flux entre pays riches et pays pauvres : migrations de travail, transferts d'argent des émigrés, aide au développement, commerce équitable, investissements.", [
    Q(VOC("commerce équitable"), "un commerce qui garantit un prix juste aux producteurs", "un commerce sans argent", "un commerce de luxe", "la contrebande"),
    Q(VOC("transferts de fonds des migrants"), "l'argent envoyé par les émigrés à leur famille", "les dépenses touristiques", "les impôts", "l'aide de l'ONU"),
    Q(VOC("investissement étranger"), "l'argent placé par une entreprise d'un autre pays", "un prêt à un ami", "une aide humanitaire", "un impôt"),
    Q(VOC("aide humanitaire"), "une aide d'urgence (nourriture, soins) lors d'une crise", "un prêt bancaire", "un investissement", "un commerce"),
    Q("Un exemple de produit du commerce équitable est :", "le café ou le cacao", "le pétrole", "les armes", "les voitures de luxe"),
    Q("Les pays pauvres exportent souvent surtout :", "des matières premières (minerais, produits agricoles)", "des avions", "des logiciels", "des voitures"),
    Q(VOC("dette"), "l'argent qu'un pays ou une personne doit rembourser", "une dette de jeu uniquement", "un cadeau", "un salaire"),
    Q("La Banque mondiale et le FMI sont des institutions :", "financières internationales", "sportives", "religieuses", "militaires"),
])
lot("dev", "Le développement en Nouvelle-Calédonie et dans le Pacifique : économie du nickel, transferts de l'État, tourisme ; voisins au développement très différent (Australie, Vanuatu, Papouasie-Nouvelle-Guinée).", [
    Q("La principale richesse exportée par la Nouvelle-Calédonie est :", "le nickel", "le pétrole", "le café", "le bois"),
    Q("Parmi les voisins de la Nouvelle-Calédonie, le pays au développement le plus élevé est :", "l'Australie", "le Vanuatu", "les îles Salomon", "la Papouasie-Nouvelle-Guinée"),
    Q("Le Vanuatu vit beaucoup :", "du tourisme et de l'agriculture", "de l'industrie automobile", "de la finance mondiale", "de l'exploitation pétrolière"),
    Q("La Papouasie-Nouvelle-Guinée est riche en ressources mais a :", "un IDH faible", "le plus haut IDH du monde", "aucune ressource", "une population très âgée"),
    Q("L'économie calédonienne dépend fortement :", "du cours mondial du nickel", "du prix du blé", "de la neige", "du pétrole local"),
    Q("La monnaie utilisée en Nouvelle-Calédonie est :", "le franc CFP (franc pacifique)", "l'euro", "le dollar australien", "le vatu"),
    Q("La monnaie du Vanuatu est :", "le vatu", "le franc CFP", "le dollar fidjien", "l'euro"),
    Q("L'usine de nickel du Sud calédonien est située à :", "Prony / Goro", "Koné", "Lifou", "Poum"),
])

# ============================================================ L'ÉNERGIE
lot("ene", "Les sources d'énergie : fossiles (pétrole, charbon, gaz naturel), fissiles (uranium pour le nucléaire), renouvelables (solaire, éolien, hydraulique, géothermie, biomasse).", [
    Q("Laquelle est une énergie fossile ?", "le charbon", "le soleil", "le vent", "la géothermie"),
    Q("Laquelle est une énergie renouvelable ?", "l'énergie éolienne", "le pétrole", "le gaz naturel", "le charbon"),
    Q("L'énergie nucléaire utilise :", "l'uranium", "le charbon", "le bois", "le soleil"),
    Q(VOC("énergie fossile"), "une énergie formée en des millions d'années à partir d'êtres vivants, qui s'épuise", "une énergie inépuisable", "l'énergie du vent", "l'énergie des muscles"),
    Q(VOC("énergie hydraulique"), "l'énergie produite grâce à la force de l'eau", "l'énergie du soleil", "l'énergie du pétrole", "l'énergie du vent"),
    Q(VOC("géothermie"), "l'énergie tirée de la chaleur de la Terre", "l'énergie de la mer", "l'énergie du soleil", "l'énergie du bois"),
    Q(VOC("biomasse"), "l'énergie tirée de matières organiques (bois, déchets agricoles)", "l'énergie nucléaire", "l'énergie solaire", "le gaz naturel"),
    Q("Environ quelle part de l'énergie consommée dans le monde provient des énergies fossiles ?", "environ 80 %", "environ 10 %", "environ 30 %", "100 %"),
])
lot("ene", "Les grands producteurs : pétrole (États-Unis, Arabie saoudite, Russie), gaz (États-Unis, Russie), charbon (Chine, premier producteur et consommateur), uranium (Kazakhstan). L'OPEP regroupe des pays exportateurs de pétrole.", [
    Q("Le premier producteur et consommateur de charbon du monde est :", "la Chine", "la France", "le Japon", "le Brésil"),
    Q("L'OPEP regroupe :", "des pays exportateurs de pétrole", "des pays producteurs de blé", "des pays d'Europe", "des entreprises d'électricité"),
    Q("La région du Golfe (Arabie saoudite, Irak, Iran, Koweït) est riche en :", "pétrole", "charbon", "uranium", "bois"),
    Q("Le premier producteur mondial de pétrole aujourd'hui est :", "les États-Unis", "la France", "le Japon", "l'Inde"),
    Q("Le premier producteur mondial d'uranium est :", "le Kazakhstan", "la France", "le Japon", "l'Égypte"),
    Q("La Russie exporte surtout vers l'Europe et l'Asie :", "du gaz et du pétrole", "du riz", "du café", "des bananes"),
    Q("Le pétrole est transporté surtout par :", "oléoducs et pétroliers", "avions", "trains de voyageurs", "câbles électriques"),
    Q(VOC("gazoduc"), "une conduite qui transporte le gaz", "un bateau à gaz", "une station-service", "un réservoir"),
])
lot("ene", "L'électricité en France : environ deux tiers produits par le nucléaire (56 réacteurs), puis l'hydraulique, l'éolien, le solaire. Les centrales thermiques brûlent du fioul, du gaz ou du charbon.", [
    Q("En France, la principale source de production d'électricité est :", "le nucléaire", "le charbon", "le pétrole", "le bois"),
    Q("En France, le nucléaire produit environ :", "les deux tiers de l'électricité", "1 % de l'électricité", "toute l'électricité", "un dixième de l'électricité"),
    Q(VOC("centrale thermique"), "une centrale qui produit de l'électricité en brûlant un combustible", "une source d'eau chaude", "un panneau solaire", "une éolienne"),
    Q(VOC("barrage hydroélectrique"), "un ouvrage qui retient l'eau pour produire de l'électricité", "un mur anti-inondation", "un pont", "un port"),
    Q("Le plus grand barrage hydroélectrique du monde est :", "le barrage des Trois-Gorges (Chine)", "le barrage de Yaté", "le barrage Hoover", "le barrage d'Assouan"),
    Q("Un inconvénient du nucléaire est :", "la gestion des déchets radioactifs", "l'émission massive de CO2", "le bruit des pales", "le manque de soleil"),
    Q("Un inconvénient des éoliennes est :", "une production qui dépend du vent", "les déchets radioactifs", "la fumée noire", "la pollution de l'eau"),
    Q(VOC("parc éolien"), "un ensemble d'éoliennes", "un jardin public", "un parc d'attractions", "une forêt"),
])
lot("ene", "L'énergie en Nouvelle-Calédonie : forte dépendance aux importations (charbon, fioul) pour les usines de nickel ; barrage de Yaté (hydraulique) ; développement des fermes solaires et éoliennes.", [
    Q("Le principal barrage hydroélectrique de Nouvelle-Calédonie est celui de :", "Yaté", "Koné", "Lifou", "Bourail"),
    Q("La plus grande partie de l'électricité calédonienne est produite à partir :", "de combustibles fossiles importés", "du nucléaire", "de la géothermie", "du bois local"),
    Q("Les usines de nickel calédoniennes consomment beaucoup d'énergie car :", "la métallurgie demande de très hautes températures", "elles sont éclairées la nuit", "elles fabriquent de la glace", "elles chauffent le lagon"),
    Q("Pour réduire sa dépendance, la Nouvelle-Calédonie développe surtout :", "les fermes solaires", "les centrales nucléaires", "les puits de pétrole", "les mines de charbon"),
    Q("Une île isolée comme la Nouvelle-Calédonie dépend beaucoup :", "des importations d'hydrocarbures par bateau", "des gazoducs européens", "du réseau électrique australien", "des barrages du Vanuatu"),
    Q("Un atout naturel de la Nouvelle-Calédonie pour l'énergie solaire est :", "un fort ensoleillement", "la neige", "le froid", "les longues nuits polaires"),
    Q("Les éoliennes calédoniennes sont souvent équipées pour résister :", "aux cyclones", "à la neige", "aux tremblements de terre uniquement", "au gel"),
    Q(VOC("transition énergétique"), "le passage des énergies fossiles vers des énergies moins polluantes", "une coupure d'électricité", "un changement de fournisseur", "l'achat d'une voiture"),
])
lot("ene", "Les enjeux de l'énergie : inégalités d'accès (environ 700 millions de personnes sans électricité, surtout en Afrique), épuisement des ressources, pollution, émissions de CO2, conflits.", [
    Q("Les personnes sans accès à l'électricité vivent surtout :", "en Afrique subsaharienne", "en Europe", "au Japon", "aux États-Unis"),
    Q("Environ combien de personnes n'ont pas accès à l'électricité dans le monde ?", "environ 700 millions", "environ 7 milliards", "personne", "environ 7 000"),
    Q("Brûler des énergies fossiles émet surtout :", "du dioxyde de carbone (CO2)", "de l'oxygène", "de l'eau pure", "de l'azote uniquement"),
    Q("Un enjeu des énergies fossiles est qu'elles :", "s'épuiseront un jour", "sont infinies", "ne polluent pas", "ne coûtent rien"),
    Q(VOC("dépendance énergétique"), "le fait de devoir importer son énergie", "l'addiction aux jeux vidéo", "la production d'énergie locale", "l'indépendance d'un pays"),
    Q(VOC("sobriété énergétique"), "le fait de réduire sa consommation d'énergie", "boire moins de soda", "augmenter sa consommation", "construire des centrales"),
    Q("Un geste d'économie d'énergie est :", "éteindre les appareils en veille", "laisser la lumière allumée", "chauffer fenêtres ouvertes", "prendre la voiture pour 200 m"),
    Q("Les conflits liés au pétrole ont surtout touché :", "le Moyen-Orient", "la Scandinavie", "la Suisse", "la Nouvelle-Zélande"),
])
lot("ene", "Les pays consommateurs : les pays riches et la Chine consomment le plus d'énergie ; un Américain consomme bien plus d'énergie qu'un Indien ou qu'un Nigérian.", [
    Q("Le premier consommateur d'énergie du monde (en total) est :", "la Chine", "la France", "le Brésil", "l'Égypte"),
    Q("Par habitant, un des plus gros consommateurs d'énergie est :", "un habitant des États-Unis", "un habitant du Niger", "un habitant d'Haïti", "un habitant du Népal"),
    Q("La consommation d'énergie est liée surtout :", "au niveau de développement", "à la couleur du drapeau", "à la langue", "à l'altitude"),
    Q("La demande mondiale d'énergie augmente surtout à cause :", "de la croissance des pays émergents", "de la baisse de population", "de la fin de l'industrie", "du froid polaire"),
    Q("Les transports consomment surtout :", "des produits pétroliers", "de l'uranium", "du bois", "du charbon"),
    Q("En Europe, une grande partie du gaz était importée de :", "Russie", "Japon", "Brésil", "Australie"),
    Q("Une unité de mesure de l'énergie électrique est :", "le kilowattheure (kWh)", "le kilomètre", "le kilogramme", "le litre"),
    Q("Les data centers d'internet consomment :", "beaucoup d'électricité", "aucune énergie", "uniquement du pétrole", "de l'eau de mer"),
])
lot("ene", "Les paysages de l'énergie : plateformes pétrolières offshore, mines de charbon à ciel ouvert, fermes solaires, champs d'éoliennes, barrages, raffineries, terminaux méthaniers.", [
    Q(VOC("plateforme offshore"), "une installation en mer pour extraire pétrole ou gaz", "une plage aménagée", "une île artificielle de loisirs", "un port de pêche"),
    Q(VOC("mine à ciel ouvert"), "une mine exploitée en surface, sans galeries", "une mine souterraine", "un puits d'eau", "un tunnel"),
    Q(VOC("ferme solaire"), "un ensemble de panneaux solaires produisant de l'électricité", "une ferme d'élevage", "une serre", "un champ de tournesols"),
    Q(VOC("terminal méthanier"), "un port qui reçoit du gaz naturel liquéfié", "une gare routière", "un aéroport", "un parking"),
    Q(VOC("gaz de schiste"), "un gaz extrait de roches profondes par fracturation", "le gaz des volcans", "le gaz des marais", "l'air comprimé"),
    Q("Les mines de nickel calédoniennes sont surtout :", "à ciel ouvert sur les massifs", "sous la mer", "sous les villes", "dans des grottes"),
    Q(VOC("sables bitumineux"), "des sables contenant du pétrole lourd, exploités au Canada", "des plages polluées", "des déserts chauds", "des dunes de sable fin"),
    Q("Les panneaux photovoltaïques transforment :", "la lumière du soleil en électricité", "le vent en électricité", "l'eau en électricité", "le gaz en électricité"),
])
lot("ene", "Changer de modèle : énergies renouvelables, isolation des bâtiments, transports en commun, voitures électriques, économies d'énergie, stockage (batteries).", [
    Q("Pour consommer moins d'énergie dans une maison, on peut :", "mieux l'isoler", "ouvrir les fenêtres en hiver", "multiplier les écrans", "laisser tout allumé"),
    Q("Une voiture électrique pollue peu en roulant mais :", "sa batterie demande des métaux à extraire", "elle émet beaucoup de fumée", "elle consomme de l'essence", "elle ne peut pas rouler"),
    Q("Le nickel calédonien est recherché notamment pour :", "les batteries des véhicules électriques", "le carburant des avions", "les panneaux en bois", "les vêtements"),
    Q(VOC("stockage de l'énergie"), "la conservation de l'électricité produite pour plus tard (batteries)", "un entrepôt de charbon uniquement", "une coupure de courant", "une facture"),
    Q("Un transport sobre en énergie est :", "le vélo", "l'avion", "le jet privé", "le paquebot de croisière"),
    Q(VOC("bâtiment à énergie positive"), "un bâtiment qui produit plus d'énergie qu'il n'en consomme", "un bâtiment très éclairé", "un bâtiment joyeux", "un gratte-ciel"),
    Q("L'accord de Paris sur le climat (2015) incite à :", "réduire les émissions de gaz à effet de serre", "augmenter la production de charbon", "fermer les éoliennes", "supprimer les transports en commun"),
    Q("Un réseau électrique intelligent (*smart grid*) sert à :", "mieux équilibrer production et consommation", "éteindre le soleil", "remplacer les câbles par des tuyaux", "fabriquer du pétrole"),
])

# ============================================================ L'EAU
lot("eau", "L'eau sur Terre : 97 % d'eau salée, moins de 3 % d'eau douce, dont la plus grande partie est gelée (glaciers, calottes). Moins de 1 % est facilement utilisable.", [
    Q("Quelle part de l'eau sur Terre est salée ?", "environ 97 %", "environ 50 %", "environ 3 %", "environ 70 %"),
    Q("La plus grande partie de l'eau douce se trouve :", "dans les glaciers et calottes glaciaires", "dans les rivières", "dans les nuages", "dans les lacs"),
    Q("La part de l'eau facilement utilisable par l'homme est :", "moins de 1 %", "environ 50 %", "environ 97 %", "environ 20 %"),
    Q(VOC("nappe phréatique"), "une réserve d'eau souterraine", "une flaque", "un nuage", "un lac de montagne"),
    Q(VOC("cycle de l'eau"), "le circuit de l'eau : évaporation, nuages, pluie, ruissellement", "un vélo aquatique", "une machine à laver", "un barrage"),
    Q(VOC("bassin versant"), "le territoire drainé par un cours d'eau et ses affluents", "une baignoire", "un lac artificiel", "un port"),
    Q(VOC("eau potable"), "une eau que l'on peut boire sans danger", "l'eau de mer", "une eau polluée", "une eau de pluie non traitée"),
    Q("L'eau est une ressource :", "renouvelable mais inégalement répartie", "inépuisable partout", "artificielle", "fossile"),
])
lot("eau", "Les usages de l'eau : agriculture (environ 70 % de l'eau prélevée dans le monde, surtout l'irrigation), industrie, usages domestiques. Un Français consomme environ 150 litres d'eau par jour.", [
    Q("Quel secteur utilise le plus d'eau dans le monde ?", "l'agriculture", "les ménages", "les loisirs", "les transports"),
    Q("L'agriculture prélève environ :", "70 % de l'eau utilisée dans le monde", "5 % de l'eau", "100 % de l'eau", "20 % de l'eau"),
    Q("Un Français consomme en moyenne chaque jour environ :", "150 litres d'eau", "15 litres", "1 500 litres", "1 litre"),
    Q("Dans une maison, le poste qui consomme le plus d'eau est souvent :", "la douche ou le bain", "la cuisine", "la boisson", "le ménage des vitres"),
    Q(VOC("eau virtuelle"), "l'eau utilisée pour produire un bien (nourriture, vêtement)", "l'eau d'un jeu vidéo", "l'eau de pluie", "l'eau en bouteille"),
    Q("Produire un kilo de viande de bœuf demande :", "beaucoup d'eau (plusieurs milliers de litres)", "presque pas d'eau", "1 litre d'eau", "uniquement de l'eau salée"),
    Q(VOC("irrigation goutte-à-goutte"), "un arrosage économe qui apporte l'eau directement aux racines", "un arrosage par inondation", "la pluie", "un arrosage au tuyau"),
    Q("Un geste pour économiser l'eau est :", "prendre une douche courte", "laisser couler le robinet", "arroser en plein soleil", "laver sa voiture tous les jours"),
])
lot("eau", "Le stress hydrique : quand les besoins dépassent les ressources disponibles. Régions concernées : Moyen-Orient, Afrique du Nord, Asie centrale, Ouest des États-Unis, Australie.", [
    Q(VOC("stress hydrique"), "une situation où l'eau disponible ne suffit pas aux besoins", "la peur de l'eau", "une inondation", "une marée"),
    Q("Une région en fort stress hydrique est :", "le Moyen-Orient", "l'Amazonie", "le Canada", "la Norvège"),
    Q(VOC("pénurie d'eau"), "un manque d'eau", "un excès d'eau", "une eau polluée", "une pluie forte"),
    Q(VOC("sécheresse"), "une longue période sans assez de pluie", "une inondation", "une tempête", "une marée haute"),
    Q("Le pays qui possède les plus grandes réserves d'eau douce renouvelable est :", "le Brésil", "l'Égypte", "l'Arabie saoudite", "le Qatar"),
    Q("En Australie, une grande partie du pays souffre :", "de sécheresses", "de trop de neige", "de froid polaire", "d'inondations permanentes"),
    Q("En Nouvelle-Calédonie, la ressource en eau peut manquer :", "pendant les sécheresses de saison sèche", "jamais", "à cause de la neige", "à cause des glaciers"),
    Q("Le changement climatique risque de :", "aggraver les sécheresses dans certaines régions", "supprimer toutes les sécheresses", "geler tous les fleuves", "rendre l'eau de mer douce"),
])
lot("eau", "Mobiliser plus d'eau : barrages et retenues, forages profonds, transferts d'eau, dessalement de l'eau de mer (Arabie saoudite, Israël), recyclage des eaux usées.", [
    Q(VOC("dessalement"), "la transformation de l'eau de mer en eau douce", "l'ajout de sel dans l'eau", "le nettoyage des plages", "la pêche en mer"),
    Q("Les grands utilisateurs d'usines de dessalement sont :", "l'Arabie saoudite et Israël", "la Norvège et la Suède", "le Canada et la Russie", "la Suisse et l'Autriche"),
    Q("Un inconvénient du dessalement est :", "sa forte consommation d'énergie", "la production d'eau trop douce", "le manque d'eau de mer", "le bruit des vagues"),
    Q(VOC("transfert d'eau"), "le déplacement d'eau d'une région à une autre par canaux ou conduites", "un virement bancaire", "un déménagement", "une pluie"),
    Q(VOC("retenue d'eau"), "un lac créé par un barrage", "une prison", "un mur", "une flaque"),
    Q(VOC("eaux usées"), "les eaux sales rejetées après usage", "l'eau de pluie", "l'eau de source", "l'eau de mer"),
    Q(VOC("station d'épuration"), "une installation qui nettoie les eaux usées", "une station-service", "une gare", "une usine d'eau gazeuse"),
    Q("Réutiliser les eaux usées traitées sert par exemple à :", "arroser les cultures ou les golfs", "fabriquer du pétrole", "remplir les océans", "produire de la neige"),
])
lot("eau", "Les tensions autour de l'eau : partage du Nil (barrage de la Renaissance en Éthiopie), Tigre et Euphrate (Turquie, Syrie, Irak), Jourdain ; la catastrophe de la mer d'Aral.", [
    Q("La mer d'Aral s'est en grande partie asséchée à cause :", "de l'irrigation des champs de coton", "de l'évaporation naturelle uniquement", "d'un tremblement de terre", "de la pêche"),
    Q("La mer d'Aral se trouve en :", "Asie centrale (Kazakhstan, Ouzbékistan)", "Europe de l'Ouest", "Amérique du Sud", "Afrique de l'Ouest"),
    Q("Le grand barrage de la Renaissance, source de tensions avec l'Égypte, est construit en :", "Éthiopie", "Kenya", "Libye", "Maroc"),
    Q("Le Tigre et l'Euphrate prennent leur source en :", "Turquie", "Égypte", "Arabie saoudite", "Iran uniquement"),
    Q("Un fleuve qui traverse plusieurs pays est dit :", "transfrontalier", "côtier", "côtelé", "souterrain"),
    Q("L'Égypte dépend presque totalement de l'eau :", "du Nil", "de l'Amazone", "du Gange", "de la mer Rouge"),
    Q(VOC("conflit d'usage de l'eau"), "une opposition entre utilisateurs qui veulent la même eau", "une guerre maritime", "une bataille de pistolets à eau", "un débat sur la météo"),
    Q("Les barrages construits en amont d'un fleuve peuvent :", "réduire l'eau disponible pour les pays en aval", "augmenter la pluie en aval", "créer des glaciers", "faire disparaître la mer"),
])
lot("eau", "L'accès à l'eau potable et à l'assainissement : environ 2 milliards de personnes sans eau potable sûre, encore plus sans toilettes correctes ; maladies hydriques (choléra, diarrhées).", [
    Q(VOC("assainissement"), "l'évacuation et le traitement des eaux usées et des excréments", "le nettoyage des vitres", "la peinture des murs", "la cueillette"),
    Q("Le choléra est une maladie transmise surtout par :", "l'eau contaminée", "les moustiques", "le froid", "l'air pollué"),
    Q("Dans les pays pauvres, ce sont souvent les femmes et les enfants qui :", "vont chercher l'eau à pied, parfois très loin", "construisent les barrages", "dirigent les usines de dessalement", "ne touchent jamais à l'eau"),
    Q("L'accès à l'eau potable est reconnu par l'ONU comme :", "un droit humain", "un luxe", "un loisir", "une option"),
    Q("Une borne-fontaine dans un village sert à :", "fournir de l'eau potable à tous", "éteindre les incendies uniquement", "décorer la place", "mesurer la pluie"),
    Q("L'objectif de développement durable n° 6 vise :", "l'eau propre et l'assainissement pour tous", "la fin de la pêche", "la construction de piscines", "le tourisme"),
    Q("Dans les bidonvilles, l'eau est souvent :", "achetée cher à des revendeurs", "gratuite et abondante", "chauffée par l'État", "inutile"),
    Q("Faire bouillir l'eau permet :", "de tuer de nombreux microbes", "de la dessaler", "d'augmenter sa quantité", "de la rendre plus lourde"),
])
lot("eau", "Gérer durablement l'eau : réduire le gaspillage, réparer les fuites des réseaux, protéger les captages, récupérer l'eau de pluie, partager équitablement.", [
    Q("Une part importante de l'eau potable est perdue à cause :", "des fuites dans les canalisations", "de la pluie", "du soleil", "des montagnes"),
    Q(VOC("captage d'eau"), "un lieu où l'on prélève l'eau (source, forage, rivière)", "un poisson", "une piscine", "un robinet"),
    Q("Récupérer l'eau de pluie permet :", "d'arroser le jardin sans utiliser l'eau potable", "de boire sans traitement", "d'éviter les cyclones", "de remplir la mer"),
    Q("Pour protéger une nappe phréatique, on limite :", "l'usage des pesticides et engrais", "la pluie", "les arbres", "l'ombre"),
    Q(VOC("gestion durable"), "une utilisation qui préserve la ressource pour l'avenir", "une utilisation maximale immédiate", "l'abandon d'une ressource", "la vente de la ressource"),
    Q("Une ville peut économiser l'eau en :", "arrosant les espaces verts la nuit et avec parcimonie", "lavant les rues tous les jours à grande eau", "remplissant les fontaines en continu", "doublant la pression"),
    Q("Une plante adaptée au climat sec demande :", "peu d'arrosage", "beaucoup d'arrosage", "de l'eau salée", "de la neige"),
    Q("Les agences de l'eau en France financent :", "la protection des ressources et la dépollution", "les piscines privées", "les bateaux de croisière", "les stations de ski uniquement"),
])
lot("eau", "L'eau en Nouvelle-Calédonie : rivières de la chaîne centrale, captages, réserves de Dumbéa et du barrage de Yaté, eau du Grand Nouméa, lentille d'eau douce sous les îles Loyauté.", [
    Q("Sous les îles Loyauté (atolls surélevés), l'eau douce se trouve surtout :", "dans une lentille d'eau souterraine", "dans de grands fleuves", "dans des glaciers", "dans des lacs de montagne"),
    Q("Les ressources en eau des îles Loyauté sont fragiles car :", "l'eau douce flotte sur l'eau salée et peut être polluée", "il y neige", "il n'y pleut jamais", "elles sont trop montagneuses"),
    Q("Une grande partie de l'eau du Grand Nouméa vient :", "de captages et barrages de la chaîne (Dumbéa)", "de la mer dessalée uniquement", "d'Australie", "des glaciers"),
    Q("La saison sèche en Nouvelle-Calédonie se situe surtout :", "de septembre à novembre", "de janvier à mars", "toute l'année", "jamais"),
    Q("L'érosion des sols miniers en Nouvelle-Calédonie provoque :", "l'envasement des rivières et du lagon", "la création de glaciers", "l'arrêt des pluies", "plus d'eau potable"),
    Q("Les feux de brousse menacent la ressource en eau car :", "les sols dénudés retiennent moins l'eau", "ils créent de la pluie", "ils remplissent les nappes", "ils dessalent la mer"),
    Q("En cas de cyclone, une menace pour l'eau potable est :", "la contamination des réseaux", "le gel des tuyaux", "l'excès de sel dans la pluie", "l'évaporation totale"),
    Q("Le reboisement des bassins versants aide à :", "protéger les sources et limiter l'érosion", "assécher les rivières", "réchauffer l'eau", "polluer les nappes"),
])

# ============================================================ L'ALIMENTATION
lot("ali", "Nourrir l'humanité : la production agricole mondiale suffirait à nourrir tout le monde, mais environ 700 à 800 millions de personnes souffrent de la faim (sous-nutrition), surtout en Afrique et en Asie du Sud.", [
    Q(VOC("sous-nutrition"), "le fait de ne pas manger assez de calories", "manger trop", "manger trop sucré", "être végétarien"),
    Q(VOC("malnutrition"), "une alimentation mal équilibrée (carences ou excès)", "un repas en famille", "un jeûne religieux d'un jour", "une recette"),
    Q("Environ combien de personnes souffrent de la faim dans le monde ?", "700 à 800 millions", "7 milliards", "quelques milliers", "personne"),
    Q("La faim touche surtout :", "l'Afrique subsaharienne et l'Asie du Sud", "l'Europe du Nord", "l'Amérique du Nord", "l'Australie"),
    Q(VOC("famine"), "un manque extrême de nourriture qui provoque de nombreux morts", "une forte envie de manger", "un régime", "une fête"),
    Q(VOC("sécurité alimentaire"), "un accès de tous à une nourriture suffisante et saine", "des caméras dans les supermarchés", "un contrôle des restaurants uniquement", "une assurance"),
    Q("La faim s'explique souvent par :", "la pauvreté, les guerres et les crises climatiques", "le manque total de terres sur Terre", "le froid", "l'excès d'agriculteurs"),
    Q("La FAO est l'organisation de l'ONU pour :", "l'alimentation et l'agriculture", "la santé", "l'éducation", "le commerce"),
])
lot("ali", "La surnutrition et l'obésité augmentent dans le monde (plus d'un milliard de personnes obèses), y compris dans les pays émergents ; c'est la « double charge » de la malnutrition.", [
    Q(VOC("obésité"), "un excès de poids important dangereux pour la santé", "une maigreur extrême", "une allergie", "un sport"),
    Q("L'obésité augmente notamment à cause :", "des aliments transformés très sucrés et gras et de la sédentarité", "du sport", "des fruits", "de l'eau"),
    Q(VOC("sédentarité"), "le manque d'activité physique", "le fait d'être nomade", "la marche", "le sport intensif"),
    Q("La « double charge » de la malnutrition, c'est :", "la coexistence de la faim et de l'obésité", "manger deux fois", "deux repas par jour", "le prix double"),
    Q("En Nouvelle-Calédonie et dans le Pacifique, un problème de santé important est :", "l'obésité et le diabète", "le scorbut", "la famine permanente", "l'excès de poisson"),
    Q("Une alimentation équilibrée contient beaucoup de :", "fruits et légumes", "sodas", "bonbons", "chips"),
    Q(VOC("malbouffe"), "une alimentation de mauvaise qualité (trop grasse, sucrée, salée)", "la cuisine traditionnelle", "les légumes", "les repas de cantine équilibrés"),
    Q("Le Nutri-Score sur les emballages indique :", "la qualité nutritionnelle d'un aliment", "le prix", "la date de fabrication", "le pays d'origine"),
])
lot("ali", "Produire plus : la « révolution verte » (années 1960-1970, Inde, Asie) avec semences sélectionnées, engrais, irrigation ; mécanisation ; OGM ; agriculture intensive.", [
    Q(VOC("révolution verte"), "l'augmentation des rendements agricoles grâce aux semences, engrais et irrigation", "une révolution politique", "un parti écologiste", "le printemps"),
    Q("La révolution verte a surtout eu lieu dans les années :", "1960-1970", "1800-1810", "2020-2030", "1900-1910"),
    Q("Un pays emblématique de la révolution verte est :", "l'Inde", "la Norvège", "le Groenland", "l'Islande"),
    Q(VOC("OGM"), "un organisme génétiquement modifié", "un organe très grand", "une organisation mondiale", "un oiseau"),
    Q(VOC("engrais"), "un produit qui enrichit le sol pour faire pousser les plantes", "un insecte", "un outil", "un produit pour tuer les mauvaises herbes"),
    Q(VOC("pesticide"), "un produit qui tue les insectes ou les maladies des plantes", "un engrais naturel", "une graine", "une machine"),
    Q("Un inconvénient de l'agriculture intensive est :", "la pollution des sols et de l'eau", "des rendements trop faibles", "le manque de machines", "l'absence de production"),
    Q(VOC("mécanisation"), "l'utilisation de machines (tracteurs, moissonneuses)", "le travail à la main", "l'élevage de chevaux", "la cueillette"),
])
lot("ali", "Les grands producteurs et exportateurs : riz (Chine, Inde ; exporté surtout par l'Inde), blé (Russie, premier exportateur ; États-Unis, Canada, France, Ukraine), soja (Brésil, États-Unis), maïs (États-Unis).", [
    Q("Le premier exportateur mondial de blé est :", "la Russie", "le Japon", "le Nigeria", "l'Islande"),
    Q("Le premier exportateur mondial de riz est :", "l'Inde", "la France", "le Canada", "l'Égypte"),
    Q("Le premier exportateur mondial de soja est :", "le Brésil", "la Chine", "la France", "l'Australie"),
    Q("Le premier producteur mondial de maïs est :", "les États-Unis", "le Japon", "l'Égypte", "la Norvège"),
    Q("L'Ukraine est surnommée :", "le grenier à blé de l'Europe", "le jardin de l'Asie", "le désert de l'Europe", "le château d'eau de l'Afrique"),
    Q("La France est en Europe le premier producteur :", "agricole", "de pétrole", "de riz", "de café"),
    Q("Le riz est surtout cultivé et consommé en :", "Asie", "Europe du Nord", "Amérique du Nord", "Océanie"),
    Q("Le soja brésilien sert surtout à nourrir :", "le bétail en Chine et en Europe", "les poissons", "les voitures", "les habitants d'Amazonie uniquement"),
])
lot("ali", "Les échanges agricoles : produits tropicaux (café, cacao, banane) exportés vers les pays riches ; dépendance alimentaire de nombreux pays importateurs ; flambées des prix.", [
    Q(VOC("dépendance alimentaire"), "le fait de devoir importer une grande partie de sa nourriture", "l'addiction au chocolat", "la production de toute sa nourriture", "l'interdiction de manger"),
    Q("Le premier producteur mondial de cacao est :", "la Côte d'Ivoire", "la Suisse", "la Belgique", "la France"),
    Q("Le premier producteur mondial de café est :", "le Brésil", "l'Italie", "la France", "le Japon"),
    Q("La Nouvelle-Calédonie importe :", "une grande partie de son alimentation", "aucun aliment", "uniquement du poisson", "uniquement de l'eau"),
    Q(VOC("culture d'exportation"), "une culture destinée à être vendue à l'étranger", "une culture pour sa famille", "une culture d'appartement", "une culture interdite"),
    Q("Une hausse brutale du prix du blé peut provoquer :", "des émeutes de la faim", "une baisse de la faim", "une fête nationale", "l'arrêt du commerce"),
    Q(VOC("agrobusiness"), "l'ensemble des grandes entreprises de l'agriculture et de l'alimentation", "le jardinage", "la cueillette", "le marché du village"),
    Q("La banane exportée vers l'Europe vient surtout :", "d'Amérique latine et des Antilles", "de Norvège", "du Canada", "de Sibérie"),
])
lot("ali", "Produire autrement : agriculture biologique, agroécologie, circuits courts, réduction du gaspillage (environ un tiers de la nourriture produite est perdue ou gaspillée), agriculture urbaine.", [
    Q("Quelle part de la nourriture produite dans le monde est perdue ou gaspillée ?", "environ un tiers", "presque rien", "les trois quarts", "la totalité"),
    Q(VOC("agriculture biologique"), "une agriculture sans pesticides ni engrais chimiques de synthèse", "une agriculture avec OGM", "une agriculture en laboratoire", "une agriculture intensive"),
    Q(VOC("circuit court"), "une vente directe ou avec un seul intermédiaire entre producteur et consommateur", "un court-circuit électrique", "une course rapide", "un supermarché géant"),
    Q(VOC("agroécologie"), "une agriculture qui s'appuie sur le fonctionnement de la nature", "une agriculture chimique", "une usine agroalimentaire", "l'écologie urbaine"),
    Q(VOC("agriculture urbaine"), "la culture de légumes en ville (toits, jardins partagés)", "l'agriculture des banlieues lointaines", "l'élevage industriel", "la pêche en ville"),
    Q("Un geste contre le gaspillage alimentaire est :", "acheter uniquement ce dont on a besoin", "jeter les restes", "acheter en trop", "laisser périmer les produits"),
    Q("Les marchés de producteurs en Nouvelle-Calédonie favorisent :", "les circuits courts", "les importations lointaines", "le gaspillage", "les produits surgelés"),
    Q("Le *bougna*, plat kanak cuit à l'étouffée, utilise des produits locaux comme :", "l'igname, le taro et la patate douce", "le blé et le seigle", "la pomme de terre et le chou", "le riz et le soja importés"),
])
lot("ali", "Les ressources de la mer : pêche (surpêche menaçant certaines espèces), aquaculture (en forte hausse, surtout en Asie), poisson, source importante de protéines.", [
    Q(VOC("surpêche"), "une pêche trop intensive qui menace le renouvellement des poissons", "une pêche à la ligne", "une pêche interdite aux enfants", "une pêche en rivière"),
    Q("La première région productrice de l'aquaculture est :", "l'Asie", "l'Europe", "l'Afrique", "l'Océanie"),
    Q("Le premier producteur mondial de poisson (pêche et aquaculture) est :", "la Chine", "la France", "la Suisse", "le Canada"),
    Q(VOC("quota de pêche"), "une quantité maximale de poisson que l'on a le droit de pêcher", "un bateau", "un filet", "un poisson rare"),
    Q("En Nouvelle-Calédonie, l'espèce élevée en aquaculture et exportée est :", "la crevette", "le saumon", "la truite", "le homard bleu"),
    Q("Le thon pêché dans la ZEE calédonienne est surtout :", "le thon germon et le thon jaune", "le thon rouge de Méditerranée", "le thon des glaces", "le thon d'eau douce"),
    Q("Les poissons sont une source importante de :", "protéines", "sucres", "vitamines artificielles", "graisses saturées uniquement"),
    Q(VOC("pêche durable"), "une pêche qui préserve les stocks de poissons", "une pêche maximale", "une pêche interdite", "une pêche à l'explosif"),
])
lot("ali", "Calculer avec l'alimentation : rendement (tonnes par hectare), part d'importations, ration (calories par jour, environ 2 000 à 2 500 pour un adulte).", [
    Q("Un champ de 10 hectares produit 50 tonnes de blé. Son rendement est de :", "5 tonnes par hectare", "50 tonnes par hectare", "0,5 tonne par hectare", "500 tonnes par hectare"),
    Q("Un adulte a besoin en moyenne chaque jour d'environ :", "2 000 à 2 500 calories", "200 calories", "20 000 calories", "50 calories"),
    Q("Un pays importe 30 000 t de riz sur 40 000 t consommées. Il importe :", "75 % de son riz", "30 % de son riz", "25 % de son riz", "130 % de son riz"),
    Q("Un hectare mesure :", "10 000 m²", "100 m²", "1 km²", "1 000 m²"),
    Q("La production passe de 2 à 6 tonnes par hectare. Le rendement est multiplié par :", "3", "4", "2", "12"),
    Q("Sur 1 000 kg de nourriture, un tiers gaspillé représente environ :", "333 kg", "100 kg", "500 kg", "33 kg"),
    Q("Un kilomètre carré contient :", "100 hectares", "10 hectares", "1 000 hectares", "1 hectare"),
    Q("Une exploitation de 500 hectares mesure :", "5 km²", "50 km²", "0,5 km²", "500 km²"),
])

# ============================================================ CHANGEMENT GLOBAL ET RISQUES
lot("ris", "Le changement climatique : réchauffement d'environ 1,2 °C depuis l'ère préindustrielle, dû surtout aux gaz à effet de serre (CO2, méthane) émis par les activités humaines. Le GIEC rassemble les scientifiques.", [
    Q(VOC("effet de serre"), "le phénomène par lequel certains gaz retiennent la chaleur près de la Terre", "une serre de jardin", "le froid des pôles", "la pollution sonore"),
    Q("Le principal gaz à effet de serre lié aux activités humaines est :", "le dioxyde de carbone (CO2)", "l'oxygène", "l'azote", "l'hélium"),
    Q("Le GIEC est :", "le groupe d'experts sur l'évolution du climat", "une entreprise pétrolière", "une ONG sportive", "un satellite"),
    Q("Depuis l'ère préindustrielle, la Terre s'est réchauffée d'environ :", "1,2 °C", "10 °C", "0,01 °C", "5 °C"),
    Q("L'accord de Paris (2015) vise à limiter le réchauffement bien en dessous de :", "2 °C", "10 °C", "0,5 °C", "5 °C"),
    Q("Le méthane, autre gaz à effet de serre, est émis notamment par :", "l'élevage des ruminants", "les panneaux solaires", "les éoliennes", "les arbres"),
    Q(VOC("COP"), "la conférence annuelle des pays sur le climat", "un policier", "une coupe de football", "une entreprise"),
    Q("La déforestation aggrave le réchauffement car :", "les arbres absorbent le CO2", "les arbres produisent du CO2 uniquement", "les forêts refroidissent la mer", "elle augmente la pluie"),
])
lot("ris", "Les effets du changement global : montée du niveau des mers, fonte des glaciers et de la banquise, événements extrêmes (canicules, sécheresses, cyclones plus intenses), menaces sur la biodiversité.", [
    Q("Une conséquence du réchauffement climatique est :", "la fonte des glaciers", "la baisse du niveau de la mer", "plus de neige partout", "le refroidissement des océans"),
    Q(VOC("canicule"), "une période de très forte chaleur", "une période de froid", "une tempête de neige", "une marée"),
    Q("Les États insulaires les plus menacés par la montée des eaux sont par exemple :", "Tuvalu et Kiribati", "la Suisse et l'Autriche", "le Tibet et la Mongolie", "le Canada et la Russie"),
    Q(VOC("réfugié climatique"), "une personne qui doit partir à cause des effets du climat", "un touriste", "un météorologue", "un explorateur polaire"),
    Q("Le réchauffement de l'océan menace particulièrement :", "les récifs coralliens", "les glaciers de l'Himalaya uniquement", "les déserts", "les volcans"),
    Q("Depuis 1900, le niveau moyen des mers a monté d'environ :", "20 cm", "2 m", "2 mm", "20 m"),
    Q("En Nouvelle-Calédonie, le réchauffement menace :", "le corail du lagon et le littoral", "les pistes de ski", "les glaciers", "les forêts de sapins"),
    Q(VOC("événement climatique extrême"), "un phénomène très violent ou exceptionnel (canicule, cyclone, inondation)", "une belle journée", "un temps normal", "une fête"),
])
lot("ris", "Le risque = un aléa (phénomène possible) × des enjeux (personnes, biens exposés) × la vulnérabilité. Risques naturels (cyclones, séismes) et risques technologiques (usines, centrales).", [
    Q(VOC("aléa"), "un phénomène naturel ou technologique qui peut se produire", "une victime", "une assurance", "un plan d'évacuation"),
    Q(VOC("enjeux (dans un risque)"), "les personnes et les biens qui peuvent être touchés", "les jeux de hasard", "les phénomènes naturels", "les scientifiques"),
    Q(VOC("vulnérabilité"), "la fragilité d'un territoire face à un aléa", "la force d'un pays", "la richesse d'une ville", "la vitesse du vent"),
    Q("Il n'y a pas de risque si :", "il n'y a ni habitants ni biens exposés", "il y a beaucoup d'habitants", "la ville est grande", "il fait beau"),
    Q(VOC("risque technologique"), "un risque lié aux activités humaines (usines, transport de produits dangereux)", "un risque de panne d'ordinateur uniquement", "un risque naturel", "un jeu vidéo"),
    Q(VOC("catastrophe"), "un événement qui cause d'importants dégâts humains et matériels", "un événement sportif", "une fête", "une simple averse"),
    Q("Un pays riche est en général moins vulnérable car :", "il a des moyens de prévention et de secours", "il a moins d'aléas naturels", "il n'a pas d'habitants", "il n'a pas d'usines"),
    Q("Le principal risque naturel en Nouvelle-Calédonie est :", "le cyclone", "l'avalanche", "le volcan actif", "la tempête de neige"),
])
lot("ris", "Les grandes catastrophes industrielles : Seveso (Italie, 1976), Bhopal (Inde, 1984), Tchernobyl (Ukraine, 1986), AZF (Toulouse, 2001), Fukushima (Japon, 2011), Lubrizol (Rouen, 2019).", [
    Q("La catastrophe nucléaire de Tchernobyl a eu lieu en :", "1986", "2011", "1976", "2001"),
    Q("La catastrophe chimique de Bhopal, la plus meurtrière de l'histoire industrielle, a eu lieu en :", "Inde", "France", "Japon", "Italie"),
    Q("L'explosion de l'usine AZF a eu lieu à :", "Toulouse", "Rouen", "Lyon", "Marseille"),
    Q("La catastrophe nucléaire de Fukushima a été provoquée par :", "un séisme suivi d'un tsunami", "un incendie de forêt", "une erreur de pilote d'avion", "un cyclone"),
    Q("La directive européenne sur les sites industriels dangereux porte le nom de :", "Seveso", "Bhopal", "Tchernobyl", "Fukushima"),
    Q("L'incendie de l'usine Lubrizol (2019) a eu lieu à :", "Rouen", "Toulouse", "Bordeaux", "Lille"),
    Q("Tchernobyl se trouve aujourd'hui en :", "Ukraine", "Russie", "Japon", "Pologne"),
    Q("Fukushima a eu lieu en :", "2011", "1986", "1984", "2001"),
])
lot("ris", "Prévenir les risques : cartes des risques (PPR), réglementation des constructions, alerte, exercices, information, plans d'évacuation, sirènes, assurances.", [
    Q(VOC("prévention"), "l'ensemble des mesures prises pour limiter les dégâts avant une catastrophe", "les secours après la catastrophe", "la reconstruction", "l'oubli"),
    Q("Un PPR (plan de prévention des risques) sert notamment à :", "interdire ou encadrer les constructions dans les zones dangereuses", "organiser les vacances", "construire des usines", "calculer les impôts"),
    Q("En Nouvelle-Calédonie, l'alerte cyclonique de niveau 2 signifie :", "qu'il faut rester à l'abri", "que l'on peut aller à la plage", "que le cyclone est fini", "qu'il faut sortir en voiture"),
    Q("Un exercice de confinement au collège sert à :", "apprendre les bons gestes en cas d'accident ou d'alerte", "faire du sport", "réviser les maths", "organiser une fête"),
    Q(VOC("résilience"), "la capacité d'un territoire à se relever après une catastrophe", "la résistance d'un mur", "l'abandon d'une ville", "la peur"),
    Q("Construire selon des normes paracycloniques permet de :", "mieux résister aux vents violents", "éviter les séismes", "empêcher la pluie", "rafraîchir la maison"),
    Q(VOC("plan d'évacuation"), "l'organisation du départ des habitants d'une zone menacée", "un plan de ville touristique", "un plan d'architecte", "une carte routière"),
    Q("Un rôle de l'État face aux risques est :", "informer et protéger la population", "provoquer les catastrophes", "interdire la météo", "supprimer les secours"),
])
lot("ris", "Les risques liés à la mine et à l'industrie en Nouvelle-Calédonie : érosion des massifs miniers, pollution des rivières et du lagon, fuites de produits chimiques (fuite d'acide à Goro en 2009), poussières.", [
    Q("L'exploitation minière sur les massifs provoque :", "l'érosion et l'envasement des rivières", "la création de glaciers", "plus de forêts", "l'arrêt des pluies"),
    Q("En 2009, l'usine du Sud (Goro) a connu :", "une fuite d'acide dans un creek", "un séisme majeur", "une explosion nucléaire", "une avalanche"),
    Q(VOC("revégétalisation"), "la replantation de végétaux sur un site dégradé", "la coupe des arbres", "la construction d'une route", "le bétonnage"),
    Q("Les poussières des usines de nickel peuvent poser des problèmes :", "de santé respiratoire", "de neige", "de manque d'eau de mer", "de bruit d'avions"),
    Q("Les sédiments venus des mines peuvent étouffer :", "les coraux du lagon", "les glaciers", "les volcans", "les déserts"),
    Q("Le transport de produits dangereux sur les routes est un risque :", "technologique", "naturel", "climatique", "biologique"),
    Q("Pour limiter l'impact des mines, la réglementation impose :", "la gestion des eaux et la réhabilitation des sites", "l'abandon des sites sans contrôle", "l'ouverture de mines en ville", "l'interdiction des forêts"),
    Q("Le Grand Sud calédonien est fragile car :", "il abrite une forte biodiversité endémique", "il est couvert de neige", "il n'a aucune plante", "il est désertique et vide de vie"),
])
lot("ris", "S'adapter et atténuer : atténuer = réduire les émissions de gaz à effet de serre ; s'adapter = se préparer aux effets (digues, végétalisation, cultures résistantes, déplacement de villages).", [
    Q(VOC("atténuation (du changement climatique)"), "la réduction des émissions de gaz à effet de serre", "l'adaptation aux canicules", "la reconstruction après un cyclone", "l'oubli du problème"),
    Q(VOC("adaptation (au changement climatique)"), "les mesures pour vivre avec les effets du réchauffement", "la réduction du CO2", "la négation du problème", "la fabrication de pétrole"),
    Q("Déplacer un village côtier menacé par la mer est une mesure :", "d'adaptation", "d'atténuation", "d'aggravation", "de pollution"),
    Q("Développer les énergies renouvelables est une mesure :", "d'atténuation", "d'adaptation uniquement", "inutile", "d'aggravation"),
    Q("Planter des arbres en ville contre les canicules est une mesure :", "d'adaptation", "de pollution", "d'aggravation", "de dépense inutile"),
    Q("Dans le Pacifique, certains villages de Fidji ont déjà été :", "déplacés à cause de la montée des eaux", "recouverts de neige", "transformés en stations de ski", "déplacés vers le désert"),
    Q(VOC("neutralité carbone"), "un équilibre entre les émissions et l'absorption de CO2", "l'absence totale de carbone sur Terre", "une couleur neutre", "un impôt"),
    Q(VOC("empreinte carbone"), "la quantité de gaz à effet de serre émise par une personne ou une activité", "la trace d'un pied dans le charbon", "un tatouage", "le poids d'un objet"),
])
lot("ris", "Les risques naturels du monde : séismes (Japon, Chili, Haïti 2010), volcans (Indonésie, Islande), cyclones (Caraïbes, Pacifique), inondations (Bangladesh), tsunamis (océan Indien 2004).", [
    Q("Le tsunami de 2004 a frappé surtout :", "l'océan Indien (Indonésie, Thaïlande, Sri Lanka)", "la Méditerranée", "l'océan Arctique", "le lac Léman"),
    Q("Le séisme de 2010 qui a dévasté Port-au-Prince a eu lieu en :", "Haïti", "Japon", "Chili", "Italie"),
    Q("Le pays le plus touché par les inondations de mousson est :", "le Bangladesh", "l'Égypte", "le Groenland", "la Suisse"),
    Q("La « ceinture de feu du Pacifique » est une zone :", "de volcans et de séismes autour du Pacifique", "de forêts en feu", "de déserts chauds", "d'usines"),
    Q("Les cyclones se forment au-dessus :", "des océans tropicaux chauds", "des déserts", "des pôles", "des montagnes"),
    Q("Dans l'Atlantique Nord, un cyclone tropical s'appelle :", "un ouragan", "un typhon", "un blizzard", "un mistral"),
    Q("Dans le Pacifique Nord-Ouest (Asie), un cyclone s'appelle :", "un typhon", "un ouragan", "un tsunami", "une mousson"),
    Q("L'échelle qui mesure la magnitude d'un séisme est :", "l'échelle de Richter", "l'échelle de Beaufort", "l'échelle de Celsius", "l'échelle de Mercator"),
])


# ============================================================ BUILD
THEMES = {"dem": ("La croissance démographique", "C0392B"), "dev": ("Richesse et pauvreté", "6A4C93"),
          "ene": ("L'énergie, une ressource à gérer", "C77F0A"), "eau": ("L'eau, une ressource essentielle", "1F6FA8"),
          "ali": ("Nourrir l'humanité", "2E7D6B"), "ris": ("Changement global et risques", "8A5A2B")}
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
open(f"{OUT}/geo5.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'géographie', "questions ; fallback:", FALLBACK)
