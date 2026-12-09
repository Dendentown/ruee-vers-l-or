"""Banque Géographie 6ème (programme du cycle 3) :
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

# Banque Géographie 6ème (cycle 3) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
VOC = lambda m: f"Que signifie le mot « {m} » ?"

# ============================================================ HABITER UNE MÉTROPOLE
lot("met", "Une métropole est une très grande ville qui concentre population, emplois, pouvoirs et services, et qui rayonne sur un vaste territoire.", [
    Q(VOC("métropole"), "une très grande ville qui concentre les pouvoirs et les activités", "un petit village de montagne", "une ville sans habitants", "un pays d'Europe"),
    Q(VOC("agglomération"), "une ville centre et ses banlieues qui forment un ensemble continu", "un tas de pierres", "une ville isolée", "une zone agricole"),
    Q(VOC("banlieue"), "l'ensemble des communes qui entourent la ville centre", "le centre historique", "la campagne lointaine", "le port"),
    Q(VOC("périurbanisation"), "l'extension de la ville vers les campagnes proches", "la destruction des villes", "le retour à la vie nomade", "la construction de gratte-ciel"),
    Q(VOC("étalement urbain"), "l'avancée de la ville sur les espaces agricoles et naturels", "le rétrécissement d'une ville", "la hauteur des immeubles", "la largeur des rues"),
    Q(VOC("mobilité pendulaire"), "le trajet quotidien entre domicile et travail", "un voyage autour du monde", "un déménagement", "une horloge"),
    Q(VOC("quartier des affaires"), "un quartier de bureaux et de sièges d'entreprises", "un quartier de fermes", "un marché aux puces", "un quartier de maisons individuelles"),
    Q(VOC("urbanisation"), "la hausse de la part des citadins dans la population", "la plantation d'arbres en ville", "la fermeture des usines", "le dépeuplement des villes"),
])
lot("met", "Les grandes métropoles du monde : Tokyo (la plus peuplée, environ 37 millions d'habitants), Delhi, Shanghai, São Paulo, Mexico, Le Caire, Mumbai, New York, Lagos.", [
    Q("Quelle est l'agglomération la plus peuplée du monde ?", "Tokyo", "Paris", "Londres", "Sydney"),
    Q("Dans quel pays se trouve la métropole de São Paulo ?", "le Brésil", "l'Argentine", "le Mexique", "le Portugal"),
    Q("Dans quel pays se trouve Lagos, la plus grande métropole d'Afrique de l'Ouest ?", "le Nigeria", "le Kenya", "l'Égypte", "le Maroc"),
    Q("Dans quel pays se trouve Mumbai ?", "l'Inde", "la Chine", "le Pakistan", "le Japon"),
    Q("Le Caire est la capitale de :", "l'Égypte", "l'Algérie", "le Soudan", "la Libye"),
    Q("Shanghai est une métropole de :", "Chine", "Japon", "Corée du Sud", "Vietnam"),
    Q("Quelle métropole est la plus peuplée d'Europe de l'Ouest avec Londres ?", "Paris", "Lyon", "Rome", "Lisbonne"),
    Q("New York se trouve :", "aux États-Unis", "au Canada", "au Royaume-Uni", "en Australie"),
])
lot("met", "Les inégalités dans les métropoles : quartiers riches et pauvres, bidonvilles (*favelas* au Brésil, Dharavi à Mumbai), accès inégal à l'eau, au logement, aux transports.", [
    Q(VOC("bidonville"), "un quartier d'habitations précaires construites avec des matériaux de récupération", "un quartier de luxe", "une zone industrielle", "un parc"),
    Q("Au Brésil, les bidonvilles s'appellent :", "les favelas", "les townships", "les banlieues", "les pueblos"),
    Q("Dharavi, l'un des plus grands bidonvilles d'Asie, se trouve à :", "Mumbai", "Tokyo", "Pékin", "Bangkok"),
    Q(VOC("ségrégation spatiale"), "la séparation des groupes sociaux dans des quartiers différents", "le tri des déchets", "la séparation des continents", "la division d'une carte"),
    Q("Dans les métropoles des pays pauvres, une partie des habitants n'a pas accès :", "à l'eau potable et à l'assainissement", "au soleil", "à l'air", "aux rues"),
    Q(VOC("quartier résidentiel fermé"), "un quartier aisé protégé par des murs et des gardiens", "une prison", "un quartier en travaux", "une zone portuaire"),
    Q(VOC("économie informelle"), "les petits métiers non déclarés", "les grandes banques", "les usines automatisées", "les ministères"),
    Q("Les bidonvilles se développent surtout à cause :", "de l'exode rural et du manque de logements", "du tourisme", "du froid", "des tremblements de terre uniquement"),
])
lot("met", "Les problèmes des métropoles : embouteillages, pollution de l'air, bruit, prix des logements, temps de transport, îlots de chaleur.", [
    Q(VOC("embouteillage"), "un bouchon de circulation", "une bouteille", "un parking", "une autoroute vide"),
    Q(VOC("îlot de chaleur urbain"), "une zone de ville plus chaude que la campagne voisine", "une petite île tropicale", "un radiateur", "un quartier en feu"),
    Q(VOC("pollution atmosphérique"), "la pollution de l'air", "la pollution de l'eau", "la pollution du sol", "le bruit"),
    Q("Une cause principale de la pollution de l'air en ville est :", "la circulation automobile", "les arbres", "les parcs", "les vélos"),
    Q("Dans les métropoles, le prix élevé des logements pousse beaucoup d'habitants :", "à habiter loin du centre", "à vivre dans les parcs", "à quitter le pays", "à ne plus travailler"),
    Q(VOC("heure de pointe"), "le moment où la circulation est la plus forte", "le sommet d'une montagne", "midi pile", "l'heure du coucher"),
    Q("Le bruit en ville vient surtout :", "des transports", "des forêts", "des rivières", "des oiseaux"),
    Q("Les métropoles produisent beaucoup :", "de déchets", "de neige", "de pétrole brut", "de forêts"),
])
lot("met", "La ville de demain : ville durable, transports en commun (métro, tramway, bus), pistes cyclables, écoquartiers, végétalisation, énergies renouvelables, recyclage.", [
    Q(VOC("ville durable"), "une ville qui respecte l'environnement et ses habitants aujourd'hui et demain", "une ville très ancienne", "une ville en pierre", "une ville sans habitants"),
    Q(VOC("écoquartier"), "un quartier conçu pour limiter son impact sur l'environnement", "un quartier d'écoles", "un quartier de commerces", "un quartier industriel"),
    Q("Pour réduire la pollution, les villes développent :", "les transports en commun et le vélo", "les autoroutes urbaines", "les parkings géants", "les voitures individuelles"),
    Q(VOC("végétaliser"), "planter des végétaux (arbres, toits verts)", "manger des légumes", "couper les arbres", "bétonner"),
    Q(VOC("covoiturage"), "partager une voiture à plusieurs pour un même trajet", "conduire seul", "louer un camion", "prendre l'avion"),
    Q(VOC("tramway"), "un transport en commun sur rails dans la ville", "un téléphérique de montagne", "un bateau", "un avion léger"),
    Q("Une ville intelligente (*smart city*) utilise :", "le numérique pour mieux gérer l'énergie et les transports", "uniquement des chevaux", "des moulins", "aucune technologie"),
    Q(VOC("énergie renouvelable"), "une énergie qui ne s'épuise pas, comme le soleil ou le vent", "le charbon", "le pétrole", "le gaz naturel"),
])
lot("met", "Le Grand Nouméa : Nouméa, Dumbéa, Mont-Dore et Païta regroupent environ deux tiers des habitants de la Nouvelle-Calédonie ; congestion routière, Néobus, étalement urbain.", [
    Q("Quelles communes forment le Grand Nouméa avec Nouméa ?", "Dumbéa, Mont-Dore et Païta", "Koné, Pouembout et Voh", "Lifou, Maré et Ouvéa", "Bourail, La Foa et Thio"),
    Q("Environ quelle part des Calédoniens vit dans le Grand Nouméa ?", "les deux tiers", "un dixième", "la totalité", "un quart"),
    Q("Le Néobus de Nouméa est :", "une ligne de bus à haut niveau de service", "un bateau", "un train", "un téléphérique"),
    Q("Les embouteillages entre Nouméa et Païta s'expliquent surtout par :", "les trajets domicile-travail vers Nouméa", "le tourisme de neige", "les bateaux de croisière", "la pêche"),
    Q("Dans le Grand Nouméa, les nouveaux quartiers s'étendent surtout vers :", "Dumbéa et Païta", "les îles Loyauté", "le Nord", "l'île des Pins"),
    Q("Le port autonome de Nouméa sert surtout :", "à importer et exporter les marchandises (nickel, conteneurs)", "à la pêche à la baleine", "aux sous-marins", "à la course à la voile uniquement"),
    Q("Les « squats » autour de Nouméa sont :", "des habitats spontanés et précaires", "des quartiers de luxe", "des hôtels", "des parcs naturels"),
    Q("Nouméa est la capitale :", "de la Nouvelle-Calédonie", "de l'Australie", "du Vanuatu", "des Fidji"),
])
lot("met", "Une métropole est une ville mondiale quand elle a un rayonnement planétaire : sièges d'entreprises, bourse, grands aéroports, sièges d'organisations internationales, culture.", [
    Q("Ce qui fait d'une métropole une ville mondiale, c'est surtout :", "son rayonnement sur le monde entier", "son nombre d'arbres", "son climat", "son altitude"),
    Q("New York accueille le siège :", "de l'ONU", "de l'Union européenne", "du Comité olympique", "de la FIFA"),
    Q("Un hub aéroportuaire est :", "un grand aéroport de correspondances", "une petite piste en terre", "un port de pêche", "une gare routière"),
    Q("Les sièges sociaux des grandes entreprises se trouvent surtout :", "dans les quartiers d'affaires des métropoles", "dans les villages", "dans les déserts", "en haute montagne"),
    Q("La Défense est le quartier d'affaires de :", "Paris", "Lyon", "Marseille", "Nouméa"),
    Q("Wall Street, quartier de la bourse, se trouve à :", "New York", "Londres", "Tokyo", "Chicago"),
    Q("La City est le quartier financier de :", "Londres", "Paris", "New York", "Sydney"),
    Q("Les métropoles mondiales sont reliées entre elles par :", "des réseaux d'avions, de câbles internet et de capitaux", "des chemins de terre", "des rivières", "des pigeons voyageurs"),
])
lot("met", "Lire un paysage urbain : centre historique, quartier d'affaires (gratte-ciel), grands ensembles, zones pavillonnaires, zones commerciales et industrielles en périphérie.", [
    Q(VOC("zone pavillonnaire"), "un quartier de maisons individuelles avec jardin", "un quartier de tours", "une zone de bureaux", "un marché"),
    Q(VOC("grand ensemble"), "un quartier d'immeubles collectifs (barres et tours)", "une grande famille", "un centre commercial", "un stade"),
    Q(VOC("centre historique"), "le cœur ancien de la ville", "la périphérie récente", "la zone industrielle", "l'aéroport"),
    Q(VOC("gratte-ciel"), "un immeuble très haut", "un avion", "une montagne", "une antenne"),
    Q(VOC("zone commerciale"), "un espace de grands magasins en périphérie", "une école", "une plage", "une forêt"),
    Q(VOC("friche industrielle"), "un ancien site d'usine abandonné", "un champ de blé", "un jardin public", "un port de plaisance"),
    Q(VOC("rocade"), "une route qui contourne la ville", "une montagne", "une rivière", "une place"),
    Q(VOC("CBD"), "le quartier central des affaires", "une chaîne de télévision", "un aéroport", "un hôpital"),
])

# ============================================================ HABITER UN ESPACE DE FAIBLE DENSITÉ
lot("fai", "La densité de population est le nombre moyen d'habitants par km². Un espace de faible densité a peu d'habitants pour une grande surface.", [
    Q(VOC("densité de population"), "le nombre moyen d'habitants par km²", "le nombre total d'habitants", "la taille d'un pays", "le nombre de villes"),
    Q("Un territoire de 100 km² avec 500 habitants a une densité de :", "5 hab./km²", "50 hab./km²", "500 hab./km²", "0,5 hab./km²"),
    Q("Un territoire de 20 km² avec 2 000 habitants a une densité de :", "100 hab./km²", "10 hab./km²", "1 000 hab./km²", "40 000 hab./km²"),
    Q("Un espace de faible densité est un espace :", "peu peuplé", "très peuplé", "très petit", "très chaud"),
    Q("Laquelle de ces régions est un espace de faible densité ?", "le Sahara", "le delta du Nil", "l'île de Java", "la région parisienne"),
    Q("Une densité de 1 000 hab./km² correspond à :", "un espace très densément peuplé", "un désert", "une forêt vierge", "une banquise"),
    Q("La densité s'exprime en :", "habitants par km²", "km par habitant", "habitants par an", "km² par pays"),
    Q("Un territoire de 1 000 km² avec 10 habitants a une densité de :", "0,01 hab./km²", "100 hab./km²", "10 hab./km²", "1 hab./km²"),
])
lot("fai", "Les contraintes naturelles qui limitent le peuplement : le froid (pôles, haute montagne), la sécheresse (déserts), la chaleur humide (forêt équatoriale), le relief.", [
    Q("La principale contrainte d'un désert chaud est :", "le manque d'eau", "le froid", "la neige", "la forêt"),
    Q("La principale contrainte des régions polaires est :", "le froid", "la chaleur", "la sécheresse uniquement", "les volcans"),
    Q("La principale contrainte de la haute montagne est :", "le relief, l'altitude et le froid", "la mer", "la sécheresse uniquement", "la chaleur"),
    Q("Une contrainte naturelle est :", "un élément du milieu qui rend la vie humaine difficile", "une loi votée", "une route", "un impôt"),
    Q("Le plus grand désert chaud du monde est :", "le Sahara", "le Gobi", "l'Atacama", "le Kalahari"),
    Q("Le désert le plus sec du monde (hors Antarctique) est :", "l'Atacama", "le Sahara", "le Gobi", "la Patagonie"),
    Q("Dans la forêt équatoriale, la vie est difficile surtout à cause :", "de la chaleur humide et de la végétation dense", "du froid", "du manque d'eau", "de la neige"),
    Q("Le continent le plus froid est :", "l'Antarctique", "l'Europe", "l'Asie", "l'Amérique du Nord"),
])
lot("fai", "Habiter un désert : nomades éleveurs (Touaregs), oasis (point d'eau et palmeraie), forages, mines, tourisme, villes nouvelles irriguées.", [
    Q(VOC("oasis"), "un lieu du désert où il y a de l'eau et de la végétation", "une montagne", "une ville portuaire", "un lac salé géant"),
    Q("Les Touaregs sont un peuple traditionnellement nomade du :", "Sahara", "Groenland", "Amazonie", "Himalaya"),
    Q(VOC("nomade"), "qui se déplace sans habitation fixe", "qui habite toujours au même endroit", "qui vit en ville", "qui pêche en mer"),
    Q("Dans une oasis, on cultive surtout :", "des palmiers-dattiers", "du blé d'hiver", "des sapins", "du riz inondé"),
    Q(VOC("irrigation"), "l'apport d'eau aux cultures par des canaux ou des pompes", "l'arrosage des rues", "la pluie", "l'inondation"),
    Q(VOC("forage"), "un puits profond pour chercher de l'eau ou du pétrole", "une coupe de bois", "un labour", "une route"),
    Q("Le Sahara attire des entreprises pour :", "le pétrole, le gaz et les minerais", "le bois", "la pêche", "la neige"),
    Q(VOC("sédentaire"), "qui habite au même endroit", "qui se déplace sans cesse", "qui vit sur un bateau", "qui voyage en avion"),
])
lot("fai", "Habiter la forêt amazonienne : peuples autochtones, fronts pionniers, déforestation (élevage, soja, routes, mines), biodiversité, parcs protégés.", [
    Q("La plus grande forêt tropicale du monde est :", "l'Amazonie", "la forêt des Landes", "la taïga", "la forêt du Congo"),
    Q(VOC("déforestation"), "la destruction de la forêt", "la plantation d'arbres", "la protection des forêts", "la récolte des fruits"),
    Q(VOC("biodiversité"), "la diversité des êtres vivants", "un produit bio", "la diversité des villes", "le nombre d'habitants"),
    Q(VOC("front pionnier"), "une zone où l'on défriche pour s'installer et exploiter de nouvelles terres", "une frontière militaire", "un front de mer", "une ligne de chemin de fer"),
    Q("En Amazonie, on déboise surtout pour :", "l'élevage et la culture du soja", "le ski", "la pêche en mer", "les gratte-ciel"),
    Q("Les peuples autochtones d'Amazonie vivent surtout de :", "la chasse, la pêche, la cueillette et de petites cultures", "l'industrie automobile", "la finance", "le tourisme de luxe"),
    Q("L'Amazonie s'étend surtout sur le territoire :", "du Brésil", "du Mexique", "du Chili", "de l'Argentine"),
    Q("Pour protéger la forêt, on crée :", "des parcs et des réserves", "des autoroutes", "des mines", "des barrages géants uniquement"),
])
lot("fai", "Habiter les espaces froids : Inuits du Grand Nord, Sibérie, Groenland ; ressources (pétrole, gaz), bases scientifiques, tourisme, réchauffement climatique.", [
    Q("Les Inuits vivent surtout :", "dans l'Arctique (Canada, Groenland, Alaska)", "dans le Sahara", "en Amazonie", "en Australie"),
    Q("La Sibérie se trouve en :", "Russie", "Chine", "Canada", "Norvège"),
    Q("Le Groenland est rattaché :", "au Danemark", "au Canada", "aux États-Unis", "à la Norvège"),
    Q(VOC("banquise"), "la glace de mer", "un glacier de montagne", "une maison de glace", "une plage"),
    Q("En Antarctique, on trouve surtout :", "des bases scientifiques", "des villes", "des fermes", "des usines"),
    Q("Le réchauffement climatique dans l'Arctique provoque :", "la fonte des glaces", "l'augmentation de la banquise", "plus de neige partout", "la disparition de la mer"),
    Q("Le sous-sol de l'Arctique est riche en :", "pétrole et gaz", "café", "bois tropical", "coton"),
    Q(VOC("pergélisol"), "un sol gelé en permanence", "un sol volcanique", "un sol de désert", "un sol cultivé"),
])
lot("fai", "Les espaces agricoles : agriculture intensive (gros rendements, machines, engrais) ou extensive (grandes surfaces, peu de moyens) ; vivrière (pour se nourrir) ou commerciale (pour vendre).", [
    Q(VOC("agriculture vivrière"), "une agriculture pour nourrir sa famille", "une agriculture pour l'exportation", "une agriculture sans terre", "une agriculture en ville"),
    Q(VOC("agriculture commerciale"), "une agriculture pour vendre la production", "une agriculture pour sa famille uniquement", "un jardin public", "un élevage d'animaux de compagnie"),
    Q(VOC("agriculture intensive"), "une agriculture qui cherche les plus gros rendements avec engrais et machines", "une agriculture très lente", "une agriculture sans récoltes", "une cueillette en forêt"),
    Q(VOC("agriculture extensive"), "une agriculture sur de grandes surfaces avec peu de moyens", "une agriculture sous serre", "une agriculture en ville", "une agriculture hors-sol"),
    Q(VOC("rendement"), "la quantité produite par hectare", "le prix d'un tracteur", "la taille d'une ferme", "le salaire d'un agriculteur"),
    Q("Les rizières en terrasses se trouvent surtout :", "en Asie du Sud-Est", "au Sahara", "en Antarctique", "au Groenland"),
    Q("La *Corn Belt* (ceinture du maïs) se trouve :", "aux États-Unis", "en France", "en Inde", "en Australie"),
    Q(VOC("élevage extensif"), "un élevage sur de grands espaces avec peu d'animaux par hectare", "un élevage en batterie", "un élevage d'insectes", "un élevage en appartement"),
])
lot("fai", "Habiter un espace rural en France et en Nouvelle-Calédonie : la Brousse, les tribus, l'agriculture, l'élevage bovin, les services éloignés, le tourisme vert.", [
    Q("En Nouvelle-Calédonie, la « Brousse » désigne :", "l'intérieur et les espaces ruraux hors du Grand Nouméa", "le lagon", "le centre-ville de Nouméa", "les îles de l'Australie"),
    Q("Dans la Brousse calédonienne, une activité agricole importante est :", "l'élevage bovin", "la culture du café en serre", "la riziculture en terrasses", "la culture du blé"),
    Q("Les tribus kanak sont souvent organisées autour :", "de la chefferie et de la case", "d'un centre commercial", "d'une usine", "d'un port"),
    Q("Dans les espaces ruraux, un problème fréquent est :", "l'éloignement des services (santé, écoles, commerces)", "les embouteillages", "les gratte-ciel", "la pollution industrielle massive"),
    Q(VOC("tourisme vert"), "un tourisme dans la nature et à la campagne", "un tourisme sur les plages bondées", "un tourisme en ville", "un tourisme de shopping"),
    Q(VOC("exode rural"), "le départ des habitants des campagnes vers les villes", "l'arrivée des citadins à la campagne", "un voyage scolaire", "la migration des oiseaux"),
    Q("La Province Nord de la Nouvelle-Calédonie a pour chef-lieu :", "Koné", "Nouméa", "Lifou", "Bourail"),
    Q("Les îles Loyauté comptent notamment Lifou, Maré et :", "Ouvéa", "l'île des Pins", "Tahiti", "Efate"),
])
lot("fai", "Les espaces protégés : parcs nationaux (Yellowstone, premier au monde en 1872), réserves naturelles, patrimoine mondial de l'Unesco (lagons de Nouvelle-Calédonie, 2008).", [
    Q("Le premier parc national du monde est :", "Yellowstone (États-Unis)", "le parc des Écrins", "le parc Kruger", "le parc de la Vanoise"),
    Q("Les lagons de Nouvelle-Calédonie sont inscrits au patrimoine mondial de l'Unesco depuis :", "2008", "1972", "1999", "2020"),
    Q(VOC("réserve naturelle"), "un espace protégé pour sa faune et sa flore", "un stock de nourriture", "une ferme", "un zoo"),
    Q("Le Parc provincial de la Rivière Bleue se trouve :", "dans le Grand Sud calédonien", "à Lifou", "à Koné", "au Vanuatu"),
    Q("Le cagou, oiseau emblème de la Nouvelle-Calédonie, a la particularité :", "de ne pas savoir voler", "de nager sous l'eau", "de vivre en Antarctique", "d'être un perroquet"),
    Q(VOC("espèce endémique"), "une espèce qui ne vit naturellement que dans une région précise", "une espèce présente partout", "une espèce disparue", "une espèce domestique"),
    Q(VOC("écotourisme"), "un tourisme qui respecte la nature et les populations", "un tourisme de masse", "un tourisme en ville", "un tourisme spatial"),
    Q("Un parc national a pour but principal de :", "protéger la nature", "construire des villes", "exploiter des mines", "développer l'industrie"),
])

# ============================================================ HABITER LES LITTORAUX
lot("lit", "Un littoral est l'espace de contact entre la terre et la mer. Il attire les hommes : environ 40 % de la population mondiale vit à moins de 100 km des côtes.", [
    Q(VOC("littoral"), "l'espace de contact entre la terre et la mer", "le sommet d'une montagne", "le centre d'un continent", "un désert"),
    Q(VOC("littoralisation"), "la concentration des hommes et des activités sur les littoraux", "l'érosion d'une falaise", "la montée des eaux", "le départ des habitants des côtes"),
    Q(VOC("lagon"), "une étendue d'eau peu profonde protégée par un récif", "un lac de montagne", "une rivière", "un glacier"),
    Q(VOC("récif corallien"), "une construction naturelle formée par les coraux", "un mur de béton", "une digue", "un banc de sable uniquement"),
    Q(VOC("estuaire"), "l'embouchure d'un fleuve, en forme d'entonnoir", "la source d'un fleuve", "une île", "une montagne"),
    Q(VOC("érosion littorale"), "le recul de la côte sous l'action de la mer", "l'avancée des villes", "la construction de ports", "la pollution de l'air"),
    Q(VOC("mangrove"), "une forêt littorale tropicale de palétuviers", "une plage de sable blanc", "une falaise calcaire", "un port de pêche"),
    Q("Environ quelle part de l'humanité vit à moins de 100 km des côtes ?", "40 %", "5 %", "90 %", "100 %"),
])
lot("lit", "Les littoraux industrialo-portuaires : ports géants (Shanghai, Singapour, Rotterdam), conteneurs, zones industrielles (ZIP), raffineries, mondialisation des échanges.", [
    Q("Le premier port du monde pour le trafic de conteneurs est :", "Shanghai", "Marseille", "Le Havre", "Nouméa"),
    Q("Le premier port d'Europe est :", "Rotterdam", "Marseille", "Barcelone", "Gênes"),
    Q(VOC("conteneur"), "une grande boîte métallique standardisée pour transporter des marchandises", "un bateau de pêche", "un réservoir d'eau", "une grue"),
    Q(VOC("ZIP (zone industrialo-portuaire)"), "un espace où se concentrent ports et industries", "une fermeture éclair", "une zone de loisirs", "un parc naturel"),
    Q(VOC("porte-conteneurs"), "un navire qui transporte des conteneurs", "une grue de port", "un camion", "un entrepôt"),
    Q(VOC("raffinerie"), "une usine qui transforme le pétrole brut", "une usine de sucre uniquement", "un port de plaisance", "une centrale solaire"),
    Q("Le plus grand port de France est :", "Marseille-Fos", "Brest", "La Rochelle", "Bordeaux"),
    Q("Plus de 80 % des marchandises du commerce mondial voyagent :", "par la mer", "par avion", "par la route", "par le train"),
])
lot("lit", "Les littoraux touristiques : stations balnéaires, aménagements (marinas, hôtels), saisonnalité, tourisme de masse, conflits d'usage et protection.", [
    Q(VOC("station balnéaire"), "une ville aménagée pour les vacances au bord de la mer", "une station de ski", "une gare", "une station-service"),
    Q(VOC("marina"), "un port de plaisance avec logements", "un poisson", "un port de commerce", "une plage naturelle"),
    Q(VOC("tourisme de masse"), "l'arrivée de très nombreux touristes au même endroit", "un voyage seul", "un tourisme sportif", "un tourisme d'affaires"),
    Q(VOC("saisonnalité"), "le fait que l'activité varie selon les saisons", "la culture de saisons", "une maladie", "le climat polaire"),
    Q(VOC("conflit d'usage"), "une opposition entre activités qui veulent utiliser le même espace", "une guerre entre pays", "une dispute familiale", "un accident"),
    Q(VOC("bétonisation du littoral"), "la construction massive sur les côtes", "le nettoyage des plages", "la plantation de dunes", "la protection des falaises"),
    Q("La Côte d'Azur est un littoral touristique :", "de la Méditerranée française", "de l'Atlantique", "de la Manche", "du Pacifique"),
    Q("Cancún est une grande station balnéaire :", "du Mexique", "de l'Espagne", "de la Thaïlande", "de la Nouvelle-Calédonie"),
])
lot("lit", "Les littoraux de Nouvelle-Calédonie : le lagon (l'un des plus grands du monde), la Baie des Citrons et l'Anse Vata à Nouméa, l'île des Pins, les croisières, la pêche.", [
    Q("Le lagon de Nouvelle-Calédonie est :", "l'un des plus grands du monde", "un lac d'eau douce", "une mer fermée", "un glacier"),
    Q("La Baie des Citrons et l'Anse Vata sont des plages :", "de Nouméa", "de Lifou", "de Koné", "de Thio"),
    Q("L'île des Pins se trouve :", "au sud-est de la Grande Terre", "au nord des îles Belep", "en Australie", "au Vanuatu"),
    Q("Les paquebots de croisière accostent surtout :", "à Nouméa", "à Koné", "à Houaïlou", "à Canala"),
    Q("La barrière de corail calédonienne entoure surtout :", "la Grande Terre", "l'Australie", "la Nouvelle-Zélande", "Tahiti"),
    Q("Le littoral de la côte Ouest calédonienne est souvent bordé de :", "mangroves", "falaises de craie", "glaciers", "dunes géantes"),
    Q("Le port de Koniambo, dans le Nord, est lié à :", "l'usine de nickel", "la pêche à la baleine", "le tourisme de croisière uniquement", "la base militaire"),
    Q("Un danger pour le lagon calédonien est :", "la pollution et l'érosion des sols miniers", "la banquise", "les icebergs", "la neige"),
])
lot("lit", "Les risques et menaces sur les littoraux : montée du niveau de la mer, cyclones, tsunamis, érosion, pollution (marées noires, plastique), blanchissement des coraux.", [
    Q(VOC("marée noire"), "une pollution de la mer par du pétrole", "une marée de nuit", "une algue", "une vague géante"),
    Q(VOC("tsunami"), "une vague géante provoquée par un séisme sous-marin", "un vent violent", "une marée basse", "une pluie forte"),
    Q(VOC("cyclone"), "une tempête tropicale très violente", "un séisme", "une éruption", "une sécheresse"),
    Q("Le réchauffement climatique provoque :", "la montée du niveau de la mer", "la baisse du niveau de la mer partout", "l'arrêt des marées", "la disparition des vagues"),
    Q(VOC("blanchissement des coraux"), "la mort des coraux liée au réchauffement de l'eau", "la peinture des récifs", "le nettoyage des coraux", "la naissance de nouveaux coraux"),
    Q("Les déchets plastiques en mer forment de grandes zones appelées :", "continents de plastique", "îles volcaniques", "bancs de sable", "récifs"),
    Q("Les petites îles du Pacifique sont menacées surtout par :", "la montée des eaux", "les glaciers", "le froid", "les tempêtes de sable"),
    Q("Pour protéger une côte de l'érosion, on construit parfois :", "des digues et des enrochements", "des pistes de ski", "des gratte-ciel", "des mines"),
])
lot("lit", "Les grands détroits et canaux du commerce maritime : canal de Suez (Méditerranée – mer Rouge), canal de Panama (Atlantique – Pacifique), détroit de Gibraltar, détroit de Malacca.", [
    Q("Le canal de Suez relie la mer Méditerranée et :", "la mer Rouge", "l'océan Pacifique", "la mer du Nord", "la mer Noire"),
    Q("Le canal de Panama relie l'océan Atlantique et :", "l'océan Pacifique", "l'océan Indien", "la Méditerranée", "l'océan Arctique"),
    Q("Le détroit de Gibraltar sépare l'Europe et :", "l'Afrique", "l'Asie", "l'Amérique", "l'Océanie"),
    Q("Le détroit de Malacca se trouve en :", "Asie du Sud-Est", "Europe", "Afrique", "Amérique du Sud"),
    Q(VOC("détroit"), "un passage maritime étroit entre deux terres", "un canal construit par l'homme uniquement", "une baie", "un lac"),
    Q("Le canal de Suez se trouve en :", "Égypte", "Turquie", "Arabie saoudite", "Maroc"),
    Q("Le détroit du Pas de Calais sépare la France et :", "le Royaume-Uni", "la Belgique", "l'Irlande", "les Pays-Bas"),
    Q("Un canal est :", "une voie d'eau construite par l'homme", "un fleuve naturel", "un détroit naturel", "un lac"),
])
lot("lit", "Vocabulaire des côtes : plage, falaise, dune, baie, cap, presqu'île, île, archipel, atoll.", [
    Q(VOC("archipel"), "un ensemble d'îles", "une île seule", "une baie", "une montagne"),
    Q(VOC("presqu'île"), "une terre entourée d'eau presque de tous les côtés", "une petite île", "un lac", "une montagne sous-marine"),
    Q(VOC("cap"), "une pointe de terre qui avance dans la mer", "une baie profonde", "un port", "une plage"),
    Q(VOC("baie"), "une échancrure de la côte où la mer entre dans la terre", "une pointe de terre", "une falaise", "une île"),
    Q(VOC("falaise"), "une côte rocheuse escarpée", "une plage de sable", "un marais", "une dune"),
    Q(VOC("atoll"), "une île corallienne en forme d'anneau entourant un lagon", "un volcan actif", "une montagne enneigée", "une presqu'île"),
    Q(VOC("dune"), "une colline de sable formée par le vent", "un rocher", "un récif", "un marais"),
    Q("Ouvéa est un exemple :", "d'atoll surélevé des îles Loyauté", "de volcan actif", "de presqu'île européenne", "de désert chaud"),
])
lot("lit", "Les activités littorales : pêche, aquaculture (crevettes en Nouvelle-Calédonie), tourisme, commerce, industrie, sports nautiques, réserves marines.", [
    Q(VOC("aquaculture"), "l'élevage d'animaux aquatiques (poissons, crevettes, huîtres)", "la culture de plantes sous l'eau uniquement", "la natation", "la pêche en haute mer"),
    Q("En Nouvelle-Calédonie, l'aquaculture produit surtout :", "des crevettes", "du saumon", "des baleines", "des requins"),
    Q(VOC("pêche industrielle"), "une pêche à grande échelle avec de grands navires", "une pêche à la ligne", "une pêche en rivière", "une pêche à pied"),
    Q(VOC("zone économique exclusive (ZEE)"), "l'espace maritime où un État exploite les ressources jusqu'à 200 milles nautiques", "une zone de shopping", "une zone industrielle à terre", "un parc d'attractions"),
    Q("Grâce à ses territoires d'outre-mer, la France possède :", "la deuxième ZEE du monde", "la plus petite ZEE", "aucune ZEE", "une ZEE seulement en Méditerranée"),
    Q(VOC("ostréiculture"), "l'élevage des huîtres", "l'élevage des autruches", "la culture des olives", "la pêche des thons"),
    Q(VOC("aire marine protégée"), "un espace marin où les activités sont encadrées pour protéger la nature", "une plage privée", "un port militaire", "une zone de pêche libre"),
    Q("Le Parc naturel de la mer de Corail entoure :", "la Nouvelle-Calédonie", "la France métropolitaine", "le Japon", "Madagascar"),
])

# ============================================================ LE MONDE HABITÉ
lot("mon", "La population mondiale dépasse 8 milliards d'habitants (2022). Les pays les plus peuplés sont l'Inde et la Chine (environ 1,4 milliard chacun).", [
    Q("Combien d'habitants compte environ la population mondiale ?", "plus de 8 milliards", "8 millions", "800 millions", "80 milliards"),
    Q("Depuis 2023, le pays le plus peuplé du monde est :", "l'Inde", "la Chine", "les États-Unis", "l'Indonésie"),
    Q("La Chine compte environ :", "1,4 milliard d'habitants", "140 millions d'habitants", "14 milliards d'habitants", "400 millions d'habitants"),
    Q("Le troisième pays le plus peuplé est :", "les États-Unis", "la France", "le Brésil", "le Nigeria"),
    Q("La France (avec l'outre-mer) compte environ :", "68 millions d'habitants", "6,8 millions", "680 millions", "1,2 milliard"),
    Q("La Nouvelle-Calédonie compte environ :", "270 000 habitants", "27 000 habitants", "2,7 millions d'habitants", "27 millions d'habitants"),
    Q("Le pays le plus peuplé d'Afrique est :", "le Nigeria", "l'Égypte", "l'Afrique du Sud", "le Maroc"),
    Q("Le pays le plus peuplé d'Amérique du Sud est :", "le Brésil", "l'Argentine", "la Colombie", "le Pérou"),
])
lot("mon", "Les grands foyers de peuplement : Asie de l'Est (Chine, Japon), Asie du Sud (Inde, Bangladesh), Europe. Plus de la moitié de l'humanité vit en Asie.", [
    Q("Quel continent est le plus peuplé ?", "l'Asie", "l'Afrique", "l'Europe", "l'Amérique"),
    Q("Les trois grands foyers de peuplement sont l'Asie de l'Est, l'Asie du Sud et :", "l'Europe", "l'Antarctique", "l'Australie", "le Sahara"),
    Q(VOC("foyer de peuplement"), "une région où la population est très concentrée", "un feu de camp", "une ville isolée", "un désert"),
    Q("Quelle part de l'humanité vit en Asie ?", "environ 60 %", "environ 10 %", "environ 90 %", "environ 25 %"),
    Q("Le Bangladesh est l'un des pays :", "les plus densément peuplés du monde", "les moins peuplés", "les plus froids", "les plus montagneux"),
    Q("Les foyers de peuplement se situent souvent :", "dans les plaines, les vallées et sur les littoraux", "en haute montagne", "dans les déserts", "près des pôles"),
    Q("Un foyer de peuplement secondaire se trouve :", "au nord-est des États-Unis", "au centre du Sahara", "en Sibérie", "au Groenland"),
    Q("Le delta du Nil, en Égypte, est :", "très densément peuplé", "un désert vide", "une forêt", "une banquise"),
])
lot("mon", "Les vides humains : déserts chauds et froids, hautes montagnes, forêts équatoriales, régions polaires. Ils couvrent une grande partie des terres émergées.", [
    Q("Lequel de ces espaces est un vide humain ?", "l'Antarctique", "l'Inde", "la Chine de l'Est", "l'Europe de l'Ouest"),
    Q(VOC("vide humain"), "un espace très peu ou pas peuplé", "un espace pollué", "une ville abandonnée", "un océan uniquement"),
    Q("L'intérieur de l'Australie est :", "très peu peuplé", "très densément peuplé", "couvert de villes", "couvert de glace"),
    Q("Le Canada est peuplé surtout :", "dans le sud, près de la frontière avec les États-Unis", "au nord", "au pôle", "uniformément"),
    Q("La Russie est peuplée surtout :", "à l'ouest, en Europe", "en Sibérie", "au pôle Nord", "uniformément"),
    Q("La population de l'Australie vit surtout :", "sur les côtes, notamment au sud-est", "au centre du désert", "dans le nord tropical", "uniformément"),
    Q("Le Groenland est un vide humain surtout à cause :", "du froid et de la glace", "de la sécheresse", "de la chaleur", "des volcans"),
    Q("La Mongolie est l'un des pays :", "les moins densément peuplés", "les plus densément peuplés", "les plus urbanisés", "les plus petits"),
])
lot("mon", "La croissance de la population : la population mondiale a beaucoup augmenté au XXe siècle (2,5 milliards en 1950). Elle augmente surtout aujourd'hui en Afrique.", [
    Q("En 1950, la population mondiale était d'environ :", "2,5 milliards", "8 milliards", "500 millions", "100 millions"),
    Q("Aujourd'hui, la population augmente le plus vite :", "en Afrique", "en Europe", "au Japon", "en Russie"),
    Q(VOC("natalité"), "le nombre de naissances", "le nombre de décès", "le nombre de nageurs", "la nationalité"),
    Q(VOC("mortalité"), "le nombre de décès", "le nombre de naissances", "le nombre de mariages", "la mobilité"),
    Q(VOC("espérance de vie"), "le nombre moyen d'années qu'un nouveau-né peut espérer vivre", "l'âge de la retraite", "l'âge du mariage", "la durée des études"),
    Q("Au Japon et en Europe, la population :", "vieillit", "rajeunit fortement", "double tous les 10 ans", "est très jeune"),
    Q(VOC("croissance démographique"), "l'augmentation de la population", "la croissance des plantes", "l'enrichissement", "la hausse des prix"),
    Q("Selon les prévisions, vers 2050 la population mondiale pourrait atteindre :", "près de 10 milliards", "2 milliards", "100 milliards", "1 milliard"),
])
lot("mon", "Les citadins sont majoritaires dans le monde depuis 2007-2008 : aujourd'hui environ 57 % des humains vivent en ville. Le taux d'urbanisation varie beaucoup selon les pays.", [
    Q("Depuis quand les citadins sont-ils majoritaires dans le monde ?", "2007-2008", "1900", "1950", "1789"),
    Q("Environ quelle part des humains vit en ville aujourd'hui ?", "57 %", "10 %", "90 %", "30 %"),
    Q(VOC("citadin"), "une personne qui habite en ville", "une personne qui habite à la campagne", "un habitant d'une île", "un touriste"),
    Q(VOC("rural"), "qui concerne la campagne", "qui concerne la ville", "qui concerne la mer", "qui concerne la montagne uniquement"),
    Q(VOC("taux d'urbanisation"), "la part de la population qui vit en ville", "le nombre de villes", "la taille des villes", "la vitesse de construction"),
    Q("Le continent le plus urbanisé est :", "l'Amérique du Nord", "l'Afrique", "l'Asie", "l'Océanie insulaire"),
    Q("En France, la part de citadins est d'environ :", "80 %", "20 %", "50 %", "100 %"),
    Q("Le continent qui s'urbanise le plus vite aujourd'hui est :", "l'Afrique", "l'Europe", "l'Amérique du Nord", "l'Antarctique"),
])
lot("mon", "Les migrations : départs pour travailler, étudier, fuir les guerres ou les catastrophes. Migrants, réfugiés, pays de départ et pays d'accueil.", [
    Q(VOC("migrant"), "une personne qui quitte son pays ou sa région pour s'installer ailleurs", "un touriste", "un nomade du désert uniquement", "un oiseau"),
    Q(VOC("réfugié"), "une personne qui fuit la guerre ou les persécutions", "un touriste", "un étudiant", "un retraité"),
    Q(VOC("émigrer"), "quitter son pays", "arriver dans un pays", "rester chez soi", "voyager en vacances"),
    Q(VOC("immigrer"), "arriver dans un pays pour y vivre", "quitter son pays", "rentrer chez soi", "visiter un pays"),
    Q("La principale cause des migrations dans le monde est :", "la recherche d'un travail et d'une vie meilleure", "le climat froid", "les vacances", "le sport"),
    Q("Un pays d'accueil est :", "un pays qui reçoit des migrants", "un pays de départ", "un pays sans frontière", "un pays fermé"),
    Q("Beaucoup de Wallisiens et Futuniens vivent :", "en Nouvelle-Calédonie", "au Japon", "en Islande", "au Groenland"),
    Q(VOC("diaspora"), "les membres d'un peuple dispersés dans plusieurs pays", "une maladie", "un désert", "une fête"),
])
lot("mon", "Les inégalités de développement : IDH (indice de développement humain), pays riches et pays pauvres, accès à l'eau, à l'école, à la santé.", [
    Q("L'IDH mesure :", "le niveau de développement (santé, éducation, revenu)", "la taille d'un pays", "le nombre d'habitants", "l'altitude moyenne"),
    Q("L'IDH prend en compte l'espérance de vie, l'éducation et :", "le revenu", "la météo", "le nombre de montagnes", "la superficie"),
    Q("Un pays au IDH très élevé est par exemple :", "la Norvège", "le Niger", "le Tchad", "la Somalie"),
    Q("Les pays au IDH le plus faible se trouvent surtout :", "en Afrique subsaharienne", "en Europe du Nord", "en Amérique du Nord", "en Océanie développée"),
    Q(VOC("pays émergent"), "un pays en forte croissance économique, comme le Brésil ou la Chine", "un pays qui sort de l'eau", "un pays très pauvre", "un pays très petit"),
    Q("Un indicateur de développement est :", "le taux d'alphabétisation", "la couleur du drapeau", "le nombre de plages", "la langue parlée"),
    Q(VOC("analphabète"), "une personne qui ne sait ni lire ni écrire", "une personne qui parle plusieurs langues", "un alphabet", "un enseignant"),
    Q("Environ combien d'humains n'ont pas accès à l'eau potable sûre ?", "environ 2 milliards", "personne", "100 personnes", "8 milliards"),
])
lot("mon", "Les formes d'occupation de l'espace : villes, villages, habitat dispersé, habitat groupé, mégalopoles (BosWash, Japon, Europe rhénane).", [
    Q(VOC("mégalopole"), "un ensemble de grandes villes reliées entre elles sur des centaines de km", "une seule très grande ville", "un village géant", "une ville en ruine"),
    Q("La mégalopole américaine qui va de Boston à Washington s'appelle :", "BosWash", "SanSan", "ChiPitts", "NewWash"),
    Q("La mégalopole japonaise s'étend de Tokyo à :", "Fukuoka (en passant par Osaka)", "Pékin", "Séoul", "Hokkaido"),
    Q(VOC("habitat dispersé"), "des maisons éloignées les unes des autres", "des maisons serrées", "un immeuble", "un bidonville"),
    Q(VOC("habitat groupé"), "des maisons rassemblées en village ou en ville", "des maisons isolées", "une ferme seule", "une tente"),
    Q("La mégalopole européenne s'étend de Londres à :", "Milan", "Madrid", "Varsovie", "Athènes"),
    Q(VOC("hameau"), "un petit groupe de maisons à la campagne", "une grande ville", "un quartier d'affaires", "un port"),
    Q(VOC("conurbation"), "plusieurs villes qui se rejoignent en grandissant", "une ville fortifiée", "un village isolé", "une île"),
])

# ============================================================ REPÈRES
lot("rep", "Les continents : Asie (le plus grand), Afrique, Amérique, Europe, Océanie, Antarctique. Les océans : Pacifique (le plus grand), Atlantique, Indien, Arctique, Austral.", [
    Q("Quel est le plus grand continent ?", "l'Asie", "l'Afrique", "l'Europe", "l'Océanie"),
    Q("Quel est le plus grand océan ?", "le Pacifique", "l'Atlantique", "l'Indien", "l'Arctique"),
    Q("La Nouvelle-Calédonie se trouve dans l'océan :", "Pacifique", "Atlantique", "Indien", "Arctique"),
    Q("Quel océan se trouve entre l'Afrique et l'Australie ?", "l'océan Indien", "l'océan Atlantique", "l'océan Arctique", "l'océan Pacifique Nord"),
    Q("Quel océan sépare l'Europe et l'Amérique ?", "l'océan Atlantique", "l'océan Pacifique", "l'océan Indien", "l'océan Austral"),
    Q("La Nouvelle-Calédonie fait partie du continent :", "Océanie", "Asie", "Europe", "Amérique"),
    Q("Quel continent est entièrement dans l'hémisphère Sud et recouvert de glace ?", "l'Antarctique", "l'Océanie", "l'Afrique", "l'Amérique du Sud"),
    Q("L'océan qui entoure le pôle Nord est :", "l'océan Arctique", "l'océan Austral", "l'océan Indien", "l'océan Pacifique"),
])
lot("rep", "Les grands fleuves : Nil (Afrique, le plus long avec l'Amazone), Amazone (le plus grand débit), Yangzi Jiang (Chine), Mississippi (États-Unis), Gange (Inde), Danube, Seine.", [
    Q("Le fleuve qui a le plus grand débit du monde est :", "l'Amazone", "le Nil", "la Seine", "le Danube"),
    Q("Le Nil traverse notamment :", "l'Égypte", "le Brésil", "la Chine", "la France"),
    Q("Le Yangzi Jiang (fleuve Bleu) coule en :", "Chine", "Inde", "Russie", "Japon"),
    Q("Le Mississippi coule :", "aux États-Unis", "au Canada", "au Mexique", "au Brésil"),
    Q("Le Gange, fleuve sacré, coule en :", "Inde", "Chine", "Égypte", "Iran"),
    Q("La Seine traverse :", "Paris", "Lyon", "Marseille", "Bordeaux"),
    Q("Le Danube se jette dans :", "la mer Noire", "la mer du Nord", "la Méditerranée", "l'océan Atlantique"),
    Q("Le plus long fleuve de France est :", "la Loire", "la Seine", "la Garonne", "le Rhône"),
])
lot("rep", "Les grandes montagnes : Himalaya (Everest, 8 849 m, point culminant du monde), Andes, Rocheuses, Alpes (mont Blanc), Kilimandjaro (Afrique). En Nouvelle-Calédonie : le mont Panié (1 628 m).", [
    Q("Le point culminant du monde est :", "l'Everest", "le mont Blanc", "le Kilimandjaro", "l'Aconcagua"),
    Q("L'Everest se trouve dans la chaîne :", "de l'Himalaya", "des Alpes", "des Andes", "des Rocheuses"),
    Q("La cordillère des Andes se trouve en :", "Amérique du Sud", "Asie", "Afrique", "Europe"),
    Q("Les montagnes Rocheuses se trouvent en :", "Amérique du Nord", "Europe", "Asie", "Afrique"),
    Q("Le point culminant de la Nouvelle-Calédonie est :", "le mont Panié", "le mont Dore", "le mont Humboldt", "le mont Koghis"),
    Q("Le mont Blanc se trouve dans :", "les Alpes", "les Pyrénées", "le Jura", "le Massif central"),
    Q("Le Kilimandjaro est la plus haute montagne :", "d'Afrique", "d'Asie", "d'Europe", "d'Amérique"),
    Q("L'altitude de l'Everest est d'environ :", "8 850 m", "4 800 m", "12 000 m", "2 500 m"),
])
lot("rep", "Les lignes imaginaires : l'équateur (0°) sépare les hémisphères Nord et Sud ; le méridien de Greenwich (0°) ; les tropiques du Cancer (Nord) et du Capricorne (Sud) ; les cercles polaires.", [
    Q("L'équateur a une latitude de :", "0°", "90°", "45°", "180°"),
    Q("Le tropique situé dans l'hémisphère Sud est :", "le tropique du Capricorne", "le tropique du Cancer", "l'équateur", "le cercle polaire arctique"),
    Q("La Nouvelle-Calédonie est située :", "dans l'hémisphère Sud, près du tropique du Capricorne", "dans l'hémisphère Nord", "sur l'équateur", "près du pôle Sud"),
    Q("Le méridien d'origine (0° de longitude) passe par :", "Greenwich, près de Londres", "Paris", "New York", "Nouméa"),
    Q("La latitude du pôle Nord est :", "90° N", "0°", "45° N", "180°"),
    Q("La latitude mesure la position :", "au nord ou au sud de l'équateur", "à l'est ou à l'ouest de Greenwich", "en altitude", "en profondeur"),
    Q("La longitude mesure la position :", "à l'est ou à l'ouest du méridien de Greenwich", "au nord ou au sud de l'équateur", "en altitude", "par rapport à la mer"),
    Q("Les régions situées entre les deux tropiques sont :", "les régions intertropicales (chaudes)", "les régions polaires", "les régions tempérées froides", "les déserts froids"),
])
lot("rep", "Les grandes zones climatiques : zone chaude (entre les tropiques), zones tempérées, zones froides (polaires). Le climat de la Nouvelle-Calédonie est tropical océanique.", [
    Q("Le climat de la Nouvelle-Calédonie est :", "tropical océanique", "polaire", "désertique", "continental froid"),
    Q("La France métropolitaine a surtout un climat :", "tempéré", "polaire", "équatorial", "désertique"),
    Q("Le climat équatorial est :", "chaud et humide toute l'année", "froid et sec", "tempéré", "très froid l'hiver"),
    Q("En Nouvelle-Calédonie, la saison chaude et humide est aussi celle :", "des cyclones (de décembre à avril environ)", "de la neige", "des feux de glace", "du froid polaire"),
    Q("Les zones froides se situent :", "près des pôles", "près de l'équateur", "sous les tropiques", "au bord de la Méditerranée"),
    Q("Le climat méditerranéen a :", "des étés chauds et secs", "des étés froids", "de la neige toute l'année", "des pluies toute l'année"),
    Q("Un climatogramme représente :", "les températures et les précipitations d'un lieu", "le relief", "la population", "les routes"),
    Q("Les précipitations se mesurent en :", "millimètres (mm)", "degrés (°C)", "kilomètres", "habitants"),
])
lot("rep", "Les capitales : Paris (France), Canberra (Australie), Wellington (Nouvelle-Zélande), Port-Vila (Vanuatu), Suva (Fidji), Tokyo, Pékin, Washington, Ottawa, Brasília.", [
    Q("La capitale de l'Australie est :", "Canberra", "Sydney", "Melbourne", "Brisbane"),
    Q("La capitale de la Nouvelle-Zélande est :", "Wellington", "Auckland", "Christchurch", "Sydney"),
    Q("La capitale du Vanuatu est :", "Port-Vila", "Luganville", "Suva", "Nouméa"),
    Q("La capitale des Fidji est :", "Suva", "Port-Vila", "Apia", "Honiara"),
    Q("La capitale des États-Unis est :", "Washington", "New York", "Los Angeles", "Chicago"),
    Q("La capitale du Canada est :", "Ottawa", "Toronto", "Montréal", "Vancouver"),
    Q("La capitale du Brésil est :", "Brasília", "Rio de Janeiro", "São Paulo", "Buenos Aires"),
    Q("La capitale de la Chine est :", "Pékin", "Shanghai", "Hong Kong", "Tokyo"),
])
lot("rep", "Les voisins de la Nouvelle-Calédonie : Australie (à l'ouest), Vanuatu (au nord-est), Fidji, Nouvelle-Zélande (au sud-est), Wallis-et-Futuna, Polynésie française.", [
    Q("Quel grand pays se trouve à l'ouest de la Nouvelle-Calédonie ?", "l'Australie", "le Japon", "le Chili", "l'Indonésie"),
    Q("Quel archipel se trouve au nord-est de la Nouvelle-Calédonie, à environ 500 km ?", "le Vanuatu", "Hawaï", "les Galápagos", "les Maldives"),
    Q("Quel pays se trouve au sud-est de la Nouvelle-Calédonie ?", "la Nouvelle-Zélande", "l'Australie", "la Papouasie", "les Philippines"),
    Q("Quelle collectivité française du Pacifique est la plus proche de la Nouvelle-Calédonie avec la Polynésie ?", "Wallis-et-Futuna", "la Réunion", "la Guyane", "Mayotte"),
    Q("La Grande Terre de Nouvelle-Calédonie mesure environ :", "400 km de long", "40 km de long", "4 000 km de long", "4 km de long"),
    Q("La distance entre Nouméa et Paris est d'environ :", "17 000 km", "1 700 km", "170 km", "170 000 km"),
    Q("La Polynésie française a pour capitale :", "Papeete", "Nouméa", "Mata-Utu", "Port-Vila"),
    Q("Les trois provinces de la Nouvelle-Calédonie sont la province Sud, la province Nord et :", "la province des îles Loyauté", "la province Ouest", "la province de l'île des Pins", "la province du Lagon"),
])
lot("rep", "Les grands ensembles naturels du monde : déserts (Sahara, Gobi, Kalahari, Atacama), forêts (Amazonie, Congo, taïga), grandes plaines (Pampa, Grandes Plaines), plateaux.", [
    Q("Le désert de Gobi se trouve en :", "Asie (Chine, Mongolie)", "Afrique", "Amérique du Sud", "Australie"),
    Q("Le désert du Kalahari se trouve en :", "Afrique australe", "Asie centrale", "Amérique du Nord", "Europe"),
    Q("La taïga est :", "une forêt de conifères des régions froides", "une forêt tropicale", "un désert chaud", "une savane"),
    Q("La Pampa est une grande plaine :", "d'Argentine", "de Russie", "de Chine", "d'Australie"),
    Q("La savane est une végétation :", "d'herbes hautes et d'arbres dispersés des régions tropicales", "de glace", "de forêt dense", "de cactus uniquement"),
    Q("La deuxième plus grande forêt tropicale du monde est :", "la forêt du bassin du Congo", "la forêt de Brocéliande", "la taïga sibérienne", "la forêt des Vosges"),
    Q("La toundra est :", "une végétation basse des régions froides", "une forêt tropicale", "un désert de sable", "une rizière"),
    Q("Le maquis minier calédonien pousse sur des sols :", "riches en nickel et pauvres pour les plantes", "très fertiles", "glacés", "sableux de désert"),
])

# ============================================================ LIRE UNE CARTE
lot("car", "L'échelle indique le rapport entre une distance sur la carte et la distance réelle : à 1/100 000, 1 cm sur la carte représente 100 000 cm, soit 1 km.", [
    Q("Sur une carte au 1/100 000, 1 cm représente :", "1 km", "100 m", "10 km", "100 km"),
    Q("Sur une carte au 1/25 000, 4 cm représentent :", "1 km", "4 km", "25 km", "100 m"),
    Q("Sur une carte au 1/1 000 000, 5 cm représentent :", "50 km", "5 km", "500 km", "5 000 km"),
    Q("Sur une carte au 1/50 000, 2 cm représentent :", "1 km", "2 km", "50 km", "500 m"),
    Q("Une carte à grande échelle (1/10 000) montre :", "un petit espace avec beaucoup de détails", "le monde entier", "un continent", "un pays entier sans détail"),
    Q("Une carte à petite échelle (1/50 000 000) montre :", "un grand espace avec peu de détails", "une rue", "un quartier", "une maison"),
    Q("L'échelle graphique d'une carte est :", "une petite barre graduée en km", "la légende", "le titre", "la flèche du nord"),
    Q("Sur une carte au 1/200 000, 3 cm représentent :", "6 km", "3 km", "60 km", "600 m"),
])
lot("car", "Les éléments d'une carte : un titre (de quoi parle-t-elle ?), une légende (que signifient les couleurs et symboles ?), une échelle, une orientation (le nord), une source.", [
    Q("À quoi sert la légende d'une carte ?", "à expliquer les couleurs et les symboles", "à donner le titre", "à indiquer le nord", "à mesurer les distances"),
    Q("À quoi sert l'orientation d'une carte ?", "à indiquer le nord", "à mesurer les distances", "à expliquer les couleurs", "à dater la carte"),
    Q("Le titre d'une carte indique :", "le sujet et l'espace représentés", "la distance réelle", "le nord", "le nom du dessinateur uniquement"),
    Q("Sur la plupart des cartes, le nord est situé :", "en haut", "en bas", "à droite", "à gauche"),
    Q("La source d'une carte indique :", "d'où viennent les informations", "le nord", "l'échelle", "les couleurs"),
    Q("Un planisphère représente :", "le monde entier sur une surface plane", "une ville", "un globe en 3D", "un seul pays"),
    Q("Un croquis est :", "un dessin simplifié qui organise les informations d'un espace", "une photographie", "un tableau de chiffres", "un texte"),
    Q("Un globe terrestre représente la Terre :", "en volume, comme une sphère", "à plat", "uniquement l'Europe", "en coupe"),
])
lot("car", "Les points cardinaux : Nord, Sud, Est, Ouest ; et intermédiaires : Nord-Est, Nord-Ouest, Sud-Est, Sud-Ouest. Le soleil se lève à l'est et se couche à l'ouest.", [
    Q("Le soleil se lève :", "à l'est", "à l'ouest", "au nord", "au sud"),
    Q("Le soleil se couche :", "à l'ouest", "à l'est", "au nord", "au sud"),
    Q("Le point cardinal opposé au nord est :", "le sud", "l'est", "l'ouest", "le nord-est"),
    Q("Entre le nord et l'est se trouve :", "le nord-est", "le sud-ouest", "le nord-ouest", "le sud-est"),
    Q("Sur une carte orientée normalement, l'est se trouve :", "à droite", "à gauche", "en haut", "en bas"),
    Q("Par rapport à Nouméa, Koné se trouve plutôt au :", "nord-ouest", "sud-est", "sud", "est"),
    Q("Par rapport à la Grande Terre, les îles Loyauté se trouvent à :", "l'est", "l'ouest", "au sud uniquement", "au nord uniquement"),
    Q("Une rose des vents indique :", "les points cardinaux", "la vitesse du vent", "la température", "l'heure"),
])
lot("car", "Les coordonnées géographiques : latitude (de 0° à 90° Nord ou Sud) et longitude (de 0° à 180° Est ou Ouest). Nouméa : environ 22° Sud et 166° Est.", [
    Q("Les coordonnées de Nouméa sont environ :", "22° S, 166° E", "22° N, 166° O", "45° N, 2° E", "0°, 0°"),
    Q("La latitude varie de :", "0° à 90° Nord ou Sud", "0° à 180°", "0° à 360°", "de -50° à +50°"),
    Q("La longitude varie de :", "0° à 180° Est ou Ouest", "0° à 90°", "0° à 45°", "0° à 360° Nord"),
    Q("Paris a une latitude d'environ :", "49° Nord", "49° Sud", "0°", "90° Nord"),
    Q("Un point situé à 0° de latitude se trouve sur :", "l'équateur", "le méridien de Greenwich", "le pôle Nord", "le tropique du Cancer"),
    Q("Un point situé à 0° de longitude se trouve sur :", "le méridien de Greenwich", "l'équateur", "le pôle Sud", "le tropique du Capricorne"),
    Q("Les parallèles sont des lignes qui indiquent :", "la latitude", "la longitude", "l'altitude", "la profondeur"),
    Q("Les méridiens relient :", "le pôle Nord au pôle Sud", "l'est à l'ouest", "les continents entre eux", "les tropiques"),
])
lot("car", "Lire le relief : courbes de niveau, altitude (en mètres au-dessus du niveau de la mer), plaine, plateau, vallée, montagne, colline.", [
    Q(VOC("altitude"), "la hauteur d'un lieu au-dessus du niveau de la mer", "la distance entre deux villes", "la profondeur de la mer", "la longueur d'un fleuve"),
    Q(VOC("plaine"), "une étendue de terrain plat et bas", "un sommet élevé", "un ravin", "une falaise"),
    Q(VOC("plateau"), "une étendue plate en altitude, entaillée par des vallées", "une plaine au bord de la mer", "un sommet pointu", "un lac"),
    Q(VOC("vallée"), "un creux allongé, souvent parcouru par un cours d'eau", "un sommet", "un plateau", "une île"),
    Q("Sur une carte, les courbes de niveau relient :", "les points de même altitude", "les villes", "les routes", "les rivières"),
    Q("Sur une carte, les couleurs marron foncé indiquent souvent :", "les hautes altitudes", "la mer", "les forêts", "les villes"),
    Q("La chaîne centrale de la Grande Terre sépare :", "la côte Est et la côte Ouest", "le Nord et le Sud", "la Grande Terre et les îles", "Nouméa et Dumbéa"),
    Q("Sur une carte, le bleu représente généralement :", "l'eau (mers, lacs, rivières)", "les montagnes", "les routes", "les forêts"),
])
lot("car", "Les documents du géographe : photographie (paysage), image satellite, carte, croquis, graphique, tableau statistique, texte. Le paysage se lit par plans : premier plan, second plan, arrière-plan.", [
    Q("Une image satellite est :", "une image de la Terre prise depuis l'espace", "un dessin à la main", "une photo de famille", "une carte routière"),
    Q("Pour décrire un paysage sur une photo, on distingue :", "le premier plan, le second plan et l'arrière-plan", "le titre et la légende uniquement", "la latitude et la longitude", "le nord et le sud uniquement"),
    Q("Une photographie aérienne oblique montre :", "un paysage vu d'en haut, de biais", "un paysage vu de face au sol", "une carte", "un plan de ville"),
    Q("Un graphique en barres sert souvent à :", "comparer des quantités", "montrer un paysage", "orienter une carte", "dessiner un relief"),
    Q("Un paysage est :", "la portion d'espace que l'on voit d'un point donné", "un tableau statistique", "une frontière", "un continent"),
    Q("Un paysage modifié par l'homme est un paysage :", "aménagé (anthropisé)", "naturel vierge", "polaire", "imaginaire"),
    Q("Pour situer un lieu sur un planisphère, on utilise :", "ses coordonnées géographiques", "son nombre d'habitants", "sa couleur", "sa langue"),
    Q("Le SIG (système d'information géographique) est :", "un outil informatique qui superpose des cartes et des données", "un satellite", "une boussole", "un drapeau"),
])
lot("car", "Mesurer et calculer en géographie : distance à vol d'oiseau, densité (habitants ÷ superficie), pourcentage, évolution d'une population.", [
    Q("Une ville de 50 000 habitants sur 25 km² a une densité de :", "2 000 hab./km²", "200 hab./km²", "20 000 hab./km²", "1 250 000 hab./km²"),
    Q("Une distance « à vol d'oiseau » est :", "la distance en ligne droite", "la distance par la route", "la distance en bateau", "la distance en temps"),
    Q("Si une ville passe de 100 000 à 150 000 habitants, sa population augmente de :", "50 %", "150 %", "5 %", "100 %"),
    Q("Sur 200 élèves, 50 viennent en bus. Cela représente :", "25 %", "50 %", "20 %", "4 %"),
    Q("Une île de 10 000 km² peuplée de 20 000 habitants a une densité de :", "2 hab./km²", "20 hab./km²", "0,5 hab./km²", "200 hab./km²"),
    Q("Si la population double, elle est multipliée par :", "2", "10", "100", "0,5"),
    Q("Sur une carte au 1/50 000, deux villages sont à 6 cm. La distance réelle est :", "3 km", "6 km", "30 km", "300 m"),
    Q("Une région perd 10 % de ses 1 000 habitants. Il en reste :", "900", "990", "100", "910"),
])
lot("car", "Le vocabulaire du géographe : un territoire, un aménagement, un acteur (État, commune, entreprise, habitant), une ressource, un réseau, un flux.", [
    Q(VOC("aménagement"), "une transformation de l'espace par l'homme pour l'organiser", "un déménagement", "une décoration", "un tremblement de terre"),
    Q(VOC("acteur (en géographie)"), "une personne ou une institution qui agit sur un territoire", "un comédien uniquement", "un animal", "une montagne"),
    Q(VOC("flux"), "un déplacement de personnes, de marchandises ou d'informations", "une rivière uniquement", "un stock", "une frontière"),
    Q(VOC("réseau"), "un ensemble de lignes et de lieux reliés (routes, voies ferrées...)", "un filet de pêche uniquement", "une ville isolée", "une carte"),
    Q(VOC("ressource"), "ce que l'on peut utiliser dans un territoire (eau, minerai, sol...)", "un déchet", "une frontière", "un nuage"),
    Q(VOC("territoire"), "un espace approprié et organisé par un groupe humain", "un terrier", "une carte", "un océan vide"),
    Q(VOC("frontière"), "une limite qui sépare deux États", "une rivière", "une route", "un rivage"),
    Q("La principale ressource minière de la Nouvelle-Calédonie est :", "le nickel", "l'or", "le pétrole", "le charbon"),
])


# ============================================================ BUILD
THEMES = {"met": ("Habiter une métropole", "C0392B"), "fai": ("Habiter un espace de faible densité", "2E7D6B"),
          "lit": ("Habiter les littoraux", "1F6FA8"), "mon": ("Le monde habité", "6A4C93"),
          "rep": ("Repères géographiques", "C77F0A"), "car": ("Lire une carte", "8A5A2B")}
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
open(f"{OUT}/geo6.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'géographie', "questions ; fallback:", FALLBACK)
