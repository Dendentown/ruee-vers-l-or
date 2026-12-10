SK = open(R + "/sources/espagnol4/items4.py").read() + open(R + "/sources/espagnol4BO/items.py").read()
vocab("spo", "Le sport : practicar un deporte, entrenarse, marcar un gol, ganar / perder / empatar ; el estadio, la afición (les supporters).", """
entrenarse = s'entraîner
el entrenamiento = l'entraînement
marcar un gol = marquer un but
empatar = faire match nul
el empate = le match nul
la victoria = la victoire
la derrota = la défaite
la afición = les supporters
el aficionado = le supporter
el estadio = le stade
la camiseta del equipo = le maillot de l'équipe
la medalla = la médaille
la copa = la coupe
el campeonato = le championnat
la competición = la compétition
el récord = le record
el deportista = le sportif
el esfuerzo = l'effort
la carrera de relevos = la course de relais
el salto de longitud = le saut en longueur
el lanzamiento = le lancer
la raqueta = la raquette
la red = le filet
el surf = le surf
la vela = la voile
el esquí = le ski
el boxeo = la boxe
el atletismo = l'athlétisme
el árbitro asistente = l'arbitre assistant
el silbato = le sifflet
la tarjeta roja = le carton rouge
el juego limpio = le fair-play
el dopaje = le dopage
la igualdad = l'égalité
""", SK)
fiche("spo", "Le sport dans le monde hispanique : figures et événements.", ["Qui est ou qu'est-ce que {n} ?", "À quel pays est associé(e) {n} ?", "Quel fait caractérise {n} ?"], """
Alexia Putellas | une footballeuse | l'Espagne | deux Ballons d'or (2021 et 2022)
la Roja | le surnom de l'équipe d'Espagne de football | l'Espagne | championne du monde en 2010
Diego Maradona | un footballeur | l'Argentine | la « main de Dieu » en 1986
Carolina Marín | une joueuse de badminton | l'Espagne | championne olympique en 2016
Carlos Alcaraz | un joueur de tennis | l'Espagne | numéro un mondial à 19 ans
Pau Gasol | un joueur de basket | l'Espagne | deux titres NBA avec les Lakers
Miguel Induráin | un cycliste | l'Espagne | cinq Tours de France consécutifs (1991-1995)
Teresa Perales | une nageuse paralympique | l'Espagne | plus de 25 médailles paralympiques
Mireia Belmonte | une nageuse | l'Espagne | championne olympique du 200 m papillon en 2016
les Jeux olympiques de Barcelone | les JO d'été de 1992 | l'Espagne | ils ont transformé le front de mer de la ville
le Mondial 1978 | la Coupe du monde de football | l'Argentine | joué sous la dictature militaire
la Vuelta | le tour cycliste | l'Espagne | une course à étapes de trois semaines
la Copa América | le championnat de football des nations | l'Amérique du Sud | la plus ancienne compétition de sélections
""")
vocab("voy", "Voyager : hacer la maleta, coger el tren (en Espagne), sacar un billete, reservar una habitación ; el viaje de ida y vuelta.", """
hacer la maleta = faire sa valise
reservar = réserver
el alojamiento = l'hébergement
el albergue = l'auberge
la habitación doble = la chambre double
la recepción = la réception
el equipaje = les bagages
la mochila de viaje = le sac à dos
el billete de ida y vuelta = le billet aller-retour
el andén = le quai
la vía = la voie
el retraso = le retard
el vuelo = le vol
despegar = décoller
aterrizar = atterrir
la tarjeta de embarque = la carte d'embarquement
la aduana = la douane
el guía = le guide
la excursión en barco = l'excursion en bateau
la brújula = la boussole
el explorador = l'explorateur
la expedición = l'expédition
descubrir = découvrir
la ruta = l'itinéraire
el paisaje = le paysage
la costa = la côte
el puerto = le port
la selva tropical = la forêt tropicale
la tienda de campaña = la tente
el saco de dormir = le sac de couchage
el recuerdo = le souvenir
la postal = la carte postale
""", SK)
fiche("voy", "Voyages et explorations : de grands voyageurs.", ["Qui était {n} ?", "Quand a eu lieu le voyage le plus célèbre de {n} ?", "Quel fait est associé à {n} ?"], """
Christophe Colomb | un navigateur génois au service de la Castille | 1492 | il atteint les Antilles le 12 octobre
Fernand de Magellan | un navigateur portugais au service de l'Espagne | 1519-1521 | le détroit qui porte son nom
Juan Sebastián Elcano | un navigateur basque | 1522 | il achève le premier tour du monde
Vasco Núñez de Balboa | un conquistador | 1513 | il voit le premier l'océan Pacifique depuis l'Amérique
Álvar Núñez Cabeza de Vaca | un explorateur espagnol | 1528-1536 | il traverse à pied le sud de l'Amérique du Nord
Francisco de Orellana | un explorateur espagnol | 1542 | la première descente de l'Amazone
Alexander von Humboldt | un naturaliste allemand | 1799-1804 | l'exploration scientifique de l'Amérique hispanique
Ernesto « Che » Guevara | un révolutionnaire argentin | 1952 | un voyage à moto à travers l'Amérique du Sud
Ibn Battuta | un voyageur marocain | XIVe siècle | il est passé par al-Andalus
""", rev="Qui a voyagé en {v} ?")
fiche("voy", "Le Camino de Santiago et les voyages en Espagne.", ["Qu'est-ce que {n} ?", "Où se trouve {n} ?", "Quel détail caractérise {n} ?"], """
le Chemin de Saint-Jacques | un pèlerinage | il mène à Saint-Jacques-de-Compostelle (Galice) | la coquille Saint-Jacques en est le symbole
la Credencial | le passeport du pèlerin | sur le Chemin de Saint-Jacques | on la fait tamponner à chaque étape
la Compostela | le certificat de pèlerinage | à Saint-Jacques-de-Compostelle | il faut avoir marché au moins 100 km
el AVE | le train à grande vitesse espagnol | en Espagne | le premier trajet Madrid-Séville en 1992
los Paradores | des hôtels publics dans des monuments | dans toute l'Espagne | souvent des châteaux ou monastères
las islas Canarias | un archipel espagnol | dans l'océan Atlantique, près de l'Afrique | le Teide, plus haut sommet d'Espagne
las islas Baleares | un archipel espagnol | en Méditerranée | Majorque, Minorque, Ibiza
Ceuta y Melilla | deux villes autonomes espagnoles | sur la côte nord de l'Afrique | frontalières du Maroc
""")
vocab("vil", "La ville et le quartier : el centro, las afueras (la banlieue), el barrio ; hay mucho tráfico ; se puede + infinitif.", """
el centro = le centre-ville
las afueras = la banlieue
el ayuntamiento = la mairie
la acera = le trottoir
el semáforo = le feu de circulation
el paso de peatones = le passage piéton
el atasco = l'embouteillage
el tráfico = la circulation
la contaminación = la pollution
el ruido = le bruit
el rascacielos = le gratte-ciel
el edificio = l'immeuble
el carril bici = la piste cyclable
el metro = le métro
la parada de autobús = l'arrêt de bus
el parque = le parc
la fuente = la fontaine
el puente = le pont
la iglesia = l'église
el hospital = l'hôpital
la comisaría = le commissariat
la panadería = la boulangerie
la carnicería = la boucherie
la frutería = le marchand de fruits
la farmacia = la pharmacie
el centro comercial = le centre commercial
el polideportivo = le complexe sportif
el vecindario = le voisinage
la callejuela = la ruelle
el pueblo blanco = le village blanc
la zona peatonal = la zone piétonne
el habitante = l'habitant
""", SK)
fiche("vil", "Villes du monde hispanique.", ["Dans quel pays se trouve {n} ?", "Quel monument ou quel quartier est associé à {n} ?", "Quel trait caractérise {n} ?"], """
Barcelone | l'Espagne | la Sagrada Família | la capitale de la Catalogne
Valence | l'Espagne | la Cité des arts et des sciences | la paella et les Fallas
Bilbao | l'Espagne | le musée Guggenheim | une ville industrielle reconvertie
Saint-Jacques-de-Compostelle | l'Espagne | la cathédrale | le terme du pèlerinage
Tolède | l'Espagne | l'Alcázar | la « ville des trois cultures »
Salamanque | l'Espagne | la Plaza Mayor | l'une des plus anciennes universités d'Europe
Cuzco | le Pérou | la Plaza de Armas | l'ancienne capitale des Incas
La Paz | la Bolivie | le téléphérique Mi Teleférico | le siège du gouvernement le plus haut du monde
Medellín | la Colombie | les escalators de la Comuna 13 | une ville transformée par l'urbanisme social
Carthagène des Indes | la Colombie | la ville fortifiée | un port colonial des Caraïbes
Valparaíso | le Chili | les ascenseurs funiculaires | une ville colorée sur des collines
Montevideo | l'Uruguay | la Rambla | une capitale sur le Río de la Plata
Ushuaïa | l'Argentine | le canal Beagle | « la ville du bout du monde »
""")
vocab("inv", "Inventer, innover, créer : inventar, crear, diseñar ; el invento (l'invention), el inventor ; la tecnología.", """
el invento = l'invention
el inventor = l'inventeur
inventar = inventer
crear = créer
diseñar = concevoir
fabricar = fabriquer
el diseño = le design
la máquina = la machine
el aparato = l'appareil
el ordenador = l'ordinateur
el móvil = le téléphone portable
la pantalla = l'écran
el teclado = le clavier
la aplicación = l'application
el cargador = le chargeur
la batería = la batterie
el enchufe = la prise électrique
la red social = le réseau social
la contraseña = le mot de passe
descargar = télécharger
el científico = le scientifique
el laboratorio = le laboratoire
el experimento = l'expérience scientifique
la impresora 3D = l'imprimante 3D
el avance = le progrès
la patente = le brevet
útil = utile
práctico = pratique
""", SK)
fiche("inv", "Inventions et inventeurs du monde hispanique.", ["Qu'est-ce que {n} ?", "Qui a inventé {n} ?", "Quand date {n} ?"], """
*la fregona* | un balai à frange essoreur | Manuel Jalón | 1956
*el chupa chups* | une sucette avec un bâton | Enric Bernat | 1958
*el futbolín* | le baby-foot | Alejandro Finisterre (selon la tradition) | 1937
*el autogiro* | un aéronef à voilure tournante, ancêtre de l'hélicoptère | Juan de la Cierva | 1923
*el submarino Peral* | un sous-marin électrique | Isaac Peral | 1888
*el Talgo* | un train articulé léger | Alejandro Goicoechea | 1942
*el traje espacial* (escafandra estratonáutica) | un scaphandre pour la haute altitude | Emilio Herrera | 1935
*la televisión en color* (système de Guillermo González Camarena) | un procédé de télévision couleur | Guillermo González Camarena | 1940
*el bolígrafo moderno* | le stylo à bille | Ladislao Biro (Hongrois installé en Argentine) | 1938
*el bypass coronario* | le pontage coronarien | René Favaloro | 1967
""", rev="Qu'est-ce qui date de {v} ?")
vocab("lan", "Langages artistiques : el cuadro (le tableau), el pintor, el mural, la escultura ; en primer plano, al fondo.", """
el cuadro = le tableau
el pintor = le peintre
la pintura = la peinture
el mural = la fresque murale
el muralismo = le muralisme
la escultura = la sculpture
el retrato = le portrait
el autorretrato = l'autoportrait
el paisaje pintado = le paysage peint
en primer plano = au premier plan
al fondo = à l'arrière-plan
a la izquierda = à gauche
a la derecha = à droite
en el centro = au centre
los colores vivos = les couleurs vives
el pincel = le pinceau
el lienzo = la toile
la exposición = l'exposition
el grafiti = le graffiti
el cómic = la bande dessinée
la viñeta = la vignette
el bocadillo de cómic = la bulle de BD
el baile = la danse
el cantaor = le chanteur de flamenco
el poema = le poème
el verso = le vers
el escenario = la scène
el público = le public
""", SK)
fiche("lan", "Œuvres et artistes : peinture, musique, cinéma.", ["Qui a créé {n} ?", "Quel type d'œuvre est {n} ?", "Quel détail caractérise {n} ?"], """
*Las Meninas* | Diego Velázquez | un tableau | le peintre s'y représente lui-même
*Guernica* | Pablo Picasso | un tableau | il dénonce le bombardement de 1937
*El tres de mayo de 1808* | Francisco de Goya | un tableau | l'exécution de civils madrilènes par les soldats français
*La persistencia de la memoria* | Salvador Dalí | un tableau | des montres molles
*Las dos Fridas* | Frida Kahlo | un tableau | un double autoportrait
*El jardín de las delicias* | Jérôme Bosch (au Prado) | un triptyque | une œuvre conservée à Madrid
*la Sagrada Família* | Antoni Gaudí | une basilique | en construction depuis 1882
*Bodegón con limones* | Francisco de Zurbarán | une nature morte | des citrons, des oranges et une rose
*Volver* | Pedro Almodóvar | un film | avec Penélope Cruz (2006)
*El laberinto del fauno* | Guillermo del Toro | un film | un conte fantastique pendant le franquisme
*Despacito* | Luis Fonsi et Daddy Yankee | une chanson | l'une des vidéos les plus vues de YouTube
""", rev="Quelle œuvre a été créée par {v} ?")
fiche("and", "L'Andalousie : huit provinces, capitale Séville ; un héritage d'al-Andalus (711-1492).", ["Qu'est-ce que {n} ?", "Où se trouve {n} ?", "Quel détail caractérise {n} ?"], """
l'Alhambra | un palais et une forteresse nasride | à Grenade | la cour des Lions
la Mezquita | une ancienne grande mosquée devenue cathédrale | à Cordoue | une forêt de colonnes et d'arcs bicolores
la Giralda | le clocher de la cathédrale | à Séville | un ancien minaret almohade
l'Alcázar de Séville | un palais royal | à Séville | un exemple d'art mudéjar
Medina Azahara | une ville palatine califale | près de Cordoue | fondée par Abd al-Rahman III
le Generalife | des jardins et un palais | à Grenade, à côté de l'Alhambra | ses fontaines et canaux
Doñana | un parc national | dans les marais du Guadalquivir | un refuge pour les oiseaux migrateurs
la Sierra Nevada | une chaîne de montagnes | près de Grenade | le Mulhacén, point culminant de la péninsule
Cadix | une ville portuaire | sur l'Atlantique | l'une des plus anciennes villes d'Europe
Ronda | une ville perchée | dans la province de Malaga | le Puente Nuevo au-dessus d'une gorge
le Guadalquivir | un fleuve | il traverse Cordoue et Séville | navigable jusqu'à Séville
Almería | une province | à l'est de l'Andalousie | le désert de Tabernas et les serres
""")
vocab("and", "L'Andalousie : el flamenco, la feria, el patio, el olivo ; al-Andalus a laissé des mots arabes (aceite, azúcar, almohada).", """
el flamenco = le flamenco
el cante jondo = le chant profond (flamenco)
la guitarra flamenca = la guitare flamenca
el abanico = l'éventail
el traje de flamenca = la robe de flamenca
la caseta = la petite tente de la feria
el patio andaluz = le patio andalou
el azulejo = le carreau de faïence
el olivo = l'olivier
el aceite de oliva = l'huile d'olive
el naranjo = l'oranger
el gazpacho = la soupe froide de tomates
el salmorejo = la crème froide de tomate de Cordoue
la tapa = l'amuse-bouche (tapa)
el azúcar = le sucre (mot d'origine arabe)
la almohada = l'oreiller (mot d'origine arabe)
la aldea = le hameau (mot d'origine arabe)
el alcalde = le maire (mot d'origine arabe)
la convivencia = la coexistence
la mezquita = la mosquée
la sinagoga = la synagogue
el califato = le califat
""", SK)
conj("gra", "Pretérito indefinido régulier : -ar → é, aste, ó, amos, asteis, aron ; -er/-ir → í, iste, ió, imos, isteis, ieron (action passée et terminée : ayer, el año pasado).", "indef",
 "hablar trabajar estudiar cantar bailar escuchar mirar comprar cocinar viajar llegar tomar nadar ayudar visitar terminar ganar comer beber aprender correr vender vivir escribir abrir recibir subir decidir compartir".split())
conj("gra", "Pretérito indefinido irrégulier : fui (ser/ir), tuve, estuve, hice, dije, vine, puse, pude, quise, supe, anduve, traje ; sans accent écrit.", "indef",
 "ser ir tener estar hacer decir venir poner poder querer saber andar traer dar ver conducir".split(), tag="i")
conj("gra", "Pretérito indefinido : changements orthographiques et de radical (llegué, empecé, jugué ; leyó, oyó ; pidió, durmió, sintió).", "indef",
 "jugar empezar leer oír caer construir pedir dormir sentir seguir servir preferir".split(), tag="o")
conj("gra", "Pretérito perfecto : haber au présent (he, has, ha, hemos, habéis, han) + participe (-ado, -ido) ; participes irréguliers : hecho, dicho, visto, escrito, puesto, vuelto, abierto, roto.", "pc",
 "hablar comer vivir hacer decir ver escribir poner volver abrir romper descubrir viajar terminar leer".split())
conj("gra", "Pretérito imperfecto : -ar → aba, abas... ; -er/-ir → ía, ías... ; trois irréguliers : ser (era), ir (iba), ver (veía). Il décrit les habitudes passées.", "imp",
 "hablar jugar estudiar vivir tener comer ser ir ver hacer querer poder salir escribir trabajar".split())
conj("gra", "Présent : verbes à diphtongue et à affaiblissement (révision).", "pres",
 "encontrar recordar costar soñar despertar cerrar entender perder servir repetir vestir mentir".split(), tag="d4")
gerund("gra", "Estar + gérondif (action en cours) : -ar → -ando, -er/-ir → -iendo ; irréguliers : leyendo, durmiendo, diciendo, pidiendo, oyendo.",
 "hablar estudiar cocinar trabajar comer beber escribir vivir leer dormir decir pedir oír seguir sentir venir traer construir servir repetir".split())
mcq("gra", "L'obligation : tener que + infinitif (obligation personnelle), hay que + infinitif (obligation impersonnelle), deber + infinitif.", """
*Para aprobar, ___ estudiar mucho (on doit, impersonnel).* = *hay que* | *tiene que* | *hay* | *debe que*
*Mañana yo ___ levantarme temprano.* = *tengo que* | *hay que* | *debo de que* | *tengo de*
*Vosotros ___ hacer los deberes.* = *tenéis que* | *tienen que* | *habéis que* | *hay que*
*Para entrar en el museo ___ comprar una entrada.* = *hay que* | *hay* | *tenemos* | *es que*
*Los alumnos ___ respetar las normas.* = *deben* | *hay que* | *debe* | *tienen*
*¿Qué ___ hacer para ganar? (tú)* = *tienes que* | *hay que* | *tiene que* | *tienes*
*No ___ correr en los pasillos.* = *hay que* | *hay* | *tiene* | *es*
*Nosotros ___ salir a las ocho.* = *tenemos que* | *tienen que* | *hay que* | *tenemos de*
""")
mcq("gra", "La comparaison : más... que, menos... que, tan... como, tanto(s)... como ; irréguliers : mejor, peor, mayor, menor.", """
*Madrid es ___ grande ___ Sevilla.* = *más / que* | *más / como* | *tan / que* | *tanto / como*
*Ana es ___ alta ___ su hermana (égalité).* = *tan / como* | *tanto / como* | *tan / que* | *más / como*
*Tengo ___ libros ___ tú (égalité).* = *tantos / como* | *tan / como* | *tantos / que* | *tanto / como*
*Este coche es ___ que el otro (meilleur).* = *mejor* | *más bueno* | *más mejor* | *bueno*
*Mi hermano es ___ que yo (plus âgé).* = *mayor* | *más grande* | *más viejo que* | *menor*
*La película es ___ que el libro (pire).* = *peor* | *más mala* | *más peor* | *menor*
*El Everest es la montaña ___ alta del mundo.* = *más* | *muy* | *tan* | *tanto*
*Este examen es ___ (très facile).* = *facilísimo* | *más fácil* | *tan fácil* | *facilmente*
*Corro ___ que mi primo (moins vite).* = *menos rápido* | *más lento como* | *tan rápido* | *menos rápido como*
*Juego ___ que tú (mieux).* = *mejor* | *más bien* | *más bueno* | *bien*
""")
mcq("gra", "Les pronoms compléments : me, te, lo/la, nos, os, los/las (COD) ; le, les (COI) ; se lo = le lui ; enclise à l'infinitif, au gérondif et à l'impératif.", """
*¿Ves a María? Sí, ___ veo.* = *la* | *le* | *lo* | *se*
*¿Compras el pan? Sí, ___ compro.* = *lo* | *la* | *le* | *los*
*¿Tienes las entradas? Sí, ___ tengo.* = *las* | *les* | *los* | *la*
*Doy el libro a Pedro : ___ doy el libro.* = *Le* | *Lo* | *La* | *Se*
*Doy el libro a Pedro : ___ doy.* = *Se lo* | *Le lo* | *Lo le* | *Se le*
*Voy a comprar ___ (le pain → lo).* = *comprarlo* | *lo comprar* | *compralo* | *comprar lo*
*Estoy escribiendo ___ (une lettre → la).* = *escribiéndola* | *escribiendola* | *la escribiendo* | *escribiendo la*
*¡Dame ___! (le stylo → lo)* = *Dámelo* | *Damelo* | *Me lo da* | *Lo dame*
""")

vocab("spo", "Décrire une action sportive : correr, saltar, lanzar, chutar, nadar, pedalear ; estar en forma (être en forme), sudar.", """
saltar = sauter
lanzar = lancer
chutar = tirer (au football)
pedalear = pédaler
escalar = escalader
remar = ramer
bucear = faire de la plongée
sudar = transpirer
estar en forma = être en forme
cansarse = se fatiguer
lesionarse = se blesser
la lesión = la blessure
el calentamiento = l'échauffement
estirar = s'étirer
la meta = la ligne d'arrivée
la salida = le départ
el podio = le podium
el marcador = le tableau des scores
la prórroga = les prolongations
el penalti = le penalty
el portero = le gardien de but
el delantero = l'attaquant
el defensa = le défenseur
el banquillo = le banc des remplaçants
""", SK)
vocab("voy", "S'orienter : ¿Dónde está...? Sigue todo recto, gira a la derecha / a la izquierda, cruza la calle ; está cerca / lejos.", """
todo recto = tout droit
girar = tourner
cruzar = traverser
la esquina = le coin de la rue
cerca de = près de
lejos de = loin de
al lado de = à côté de
enfrente de = en face de
detrás de = derrière
delante de = devant
entre = entre
el norte = le nord
el sur = le sud
el este = l'est
el oeste = l'ouest
el plano de la ciudad = le plan de la ville
la oficina de turismo = l'office de tourisme
perderse = se perdre
preguntar el camino = demander son chemin
la frontera terrestre = la frontière terrestre
el mochilero = le routard
el crucero = la croisière
""", SK)
vocab("inv", "Innovation et environnement : la energía solar, reciclar, el cambio climático ; las energías renovables.", """
la energía solar = l'énergie solaire
la energía eólica = l'énergie éolienne
el panel solar = le panneau solaire
el molino de viento = le moulin à vent
reciclar = recycler
el reciclaje = le recyclage
el medio ambiente = l'environnement
el cambio climático = le changement climatique
el coche eléctrico = la voiture électrique
el plástico = le plastique
ahorrar = économiser
malgastar = gaspiller
el residuo = le déchet
el robot aspirador = le robot aspirateur
la inteligencia artificial = l'intelligence artificielle
el dron = le drone
el satélite = le satellite
el cohete = la fusée
la bombilla = l'ampoule
el reto = le défi
""", SK)
vocab("lan", "La musique : tocar un instrumento ; la batería, la trompeta, el violín ; el cantante, el concierto.", """
el instrumento = l'instrument
la batería (instrumento) = la batterie (instrument)
la trompeta = la trompette
el violín = le violon
la flauta = la flûte
el tambor = le tambour
las castañuelas = les castagnettes
el cajón flamenco = le cajón
la gaita = la cornemuse
el acordeón = l'accordéon
el cantante = le chanteur
el concierto = le concert
la letra = les paroles (d'une chanson)
el ritmo = le rythme
la melodía = la mélodie
el estribillo = le refrain
la orquesta = l'orchestre
el escenario musical = la scène musicale
aplaudir = applaudir
ensayar = répéter (un spectacle)
""", SK)
vocab("vil", "Les commerces et les services : ir de compras, ¿Cuánto cuesta?, el precio, barato / caro ; la tienda.", """
ir de compras = faire les courses
la tienda = le magasin
el precio = le prix
barato = bon marché
caro = cher
las rebajas = les soldes
el dependiente = le vendeur
la caja = la caisse
el probador = la cabine d'essayage
la talla = la taille (vêtement)
la librería = la librairie
la zapatería = le magasin de chaussures
la pescadería = la poissonnerie
el quiosco = le kiosque
el correo = la poste
el banco = la banque
el cajero automático = le distributeur de billets
la peluquería = le salon de coiffure
""", SK)
conj("gra", "Pretérito imperfecto (révision) : description et habitudes dans le passé (antes, de niño, siempre).", "imp",
 "cantar bailar llevar vivir beber leer pensar dormir pedir estar dar decir venir poner".split(), tag="b")
mcq("gra", "Por (cause, moyen, lieu de passage, durée, échange) et para (but, destination, destinataire, échéance).", """
*Este regalo es ___ ti.* = *para* | *por* | *a* | *de*
*Gracias ___ tu ayuda.* = *por* | *para* | *de* | *a*
*Salimos ___ Madrid mañana (destination).* = *para* | *por* | *en* | *de*
*Paseamos ___ el parque.* = *por* | *para* | *a* | *de*
*Estudio ___ aprobar el examen.* = *para* | *por* | *de* | *a*
*Te llamo ___ teléfono.* = *por* | *para* | *con* | *a*
*Lo compré ___ diez euros.* = *por* | *para* | *a* | *de*
*Los deberes son ___ el lunes.* = *para* | *por* | *en* | *a*
*No salimos ___ la lluvia.* = *por* | *para* | *de* | *a*
*Viajamos ___ la mañana.* = *por* | *para* | *a* | *en*
""")
mcq("gra", "Muy (devant un adjectif ou un adverbe) / mucho (devant un nom, après un verbe ; s'accorde devant un nom).", """
*Esta ciudad es ___ bonita.* = *muy* | *mucho* | *muya* | *mucha*
*Tengo ___ amigos.* = *muchos* | *muy* | *mucho* | *muchas*
*Hay ___ gente en la plaza.* = *mucha* | *mucho* | *muy* | *muchas*
*Me gusta ___ el chocolate.* = *mucho* | *muy* | *mucha* | *muchos*
*Hablas ___ rápido.* = *muy* | *mucho* | *muchos* | *mucha*
*Hace ___ calor.* = *mucho* | *muy* | *mucha* | *muchos*
*Tienes ___ suerte.* = *mucha* | *mucho* | *muy* | *muchas*
*Estamos ___ cansados.* = *muy* | *muchos* | *mucho* | *muchas*
""")
mcq("gra", "L'apocope : bueno → buen, malo → mal, primero → primer, tercero → tercer, uno → un, alguno → algún, ninguno → ningún devant un nom masculin singulier ; grande → gran devant tout nom singulier.", """
*Es un ___ amigo (bueno).* = *buen* | *bueno* | *buena* | *bon*
*Hace ___ tiempo (malo).* = *mal* | *malo* | *mala* | *malos*
*Vivo en el ___ piso (primero).* = *primer* | *primero* | *primera* | *prima*
*Es una ___ ciudad (grande).* = *gran* | *grande* | *granda* | *grandes*
*No tengo ___ problema (ninguno).* = *ningún* | *ninguno* | *ninguna* | *ningun*
*¿Tienes ___ libro de español? (alguno)* = *algún* | *alguno* | *alguna* | *algun*
*Es el ___ día del mes (tercero).* = *tercer* | *tercero* | *tercera* | *terce*
*Hoy es un ___ día (bueno).* = *buen* | *bueno* | *bon* | *buena*
""")
mcq("gra", "Les mots interrogatifs portent un accent : qué, quién, cuál, cómo, dónde, cuándo, cuánto, por qué ; deux points d'interrogation : ¿...?", """
*¿___ te llamas?* = *Cómo* | *Qué* | *Cuál* | *Quién*
*¿___ vives?* = *Dónde* | *Cuándo* | *Cómo* | *Qué*
*¿___ años tienes?* = *Cuántos* | *Cuántas* | *Qué* | *Cuánto*
*¿___ es tu cumpleaños?* = *Cuándo* | *Dónde* | *Cuál* | *Cómo*
*¿___ es tu color favorito?* = *Cuál* | *Qué* | *Quién* | *Cómo*
*¿___ estudias español? Porque me gusta.* = *Por qué* | *Porque* | *Para qué* | *Qué*
*¿___ es esa chica? Es mi prima.* = *Quién* | *Qué* | *Cuál* | *Cómo*
*¿___ cuesta este libro?* = *Cuánto* | *Cuántos* | *Qué* | *Cómo*
""")
mcq("gra", "Les indéfinis et la négation : alguien / nadie, algo / nada, siempre / nunca, también / tampoco ; double négation : no veo a nadie, nunca voy = no voy nunca.", """
*No hay ___ en la calle (personne).* = *nadie* | *alguien* | *nada* | *ninguno*
*¿Quieres ___ de beber? (quelque chose)* = *algo* | *alguien* | *nada* | *algún*
*No he comido ___ (rien).* = *nada* | *algo* | *nadie* | *ningún*
*___ voy al cine (jamais).* = *Nunca* | *Siempre* | *Nada* | *Tampoco*
*Yo no voy. ¿Tú? Yo ___ (non plus).* = *tampoco* | *también* | *nunca* | *no*
*¿Ha llamado ___? (quelqu'un)* = *alguien* | *nadie* | *algo* | *alguno*
*No voy ___ al teatro (jamais).* = *nunca* | *siempre* | *nada* | *nadie*
*Me gusta el cine. A mí ___ (aussi).* = *también* | *tampoco* | *nunca* | *tan*
""")


fiche("and", "Al-Andalus et l'Andalousie : repères historiques.", ["Quand a eu lieu {n} ?", "Qui est associé à {n} ?", "Quel fait caractérise {n} ?"], """
le débarquement de Tariq | 711 | Tariq ibn Ziyad | le début de la conquête musulmane de la péninsule
l'émirat de Cordoue | 756 | Abd al-Rahman Ier | un émirat indépendant de Bagdad
le califat de Cordoue | 929 | Abd al-Rahman III | Cordoue devient l'une des plus grandes villes d'Europe
la fin du califat | 1031 | les royaumes de taifas | l'éclatement d'al-Andalus
la bataille de Las Navas de Tolosa | 1212 | Alphonse VIII de Castille | la victoire chrétienne sur les Almohades
la prise de Cordoue | 1236 | Ferdinand III de Castille | la Mezquita devient cathédrale
la prise de Séville | 1248 | Ferdinand III de Castille | la ville passe à la Castille
la prise de Grenade | 1492 | les Rois catholiques | la fin du dernier royaume musulman (nasride)
l'expulsion des Juifs | 1492 | le décret de l'Alhambra | les Juifs doivent se convertir ou partir
l'expulsion des Morisques | 1609 | Philippe III | les descendants de musulmans convertis sont chassés
le Statut d'autonomie de l'Andalousie | 1981 | les Andalous | l'Andalousie devient communauté autonome
l'Exposition universelle de Séville | 1992 | l'Espagne | elle célèbre les 500 ans de 1492
""", rev="Quel événement a lieu en {v} ?")
conj("gra", "Pretérito perfecto (révision) : il exprime un passé lié au présent (hoy, esta mañana, este año, ya, todavía no).", "pc",
 "estudiar trabajar beber salir ir ser tener poder decidir aprender jugar resolver cantar llegar".split(), tag="b")

numbers("gra", "Les grands nombres et les années : 1492 = mil cuatrocientos noventa y dos ; 2000 = dos mil ; 1 000 000 = un millón.",
 [1492, 1588, 1605, 1711, 1808, 1898, 1936, 1975, 1982, 1992, 2008, 2010, 2025, 3500, 4750, 12000, 15300, 21000, 31000, 45678, 99999, 101000, 250000, 1215, 1847, 2300, 7777, 8100])
accents("fon", "Accentuation : mots aigus (llegó, canción), graves (árbol, lápiz), esdrújulos toujours accentués (música, pájaro) ; accent diacritique : él/el, tú/tu, sí/si, más/mas.", 120)
mcq("fon", "Accent diacritique : él (pronom) / el (article), tú / tu, mí / mi, sí (oui) / si (si), té (thé) / te, más (plus) / mas, sé (je sais) / se.", """
*___ coche de mi padre es rojo.* = *El* | *Él* | *Éll* | *Èl*
*___ es mi mejor amigo.* = *Él* | *El* | *Èl* | *Ël*
*¿Quieres un ___ con leche?* = *té* | *te* | *tè* | *thé*
*No ___ dónde está.* = *sé* | *se* | *sè* | *zé*
*Este regalo es para ___.* = *mí* | *mi* | *mì* | *mý*
*___ llueve, no salimos.* = *Si* | *Sí* | *Sì* | *Sy*
*¿Quieres ___ pastel?* = *más* | *mas* | *màs* | *maz*
*___ hermano se llama Juan (ton).* = *Tu* | *Tú* | *Tù* | *Tou*
*¿___ vienes a la fiesta? (toi)* = *Tú* | *Tu* | *Tù* | *Tuh*
*¿Dónde vives?* : *dónde* porte un accent car : = c'est un mot interrogatif | c'est un mot esdrújulo | c'est un pluriel | c'est un verbe
""")
flush({})
exec(open("/home/claude/spread.py").read())
for _t in TYPES: _t[2][:] = [(q[0].replace("___", r"\_\_\_\_"),) + tuple(q[1:]) for q in _t[2]]
