# Compléments Espagnol 5e — programme d'espagnol pour les classes de collège (BO n° 22 du 29 mai 2025), classe de 5e.
THEMES = {"por": ("Portrait, autoportrait", "C0392B"), "quo": ("Le quotidien : lieux, rythmes, saisons", "D35400"),
          "esc": ("École et loisirs", "B9770E"), "rei": ("Le réel et l'imaginaire", "8E44AD"),
          "len": ("Des langues, des lieux, des histoires", "1F6FA8"), "mex": ("Le Mexique", "117A65"),
          "gra": ("Grammaire", "34495E"), "fon": ("Phonologie et orthographe", "6A4C93")}
exec(open("/home/claude/e5/head.py").read())
fixed("por", "Le caractère : simpático (sympa), tímido (timide), alegre (gai), trabajador (travailleur), perezoso (paresseux), generoso, divertido (drôle) ; on l'exprime avec ser.", [
    ("*Mi hermano no trabaja nunca, es muy...*", "*perezoso*", "*trabajador*", "*alto*", "*rubio*"),
    ("*tímido* signifie :", "timide", "drôle", "sportif", "bavard"),
    ("*Mi amiga se ríe todo el tiempo, es muy...*", "*alegre*", "*triste*", "*seria*", "*baja*"),
    ("*divertido* signifie :", "drôle", "divorcé", "différent", "distrait"),
    ("Le contraire de *simpático* est :", "*antipático*", "*generoso*", "*alegre*", "*tímido*"),
    ("Pour dire « il est généreux » (caractère), on dit :", "*es generoso*", "*está generoso*", "*tiene generoso*", "*hay generoso*"),
    ("*hablador* signifie :", "bavard", "chanteur", "habile", "habitant"),
    ("*Mi profesora es muy...* : elle aide toujours tout le monde.", "*amable*", "*perezosa*", "*antipática*", "*egoísta*"),
])
fixed("quo", "Les saisons : la primavera, el verano, el otoño, el invierno. En Nouvelle-Calédonie (hémisphère sud), l'été (el verano) tombe en décembre-janvier, comme en Argentine ou au Chili.", [
    ("*el invierno* signifie :", "l'hiver", "l'été", "le printemps", "l'automne"),
    ("*la primavera* signifie :", "le printemps", "la première", "la prairie", "l'été"),
    ("En Nouvelle-Calédonie, en décembre, c'est :", "*el verano*", "*el invierno*", "*el otoño*", "*la primavera*"),
    ("En Espagne, en décembre, c'est :", "*el invierno*", "*el verano*", "*la primavera*", "*el otoño*"),
    ("*el otoño* signifie :", "l'automne", "l'hiver", "l'été", "l'orage"),
    ("En Argentine, en juillet, c'est :", "*el invierno*", "*el verano*", "*la primavera*", "*el otoño*"),
    ("*Hace calor y voy a la playa : es...*", "*el verano*", "*el invierno*", "*el otoño*", "*la noche*"),
    ("*las estaciones del año* signifie :", "les saisons de l'année", "les gares de l'année", "les fêtes de l'année", "les mois de l'année"),
])
fixed("quo", "L'Espagne a des horaires à part : on déjeune (la comida) vers 14 h et on dîne (la cena) vers 21-22 h. Paysages : la montaña, el desierto, la selva, la costa, el río, la llanura (plaine).", [
    ("En Espagne, on dîne en général vers :", "21-22 h", "18 h", "19 h", "17 h"),
    ("En Espagne, *la comida* (déjeuner) se prend vers :", "14 h", "11 h", "12 h", "16 h 30"),
    ("*la selva* signifie :", "la forêt tropicale", "la salle", "la plaine", "la sauce"),
    ("*el desierto* signifie :", "le désert", "le dessert", "le destin", "le désordre"),
    ("*la costa* signifie :", "la côte", "le coût", "la côtelette", "la crête"),
    ("*la llanura* signifie :", "la plaine", "la pluie", "la lune", "la laine"),
    ("La cordillère des Andes est :", "*una cadena de montañas*", "*un desierto*", "*un río*", "*una isla*"),
    ("*Nueva Caledonia es...*", "*una isla del Pacífico*", "*una montaña de Europa*", "*un río de África*", "*un desierto de Asia*"),
])
fixed("esc", "L'école : el colegio / el instituto, el horario (l'emploi du temps), el recreo (la récréation), el comedor (la cantine), la asignatura (la matière), el examen, la nota (la note), aprobar (réussir), suspender (échouer).", [
    ("*el recreo* signifie :", "la récréation", "la rentrée", "le cours", "la recette"),
    ("*el comedor* signifie :", "la cantine", "le comédien", "le couloir", "le CDI"),
    ("*la asignatura* signifie :", "la matière (scolaire)", "la signature", "l'assiette", "l'exercice"),
    ("*aprobar un examen* signifie :", "réussir un examen", "approuver un examen", "rater un examen", "préparer un examen"),
    ("*suspender* (à l'école) signifie :", "échouer, avoir une mauvaise note", "suspendre le cours", "suivre", "attendre"),
    ("*el horario* signifie :", "l'emploi du temps", "l'horloge", "l'horreur", "la récréation"),
    ("*la nota* signifie :", "la note", "la notice", "la nuit", "le nœud"),
    ("En Espagne, les grandes vacances d'été durent environ :", "deux mois et demi", "deux semaines", "un mois", "cinq mois"),
])
fixed("esc", "Mil y una escuelas : partout dans le monde hispanique, l'accès à l'école et les conditions d'étude varient (trajets longs, uniformes, écoles rurales). Loisirs : ir al cine, quedar con amigos (retrouver des amis), hacer deporte, tocar la guitarra.", [
    ("*quedar con amigos* signifie :", "retrouver des amis", "rester sans amis", "quitter ses amis", "appeler ses amis"),
    ("*tocar la guitarra* signifie :", "jouer de la guitare", "toucher la guitare", "acheter une guitare", "casser la guitare"),
    ("*el uniforme* est obligatoire :", "dans beaucoup d'écoles d'Amérique latine", "dans aucune école hispanique", "seulement à l'université", "seulement en Espagne"),
    ("*Voy al colegio a pie : tardo una hora* signifie :", "je mets une heure à pied pour aller à l'école", "je vais à l'école en une minute", "je vais à l'école en bus", "je n'arrive jamais à l'école"),
    ("*la escuela rural* est :", "une école de la campagne", "une école de la ville", "une université", "une école de danse"),
    ("*Me encanta leer* signifie :", "j'adore lire", "je déteste lire", "je lis encore", "je ne sais pas lire"),
    ("*ir de compras* signifie :", "faire les courses / du shopping", "aller à la compétition", "comprendre", "aller au cours"),
    ("*el tiempo libre* signifie :", "le temps libre", "le livre du temps", "la météo", "le temps perdu"),
])
fixed("rei", "Fêtes traditionnelles : la Navidad (Noël), los Reyes Magos (6 janvier, les cadeaux en Espagne), la Semana Santa (Pâques), las Fallas (Valence), la Tomatina (Buñol), los Sanfermines (Pampelune), el Carnaval.", [
    ("En Espagne, les enfants reçoivent traditionnellement leurs cadeaux le 6 janvier grâce aux :", "*Reyes Magos*", "*Sanfermines*", "*Fallas*", "*Toros*"),
    ("*la Tomatina* est une fête où l'on :", "se lance des tomates", "danse le tango", "lâche des taureaux", "brûle des statues"),
    ("Les *Fallas* (statues brûlées en mars) ont lieu à :", "Valence", "Madrid", "Mexico", "Buenos Aires"),
    ("Les *Sanfermines* (lâcher de taureaux) ont lieu à :", "Pampelune", "Séville", "Bogotá", "Lima"),
    ("*la Navidad* signifie :", "Noël", "la naissance", "la navigation", "Pâques"),
    ("*la Semana Santa* correspond à :", "la semaine de Pâques", "la semaine de Noël", "la fête nationale", "les vacances d'été"),
    ("Le 31 décembre en Espagne, on mange à minuit :", "douze raisins", "une galette", "des crêpes", "un gâteau au chocolat"),
    ("*¿Qué celebramos hoy?* signifie :", "Que fêtons-nous aujourd'hui ?", "Que mangeons-nous aujourd'hui ?", "Quel jour sommes-nous ?", "Qui est célèbre aujourd'hui ?"),
])
fixed("rei", "Héros et héroïnes qui inspirent : Simón Bolívar (libérateur), Frida Kahlo (peintre), Rigoberta Menchú (prix Nobel de la paix), Don Quijote (héros de Cervantes). Contes et légendes : érase una vez (il était une fois), el dragón, la bruja (la sorcière), el príncipe.", [
    ("*Érase una vez...* signifie :", "Il était une fois...", "C'est la vérité...", "Une fois encore...", "Il y a une fois..."),
    ("*la bruja* signifie :", "la sorcière", "la brume", "la princesse", "la brosse"),
    ("Le héros de Cervantes qui combat des moulins à vent est :", "Don Quijote", "El Cid", "Zorro", "Simón Bolívar"),
    ("Simón Bolívar est surnommé :", "*el Libertador*", "*el Conquistador*", "*el Rey*", "*el Pintor*"),
    ("Frida Kahlo était :", "une peintre mexicaine", "une chanteuse espagnole", "une reine", "une footballeuse"),
    ("Le héros médiéval espagnol Rodrigo Díaz de Vivar est surnommé :", "*el Cid*", "*el Zorro*", "*el Greco*", "*el Libertador*"),
    ("*el dragón* signifie :", "le dragon", "le drapeau", "le drame", "le dragueur"),
    ("*la leyenda* signifie :", "la légende", "la lecture", "la loi", "la leçon"),
])
fixed("len", "L'espagnol est la langue maternelle d'environ 500 millions de personnes, dans plus de 20 pays. Il contient beaucoup de mots d'origine arabe (souvent en al- : almohada, azúcar, aceite, ojalá) et des mots amérindiens (chocolate, tomate, aguacate, huracán).", [
    ("L'espagnol est la langue officielle d'environ :", "20 pays", "5 pays", "50 pays", "2 pays"),
    ("Le mot *ojalá* (pourvu que) vient de :", "l'arabe", "l'anglais", "l'allemand", "le grec"),
    ("Le mot *chocolate* vient :", "du nahuatl (Aztèques)", "de l'arabe", "du latin", "de l'anglais"),
    ("Le mot *azúcar* (sucre) vient de :", "l'arabe", "du quechua", "du français", "du basque"),
    ("Le pays hispanophone qui compte le plus d'habitants est :", "le Mexique", "l'Espagne", "l'Argentine", "Cuba"),
    ("L'espagnol vient principalement :", "du latin", "de l'arabe", "du grec", "du celte"),
    ("*huracán* (ouragan) vient :", "d'une langue amérindienne des Caraïbes", "de l'arabe", "du latin", "de l'anglais"),
    ("Le seul pays d'Afrique où l'espagnol est langue officielle est :", "la Guinée équatoriale", "le Maroc", "le Sénégal", "l'Égypte"),
])
fixed("len", "Las piedras hablan : les monuments racontent l'histoire. L'Alhambra (Grenade, art musulman), l'aqueduc de Ségovie (romain), la Sagrada Familia (Gaudí, Barcelone), Machu Picchu (Incas, Pérou), Chichén Itzá (Mayas, Mexique).", [
    ("L'Alhambra, palais de l'époque musulmane, se trouve à :", "Grenade", "Madrid", "Barcelone", "Mexico"),
    ("L'aqueduc de Ségovie a été construit par :", "les Romains", "les Arabes", "les Aztèques", "les Incas"),
    ("La Sagrada Familia est l'œuvre de :", "Gaudí", "Picasso", "Goya", "Velázquez"),
    ("Machu Picchu est une cité :", "inca, au Pérou", "maya, au Mexique", "romaine, en Espagne", "aztèque, en Colombie"),
    ("Chichén Itzá est une cité :", "maya, au Mexique", "inca, au Pérou", "romaine, en Espagne", "arabe, en Andalousie"),
    ("*Las piedras hablan* signifie :", "Les pierres parlent", "Les pierres tombent", "Les pierres pèsent", "Les places parlent"),
    ("La mosquée-cathédrale de Cordoue témoigne de la présence :", "musulmane en Espagne", "romaine en Amérique", "aztèque en Espagne", "inca en Andalousie"),
    ("La Sagrada Familia se trouve à :", "Barcelone", "Séville", "Valence", "Bilbao"),
])
fixed("mex", "Le Mexique : capitale Mexico (Ciudad de México), environ 130 millions d'habitants, drapeau vert-blanc-rouge avec un aigle sur un cactus, monnaie : el peso. Ses habitants : los mexicanos.", [
    ("La capitale du Mexique est :", "Mexico (Ciudad de México)", "Guadalajara", "Cancún", "Monterrey"),
    ("La monnaie du Mexique est :", "*el peso*", "*el euro*", "*el dólar*", "*el sol*"),
    ("Sur le drapeau mexicain, on voit :", "un aigle sur un cactus", "un soleil", "un taureau", "un château"),
    ("Le Mexique compte environ :", "130 millions d'habitants", "13 millions d'habitants", "47 millions d'habitants", "1 milliard d'habitants"),
    ("Le pays voisin au nord du Mexique est :", "les États-Unis", "le Canada", "le Guatemala", "Cuba"),
    ("Les habitants du Mexique sont :", "*los mexicanos*", "*los mexicos*", "*los mexicenses*", "*los mejicinos*"),
    ("La civilisation qui a fondé Tenochtitlan (aujourd'hui Mexico) est :", "les Aztèques", "les Incas", "les Romains", "les Mapuches"),
    ("La langue officielle de fait du Mexique est :", "l'espagnol", "le portugais", "l'anglais", "le nahuatl seulement"),
])
fixed("mex", "Nature et patrimoine mexicains : les pyramides de Teotihuacan, la péninsule du Yucatán et ses cenotes (puits naturels), les volcans (Popocatépetl), le papillon monarque, les plages de Cancún.", [
    ("Les *cenotes* du Yucatán sont :", "des puits naturels d'eau douce", "des volcans", "des pyramides", "des marchés"),
    ("Le Popocatépetl est :", "un volcan", "un fleuve", "une pyramide", "un plat"),
    ("Les grandes pyramides du Soleil et de la Lune se trouvent à :", "Teotihuacan", "Cancún", "Acapulco", "Tijuana"),
    ("Le papillon qui migre chaque hiver vers le Mexique est :", "le monarque", "le machaon", "le paon du jour", "le sphinx"),
    ("Cancún, station balnéaire célèbre, est au bord de :", "la mer des Caraïbes", "la Méditerranée", "l'océan Indien", "la mer du Nord"),
    ("La péninsule du Yucatán était le territoire des :", "Mayas", "Incas", "Romains", "Guaranis"),
    ("*el volcán* signifie :", "le volcan", "le vol", "la volaille", "le village"),
    ("*la pirámide* signifie :", "la pyramide", "le pirate", "la piscine", "le pire"),
])
fixed("mex", "Saveurs du Mexique : el maíz (maïs) est à la base de la tortilla mexicaine, des tacos et des enchiladas ; el aguacate (avocat) pour le guacamole ; el chile (piment) ; el mole (sauce au cacao) ; el chocolate.", [
    ("La tortilla mexicaine est faite à base de :", "maïs", "pommes de terre", "riz", "œufs"),
    ("*el aguacate* signifie :", "l'avocat (fruit)", "l'avocat (métier)", "l'eau chaude", "l'agneau"),
    ("Le guacamole est fait avec :", "de l'avocat", "de la tomate seulement", "du fromage", "du chocolat"),
    ("*el chile* (au Mexique) signifie :", "le piment", "le Chili", "le chou", "le citron"),
    ("*el mole* est :", "une sauce au cacao et aux piments", "un dessert glacé", "une boisson", "un poisson"),
    ("*el maíz* signifie :", "le maïs", "la maison", "le mois", "le marais"),
    ("Le cacao était déjà consommé par :", "les Aztèques et les Mayas", "les Romains", "les Vikings", "les Grecs"),
    ("*picante* signifie :", "épicé, piquant", "picoré", "pas cher", "piqué"),
])
fixed("mex", "La Fête des Morts (el Día de Muertos, 1er et 2 novembre, patrimoine de l'UNESCO) : on honore les défunts avec un autel (la ofrenda), des fleurs orange (cempasúchil), des têtes de mort en sucre (calaveras), le pan de muerto et la Catrina.", [
    ("Le *Día de Muertos* se fête :", "les 1er et 2 novembre", "le 25 décembre", "le 6 janvier", "le 14 juillet"),
    ("*la ofrenda* est :", "un autel avec des offrandes", "une chanson", "un costume", "une danse"),
    ("Les *calaveras* en sucre représentent :", "des têtes de mort", "des fleurs", "des animaux", "des étoiles"),
    ("La *Catrina* est :", "un squelette de femme élégante", "une sainte", "une reine aztèque", "une danseuse de flamenco"),
    ("Les fleurs du *Día de Muertos* (cempasúchil) sont :", "orange", "bleues", "noires", "blanches"),
    ("Le *Día de Muertos* est surtout :", "une fête joyeuse pour se souvenir des défunts", "une fête triste interdite", "une fête militaire", "une fête de la récolte"),
    ("*el pan de muerto* est :", "un pain sucré préparé pour la fête", "un pain pour les animaux", "un plat salé de Noël", "un gâteau d'anniversaire"),
    ("Le *Día de Muertos* est inscrit au patrimoine de :", "l'UNESCO", "l'ONU seulement", "la FIFA", "l'Union européenne"),
])
fixed("gra", "Le futur proche : ir au présent + a + infinitif (voy a comer, vamos a jugar). On n'oublie pas la préposition a.", [
    ("« Je vais manger » se dit :", "*voy a comer*", "*voy comer*", "*vaya comer*", "*voy de comer*"),
    ("« Nous allons jouer » se dit :", "*vamos a jugar*", "*vamos jugar*", "*van a jugar*", "*vamos en jugar*"),
    ("*Mañana ... a visitar el museo* (ellos) :", "*van*", "*vamos*", "*voy*", "*vas*"),
    ("« Tu vas voir » se dit :", "*vas a ver*", "*va a ver*", "*vas ver*", "*vais a ver*"),
    ("*Este verano, ... a ir a Nouméa* (yo) :", "*voy*", "*va*", "*vas*", "*vamos*"),
    ("« Elle va chanter » se dit :", "*va a cantar*", "*va cantar*", "*vas a cantar*", "*van a cantar*"),
    ("« Vous allez danser » (vosotros) se dit :", "*vais a bailar*", "*van a bailar*", "*vamos a bailar*", "*vais bailar*"),
    ("Le futur proche se forme avec :", "*ir a* + infinitif", "*ser* + infinitif", "*tener* + infinitif", "*estar a* + infinitif"),
])
fixed("gra", "estar + gérondif = être en train de : -ar → -ando (hablando), -er/-ir → -iendo (comiendo, viviendo). pasarse el tiempo + gérondif = passer son temps à.", [
    ("« Je suis en train de lire » se dit :", "*estoy leyendo*", "*soy leyendo*", "*estoy leer*", "*tengo leyendo*"),
    ("Le gérondif de *hablar* est :", "*hablando*", "*hablendo*", "*hablado*", "*hablar*"),
    ("Le gérondif de *comer* est :", "*comiendo*", "*comando*", "*comido*", "*comendo*"),
    ("Le gérondif de *escribir* est :", "*escribiendo*", "*escribando*", "*escrito*", "*escribendo*"),
    ("*Los niños ... jugando en la playa* :", "*están*", "*son*", "*hay*", "*tienen*"),
    ("*Se pasa el tiempo ...* (il passe son temps à dormir)", "*durmiendo*", "*dormiendo*", "*dormir*", "*dormido*"),
    ("« Nous sommes en train de manger » se dit :", "*estamos comiendo*", "*somos comiendo*", "*estamos comer*", "*están comiendo*"),
    ("*estar + gérondif* exprime :", "une action en cours", "une action passée", "une obligation", "un futur"),
])
fixed("gra", "L'impératif courant (tú) = 3e personne du présent : habla, come, escribe. Irréguliers : ven (viens), pon (mets), haz (fais), di (dis), sal (sors), ten (tiens), ve (va), sé (sois). Les pronoms se collent derrière : siéntate.", [
    ("« Viens ! » (tú) se dit :", "*¡Ven!*", "*¡Viene!*", "*¡Venir!*", "*¡Vienes!*"),
    ("« Fais tes devoirs ! » (tú) :", "*¡Haz los deberes!*", "*¡Hace los deberes!*", "*¡Hacer los deberes!*", "*¡Hago los deberes!*"),
    ("« Écoute ! » (tú) :", "*¡Escucha!*", "*¡Escuchas!*", "*¡Escuchar!*", "*¡Escucho!*"),
    ("« Mets ton manteau ! » (tú) :", "*¡Ponte el abrigo!*", "*¡Pones el abrigo!*", "*¡Poner el abrigo!*", "*¡Te pon el abrigo!*"),
    ("« Assieds-toi ! » (tú) :", "*¡Siéntate!*", "*¡Te sienta!*", "*¡Sentar!*", "*¡Te sientas!*"),
    ("« Dis la vérité ! » (tú) :", "*¡Di la verdad!*", "*¡Dice la verdad!*", "*¡Decir la verdad!*", "*¡Digo la verdad!*"),
    ("« Sors ! » (tú) :", "*¡Sal!*", "*¡Sale!*", "*¡Salir!*", "*¡Salgo!*"),
    ("« Lis le texte ! » (tú) :", "*¡Lee el texto!*", "*¡Leer el texto!*", "*¡Leo el texto!*", "*¡Lees el texto!*"),
])
fixed("gra", "L'imparfait : -ar → -aba, -abas, -aba, -ábamos, -abais, -aban ; -er/-ir → -ía, -ías, -ía, -íamos, -íais, -ían. Irréguliers : ser (era), ir (iba), ver (veía). Il décrit et exprime l'habitude dans le passé.", [
    ("*Cuando era pequeño, ... al fútbol* (yo, jugar) :", "*jugaba*", "*jugué*", "*juego*", "*jugaré*"),
    ("Imparfait de *ser*, 1re personne :", "*era*", "*fui*", "*soy*", "*seré*"),
    ("Imparfait de *ir*, 3e personne :", "*iba*", "*fue*", "*va*", "*irá*"),
    ("Imparfait de *comer*, 1re personne du pluriel :", "*comíamos*", "*comimos*", "*comemos*", "*comábamos*"),
    ("Imparfait de *ver*, 1re personne :", "*veía*", "*vi*", "*veo*", "*vía*"),
    ("Imparfait de *hablar*, 3e personne du pluriel :", "*hablaban*", "*hablaron*", "*hablan*", "*hablían*"),
    ("*Mi abuela ... en Lifou* (vivir, imparfait) :", "*vivía*", "*vivaba*", "*vive*", "*vivió*"),
    ("*Antes, nosotros ... en la playa cada domingo* (estar) :", "*estábamos*", "*estuvimos*", "*estamos*", "*estíamos*"),
])
fixed("gra", "Apocope (A2) : devant un nom masculin singulier, bueno → buen, malo → mal, primero → primer, tercero → tercer, uno → un, alguno → algún, ninguno → ningún ; grande → gran devant tout nom singulier.", [
    ("*Es un ... chico* (bueno) :", "*buen*", "*bueno*", "*buena*", "*bon*"),
    ("*Hace ... tiempo* (malo) :", "*mal*", "*malo*", "*mala*", "*males*"),
    ("*el ... día de clase* (primero) :", "*primer*", "*primero*", "*prima*", "*primo*"),
    ("*una ... ciudad* (grande) :", "*gran*", "*grande*", "*granda*", "*grando*"),
    ("*el ... piso* (tercero) :", "*tercer*", "*tercero*", "*terce*", "*tres*"),
    ("*No tengo ... libro* (ninguno) :", "*ningún*", "*ninguno*", "*ninguna*", "*nada*"),
    ("*una ... amiga* (bueno) :", "*buena*", "*buen*", "*bueno*", "*buenas*"),
    ("*¿Tienes ... problema?* (alguno) :", "*algún*", "*alguno*", "*alguna*", "*algo*"),
])
fixed("gra", "Démonstratifs : este/esta/estos/estas (ce…-ci, proche de moi), ese/esa/esos/esas (ce…-là, proche de toi), aquel/aquella/aquellos/aquellas (ce…-là-bas, loin). Vouvoiement : usted/ustedes + 3e personne.", [
    ("*... libro* (ce livre-ci, près de moi) :", "*este*", "*esta*", "*estos*", "*aquella*"),
    ("*... casas* (ces maisons-là, près de toi) :", "*esas*", "*esos*", "*estas*", "*aquel*"),
    ("*... montañas* (ces montagnes là-bas, loin) :", "*aquellas*", "*aquellos*", "*estas*", "*esa*"),
    ("*... chica* (cette fille-ci) :", "*esta*", "*este*", "*estas*", "*ese*"),
    ("Pour vouvoyer une personne, on emploie *usted* avec :", "la 3e personne du singulier", "la 2e personne du singulier", "la 2e personne du pluriel", "l'infinitif"),
    ("« Comment allez-vous, monsieur ? » se dit :", "*¿Cómo está usted?*", "*¿Cómo estás usted?*", "*¿Cómo estáis usted?*", "*¿Cómo estoy usted?*"),
    ("« Vous parlez espagnol ? » (à plusieurs personnes, vouvoiement) :", "*¿Ustedes hablan español?*", "*¿Ustedes habláis español?*", "*¿Usted hablas español?*", "*¿Ustedes hablamos español?*"),
    ("*... árboles* (ces arbres-ci) :", "*estos*", "*estas*", "*esos*", "*aquella*"),
])
fixed("gra", "Pronoms compléments : me, te, lo/la (COD), le (COI), nos, os, los/las, les. Ils se placent avant le verbe conjugué mais se soudent après l'infinitif, le gérondif et l'impératif (enclise) : quiero comprarlo, cómpralo, dímelo.", [
    ("« Je veux l'acheter » (le livre) :", "*quiero comprarlo*", "*quiero lo comprar*", "*lo quiero compra*", "*quiero comprarle*"),
    ("« Achète-le ! » (tú, le pain) :", "*¡Cómpralo!*", "*¡Lo compra!*", "*¡Compra lo!*", "*¡Comprarlo!*"),
    ("« Je la vois » (María) :", "*la veo*", "*veo la*", "*le veo*", "*lo veo*"),
    ("« Dis-le-moi ! » (tú) :", "*¡Dímelo!*", "*¡Dilome!*", "*¡Me lo di!*", "*¡Dime lo!*"),
    ("« Je leur parle » :", "*les hablo*", "*los hablo*", "*hablo les*", "*le hablo*"),
    ("« Il nous regarde » :", "*nos mira*", "*mira nos*", "*os mira*", "*nos miramos*"),
    ("« En train de le lire » (le livre) :", "*leyéndolo*", "*lo leyendo*", "*leyendole*", "*leyendo lo*"),
    ("« Tu dois les faire » (los deberes) :", "*tienes que hacerlos*", "*tienes que los hacer*", "*tienes que hacerles*", "*los tienes hacer*"),
])
fixed("gra", "La phrase : hay que + infinitif (il faut, impersonnel) ; a devant un COD de personne (veo a mi madre) ; se + 3e personne (aquí se habla español) ; comparatifs más… que, menos… que, tan… como.", [
    ("« Il faut étudier » (en général) :", "*hay que estudiar*", "*hay estudiar*", "*es que estudiar*", "*tiene estudiar*"),
    ("« Je vois ma mère » :", "*veo a mi madre*", "*veo mi madre*", "*veo de mi madre*", "*veo en mi madre*"),
    ("« Ici on parle espagnol » :", "*aquí se habla español*", "*aquí on habla español*", "*aquí hablan se español*", "*aquí se hablan español*"),
    ("« Pierre est plus grand que Paul » :", "*Pedro es más alto que Pablo*", "*Pedro es más alto como Pablo*", "*Pedro es tan alto que Pablo*", "*Pedro es más alto de Pablo*"),
    ("« Aussi grand que » se dit :", "*tan alto como*", "*tan alto que*", "*más alto como*", "*tanto alto como*"),
    ("*Busco ... mi hermano* :", "*a*", "*en*", "*de*", "rien"),
    ("« Moins cher que » se dit :", "*menos caro que*", "*menos caro como*", "*más barato como*", "*tan caro que*"),
    ("« Il faut manger des fruits » :", "*hay que comer fruta*", "*hay comer fruta*", "*se debe a comer fruta*", "*es necesario de comer fruta*"),
])
fixed("fon", "L'accent tonique : un mot terminé par une voyelle, n ou s est accentué sur l'avant-dernière syllabe (casa, comen) ; sinon sur la dernière (hablar, español). Sinon, on écrit l'accent : café, árbol, música, canción.", [
    ("Dans *casa*, l'accent tonique tombe sur :", "*ca*", "*sa*", "les deux syllabes", "aucune syllabe"),
    ("Dans *español*, l'accent tonique tombe sur :", "*ñol*", "*es*", "*pa*", "aucune syllabe"),
    ("Quelle orthographe de « chanson » est correcte ?", "*canción*", "*cancion*", "*cancíon*", "*cansión*"),
    ("Dans *música*, l'accent tonique tombe sur :", "*mú*", "*si*", "*ca*", "les deux dernières syllabes"),
    ("Dans *comen*, l'accent tonique tombe sur :", "*co*", "*men*", "les deux syllabes", "aucune syllabe"),
    ("Quelle orthographe de « arbre » est correcte ?", "*árbol*", "*arból*", "*arbol* (sans accent)", "*árból*"),
    ("Dans *hablar*, l'accent tonique tombe sur :", "*blar*", "*ha*", "*bla* et *ha*", "aucune syllabe"),
    ("Quelle orthographe de « café » est correcte ?", "*café*", "*cafe*", "*cáfe*", "*caffé*"),
])
fixed("fon", "Sons propres à l'espagnol : la jota (j, ge, gi) se prononce comme un r raclé du fond de la gorge ; la ceta (z, ce, ci) comme le th anglais en Espagne ; rr est roulé ; ll et y ≈ « ill » ; ch = « tch » ; ñ = « gn » ; u se prononce « ou ».", [
    ("Le *j* de *jamón* se prononce :", "comme un r raclé du fond de la gorge", "comme le j français", "comme un y", "il ne se prononce pas"),
    ("Le *ch* de *chico* se prononce :", "« tch »", "« ch » comme en français", "« k »", "« s »"),
    ("Le *ñ* de *España* se prononce :", "« gn »", "« n »", "« ny » nasal français", "« m »"),
    ("Le *u* de *luna* se prononce :", "« ou »", "« u » comme en français", "« eu »", "« o »"),
    ("Le *rr* de *perro* est :", "roulé", "muet", "prononcé comme le r français", "prononcé « l »"),
    ("Le *z* de *zapato* (Espagne) se prononce comme :", "le th anglais", "le z français", "un s sonore", "un ts"),
    ("Le *ll* de *llamar* se prononce environ :", "« ill » (comme y)", "« l » double", "« j »", "« ch »"),
    ("Le *g* de *gente* se prononce :", "comme la jota", "comme le g de gare", "comme le j français", "il est muet"),
])
