SK = open(R + "/sources/espagnol3/items3.py").read() + open(R + "/sources/espagnol3BO/items.py").read()
vocab("ren", "À la rencontre de l'autre : conocer a alguien, hacer amigos, la amistad, la tolerancia ; el prejuicio (le préjugé).", """
la amistad = l'amitié
hacer amigos = se faire des amis
conocer a alguien = rencontrer quelqu'un
el desconocido = l'inconnu
el extranjero = l'étranger
la acogida = l'accueil
acoger = accueillir
la tolerancia = la tolérance
el respeto = le respect
el prejuicio = le préjugé
el estereotipo = le stéréotype
el racismo = le racisme
la discriminación = la discrimination
la diferencia = la différence
convivir = vivre ensemble
compartir = partager
la solidaridad = la solidarité
el intercambio escolar = l'échange scolaire
la familia de acogida = la famille d'accueil
el corresponsal = le correspondant
echar de menos = regretter (manquer à quelqu'un)
sentirse solo = se sentir seul
la timidez = la timidité
la confianza = la confiance
abrirse a los demás = s'ouvrir aux autres
la mirada = le regard
el encuentro = la rencontre
""", SK)
fiche("ren", "Rencontres et peuples du monde hispanique.", ["Qui sont ou qu'est-ce que {n} ?", "Où vivent ou se trouvent {n} ?", "Quel fait caractérise {n} ?"], """
les Mapuches | un peuple autochtone | au Chili et en Argentine | ils ont longtemps résisté aux Espagnols
les Quechuas | un peuple andin | au Pérou, en Bolivie et en Équateur | descendants des populations de l'Empire inca
les Mayas | un peuple autochtone | au Mexique et au Guatemala | ils parlent encore une trentaine de langues mayas
les Guaranis | un peuple autochtone | au Paraguay, en Argentine et au Brésil | leur langue est co-officielle au Paraguay
les Gitans d'Espagne | une minorité d'origine indienne | surtout en Andalousie | leur rôle majeur dans le flamenco
les Wayúu | un peuple autochtone | dans la péninsule de La Guajira (Colombie, Venezuela) | leurs sacs tissés (mochilas)
les Afro-Colombiens | des descendants d'Africains réduits en esclavage | sur la côte Pacifique et caraïbe de Colombie | San Basilio de Palenque
les Rapanui | un peuple polynésien | sur l'île de Pâques (Chili) | les moaï
les Garifunas | un peuple afro-amérindien | au Honduras, au Belize et au Guatemala | leur langue et leur musique sont classées par l'UNESCO
les Taïnos | un peuple autochtone disparu | dans les Grandes Antilles | ils ont légué « hamaca » et « canoa »
""")
vocab("tra", "Le monde du travail : trabajar de + métier, el oficio, el sueldo, el paro (le chômage) ; buscar trabajo, la entrevista.", """
el oficio = le métier
el empleo = l'emploi
el paro = le chômage
el parado = le chômeur
el sueldo = le salaire
el jefe = le patron
el empleado = l'employé
la empresa = l'entreprise
la fábrica = l'usine
la oficina = le bureau
el currículum = le CV
la entrevista de trabajo = l'entretien d'embauche
contratar = embaucher
despedir = licencier
la huelga = la grève
el sindicato = le syndicat
el horario laboral = les horaires de travail
las prácticas = le stage
el teletrabajo = le télétravail
el agricultor = l'agriculteur
el albañil = le maçon
el fontanero = le plombier
el abogado = l'avocat
el médico = le médecin
el enfermero = l'infirmier
el bombero = le pompier
el camarero = le serveur
el periodista = le journaliste
el ingeniero = l'ingénieur
el mecánico = le mécanicien
el cocinero = le cuisinier
el peluquero = le coiffeur
""", SK)
fiche("tra", "Le travail hier et aujourd'hui dans le monde hispanique.", ["Qu'est-ce que {n} ?", "Où ou quand trouve-t-on {n} ?", "Quel fait caractérise {n} ?"], """
la mita | un travail forcé imposé aux Indiens | dans les Andes coloniales | notamment dans les mines d'argent de Potosí
Potosí | une ville minière | en Bolivie | la montagne d'argent (Cerro Rico) exploitée depuis le XVIe siècle
les maquiladoras | des usines d'assemblage | au nord du Mexique | elles exportent vers les États-Unis
les temporeros | des travailleurs saisonniers | dans les campagnes espagnoles | la récolte des fraises à Huelva
les serres d'Almería | des cultures sous plastique | en Andalousie | la « mer de plastique »
Mondragon | une coopérative de travailleurs | au Pays basque | l'un des plus grands groupes coopératifs du monde
la siesta | une pause après le déjeuner | en Espagne | une tradition aujourd'hui moins pratiquée en ville
les vendanges de la Rioja | la récolte du raisin | dans la Rioja | une région viticole célèbre
le travail des enfants dans les mines | une exploitation des mineurs | en Bolivie | la loi de 2014 a autorisé le travail dès 10 ans sous conditions
le Programme Bracero | un accord de travailleurs agricoles | entre le Mexique et les États-Unis (1942-1964) | des millions de contrats saisonniers
""")

fiche("tra", "Travail et productions du monde hispanique.", ["Quel pays est un grand producteur de {n} ?", "Dans quelle région ou quel lieu produit-on {n} ?", "Quel enjeu concerne {n} ?"], """
cuivre | le Chili | la mine d'Escondida, dans le désert d'Atacama | l'eau consommée par les mines
café | la Colombie | l'Axe du café (Eje cafetero) | le prix payé aux petits producteurs
bananes | l'Équateur | la côte Pacifique | les pesticides et les conditions de travail
avocats | le Mexique | l'État de Michoacán | la déforestation et les cartels
huile d'olive | l'Espagne | la province de Jaén | la sécheresse
lithium | la Bolivie, l'Argentine et le Chili | le « triangle du lithium » | la transition énergétique
soja | l'Argentine | la Pampa | les monocultures et le glyphosate
fraises | l'Espagne | la province de Huelva | les travailleuses saisonnières
coca | la Colombie, le Pérou et la Bolivie | les vallées andines et amazoniennes | le narcotrafic
quinoa | la Bolivie et le Pérou | l'Altiplano | la hausse des prix pour les populations locales
""")

vocab("voy", "Migrations : emigrar, inmigrar, el emigrante, la patera ; dejar su país, buscar una vida mejor ; el exilio.", """
emigrar = émigrer
inmigrar = immigrer
el emigrante = l'émigrant
el inmigrante = l'immigrant
el refugiado = le réfugié
el exilio = l'exil
la patera = la petite embarcation de migrants
cruzar la frontera = passer la frontière
el muro = le mur
la valla = la clôture
los papeles = les papiers (d'identité)
sin papeles = sans papiers
el permiso de residencia = le permis de séjour
la nostalgia = la nostalgie
el desarraigo = le déracinement
una vida mejor = une vie meilleure
la tierra natal = la terre natale
la acogida de migrantes = l'accueil des migrants
el sueño americano = le rêve américain
la remesa = l'argent envoyé à la famille
el coyote = le passeur (Mexique)
la integración = l'intégration
""", SK)
fiche("voy", "Migrations et exils dans le monde hispanique.", ["Que désigne {n} ?", "À quelle époque se rattache {n} ?", "Quel fait caractérise {n} ?"], """
la Retirada | l'exode des républicains espagnols vers la France | 1939 | près de 500 000 réfugiés
le Winnipeg | un navire de réfugiés espagnols | 1939 | affrété par Pablo Neruda vers le Chili
l'émigration espagnole vers l'Argentine | un grand mouvement migratoire | fin XIXe-début XXe siècle | les Galiciens y sont si nombreux qu'on appelle « gallegos » les Espagnols
l'émigration espagnole vers l'Europe | le départ de travailleurs | années 1960 | vers la France, l'Allemagne et la Suisse
les balseros | des Cubains fuyant sur des radeaux | 1994 | vers la Floride
les Chicanos | des Américains d'origine mexicaine | revendication à partir des années 1960 | le mouvement de César Chávez
la route des Canaries | une route migratoire atlantique | depuis les années 2000 | des pirogues partent d'Afrique de l'Ouest
la Bestia | des trains de marchandises | aujourd'hui | des migrants centraméricains les prennent pour traverser le Mexique
l'exode vénézuélien | le départ de millions de Vénézuéliens | depuis 2015 | plus de 7 millions de personnes
""", rev="Quel événement date de {v} ?")
vocab("med", "Langages et médias : el periódico, la noticia, el titular, las redes sociales ; informarse, compartir, las noticias falsas (bulos).", """
el periódico = le journal
la revista = le magazine
la noticia = la nouvelle (information)
el titular = le gros titre
la portada = la une
el artículo = l'article
el periodista deportivo = le journaliste sportif
la prensa = la presse
la radio = la radio
la emisora = la station de radio
la cadena de televisión = la chaîne de télévision
el telediario = le journal télévisé
el anuncio = la publicité (annonce)
la publicidad = la publicité
el bulo = la fausse nouvelle
la libertad de prensa = la liberté de la presse
el seguidor = l'abonné (réseaux sociales)
el influencer = l'influenceur
publicar = publier
comentar = commenter
el enlace = le lien
la entrevista = l'interview
el reportaje = le reportage
la fuente = la source
el mensaje = le message
el correo electrónico = le courrier électronique
la videollamada = l'appel vidéo
la intimidad = la vie privée
""", SK)
fiche("med", "Médias du monde hispanique.", ["Qu'est-ce que {n} ?", "De quel pays est {n} ?", "Quel détail caractérise {n} ?"], """
El País | un quotidien | l'Espagne | fondé en 1976, pendant la Transition
El Mundo | un quotidien | l'Espagne | fondé en 1989
La Vanguardia | un quotidien | l'Espagne | publié à Barcelone depuis 1881
Clarín | un quotidien | l'Argentine | l'un des plus lus d'Amérique latine
El Tiempo | un quotidien | la Colombie | publié à Bogota
RTVE | la radio-télévision publique | l'Espagne | La 1 et Radio Nacional
Televisa | un groupe audiovisuel | le Mexique | célèbre pour ses telenovelas
Mafalda | une bande dessinée de Quino | l'Argentine | une petite fille qui déteste la soupe
Mortadelo y Filemón | une bande dessinée de Francisco Ibáñez | l'Espagne | deux agents secrets maladroits
la telenovela | un feuilleton télévisé | l'Amérique latine | des intrigues sentimentales en de nombreux épisodes
""")
vocab("eng", "Formes de l'engagement : luchar por, defender, manifestarse, la manifestación, los derechos humanos, la libertad, la igualdad.", """
luchar por = lutter pour
defender = défendre
manifestarse = manifester
la manifestación = la manifestation
la pancarta = la banderole
el lema = le slogan
la protesta = la protestation
reivindicar = revendiquer
los derechos humanos = les droits de l'homme
la libertad = la liberté
la justicia = la justice
la injusticia = l'injustice
la dictadura = la dictature
la democracia = la démocratie
el voto = le vote
votar = voter
la ONG = l'ONG
el voluntario = le bénévole
el compromiso = l'engagement
comprometerse = s'engager
la paz = la paix
la guerra = la guerre
la pobreza = la pauvreté
el feminismo = le féminisme
la desigualdad = l'inégalité
denunciar = dénoncer
la censura = la censure
el desaparecido = le disparu
""", SK)
fiche("eng", "Figures et mouvements engagés du monde hispanique.", ["Qui est ou qu'est-ce que {n} ?", "De quel pays est {n} ?", "Quel combat ou quel fait caractérise {n} ?"], """
les Mères de la place de Mai | un mouvement de mères | l'Argentine | elles réclament leurs enfants disparus sous la dictature
Rigoberta Menchú | une militante maya | le Guatemala | prix Nobel de la paix 1992
César Chávez | un syndicaliste | les États-Unis (Mexicain-Américain) | la défense des ouvriers agricoles
Clara Campoamor | une députée | l'Espagne | le vote des femmes en 1931
Óscar Romero | un archevêque | le Salvador | assassiné en 1980 pour sa défense des pauvres
Víctor Jara | un chanteur | le Chili | tué après le coup d'État de 1973
Federico García Lorca | un poète | l'Espagne | assassiné en 1936 au début de la guerre civile
le mouvement 15-M | un mouvement d'« indignés » | l'Espagne | occupation de la Puerta del Sol en 2011
Adolfo Pérez Esquivel | un militant des droits de l'homme | l'Argentine | prix Nobel de la paix 1980
Ni Una Menos | un mouvement féministe | l'Argentine (puis toute l'Amérique latine) | contre les féminicides depuis 2015
Violeta Parra | une chanteuse et artiste | le Chili | Gracias a la vida
""")
fiche("a92", "1492, l'année « admirable » ? Prise de Grenade, expulsion des Juifs, voyage de Colomb, grammaire de Nebrija.", ["Qu'est-ce que {n} ?", "Quand a eu lieu {n} ?", "Quel fait caractérise {n} ?"], """
la prise de Grenade | la fin du royaume nasride | 2 janvier 1492 | Boabdil remet les clés de la ville
le décret de l'Alhambra | le décret d'expulsion des Juifs | 31 mars 1492 | ils doivent se convertir ou quitter la Castille et l'Aragon
les Capitulations de Santa Fe | le contrat entre Colomb et les Rois catholiques | 17 avril 1492 | il obtient le titre d'amiral et un dixième des richesses
le départ de Palos | le départ de l'expédition de Colomb | 3 août 1492 | trois navires quittent le port andalou
la Pinta, la Niña et la Santa María | les trois navires de Colomb | 1492 | la Santa María s'échoue à Noël
l'arrivée à Guanahani | le premier débarquement de Colomb | 12 octobre 1492 | une île des Bahamas rebaptisée San Salvador
la Grammaire castillane de Nebrija | la première grammaire d'une langue européenne moderne | 18 août 1492 | « la langue fut toujours la compagne de l'empire »
le traité de Tordesillas | le partage du monde entre Espagne et Portugal | 1494 | une ligne à 370 lieues des îles du Cap-Vert
la Hispanidad (fête du 12 octobre) | la fête nationale espagnole | chaque 12 octobre | elle commémore l'arrivée de Colomb
la controverse de Valladolid | un débat sur le statut des Indiens | 1550-1551 | Las Casas contre Sepúlveda
""", rev="Quel événement a lieu en {v} ?")
fiche("a92", "Les Rois catholiques et leur temps.", ["Qui était {n} ?", "Quel titre ou quel rôle avait {n} ?", "Quel fait est associé à {n} ?"], """
Isabelle Ire de Castille | la reine de Castille | « la Católica » | elle soutient le projet de Colomb
Ferdinand II d'Aragon | le roi d'Aragon | « el Católico » | son mariage avec Isabelle unit deux couronnes
Boabdil | le dernier sultan de Grenade | Muhammad XII | « le soupir du Maure » en quittant Grenade
Tomás de Torquemada | le premier Grand Inquisiteur | inquisiteur général | il pousse à l'expulsion des Juifs
Antonio de Nebrija | un humaniste | grammairien | la première grammaire du castillan
Martín Alonso Pinzón | un navigateur | capitaine de la Pinta | il accompagne Colomb
Rodrigo de Triana | un marin | vigie de la Pinta | il crie « ¡Tierra! » le premier
Jeanne la Folle | la fille des Rois catholiques | reine de Castille | mère de Charles Quint
Christophe Colomb | un navigateur | amiral de la mer Océane | il croit avoir atteint les Indes
""")
conj("gra", "Futur : infinitif + é, ás, á, emos, éis, án ; radicaux irréguliers : tendr-, pondr-, saldr-, vendr-, har-, dir-, podr-, sabr-, querr-.", "fut",
 "hablar comer vivir viajar estudiar ser estar ir tener poner salir venir hacer decir poder saber querer haber valer".split()[:-2] + ["caber"])
conj("gra", "Conditionnel : infinitif + ía, ías, ía, íamos, íais, ían ; mêmes radicaux irréguliers que le futur (tendría, haría, diría).", "cond",
 "hablar comer vivir viajar gustar ser tener poner salir venir hacer decir poder saber querer".replace("gustar", "trabajar").split())
conj("gra", "Subjonctif présent : radical de la 1re pers. du présent ; -ar → e, es... ; -er/-ir → a, as... (tengo → tenga ; hago → haga) ; irréguliers : sea, esté, vaya, sepa, dé, haya.", "sprés",
 "hablar comer vivir estudiar trabajar tener hacer decir venir poner salir ser estar ir saber dar ver conocer".split())
conj("gra", "Subjonctif présent des verbes à diphtongue et affaiblissement : piense, pueda, vuelva, pida, duerma (durmamos), sienta (sintamos).", "sprés",
 "pensar poder volver pedir dormir sentir querer jugar empezar seguir".split(), tag="d")
conj("gra", "Imparfait ou passé simple ? L'imparfait décrit, le passé simple raconte une action ponctuelle (révision).", "indef",
 "ser ir tener hacer decir estar venir poner poder saber querer".split(), tag="r3")

imperative("gra", "Impératif affirmatif : tú = 3e pers. du présent (habla, come) ; vosotros = infinitif -r + d (hablad) ; usted, nosotros, ustedes = subjonctif présent ; irréguliers : di, haz, ve, pon, sal, sé, ten, ven.",
 "hablar comer escribir hacer ir venir decir poner salir tener ser dormir pedir volver cerrar seguir empezar escuchar mirar leer abrir subir traer contar pensar".split())
imperative("gra", "Impératif négatif : no + subjonctif présent pour toutes les personnes (no hables, no comáis, no vengas).",
 "hablar comer escribir hacer ir venir decir poner salir tener correr gritar fumar tocar olvidar".split(), neg=True)
conj("gra", "Futur (révision) : il exprime aussi la probabilité dans le présent (¿Qué hora será? = quelle heure peut-il être ?).", "fut",
 "trabajar cantar llegar comprar visitar leer escribir aprender correr dormir volver pedir jugar empezar contar".split(), tag="b")
conj("gra", "Conditionnel (révision) : politesse (¿Podría...?), conseil (Yo que tú, iría), futur dans le passé.", "cond",
 "estudiar cantar ir estar dar ver leer escribir comprar vender ayudar dormir volver pedir jugar".split(), tag="b")
conj("gra", "Subjonctif présent (révision) : -ar → e ; -er/-ir → a ; il suit les verbes de volonté, de souhait et de sentiment.", "sprés",
 "escuchar mirar comprar llegar cantar leer aprender abrir escribir recibir traer oír caer conducir traducir".split(), tag="b")
vocab("ren", "Décrire une relation : llevarse bien / mal con alguien (s'entendre bien / mal), enfadarse, reconciliarse ; el malentendido.", """
llevarse bien con = bien s'entendre avec
llevarse mal con = mal s'entendre avec
enfadarse = se fâcher
reconciliarse = se réconcilier
el malentendido = le malentendu
pedir perdón = demander pardon
perdonar = pardonner
la pelea = la dispute
pelearse = se disputer
ayudarse = s'entraider
burlarse de = se moquer de
el acoso escolar = le harcèlement scolaire
el apoyo = le soutien
la empatía = l'empathie
ponerse en el lugar del otro = se mettre à la place de l'autre
el vínculo = le lien
el saludo = la salutation
dar la mano = serrer la main
dar dos besos = faire la bise (deux bises)
la costumbre = la coutume
""", SK)
vocab("tra", "Parler de son avenir professionnel : de mayor quiero ser..., me gustaría trabajar en..., estudiar una carrera, la formación profesional.", """
la carrera universitaria = les études universitaires
la formación profesional = la formation professionnelle
el bachillerato = le lycée (enseignement général)
la universidad = l'université
el título = le diplôme
la vocación = la vocation
el sueño profesional = le rêve professionnel
ganarse la vida = gagner sa vie
el aprendiz = l'apprenti
el trabajo manual = le travail manuel
el trabajo a tiempo parcial = le travail à temps partiel
la jubilación = la retraite
jubilarse = prendre sa retraite
el robot industrial = le robot industriel
la cadena de montaje = la chaîne de montage
el comercio justo = le commerce équitable
el veterinario = le vétérinaire
el arquitecto = l'architecte
el programador = le programmeur
el investigador = le chercheur
el piloto = le pilote
el traductor = le traducteur
el abogado laboralista = l'avocat en droit du travail
el agricultor ecológico = l'agriculteur bio
""", SK)
vocab("voy", "Le voyage des migrants : salir de, llegar a, atravesar, arriesgar la vida ; la esperanza, el miedo.", """
atravesar = traverser
arriesgar = risquer
la esperanza = l'espoir
el peligro = le danger
peligroso = dangereux
el desierto de Sonora = le désert de Sonora
la travesía = la traversée
naufragar = faire naufrage
el naufragio = le naufrage
la guardia costera = les garde-côtes
el centro de acogida = le centre d'accueil
la deportación = l'expulsion (du territoire)
deportar = expulser
el asilo = l'asile
pedir asilo = demander l'asile
la ciudadanía = la citoyenneté
la nacionalidad = la nationalité
el país de origen = le pays d'origine
el país de destino = le pays de destination
la diáspora = la diaspora
""", SK)
vocab("med", "Internet et réseaux sociaux : navegar, subir una foto, dar un « me gusta », el ciberacoso ; la huella digital.", """
navegar = naviguer
subir una foto = publier une photo
dar un me gusta = liker
el ciberacoso = le cyberharcèlement
la huella digital = l'empreinte numérique
el perfil = le profil
la cuenta = le compte
el usuario = l'utilisateur
el buscador = le moteur de recherche
la página web = la page web
el wifi = le wifi
estar conectado = être connecté
desconectarse = se déconnecter
la adicción a las pantallas = l'addiction aux écrans
el pódcast = le podcast
el vídeo viral = la vidéo virale
el algoritmo = l'algorithme
el contenido = le contenu
la privacidad = la confidentialité
el hacker = le pirate informatique
""", SK)
vocab("eng", "S'engager pour la planète : proteger el medio ambiente, la ecología, el voluntariado, la huelga por el clima.", """
proteger = protéger
la ecología = l'écologie
el ecologista = l'écologiste
el voluntariado = le bénévolat
la huelga por el clima = la grève pour le climat
la deforestación = la déforestation
la sequía = la sécheresse
la contaminación del aire = la pollution de l'air
la especie en peligro de extinción = l'espèce en voie d'extinction
la biodiversidad = la biodiversité
la recogida de firmas = la pétition
firmar = signer
el activista = le militant
la campaña = la campagne
la causa = la cause
el derecho a la educación = le droit à l'éducation
la igualdad de género = l'égalité femmes-hommes
la violencia de género = les violences faites aux femmes
la esclavitud = l'esclavage
la abolición = l'abolition
""", SK)
vocab("a92", "1492 : el descubrimiento, la conquista, la carabela, el Nuevo Mundo ; la Reconquista, los Reyes Católicos.", """
la carabela = la caravelle
el Nuevo Mundo = le Nouveau Monde
el descubrimiento = la découverte
la conquista = la conquête
el conquistador = le conquistador
la Reconquista = la Reconquête
los Reyes Católicos = les Rois catholiques
el reino = le royaume
la corona = la couronne
la tripulación = l'équipage
el marinero = le marin
el almirante = l'amiral
la tormenta = la tempête
la tierra firme = la terre ferme
el oro = l'or
la plata = l'argent (métal)
las especias = les épices
los indígenas = les autochtones
la evangelización = l'évangélisation
la Inquisición = l'Inquisition
el judío = le juif
el musulmán = le musulman
el converso = le converti
la expulsión = l'expulsion
""", SK)
fiche("med", "La publicité et les médias : vocabulaire de l'analyse.", ["Que désigne {n} ?", "Quel exemple illustre {n} ?", "À quoi sert {n} ?"], """
*el eslogan* | une phrase courte et facile à retenir | « Hay cosas que el dinero no puede comprar » | faire mémoriser une marque
*el logotipo* | le symbole graphique d'une marque | le taureau d'Osborne | identifier une marque
*el destinatario* | la personne à qui s'adresse le message | les adolescents pour une boisson énergisante | cibler un public
*el plano* | la taille du cadrage | un primer plano sur un visage | montrer une émotion
*el contrapicado* | une vue de bas en haut | un héros filmé d'en bas | donner de la puissance
*el picado* | une vue de haut en bas | un personnage écrasé par la caméra | rendre faible ou petit
*el pie de foto* | le texte sous une photo | « Manifestación en Madrid » | expliquer une image
*la fake news* | une fausse nouvelle diffusée volontairement | une rumeur virale sur les réseaux | manipuler l'opinion
*el meme* | une image humoristique partagée | une photo détournée avec une légende | faire rire et circuler
""")

mcq("gra", "Emplois du subjonctif : après querer que, esperar que, ojalá, es importante que, para que, cuando + futur (cuando sea mayor).", """
*Quiero que tú ___ conmigo.* = *vengas* | *vienes* | *vendrás* | *venir*
*Cuando ___ mayor, seré médico.* = *sea* | *soy* | *seré* | *era*
*Te lo explico para que lo ___.* = *entiendas* | *entiendes* | *entender* | *entenderás*
*Espero que ___ buen tiempo mañana.* = *haga* | *hace* | *hará* | *hacer*
*Ojalá ___ (nosotros) el partido.* = *ganemos* | *ganamos* | *ganaremos* | *ganar*
*Creo que ___ razón.* = *tienes* | *tengas* | *tener* | *tuvieras*
*No creo que ___ razón.* = *tengas* | *tienes* | *tendrás* | *tener*
*Es necesario que todos ___ las normas.* = *respeten* | *respetan* | *respetar* | *respetarán*
*Mis padres me piden que ___ la mesa.* = *ponga* | *pongo* | *poner* | *pondré*
*Aunque ___ mañana, iremos a la playa (même s'il pleut).* = *llueva* | *llueve* | *lloverá* | *llover*
""")
mcq("gra", "Les relatifs : que (qui / que), quien (personne, après préposition), donde (où), lo que (ce que), cuyo (dont).", """
*El chico ___ vive aquí es mi primo.* = *que* | *quien* | *donde* | *cual*
*La ciudad ___ nací es pequeña.* = *donde* | *que* | *quien* | *cuyo*
*No entiendo ___ dices.* = *lo que* | *que* | *el que* | *cual*
*La chica con ___ hablo es argentina.* = *quien* | *que* | *donde* | *cuya*
*El escritor, ___ libros leo, es chileno.* = *cuyos* | *cuyo* | *que* | *quienes*
*Haz ___ quieras.* = *lo que* | *que* | *el que* | *quien*
""")
mcq("gra", "Hace / desde hace / desde / llevar + gérondif : hace dos años (il y a), desde hace dos años (depuis), llevo dos años estudiando.", """
*Vivo en Madrid ___ tres años (depuis).* = *desde hace* | *hace* | *desde* | *durante*
*Llegué a España ___ dos meses (il y a).* = *hace* | *desde hace* | *desde* | *dentro de*
*Estudio español ___ 2023.* = *desde* | *desde hace* | *hace* | *durante*
*___ cinco años que te conozco.* = *Hace* | *Desde* | *Desde hace* | *Hay*
*Llevo una hora ___ (esperar).* = *esperando* | *esperar* | *esperado* | *espero*
*Volveré ___ una semana (dans).* = *dentro de* | *hace* | *desde* | *en hace*
""")
numbers("gra", "Les grands nombres : un millón de + nom ; dos millones ; mil millones (un milliard) ; les dates : el 12 de octubre de 1492.",
 [1914, 1939, 1959, 1973, 1981, 1986, 2002, 2011, 2030, 5300, 18500, 33333, 74500, 120000, 365000, 999000])
accents("fon", "Accentuation : mots aigus (terminés par voyelle, n ou s → accent écrit : canción), graves (sinon → accent écrit : fácil), esdrújulos (toujours : teléfono).", 120)
mcq("fon", "Accent et hiatus : día, país, río (i ou u accentué à côté d'une voyelle forte) ; les mots en -ción perdent l'accent au pluriel (canciones).", """
Le pluriel de *la canción* est : = *las canciones* | *las cancións* | *las canciónes* | *los canciones*
Le pluriel de *el joven* est : = *los jóvenes* | *los jovenes* | *los jóvens* | *las jóvenes*
Le pluriel de *el examen* s'écrit : = *los exámenes* | *los examenes* | *los exámens* | *los exámenés*
Quel mot est correctement écrit ? (pays) = *país* | *pais* | *paìs* | *páis*
Quel mot est correctement écrit ? (jour) = *día* | *dia* | *diá* | *dìa*
Quel mot est correctement écrit ? (fleuve) = *río* | *rio* | *rió* | *riò*
Quel mot est correctement écrit ? (police) = *policía* | *policia* | *polícia* | *policìa*
Quel mot est correctement écrit ? (Marie) = *María* | *Maria* | *Marìa* | *Mária*
""")
flush({})
exec(open("/home/claude/spread.py").read())
for _t in TYPES: _t[2][:] = [(q[0].replace("___", r"\_\_\_\_"),) + tuple(q[1:]) for q in _t[2]]
