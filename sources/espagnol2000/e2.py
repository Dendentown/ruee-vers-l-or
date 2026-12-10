SK = open(R + "/sources/espagnol2/items2.py").read() + open(R + "/sources/espagnol2BO/items.py").read() if __import__("os").path.exists(R + "/sources/espagnol2/items2.py") else ""
vocab("rep", "Représentation de soi : la imagen, el aspecto, la apariencia ; mostrarse, aparentar ; el selfi ; la autoestima.", """
la autoestima = l'estime de soi
la apariencia = l'apparence
aparentar = paraître, faire semblant
el aspecto físico = l'aspect physique
el selfi = le selfie
el maquillaje = le maquillage
la moda = la mode
el tatuaje = le tatouage
el canon de belleza = le canon de beauté
el complejo = le complexe
acomplejado = complexé
la identidad = l'identité
la personalidad = la personnalité
el carácter = le caractère
la mirada ajena = le regard des autres
juzgar = juger
el juicio = le jugement
avergonzarse = avoir honte
la vergüenza = la honte
el orgullo = la fierté
ser uno mismo = être soi-même
el reflejo = le reflet
el espejo deformante = le miroir déformant
la máscara social = le masque social
la adolescencia = l'adolescence
el adolescente = l'adolescent
""", SK)
fiche("rep", "Autoportraits et représentations de soi dans l'art hispanique.", ["Qui a réalisé {n} ?", "Quel type d'œuvre est {n} ?", "Quel détail caractérise {n} ?"], """
*Autorretrato con collar de espinas y colibrí* | Frida Kahlo | un tableau (1940) | un collier d'épines et un colibri mort
*La columna rota* | Frida Kahlo | un tableau (1944) | une colonne brisée à la place de la colonne vertébrale
*Autorretrato* (1815) | Francisco de Goya | un autoportrait | le peintre en veste au col ouvert
*Las Meninas* | Diego Velázquez | un tableau (1656) | le peintre se représente au travail
*Autorretrato con cuello rafaelesco* | Salvador Dalí | un autoportrait (1921) | inspiré de Raphaël
*Yo, Picasso* | Pablo Picasso | un autoportrait (1901) | un jeune peintre au regard affirmé
*El sueño de la razón produce monstruos* | Francisco de Goya | une gravure des Caprices | le peintre endormi entouré de créatures
*Lazarillo de Tormes* | un auteur anonyme | un roman picaresque (1554) | un récit autobiographique fictif
""", rev="Quelle œuvre a réalisé {v} ?")
vocab("gen", "Vivre entre générations : los mayores, los nietos, la brecha generacional ; convivir, cuidar de, independizarse.", """
la generación = la génération
la brecha generacional = le fossé entre générations
los mayores = les personnes âgées
la tercera edad = le troisième âge
el nieto = le petit-fils
la nieta = la petite-fille
el bisabuelo = l'arrière-grand-père
el anciano = le vieillard
la residencia de ancianos = la maison de retraite
cuidar de = s'occuper de
independizarse = devenir indépendant
emanciparse = s'émanciper
la emancipación = l'émancipation
la herencia = l'héritage
heredar = hériter
transmitir = transmettre
la transmisión = la transmission
el recuerdo de infancia = le souvenir d'enfance
la infancia = l'enfance
la vejez = la vieillesse
envejecer = vieillir
el envejecimiento = le vieillissement
la soledad = la solitude
la familia monoparental = la famille monoparentale
la familia numerosa = la famille nombreuse
la natalidad = la natalité
el conflicto generacional = le conflit de générations
la convivencia intergeneracional = la cohabitation entre générations
""", SK)
fiche("gen", "Générations et société espagnole : repères.", ["Que désigne {n} ?", "Quel chiffre ou quel fait caractérise {n} ?", "Quelle conséquence a {n} ?"], """
la natalité espagnole | une fécondité parmi les plus basses d'Europe | environ 1,1 à 1,2 enfant par femme | le vieillissement de la population
l'âge d'émancipation | l'âge moyen de départ de chez les parents | environ 30 ans en Espagne | une jeunesse qui dépend longtemps de ses parents
les grands-parents gardiens | des grands-parents qui gardent leurs petits-enfants | un rôle central dans la famille espagnole | la conciliation travail-famille
la España vaciada | les zones rurales dépeuplées | des provinces comme Soria et Teruel | des villages sans jeunes
la génération Z | les jeunes nés vers 1997-2012 | des « digital natives » | de nouveaux modes de communication
les « ni-ni » | les jeunes qui ni n'étudient ni ne travaillent | un phénomène de la crise de 2008 | un débat sur l'avenir des jeunes
l'espérance de vie | l'une des plus élevées du monde | environ 84 ans en Espagne | davantage de personnes très âgées
la ley de dependencia | la loi d'aide aux personnes dépendantes | votée en 2006 | des aides pour les soins à domicile
""")
vocab("pas", "Le passé dans le présent : la memoria, el recuerdo, el olvido ; la guerra civil, la dictadura, la Transición ; recordar, olvidar.", """
la memoria histórica = la mémoire historique
el olvido = l'oubli
recordar = se souvenir
olvidar = oublier
el testigo = le témoin
el testimonio = le témoignage
la fosa común = la fosse commune
exhumar = exhumer
la víctima = la victime
el verdugo = le bourreau
la guerra civil = la guerre civile
el bando republicano = le camp républicain
el bando nacional = le camp nationaliste
el franquismo = le franquisme
la posguerra = l'après-guerre
la represión = la répression
el exiliado = l'exilé
la Transición = la Transition (démocratique)
la amnistía = l'amnistie
el monumento conmemorativo = le monument commémoratif
el homenaje = l'hommage
la huella = la trace
el patrimonio = le patrimoine
las ruinas = les ruines
el yacimiento arqueológico = le site archéologique
la reconciliación = la réconciliation
""", SK)
fiche("pas", "Le passé dans le présent : repères d'histoire espagnole.", ["Quand a eu lieu {n} ?", "Qui est associé à {n} ?", "Quel fait caractérise {n} ?"], """
la proclamation de la IIe République | 14 avril 1931 | Niceto Alcalá-Zamora | le roi Alphonse XIII part en exil
le soulèvement militaire | 18 juillet 1936 | le général Franco | le début de la guerre civile
le bombardement de Guernica | 26 avril 1937 | la Légion Condor allemande | il inspire le tableau de Picasso
la fin de la guerre civile | 1er avril 1939 | Franco | le début de la dictature
la mort de Franco | 20 novembre 1975 | Franco | le début de la Transition
la proclamation de Juan Carlos Ier | 22 novembre 1975 | Juan Carlos Ier | le retour de la monarchie
les premières élections libres | 15 juin 1977 | Adolfo Suárez | les premières élections depuis 1936
la Constitution espagnole | 6 décembre 1978 | les Espagnols par référendum | une monarchie parlementaire
la tentative de coup d'État du 23-F | 23 février 1981 | le lieutenant-colonel Tejero | des gardes civils occupent le Congrès
l'entrée dans la CEE | 1er janvier 1986 | Felipe González | l'Espagne rejoint l'Europe
la loi de mémoire historique | 2007 | José Luis Rodríguez Zapatero | la reconnaissance des victimes
le transfert des restes de Franco | 24 octobre 2019 | le gouvernement de Pedro Sánchez | ils quittent le Valle de los Caídos
la loi de mémoire démocratique | 2022 | le gouvernement de Pedro Sánchez | le Valle de los Caídos devient Valle de Cuelgamuros
""", rev="Quel événement a lieu en {v} ?")
vocab("def", "Défis et transitions : el cambio climático, la transición ecológica, la desigualdad, el reto ; hacer frente a (faire face à).", """
hacer frente a = faire face à
el desafío = le défi
la transición ecológica = la transition écologique
las energías renovables = les énergies renouvelables
el calentamiento global = le réchauffement climatique
el efecto invernadero = l'effet de serre
la emisión de CO2 = l'émission de CO2
el deshielo = la fonte des glaces
la subida del nivel del mar = la montée du niveau de la mer
el incendio forestal = l'incendie de forêt
la ola de calor = la vague de chaleur
la escasez de agua = la pénurie d'eau
el consumo responsable = la consommation responsable
el despilfarro = le gaspillage
el desarrollo sostenible = le développement durable
la movilidad sostenible = la mobilité durable
la desigualdad social = l'inégalité sociale
la brecha digital = la fracture numérique
la inteligencia artificial generativa = l'intelligence artificielle générative
el empleo del futuro = l'emploi de l'avenir
la crisis económica = la crise économique
la vivienda = le logement
el alquiler = le loyer
la precariedad = la précarité
el progreso = le progrès
""", SK)
fiche("def", "Défis du monde hispanique : environnement et société.", ["Qu'est-ce que {n} ?", "Où se trouve ou se pose {n} ?", "Quel enjeu concerne {n} ?"], """
la mer de plastique d'Almería | un immense ensemble de serres | en Andalousie | l'eau et les conditions de travail
la Mar Menor | une lagune salée | dans la région de Murcie | la pollution agricole et la mort des poissons
Doñana | un parc national humide | en Andalousie | l'assèchement de l'aquifère
la DANA de Valence | des pluies torrentielles | dans la région de Valence (octobre 2024) | plus de 220 morts
la déforestation de l'Amazonie | la destruction de la forêt | au Pérou, en Bolivie, en Colombie et au Brésil | la biodiversité et le climat
les glaciers de Patagonie | des glaciers comme le Perito Moreno | en Argentine et au Chili | le recul des glaces
la sécheresse en Uruguay | une crise de l'eau potable | à Montevideo (2023) | l'eau du robinet devenue salée
l'Espagne vide (España vaciada) | le dépeuplement rural | dans l'intérieur de l'Espagne | le manque de services publics
la crise du logement | la hausse des loyers | à Madrid, Barcelone et Málaga | le tourisme et les logements touristiques
Medellín, ville résiliente | une ville transformée | en Colombie | l'urbanisme social et les transports par câble
""")
vocab("cre", "Créer et recréer : la obra, el autor, la adaptación, la versión, la inspiración ; inspirarse en, reinterpretar.", """
la obra = l'œuvre
la obra maestra = le chef-d'œuvre
la adaptación = l'adaptation
adaptar = adapter
la versión = la version
la inspiración = l'inspiration
inspirarse en = s'inspirer de
reinterpretar = réinterpréter
la parodia = la parodie
el homenaje artístico = l'hommage artistique
el plagio = le plagiat
la copia = la copie
el original = l'original
la creatividad = la créativité
el creador = le créateur
la novela = le roman
el novelista = le romancier
el cuento corto = la nouvelle
el guion = le scénario
el director de cine = le réalisateur
el rodaje = le tournage
la banda sonora = la bande originale
el personaje = le personnage
el protagonista = le personnage principal
la trama = l'intrigue
el desenlace = le dénouement
""", SK)
fiche("cre", "Œuvres créées et recréées.", ["Qui a créé {n} ?", "Quel type d'œuvre est {n} ?", "Quelle recréation ou quel fait est associé à {n} ?"], """
*Don Quijote de la Mancha* | Miguel de Cervantes | un roman (1605-1615) | de nombreuses adaptations, dont L'Homme de la Manche
*La vida es sueño* | Pedro Calderón de la Barca | une pièce de théâtre (1635) | le prince Segismundo enfermé dans une tour
*Don Juan Tenorio* | José Zorrilla | une pièce de théâtre (1844) | une reprise du mythe de don Juan
*Las Meninas* (série de 1957) | Pablo Picasso | une série de 58 tableaux | une réinterprétation de Velázquez
*La casa de Bernarda Alba* | Federico García Lorca | une pièce de théâtre (1936) | cinq filles enfermées par leur mère
*Bodas de sangre* | Federico García Lorca | une tragédie (1932) | adaptée en film flamenco par Carlos Saura
*Cien años de soledad* | Gabriel García Márquez | un roman (1967) | adapté en série en 2024
*Como agua para chocolate* | Laura Esquivel | un roman (1989) | des recettes à chaque chapitre
*La casa de papel* | Álex Pina | une série (2017) | des braqueurs portant des masques de Dalí
*El Guernica de Picasso* | Pablo Picasso | un tableau (1937) | une œuvre reproduite et détournée dans le monde entier
""", rev="Quelle œuvre a été créée par {v} ?")
vocab("esp", "L'Espagne au-delà des clichés : las comunidades autónomas, la diversidad, el turismo masivo, la España rural.", """
la comunidad autónoma = la communauté autonome
la diversidad = la diversité
el tópico = le cliché
el turismo masivo = le tourisme de masse
el turismo rural = le tourisme rural
la sangría = la sangria
la corrida de toros = la corrida
el toreo = la tauromachie
el antitaurino = l'opposant à la corrida
el sol y playa = le tourisme balnéaire
la meseta = le plateau central
la península ibérica = la péninsule Ibérique
el castellano = le castillan
el catalán = le catalan
el gallego = le galicien
el euskera = le basque
la cooficialidad = la co-officialité
el independentismo = l'indépendantisme
el nacionalismo = le nationalisme
la monarquía parlamentaria = la monarchie parlementaire
el rey Felipe VI = le roi Philippe VI
el Congreso de los Diputados = le Congrès des députés
el horario español = les horaires espagnols
la sobremesa = le moment passé à table après le repas
""", SK)
fiche("esp", "Les communautés autonomes d'Espagne.", ["Quelle est la capitale de {n} ?", "Quelle langue ou particularité caractérise {n} ?", "Quel symbole ou lieu est associé à {n} ?"], """
la Catalogne | Barcelone | le catalan, langue co-officielle | la Sagrada Família
le Pays basque | Vitoria-Gasteiz | l'euskera, langue co-officielle | le musée Guggenheim de Bilbao
la Galice | Saint-Jacques-de-Compostelle | le galicien, langue co-officielle | la cathédrale de Compostelle
l'Andalousie | Séville | la région la plus peuplée | l'Alhambra de Grenade
la Communauté de Madrid | Madrid | la capitale de l'État | le musée du Prado
la Communauté valencienne | Valence | le valencien, langue co-officielle | les Fallas
l'Aragon | Saragosse | les Pyrénées aragonaises | la basilique du Pilar
la Castille-et-León | Valladolid | la communauté la plus vaste | les murailles d'Ávila
la Castille-La Manche | Tolède | la terre de don Quichotte | les moulins de Consuegra
les Asturies | Oviedo | le seul « principat » | les Picos de Europa
la Navarre | Pampelune | un régime fiscal propre (foral) | les Sanfermines
les îles Canaries | Santa Cruz de Tenerife et Las Palmas | un archipel atlantique | le Teide
les îles Baléares | Palma | le catalan, langue co-officielle | la cathédrale de Palma
l'Estrémadure | Mérida | une région frontalière du Portugal | le théâtre romain de Mérida
""", rev="De quelle communauté {v} est-elle la capitale ?")
conj("gra", "Pretérito indefinido (révision lycée) : irréguliers forts (tuve, pude, supe, quise, hice, vine, dije, traje, conduje) et changements de radical à la 3e personne (pidió, durmió).", "indef",
 "tener poder saber querer hacer venir decir traer conducir traducir pedir dormir sentir seguir mentir preferir morir reducir conseguir elegir".split())
conj("gra", "Pretérito pluscuamperfecto : había, habías, había, habíamos, habíais, habían + participe (había comido) ; une action antérieure à une autre action passée.", "pqp",
 "comer salir llegar terminar hacer decir ver escribir volver abrir poner romper descubrir empezar".split())
conj("gra", "Subjonctif imparfait : radical de la 3e pers. du pluriel du passé simple (tuvieron → tuviera) + -ra, -ras, -ra, -ramos, -rais, -ran.", "simp",
 "hablar comer vivir tener hacer decir venir poder querer saber ser ir estar dar ver poner pedir dormir traer conducir".split())
conj("gra", "Subjonctif présent (révision) : irréguliers (sea, vaya, haya, sepa, esté, dé) et verbes en -zco (conozca, ofrezca).", "sprés",
 "ser ir haber saber estar dar conocer ofrecer parecer conducir elegir coger exigir seguir".split(), tag="2")
conj("gra", "Futur et conditionnel (révision) : saldré / saldría, habrá / habría, cabré / cabría.", "fut",
 "salir haber caber valer tener poner venir hacer decir querer poder saber".split(), tag="2")
conj("gra", "Conditionnel (révision) : hypothèse et politesse.", "cond",
 "salir haber caber valer tener poner venir hacer decir querer poder saber".split(), tag="2")
imperative("gra", "Impératif (révision) : affirmatif (ven, haz, di) et pronoms enclitiques (dímelo, siéntate).",
 "tener venir decir hacer poner salir ser ir dar ver oír traer conducir elegir".split(), tag="2")

conj("gra", "Pretérito imperfecto (révision lycée) : description, habitude, action en cours dans le passé ; era, iba, veía.", "imp",
 "estar hacer decir poner salir venir dar leer oír pensar contar volver jugar pedir seguir".split(), tag="2")
conj("gra", "Pretérito perfecto (révision lycée) : participes irréguliers : hecho, dicho, visto, puesto, vuelto, escrito, abierto, roto, muerto, cubierto, resuelto, descubierto, devuelto, envuelto.", "pc",
 "hacer decir ver poner volver escribir abrir romper resolver descubrir devolver envolver satisfacer".split()[:-1] + ["ir", "ser", "leer"], tag="2")
conj("gra", "Subjonctif imparfait (révision) : fuera (ser / ir), hubiera, estuviera, pudiera, dijera, hiciera, condujera.", "simp",
 "haber caber andar oír leer caer construir huir sentir seguir preferir mentir elegir conseguir reír".split(), tag="2")
conj("gra", "Plus-que-parfait (révision) : había + participe ; participes irréguliers.", "pqp",
 "ir ser tener estar leer morir resolver devolver vivir conocer".split(), tag="2")
conj("gra", "Futur (révision lycée) : réguliers et irréguliers.", "fut",
 "dormir pedir jugar construir elegir reír oír conducir ofrecer proteger".split(), tag="2b")
vocab("rep", "Exprimer ses émotions : sentirse bien / mal, estar orgulloso de, tener vergüenza ; el estado de ánimo.", """
el estado de ánimo = l'humeur
sentirse a gusto = se sentir à l'aise
la angustia = l'angoisse
la ansiedad = l'anxiété
el estrés = le stress
la inseguridad = l'insécurité (manque d'assurance)
la seguridad en sí mismo = la confiance en soi
la timidez enfermiza = la timidité maladive
la envidia = l'envie (jalousie)
los celos = la jalousie
el rencor = la rancune
la ternura = la tendresse
la nostalgia de la infancia = la nostalgie de l'enfance
emocionarse = s'émouvoir
llorar = pleurer
reírse = rire
sonreír = sourire
la sonrisa = le sourire
el gesto = le geste
la postura = la posture
""", SK)
vocab("gen", "Les relations familiales : llevarse bien, la confianza, los valores ; el modelo familiar, la familia reconstituida.", """
la familia reconstituida = la famille recomposée
el padrastro = le beau-père (nouveau conjoint de la mère)
la madrastra = la belle-mère (nouvelle conjointe du père)
el hermanastro = le demi-frère
el suegro = le beau-père (père du conjoint)
la suegra = la belle-mère (mère du conjoint)
el yerno = le gendre
la nuera = la belle-fille
el cuñado = le beau-frère
la cuñada = la belle-sœur
el divorcio = le divorce
divorciarse = divorcer
casarse = se marier
la boda = le mariage (cérémonie)
el matrimonio = le couple marié
la pareja de hecho = le couple en union libre
la crianza = l'éducation (des enfants)
criar = élever
los valores = les valeurs
la autoridad = l'autorité
el castigo = la punition
""", SK)
vocab("def", "Le numérique et l'avenir : la tecnología, el teléfono inteligente, la ciberseguridad ; el futuro del trabajo.", """
el teléfono inteligente = le smartphone
la realidad virtual = la réalité virtuelle
el metaverso = le métavers
los datos personales = les données personnelles
la nube = le cloud
el internet de las cosas = l'internet des objets
el coche autónomo = la voiture autonome
la impresión 3D = l'impression 3D
la robótica = la robotique
automatizar = automatiser
el teletrabajador = le télétravailleur
la desconexión digital = la déconnexion numérique
la ciudad inteligente = la ville intelligente
la energía limpia = l'énergie propre
la economía circular = l'économie circulaire
el vehículo compartido = le véhicule partagé
la huella de carbono = l'empreinte carbone
el residuo electrónico = le déchet électronique
la obsolescencia programada = l'obsolescence programmée
el emprendedor = l'entrepreneur
""", SK)
vocab("cre", "Le théâtre et le spectacle : la obra de teatro, el actor, el escenario, el telón ; estrenar, actuar.", """
la obra de teatro = la pièce de théâtre
el dramaturgo = le dramaturge
el telón = le rideau
el decorado = le décor
el vestuario = les costumes
la escena = la scène (partie d'une pièce)
el acto = l'acte
el diálogo = le dialogue
el monólogo = le monologue
la acotación = la didascalie
estrenar = présenter pour la première fois
el estreno = la première
actuar = jouer (un rôle)
el papel = le rôle
el ensayo general = la répétition générale
la taquilla = le guichet
el aplauso = l'applaudissement
la comedia = la comédie
la tragedia = la tragédie
el espectáculo = le spectacle
""", SK)
vocab("esp", "La gastronomie espagnole au-delà des clichés : las tapas, el pincho, la paella valenciana, el cocido madrileño.", """
el pincho = la petite tranche garnie (pintxo)
la tortilla de patatas = l'omelette aux pommes de terre
la paella valenciana = la paella valencienne
el cocido madrileño = le pot-au-feu madrilène
el pulpo a la gallega = le poulpe à la galicienne
la fabada asturiana = le ragoût de haricots asturien
el jamón ibérico = le jambon ibérique
el chorizo = le chorizo
los churros = les churros
el turrón = le nougat
el mazapán = la pâte d'amande
la sidra = le cidre
el vermut = le vermouth
la horchata = la boisson à base de souchet
el aceite de oliva virgen = l'huile d'olive vierge
el mercado de abastos = le marché couvert
el bar de tapas = le bar à tapas
la caña = le demi (de bière)
el menú del día = le menu du jour
""", SK)
vocab("pas", "Raconter le passé : antiguamente, en aquella época, de repente, al final ; los antepasados, la herencia cultural.", """
antiguamente = autrefois
en aquella época = à cette époque-là
de repente = soudain
al final = à la fin
mientras tanto = pendant ce temps
los antepasados = les ancêtres
la herencia cultural = l'héritage culturel
la tradición oral = la tradition orale
el archivo = les archives
el documental = le documentaire
la novela histórica = le roman historique
la leyenda negra = la légende noire
el siglo = le siècle
la década = la décennie
la época dorada = l'âge d'or
la nostalgia del pasado = la nostalgie du passé
el abuelo republicano = le grand-père républicain
la cárcel = la prison
el preso político = le prisonnier politique
el maquis = le maquis (guérilla antifranquiste)
""", SK)

mcq("gra", "La concordance des temps : verbe principal au présent → subjonctif présent ; au passé ou conditionnel → subjonctif imparfait (Quería que vinieras).", """
*Mis padres querían que yo ___ medicina.* = *estudiara* | *estudie* | *estudiaba* | *estudiaré*
*Te pido que ___ la verdad.* = *digas* | *dijeras* | *dices* | *dirás*
*Me gustaría que ___ (tú) conmigo.* = *vinieras* | *vengas* | *vienes* | *vendrías*
*Era necesario que todos ___ a tiempo.* = *llegaran* | *lleguen* | *llegaban* | *llegarán*
*El profesor nos dijo que ___ silencio.* = *hiciéramos* | *hagamos* | *hacíamos* | *haremos*
*Si ___ dinero, viajaría por el mundo.* = *tuviera* | *tenga* | *tengo* | *tendría*
*Si ___ tiempo, iré al cine.* = *tengo* | *tuviera* | *tenga* | *tendré*
*Ojalá ___ aquí ahora (souhait irréalisable).* = *estuvieras* | *estés* | *estás* | *estarías*
*Habló como si lo ___ todo.* = *supiera* | *sepa* | *sabe* | *sabría*
*No pensaba que ___ tan difícil.* = *fuera* | *sea* | *es* | *será*
*Le aconsejé que ___ más.* = *descansara* | *descanse* | *descansa* | *descansaría*
*Busco un piso que ___ terraza.* = *tenga* | *tiene* | *tuviera* | *tendrá*
""")
mcq("gra", "Ser et estar (approfondissement) : ser listo (intelligent) / estar listo (prêt) ; ser malo (méchant) / estar malo (malade) ; ser + participe = voix passive ; estar + participe = résultat.", """
*Mi hermano es muy ___: siempre saca buenas notas.* = *listo* | *lista* | *listos* | *preparado*
*¿___ listo? Nos vamos.* = *Estás* | *Eres* | *Hay* | *Tienes*
*Hoy no voy al instituto porque ___ malo.* = *estoy* | *soy* | *tengo* | *hay*
*Ese perro ___ malo: muerde a todo el mundo.* = *es* | *está* | *hay* | *tiene*
*El puente ___ construido en 1990 (voix passive).* = *fue* | *estuvo* | *era* | *ha estado*
*La puerta ___ abierta (résultat).* = *está* | *es* | *hay* | *fue*
*La película ___ aburrida (le film est ennuyeux).* = *es* | *está* | *hay* | *tiene*
*Los niños ___ aburridos (ils s'ennuient).* = *están* | *son* | *hay* | *tienen*
*El concierto ___ en el estadio (événement).* = *es* | *está* | *hay* | *tiene*
*Mi abuela ___ muy joven para su edad (elle paraît).* = *está* | *es* | *hay* | *tiene*
""")
mcq("gra", "Traduire « devenir » : ponerse (changement passager : ponerse rojo), volverse (changement durable : volverse loco), hacerse (par effort : hacerse rico), llegar a ser (aboutissement), convertirse en (transformation).", """
*Cuando habla en público, ___ rojo.* = *se pone* | *se vuelve* | *se hace* | *llega a ser*
*Después de años de trabajo, ___ rico.* = *se hizo* | *se puso* | *se volvió* | *se convirtió*
*La rana ___ en príncipe.* = *se convirtió* | *se puso* | *se hizo* | *llegó*
*Con tanto ruido, me voy a ___ loco.* = *volver* | *poner* | *hacer* | *convertir*
*Tras muchos esfuerzos, ___ presidente del país.* = *llegó a ser* | *se puso* | *se volvió* | *se convirtió*
*Al oír la noticia, ___ muy triste.* = *se puso* | *se hizo* | *llegó a ser* | *se convirtió en*
""")
mcq("gra", "La traduction de « on » : se + verbe (Se habla español), uno (Uno nunca sabe), 3e pers. du pluriel (Dicen que...), nosotros, tú (générique).", """
*« On parle espagnol » se traduit par :* = *Se habla español* | *Uno habla español* | *Hablamos el español* | *Habla español*
*« On dit qu'il va pleuvoir » se traduit par :* = *Dicen que va a llover* | *Se dicen que va a llover* | *Uno dicen que va a llover* | *Decimos que va llover*
*« Ici, on vend des livres » :* = *Aquí se venden libros* | *Aquí se vende libros* | *Aquí uno vende libros* | *Aquí venden se libros*
*« On ne sait jamais » :* = *Uno nunca sabe* | *Se nunca sabe* | *Nunca se saben* | *Nadie sabe nunca*
*« On mange bien en Espagne » :* = *Se come bien en España* | *Se comen bien en España* | *Uno comen bien en España* | *Comemos bien España*
*« On frappe à la porte » :* = *Llaman a la puerta* | *Se llama la puerta* | *Uno llama la puerta* | *Llama a la puerta se*
""")
accents("fon", "Accentuation (révision) : les monosyllabes ne portent pas d'accent écrit (fue, dio, vio) sauf accent diacritique ; esdrújulos toujours accentués.", 130)
mcq("fon", "Les signes de ponctuation et la typographie espagnole : ¿...? et ¡...! ouvrent et ferment ; pas de majuscule aux jours, mois, langues et nationalités.", """
Quelle phrase est correctement écrite ? = *¿Dónde vives?* | *Dónde vives?* | *¿Donde vives?* | *¿Dónde vives¿*
Quelle phrase est correctement écrite ? (nationalité) = *Soy francés.* | *Soy Francés.* | *Soy frances.* | *Soy Francès.*
Quelle phrase est correctement écrite ? (mois) = *Nací en marzo.* | *Nací en Marzo.* | *Naci en marzo.* | *Nací en mazo.*
Quelle phrase est correctement écrite ? (exclamation) = *¡Qué bonito!* | *Qué bonito!* | *¡Que bonito!* | *¡Qué bonito¡*
Quelle phrase est correctement écrite ? (langue) = *Hablo inglés y alemán.* | *Hablo Inglés y Alemán.* | *Hablo ingles y aleman.* | *Hablo inglès y alemàn.*
Quelle forme porte un accent écrit ? = *fácil* | *facil* (sans accent) | *fàcil* | *facíl*
Quel verbe au passé simple ne prend PAS d'accent écrit ? = *fue* | *habló* | *comió* | *salí*
Laquelle de ces formes est correcte ? = *dio* | *dió* | *díó* | *diò*
""")
flush({})
exec(open("/home/claude/spread.py").read())
for _t in TYPES: _t[2][:] = [(q[0].replace("___", r"\_\_\_\_"),) + tuple(q[1:]) for q in _t[2]]
