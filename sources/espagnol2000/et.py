import os as _o
SK = "".join(open(R + "/sources/" + p).read() for p in ["espagnolT/itemsT.py", "espagnolTBO/items.py"] if _o.path.exists(R + "/sources/" + p))
vocab("pri", "Espace privé et espace público : el hogar, la intimidad, la vida pública, la calle, la plaza ; el ámbito privado.", """
el hogar = le foyer
el ámbito privado = la sphère privée
el ámbito público = la sphère publique
la vida privada = la vie privée
la vida pública = la vie publique
el espacio público = l'espace public
la vía pública = la voie publique
el vecindario solidario = le voisinage solidaire
la comunidad de vecinos = la copropriété
el portero = le gardien d'immeuble
el balcón = le balcon
la azotea = le toit-terrasse
el paseo = la promenade
la terraza de un bar = la terrasse d'un café
la okupación = le squat
el desahucio = l'expulsion (d'un logement)
el sin techo = le sans-abri
la videovigilancia = la vidéosurveillance
el derecho a la intimidad = le droit à la vie privée
el reparto de las tareas = la répartition des tâches
el trabajo doméstico = le travail domestique
la conciliación = la conciliation (vie familiale et professionnelle)
el machismo = le machisme
la violencia doméstica = les violences conjugales
el confinamiento domiciliario = le confinement à domicile
""", SK)
fiche("pri", "Espaces publics emblématiques du monde hispanique.", ["Où se trouve {n} ?", "Qu'est-ce que {n} ?", "Quel fait est associé à {n} ?"], """
la Puerta del Sol | à Madrid | une place centrale | le kilomètre zéro des routes espagnoles et les douze raisins du 31 décembre
la Plaza Mayor de Madrid | à Madrid | une grande place à arcades | construite au XVIIe siècle
la place de Mai | à Buenos Aires | la place devant la Casa Rosada | les rondes des Mères de la place de Mai
le Zócalo | à Mexico | la place de la Constitution | l'une des plus grandes places du monde
les Ramblas | à Barcelone | une promenade piétonne | elles relient la place de Catalogne au port
la Plaza de España | à Séville | une place monumentale semi-circulaire | construite pour l'Exposition ibéro-américaine de 1929
le Malecón | à La Havane | un boulevard du front de mer | lieu de rencontre des Havanais
la Plaza de Armas | à Cuzco | la place centrale | l'ancienne place inca Huacaypata
le parc du Retiro | à Madrid | un grand parc urbain | inscrit au patrimoine mondial avec le Paseo del Prado (2021)
""")
vocab("ter", "Territoire et mémoire : el territorio, la frontera, la memoria colectiva, el lugar de memoria ; reivindicar una tierra.", """
el territorio = le territoire
la memoria colectiva = la mémoire collective
el lugar de memoria = le lieu de mémoire
la conmemoración = la commémoration
conmemorar = commémorer
la placa conmemorativa = la plaque commémorative
el mausoleo = le mausolée
el desaparecido político = le disparu politique
la dictadura militar = la dictature militaire
la junta militar = la junte militaire
el golpe de Estado = le coup d'État
la tortura = la torture
el centro clandestino de detención = le centre de détention clandestin
la verdad = la vérité
la justicia transicional = la justice transitionnelle
la comisión de la verdad = la commission de vérité
el perdón = le pardon
la impunidad = l'impunité
el nieto recuperado = le petit-enfant retrouvé
la reivindicación territorial = la revendication territoriale
las Malvinas = les Malouines
el conflicto armado = le conflit armé
el acuerdo de paz = l'accord de paix
el éxodo rural = l'exode rural
la despoblación = le dépeuplement
""", SK)
fiche("ter", "Territoire et mémoire : repères latino-américains.", ["Quand a eu lieu {n} ?", "Dans quel pays a eu lieu {n} ?", "Quel fait caractérise {n} ?"], """
le coup d'État de Pinochet | 11 septembre 1973 | le Chili | le palais de La Moneda bombardé et la mort d'Allende
la dictature argentine | 1976-1983 | l'Argentine | environ 30 000 disparus selon les organisations
la guerre des Malouines | 1982 | l'Argentine | une défaite face au Royaume-Uni
le procès des juntes | 1985 | l'Argentine | les chefs militaires condamnés
le référendum chilien sur Pinochet | 1988 | le Chili | le « No » l'emporte
la commission Rettig | 1990-1991 | le Chili | un rapport sur les victimes de la dictature
l'accord de paix avec les FARC | 2016 | la Colombie | la fin d'un conflit de plus de 50 ans
le massacre de Tlatelolco | 2 octobre 1968 | le Mexique | des étudiants tués à Mexico avant les JO
la révolution cubaine | 1959 | Cuba | Fidel Castro renverse Batista
la dictature de Stroessner | 1954-1989 | le Paraguay | l'une des plus longues dictatures d'Amérique du Sud
le musée de la Mémoire et des Droits humains | 2010 | le Chili | à Santiago
l'ESMA | 1976-1983 | l'Argentine | un centre clandestin devenu musée de la mémoire
""", rev="Quel événement a lieu en {v} ?")
vocab("fic", "Fictions et réalités : la ficción, la realidad, lo verosímil, el realismo mágico, la novela, el narrador ; inventar, contar.", """
la ficción = la fiction
la realidad = la réalité
lo verosímil = le vraisemblable
el realismo mágico = le réalisme magique
lo fantástico = le fantastique
la novela negra = le roman policier
la ciencia ficción = la science-fiction
la distopía = la dystopie
la utopía = l'utopie
el narrador = le narrateur
el punto de vista = le point de vue
la primera persona = la première personne
el relato = le récit
el microrrelato = la microfiction
el cuento fantástico = le conte fantastique
el mito = le mythe
la mentira = le mensonge
el engaño = la tromperie
la ilusión = l'illusion
el doble = le double
el laberinto = le labyrinthe
la autoficción = l'autofiction
el docudrama = le docudrame
el falso documental = le faux documentaire
""", SK)
fiche("fic", "Fictions et réalités : œuvres et auteurs.", ["Qui a écrit ou réalisé {n} ?", "De quel pays vient l'auteur de {n} ?", "Quel détail caractérise {n} ?"], """
*Cien años de soledad* | Gabriel García Márquez | la Colombie | le village imaginaire de Macondo
*Pedro Páramo* | Juan Rulfo | le Mexique | un village peuplé de morts, Comala
*Ficciones* | Jorge Luis Borges | l'Argentine | des labyrinthes et bibliothèques infinies
*Rayuela* | Julio Cortázar | l'Argentine | un roman qu'on peut lire dans plusieurs ordres
*La casa de los espíritus* | Isabel Allende | le Chili | la saga de la famille Trueba
*La ciudad y los perros* | Mario Vargas Llosa | le Pérou | un collège militaire de Lima
*Niebla* | Miguel de Unamuno | l'Espagne | le personnage rend visite à son auteur
*Luces de bohemia* | Ramón del Valle-Inclán | l'Espagne | l'esthétique de l'esperpento
*El túnel* | Ernesto Sabato | l'Argentine | un peintre raconte le meurtre qu'il a commis
*Soldados de Salamina* | Javier Cercas | l'Espagne | un « récit réel » sur la guerre civile
*Abre los ojos* | Alejandro Amenábar | l'Espagne | un film entre rêve et réalité
*Roma* | Alfonso Cuarón | le Mexique | un film en noir et blanc sur une domestique
""", rev="Quelle œuvre a été créée par {v} ?")
vocab("com", "Enjeux et formes de la communication : comunicar, transmitir, el mensaje, el emisor, el receptor ; la comunicación no verbal.", """
comunicar = communiquer
el emisor = l'émetteur
el receptor = le récepteur
el canal = le canal
el código = le code
la comunicación no verbal = la communication non verbale
el lenguaje corporal = le langage corporel
el malentendido cultural = le malentendu culturel
la incomunicación = l'incommunicabilité
el silencio = le silence
el rumor = la rumeur
convencer = convaincre
persuadir = persuader
el discurso = le discours
la retórica = la rhétorique
el debate = le débat
argumentar = argumenter
el argumento = l'argument
la opinión pública = l'opinion publique
la manipulación = la manipulation
el periodismo de investigación = le journalisme d'investigation
el portavoz = le porte-parole
la rueda de prensa = la conférence de presse
el lenguaje inclusivo = l'écriture inclusive
el carteo = la correspondance (échange de lettres)
""", SK)
fiche("com", "Communication : figures et dates.", ["Qu'est-ce que {n} ?", "Quand date {n} ?", "Quel fait caractérise {n} ?"], """
la Gazeta de Madrid | l'ancêtre du Journal officiel espagnol | 1661 | devenue le BOE (Boletín Oficial del Estado)
la première émission de télévision espagnole | le lancement de TVE | 1956 | une seule chaîne publique pendant longtemps
la loi de presse de Fraga | une loi qui supprime la censure préalable | 1966 | les sanctions continuent après publication
la fondation d'El País | un quotidien de la Transition | 1976 | sa une du 23-F défend la Constitution
l'arrivée d'Internet en Espagne | les premières connexions | 1990 | via le réseau universitaire RedIRIS
la radio pendant le 23-F | les radios suivent le coup d'État en direct | 1981 | « la nuit des transistors »
l'affaire du droit à l'oubli | une affaire jugée par la Cour de justice de l'UE | 2014 | Mario Costeja contre Google
le discours du roi le 23-F | un message télévisé de Juan Carlos Ier | 1981 | il soutient l'ordre constitutionnel
""", rev="Qu'est-ce qui date de {v} ?")
vocab("cit", "Citoyenneté et mondes virtuels : el ciudadano, los derechos y deberes, la participación ; la identidad digital, la red, el anonimato.", """
el ciudadano = le citoyen
los deberes cívicos = les devoirs civiques
la participación ciudadana = la participation citoyenne
el civismo = le civisme
la identidad digital = l'identité numérique
el anonimato = l'anonymat
el avatar = l'avatar
el mundo virtual = le monde virtuel
la realidad aumentada = la réalité augmentée
el videojuego en línea = le jeu vidéo en ligne
el ciberdelito = la cybercriminalité
la suplantación de identidad = l'usurpation d'identité
la estafa = l'escroquerie
el troll = le troll
el discurso de odio = le discours de haine
la libertad de expresión = la liberté d'expression
la vigilancia masiva = la surveillance de masse
la protección de datos = la protection des données
la ciberdemocracia = la cyberdémocratie
el voto electrónico = le vote électronique
el activismo digital = l'activisme numérique
la brecha digital generacional = la fracture numérique entre générations
la desconexión = la déconnexion
el criptoactivo = le crypto-actif
""", SK)
fiche("cit", "Citoyenneté : institutions et droits dans le monde hispanique.", ["Qu'est-ce que {n} ?", "Où se trouve ou s'applique {n} ?", "Quel fait caractérise {n} ?"], """
le Congreso de los Diputados | la chambre basse du Parlement espagnol | à Madrid | 350 députés
le Senado | la chambre haute espagnole | à Madrid | la chambre de représentation territoriale
le Defensor del Pueblo | le médiateur | en Espagne | il défend les droits des citoyens face à l'administration
le Tribunal Constitucional | la cour constitutionnelle | en Espagne | il contrôle la constitutionnalité des lois
la majorité électorale | l'âge du droit de vote | 18 ans en Espagne, 16 ans facultatif en Argentine | le vote est obligatoire en Argentine
la loi espagnole de protection des données | la LOPDGDD | 2018 | elle reconnaît des droits numériques
l'Agencia Española de Protección de Datos | l'autorité de protection des données | en Espagne | elle peut infliger des amendes
le vote obligatoire | une obligation de voter | en Argentine, en Uruguay, en Bolivie, en Équateur, au Pérou | sanctionné par une amende
""")
vocab("met", "La richesse des métissages : el mestizaje, la mezcla, la fusión, el sincretismo ; afrodescendiente, indígena, criollo.", """
el mestizaje = le métissage
el sincretismo = le syncrétisme
la fusión = la fusion
afrodescendiente = afrodescendant
el mulato = le mulâtre
el zambo = le métis d'Africain et d'Amérindien
las castas = les castes (coloniales)
el virreinato = la vice-royauté
la Nueva España = la Nouvelle-Espagne
el barroco = le baroque
la santería = la santería
el candombe = le candombe
la salsa = la salsa
la cumbia = la cumbia
el son cubano = le son cubain
el reguetón = le reggaeton
la gastronomía fusión = la cuisine fusion
el ajiaco = le ragoût métissé (ajiaco)
la lengua criolla = la langue créole
el espanglish = le spanglish
la convivencia de culturas = la coexistence des cultures
la diversidad étnica = la diversité ethnique
""", SK)
fiche("met", "Métissages : figures et œuvres.", ["Qui était ou qui est {n} ?", "De quel pays vient {n} ?", "Quel fait caractérise {n} ?"], """
l'Inca Garcilaso de la Vega | un chroniqueur métis | le Pérou | fils d'un conquistador et d'une princesse inca
la Malinche | l'interprète de Cortés | le Mexique | symbole ambigu du métissage mexicain
José Vasconcelos | un philosophe | le Mexique | La raza cósmica (1925)
Nicolás Guillén | un poète | Cuba | la poésie afro-cubaine
Celia Cruz | une chanteuse | Cuba | la « reine de la salsa »
Rubén Blades | un chanteur | le Panama | la salsa engagée
Gloria Anzaldúa | une écrivaine chicana | les États-Unis | Borderlands / La Frontera
Juan Luis Guerra | un musicien | la République dominicaine | le merengue et la bachata
la Virgen de la Caridad del Cobre | une patronne religieuse | Cuba | associée à Ochún dans la santería
Sor Juana Inés de la Cruz | une religieuse et poétesse | le Mexique | « Hombres necios que acusáis »
""")
conj("gra", "Subjonctif imparfait (révision Terminale) : après como si, ojalá (irréel), si (hypothèse), et en concordance des temps.", "simp",
 "hablar estudiar llegar comer beber vivir tener hacer decir ser ir estar poder querer saber poner venir dar ver traer".split())
conj("gra", "Subjonctif imparfait (forme en -se).", "simp2",
 "hablar comer vivir tener hacer estar".split(), tag="t")
conj("gra", "Plus-que-parfait (révision Terminale).", "pqp",
 "decir hacer ver poner volver escribir abrir romper ir estar tener saber".split())
conj("gra", "Conditionnel passé : habría + participe (habría venido).", "condp",
 "hacer decir ir salir ganar perder vivir poder".split())
conj("gra", "Subjonctif présent (révision Terminale).", "sprés",
 "hacer decir tener venir poner salir ser ir saber haber conocer elegir seguir dormir pedir".split())
conj("gra", "Futur et conditionnel (révision Terminale).", "fut",
 "hacer decir tener venir poner salir querer poder saber haber valer".split())
conj("gra", "Conditionnel présent (révision Terminale).", "cond",
 "hacer decir tener venir poner salir querer poder saber haber".split())
conj("gra", "Passé simple (révision Terminale).", "indef",
 "hacer decir tener venir poner poder querer saber andar traer conducir ser dormir pedir leer".split())
conj("gra", "Imparfait (révision Terminale).", "imp",
 "ser ir ver estar tener hacer vivir decir".split())
imperative("gra", "Impératif affirmatif et négatif (révision Terminale).", "hablar comer escribir hacer ir venir decir poner salir tener ser".split(), tag="t")
imperative("gra", "Impératif négatif : no + subjonctif présent.", "hacer ir venir decir poner salir tener ser".split(), neg=True, tag="t")

vocab("pri", "Le logement et la ville : la vivienda, el alquiler, la hipoteca, el piso compartido ; la gentrificación, el turismo.", """
la vivienda digna = le logement digne
la hipoteca = l'emprunt immobilier
el piso compartido = la colocation
el compañero de piso = le colocataire
el casero = le propriétaire (bailleur)
el inquilino = le locataire
la gentrificación = la gentrification
el piso turístico = le logement touristique
la especulación inmobiliaria = la spéculation immobilière
el barrio obrero = le quartier ouvrier
la urbanización = le lotissement
el chalé = la maison individuelle
el patio interior = la cour intérieure
el tendedero = l'étendoir à linge
la persiana = le volet roulant
el vecino ruidoso = le voisin bruyant
la mudanza = le déménagement
mudarse = déménager
""", SK)
vocab("ter", "Le territoire : el paisaje rural, la tierra, el campesino, la propiedad ; la reforma agraria, el latifundio.", """
el latifundio = le grand domaine agricole
el minifundio = la petite propriété agricole
la reforma agraria = la réforme agraire
el jornalero = l'ouvrier agricole journalier
el terrateniente = le grand propriétaire terrien
el cortijo = la grande ferme andalouse
la hacienda = la grande propriété (Amérique)
la estancia argentina = le grand domaine d'élevage argentin
el gaucho = le gaucho
la pampa = la pampa
la tierra prometida = la terre promise
el arraigo territorial = l'attachement au territoire
la frontera natural = la frontière naturelle
el paso fronterizo = le poste-frontière
la soberanía = la souveraineté
el exilio interior = l'exil intérieur
el pueblo abandonado = le village abandonné
la emigración rural = l'émigration rurale
""", SK)
vocab("fic", "Analyser un récit : la trama, el desenlace, el narrador omnisciente, el flashback, el ritmo, la tensión ; narrar, describir.", """
la intriga = le suspense
el suspense = le suspense (récit)
el narrador omnisciente = le narrateur omniscient
el narrador testigo = le narrateur témoin
la analepsis = le retour en arrière
la prolepsis = l'anticipation (récit)
el monólogo interior = le monologue intérieur
el estilo indirecto libre = le discours indirect libre
la metáfora = la métaphore
la comparación = la comparaison
la ironía = l'ironie
el símbolo literario = le symbole littéraire
el tono = le ton
el ambiente = l'atmosphère
el capítulo = le chapitre
el epílogo = l'épilogue
el lector = le lecteur
la verosimilitud = la vraisemblance
""", SK)
vocab("com", "La communication écrite et orale : la carta, el correo, el mensaje de voz ; expresarse, dirigirse a, tutear, tratar de usted.", """
la carta = la lettre
el remitente = l'expéditeur
el destinatario = le destinataire
el sobre = l'enveloppe
el sello = le timbre
el buzón = la boîte aux lettres
el mensaje de voz = le message vocal
la llamada perdida = l'appel manqué
tutear = tutoyer
tratar de usted = vouvoyer
dirigirse a = s'adresser à
expresarse = s'exprimer
el tono de voz = le ton de la voix
el lenguaje formal = le langage soutenu
el lenguaje coloquial = le langage familier
la jerga = l'argot
el emoticono = l'émoticône
el tuit = le tweet
""", SK)
vocab("cit", "La citoyenneté et l'État : el Estado, el gobierno, el parlamento, las elecciones, el partido político, la corrupción.", """
el gobierno = le gouvernement
el parlamento = le parlement
las elecciones = les élections
el partido político = le parti politique
la campaña electoral = la campagne électorale
el candidato = le candidat
el escaño = le siège (de député)
el diputado = le député
la abstención = l'abstention
la urna = l'urne
la corrupción = la corruption
la transparencia = la transparence
el referéndum = le référendum
la ley = la loi
el decreto = le décret
la constitución = la constitution
el estado de derecho = l'État de droit
la separación de poderes = la séparation des pouvoirs
""", SK)
vocab("met", "Le métissage culturel et linguistique : el préstamo, la influencia, la herencia africana, la herencia indígena ; mezclar, fusionar.", """
el préstamo = l'emprunt
la influencia = l'influence
la herencia africana = l'héritage africain
la herencia indígena = l'héritage autochtone
mezclar = mélanger
fusionar = fusionner
el cimarrón = l'esclave fugitif (marron)
el palenque = le village d'esclaves fugitifs
la trata de esclavos = la traite des esclaves
la plantación = la plantation
la caña de azúcar = la canne à sucre
el tabaco = le tabac
el ron = le rhum
el tambor africano = le tambour africain
el orisha = l'orisha (divinité yoruba)
la Virgen morena = la Vierge noire
el carnaval de Barranquilla = le carnaval de Barranquilla
la diáspora africana = la diaspora africaine
""", SK)
conj("gra", "Présent de l'indicatif : irréguliers (révision Terminale).", "pres",
 "caber caer conocer conducir construir dar decir estar hacer huir ir oír oler poner reír saber salir ser tener traer valer venir ver".split(), tag="t")
conj("gra", "Subjonctif présent (révision Terminale, suite).", "sprés",
 "caber caer conducir construir dar estar huir oír oler reír traer valer ver".split(), tag="t2")
conj("gra", "Passé composé (révision Terminale).", "pc",
 "abrir decir descubrir escribir hacer morir poner resolver romper ver volver".split(), tag="t")

vocab("gra", "Lexique : expressions idiomatiques (frases hechas).", """
estar entre la espada y la pared = être pris entre le marteau et l'enclume
coger el toro por los cuernos = prendre le taureau par les cornes
tener mucha cara = avoir du culot
ser un rollo = être barbant
quedarse en blanco = avoir un trou de mémoire
estar hasta las narices = en avoir ras-le-bol
tener la sartén por el mango = tenir les rênes
poner los puntos sobre las íes = mettre les points sur les i
más vale tarde que nunca = mieux vaut tard que jamais
a otro perro con ese hueso = à d'autres !
estar como una cabra = être complètement fou
ser un cero a la izquierda = compter pour du beurre
echar leña al fuego = jeter de l'huile sur le feu
no tener ni idea = ne pas avoir la moindre idée
dar gato por liebre = rouler quelqu'un
estar de mala leche = être de mauvais poil
ser la oveja negra = être le mouton noir
matar dos pájaros de un tiro = faire d'une pierre deux coups
ahogarse en un vaso de agua = se noyer dans un verre d'eau
no dar pie con bola = ne pas en faire une de bonne
""")
vocab("gra", "Lexique de l'argumentation et de l'opinion : opino que, estoy de acuerdo con, me parece que, cabe destacar que, hay que tener en cuenta que.", """
estar de acuerdo con = être d'accord avec
estar en desacuerdo con = être en désaccord avec
opinar = penser, être d'avis
me parece que = il me semble que
cabe destacar que = il convient de souligner que
tener en cuenta = tenir compte de
a mi modo de ver = à mon avis
desde mi punto de vista = de mon point de vue
llevar a cabo = mener à bien
hacer hincapié en = mettre l'accent sur
poner en tela de juicio = remettre en question
dar por sentado = considérer comme acquis
estar a favor de = être pour
estar en contra de = être contre
la ventaja = l'avantage
el inconveniente = l'inconvénient
el punto de partida = le point de départ
el planteamiento = la problématique
cabe preguntarse = on peut se demander
""")
mcq("gra", "La concordance des temps et la proposition hypothétique (révision Terminale).", """
*Si hubiera sabido la verdad, no ___ nada.* = *habría dicho* | *diría* | *hubiera decir* | *he dicho*
*Me pidió que le ___ las llaves.* = *diera* | *dé* | *daba* | *daría*
*No creía que ___ posible.* = *fuera* | *sea* | *era* | *sería*
*Actúa como si no ___ nada.* = *pasara* | *pase* | *pasa* | *pasaría*
*Cuando ___ a casa, te llamaré.* = *llegue* | *llego* | *llegaré* | *llegara*
*Aunque ___ mucho dinero, no sería feliz.* = *tuviera* | *tenga* | *tiene* | *tendría*
*Era la primera vez que ___ el mar.* = *veía* | *vea* | *viera* | *vería*
*Quizás ___ razón (doute).* = *tengas* | *tuvieras* | *tendrás* | *tener*
""")
mcq("gra", "Les tournures d'insistance et la mise en relief : es... quien / es... donde / fue... cuando ; lo + adjectif (lo importante, lo bueno).", """
*___ importante es participar.* = *Lo* | *El* | *La* | *Le*
*Fue Pedro ___ rompió el vaso.* = *quien* | *que el* | *cual* | *donde*
*Fue en 1975 ___ murió Franco.* = *cuando* | *donde* | *que cuando* | *quien*
*Es aquí ___ nací.* = *donde* | *que* | *quien* | *cuando*
*No sabes ___ difícil que es.* = *lo* | *el* | *la* | *qué lo*
*___ malo es que no tengo tiempo.* = *Lo* | *El* | *La* | *Le*
""")
accents("fon", "Accentuation (révision Terminale).", 140)
mcq("fon", "Accent : les mots composés et les adverbes en -mente gardent l'accent de l'adjectif (fácil → fácilmente) ; solo et les démonstratifs n'ont plus d'accent obligatoire (RAE 2010).", """
Quelle forme est correcte ? (facilement) = *fácilmente* | *facilmente* | *facilménte* | *fàcilmente*
Quelle forme est correcte ? (rapidement) = *rápidamente* | *rapidamente* | *rapidámente* | *rápidaménte*
Quelle forme est correcte ? (simplement) = *simplemente* | *símplemente* | *simpleménte* | *simplementé*
Quelle forme est correcte ? (pratiquement) = *prácticamente* | *practicamente* | *practícamente* | *prácticaménte*
Quelle forme est correcte ? (dernièrement) = *últimamente* | *ultimamente* | *ultímamente* | *últimaménte*
Quelle forme est correcte ? (seulement, selon la RAE depuis 2010) = *solo* | *sólo* (obligatoire) | *sòlo* | *soló*
""")
flush({})
exec(open("/home/claude/spread.py").read())
for _t in TYPES: _t[2][:] = [(q[0].replace("___", r"\_\_\_\_"),) + tuple(q[1:]) for q in _t[2]]
