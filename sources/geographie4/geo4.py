"""Banque Géographie 4ème (programme du cycle 4) :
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

# Banque Géographie 4ème (cycle 4) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
VOC = lambda m: f"Que signifie « {m} » ?"

# ============================================================ L'URBANISATION DU MONDE
lot("urb", "Le vocabulaire de l'urbanisation : métropolisation (concentration des pouvoirs dans les grandes villes), mégapole (plus de 10 millions d'habitants), ville mondiale, aire urbaine.", [
    Q(VOC("métropolisation"), "la concentration des populations, activités et pouvoirs dans les plus grandes villes", "la construction du métro", "le départ des habitants des villes", "la création de villages"),
    Q(VOC("mégapole"), "une ville de plus de 10 millions d'habitants", "une ville de plus de 1 000 habitants", "un ensemble de pays", "une ville en ruine"),
    Q(VOC("ville mondiale"), "une métropole qui exerce des fonctions de commandement à l'échelle mondiale", "une ville où tout le monde habite", "une ville sur chaque continent", "une capitale de pays pauvre"),
    Q(VOC("aire urbaine"), "une ville et toutes les communes dont les actifs y travaillent", "un parc en ville", "une place publique", "l'aéroport d'une ville"),
    Q(VOC("gentrification"), "l'arrivée de populations aisées dans un quartier populaire", "la construction de logements sociaux", "la destruction d'une ville", "l'arrivée de touristes"),
    Q(VOC("communauté fermée (*gated community*)"), "un quartier résidentiel aisé, clos et surveillé", "un couvent", "une prison", "un bidonville"),
    Q(VOC("taux d'urbanisation"), "la part de la population qui vit en ville", "le nombre de villes", "la vitesse des voitures", "la hauteur des immeubles"),
    Q(VOC("croissance urbaine"), "l'augmentation de la population et de la surface des villes", "la croissance des plantes en ville", "la hausse des prix en ville", "la baisse du nombre de citadins"),
])
lot("urb", "L'urbanisation dans le monde : environ 4,5 milliards de citadins ; les villes grandissent le plus vite en Afrique et en Asie ; plus de 30 mégapoles dans le monde.", [
    Q("Environ combien de personnes vivent en ville dans le monde ?", "4,5 milliards", "450 millions", "8 milliards", "45 millions"),
    Q("Les villes qui grandissent le plus vite se trouvent surtout :", "en Afrique et en Asie", "en Europe", "en Amérique du Nord", "en Océanie"),
    Q("Combien y a-t-il environ de mégapoles (plus de 10 millions d'habitants) dans le monde ?", "plus de 30", "2", "300", "1 000"),
    Q("La plus grande mégapole africaine, avec Le Caire, est :", "Lagos", "Dakar", "Nairobi", "Abidjan"),
    Q("La plupart des mégapoles se trouvent :", "en Asie", "en Europe", "en Océanie", "en Afrique du Nord"),
    Q("En Europe, le taux d'urbanisation est d'environ :", "75 %", "20 %", "40 %", "100 %"),
    Q("En Afrique subsaharienne, le taux d'urbanisation est d'environ :", "45 %", "90 %", "10 %", "75 %"),
    Q("La croissance des villes des pays du Sud est due à :", "l'exode rural et à l'accroissement naturel", "l'arrivée de retraités européens", "la baisse de la natalité", "le tourisme uniquement"),
])
lot("urb", "Les villes mondiales : New York, Londres, Tokyo, Paris au sommet ; elles concentrent sièges d'entreprises, bourses, universités, médias, organisations internationales, grands aéroports.", [
    Q("Laquelle de ces villes est une ville mondiale de premier rang ?", "Londres", "Nouméa", "Clermont-Ferrand", "Port-Vila"),
    Q("Une fonction typique d'une ville mondiale est :", "la présence d'une grande bourse", "l'agriculture", "la pêche artisanale", "l'élevage"),
    Q("Paris accueille le siège :", "de l'UNESCO", "de l'ONU", "de l'OTAN", "de la FIFA"),
    Q("Genève accueille de nombreuses :", "organisations internationales", "usines automobiles", "mines", "plages"),
    Q("Bruxelles accueille le siège :", "des principales institutions de l'Union européenne", "de l'ONU", "du FMI", "de l'UNESCO"),
    Q("Les villes mondiales sont reliées entre elles par :", "des hubs aéroportuaires et des réseaux numériques", "des sentiers", "des canaux", "des fleuves"),
    Q("Dubaï est devenue une ville mondiale grâce notamment à :", "son hub aéroportuaire et son port", "ses forêts", "ses mines de charbon", "son agriculture"),
    Q("Singapour est une ville mondiale connue pour :", "son port et sa place financière", "ses rizières", "son désert", "ses stations de ski"),
])
lot("urb", "Des villes inégalement connectées : les grandes métropoles sont au cœur des réseaux (aéroports, câbles, autoroutes) ; d'autres villes restent en marge de la mondialisation.", [
    Q(VOC("hub"), "un nœud de correspondances où convergent de nombreuses lignes", "une petite gare", "un village isolé", "un pont"),
    Q(VOC("mondialisation"), "la mise en relation des différentes parties du monde par les échanges", "la découverte des continents", "un tour du monde", "une carte du monde"),
    Q(VOC("connectivité"), "le degré de raccordement d'un lieu aux réseaux", "le nombre d'habitants", "la taille d'une ville", "l'altitude"),
    Q(VOC("câble sous-marin"), "un câble au fond des océans qui transporte les données d'internet", "une corde de bateau", "un tuyau de pétrole", "une ligne de pêche"),
    Q("Environ quelle part des échanges internationaux de données passe par les câbles sous-marins ?", "environ 99 %", "environ 10 %", "environ 50 %", "aucune"),
    Q("Une ville mal connectée aux réseaux mondiaux est par exemple :", "une petite ville enclavée du Sahel", "New York", "Londres", "Shanghai"),
    Q(VOC("fracture numérique"), "l'inégal accès à internet et au numérique", "un écran cassé", "une erreur de calcul", "une panne d'électricité"),
    Q("Les métropoles concentrent les sièges des :", "firmes transnationales", "exploitations agricoles", "petits commerces de village", "mines"),
])
lot("urb", "Les paysages urbains : skyline et quartiers d'affaires (CBD), grands ensembles, banlieues pavillonnaires, bidonvilles, friches, zones commerciales, espaces verts.", [
    Q(VOC("skyline"), "la ligne des gratte-ciel qui se détachent sur le ciel", "une piste de ski", "un pont suspendu", "une autoroute"),
    Q(VOC("CBD"), "le quartier central des affaires", "une chaîne de télévision", "une gare", "un hôpital"),
    Q(VOC("étalement urbain"), "l'extension de la ville sur les espaces agricoles et naturels", "la construction en hauteur", "la rénovation du centre", "le départ des citadins"),
    Q(VOC("friche urbaine"), "un espace abandonné en ville (ancienne usine, voie ferrée)", "un jardin public", "un marché", "une place"),
    Q(VOC("rénovation urbaine"), "la transformation de quartiers dégradés", "la destruction d'une ville entière", "la création de bidonvilles", "l'arrivée de touristes"),
    Q(VOC("ségrégation socio-spatiale"), "la séparation des populations riches et pauvres dans des quartiers différents", "le tri des déchets", "la séparation des routes", "la division administrative"),
    Q("Un exemple de grand bidonville d'Afrique est :", "Kibera à Nairobi", "Manhattan", "La Défense", "Shibuya"),
    Q("La Défense est :", "le quartier d'affaires de Paris", "une base militaire", "un parc naturel", "un port"),
])
lot("urb", "Une ville d'un pays développé (New York, Londres) et une ville d'un pays en développement (Lagos, Mumbai) : points communs (métropolisation) et différences (bidonvilles, informel).", [
    Q("New York est une ville :", "des États-Unis", "du Canada", "du Royaume-Uni", "d'Australie"),
    Q("Manhattan est :", "le cœur de New York avec ses gratte-ciel", "un quartier de Londres", "une île de Nouvelle-Calédonie", "une banlieue de Paris"),
    Q("À Lagos, une grande partie de la population vit de :", "l'économie informelle", "l'agriculture intensive", "l'industrie spatiale", "la finance mondiale uniquement"),
    Q("Mumbai est la capitale économique :", "de l'Inde", "du Pakistan", "du Bangladesh", "du Sri Lanka"),
    Q("Bollywood, l'industrie du cinéma indien, se trouve à :", "Mumbai", "Delhi", "Calcutta", "Bangalore"),
    Q("Nollywood, l'industrie du cinéma nigériane, est centrée sur :", "Lagos", "Abuja", "Dakar", "Le Caire"),
    Q("Dans les deux types de villes, on observe :", "des inégalités sociales", "l'absence de pauvreté", "l'absence de gratte-ciel", "une population en baisse partout"),
    Q("Londres est traversée par :", "la Tamise", "la Seine", "le Rhin", "l'Hudson"),
])
lot("urb", "Les mobilités urbaines : transports en commun (métro, BRT), congestion, navettes domicile-travail, ville des courtes distances, mobilités douces.", [
    Q(VOC("mobilité douce"), "un déplacement sans moteur (marche, vélo)", "un déplacement en avion", "un déplacement en camion", "un voyage en bateau à moteur"),
    Q(VOC("BRT (bus à haut niveau de service)"), "des bus rapides en voies réservées", "un train de nuit", "un tramway souterrain", "un téléphérique"),
    Q("Le Néobus de Nouméa est un exemple de :", "bus à haut niveau de service", "métro", "train", "ferry"),
    Q(VOC("congestion"), "la saturation de la circulation", "une maladie", "une ville vide", "une autoroute neuve"),
    Q("Le premier métro du monde a été construit à :", "Londres", "Paris", "New York", "Tokyo"),
    Q("Les navettes domicile-travail sont aussi appelées :", "mobilités pendulaires", "migrations internationales", "tourisme", "exode rural"),
    Q(VOC("ville du quart d'heure"), "une ville où l'on trouve services et emplois à 15 minutes de chez soi", "une ville construite en 15 minutes", "une ville de 15 habitants", "une horloge géante"),
    Q("Pour lutter contre la congestion, certaines villes instaurent :", "un péage urbain", "des autoroutes au centre", "des parkings gratuits partout", "l'interdiction du vélo"),
])
lot("urb", "Des villes durables : réduire l'étalement, densifier, développer les transports en commun, végétaliser, recycler, rénover les logements, inclure tous les habitants.", [
    Q("Pour limiter l'étalement urbain, on peut :", "densifier la ville existante", "construire loin dans les champs", "agrandir les parkings", "multiplier les maisons isolées"),
    Q(VOC("densifier"), "augmenter le nombre de logements sur un même espace", "réduire la population", "agrandir les jardins", "démolir les immeubles"),
    Q("Copenhague est connue pour :", "la place du vélo dans la ville", "ses gratte-ciel géants", "ses embouteillages", "ses mines"),
    Q(VOC("écoquartier"), "un quartier conçu pour réduire son impact écologique", "un quartier d'écoles", "un quartier sans habitants", "un centre commercial"),
    Q(VOC("toit végétalisé"), "un toit couvert de plantes", "un toit en paille", "un toit en tôle", "un toit cassé"),
    Q("Une ville durable doit aussi être :", "inclusive, pour tous les habitants", "réservée aux riches", "sans transports", "sans espaces verts"),
    Q(VOC("îlot de fraîcheur"), "un espace (parc, fontaine) plus frais lors des fortes chaleurs", "une glace", "un congélateur", "une île polaire"),
    Q("Masdar, aux Émirats arabes unis, est un projet de ville :", "durable et économe en énergie", "minière", "agricole", "militaire"),
])

# ============================================================ UN MONDE DE MIGRANTS
lot("mig", "Les migrations internationales : environ 280 millions de migrants internationaux (environ 3,6 % de la population mondiale). Le premier pays d'accueil est les États-Unis.", [
    Q("Environ combien y a-t-il de migrants internationaux dans le monde ?", "280 millions", "28 millions", "2,8 milliards", "2 millions"),
    Q("Les migrants internationaux représentent environ :", "3,6 % de la population mondiale", "36 % de la population mondiale", "0,1 %", "75 %"),
    Q("Le premier pays d'accueil des migrants dans le monde est :", "les États-Unis", "la France", "le Japon", "la Chine"),
    Q(VOC("migrant international"), "une personne qui vit dans un autre pays que son pays de naissance", "un touriste", "un étudiant en voyage d'une semaine", "un habitant d'une autre ville"),
    Q(VOC("pays de départ"), "le pays que quittent les migrants", "le pays d'arrivée", "un pays en guerre uniquement", "un pays riche"),
    Q(VOC("flux migratoire"), "un déplacement de nombreux migrants entre deux régions", "un fleuve", "une marée", "une route commerciale"),
    Q("Les migrations entre pays du Sud (Sud-Sud) sont :", "aussi nombreuses que les migrations Sud-Nord", "inexistantes", "très rares", "interdites"),
    Q("Un grand pays d'émigration est :", "l'Inde", "la Suisse", "le Luxembourg", "la Norvège"),
])
lot("mig", "Les causes des migrations : économiques (travail, salaires), politiques (guerres, persécutions), climatiques, familiales (regroupement familial), études.", [
    Q(VOC("migration économique"), "une migration pour trouver du travail ou de meilleurs revenus", "un voyage d'affaires d'un jour", "un départ en vacances", "un déménagement pour la météo"),
    Q(VOC("réfugié"), "une personne qui fuit la guerre ou les persécutions et est protégée par le droit international", "un touriste", "un travailleur saisonnier", "un étudiant"),
    Q(VOC("demandeur d'asile"), "une personne qui demande à être protégée comme réfugiée", "un touriste perdu", "un travailleur qualifié", "un retraité"),
    Q(VOC("regroupement familial"), "le droit pour un migrant de faire venir sa famille", "une réunion de famille à Noël", "un mariage", "une adoption"),
    Q(VOC("facteur attractif"), "ce qui attire les migrants dans un pays (emploi, sécurité)", "une cause de départ", "un obstacle", "une frontière"),
    Q(VOC("facteur répulsif"), "ce qui pousse les habitants à quitter leur pays", "ce qui attire les migrants", "un visa", "une ambassade"),
    Q("Une grande crise de réfugiés depuis 2011 concerne :", "la Syrie", "la Suisse", "le Canada", "la Norvège"),
    Q("Depuis 2022, des millions de réfugiés ont fui :", "l'Ukraine", "le Danemark", "l'Islande", "le Portugal"),
])
lot("mig", "Les grands couloirs migratoires : Mexique → États-Unis, Afrique et Moyen-Orient → Europe (Méditerranée), Asie du Sud → pays du Golfe, Amérique centrale → États-Unis.", [
    Q("Le couloir migratoire le plus important du monde relie :", "le Mexique et les États-Unis", "la France et la Belgique", "le Japon et la Corée", "l'Australie et la Nouvelle-Zélande"),
    Q("Les pays du Golfe (Qatar, Émirats) accueillent surtout des travailleurs venus :", "d'Asie du Sud (Inde, Pakistan, Bangladesh, Népal)", "d'Europe du Nord", "d'Amérique du Sud", "d'Océanie"),
    Q("Au Qatar et aux Émirats, les étrangers représentent :", "la grande majorité de la population", "1 % de la population", "aucun habitant", "un tiers des touristes"),
    Q("La route migratoire de la Méditerranée centrale relie surtout :", "la Libye et la Tunisie à l'Italie", "la France à l'Espagne", "la Grèce à la Turquie uniquement", "le Maroc à la Norvège"),
    Q("L'île italienne souvent atteinte par les migrants est :", "Lampedusa", "la Sardaigne", "Capri", "la Corse"),
    Q("La route des Canaries est empruntée par des migrants partis :", "d'Afrique de l'Ouest", "d'Amérique du Sud", "d'Asie", "d'Europe du Nord"),
    Q("Les Philippines sont un grand pays de départ de :", "travailleurs migrants (marins, soignants, employés de maison)", "touristes de luxe", "retraités", "réfugiés climatiques uniquement"),
    Q("La frontière entre les États-Unis et le Mexique mesure environ :", "3 000 km", "300 km", "30 000 km", "30 km"),
])
lot("mig", "Les conséquences des migrations : pour les pays de départ (transferts d'argent, fuite des cerveaux), pour les pays d'accueil (main-d'œuvre, diversité culturelle, débats politiques).", [
    Q(VOC("remises (transferts de fonds)"), "l'argent envoyé par les migrants à leur famille restée au pays", "les soldes des magasins", "les impôts", "les dettes des États"),
    Q(VOC("fuite des cerveaux"), "le départ à l'étranger des personnes très diplômées", "une maladie", "une perte de mémoire", "un exercice de logique"),
    Q("Pour certains pays pauvres, les transferts des migrants représentent :", "une part importante de la richesse nationale", "rien du tout", "une perte d'argent", "un impôt"),
    Q("Un effet positif de l'immigration pour un pays vieillissant est :", "l'apport de main-d'œuvre", "la hausse de la mortalité", "la baisse de la population active", "la fermeture des écoles"),
    Q(VOC("diaspora"), "les membres d'une communauté dispersés dans plusieurs pays", "une maladie", "un drapeau", "une langue morte"),
    Q("Les « Chinatowns » sont des quartiers marqués par :", "la diaspora chinoise", "le tourisme japonais", "l'immigration italienne", "les Inuits"),
    Q(VOC("intégration"), "le processus par lequel un migrant trouve sa place dans la société d'accueil", "le refus d'un migrant", "un calcul mathématique uniquement", "une expulsion"),
    Q("Une grande partie des soignants dans certains pays riches est :", "d'origine immigrée", "robotisée", "absente", "touriste"),
])
lot("mig", "Contrôler les frontières : visas, murs et barrières (États-Unis–Mexique, Ceuta et Melilla), agence Frontex de l'Union européenne, espace Schengen (libre circulation).", [
    Q(VOC("visa"), "une autorisation d'entrer dans un pays étranger", "un passeport", "une carte bancaire", "un billet d'avion"),
    Q(VOC("espace Schengen"), "un espace européen de libre circulation sans contrôle aux frontières intérieures", "une région d'Allemagne", "un traité de paix", "une zone de pêche"),
    Q("Frontex est :", "l'agence européenne de garde-frontières", "une entreprise de transport", "une ONG d'aide aux migrants", "une compagnie aérienne"),
    Q("Ceuta et Melilla sont des villes espagnoles situées :", "en Afrique du Nord", "aux Canaries", "en Amérique du Sud", "en Asie"),
    Q(VOC("frontière"), "une limite qui sépare deux États", "un fleuve uniquement", "une route", "une montagne uniquement"),
    Q(VOC("passeur"), "une personne qui fait traverser illégalement une frontière contre de l'argent", "un douanier", "un facteur", "un joueur de football"),
    Q(VOC("sans-papiers"), "un étranger qui vit dans un pays sans titre de séjour", "un étudiant sans cahier", "un touriste", "un réfugié reconnu"),
    Q("Le pays qui a construit un mur à sa frontière sud est :", "les États-Unis", "le Canada", "la France", "le Japon"),
])
lot("mig", "Les migrations dans le Pacifique et en Nouvelle-Calédonie : Wallisiens et Futuniens, Vanuatais, Métropolitains, Asiatiques ; migrations internes vers le Grand Nouméa ; Océaniens vers l'Australie et la Nouvelle-Zélande.", [
    Q("En Nouvelle-Calédonie vivent plus de Wallisiens et Futuniens :", "qu'à Wallis-et-Futuna même", "qu'en Australie entière", "qu'en Chine", "qu'en France métropolitaine entière"),
    Q("Beaucoup de Calédoniens de la Brousse et des îles migrent vers :", "le Grand Nouméa", "Tahiti", "le Japon", "l'Antarctique"),
    Q("Les Océaniens (Samoans, Tongiens) émigrent beaucoup vers :", "la Nouvelle-Zélande et l'Australie", "l'Europe de l'Est", "l'Afrique", "l'Amérique du Sud"),
    Q("La Nouvelle-Calédonie a accueilli au XIXe siècle et au début du XXe des travailleurs venus :", "d'Indonésie (Java), du Vietnam et du Japon", "de Norvège", "du Brésil", "d'Afrique du Sud"),
    Q("Au XIXe siècle, la France a envoyé en Nouvelle-Calédonie :", "des bagnards (transportés et déportés)", "des cosmonautes", "des pêcheurs de baleines islandais", "des moines tibétains"),
    Q("Auckland est la ville du monde qui compte :", "le plus grand nombre de Polynésiens", "le moins d'habitants", "le plus de Lapons", "le plus de Japonais"),
    Q("Les Ni-Vanuatu qui viennent travailler en Nouvelle-Calédonie sont originaires :", "du Vanuatu", "des Fidji", "de Tahiti", "des Salomon"),
    Q("Les déplacements des étudiants calédoniens vers la métropole sont des migrations :", "pour les études", "de réfugiés", "touristiques", "climatiques"),
])
lot("mig", "Les réfugiés et déplacés : plus de 100 millions de personnes déplacées de force dans le monde ; la plupart restent dans leur pays (déplacés internes) ou dans un pays voisin. Le HCR les protège.", [
    Q("Le HCR est l'agence de l'ONU pour :", "les réfugiés", "le commerce", "la santé", "le tourisme"),
    Q(VOC("déplacé interne"), "une personne qui a fui sa région mais reste dans son pays", "un touriste", "un migrant international", "un expatrié"),
    Q("La plupart des réfugiés sont accueillis :", "dans des pays voisins de leur pays d'origine", "en Europe du Nord", "en Amérique du Nord", "en Océanie"),
    Q("Un grand pays d'accueil de réfugiés est :", "la Turquie", "le Luxembourg", "l'Islande", "Monaco"),
    Q(VOC("camp de réfugiés"), "un lieu d'accueil provisoire, souvent sous tentes, pour les réfugiés", "un camp de vacances", "un camp militaire", "un camping"),
    Q("La Convention qui définit le statut de réfugié date de :", "1951 (Genève)", "1789", "2015", "1914"),
    Q("Environ combien de personnes sont déplacées de force dans le monde ?", "plus de 100 millions", "1 million", "10 000", "1 milliard"),
    Q(VOC("réfugié climatique"), "une personne qui fuit les effets du changement climatique", "un météorologue", "un touriste au soleil", "un habitant des pôles"),
])
lot("mig", "Les migrations de travail qualifié et peu qualifié : informaticiens indiens dans la Silicon Valley, médecins, saisonniers agricoles, travailleurs du bâtiment dans le Golfe.", [
    Q("Beaucoup d'informaticiens indiens travaillent :", "dans la Silicon Valley", "dans les mines du Sahara", "en Antarctique", "sur les bateaux de pêche"),
    Q(VOC("travailleur saisonnier"), "un travailleur embauché pour une saison (récoltes, tourisme)", "un retraité", "un étudiant", "un réfugié"),
    Q("Les grands chantiers du Qatar (stades de la Coupe du monde 2022) ont employé surtout :", "des travailleurs d'Asie du Sud", "des Européens", "des Américains", "des Australiens"),
    Q(VOC("expatrié"), "une personne qui vit et travaille à l'étranger, souvent qualifiée", "un réfugié", "un sans-papiers", "un touriste"),
    Q("Les pays riches recrutent à l'étranger beaucoup :", "de médecins et d'infirmiers", "d'agriculteurs uniquement", "de mineurs", "de pêcheurs"),
    Q("La carte verte (*green card*) permet de :", "résider et travailler aux États-Unis", "conduire en France", "voyager gratuitement", "voter en Europe"),
    Q("En Australie et en Nouvelle-Zélande, des Océaniens viennent pour :", "les récoltes de fruits (travail saisonnier)", "les mines d'or uniquement", "le ski", "l'armée"),
    Q("Une migration qualifiée profite au pays d'accueil car :", "elle apporte des compétences", "elle coûte cher", "elle fait baisser la population", "elle ferme les universités"),
])

# ============================================================ LE TOURISME ET SES ESPACES
lot("tou", "Le tourisme international : environ 1,4 milliard d'arrivées de touristes internationaux par an. La France est la première destination mondiale (environ 100 millions de visiteurs).", [
    Q("Quelle est la première destination touristique du monde ?", "la France", "les États-Unis", "la Chine", "l'Italie"),
    Q("Environ combien d'arrivées de touristes internationaux y a-t-il par an dans le monde ?", "1,4 milliard", "14 millions", "140 milliards", "140 000"),
    Q("La France accueille environ chaque année :", "100 millions de touristes internationaux", "1 million", "1 milliard", "10 000"),
    Q(VOC("touriste"), "une personne qui voyage hors de chez elle au moins une nuit pour ses loisirs", "un travailleur frontalier", "un migrant", "un habitant"),
    Q("La deuxième destination touristique mondiale est souvent :", "l'Espagne", "le Japon", "l'Islande", "le Groenland"),
    Q("Les touristes qui dépensent le plus dans le monde sont souvent :", "les Chinois et les Américains", "les Islandais", "les Tchadiens", "les Bhoutanais"),
    Q("La plupart des touristes internationaux viennent :", "des pays développés et émergents", "des pays les moins avancés", "des îles du Pacifique", "d'Antarctique"),
    Q("Le tourisme représente environ :", "10 % de l'économie mondiale", "0,01 %", "90 %", "50 %"),
])
lot("tou", "Les formes de tourisme : balnéaire (mer), de montagne, urbain et culturel, vert (nature), d'affaires, de croisière, religieux, écotourisme, tourisme de masse.", [
    Q(VOC("tourisme balnéaire"), "le tourisme au bord de la mer", "le tourisme en montagne", "le tourisme en ville", "le tourisme d'affaires"),
    Q(VOC("tourisme culturel"), "le tourisme pour visiter musées et monuments", "le tourisme de plage", "le tourisme de ski", "le tourisme médical"),
    Q(VOC("écotourisme"), "un tourisme qui respecte la nature et les populations locales", "un tourisme de masse", "un tourisme en ville", "un tourisme spatial"),
    Q(VOC("tourisme religieux"), "un voyage vers des lieux saints (pèlerinage)", "un voyage d'affaires", "une croisière", "un voyage scolaire"),
    Q("La Mecque, Lourdes et Jérusalem sont des lieux de :", "tourisme religieux", "tourisme balnéaire", "tourisme d'affaires", "tourisme de ski"),
    Q(VOC("croisière"), "un voyage en paquebot avec escales", "un voyage en avion", "une randonnée", "un voyage en train"),
    Q(VOC("tourisme d'affaires"), "les voyages pour des réunions, congrès et salons professionnels", "les vacances au soleil", "le camping", "le tourisme religieux"),
    Q(VOC("tourisme de masse"), "l'afflux de très nombreux touristes dans les mêmes lieux", "un voyage seul", "le tourisme de luxe", "le tourisme spatial"),
])
lot("tou", "Les grands lieux touristiques : Paris (tour Eiffel, Louvre), Venise, Barcelone, Machu Picchu, pyramides de Gizeh, Grande Muraille, Bali, Phuket, Caraïbes, Côte d'Azur, Alpes.", [
    Q("Le musée le plus visité du monde est :", "le Louvre", "le British Museum", "le Prado", "le musée de Nouméa"),
    Q("Les pyramides de Gizeh se trouvent en :", "Égypte", "Mexique", "Pérou", "Chine"),
    Q("Bali est une île touristique :", "d'Indonésie", "de Thaïlande", "des Philippines", "du Japon"),
    Q("Phuket est une station balnéaire :", "de Thaïlande", "d'Indonésie", "du Vietnam", "de Malaisie"),
    Q("Venise est célèbre pour :", "ses canaux", "ses gratte-ciel", "ses volcans", "ses déserts"),
    Q("La Grande Muraille se trouve en :", "Chine", "Inde", "Mongolie uniquement", "Russie"),
    Q("Le Machu Picchu attire des touristes au :", "Pérou", "Mexique", "Chili", "Brésil"),
    Q("Les Alpes accueillent surtout un tourisme :", "de sports d'hiver et de randonnée", "balnéaire", "de désert", "de croisière"),
])
lot("tou", "Les effets du tourisme : emplois, devises, aménagements (hôtels, aéroports, marinas) ; mais aussi surtourisme, pollution, hausse des loyers, transformation des sociétés locales.", [
    Q(VOC("surtourisme"), "un excès de touristes qui dégrade un lieu et la vie des habitants", "un tourisme sur les toits", "le tourisme spatial", "un tourisme rare"),
    Q("Venise a instauré une taxe d'entrée pour les visiteurs d'un jour afin de lutter contre :", "le surtourisme", "le froid", "la pollution industrielle", "la pêche"),
    Q("À Barcelone, des habitants protestent contre :", "les effets du tourisme de masse (loyers, foule)", "la mer", "les écoles", "les hôpitaux"),
    Q("Le tourisme apporte au pays d'accueil :", "des devises et des emplois", "uniquement des dépenses", "aucun revenu", "une baisse de population"),
    Q(VOC("devise"), "une monnaie étrangère", "une phrase célèbre", "un ticket de bus", "une taxe locale"),
    Q("Un effet négatif des locations touristiques en ville est :", "la hausse des loyers pour les habitants", "la baisse des prix", "la disparition des touristes", "la création de forêts"),
    Q("Les paquebots de croisière sont critiqués pour :", "leur pollution et l'afflux massif de passagers", "leur discrétion", "leur faible taille", "leur absence de passagers"),
    Q("Pour un petit pays insulaire, le tourisme peut représenter :", "une part majeure de l'économie", "rien", "une dépense obligatoire", "un danger militaire"),
])
lot("tou", "Le tourisme en Nouvelle-Calédonie : environ 120 000 touristes par an et de nombreux croisiéristes ; clientèles de métropole, d'Australie, du Japon, de Nouvelle-Zélande ; lagon, île des Pins, Ouvéa, Grand Sud.", [
    Q("Les touristes en Nouvelle-Calédonie viennent beaucoup :", "de métropole, d'Australie, du Japon et de Nouvelle-Zélande", "d'Afrique du Sud uniquement", "d'Islande", "du Canada uniquement"),
    Q("L'aéroport international de la Nouvelle-Calédonie est :", "La Tontouta", "Magenta", "Koné", "Lifou-Wanaham"),
    Q("Magenta est :", "l'aéroport des vols intérieurs à Nouméa", "un port de pêche", "une plage", "un sommet"),
    Q("L'île des Pins est célèbre pour :", "ses piscines naturelles et ses pins colonnaires", "ses gratte-ciel", "ses volcans actifs", "ses stations de ski"),
    Q("Ouvéa est surnommée :", "l'île la plus proche du paradis", "l'île aux trésors", "l'île de la Tortue", "l'île de Pâques"),
    Q("Le Centre culturel Tjibaou, à Nouméa, a été conçu par l'architecte :", "Renzo Piano", "Le Corbusier", "Gustave Eiffel", "Frank Gehry"),
    Q("Les croisiéristes restent en général à Nouméa :", "une seule journée", "un mois", "un an", "jamais"),
    Q("Un atout touristique majeur de la Nouvelle-Calédonie est :", "son lagon inscrit au patrimoine mondial", "ses pistes de ski", "ses glaciers", "son désert de sable"),
])
lot("tou", "Les aménagements touristiques : stations intégrées, resorts, marinas, aéroports, parcs d'attractions (Disneyland Paris, premier en Europe), patrimoine protégé.", [
    Q(VOC("station intégrée"), "une station touristique entièrement construite d'un coup pour les touristes", "une station de métro", "une station-service", "une station météo"),
    Q(VOC("resort"), "un complexe hôtelier qui offre hébergement et loisirs sur place", "un ressort", "une prison", "un port de commerce"),
    Q("Le parc d'attractions le plus visité d'Europe est :", "Disneyland Paris", "le Parc Astérix", "Europa-Park", "Port Aventura"),
    Q("Pour développer le tourisme, un État construit souvent :", "des aéroports et des routes", "des mines", "des usines chimiques", "des prisons"),
    Q(VOC("patrimoine mondial de l'UNESCO"), "une liste de sites remarquables protégés", "une liste d'entreprises", "un classement sportif", "un musée unique"),
    Q("Cancún, au Mexique, est un exemple de station balnéaire :", "créée de toutes pièces pour le tourisme", "médiévale", "de montagne", "polaire"),
    Q(VOC("littoralisation touristique"), "la concentration des aménagements touristiques sur les côtes", "la disparition des plages", "l'érosion des montagnes", "le départ des touristes"),
    Q("Les Maldives sont célèbres pour leurs :", "hôtels sur pilotis sur des atolls", "pistes de ski", "volcans", "gratte-ciel"),
])
lot("tou", "Les flux touristiques : surtout entre pays proches et au sein des pays riches (Europe, Amérique du Nord, Asie de l'Est), des pays du Nord vers les littoraux ensoleillés du Sud.", [
    Q("La première région d'accueil des touristes internationaux est :", "l'Europe", "l'Afrique", "l'Océanie", "l'Antarctique"),
    Q("Les touristes européens vont souvent vers :", "les littoraux de la Méditerranée", "le pôle Nord", "le Sahara central", "la Sibérie"),
    Q("Les touristes nord-américains vont souvent dans :", "les Caraïbes et au Mexique", "le désert de Gobi", "l'Arctique russe", "le Sahel"),
    Q(VOC("héliotropisme"), "l'attirance des touristes pour les régions ensoleillées", "la peur du soleil", "l'étude des hélicoptères", "la culture des tournesols uniquement"),
    Q("Le continent qui reçoit le moins de touristes internationaux est :", "l'Afrique (hors Afrique du Nord) et l'Océanie", "l'Europe", "l'Amérique du Nord", "l'Asie de l'Est"),
    Q("Les flux touristiques se font majoritairement :", "par avion pour les longues distances", "à cheval", "à pied", "en sous-marin"),
    Q("Les touristes japonais en Nouvelle-Calédonie viennent souvent pour :", "les voyages de noces et le lagon", "le ski", "les mines", "la chasse au caribou"),
    Q("Les Australiens en vacances en Nouvelle-Calédonie arrivent souvent :", "en croisière ou en avion", "en train", "en voiture", "à vélo"),
])
lot("tou", "Le tourisme durable : respecter l'environnement, les cultures locales, répartir les bénéfices, limiter les déplacements en avion, développer le tourisme de proximité et l'accueil en tribu.", [
    Q(VOC("tourisme durable"), "un tourisme qui respecte l'environnement et les habitants sur le long terme", "un tourisme très long", "un voyage permanent", "un tourisme sans touristes"),
    Q("L'accueil en tribu en Nouvelle-Calédonie permet :", "de découvrir la culture kanak et de faire vivre les tribus", "de construire des hôtels géants", "de chasser le cagou", "d'exploiter des mines"),
    Q("Un geste de touriste responsable est :", "ne pas marcher sur les coraux", "laisser ses déchets sur la plage", "cueillir des plantes protégées", "nourrir les poissons avec du pain"),
    Q("L'avion est critiqué pour :", "ses fortes émissions de CO2", "sa lenteur", "son bruit sous l'eau", "son faible coût"),
    Q(VOC("tourisme de proximité"), "des vacances près de chez soi", "un tourisme spatial", "un voyage à l'autre bout du monde", "un tourisme de croisière"),
    Q("La « coutume » en milieu kanak consiste notamment à :", "offrir un geste coutumier en arrivant en tribu", "payer une taxe en euros", "prendre des photos sans demander", "acheter des souvenirs"),
    Q("Un label écologique pour l'hébergement garantit :", "le respect de critères environnementaux", "un prix bas", "un hôtel de luxe", "la présence d'une piscine"),
    Q("Limiter le nombre de visiteurs dans un site fragile sert à :", "le préserver", "augmenter les recettes à tout prix", "le détruire", "attirer plus de monde"),
])

# ============================================================ MERS ET OCÉANS
lot("mer", "Un monde maritimisé : les océans couvrent environ 70 % de la surface de la Terre ; plus de 80 % des marchandises échangées dans le monde voyagent par mer.", [
    Q("Les océans couvrent environ quelle part de la surface terrestre ?", "70 %", "30 %", "50 %", "90 %"),
    Q("Quelle part des marchandises échangées dans le monde voyage par la mer ?", "plus de 80 %", "environ 10 %", "environ 30 %", "100 %"),
    Q(VOC("maritimisation"), "le rôle croissant de la mer dans les échanges et l'économie", "la montée du niveau de la mer", "la pêche artisanale", "l'érosion des côtes"),
    Q(VOC("conteneurisation"), "le transport des marchandises dans des conteneurs standardisés", "la mise en bouteille", "la construction de ports de pêche", "la pollution maritime"),
    Q("Le conteneur standard mesure environ :", "6 ou 12 mètres de long", "1 mètre", "100 mètres", "50 centimètres"),
    Q("Les plus grands porte-conteneurs peuvent transporter plus de :", "20 000 conteneurs", "200 conteneurs", "2 000 000 conteneurs", "20 conteneurs"),
    Q("L'EVP (équivalent vingt pieds) est une unité qui mesure :", "le nombre de conteneurs", "la vitesse d'un navire", "la profondeur de l'eau", "le poids du poisson"),
    Q("Le transport maritime est utilisé surtout parce qu'il est :", "peu coûteux pour de grandes quantités", "très rapide", "aérien", "réservé aux passagers"),
])
lot("mer", "Les grands ports : Shanghai (1er mondial), Singapour, Ningbo, Shenzhen, Busan, Rotterdam (1er européen). Les façades maritimes : Asie de l'Est, Northern Range (du Havre à Hambourg), côtes américaines.", [
    Q("Le premier port mondial pour les conteneurs est :", "Shanghai", "Rotterdam", "New York", "Le Havre"),
    Q("La façade maritime européenne qui va du Havre à Hambourg s'appelle :", "la Northern Range", "la Sun Belt", "la Riviera", "la Côte d'Azur"),
    Q("Le premier port d'Europe est :", "Rotterdam", "Marseille", "Hambourg", "Anvers"),
    Q("La plupart des plus grands ports mondiaux se trouvent :", "en Asie de l'Est", "en Afrique", "en Océanie", "en Amérique du Sud"),
    Q(VOC("façade maritime"), "un littoral regroupant plusieurs grands ports proches et leur arrière-pays", "un immeuble au bord de la mer", "une plage", "une falaise"),
    Q(VOC("hinterland (arrière-pays)"), "l'espace intérieur desservi par un port", "une île", "le fond de la mer", "un pays voisin"),
    Q(VOC("interface"), "une zone de contact entre deux espaces (terre et mer)", "un écran d'ordinateur", "une frontière militaire", "une rivière"),
    Q("Singapour est un port situé :", "sur le détroit de Malacca", "sur le canal de Panama", "en mer Méditerranée", "dans le golfe Persique"),
])
lot("mer", "Les routes maritimes et les passages stratégiques : canal de Suez, canal de Panama, détroits de Malacca, d'Ormuz, de Gibraltar, Bab-el-Mandeb. Nouvelles routes de l'Arctique.", [
    Q("Le détroit d'Ormuz, par où passe une grande partie du pétrole mondial, relie le golfe Persique et :", "la mer d'Oman", "la mer Méditerranée", "la mer Noire", "la mer de Chine"),
    Q("Le détroit de Bab-el-Mandeb relie la mer Rouge et :", "le golfe d'Aden", "la mer du Nord", "la mer Caspienne", "l'océan Pacifique"),
    Q("Le canal de Suez permet d'éviter de contourner :", "l'Afrique", "l'Amérique du Sud", "l'Australie", "l'Asie"),
    Q("Le canal de Panama permet d'éviter de contourner :", "l'Amérique du Sud", "l'Afrique", "l'Asie", "l'Europe"),
    Q("La fonte de la banquise ouvre de nouvelles routes maritimes :", "dans l'Arctique", "dans le Sahara", "en Méditerranée", "en mer Rouge"),
    Q(VOC("point de passage stratégique"), "un passage étroit et essentiel pour le commerce maritime", "un passage piéton", "une frontière terrestre", "un aéroport"),
    Q("En 2021, le blocage du canal de Suez a été causé par :", "un porte-conteneurs échoué", "une tempête de neige", "une marée noire", "un séisme"),
    Q("La route maritime la plus fréquentée relie :", "l'Asie de l'Est et l'Europe", "l'Afrique et l'Antarctique", "l'Océanie et le Groenland", "l'Amérique du Sud et l'Antarctique"),
])
lot("mer", "Le droit de la mer (convention de Montego Bay, 1982) : mer territoriale (12 milles), ZEE (200 milles nautiques, ressources), haute mer (libre). La France a la deuxième ZEE du monde grâce à ses outre-mer.", [
    Q("La ZEE s'étend jusqu'à :", "200 milles nautiques des côtes", "12 milles", "2 000 km", "1 km"),
    Q("La mer territoriale s'étend jusqu'à :", "12 milles nautiques", "200 milles", "500 milles", "1 mille"),
    Q("La convention sur le droit de la mer a été signée à :", "Montego Bay (Jamaïque), en 1982", "Paris en 1789", "Genève en 1951", "Kyoto en 1997"),
    Q("Dans sa ZEE, un État a le droit :", "d'exploiter les ressources (pêche, minerais, pétrole)", "d'interdire tout passage de navires", "de construire des villes", "de modifier le climat"),
    Q(VOC("haute mer"), "l'espace maritime au-delà des ZEE, qui n'appartient à aucun État", "une mer en altitude", "une mer très profonde uniquement", "la marée haute"),
    Q("La France possède la deuxième ZEE du monde après :", "les États-Unis", "le Japon", "la Chine", "le Royaume-Uni"),
    Q("La ZEE de la Nouvelle-Calédonie mesure environ :", "1,4 million de km²", "14 000 km²", "140 km²", "14 millions de km²"),
    Q("Un mille nautique mesure environ :", "1 852 mètres", "1 kilomètre", "100 mètres", "10 kilomètres"),
])
lot("mer", "Les ressources des océans : pêche, aquaculture, hydrocarbures offshore, nodules polymétalliques des grands fonds, énergies marines ; et les tensions pour leur contrôle.", [
    Q(VOC("nodules polymétalliques"), "des boules de minerais sur les grands fonds marins", "des algues", "des coquillages", "des épaves"),
    Q(VOC("offshore"), "en mer, au large des côtes", "sur une île", "dans un port", "en montagne"),
    Q("La mer de Chine méridionale est un espace de tensions surtout entre :", "la Chine et ses voisins d'Asie du Sud-Est", "la France et l'Espagne", "l'Australie et la Nouvelle-Zélande", "le Canada et le Mexique"),
    Q(VOC("énergie marémotrice"), "l'énergie produite grâce aux marées", "l'énergie du vent", "l'énergie du pétrole", "l'énergie nucléaire"),
    Q("L'usine marémotrice de la Rance se trouve :", "en Bretagne", "en Nouvelle-Calédonie", "en Corse", "en Provence"),
    Q("Les grands fonds marins sont encore :", "très mal connus", "entièrement cartographiés", "tous exploités", "habités"),
    Q("Une ressource de la ZEE calédonienne est :", "la pêche au thon", "le pétrole exploité", "le charbon", "le diamant"),
    Q("L'exploitation minière des grands fonds est critiquée car :", "elle menace des écosystèmes fragiles et mal connus", "elle est trop facile", "elle ne rapporte rien", "elle crée des îles"),
])
lot("mer", "Les menaces sur les océans : surpêche, pollution plastique (« continents de plastique »), marées noires, acidification, réchauffement, piraterie (golfe d'Aden, golfe de Guinée).", [
    Q(VOC("piraterie maritime"), "l'attaque de navires en mer pour les voler ou prendre des otages", "un jeu vidéo", "la pêche illégale uniquement", "un sport nautique"),
    Q("Une région touchée par la piraterie est :", "le golfe de Guinée", "la mer Baltique", "le lac Léman", "la mer du Nord"),
    Q("La piraterie a été forte au large de :", "la Somalie", "la Norvège", "l'Islande", "la Nouvelle-Zélande"),
    Q(VOC("acidification des océans"), "la hausse de l'acidité de l'eau due à l'absorption du CO2", "le salage des océans", "le refroidissement des océans", "la pollution par le sucre"),
    Q("Les déchets plastiques s'accumulent dans les océans au cœur :", "des grands tourbillons (gyres) océaniques", "des ports uniquement", "des fleuves", "des glaciers"),
    Q("La marée noire de l'*Erika* (1999) a touché :", "la Bretagne", "la Nouvelle-Calédonie", "le Japon", "l'Australie"),
    Q(VOC("pêche illégale"), "une pêche non déclarée ou non autorisée", "la pêche à la ligne", "la pêche en famille", "la pêche sportive"),
    Q("Pour protéger les océans, on crée :", "des aires marines protégées", "des décharges en mer", "des plateformes pétrolières", "des ports géants partout"),
])
lot("mer", "Les puissances maritimes : marines militaires (États-Unis, Chine), flottes de commerce, armateurs (MSC, Maersk, CMA CGM — français), pavillons de complaisance (Panama, Liberia).", [
    Q(VOC("armateur"), "une entreprise qui possède et exploite des navires", "un fabricant d'armes", "un capitaine", "un port"),
    Q("CMA CGM, l'un des plus grands armateurs mondiaux, est une entreprise :", "française", "chinoise", "américaine", "japonaise"),
    Q(VOC("pavillon de complaisance"), "un pays où les armateurs immatriculent leurs navires pour payer moins de taxes", "un drapeau de fête", "un port de plaisance", "une île"),
    Q("Un grand pavillon de complaisance est :", "le Panama", "la Suisse", "l'Autriche", "la Mongolie"),
    Q("La première marine militaire du monde est celle :", "des États-Unis", "de la France", "du Brésil", "de l'Australie"),
    Q("La Chine construit :", "une puissante marine militaire et des ports partout dans le monde", "aucun navire", "uniquement des voiliers", "des sous-marins en bois"),
    Q("Les « nouvelles routes de la soie » sont un projet :", "chinois d'infrastructures (ports, routes, voies ferrées)", "français de textile", "européen de tourisme", "américain spatial"),
    Q("Nouméa accueille une base :", "des Forces armées de Nouvelle-Calédonie (marine)", "de sous-marins nucléaires américains", "de porte-avions chinois", "de pirates"),
])
lot("mer", "Les câbles sous-marins et les espaces maritimes du Pacifique : la Nouvelle-Calédonie est reliée au monde par les câbles Gondwana (vers l'Australie) ; le Pacifique est le plus grand océan.", [
    Q("La Nouvelle-Calédonie est reliée à internet surtout par :", "des câbles sous-marins (Gondwana)", "des pigeons voyageurs", "un pont", "des ballons"),
    Q("Le premier câble Gondwana relie la Nouvelle-Calédonie à :", "l'Australie", "le Japon", "le Chili", "la France directement"),
    Q("La rupture d'un câble sous-marin peut provoquer :", "une coupure d'internet", "un tsunami", "une marée noire", "un séisme"),
    Q("Le Pacifique est :", "le plus grand océan du monde", "le plus petit océan", "une mer fermée", "un lac"),
    Q("La fosse océanique la plus profonde du monde (environ 11 000 m) est :", "la fosse des Mariannes", "la fosse de Nouvelle-Calédonie", "la fosse de l'Atlantique Nord", "la fosse de la Méditerranée"),
    Q("Le Forum des îles du Pacifique réunit :", "les États et territoires du Pacifique Sud", "les pays d'Europe", "les pays d'Afrique", "les pays d'Asie centrale"),
    Q("Les petits États insulaires du Pacifique ont souvent :", "une petite superficie terrestre mais d'immenses ZEE", "une grande superficie et pas de ZEE", "aucun accès à la mer", "des déserts"),
    Q("La Polynésie française possède une ZEE :", "immense, plus grande que l'Europe", "minuscule", "nulle", "partagée avec le Japon"),
])

# ============================================================ LES ÉTATS-UNIS
lot("usa", "Les États-Unis : environ 340 millions d'habitants, 50 États, capitale Washington, première puissance économique mondiale. Grandes villes : New York, Los Angeles, Chicago, Houston.", [
    Q("Combien d'États composent les États-Unis ?", "50", "13", "100", "27"),
    Q("La capitale des États-Unis est :", "Washington", "New York", "Los Angeles", "Chicago"),
    Q("La plus grande ville des États-Unis est :", "New York", "Washington", "Miami", "Boston"),
    Q("La deuxième ville des États-Unis, en Californie, est :", "Los Angeles", "San Francisco", "Seattle", "Denver"),
    Q("Le dollar est la monnaie :", "des États-Unis", "du Royaume-Uni", "de la France", "du Japon"),
    Q("Les États-Unis sont la première puissance :", "économique mondiale", "démographique mondiale", "agricole uniquement", "touristique uniquement"),
    Q("L'Alaska et Hawaï sont :", "deux États des États-Unis", "des pays indépendants", "des provinces canadiennes", "des territoires français"),
    Q("Le plus grand fleuve des États-Unis est :", "le Mississippi", "l'Amazone", "le Saint-Laurent", "le Rhin"),
])
lot("usa", "Les grandes régions : Nord-Est (Mégalopole BosWash, ancienne Manufacturing Belt devenue en partie Rust Belt), Sun Belt (Sud et Ouest dynamiques), Grandes Plaines agricoles, Ouest.", [
    Q("La Sun Belt désigne :", "les États dynamiques du Sud et de l'Ouest", "les États du Nord-Est industriel", "les plaines agricoles du centre", "l'Alaska"),
    Q("La Rust Belt (« ceinture de la rouille ») désigne :", "les anciennes régions industrielles en déclin autour des Grands Lacs", "les déserts du Sud-Ouest", "la côte californienne", "la Floride"),
    Q("Détroit, en déclin, était la capitale :", "de l'automobile", "du cinéma", "de l'informatique", "du pétrole"),
    Q("La Mégalopole américaine (BosWash) s'étend de Boston à :", "Washington", "Miami", "Chicago", "Seattle"),
    Q("Les Grandes Plaines du centre sont surtout :", "agricoles (blé, maïs, élevage)", "urbanisées", "désertiques", "forestières"),
    Q("La Corn Belt est la région du :", "maïs", "coton", "café", "riz"),
    Q("La Sun Belt attire des habitants grâce :", "au climat, aux emplois et aux nouvelles industries", "au froid", "aux vieilles usines", "à la neige"),
    Q("Les Appalaches sont des montagnes situées :", "à l'est des États-Unis", "à l'ouest", "en Alaska", "en Californie"),
])
lot("usa", "Les pôles d'innovation : Silicon Valley (Californie : Apple, Google, Meta), Seattle (Microsoft, Amazon, Boeing), Houston (pétrole, NASA), Boston (universités : MIT, Harvard).", [
    Q("La Silicon Valley se trouve en :", "Californie", "Floride", "Texas", "New York"),
    Q("Les entreprises Microsoft et Amazon ont leur siège près de :", "Seattle", "Miami", "Chicago", "Denver"),
    Q("Houston est connue pour :", "le pétrole et le centre spatial de la NASA", "le cinéma", "les casinos", "les sports d'hiver"),
    Q("Les universités Harvard et MIT se trouvent près de :", "Boston", "Los Angeles", "Houston", "Atlanta"),
    Q("Les GAFAM sont :", "les géants américains du numérique", "des parcs nationaux", "des fleuves", "des universités"),
    Q("Hollywood, capitale du cinéma, se trouve à :", "Los Angeles", "New York", "Chicago", "Washington"),
    Q("Las Vegas, dans le désert du Nevada, est célèbre pour :", "ses casinos", "ses mines de charbon", "ses champs de blé", "son port"),
    Q("L'avionneur américain Boeing a été fondé à :", "Seattle", "Paris", "Toulouse", "Houston"),
])
lot("usa", "Les États-Unis dans la mondialisation : Wall Street (première place financière), grands ports (Los Angeles–Long Beach sur le Pacifique, New York sur l'Atlantique, Houston sur le golfe du Mexique), accord ACEUM avec le Canada et le Mexique.", [
    Q("Wall Street est :", "la première place financière du monde, à New York", "une autoroute", "un quartier de Los Angeles", "un parc national"),
    Q("Le premier port américain sur le Pacifique est :", "Los Angeles–Long Beach", "New York", "Miami", "Boston"),
    Q("L'accord commercial entre les États-Unis, le Canada et le Mexique s'appelle aujourd'hui :", "l'ACEUM", "l'Union européenne", "le Mercosur", "l'ASEAN"),
    Q("Les États-Unis ont trois façades maritimes : Atlantique, Pacifique et :", "golfe du Mexique", "océan Indien", "mer du Nord", "Méditerranée"),
    Q("Le premier partenaire commercial des États-Unis fait partie de :", "leurs voisins (Mexique, Canada) et de la Chine", "l'Antarctique", "l'Afrique centrale", "l'Océanie insulaire"),
    Q(VOC("soft power"), "l'influence par la culture et l'attractivité (cinéma, musique, universités)", "la puissance militaire", "un logiciel", "une boisson"),
    Q("Les maquiladoras sont des usines :", "installées au Mexique près de la frontière avec les États-Unis", "de Californie", "du Canada", "de Floride"),
    Q("Un exemple de soft power américain est :", "Hollywood et les géants du numérique", "l'armée uniquement", "les impôts", "les douanes"),
])
lot("usa", "La population américaine : diversité (Blancs, Hispaniques environ 19 %, Afro-Américains, Asiatiques, Amérindiens), forte immigration, déplacement vers le Sud et l'Ouest, inégalités.", [
    Q("Le groupe qui croît le plus vite aux États-Unis est celui des :", "Hispaniques et Asiatiques", "Européens", "Amérindiens", "Australiens"),
    Q("Les Hispaniques représentent environ :", "19 % de la population américaine", "1 %", "60 %", "90 %"),
    Q("La langue la plus parlée aux États-Unis après l'anglais est :", "l'espagnol", "le français", "le chinois", "l'allemand"),
    Q("La population américaine se déplace surtout vers :", "le Sud et l'Ouest (Sun Belt)", "le Nord-Est", "l'Alaska", "les Grandes Plaines"),
    Q("Les premiers habitants de l'Amérique du Nord sont :", "les Amérindiens", "les Européens", "les Africains", "les Asiatiques récents"),
    Q("Les États-Unis sont souvent décrits comme un « melting-pot » car :", "ils mêlent des populations d'origines très diverses", "ils fondent beaucoup de métaux", "ils produisent du fromage", "ils sont très froids"),
    Q("L'État le plus peuplé des États-Unis est :", "la Californie", "l'Alaska", "le Vermont", "le Wyoming"),
    Q("Une grande inégalité aux États-Unis concerne l'accès :", "aux soins de santé", "à la neige", "à la mer", "aux montagnes"),
])
lot("usa", "Un territoire immense et varié : environ 9,8 millions de km² ; Rocheuses à l'ouest, Appalaches à l'est, Grandes Plaines au centre, déserts du Sud-Ouest, Grands Lacs, côtes atlantique et pacifique.", [
    Q("La superficie des États-Unis est d'environ :", "9,8 millions de km²", "98 000 km²", "980 000 km²", "98 millions de km²"),
    Q("Les Rocheuses se trouvent :", "à l'ouest des États-Unis", "à l'est", "au centre", "en Floride"),
    Q("Les Grands Lacs sont à la frontière entre les États-Unis et :", "le Canada", "le Mexique", "Cuba", "la Russie"),
    Q("Le Grand Canyon se trouve dans l'État :", "d'Arizona", "de New York", "de Floride", "du Texas"),
    Q("La vallée de la Mort, l'un des lieux les plus chauds du monde, est en :", "Californie", "Alaska", "Maine", "Ohio"),
    Q("La Floride est une péninsule du :", "Sud-Est", "Nord-Ouest", "Centre", "Nord-Est"),
    Q("Le premier parc national du monde, aux États-Unis, est :", "Yellowstone", "le Grand Canyon", "Yosemite", "Central Park"),
    Q("Le fleuve Mississippi se jette dans :", "le golfe du Mexique", "l'océan Pacifique", "les Grands Lacs", "l'Atlantique Nord"),
])
lot("usa", "Une puissance agricole et énergétique : premier exportateur agricole mondial (maïs, soja, viande), premier producteur de pétrole et de gaz (gaz de schiste), agriculture très mécanisée.", [
    Q("Les États-Unis sont le premier producteur mondial de :", "maïs", "riz", "café", "cacao"),
    Q("Les États-Unis sont devenus le premier producteur de pétrole grâce notamment :", "au pétrole et gaz de schiste", "à l'Antarctique", "à l'Arabie saoudite", "au charbon uniquement"),
    Q("L'agriculture américaine est :", "très mécanisée et productive", "uniquement vivrière", "pratiquée à la main", "très peu productive"),
    Q(VOC("agrobusiness"), "l'ensemble des grandes entreprises de l'agriculture et de l'alimentation", "le jardinage", "la pêche artisanale", "la cueillette"),
    Q("Le Texas est connu pour :", "le pétrole et l'élevage", "les glaciers", "le café", "le riz"),
    Q("La Californie produit beaucoup de :", "fruits, légumes et vin", "charbon", "blé d'hiver uniquement", "café"),
    Q("Le « front pionnier » de l'Ouest au XIXe siècle est appelé :", "la Frontière (la conquête de l'Ouest)", "la Sun Belt", "la Corn Belt", "la Megalopolis"),
    Q("Les États-Unis sont aussi un très grand producteur de :", "soja", "cacao", "thé", "vanille"),
])
lot("usa", "Les défis des États-Unis : inégalités sociales et territoriales, déclin de certaines régions industrielles, concurrence de la Chine, risques naturels (ouragans, séismes, incendies), consommation d'énergie.", [
    Q("Le grand concurrent économique des États-Unis aujourd'hui est :", "la Chine", "la Suisse", "la Belgique", "le Portugal"),
    Q("La Louisiane et la Floride sont souvent frappées par :", "des ouragans", "des avalanches", "des tempêtes de neige uniquement", "des tsunamis du Pacifique"),
    Q("La Californie est menacée par :", "les séismes et les incendies", "les ouragans de l'Atlantique", "la banquise", "les moussons"),
    Q("La faille de San Andreas se trouve en :", "Californie", "Floride", "Alaska", "Texas"),
    Q("L'ouragan Katrina a dévasté La Nouvelle-Orléans en :", "2005", "1995", "2015", "1985"),
    Q("Un Américain consomme en moyenne :", "beaucoup plus d'énergie qu'un habitant moyen de la planète", "moins d'énergie qu'un Indien", "aucune énergie", "la même énergie qu'un Nigérien"),
    Q("Les inégalités se voient aux États-Unis par :", "la présence de sans-abri dans les grandes villes riches", "l'absence de pauvreté", "l'absence de milliardaires", "des salaires tous identiques"),
    Q("Les États-Unis cherchent à rapatrier des usines : on parle de :", "relocalisation", "délocalisation", "décolonisation", "désertification"),
])

# ============================================================ L'AFRIQUE DE L'OUEST
lot("afr", "L'Afrique de l'Ouest : Nigeria (pays le plus peuplé d'Afrique, capitale Abuja, ville principale Lagos), Ghana (Accra), Côte d'Ivoire (Abidjan, capitale Yamoussoukro), Sénégal (Dakar), Sahel.", [
    Q("La capitale du Nigeria est :", "Abuja", "Lagos", "Kano", "Ibadan"),
    Q("La plus grande ville du Nigeria est :", "Lagos", "Abuja", "Accra", "Dakar"),
    Q("La capitale du Sénégal est :", "Dakar", "Bamako", "Abidjan", "Niamey"),
    Q("La capitale du Ghana est :", "Accra", "Lomé", "Lagos", "Ouagadougou"),
    Q("La capitale politique de la Côte d'Ivoire est :", "Yamoussoukro", "Abidjan", "Bouaké", "Accra"),
    Q("La capitale du Mali est :", "Bamako", "Niamey", "Dakar", "Conakry"),
    Q("La capitale du Burkina Faso est :", "Ouagadougou", "Bamako", "Niamey", "Lomé"),
    Q("La capitale du Niger est :", "Niamey", "Abuja", "N'Djamena", "Bamako"),
])
lot("afr", "Les milieux : Sahel (zone semi-aride au sud du Sahara), savanes, forêts du golfe de Guinée ; fleuves Niger et Sénégal ; désertification et projet de Grande Muraille verte.", [
    Q(VOC("Sahel"), "une bande semi-aride au sud du Sahara", "une forêt équatoriale", "une chaîne de montagnes", "une côte rocheuse"),
    Q(VOC("désertification"), "la dégradation des terres en zones sèches, qui deviennent stériles", "la construction dans le désert", "la création d'oasis", "la plantation de forêts"),
    Q("La Grande Muraille verte est un projet de :", "plantation d'arbres à travers le Sahel", "mur militaire", "barrage sur le Nil", "route transsaharienne"),
    Q("Le fleuve Niger traverse notamment :", "le Mali et le Nigeria", "l'Égypte", "le Kenya", "le Maroc"),
    Q("Le golfe de Guinée borde :", "les côtes du Ghana, du Togo, du Bénin et du Nigeria", "le Sahara", "la Méditerranée", "Madagascar"),
    Q("Dans le Sahel, la saison des pluies est :", "courte et irrégulière", "toute l'année", "inexistante", "neigeuse"),
    Q("Une activité traditionnelle du Sahel est :", "l'élevage nomade et la transhumance", "la pêche en haute mer", "la culture du riz en terrasses", "le ski"),
    Q(VOC("transhumance"), "le déplacement saisonnier des troupeaux", "une migration d'oiseaux", "un déménagement", "une fête"),
])
lot("afr", "Une croissance démographique et urbaine très forte : l'Afrique de l'Ouest compte plus de 400 millions d'habitants ; population très jeune ; villes en forte croissance (Lagos, Abidjan, Dakar).", [
    Q("L'Afrique de l'Ouest compte environ :", "plus de 400 millions d'habitants", "40 millions", "4 milliards", "4 millions"),
    Q("Au Niger, l'âge médian de la population est d'environ :", "15 ans", "45 ans", "60 ans", "30 ans"),
    Q("La population de Lagos est estimée à plus de :", "15 millions d'habitants", "1 million", "100 millions", "100 000"),
    Q("Abidjan est la plus grande ville :", "de Côte d'Ivoire", "du Ghana", "du Nigeria", "du Sénégal"),
    Q("La croissance des villes ouest-africaines est due à :", "l'exode rural et l'accroissement naturel", "l'arrivée de retraités européens", "la baisse des naissances", "le froid"),
    Q("Une conséquence de la croissance urbaine rapide est :", "le développement de quartiers précaires", "la baisse des loyers", "la fin des embouteillages", "l'abandon des villes"),
    Q(VOC("corridor urbain"), "une suite de villes reliées le long d'un axe de transport", "un couloir d'immeuble", "une rue piétonne", "un parc linéaire"),
    Q("Le corridor côtier d'Abidjan à Lagos relie notamment :", "Accra, Lomé et Cotonou", "Dakar et Bamako", "Niamey et Agadez", "Le Caire et Tunis"),
])
lot("afr", "Les ressources : pétrole (Nigeria, golfe de Guinée), cacao (Côte d'Ivoire et Ghana, premiers producteurs mondiaux), or (Ghana, Mali), uranium (Niger), bauxite (Guinée).", [
    Q("Le premier producteur mondial de cacao est :", "la Côte d'Ivoire", "le Nigeria", "le Mali", "le Sénégal"),
    Q("Le deuxième producteur mondial de cacao est :", "le Ghana", "la France", "le Maroc", "le Kenya"),
    Q("Le Nigeria est le plus grand producteur d'Afrique de :", "pétrole", "café", "uranium", "bauxite"),
    Q("Le Niger exporte notamment :", "de l'uranium", "du cacao", "du pétrole offshore", "du café"),
    Q("La Guinée possède d'immenses réserves de :", "bauxite (minerai d'aluminium)", "charbon", "uranium", "diamants uniquement"),
    Q("Le Ghana est un grand producteur africain :", "d'or", "d'uranium", "de riz", "de vanille"),
    Q("Les économies ouest-africaines dépendent souvent de :", "l'exportation de matières premières", "l'industrie automobile", "la finance mondiale", "le tourisme de ski"),
    Q("Le prix mondial du cacao fluctue, ce qui rend les planteurs :", "vulnérables", "très riches en permanence", "indifférents", "inutiles"),
])
lot("afr", "Les acteurs et l'intégration régionale : CEDEAO (Communauté économique des États de l'Afrique de l'Ouest), UEMOA et franc CFA, investissements chinois, ports (Lomé, Abidjan, Tema, Dakar).", [
    Q("La CEDEAO est :", "la Communauté économique des États de l'Afrique de l'Ouest", "une entreprise pétrolière", "une équipe de football", "une ONG"),
    Q("Plusieurs pays d'Afrique de l'Ouest utilisent comme monnaie :", "le franc CFA", "l'euro", "le dollar", "le naira pour tous"),
    Q("La monnaie du Nigeria est :", "le naira", "le franc CFA", "le cedi", "le dollar"),
    Q("La monnaie du Ghana est :", "le cedi", "le franc CFA", "le naira", "l'euro"),
    Q("Un investisseur très présent en Afrique de l'Ouest (routes, ports, stades) est :", "la Chine", "l'Islande", "la Suisse uniquement", "le Népal"),
    Q("Le port de Lomé se trouve au :", "Togo", "Bénin", "Ghana", "Sénégal"),
    Q("Le port en eau profonde de Tema se trouve au :", "Ghana", "Nigeria", "Mali", "Niger"),
    Q("Les pays du Sahel sans accès à la mer (Mali, Niger, Burkina) sont dits :", "enclavés", "insulaires", "côtiers", "maritimes"),
])
lot("afr", "Les défis : pauvreté, insécurité au Sahel (groupes armés), sécurité alimentaire, changement climatique, accès à l'électricité, emploi des jeunes ; mais aussi dynamisme culturel et numérique.", [
    Q("Une forte insécurité liée à des groupes armés touche :", "le Sahel (Mali, Burkina Faso, Niger)", "le Sénégal côtier uniquement", "les îles du Cap-Vert", "la Gambie"),
    Q("Un dynamisme culturel ouest-africain est :", "Nollywood (cinéma nigérian)", "les sports d'hiver", "la vodka", "le hockey sur glace"),
    Q("Les musiques populaires ouest-africaines comme l'afrobeat et l'afrobeats viennent surtout :", "du Nigeria et du Ghana", "de Norvège", "du Japon", "d'Argentine"),
    Q("Le paiement par téléphone portable (mobile money) s'est beaucoup développé :", "en Afrique", "en Antarctique", "uniquement en Europe", "nulle part"),
    Q("Un défi majeur pour la jeunesse ouest-africaine est :", "l'emploi", "la retraite", "le manque d'enfants", "le froid"),
    Q("Beaucoup de foyers ruraux du Sahel n'ont pas :", "l'électricité", "de soleil", "de ciel", "de sol"),
    Q("Le lac Tchad a vu sa surface :", "fortement diminuer", "tripler", "geler", "devenir salée comme la mer"),
    Q("Lagos construit Eko Atlantic, une ville nouvelle gagnée sur :", "la mer", "le désert", "la forêt", "la montagne"),
])
lot("afr", "Les liens avec le monde : exportations de matières premières vers l'Europe et l'Asie, migrations vers l'Europe et à l'intérieur de l'Afrique, diaspora, aide au développement.", [
    Q("La plupart des migrants ouest-africains migrent :", "vers d'autres pays d'Afrique", "vers l'Australie", "vers l'Amérique du Sud", "vers l'Antarctique"),
    Q("La Côte d'Ivoire a accueilli beaucoup de travailleurs venus :", "du Burkina Faso et du Mali", "du Japon", "du Canada", "de Norvège"),
    Q("Les exportations ouest-africaines vont surtout vers :", "l'Europe et l'Asie", "l'Antarctique", "l'Océanie", "le Groenland"),
    Q("L'ancienne puissance coloniale de la plupart des pays francophones d'Afrique de l'Ouest est :", "la France", "l'Espagne", "l'Allemagne", "le Portugal"),
    Q("L'ancienne puissance coloniale du Nigeria et du Ghana est :", "le Royaume-Uni", "la France", "la Belgique", "l'Italie"),
    Q("La langue officielle du Sénégal est :", "le français", "l'anglais", "le portugais", "l'arabe"),
    Q("La langue officielle du Nigeria est :", "l'anglais", "le français", "le portugais", "l'espagnol"),
    Q("Le Cap-Vert et la Guinée-Bissau ont pour langue officielle :", "le portugais", "le français", "l'anglais", "l'espagnol"),
])
lot("afr", "Localiser l'Afrique de l'Ouest : à l'ouest du continent, bordée par l'océan Atlantique et le golfe de Guinée, au sud du Sahara ; traversée par le fleuve Niger.", [
    Q("L'Afrique de l'Ouest est bordée à l'ouest et au sud par :", "l'océan Atlantique", "l'océan Indien", "la mer Rouge", "la Méditerranée"),
    Q("Au nord de l'Afrique de l'Ouest s'étend :", "le Sahara", "la forêt amazonienne", "l'Himalaya", "la mer Noire"),
    Q("Le pays le plus à l'ouest du continent africain est :", "le Sénégal", "le Nigeria", "le Niger", "le Ghana"),
    Q("Le fleuve Niger se jette dans :", "le golfe de Guinée", "la Méditerranée", "la mer Rouge", "le lac Tchad"),
    Q("L'équateur passe :", "au sud de l'Afrique de l'Ouest (golfe de Guinée)", "au Sahara", "au Maroc", "en Égypte"),
    Q("Le Nigeria a une frontière avec :", "le Bénin, le Niger, le Tchad et le Cameroun", "le Sénégal", "le Maroc", "l'Égypte"),
    Q("La Gambie est un petit pays enclavé dans :", "le Sénégal", "le Mali", "le Ghana", "le Nigeria"),
    Q("Le climat du sud de l'Afrique de l'Ouest (côte du golfe de Guinée) est :", "tropical humide", "polaire", "méditerranéen", "désertique"),
])


# ============================================================ BUILD
THEMES = {"urb": ("L'urbanisation du monde", "C0392B"), "mig": ("Un monde de migrants", "6A4C93"),
          "tou": ("Le tourisme et ses espaces", "C77F0A"), "mer": ("Mers et océans, un monde maritimisé", "1F6FA8"),
          "usa": ("Les États-Unis dans la mondialisation", "2E7D6B"), "afr": ("L'Afrique de l'Ouest", "8A5A2B")}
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
open(f"{OUT}/geo4.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'géographie', "questions ; fallback:", FALLBACK)
