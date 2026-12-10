import os as _o
SK = "".join(open(R + "/sources/" + p).read() for p in ["espagnol1/items1.py", "espagnol1BO/items.py"] if _o.path.exists(R + "/sources/" + p))
vocab("ide", "Identités et échanges : la identidad, el mestizaje, las raíces, el intercambio ; pertenecer a, sentirse de.", """
las raíces = les racines
pertenecer a = appartenir à
el sentimiento de pertenencia = le sentiment d'appartenance
la identidad cultural = l'identité culturelle
la identidad nacional = l'identité nationale
el bilingüismo = le bilinguisme
bilingüe = bilingue
la lengua materna = la langue maternelle
el acento = l'accent
el intercambio cultural = l'échange culturel
la globalización = la mondialisation
el turismo responsable = le tourisme responsable
el viajero = le voyageur
el programa Erasmus = le programme Erasmus
el choque cultural = le choc culturel
adaptarse = s'adapter
el mestizo = le métis
el criollo = le créole (descendant d'Européens né en Amérique)
el hispanohablante = l'hispanophone
la hispanidad = l'hispanité
el latino = le Latino
la frontera cultural = la frontière culturelle
el puente entre culturas = le pont entre les cultures
la mezcla = le mélange
el arraigo = l'enracinement
""", SK)
fiche("ide", "Identités et échanges : l'espagnol dans le monde.", ["Quel chiffre ou quel fait caractérise {n} ?", "Où se trouve ou s'applique {n} ?", "Quelle institution ou quel acteur est lié à {n} ?"], """
l'espagnol langue maternelle | environ 500 millions de locuteurs natifs | dans 21 pays où il est officiel | la deuxième langue maternelle du monde
le Mexique hispanophone | le premier pays hispanophone par la population | en Amérique du Nord | environ 130 millions d'habitants
les hispanophones des États-Unis | environ 40 millions de locuteurs natifs | aux États-Unis | le deuxième pays hispanophone après le Mexique
l'Institut Cervantes | l'institution qui diffuse l'espagnol | dans plus de 40 pays | créé en 1991
la RAE | la Real Academia Española | à Madrid | « Limpia, fija y da esplendor » (1713)
l'ASALE | l'association des académies de la langue espagnole | dans 23 pays | le Diccionario panhispánico de dudas
le DELE | le diplôme officiel d'espagnol langue étrangère | dans le monde entier | délivré par l'Institut Cervantes
le prix Cervantes | le plus grand prix littéraire hispanique | en Espagne (Alcalá de Henares) | remis chaque 23 avril
le 23 avril | le jour du livre | en Catalogne (Sant Jordi) | on offre une rose et un livre
le voseo | l'usage de vos au lieu de tú | en Argentine, en Uruguay et en Amérique centrale | « vos tenés » au lieu de « tú tienes »
""")
vocab("div", "Diversité et inclusion : la inclusión, la exclusión, la igualdad de oportunidades, la discapacidad, la accesibilidad, la minoría.", """
la inclusión = l'inclusion
la exclusión = l'exclusion
excluir = exclure
integrar = intégrer
la igualdad de oportunidades = l'égalité des chances
la discapacidad = le handicap
la persona con discapacidad = la personne handicapée
la accesibilidad = l'accessibilité
la silla de ruedas = le fauteuil roulant
la lengua de signos = la langue des signes
el braille = le braille
la minoría = la minorité
la mayoría = la majorité
la marginación = la marginalisation
marginado = marginalisé
el gueto = le ghetto
la xenofobia = la xénophobie
la homofobia = l'homophobie
la diversidad sexual = la diversité sexuelle
la paridad = la parité
el techo de cristal = le plafond de verre
la brecha salarial = l'écart de salaire
la convivencia pacífica = la coexistence pacifique
la mediación = la médiation
el respeto mutuo = le respect mutuel
""", SK)
fiche("div", "Diversité et inclusion dans le monde hispanique : repères.", ["Qu'est-ce que {n} ?", "Où et quand situer {n} ?", "Quel fait caractérise {n} ?"], """
le mariage homosexuel en Espagne | une loi d'égalité du mariage | Espagne, 2005 | l'un des premiers pays au monde
le mariage égalitaire en Argentine | une loi d'égalité du mariage | Argentine, 2010 | le premier pays d'Amérique latine
la ONCE | l'organisation nationale des aveugles | Espagne, 1938 | elle finance ses actions par une loterie
la loi espagnole sur la parité | une loi d'égalité femmes-hommes | Espagne, 2007 | des listes électorales équilibrées
la loi de quotas indigènes en Bolivie | une Constitution plurinationale | Bolivie, 2009 | 36 nations autochtones reconnues
la Constitution colombienne | une Constitution pluriethnique et multiculturelle | Colombie, 1991 | elle reconnaît les langues autochtones
le peuple gitan en Espagne | la principale minorité ethnique du pays | Espagne, depuis le XVe siècle | environ 750 000 personnes
""")
vocab("art", "Art et pouvoir : el mecenas, la propaganda, la censura, el retrato oficial, el mural político ; glorificar, denunciar, criticar.", """
el mecenas = le mécène
el mecenazgo = le mécénat
la propaganda = la propagande
el poder = le pouvoir
el rey absoluto = le roi absolu
el retrato oficial = le portrait officiel
el retrato ecuestre = le portrait équestre
glorificar = glorifier
la sátira = la satire
la caricatura = la caricature
el artista comprometido = l'artiste engagé
el arte callejero = l'art de rue
el arte efímero = l'art éphémère
la obra censurada = l'œuvre censurée
el autoritarismo = l'autoritarisme
el régimen = le régime
el dictador = le dictateur
el culto a la personalidad = le culte de la personnalité
la estatua = la statue
el símbolo = le symbole
la bandera = le drapeau
el himno = l'hymne
el arte de la resistencia = l'art de la résistance
la contracultura = la contre-culture
""", SK)
fiche("art", "Art et pouvoir : œuvres et artistes.", ["Qui a réalisé {n} ?", "Quel pouvoir ou quel événement est représenté ou visé dans {n} ?", "Quel détail caractérise {n} ?"], """
*La familia de Carlos IV* | Francisco de Goya | la famille royale de Charles IV | un portrait sans flatterie de la cour
*Carlos V en Mühlberg* | Titien | l'empereur Charles Quint | un portrait équestre en armure
*El Conde-duque de Olivares a caballo* | Diego Velázquez | le favori de Philippe IV | une monture cabrée, symbole de pouvoir
*Guernica* | Pablo Picasso | le bombardement de 1937 | commandé pour le pavillon de la République à l'Exposition de Paris
*El hombre controlador del universo* | Diego Rivera | le capitalisme et la science moderne | une version d'une fresque détruite à New York
*La epopeya del pueblo mexicano* | Diego Rivera | l'histoire du Mexique | les fresques de l'escalier du Palais national
*Los fusilamientos del 3 de mayo* | Francisco de Goya | la répression napoléonienne de 1808 | un homme en chemise blanche, bras levés
*la Brigada Ramona Parra* | des muralistes chiliens | le soutien à Salvador Allende | des fresques militantes à Santiago
""", rev="Quelle œuvre a été réalisée par {v} ?")
vocab("sci", "Innovations scientifiques et responsabilité : la investigación, el descubrimiento, la ética, la vacuna, la manipulación genética.", """
la investigación = la recherche
investigar = faire des recherches
el descubrimiento científico = la découverte scientifique
la ética = l'éthique
la bioética = la bioéthique
la vacuna = le vaccin
vacunar = vacciner
la enfermedad = la maladie
curar = guérir
el tratamiento = le traitement
la manipulación genética = la manipulation génétique
la clonación = le clonage
el trasplante = la greffe
el donante de órganos = le donneur d'organes
el ensayo clínico = l'essai clinique
la nanotecnología = les nanotechnologies
la exploración espacial = l'exploration spatiale
el telescopio = le télescope
el riesgo = le risque
el principio de precaución = le principe de précaution
la responsabilidad = la responsabilité
el avance tecnológico = l'avancée technologique
la desinformación científica = la désinformation scientifique
""", SK)
fiche("sci", "Scientifiques du monde hispanique.", ["Qui était ou qui est {n} ?", "Quel domaine est associé à {n} ?", "Quel fait ou quelle distinction caractérise {n} ?"], """
Santiago Ramón y Cajal | un médecin espagnol | les neurosciences | prix Nobel de médecine 1906 pour ses travaux sur le neurone
Severo Ochoa | un biochimiste espagnol | la biologie moléculaire | prix Nobel de médecine 1959
Margarita Salas | une biochimiste espagnole | la biologie moléculaire | l'ADN polymérase du virus phi29
Bernardo Houssay | un physiologiste argentin | l'endocrinologie | le premier Nobel scientifique d'Amérique latine (1947)
Luis Federico Leloir | un biochimiste argentin | le métabolisme des sucres | prix Nobel de chimie 1970
Mario Molina | un chimiste mexicain | la couche d'ozone | prix Nobel de chimie 1995
César Milstein | un biochimiste argentin | les anticorps monoclonaux | prix Nobel de médecine 1984
Francisco Mojica | un microbiologiste espagnol | la génétique | ses travaux à l'origine de CRISPR
Manuel Patarroyo | un immunologue colombien | les vaccins | un vaccin synthétique contre le paludisme
Isabel Zendal | une infirmière espagnole | la santé publique | l'expédition de la vaccine contre la variole (1803)
Leonardo Torres Quevedo | un ingénieur espagnol | l'automatique | le Télékino, l'une des premières télécommandes (1903)
""")
vocab("nat", "L'être humain et la nature : el paisaje, el ecosistema, la especie, el equilibrio ; proteger, explotar, respetar la naturaleza.", """
el ecosistema = l'écosystème
la especie = l'espèce
el equilibrio = l'équilibre
explotar = exploiter
la explotación minera = l'exploitation minière
el recurso natural = la ressource naturelle
la fauna = la faune
la flora = la flore
el parque nacional = le parc national
la reserva natural = la réserve naturelle
el glaciar = le glacier
el volcán activo = le volcan actif
el terremoto = le tremblement de terre
la inundación = l'inondation
el huracán = l'ouragan
la Pachamama = la Terre-Mère (Andes)
el campesino = le paysan
la agricultura ecológica = l'agriculture biologique
el monocultivo = la monoculture
la ganadería = l'élevage
el pesticida = le pesticide
la tala de árboles = l'abattage d'arbres
el pulmón del planeta = le poumon de la planète
el agua potable = l'eau potable
""", SK)
fiche("nat", "Espaces naturels du monde hispanique.", ["Où se trouve {n} ?", "Qu'est-ce que {n} ?", "Quel fait caractérise {n} ?"], """
les îles Galápagos | en Équateur | un archipel volcanique du Pacifique | elles ont inspiré la théorie de Darwin
le Perito Moreno | en Argentine (Patagonie) | un glacier | l'un des rares glaciers stables
le désert d'Atacama | au Chili | un désert | l'un des lieux les plus secs du monde
le salar d'Uyuni | en Bolivie | le plus grand désert de sel du monde | une réserve de lithium
le lac Titicaca | entre le Pérou et la Bolivie | un lac d'altitude | le plus haut lac navigable du monde
l'Aconcagua | en Argentine | une montagne | le plus haut sommet d'Amérique (6 961 m)
les chutes d'Iguazú | entre l'Argentine et le Brésil | un ensemble de cascades | environ 275 chutes
le parc national Torres del Paine | au Chili | un parc de montagnes | les tours de granit
le Teide | à Tenerife (Canaries) | un volcan | le plus haut sommet d'Espagne (3 715 m)
les Picos de Europa | dans le nord de l'Espagne | un massif calcaire | le premier parc national d'Espagne (1918)
la forêt de Monteverde | au Costa Rica | une forêt de nuages | une biodiversité exceptionnelle
""")
vocab("and", "L'espace andin : la cordillera, el altiplano, la llama, la alpaca, el quechua, el aimara ; el mal de altura (soroche).", """
la cordillera = la cordillère
el altiplano = le haut plateau
la llama = le lama
la alpaca = l'alpaga
la vicuña = la vigogne
el cóndor = le condor
la quinua = le quinoa
la papa = la pomme de terre (Amérique)
la hoja de coca = la feuille de coca
el mate de coca = l'infusion de coca
el soroche = le mal des montagnes
el poncho = le poncho
el charango = le charango (petite guitare andine)
la quena = la flûte andine
el ayllu = la communauté andine (ayllu)
la terraza de cultivo = la terrasse de culture
el camino inca = le chemin inca
el inca = l'Inca
el imperio = l'empire
el quipu = le quipu (cordelettes à nœuds)
el Tahuantinsuyo = l'Empire inca
la minería = l'industrie minière
""", SK)
fiche("and", "L'espace andin : lieux et repères.", ["Où se trouve {n} ?", "Qu'est-ce que {n} ?", "Quel fait caractérise {n} ?"], """
le Machu Picchu | au Pérou | une cité inca | redécouverte par Hiram Bingham en 1911
Cuzco | au Pérou | l'ancienne capitale de l'Empire inca | le « nombril du monde » en quechua
Tiwanaku | en Bolivie | un site préinca | la porte du Soleil
la Paz | en Bolivie | le siège du gouvernement | à environ 3 600 m d'altitude
Quito | en Équateur | une capitale andine | presque sur la ligne de l'équateur
Potosí | en Bolivie | une ville minière | le Cerro Rico et ses mines d'argent
les lignes de Nazca | au Pérou | des géoglyphes | visibles seulement depuis le ciel
l'Inti Raymi | à Cuzco | la fête du Soleil | célébrée au solstice de juin
Túpac Amaru II | au Pérou | un chef de rébellion indigène | soulèvement contre les Espagnols en 1780
Atahualpa | au Pérou | le dernier empereur inca | exécuté par Pizarro en 1533
Simón Bolívar | du Venezuela à la Bolivie | le Libertador | la Bolivie porte son nom
""")
conj("gra", "Subjonctif imparfait (révision 1re) : formes en -ra et en -se (tuviera / tuviese).", "simp",
 "hablar trabajar estudiar comer beber vivir escribir tener hacer decir ser ir estar poder querer saber poner venir dar ver".split())
conj("gra", "Subjonctif imparfait en -se : hablase, comiese, tuviese (même valeur que la forme en -ra).", "simp2",
 "cantar llegar aprender salir tener hacer decir ser ir poder querer venir".split(), tag="se")
conj("gra", "Plus-que-parfait (révision).", "pqp",
 "hablar comer vivir hacer decir ver escribir volver poner abrir romper ir ser estar".split())
conj("gra", "Conditionnel passé : habría + participe (habría venido) ; il exprime un regret ou une hypothèse non réalisée dans le passé.", "condp",
 "llegar salir venir hacer decir ver poner tener volver escribir romper abrir".split(), tag="1")
conj("gra", "Futur (révision) : probabilité (¿Dónde estará?) et futur.", "fut",
 "estar tener haber poner salir venir hacer decir querer poder saber caber".split(), tag="1")
conj("gra", "Subjonctif présent (révision) : après cuando, en cuanto, antes de que, para que, sin que, aunque (+ hypothèse).", "sprés",
 "llegar empezar elegir coger seguir pedir dormir sentir volver pensar conocer traducir haber ir ser saber".split(), tag="1")

vocab("gra", "Lexique : expressions idiomatiques (frases hechas) ; on ne les traduit jamais mot à mot.", """
tomar el pelo = faire marcher quelqu'un
estar en las nubes = être dans la lune
ser pan comido = être simple comme bonjour
costar un ojo de la cara = coûter les yeux de la tête
meter la pata = faire une gaffe
echar una mano = donner un coup de main
no tener pelos en la lengua = ne pas mâcher ses mots
estar hecho polvo = être épuisé
dar en el clavo = mettre dans le mille
ponerse las pilas = se mettre au travail sérieusement
ser uña y carne = être inséparables
tirar la toalla = jeter l'éponge
hacer la vista gorda = fermer les yeux (faire semblant de ne pas voir)
no pegar ojo = ne pas fermer l'œil de la nuit
dormir como un tronco = dormir comme une souche
llover a cántaros = pleuvoir des cordes
tener mala pata = ne pas avoir de chance
pedir peras al olmo = demander l'impossible
quedarse de piedra = être stupéfait
ir al grano = aller droit au but
hablar por los codos = être un moulin à paroles
estar sin blanca = être fauché
buscarle tres pies al gato = chercher la petite bête
la gota que colma el vaso = la goutte d'eau qui fait déborder le vase
en un abrir y cerrar de ojos = en un clin d'œil
""")
vocab("gra", "Lexique : les connecteurs logiques pour argumenter (sin embargo, por lo tanto, además, aunque, en cambio).", """
sin embargo = cependant
por lo tanto = par conséquent
además = de plus
en cambio = en revanche
aunque = bien que, même si
a pesar de = malgré
por eso = c'est pourquoi
es decir = c'est-à-dire
por un lado = d'un côté
por otro lado = d'un autre côté
en primer lugar = en premier lieu
por último = enfin
en conclusión = en conclusion
ya que = puisque
puesto que = étant donné que
mientras que = tandis que
sino = mais (après une négation)
no obstante = néanmoins
de hecho = en fait
a menudo = souvent
a veces = parfois
en cuanto a = quant à
según = selon
o sea = autrement dit
sobre todo = surtout
""")
conj("gra", "Pretérito indefinido (révision 1re) : réguliers et irréguliers.", "indef",
 "llegar buscar sacar pagar empezar explicar practicar leer creer oír construir destruir incluir dar ver ir ser estar andar caber".split(), tag="1")
conj("gra", "Pretérito imperfecto (révision 1re).", "imp",
 "ser ir ver haber estar tener llevar vivir querer creer".split(), tag="1")
conj("gra", "Pretérito perfecto (révision 1re).", "pc",
 "decir hacer ver poner volver escribir abrir romper descubrir resolver".split(), tag="1")
conj("gra", "Présent : verbes à diphtongue, affaiblissement et verbes en -uir, -cer, -ger (révision 1re).", "pres",
 "elegir corregir conseguir reír sonreír medir oler mover devolver encender negar probar mostrar colgar incluir".split(), tag="1")
conj("gra", "Subjonctif présent (révision 1re) : verbes à changement orthographique (llegue, empiece, coja, siga, saque).", "sprés",
 "pagar buscar sacar practicar empezar coger escoger exigir dirigir distinguir enviar continuar reunir oler reír".split(), tag="1b")
conj("gra", "Futur (révision 1re).", "fut",
 "proponer mantener obtener detener componer devolver resolver construir convertir reducir".replace("detener ","").replace("componer ","").split(), tag="1b")
vocab("ide", "Les échanges : viajar al extranjero, la estancia, el intercambio, el idioma ; enriquecerse.", """
la estancia = le séjour
el viaje de intercambio = le voyage d'échange
enriquecerse = s'enrichir
el enriquecimiento = l'enrichissement
la acogida familiar = l'accueil en famille
el anfitrión = l'hôte (qui reçoit)
el huésped = l'hôte (qui est reçu)
la convivencia = la vie en commun
la nacionalidad doble = la double nationalité
el emigrante retornado = l'émigré de retour
la lengua extranjera = la langue étrangère
el préstamo lingüístico = l'emprunt linguistique
el anglicismo = l'anglicisme
la traducción = la traduction
el traductor automático = le traducteur automatique
la tradición = la tradition
el folclore = le folklore
la fiesta popular = la fête populaire
""", SK)
vocab("div", "Combattre les discriminations : luchar contra, denunciar, sensibilizar, la campaña de sensibilización, el colectivo.", """
sensibilizar = sensibiliser
la campaña de sensibilización = la campagne de sensibilisation
el colectivo = le collectif
la asociación = l'association
el estigma = la stigmatisation
el insulto = l'insulte
el odio = la haine
el delito de odio = le crime de haine
la víctima de discriminación = la victime de discrimination
la ley de igualdad = la loi d'égalité
el derecho al voto = le droit de vote
el sufragio femenino = le suffrage féminin
la cuota = le quota
la persona mayor = la personne âgée
el pueblo indígena = le peuple autochtone
la lengua indígena = la langue autochtone
el refugio = le refuge
la ayuda humanitaria = l'aide humanitaire
""", SK)
vocab("art", "Analyser une œuvre : el primer plano, el fondo, la composición, la luz, el claroscuro, la perspectiva ; el pintor de cámara.", """
la composición = la composition
la luz = la lumière
el claroscuro = le clair-obscur
la perspectiva = la perspective
el punto de fuga = le point de fuite
el pintor de cámara = le peintre de la cour
la pincelada = le coup de pinceau
el óleo = la peinture à l'huile
el fresco = la fresque
la acuarela = l'aquarelle
el boceto = l'esquisse
el bodegón = la nature morte
la alegoría = l'allégorie
el retrato de corte = le portrait de cour
el museo del Prado = le musée du Prado
la obra de arte = l'œuvre d'art
el coleccionista = le collectionneur
la subasta = la vente aux enchères
""", SK)
vocab("sci", "La santé et la médecine : la salud, el hospital, el cirujano, la pandemia ; la esperanza de vida, prevenir.", """
la salud = la santé
la sanidad pública = la santé publique
el cirujano = le chirurgien
la cirugía = la chirurgie
la pandemia = la pandémie
el contagio = la contagion
la mascarilla = le masque (sanitaire)
el confinamiento = le confinement
prevenir = prévenir
la prevención = la prévention
la esperanza de vida = l'espérance de vie
el medicamento = le médicament
la receta médica = l'ordonnance
el virus = le virus
la bacteria = la bactérie
el antibiótico = l'antibiotique
la célula = la cellule
el ADN = l'ADN
el gen = le gène
""", SK)
vocab("nat", "Les catastrophes et la protection de la nature : el incendio, la sequía, la erosión, la contaminación ; la reforestación.", """
la reforestación = le reboisement
la erosión = l'érosion
la desertificación = la désertification
el agujero de la capa de ozono = le trou dans la couche d'ozone
el océano = l'océan
el plástico de un solo uso = le plastique à usage unique
la marea negra = la marée noire
el vertido = le déversement (de produits polluants)
el arrecife de coral = le récif corallien
el pescador = le pêcheur
la pesca sostenible = la pêche durable
el oso pardo = l'ours brun
el lince ibérico = le lynx ibérique
el águila = l'aigle
la ballena = la baleine
la tortuga marina = la tortue marine
el jaguar = le jaguar
el colibrí = le colibri
""", SK)
vocab("and", "Les Andes aujourd'hui : la ciudad andina, la mina, el agua, el turismo ; los pueblos originarios, la Pachamama.", """
los pueblos originarios = les peuples autochtones
la comunidad campesina = la communauté paysanne
el tejido andino = le tissage andin
el aguayo = le tissu andin coloré
la pollera = la jupe des femmes andines
la chola = la femme aymara urbaine (chola)
el bombín = le chapeau melon
el teleférico = le téléphérique
la minería ilegal = l'exploitation minière illégale
el estaño = l'étain
el cobre = le cuivre
el litio = le lithium
el ceviche = le ceviche
el cuy = le cochon d'Inde (plat andin)
la papa nativa = la pomme de terre locale
el chuño = la pomme de terre déshydratée
la tierra = la terre
""", SK)
fiche("art", "Le pouvoir mis en scène : monuments et symboles.", ["Où se trouve {n} ?", "Qui a fait construire ou réaliser {n} ?", "Quel message ou quel fait est associé à {n} ?"], """
le monastère de l'Escurial | près de Madrid | Philippe II | un palais-monastère, symbole de la monarchie catholique
le Valle de Cuelgamuros (ancien Valle de los Caídos) | dans la sierra de Guadarrama | Franco | un monument franquiste transformé en lieu de mémoire
le Palais royal de Madrid | à Madrid | Philippe V | la résidence officielle du roi d'Espagne
le Palais national de Mexico | à Mexico | les vice-rois puis la République | les fresques de Diego Rivera
la Casa Rosada | à Buenos Aires | la présidence argentine | le balcon d'Eva Perón
le palais de La Moneda | à Santiago du Chili | la présidence chilienne | bombardé lors du coup d'État de 1973
l'Arc de la Victoire de Madrid | à Madrid (Moncloa) | le régime franquiste | il célèbre la victoire de 1939
la place de la Révolution | à La Havane | le régime castriste | le portrait du Che sur un ministère
""")

mcq("gra", "Si + subjonctif imparfait → conditionnel (hypothèse) ; si + subjonctif plus-que-parfait → conditionnel passé (irréel du passé).", """
*Si ___ más tiempo, aprendería a tocar la guitarra.* = *tuviera* | *tengo* | *tendría* | *tenga*
*Si hubiera estudiado, ___ el examen.* = *habría aprobado* | *aprobaría* | *hubiera aprobar* | *he aprobado*
*Si ___ rico, viajaría por toda América.* = *fuera* | *sería* | *sea* | *era*
*Si me ___ llamado, habría venido.* = *hubieras* | *habrías* | *has* | *hayas*
*Si llueve mañana, ___ en casa.* = *nos quedaremos* | *nos quedaríamos* | *nos quedáramos* | *nos quedemos*
*Si ___ (tú) la verdad, no estarías aquí.* = *supieras* | *sabrías* | *sepas* | *sabías*
*Si hubiéramos salido antes, no ___ el tren.* = *habríamos perdido* | *perderíamos* | *hubiéramos perder* | *perdemos*
*Te lo diría si lo ___.* = *supiera* | *sabría* | *sé* | *sepa*
""")
mcq("gra", "Le discours indirect : Dice que + même temps ; Dijo que + concordance (présent → imparfait, futur → conditionnel, impératif → subjonctif imparfait).", """
*« Tengo hambre. » → Dijo que ___ hambre.* = *tenía* | *tiene* | *tuviera* | *tendría*
*« Vendré mañana. » → Dijo que ___ al día siguiente.* = *vendría* | *vendrá* | *viniera* | *venía*
*« Cierra la puerta. » → Me pidió que ___ la puerta.* = *cerrara* | *cierre* | *cerraba* | *cerraría*
*« He terminado. » → Dijo que ___ terminado.* = *había* | *ha* | *hubiera* | *habría*
*« Estoy cansado. » → Dice que ___ cansado.* = *está* | *estaba* | *esté* | *estuviera*
*« ¿Dónde vives? » → Me preguntó dónde ___.* = *vivía* | *vivo* | *viviera* | *viviría*
""")
mcq("gra", "Lexique : faux amis espagnol-français.", """
*embarazada* signifie : = enceinte | embarrassée | embrassée | gênante
*constipado* signifie : = enrhumé | constipé | constant | compliqué
*la carpeta* signifie : = la chemise (classeur) | la carpette | le tapis | la carpe
*exquisito* signifie : = délicieux | exquis (au sens de raffiné seulement) | exigeant | exclusif
*el éxito* signifie : = le succès | la sortie | l'exit | l'excès
*la salida* signifie : = la sortie | la salade | la saleté | la salle
*la oficina* signifie : = le bureau | l'officine | l'office religieux | l'atelier
*largo* signifie : = long | large | lourd | lent
*el cuadro* signifie : = le tableau | le cadre (seulement) | le carré | le quart
*la firma* signifie : = la signature | la firme | la ferme | la fermeté
*molestar* signifie : = déranger | molester | mollir | moquer
*el polvo* signifie : = la poussière | le poulpe | le poulet | la poudre à canon
""")
accents("fon", "Accentuation (révision) : règle des mots aigus, graves et esdrújulos ; accent sur les formes verbales avec enclitiques (dímelo, dándole).", 130)
mcq("fon", "Accent sur les formes avec pronoms enclitiques : l'ajout de syllabes peut rendre le mot esdrújulo → accent écrit (da → dame → dámelo ; mira → mírame).", """
Quelle forme est correcte ? (donne-le-moi) = *dámelo* | *damelo* | *dameló* | *dámeló*
Quelle forme est correcte ? (regarde-moi) = *mírame* | *mirame* | *miráme* | *mìrame*
Quelle forme est correcte ? (en le lui donnant) = *dándoselo* | *dandoselo* | *dandóselo* | *dándoseló*
Quelle forme est correcte ? (dis-le-moi) = *dímelo* | *dimelo* | *dimeló* | *dimélo*
Quelle forme est correcte ? (lève-toi) = *levántate* | *levantate* | *levantáte* | *lévantate*
Quelle forme est correcte ? (pour le leur expliquer) = *para explicárselo* | *para explicarselo* | *para explicarseló* | *para éxplicarselo*
Quelle forme est correcte ? (assieds-toi) = *siéntate* | *sientate* | *sientáte* | *siéntaté*
Quelle forme est correcte ? (en le lisant) = *leyéndolo* | *leyendolo* | *leyendóle* | *leyendoló*
""")
flush({})
exec(open("/home/claude/spread.py").read())
for _t in TYPES: _t[2][:] = [(q[0].replace("___", r"\_\_\_\_"),) + tuple(q[1:]) for q in _t[2]]
