# Banque Géographie 3ème (programme du cycle 4, BO n°31 du 30 juillet 2020) : 7 sous-thèmes du BO, 48 types x 8 questions.
THEMES = {"urb": ("Les aires urbaines", "C0392B"), "pro": ("Les espaces productifs", "6A4C93"),
          "fai": ("Les espaces de faible densité", "2E7D6B"), "ame": ("Aménager le territoire", "C77F0A"),
          "ult": ("Les territoires ultramarins", "1F6FA8"), "ue": ("L'Union européenne", "34495E"),
          "mon": ("La France et l'Europe dans le monde", "8A5A2B")}
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
VOC = lambda m: f"Que signifie « {m} » ?"

# ============================================================ LES AIRES URBAINES
lot("urb", "Le vocabulaire : l'aire urbaine (aujourd'hui aire d'attraction d'une ville) = un pôle urbain + sa couronne périurbaine, dont une grande partie des actifs travaillent dans le pôle.", [
    Q(VOC("aire urbaine"), "un pôle urbain et sa couronne, dont les actifs travaillent dans le pôle", "le centre-ville seulement", "une zone commerciale", "un parc régional"),
    Q(VOC("pôle urbain"), "une ville-centre et sa banlieue, qui concentrent les emplois", "un quartier pavillonnaire", "un village isolé", "une gare"),
    Q(VOC("couronne périurbaine"), "les communes autour du pôle d'où partent de nombreux actifs pour y travailler", "le centre historique", "la frontière", "les grands ensembles"),
    Q(VOC("périurbanisation"), "l'extension des villes vers les campagnes proches", "la rénovation des centres", "le départ des citadins à l'étranger", "la construction de gratte-ciel"),
    Q(VOC("métropole") + " (en France)", "une grande ville qui concentre population, emplois et fonctions de commandement", "une petite ville rurale", "un département", "une gare"),
    Q(VOC("mobilité pendulaire"), "l'aller-retour quotidien entre domicile et travail", "un déménagement", "un voyage touristique", "une migration internationale"),
    Q(VOC("étalement urbain"), "l'extension de la ville sur les espaces agricoles et naturels", "la construction en hauteur", "la baisse de la population", "le tracé des rues"),
    Q(VOC("banlieue"), "les communes urbanisées qui entourent la ville-centre", "le centre historique", "un village de montagne", "une zone agricole"),
])
lot("urb", "Une France urbaine : plus de 80 % des Français vivent dans une aire urbaine ; l'aire de Paris compte environ 13 millions d'habitants ; viennent ensuite Lyon, Marseille-Aix, Lille, Toulouse, Bordeaux.", [
    Q("Environ quelle part des Français vit dans une aire urbaine ?", "plus de 80 %", "environ 20 %", "environ 50 %", "100 %"),
    Q("L'aire urbaine de Paris compte environ :", "13 millions d'habitants", "2 millions", "30 millions", "500 000"),
    Q("La deuxième aire urbaine de France est celle de :", "Lyon", "Toulouse", "Nantes", "Rennes"),
    Q("La ville de Marseille est située sur :", "la mer Méditerranée", "l'océan Atlantique", "la Manche", "le lac Léman"),
    Q("Toulouse est traversée par :", "la Garonne", "le Rhône", "la Loire", "la Seine"),
    Q("Lyon est située au confluent :", "du Rhône et de la Saône", "de la Seine et de la Marne", "de la Loire et du Cher", "de la Garonne et du Tarn"),
    Q("La plus grande ville du nord de la France, proche de la Belgique, est :", "Lille", "Rouen", "Amiens", "Reims"),
    Q("En France, la population urbaine augmente surtout dans :", "les couronnes périurbaines", "les villages de montagne", "les centres anciens uniquement", "les îles"),
])
lot("urb", "Paris, ville mondiale : institutions nationales, sièges d'entreprises (quartier d'affaires de La Défense), aéroport Roissy-Charles-de-Gaulle, musées, organisations internationales (UNESCO, OCDE), Grand Paris Express.", [
    Q("Le principal quartier d'affaires de l'agglomération parisienne est :", "La Défense", "Montmartre", "Le Marais", "Belleville"),
    Q("Le premier aéroport de France est :", "Roissy-Charles-de-Gaulle", "Orly", "Nice-Côte d'Azur", "Lyon-Saint-Exupéry"),
    Q("Paris accueille le siège de :", "l'UNESCO", "l'ONU", "l'OTAN", "la Banque centrale européenne"),
    Q("Le Grand Paris Express est :", "un nouveau réseau de métro automatique autour de Paris", "une autoroute", "un TGV vers Londres", "un aéroport"),
    Q("Paris a accueilli les Jeux olympiques d'été en :", "2024", "2016", "2000", "2012"),
    Q("La région qui produit à elle seule près du tiers de la richesse française est :", "l'Île-de-France", "la Bretagne", "la Corse", "la Normandie"),
    Q("La gare européenne la plus fréquentée, à Paris, est :", "la gare du Nord", "la gare de Bercy", "la gare d'Austerlitz", "la gare de Lyon-Perrache"),
    Q("Le RER est :", "un réseau de trains qui relie Paris et sa banlieue", "un aéroport", "une autoroute", "un quartier"),
])
lot("urb", "Les métropoles régionales et leurs spécialités : Toulouse (aéronautique, Airbus), Lyon (santé, chimie), Bordeaux (vin, LGV depuis 2017), Lille (carrefour européen), Marseille (port), Strasbourg (Parlement européen), Nice (tourisme).", [
    Q("La métropole de l'aéronautique, siège d'Airbus, est :", "Toulouse", "Lille", "Rennes", "Dijon"),
    Q("La ville française qui accueille le Parlement européen est :", "Strasbourg", "Lyon", "Paris", "Lille"),
    Q("Le premier port de France est :", "Marseille-Fos", "Brest", "La Rochelle", "Calais"),
    Q("Lille est un carrefour européen relié à Londres et Bruxelles par :", "l'Eurostar et le TGV", "le Concorde", "le canal du Midi", "le Transsibérien"),
    Q("Bordeaux est mondialement connue pour :", "son vin", "son charbon", "ses stations de ski", "ses gratte-ciel"),
    Q("La métropole de la Côte d'Azur, très touristique, est :", "Nice", "Grenoble", "Clermont-Ferrand", "Limoges"),
    Q("Grenoble est connue pour :", "la recherche et les hautes technologies au pied des Alpes", "son port de pêche", "ses vignobles de Champagne", "ses plages"),
    Q("La métropole de l'Ouest, à l'embouchure de la Loire, est :", "Nantes", "Brest", "Caen", "Le Mans"),
])
lot("urb", "Vivre dans le périurbain : maisons individuelles et lotissements, longs trajets en voiture, zones commerciales en entrée de ville, développement du covoiturage, des TER et des RER.", [
    Q("Dans les couronnes périurbaines, on trouve surtout :", "des lotissements de maisons individuelles", "des gratte-ciel", "des bidonvilles", "des usines sidérurgiques"),
    Q("Le principal moyen de transport des périurbains est :", "la voiture", "le métro", "le bateau", "le vélo uniquement"),
    Q("En entrée de ville, on trouve souvent :", "de grandes zones commerciales", "des fermes", "des châteaux", "des plages"),
    Q(VOC("covoiturage"), "le partage d'une voiture entre plusieurs personnes pour un même trajet", "la location d'une voiture", "le transport en car", "le transport de marchandises"),
    Q(VOC("rurbain"), "un citadin installé à la campagne qui travaille en ville", "un agriculteur", "un touriste", "un habitant du centre-ville"),
    Q("Une conséquence de la périurbanisation est :", "la consommation de terres agricoles", "la baisse des trajets", "la disparition des voitures", "la hausse de la densité en centre-ville"),
    Q("Le TER est :", "un train régional", "un métro", "un tramway parisien", "un avion"),
    Q("L'objectif « zéro artificialisation nette » vise à :", "limiter la consommation d'espaces naturels et agricoles", "construire plus de routes", "agrandir les villes", "supprimer les parcs"),
])
lot("urb", "Les transformations des villes : rénovation des grands ensembles (ANRU), quartiers prioritaires, gentrification des centres, écoquartiers, tramways, vélos en libre-service, zones à faibles émissions.", [
    Q(VOC("grand ensemble"), "un groupe de grands immeubles de logements construits dans les années 1950-1970", "un orchestre", "un centre commercial", "un stade"),
    Q(VOC("gentrification"), "l'installation de populations aisées dans un quartier populaire", "la construction de logements sociaux", "l'exode rural", "la rénovation des routes"),
    Q(VOC("écoquartier"), "un quartier conçu pour limiter son impact sur l'environnement", "un quartier d'écoles", "un quartier sans habitants", "un quartier d'affaires"),
    Q("Les Vélib' sont :", "des vélos en libre-service à Paris", "des bus", "des trottinettes de police", "des taxis"),
    Q("Le retour du tramway dans les villes françaises date surtout :", "des années 1980-2000", "de 1900", "de 1950", "de 2020 uniquement"),
    Q("Une zone à faibles émissions (ZFE) sert à :", "limiter la circulation des véhicules les plus polluants", "interdire les piétons", "construire des autoroutes", "supprimer les bus"),
    Q("L'ANRU est l'agence chargée de :", "la rénovation des quartiers en difficulté", "la construction des autoroutes", "les parcs nationaux", "les aéroports"),
    Q(VOC("mixité sociale"), "la cohabitation de populations aux revenus différents dans un même quartier", "le mélange des cultures culinaires", "un mélange de couleurs", "une classe mixte"),
])
lot("urb", "Le Grand Nouméa (Nouméa, Dumbéa, Le Mont-Dore, Païta) rassemble environ deux tiers des habitants de la Nouvelle-Calédonie ; le pôle VKP (Voh-Koné-Pouembout) se développe dans le Nord.", [
    Q("Le Grand Nouméa rassemble environ quelle part de la population calédonienne ?", "deux tiers", "un dixième", "la moitié", "un quart"),
    Q("Quelle commune ne fait pas partie du Grand Nouméa ?", "Koné", "Dumbéa", "Païta", "Le Mont-Dore"),
    Q("Le pôle urbain qui se développe dans la province Nord s'appelle :", "VKP (Voh-Koné-Pouembout)", "le Grand Sud", "la Côte oubliée", "Thio-Canala"),
    Q("Le Médipôle, grand hôpital de Nouvelle-Calédonie, se trouve à :", "Dumbéa", "Koné", "Lifou", "Bourail"),
    Q("La Nouvelle-Calédonie compte environ :", "270 000 habitants", "27 000 habitants", "2,7 millions d'habitants", "1 million d'habitants"),
    Q("Une difficulté du Grand Nouméa est :", "les embouteillages et le manque de logements abordables", "le manque d'habitants", "l'absence de route", "le froid"),
    Q("Les « squats » du Grand Nouméa sont :", "des quartiers d'habitat informel", "des quartiers d'affaires", "des parcs", "des lotissements de luxe"),
    Q("Le Néobus relie :", "Nouméa à Dumbéa", "Koné à Voh", "Nouméa à Lifou", "Païta à Bourail"),
])

# ============================================================ LES ESPACES PRODUCTIFS
lot("pro", "Les trois secteurs d'activité : primaire (agriculture, pêche, mines), secondaire (industrie, construction), tertiaire (services : commerce, transport, santé, tourisme). En France, plus des trois quarts des emplois sont dans le tertiaire.", [
    Q("En France, le secteur qui emploie le plus de personnes est :", "le tertiaire", "le primaire", "le secondaire", "la pêche"),
    Q("L'agriculture appartient au secteur :", "primaire", "secondaire", "tertiaire", "quaternaire"),
    Q("Une usine automobile appartient au secteur :", "secondaire", "primaire", "tertiaire", "public"),
    Q("Un hôpital appartient au secteur :", "tertiaire", "primaire", "secondaire", "agricole"),
    Q("Une mine de nickel appartient au secteur :", "primaire", "tertiaire", "quaternaire", "numérique"),
    Q("Environ quelle part des emplois français est dans le tertiaire ?", "plus des trois quarts", "un quart", "la moitié", "un dixième"),
    Q("Les agriculteurs représentent environ quelle part des actifs en France ?", "moins de 3 %", "environ 20 %", "environ 50 %", "environ 10 %"),
    Q(VOC("espace productif"), "un espace aménagé pour produire des richesses", "un espace protégé sans activité", "un parc d'attractions uniquement", "un désert"),
])
lot("pro", "Les espaces agricoles : la France est la première puissance agricole de l'UE ; Beauce et Bassin parisien (céréales), Bretagne (élevage hors-sol), vignobles (Bordelais, Champagne, Bourgogne) ; PAC, AOP, agriculture biologique.", [
    Q("La France est la première puissance agricole :", "de l'Union européenne", "du monde", "d'Afrique", "d'Asie"),
    Q("La Beauce est une grande région de culture :", "des céréales", "du riz", "de la vigne", "du café"),
    Q("La Bretagne est connue pour :", "l'élevage intensif (porcs, volailles)", "la culture du riz", "les vignobles de Champagne", "le coton"),
    Q(VOC("élevage hors-sol"), "un élevage d'animaux en bâtiments, nourris d'aliments achetés", "un élevage en plein air", "un élevage en montagne", "un élevage de poissons"),
    Q("La PAC est :", "la politique agricole commune de l'UE", "un parti politique", "un engrais", "une machine agricole"),
    Q("Une AOP (appellation d'origine protégée) garantit :", "l'origine et le savoir-faire d'un produit", "un prix bas", "un produit importé", "un produit industriel"),
    Q("Le Champagne est produit :", "dans le nord-est de la France, autour de Reims", "en Bretagne", "en Corse", "en Provence"),
    Q(VOC("agriculture biologique"), "une agriculture sans pesticides ni engrais chimiques de synthèse", "une agriculture en laboratoire", "une agriculture intensive", "une agriculture sous serre uniquement"),
])
lot("pro", "Les espaces industriels : aéronautique (Toulouse), automobile, chimie, pharmacie, luxe ; énergie nucléaire (environ 56 réacteurs, plus de 60 % de l'électricité) ; désindustrialisation et reconversion (Nord, Lorraine).", [
    Q(VOC("désindustrialisation"), "le recul de l'emploi industriel", "la construction d'usines", "la croissance de l'agriculture", "la hausse des exportations industrielles"),
    Q("Les anciennes régions industrielles touchées par la fermeture des mines et de la sidérurgie sont :", "le Nord et la Lorraine", "la Corse et la Bretagne", "l'Auvergne et le Limousin", "la Provence et la Côte d'Azur"),
    Q("La principale source d'électricité en France est :", "le nucléaire", "le charbon", "le pétrole", "le vent"),
    Q("La France compte environ :", "56 réacteurs nucléaires", "5 réacteurs", "500 réacteurs", "aucun réacteur"),
    Q("Un grand groupe français du luxe est :", "LVMH", "Airbus", "Michelin", "Renault"),
    Q("Le constructeur aéronautique européen dont les chaînes d'assemblage sont à Toulouse est :", "Airbus", "Boeing", "Dassault Systèmes", "Stellantis"),
    Q(VOC("reconversion"), "le changement d'activité d'un territoire après la fermeture de ses industries", "la conversion religieuse", "le recyclage", "le passage au tertiaire d'une seule personne"),
    Q("Michelin, fabricant de pneus, a son siège à :", "Clermont-Ferrand", "Toulouse", "Lille", "Brest"),
])
lot("pro", "Innovation et mondialisation : technopôles (Sophia-Antipolis, Paris-Saclay), pôles de compétitivité, zones industrialo-portuaires (Le Havre, Fos-sur-Mer), firmes transnationales, délocalisations et relocalisations.", [
    Q(VOC("technopôle"), "un espace qui associe recherche, universités et entreprises de haute technologie", "une centrale électrique", "une mine", "un parc d'attractions"),
    Q("Le premier technopôle français, près de Nice, est :", "Sophia-Antipolis", "La Défense", "Fos-sur-Mer", "Rungis"),
    Q("Le plateau de Saclay, au sud de Paris, est un grand pôle :", "scientifique et universitaire", "agricole", "touristique", "minier"),
    Q(VOC("zone industrialo-portuaire (ZIP)"), "une zone industrielle installée dans un port", "un port de plaisance", "un aéroport", "une plage"),
    Q("Une grande ZIP française se trouve à :", "Fos-sur-Mer", "Chamonix", "Lourdes", "Vichy"),
    Q(VOC("délocalisation"), "le transfert d'une activité vers un pays où les coûts sont plus bas", "le déménagement d'une famille", "la création d'une entreprise", "l'ouverture d'un magasin"),
    Q(VOC("firme transnationale"), "une grande entreprise implantée dans plusieurs pays", "une petite entreprise familiale", "une association", "un service public"),
    Q("Le port du Havre est situé à l'embouchure de :", "la Seine", "la Loire", "la Garonne", "le Rhône"),
])
lot("pro", "Les espaces des services et de la logistique : quartiers d'affaires, centres commerciaux, plateformes logistiques et entrepôts près des autoroutes, marché d'intérêt national de Rungis, tourisme (France, première destination mondiale).", [
    Q("La France est la première destination touristique :", "du monde", "d'Afrique", "d'Asie", "d'Amérique"),
    Q(VOC("plateforme logistique"), "un grand entrepôt où l'on stocke et redistribue des marchandises", "un quai de gare", "un plongeoir", "un port de pêche"),
    Q("Les entrepôts logistiques s'installent surtout :", "près des autoroutes et des grandes villes", "en haute montagne", "dans les centres historiques", "sur les plages"),
    Q("Rungis, près de Paris, est :", "le plus grand marché de produits frais du monde", "un aéroport", "un parc d'attractions", "une centrale nucléaire"),
    Q("Le commerce en ligne a fait se multiplier :", "les entrepôts et les livraisons", "les fermes", "les mines", "les ports de pêche"),
    Q(VOC("télétravail"), "le travail à domicile grâce au numérique", "le travail à la télévision", "le travail de nuit", "le travail à l'étranger"),
    Q("Les stations de sports d'hiver sont des espaces productifs liés :", "au tourisme", "à l'industrie lourde", "à l'agriculture", "à la pêche"),
    Q("Le parc d'attractions le plus visité de France est :", "Disneyland Paris", "le Puy du Fou", "le Futuroscope", "le parc Astérix"),
])
lot("pro", "Le vocabulaire des espaces productifs : filière, valeur ajoutée, pôle de compétitivité, bassin d'emploi, friche industrielle, industrie de pointe, PME, agroalimentaire.", [
    Q(VOC("valeur ajoutée"), "la richesse créée par une entreprise", "le prix d'achat", "une taxe", "un salaire"),
    Q(VOC("filière"), "l'ensemble des étapes de la production d'un bien, de la matière première au produit fini", "une petite fille", "un métier agricole", "un cours d'eau"),
    Q(VOC("pôle de compétitivité"), "un regroupement d'entreprises et de laboratoires sur un même thème pour innover", "une compétition sportive", "un concours scolaire", "un marché de gros"),
    Q(VOC("friche industrielle"), "un ancien site industriel abandonné", "une usine neuve", "une forêt", "un champ cultivé"),
    Q(VOC("industrie de pointe"), "une industrie qui utilise les technologies les plus avancées", "une industrie de clous", "une industrie ancienne", "l'artisanat"),
    Q(VOC("agroalimentaire"), "la transformation des produits agricoles en aliments", "la vente de tracteurs", "la pêche", "la culture du blé"),
    Q("Une PME est :", "une petite ou moyenne entreprise", "une grande firme transnationale", "un service public", "une banque centrale"),
    Q(VOC("bassin d'emploi"), "l'espace où la plupart des habitants vivent et travaillent", "une piscine municipale", "un port", "un lac"),
])
lot("pro", "Les espaces productifs de Nouvelle-Calédonie : le nickel (grandes réserves mondiales, plus de 90 % des exportations), usines de la SLN à Doniambo (Nouméa), de KNS à Koniambo (Nord) et du Sud ; élevage, pêche, aquaculture de crevettes, tourisme.", [
    Q("La principale ressource exportée par la Nouvelle-Calédonie est :", "le nickel", "le pétrole", "le café", "le bois"),
    Q("L'usine de nickel de la SLN, à Nouméa, se trouve à :", "Doniambo", "Koniambo", "Prony", "Thio"),
    Q("L'usine du Koniambo se trouve dans :", "la province Nord", "la province Sud", "les îles Loyauté", "l'île des Pins"),
    Q("Le nickel représente environ quelle part des exportations calédoniennes ?", "plus de 90 %", "environ 10 %", "environ 30 %", "environ 50 %"),
    Q("Le nickel est surtout utilisé pour fabriquer :", "de l'acier inoxydable et des batteries", "du verre", "du papier", "du plastique"),
    Q("Une production aquacole réputée de Nouvelle-Calédonie est :", "la crevette d'élevage", "le saumon", "la truite", "le homard breton"),
    Q("La grande foire agricole de la Brousse a lieu chaque année à :", "Bourail", "Nouméa", "Lifou", "Thio"),
    Q("La production de nickel dépend beaucoup :", "des cours mondiaux du métal", "de la météo locale", "du tourisme", "de la pêche"),
])

# ============================================================ LES ESPACES DE FAIBLE DENSITÉ
lot("fai", "Des espaces peu peuplés : moins de 30 habitants par km² environ (moyenne française : environ 120 hab./km²), surtout dans la « diagonale des faibles densités » de la Meuse aux Landes et dans les montagnes.", [
    Q(VOC("densité de population"), "le nombre d'habitants par km²", "le nombre de maisons", "la taille d'une ville", "le nombre de naissances"),
    Q("La densité moyenne de la France métropolitaine est d'environ :", "120 habitants par km²", "12 habitants par km²", "1 200 habitants par km²", "500 habitants par km²"),
    Q("La « diagonale des faibles densités » va environ :", "de la Meuse aux Landes", "de Lille à Marseille", "de Brest à Strasbourg", "de Paris à Nice"),
    Q("Un espace de faible densité compte environ :", "moins de 30 habitants par km²", "plus de 1 000 habitants par km²", "plus de 300 habitants par km²", "exactement 120 habitants par km²"),
    Q("Le département le moins peuplé de France métropolitaine est :", "la Lozère", "le Nord", "Paris", "les Bouches-du-Rhône"),
    Q("Les espaces de faible densité couvrent :", "une grande partie du territoire français", "une petite partie seulement", "uniquement les îles", "uniquement les littoraux"),
    Q("Un espace de faible densité peut être :", "rural, montagnard ou forestier", "uniquement urbain", "uniquement industriel", "uniquement littoral"),
    Q("La Guyane, en grande partie couverte de forêt, a une densité :", "très faible", "très forte", "égale à celle de Paris", "nulle"),
])
lot("fai", "Les atouts : tourisme vert et sports d'hiver, résidences secondaires, cadre de vie, arrivée de néo-ruraux, produits de qualité, énergies renouvelables (éolien, solaire, bois), télétravail.", [
    Q(VOC("néo-rural"), "un citadin venu s'installer à la campagne", "un agriculteur de père en fils", "un touriste d'un jour", "un habitant des banlieues"),
    Q(VOC("résidence secondaire"), "un logement utilisé pour les vacances ou les week-ends", "une maison de retraite", "un logement étudiant", "une école"),
    Q(VOC("tourisme vert"), "un tourisme à la campagne, au contact de la nature", "un tourisme de plage", "un tourisme urbain", "un tourisme d'affaires"),
    Q("Les espaces de faible densité accueillent souvent :", "des éoliennes et des parcs solaires", "des gratte-ciel", "des aéroports internationaux", "des métros"),
    Q("Un atout des campagnes pour les nouveaux habitants est :", "un cadre de vie calme et des logements moins chers", "les embouteillages", "le bruit", "la pollution"),
    Q("Le télétravail permet à certains actifs :", "de vivre à la campagne loin de leur entreprise", "de travailler à la mine", "de ne plus jamais travailler", "de vivre sans internet"),
    Q("On parle de « renaissance rurale » pour désigner :", "le retour d'habitants dans certaines campagnes", "la naissance d'un village", "la fin de l'agriculture", "la construction de villes nouvelles"),
    Q("Le gîte rural est :", "un hébergement touristique à la campagne", "une ferme industrielle", "un hôtel de luxe en ville", "une auberge de jeunesse urbaine"),
])
lot("fai", "Les difficultés : vieillissement, fermeture de services (écoles, commerces, bureaux de poste), déserts médicaux, enclavement, zones blanches (sans réseau mobile ni internet), dépendance à la voiture.", [
    Q(VOC("désert médical"), "un territoire où il manque des médecins", "un désert de sable", "un hôpital vide", "une pharmacie fermée le dimanche"),
    Q(VOC("enclavement"), "l'isolement d'un territoire, mal relié aux réseaux de transport", "un enclos pour animaux", "une frontière", "un parc national"),
    Q(VOC("zone blanche"), "un territoire sans couverture de téléphonie mobile ou d'internet", "une zone enneigée", "une zone sans voiture", "une zone sans pollution"),
    Q("Dans beaucoup de villages, la population est :", "plus âgée que la moyenne", "plus jeune que la moyenne", "uniquement étudiante", "en très forte croissance"),
    Q("Dans les espaces ruraux isolés, on se déplace surtout :", "en voiture", "en métro", "en tramway", "en RER"),
    Q(VOC("exode rural"), "le départ des habitants des campagnes vers les villes", "l'arrivée de citadins à la campagne", "les vacances à la campagne", "le déménagement d'une ferme"),
    Q("Les maisons France Services ont été créées pour :", "regrouper les services publics près des habitants", "vendre des produits locaux", "loger des touristes", "remplacer les écoles"),
    Q("Une difficulté pour les jeunes en milieu rural est :", "l'éloignement des lycées et des universités", "le trop grand nombre d'universités", "l'absence de nature", "le manque de place"),
])
lot("fai", "Les parcs nationaux (11) : Vanoise (le premier, 1963), Port-Cros, Pyrénées, Cévennes, Écrins, Mercantour, Guadeloupe, La Réunion, Amazonien de Guyane, Calanques (2012), Forêts (2019) ; et les parcs naturels régionaux.", [
    Q("Le premier parc national français, créé en 1963, est celui de :", "la Vanoise", "des Calanques", "des Cévennes", "des Pyrénées"),
    Q("Combien la France compte-t-elle de parcs nationaux ?", "11", "3", "50", "100"),
    Q("Le parc national des Calanques se situe près de :", "Marseille", "Lyon", "Bordeaux", "Lille"),
    Q("Le plus grand parc national français est :", "le parc amazonien de Guyane", "le parc de la Vanoise", "le parc des Calanques", "le parc de Port-Cros"),
    Q("Le parc national de Port-Cros protège surtout :", "une île et ses fonds marins en Méditerranée", "un glacier", "une forêt amazonienne", "un volcan"),
    Q("Le parc national le plus récent (2019) est celui :", "de Forêts (Champagne-Bourgogne)", "de la Vanoise", "des Écrins", "de Guadeloupe"),
    Q("Le rôle d'un parc national est de :", "protéger la nature tout en permettant sa découverte", "développer l'industrie", "construire des stations de ski", "accueillir des usines"),
    Q("Un parc naturel régional cherche à :", "concilier protection de la nature et développement local", "interdire toute activité", "créer une ville nouvelle", "exploiter des mines"),
])
lot("fai", "La montagne : Alpes (mont Blanc, environ 4 800 m), Pyrénées, Massif central (chaîne des Puys, Unesco 2018), Jura, Vosges ; stations de ski (souvent intégrées), loi Montagne (1985), menace du réchauffement sur l'enneigement.", [
    Q("Le plus haut sommet des Alpes et de France est :", "le mont Blanc", "le Puy de Dôme", "le Vignemale", "le Canigou"),
    Q("Le mont Blanc culmine à environ :", "4 800 m", "2 000 m", "8 800 m", "3 000 m"),
    Q("La chaîne des Puys, classée à l'Unesco, est un ensemble de :", "volcans du Massif central", "glaciers des Alpes", "falaises de Normandie", "dunes des Landes"),
    Q(VOC("station intégrée"), "une station de ski construite d'un seul coup en altitude pour le ski", "un village ancien", "une gare", "un refuge"),
    Q("La loi Montagne (1985) vise à :", "protéger et développer les territoires de montagne", "interdire le ski", "construire des autoroutes", "vider les montagnes"),
    Q("Le réchauffement climatique menace surtout :", "les stations de ski de basse et moyenne altitude", "les plages", "les grandes villes", "les ports"),
    Q("Les Pyrénées forment une frontière naturelle avec :", "l'Espagne", "l'Italie", "la Suisse", "l'Allemagne"),
    Q("Le massif du Jura est situé à la frontière avec :", "la Suisse", "l'Espagne", "la Belgique", "le Luxembourg"),
])
lot("fai", "Le vocabulaire : espace rural, densité, désertification, déprise agricole, enclavement, attractivité, service de proximité, revitalisation.", [
    Q(VOC("déprise agricole"), "l'abandon des terres agricoles", "l'agrandissement des fermes", "la prise d'une ferme", "la récolte"),
    Q(VOC("attractivité"), "la capacité d'un territoire à attirer habitants, entreprises et touristes", "le magnétisme", "la beauté d'une personne", "la gravité"),
    Q(VOC("service de proximité"), "un service accessible près de chez soi (commerce, école, poste)", "un service lointain", "un service militaire", "un service à l'étranger"),
    Q(VOC("revitalisation"), "les actions pour redonner vie à un territoire", "l'abandon d'un territoire", "la construction d'une prison", "la vaccination"),
    Q(VOC("espace rural"), "un espace de campagne, où dominent les champs, forêts et villages", "le centre d'une métropole", "une zone portuaire", "une banlieue"),
    Q(VOC("désertification") + " (démographique)", "le départ de la population d'un territoire", "l'avancée du désert", "l'arrivée de touristes", "la construction de villes"),
    Q(VOC("bourg"), "un gros village qui offre des commerces et services aux villages voisins", "une forteresse", "une métropole", "une ferme isolée"),
    Q(VOC("circuit court"), "une vente avec au plus un intermédiaire entre producteur et consommateur", "un circuit automobile", "une ligne électrique", "un voyage rapide"),
])
lot("fai", "La Brousse et les îles en Nouvelle-Calédonie : faibles densités hors du Grand Nouméa, tribus et terres coutumières, élevage bovin et stockmen, côte Est et côte Ouest, îles Loyauté (Lifou, Maré, Ouvéa, Tiga), île des Pins, Bélep.", [
    Q("En Nouvelle-Calédonie, on appelle « la Brousse » :", "l'intérieur et les côtes hors du Grand Nouméa", "le centre de Nouméa", "les îles Loyauté uniquement", "le lagon"),
    Q("La plus grande des îles Loyauté est :", "Lifou", "Maré", "Ouvéa", "Tiga"),
    Q("Les terres coutumières sont :", "des terres régies par la coutume kanak", "des terres de l'armée", "des parcs nationaux", "des terrains de golf"),
    Q("Un stockman est :", "un éleveur de bétail à cheval", "un pêcheur", "un mineur", "un commerçant"),
    Q("La côte Ouest de la Grande Terre est surtout :", "plus sèche, avec des plaines d'élevage", "couverte de forêt très humide", "inhabitée", "volcanique"),
    Q("La côte Est de la Grande Terre est surtout :", "plus humide et montagneuse", "désertique", "plate et sèche", "urbanisée"),
    Q("Les îles Loyauté forment :", "une des trois provinces de la Nouvelle-Calédonie", "une commune de Nouméa", "un département français", "un pays indépendant"),
    Q("Les liaisons aériennes intérieures sont assurées par :", "Air Calédonie", "Air Austral", "Air Tahiti", "Air Vanuatu"),
])

# ============================================================ AMÉNAGER LE TERRITOIRE
lot("ame", "Le vocabulaire : aménager, c'est organiser le territoire pour répondre aux besoins des habitants et réduire les inégalités ; acteurs publics (État, collectivités, UE) et privés ; désenclavement, cohésion, politique de la ville.", [
    Q(VOC("aménagement du territoire"), "les actions pour organiser le territoire et réduire les inégalités", "la décoration d'une maison", "le tracé des frontières", "la culture des champs"),
    Q(VOC("inégalités territoriales"), "des différences de richesse et d'équipements entre territoires", "des différences d'altitude", "des différences de climat", "des différences de taille"),
    Q(VOC("désenclaver"), "mieux relier un territoire isolé aux réseaux", "fermer une frontière", "construire une prison", "isoler un village"),
    Q(VOC("acteur") + " (de l'aménagement)", "une personne ou une institution qui agit sur le territoire", "un comédien", "un spectateur", "un touriste"),
    Q(VOC("collectivité territoriale"), "une commune, un département ou une région administrés par des élus", "une association sportive", "une entreprise privée", "un pays voisin"),
    Q(VOC("cohésion territoriale"), "la réduction des écarts entre territoires", "la fusion de deux pays", "la colle", "le tourisme"),
    Q(VOC("politique de la ville"), "les actions de l'État en faveur des quartiers en difficulté", "les élections municipales", "la police municipale", "la construction de mairies"),
    Q(VOC("équipement") + " (en aménagement)", "une infrastructure ou un service (route, hôpital, école)", "un vêtement de sport", "un outil de jardin", "un meuble"),
])
lot("ame", "Les acteurs : l'État (préfets, ANCT), 18 régions dont 13 en métropole depuis 2016, 101 départements, environ 35 000 communes, intercommunalités ; décentralisation (lois Defferre, 1982) ; l'Union européenne (FEDER).", [
    Q("Depuis 2016, la France métropolitaine compte :", "13 régions", "22 régions", "5 régions", "101 régions"),
    Q("La France compte :", "101 départements", "13 départements", "50 départements", "500 départements"),
    Q("La France compte environ :", "35 000 communes", "3 500 communes", "350 communes", "350 000 communes"),
    Q("La décentralisation commence avec les lois Defferre de :", "1982", "1958", "2016", "1789"),
    Q(VOC("décentralisation"), "le transfert de pouvoirs de l'État vers les collectivités territoriales", "le déménagement de Paris", "l'exode rural", "la centralisation"),
    Q("Le représentant de l'État dans un département est :", "le préfet", "le maire", "le président de région", "le député"),
    Q(VOC("intercommunalité"), "un regroupement de communes pour gérer ensemble des services", "une commune isolée", "un échange scolaire", "un jumelage"),
    Q("Le FEDER est un fonds :", "européen de développement régional", "agricole français", "de pension", "sportif"),
])
lot("ame", "Les transports : réseau en étoile centré sur Paris, TGV (première ligne Paris-Lyon en 1981), autoroutes, désenclavement du Massif central (A75, viaduc de Millau, 2004), projets (Lyon-Turin, Grand Paris Express).", [
    Q("Le réseau français de transport est organisé :", "en étoile autour de Paris", "en cercle autour de Lyon", "en ligne droite de Brest à Nice", "sans centre"),
    Q("La première ligne de TGV (1981) relie Paris à :", "Lyon", "Marseille", "Lille", "Bordeaux"),
    Q("Le viaduc de Millau, inauguré en 2004, se trouve sur l'autoroute :", "A75", "A1", "A7", "A13"),
    Q("Le viaduc de Millau a permis de désenclaver :", "le Massif central", "la Bretagne", "l'Alsace", "la Corse"),
    Q("Le tunnel sous la Manche relie la France :", "au Royaume-Uni", "à l'Espagne", "à l'Irlande", "à la Belgique"),
    Q("La ligne ferroviaire Lyon-Turin doit traverser :", "les Alpes", "les Pyrénées", "le Jura", "les Vosges"),
    Q(VOC("LGV"), "une ligne à grande vitesse", "une ligne de bus", "une ligne électrique", "une limite de vitesse"),
    Q("Pour éviter Paris, certains TGV utilisent :", "l'interconnexion en Île-de-France", "le RER A", "la Seine", "les autoroutes"),
])
lot("ame", "Réduire les inégalités d'accès : très haut débit (fibre), lutte contre les zones blanches, maisons France Services, maisons de santé, programmes « Action cœur de ville » et « Petites villes de demain ».", [
    Q("Le plan France Très Haut Débit vise à :", "apporter la fibre optique sur tout le territoire", "construire des autoroutes", "fermer les gares", "créer des stations de ski"),
    Q("Le programme « Action cœur de ville » aide :", "les villes moyennes à redynamiser leur centre", "les métropoles à construire des tours", "les campagnes à créer des usines", "les ports"),
    Q("Le programme « Petites villes de demain » aide :", "les petites villes qui jouent un rôle de centralité", "les grandes métropoles", "les villes étrangères", "les stations de ski"),
    Q("Une maison de santé pluriprofessionnelle sert à :", "regrouper plusieurs soignants pour lutter contre les déserts médicaux", "loger des personnes âgées", "former des médecins", "vendre des médicaments"),
    Q(VOC("fibre optique"), "un câble très fin qui transporte internet à très haut débit", "un tissu", "un aliment", "une lentille"),
    Q("Les maisons France Services regroupent :", "des services publics (impôts, emploi, retraite…)", "des magasins", "des restaurants", "des écoles"),
    Q("La couverture mobile des territoires est améliorée grâce à :", "l'installation d'antennes-relais", "la construction de ponts", "l'achat de vélos", "la plantation d'arbres"),
    Q("L'Agence nationale de la cohésion des territoires (ANCT) a été créée en :", "2020", "1950", "1789", "2000"),
])
lot("ame", "Des inégalités à toutes les échelles : l'Île-de-France (près d'un tiers du PIB) et les métropoles concentrent la richesse ; contrastes entre littoraux et intérieur, entre quartiers aisés et quartiers prioritaires (Seine-Saint-Denis).", [
    Q("La région la plus riche de France est :", "l'Île-de-France", "la Corse", "les Hauts-de-France", "le Centre-Val de Loire"),
    Q("Le département métropolitain où le taux de pauvreté est le plus élevé est :", "la Seine-Saint-Denis", "les Hauts-de-Seine", "Paris", "les Yvelines"),
    Q("À l'échelle locale, les inégalités apparaissent souvent entre :", "quartiers aisés et quartiers prioritaires", "le jour et la nuit", "l'été et l'hiver", "le nord et le sud d'une maison"),
    Q(VOC("quartier prioritaire de la politique de la ville (QPV)"), "un quartier urbain aux revenus très faibles qui reçoit des aides spécifiques", "un quartier historique", "un quartier d'affaires", "un quartier touristique"),
    Q("Les territoires les plus dynamiques sont souvent :", "les métropoles et les littoraux du sud et de l'ouest", "les campagnes isolées du centre", "les anciennes régions minières", "les hautes montagnes"),
    Q("Les départements d'outre-mer ont des revenus moyens :", "plus faibles que ceux de la métropole", "plus élevés que ceux de Paris", "identiques à ceux de la métropole", "les plus élevés d'Europe"),
    Q("À l'échelle nationale, on oppose souvent :", "les métropoles dynamiques et certains espaces ruraux ou anciennement industriels en difficulté", "l'est et l'ouest uniquement", "les îles et les montagnes", "les villes du nord et les villes du sud seulement"),
    Q("Le PIB par habitant sert à mesurer :", "la richesse moyenne produite par habitant", "le nombre d'habitants", "la superficie", "l'altitude moyenne"),
])
lot("ame", "Aménager, c'est aussi débattre : enquête publique, débat public, concertation ; conflits d'aménagement (Notre-Dame-des-Landes, abandonné en 2018 ; bassines de Sainte-Soline ; autoroute A69 ; éoliennes), ZAD.", [
    Q("Le projet d'aéroport abandonné en 2018 après de longues contestations est celui de :", "Notre-Dame-des-Landes", "Roissy", "Orly", "Nice"),
    Q(VOC("ZAD") + " (pour les opposants)", "une « zone à défendre » occupée contre un projet", "une zone d'activités", "une zone de danger", "une zone aéroportuaire"),
    Q(VOC("enquête publique"), "une consultation des habitants avant un projet d'aménagement", "une enquête de police", "un sondage d'opinion télévisé", "un recensement"),
    Q("Les « bassines » de Sainte-Soline sont contestées car elles :", "stockent de l'eau pour l'irrigation au détriment d'autres usages", "produisent de l'électricité nucléaire", "servent de piscines publiques", "polluent l'air"),
    Q("L'autoroute A69, contestée, doit relier Toulouse à :", "Castres", "Bordeaux", "Montpellier", "Lyon"),
    Q(VOC("concertation"), "la discussion entre les acteurs d'un projet avant la décision", "un concert", "une décision imposée", "une manifestation"),
    Q("Les projets d'éoliennes sont parfois contestés à cause :", "de leur impact sur les paysages", "de leur pollution de l'eau", "de leurs déchets nucléaires", "de leur odeur"),
    Q("En France, la Commission nationale du débat public (CNDP) organise :", "des débats publics sur les grands projets", "les élections", "les examens", "les procès"),
])
lot("ame", "Aménager face aux risques et pour un territoire durable : loi Littoral (1986), Conservatoire du littoral (1975), recul du trait de côte (immeuble du Signal à Soulac), plans de prévention des risques, transition énergétique.", [
    Q("La loi Littoral, qui limite les constructions sur les côtes, date de :", "1986", "1946", "2016", "1906"),
    Q("Le Conservatoire du littoral sert à :", "acheter et protéger des espaces naturels côtiers", "construire des ports", "organiser des courses de voile", "vendre des plages"),
    Q("L'immeuble du Signal, à Soulac-sur-Mer, est devenu le symbole :", "de l'érosion du trait de côte", "du tourisme de masse", "de l'architecture moderne", "des inondations de Paris"),
    Q(VOC("trait de côte"), "la limite entre la terre et la mer", "une ligne de pêche", "un dessin", "une route côtière"),
    Q("Un plan de prévention des risques (PPR) peut :", "interdire de construire dans une zone inondable", "construire des maisons dans les rivières", "supprimer les pompiers", "créer une plage"),
    Q(VOC("transition énergétique"), "le passage des énergies fossiles vers des énergies moins polluantes", "le changement de fournisseur d'électricité", "une panne d'électricité", "le passage de l'été à l'hiver"),
    Q("Sur les littoraux, les aménagements comme les digues servent à :", "protéger contre la mer", "attirer les poissons", "produire du sel", "accueillir les avions"),
    Q("Le littoral méditerranéen a été aménagé pour le tourisme dans les années 1960 avec :", "la mission Racine (Languedoc-Roussillon)", "la construction du Grand Paris", "le canal du Midi", "le tunnel sous la Manche"),
])

# ============================================================ LES TERRITOIRES ULTRAMARINS
lot("ult", "Les territoires ultramarins : 5 départements et régions d'outre-mer (Guadeloupe, Martinique, Guyane, La Réunion, Mayotte), des collectivités d'outre-mer (Polynésie française, Wallis-et-Futuna, Saint-Pierre-et-Miquelon, Saint-Martin, Saint-Barthélemy), la Nouvelle-Calédonie (statut particulier), les TAAF.", [
    Q("Combien y a-t-il de départements et régions d'outre-mer (DROM) ?", "5", "2", "10", "13"),
    Q("Quel territoire n'est pas un DROM ?", "la Polynésie française", "La Réunion", "la Guyane", "Mayotte"),
    Q("Le DROM le plus récent (2011) est :", "Mayotte", "la Martinique", "la Guadeloupe", "La Réunion"),
    Q("La Nouvelle-Calédonie est :", "une collectivité à statut particulier", "un département d'outre-mer", "un pays étranger", "une région métropolitaine"),
    Q("Les TAAF sont :", "les Terres australes et antarctiques françaises", "les transports aériens de France", "une taxe", "une armée"),
    Q("Wallis-et-Futuna est :", "une collectivité d'outre-mer", "un département d'outre-mer", "une région métropolitaine", "une île de Méditerranée"),
    Q("Les outre-mer comptent environ :", "2,7 millions d'habitants", "270 000 habitants", "27 millions d'habitants", "100 000 habitants"),
    Q("L'archipel français au large du Canada est :", "Saint-Pierre-et-Miquelon", "Saint-Barthélemy", "Wallis-et-Futuna", "Mayotte"),
])
lot("ult", "Localiser : Atlantique (Antilles, Guyane, Saint-Pierre-et-Miquelon), océan Indien (La Réunion, Mayotte, TAAF), Pacifique (Nouvelle-Calédonie, Polynésie, Wallis-et-Futuna, Clipperton) ; la Guyane est le seul territoire continental.", [
    Q("Le seul territoire ultramarin situé sur un continent est :", "la Guyane", "la Martinique", "La Réunion", "la Polynésie"),
    Q("La Réunion se trouve dans l'océan :", "Indien", "Pacifique", "Atlantique", "Arctique"),
    Q("La Martinique et la Guadeloupe se trouvent dans :", "la mer des Caraïbes (Antilles)", "l'océan Indien", "le Pacifique Sud", "la Méditerranée"),
    Q("Mayotte fait partie de l'archipel :", "des Comores", "des Mascareignes", "des Antilles", "des Marquises"),
    Q("La Guyane a une frontière avec le Suriname et :", "le Brésil", "le Venezuela", "la Colombie", "le Pérou"),
    Q("L'île de Clipperton se trouve dans :", "le Pacifique Nord-Est, au large du Mexique", "l'océan Indien", "l'Atlantique Nord", "la mer Rouge"),
    Q("Le volcan actif de La Réunion est :", "le piton de la Fournaise", "la montagne Pelée", "la Soufrière", "le mont Panié"),
    Q("La montagne Pelée, dont l'éruption détruit Saint-Pierre en 1902, est en :", "Martinique", "Guadeloupe", "Réunion", "Polynésie"),
])
lot("ult", "Des atouts maritimes : grâce à ses outre-mer, la France possède la deuxième ZEE du monde (environ 10 millions de km²), dont près de la moitié en Polynésie ; une biodiversité exceptionnelle (lagons et récifs, dont le lagon calédonien classé à l'Unesco en 2008).", [
    Q("Grâce à ses outre-mer, la France possède :", "la deuxième ZEE du monde", "la plus petite ZEE d'Europe", "aucune ZEE", "la dixième ZEE du monde"),
    Q("La ZEE française couvre environ :", "10 millions de km²", "100 000 km²", "1 million de km²", "100 millions de km²"),
    Q("Le territoire qui apporte la plus grande ZEE à la France est :", "la Polynésie française", "Mayotte", "la Martinique", "Saint-Barthélemy"),
    Q("Le lagon de Nouvelle-Calédonie est inscrit à l'Unesco depuis :", "2008", "1988", "1998", "2018"),
    Q("La plus grande partie de la biodiversité française se trouve :", "dans les outre-mer", "en Île-de-France", "dans les Alpes", "en Bretagne"),
    Q("La Nouvelle-Calédonie possède l'une des plus grandes :", "barrières de corail du monde", "forêts de sapins d'Europe", "chaînes de volcans actifs", "banquises"),
    Q("Les « Pitons, cirques et remparts » classés à l'Unesco se trouvent à :", "La Réunion", "Tahiti", "la Martinique", "Mayotte"),
    Q("Le parc naturel de la mer de Corail entoure :", "la Nouvelle-Calédonie", "la Martinique", "la Guyane", "Saint-Pierre-et-Miquelon"),
])
lot("ult", "Des atouts stratégiques : centre spatial guyanais de Kourou (fusées Ariane), bases militaires (Forces armées de Nouvelle-Calédonie, de Polynésie, de la zone sud de l'océan Indien), présence dans tous les océans, ressources (nickel, pêche dans les TAAF).", [
    Q("Les fusées européennes Ariane décollent de :", "Kourou, en Guyane", "Nouméa", "Saint-Denis de La Réunion", "Papeete"),
    Q("La Guyane est un bon site de lancement car elle est proche :", "de l'équateur", "du pôle Sud", "de l'Europe", "du tropique du Cancer"),
    Q("Grâce à ses outre-mer, la France est présente :", "dans tous les océans", "uniquement dans l'Atlantique", "uniquement en Méditerranée", "dans aucun océan"),
    Q("Les îles Kerguelen font partie :", "des TAAF", "de la Polynésie", "des Antilles", "de la Nouvelle-Calédonie"),
    Q("Dans les eaux des TAAF, on pêche notamment :", "la légine", "le saumon", "la sardine", "la morue"),
    Q("La présence militaire française en Nouvelle-Calédonie s'appelle :", "les FANC (Forces armées de Nouvelle-Calédonie)", "la Légion de Kourou", "Frontex", "l'OTAN Pacifique"),
    Q("L'atoll de Mururoa, en Polynésie, a servi :", "aux essais nucléaires français (1966-1996)", "de base spatiale", "de port de commerce", "de bagne"),
    Q("La Nouvelle-Calédonie possède d'importantes réserves de :", "nickel", "pétrole", "uranium", "diamant"),
])
lot("ult", "Des contraintes : éloignement et insularité, vie chère (dont l'octroi de mer), chômage élevé, dépendance aux importations et aux transferts de la métropole, risques naturels (cyclones, volcans, séismes), fortes inégalités (Mayotte, Guyane).", [
    Q(VOC("insularité"), "le fait d'être une île, avec ses contraintes d'isolement", "la beauté d'une île", "une maladie", "un climat"),
    Q("Dans les outre-mer, les prix sont souvent :", "plus élevés qu'en métropole", "plus bas qu'en métropole", "identiques à ceux de Paris", "gratuits"),
    Q("L'octroi de mer est :", "une taxe sur les produits qui entrent dans les DROM", "une marée", "un permis de pêche", "une prime"),
    Q("Le chômage dans les DROM est en général :", "plus élevé qu'en métropole", "plus bas qu'en métropole", "inexistant", "identique partout"),
    Q("Le cyclone Chido a ravagé Mayotte en :", "décembre 2024", "janvier 2000", "mars 2011", "août 1990"),
    Q("Le DROM le plus pauvre de France est :", "Mayotte", "La Réunion", "la Martinique", "la Guadeloupe"),
    Q("En Guyane, l'orpaillage illégal provoque :", "la pollution des rivières au mercure", "la création de parcs", "la hausse du tourisme", "la baisse de la déforestation"),
    Q("Une grande partie des produits consommés dans les outre-mer est :", "importée", "produite sur place", "gratuite", "fabriquée à Kourou"),
])
lot("ult", "La Nouvelle-Calédonie : accords de Matignon-Oudinot (1988) et de Nouméa (1998), trois provinces (Sud, Nord, Îles Loyauté), Congrès, gouvernement collégial, Sénat coutumier, huit aires coutumières, franc pacifique (XPF), trois référendums (2018, 2020, 2021).", [
    Q("Les accords de Matignon-Oudinot ont été signés en :", "1988", "1998", "1958", "2018"),
    Q("L'accord de Nouméa a été signé en :", "1998", "1988", "2008", "1946"),
    Q("La Nouvelle-Calédonie compte :", "3 provinces", "5 provinces", "2 provinces", "13 provinces"),
    Q("L'assemblée qui vote les lois du pays en Nouvelle-Calédonie est :", "le Congrès", "l'Assemblée nationale", "le Sénat coutumier", "le conseil municipal"),
    Q("Le Sénat coutumier représente :", "les huit aires coutumières kanak", "les communes", "les entreprises", "les partis politiques"),
    Q("La monnaie utilisée en Nouvelle-Calédonie est :", "le franc pacifique (XPF)", "l'euro", "le dollar australien", "le franc suisse"),
    Q("Combien de référendums sur l'accession à la pleine souveraineté ont eu lieu entre 2018 et 2021 ?", "3", "1", "2", "5"),
    Q("Le représentant de l'État en Nouvelle-Calédonie est :", "le haut-commissaire de la République", "le préfet de région", "le gouverneur général", "l'ambassadeur"),
])
lot("ult", "Des sociétés et cultures plurielles : langues kanak (28), créoles (Antilles, Guyane, Réunion), tahitien, wallisien, shimaoré ; patrimoines reconnus (maloya de La Réunion, gwoka de Guadeloupe) ; Aimé Césaire (Martinique).", [
    Q("Combien de langues kanak sont parlées en Nouvelle-Calédonie ?", "28", "2", "100", "5"),
    Q("Le maloya, musique inscrite à l'Unesco, vient de :", "La Réunion", "Tahiti", "Martinique", "Guyane"),
    Q("Le gwoka, musique et danse inscrites à l'Unesco, vient de :", "Guadeloupe", "Mayotte", "Nouvelle-Calédonie", "Saint-Pierre-et-Miquelon"),
    Q("Le poète Aimé Césaire, penseur de la négritude, est originaire de :", "Martinique", "Guyane", "La Réunion", "Mayotte"),
    Q("La langue la plus parlée à Mayotte après le français est :", "le shimaoré", "le créole réunionnais", "le tahitien", "le drehu"),
    Q("Le drehu est une langue parlée à :", "Lifou", "Tahiti", "Fort-de-France", "Cayenne"),
    Q("En Guyane vivent notamment des peuples amérindiens et :", "des Bushinengés (Noirs marrons)", "des Inuits", "des Maoris", "des Kanak"),
    Q("Le Centre culturel Tjibaou, à Nouméa, est consacré à :", "la culture kanak", "la conquête spatiale", "l'histoire du nickel uniquement", "l'art européen"),
])

# ============================================================ L'UNION EUROPÉENNE
lot("ue", "L'UE en chiffres : 27 États membres (depuis le Brexit en 2020), environ 450 millions d'habitants ; l'euro, monnaie unique d'une vingtaine de pays, en circulation depuis 2002 ; espace Schengen.", [
    Q("Combien l'Union européenne compte-t-elle d'États membres ?", "27", "12", "15", "50"),
    Q("L'Union européenne compte environ :", "450 millions d'habitants", "45 millions", "4,5 milliards", "1 milliard"),
    Q("Le pays qui a quitté l'UE en 2020 est :", "le Royaume-Uni", "la Suisse", "la Norvège", "la Grèce"),
    Q("Les pièces et billets en euros sont en circulation depuis :", "2002", "1992", "1957", "2012"),
    Q("L'euro est la monnaie :", "d'une vingtaine de pays de l'UE", "de tous les pays d'Europe", "de la France seulement", "du Royaume-Uni"),
    Q("L'espace Schengen permet :", "de circuler sans contrôle aux frontières intérieures", "d'utiliser l'euro partout", "de voter dans tous les pays", "de travailler sans contrat"),
    Q("Un pays européen qui ne fait pas partie de l'UE est :", "la Suisse", "la Belgique", "l'Italie", "la Pologne"),
    Q("Le plus peuplé des pays de l'UE est :", "l'Allemagne", "la France", "l'Italie", "l'Espagne"),
])
lot("ue", "La construction européenne : CECA (1951), traité de Rome (1957, six pays fondateurs dont la France), élargissements (notamment 2004, dix pays), traité de Maastricht (1992, citoyenneté européenne), traité de Lisbonne (2007).", [
    Q("Le traité de Rome, qui crée la CEE, est signé en :", "1957", "1945", "1992", "2004"),
    Q("Combien de pays fondent la CEE en 1957 ?", "6", "12", "27", "2"),
    Q("Lequel de ces pays est l'un des six fondateurs ?", "la France", "le Royaume-Uni", "l'Espagne", "la Pologne"),
    Q("Le traité de Maastricht (1992) crée notamment :", "la citoyenneté européenne", "la CECA", "l'OTAN", "l'ONU"),
    Q("En 2004, l'UE s'élargit à :", "dix nouveaux pays, surtout d'Europe centrale et orientale", "un seul pays", "la Turquie", "la Russie"),
    Q("La CECA (1951) mettait en commun :", "le charbon et l'acier", "le blé et le vin", "le pétrole et le gaz", "les armées"),
    Q("Le dernier pays entré dans l'UE (2013) est :", "la Croatie", "la Roumanie", "la Suède", "Chypre"),
    Q("Le traité qui organise aujourd'hui le fonctionnement de l'UE est :", "le traité de Lisbonne (2007)", "le traité de Versailles", "le traité de Westphalie", "le traité de Tordesillas"),
])
lot("ue", "Les institutions et symboles : Parlement européen (Strasbourg, élu au suffrage universel depuis 1979), Commission européenne (Bruxelles), Conseil européen, Cour de justice (Luxembourg), BCE (Francfort) ; drapeau à 12 étoiles, « Ode à la joie », devise « Unie dans la diversité », 9 mai.", [
    Q("Le Parlement européen siège à :", "Strasbourg", "Paris", "Rome", "Berlin"),
    Q("La Commission européenne siège à :", "Bruxelles", "Strasbourg", "Luxembourg", "Francfort"),
    Q("La Banque centrale européenne siège à :", "Francfort", "Paris", "Bruxelles", "Madrid"),
    Q("Les députés européens sont élus au suffrage universel direct depuis :", "1979", "1957", "1992", "2004"),
    Q("Combien d'étoiles figurent sur le drapeau européen ?", "12", "27", "6", "15"),
    Q("L'hymne européen est :", "l'« Ode à la joie » de Beethoven", "« La Marseillaise »", "« God Save the King »", "« Le Beau Danube bleu »"),
    Q("La devise de l'Union européenne est :", "« Unie dans la diversité »", "« Liberté, égalité, fraternité »", "« L'union fait la force »", "« Plus ultra »"),
    Q("La journée de l'Europe est fêtée le :", "9 mai", "14 juillet", "1er janvier", "11 novembre"),
])
lot("ue", "Un territoire contrasté : la dorsale européenne (de Londres à Milan) et les métropoles concentrent richesses et activités ; périphéries plus pauvres à l'est et au sud ; régions ultrapériphériques (Guadeloupe, Martinique, Guyane, La Réunion, Mayotte, Saint-Martin, Canaries, Açores, Madère) ; la Nouvelle-Calédonie est un PTOM.", [
    Q("L'espace le plus riche et le plus peuplé d'Europe, de Londres à Milan, s'appelle :", "la dorsale européenne (ou mégalopole européenne)", "la Sun Belt", "la diagonale du vide", "la Northern Range"),
    Q("Les régions les plus pauvres de l'UE se trouvent surtout :", "à l'est et au sud", "au centre de la dorsale", "à Paris et à Londres", "en Scandinavie"),
    Q("Une région ultrapériphérique (RUP) est :", "un territoire de l'UE éloigné du continent européen", "une région frontalière", "une région de montagne", "un pays candidat"),
    Q("Laquelle de ces régions est une RUP ?", "La Réunion", "la Bretagne", "la Corse", "l'Alsace"),
    Q("La Nouvelle-Calédonie, par rapport à l'UE, est :", "un pays et territoire d'outre-mer (PTOM) associé", "une région ultrapériphérique", "un État membre", "un pays sans lien avec l'UE"),
    Q("Les Canaries sont une RUP :", "espagnole", "portugaise", "française", "grecque"),
    Q("Les Açores et Madère sont des RUP :", "portugaises", "espagnoles", "françaises", "italiennes"),
    Q("La capitale de la Pologne est :", "Varsovie", "Prague", "Budapest", "Bucarest"),
])
lot("ue", "Les politiques européennes : PAC (1962), politique de cohésion (FEDER), marché unique (1993), Erasmus (1987), programmes Galileo (satellites) et Copernicus, Pacte vert (neutralité carbone en 2050).", [
    Q("La politique agricole commune (PAC) existe depuis :", "1962", "2002", "1992", "1945"),
    Q("Le programme Erasmus permet :", "aux étudiants et apprentis d'étudier dans un autre pays européen", "de voyager gratuitement en train", "d'obtenir un passeport", "de voter à l'étranger"),
    Q("Le marché unique européen permet la libre circulation :", "des personnes, des marchandises, des services et des capitaux", "des armes uniquement", "des animaux sauvages uniquement", "des impôts"),
    Q("Galileo est :", "le système européen de navigation par satellite", "une fusée", "un avion", "un sous-marin"),
    Q("La politique de cohésion vise à :", "réduire les écarts de richesse entre régions", "construire des frontières", "fixer le prix de l'essence", "choisir les capitales"),
    Q("Le Pacte vert pour l'Europe vise :", "la neutralité carbone en 2050", "la construction de centrales à charbon", "la fin de l'agriculture", "la fermeture des frontières"),
    Q("Le marché unique européen est achevé en :", "1993", "1957", "2020", "1975"),
    Q("Une coopération industrielle européenne célèbre dans l'aéronautique est :", "Airbus", "Boeing", "Toyota", "Samsung"),
])
lot("ue", "La France dans l'UE : pays fondateur, frontalier de 8 pays en métropole ; coopérations transfrontalières (Eurométropole Lille-Courtrai-Tournai, Eurodistrict Strasbourg-Ortenau, travailleurs frontaliers vers le Luxembourg et Genève), tunnel sous la Manche (1994).", [
    Q("Avec combien de pays la France métropolitaine a-t-elle une frontière terrestre ?", "8", "3", "12", "5"),
    Q("Beaucoup de travailleurs frontaliers de Lorraine vont travailler au :", "Luxembourg", "Portugal", "Danemark", "Royaume-Uni"),
    Q("L'Eurométropole Lille-Courtrai-Tournai relie la France et :", "la Belgique", "l'Allemagne", "la Suisse", "l'Espagne"),
    Q("L'Eurodistrict Strasbourg-Ortenau relie la France et :", "l'Allemagne", "l'Italie", "la Belgique", "le Luxembourg"),
    Q(VOC("travailleur frontalier"), "une personne qui vit dans un pays et travaille dans le pays voisin", "un douanier", "un soldat", "un touriste"),
    Q("Le tunnel sous la Manche a été inauguré en :", "1994", "1974", "2004", "1984"),
    Q("La ville suisse qui attire de nombreux frontaliers français de Haute-Savoie et de l'Ain est :", "Genève", "Zurich", "Berne", "Lugano"),
    Q("Le pays frontalier de la France par les Pyrénées est :", "l'Espagne", "l'Italie", "la Suisse", "l'Allemagne"),
])
lot("ue", "Être citoyen européen (traité de Maastricht) : droit de vote et d'éligibilité aux élections municipales et européennes dans son pays de résidence, liberté de circuler et de s'installer, carte européenne d'assurance maladie, fin des frais d'itinérance (2017).", [
    Q("Un citoyen européen vivant en France peut voter en France aux élections :", "municipales et européennes", "présidentielles", "législatives", "à toutes les élections"),
    Q("La citoyenneté européenne a été créée par le traité de :", "Maastricht", "Rome", "Lisbonne", "Versailles"),
    Q("La carte européenne d'assurance maladie permet :", "d'être soigné lors d'un séjour dans un autre pays de l'UE", "de voyager gratuitement", "de voter", "de conduire"),
    Q("Depuis 2017, dans l'UE, on peut téléphoner depuis un autre pays membre :", "sans frais d'itinérance supplémentaires", "uniquement le dimanche", "avec un forfait spécial obligatoire", "jamais"),
    Q("Les élections européennes ont lieu tous les :", "5 ans", "2 ans", "7 ans", "10 ans"),
    Q("Un citoyen européen peut s'installer pour travailler :", "dans n'importe quel pays de l'UE", "seulement dans son pays", "seulement en France", "seulement avec un visa"),
    Q("Les dernières élections européennes ont eu lieu en :", "2024", "2022", "2020", "2026"),
    Q("La citoyenneté européenne :", "s'ajoute à la citoyenneté nationale", "remplace la citoyenneté nationale", "est réservée aux députés", "n'existe pas"),
])

# ============================================================ LA FRANCE ET L'EUROPE DANS LE MONDE
lot("mon", "La puissance française : membre permanent du Conseil de sécurité de l'ONU (avec droit de veto), membre du G7, l'une des dix premières économies mondiales, puissance nucléaire, troisième réseau diplomatique.", [
    Q("Combien y a-t-il de membres permanents au Conseil de sécurité de l'ONU ?", "5", "15", "27", "193"),
    Q("La France est membre permanent du Conseil de sécurité, avec :", "le droit de veto", "aucun pouvoir", "un rôle d'observateur", "le droit d'exclure un pays"),
    Q("Le G7 réunit :", "sept grandes puissances économiques", "les sept pays de l'UE les plus pauvres", "sept pays africains", "sept pays du Pacifique"),
    Q("La France possède :", "l'arme nucléaire", "aucune armée", "la plus grande armée du monde", "uniquement une marine"),
    Q("Parmi les économies mondiales, la France se situe :", "parmi les dix premières", "au dernier rang", "au premier rang", "au cinquantième rang"),
    Q("La France a l'un des plus grands réseaux :", "d'ambassades dans le monde", "de pipelines d'Afrique", "de mines d'or", "d'autoroutes d'Asie"),
    Q("Les autres membres permanents du Conseil de sécurité sont les États-Unis, le Royaume-Uni, la Chine et :", "la Russie", "l'Allemagne", "le Japon", "l'Inde"),
    Q("La France est membre fondateur :", "de l'ONU (1945)", "du Mercosur", "de l'ASEAN", "de l'Union africaine"),
])
lot("mon", "L'influence culturelle (*soft power*) : la langue française (environ 320 millions de locuteurs, Organisation internationale de la Francophonie), musées, gastronomie (Unesco 2010), luxe, cinéma (festival de Cannes), sport (Jeux de Paris 2024), Alliances françaises, TV5Monde, RFI.", [
    Q("La langue française compte environ :", "320 millions de locuteurs", "32 millions", "3 milliards", "3 millions"),
    Q("L'organisation qui réunit les pays ayant le français en partage est :", "l'Organisation internationale de la Francophonie", "l'OTAN", "l'OMC", "l'Union européenne"),
    Q("Le « repas gastronomique des Français » est inscrit à l'Unesco depuis :", "2010", "1990", "2020", "1960"),
    Q("Le grand festival international de cinéma français a lieu à :", "Cannes", "Lyon", "Lille", "Brest"),
    Q("Les Alliances françaises servent à :", "enseigner le français et diffuser la culture française à l'étranger", "vendre des armes", "organiser les élections", "construire des ambassades"),
    Q("La chaîne de télévision francophone internationale est :", "TV5Monde", "CNN", "BBC World", "Al Jazeera"),
    Q(VOC("soft power"), "l'influence par la culture et l'attractivité", "la puissance militaire", "un logiciel", "une boisson"),
    Q("Le continent qui compte le plus de francophones est :", "l'Afrique", "l'Europe", "l'Amérique", "l'Asie"),
])
lot("mon", "L'UE, puissance mondiale : un marché d'environ 450 millions de consommateurs, l'une des premières puissances commerciales, premier donateur d'aide au développement, l'euro deuxième monnaie mondiale ; mais une défense qui repose largement sur l'OTAN.", [
    Q("L'Union européenne est l'une des premières puissances :", "commerciales du monde", "militaires du monde, devant les États-Unis", "démographiques du monde", "pétrolières du monde"),
    Q("L'UE et ses États membres sont le premier donateur mondial :", "d'aide au développement", "d'armes", "de pétrole", "de charbon"),
    Q("L'euro est :", "la deuxième monnaie la plus utilisée dans le monde", "la première monnaie mondiale", "une monnaie peu utilisée", "la monnaie de la Chine"),
    Q("La défense de la plupart des pays de l'UE repose largement sur :", "l'OTAN", "l'ONU", "le G7", "la Francophonie"),
    Q("L'Agence spatiale européenne (ESA) développe notamment :", "les lanceurs Ariane", "les avions Boeing", "les navettes américaines", "les fusées SpaceX"),
    Q("Une limite de la puissance européenne est :", "le manque d'unité diplomatique et militaire", "sa trop faible population", "l'absence de commerce", "l'absence de monnaie"),
    Q("La France a réintégré le commandement intégré de l'OTAN en :", "2009", "1966", "1949", "1995"),
    Q("L'OTAN a été créée en :", "1949", "1957", "1991", "2001"),
])
lot("mon", "La France présente dans le monde : bases militaires (Djibouti, Émirats arabes unis, outre-mer), opérations extérieures, deuxième ZEE, présence dans l'Indo-Pacifique grâce à la Nouvelle-Calédonie, la Polynésie, La Réunion et Mayotte.", [
    Q("La France possède une base militaire en Afrique de l'Est à :", "Djibouti", "Nairobi", "Addis-Abeba", "Mogadiscio"),
    Q("La France a une base militaire au Moyen-Orient à :", "Abou Dhabi (Émirats arabes unis)", "Téhéran", "Bagdad", "Damas"),
    Q("L'espace qui va de l'Afrique de l'Est au Pacifique et où la France est présente s'appelle :", "l'Indo-Pacifique", "l'Euro-Atlantique", "la Méditerranée", "l'Arctique"),
    Q("Les territoires français de l'Indo-Pacifique sont notamment :", "La Réunion, Mayotte, la Nouvelle-Calédonie et la Polynésie", "la Martinique et la Guadeloupe", "Saint-Pierre-et-Miquelon", "la Corse"),
    Q(VOC("OPEX"), "une opération militaire extérieure", "une option d'examen", "une entreprise pétrolière", "un traité"),
    Q("La présence française dans tous les océans est due :", "à ses territoires ultramarins", "à son port de Paris", "à ses montagnes", "à ses fleuves"),
    Q("Le porte-avions français s'appelle :", "le *Charles-de-Gaulle*", "le *Clemenceau II*", "le *Napoléon*", "le *Jean-Jaurès*"),
    Q("La France a la deuxième ZEE du monde après :", "les États-Unis", "la Chine", "le Brésil", "le Japon"),
])
lot("mon", "L'Europe dans les flux mondiaux : grands ports de la Northern Range (Rotterdam, Anvers, Hambourg, Le Havre), grands aéroports (Londres-Heathrow, Paris-CDG, Francfort, Amsterdam), première destination touristique, région d'immigration.", [
    Q("Le premier port d'Europe est :", "Rotterdam", "Marseille", "Barcelone", "Gênes"),
    Q("La façade portuaire du Havre à Hambourg s'appelle :", "la Northern Range", "la dorsale européenne", "la Sun Belt", "la Riviera"),
    Q("Les ports de la Northern Range sont situés sur :", "la Manche et la mer du Nord", "la Méditerranée", "la mer Noire", "la mer Baltique uniquement"),
    Q("Le port d'Anvers se trouve en :", "Belgique", "Pays-Bas", "Allemagne", "France"),
    Q("L'aéroport de Francfort se trouve en :", "Allemagne", "Suisse", "Autriche", "Belgique"),
    Q("L'Europe est la première région du monde pour :", "le tourisme international", "la production de pétrole", "la population", "la superficie"),
    Q("L'Europe est aussi une grande région :", "d'immigration", "d'émigration uniquement vers l'Afrique", "fermée aux échanges", "sans aéroports"),
    Q("Le port de Hambourg se trouve en :", "Allemagne", "Danemark", "Pologne", "Pays-Bas"),
])
lot("mon", "La France et l'Europe dans le Pacifique : la Communauté du Pacifique (CPS, siège à Nouméa depuis 1949), le Forum des îles du Pacifique (Nouvelle-Calédonie membre de plein droit depuis 2016), l'accord FRANZ (France, Australie, Nouvelle-Zélande) pour l'aide en cas de catastrophe.", [
    Q("La Communauté du Pacifique (CPS) a son siège à :", "Nouméa", "Suva", "Papeete", "Canberra"),
    Q("La Nouvelle-Calédonie est membre de plein droit du Forum des îles du Pacifique depuis :", "2016", "1946", "1988", "2024"),
    Q("L'accord FRANZ réunit la France, l'Australie et :", "la Nouvelle-Zélande", "le Japon", "les Fidji", "le Vanuatu"),
    Q("L'accord FRANZ sert à :", "coordonner l'aide après les catastrophes naturelles dans le Pacifique", "vendre du nickel", "organiser des matchs de rugby", "fixer les frontières maritimes"),
    Q("Le principal partenaire commercial régional de la Nouvelle-Calédonie est :", "l'Australie", "le Chili", "le Japon uniquement", "l'Indonésie uniquement"),
    Q("Le Vanuatu, voisin de la Nouvelle-Calédonie, était autrefois un condominium :", "franco-britannique", "franco-espagnol", "anglo-américain", "germano-japonais"),
    Q("Les Jeux du Pacifique réunissent :", "les sportifs des pays et territoires du Pacifique", "les pays d'Europe", "les pays d'Asie", "les pays d'Amérique du Sud"),
    Q("L'Université de la Nouvelle-Calédonie se trouve à :", "Nouméa", "Koné", "Lifou", "Bourail"),
])
