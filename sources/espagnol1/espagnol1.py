"""Banque Espagnol 1ère (LV2, cycle terminal, niveau B1) :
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

# Banque Espagnol 1ère (LV2, cycle terminal, niveau B1) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
TR = lambda fr: f"Comment dit-on « {fr} » en espagnol ?"
SENS = lambda es: f"Que signifie « *{es}* » ?"
QE = lambda es: f"Que veut dire « *{es}* » ?"
BT = lambda fr: f"Quelle est la bonne traduction de « {fr} » ?"
CP = lambda es: f"Quel mot complète la phrase « *{es}* » ?"

# ============================================================ IDENTITÉS ET ÉCHANGES
lot("ide", "Identités : *el mestizaje* (le métissage), *las raíces* (les racines), *el sentimiento de pertenencia* (l'appartenance), *la integración*, *el desarraigo* (le déracinement).", [
    Q(QE("el mestizaje"), "le métissage", "le mystère", "le métier", "la messe"),
    Q(QE("el desarraigo"), "le déracinement", "le désarroi", "le désordre", "le dérangement"),
    Q(QE("el sentimiento de pertenencia"), "le sentiment d'appartenance", "le sentiment de pertinence", "le sentiment de perte", "le sentiment de puissance"),
    Q(QE("la acogida"), "l'accueil", "l'accolade", "la cueillette", "l'accusation"),
    Q(QE("el choque cultural"), "le choc culturel", "le chocolat culturel", "la chute culturelle", "le choix culturel"),
    Q(QE("la lengua materna"), "la langue maternelle", "la langue de la mère uniquement", "la langue étrangère", "la maternité"),
    Q(QE("los rasgos"), "les traits (caractéristiques)", "les rasoirs", "les rages", "les rangs"),
    Q(QE("el bilingüismo"), "le bilinguisme", "le billet", "le binôme", "le bilan"),
])
lot("ide", "Les migrations : *el emigrante* (qui part), *el inmigrante* (qui arrive), *el refugiado*, *el sin papeles* (le sans-papiers), *la patera* (petite embarcation de migrants).", [
    Q(QE("la patera"), "la petite embarcation de migrants", "la patrie", "la poêle", "la patère"),
    Q(QE("el sin papeles"), "le sans-papiers", "celui qui n'a pas de cahier", "le papetier", "le sans-abri"),
    Q(QE("el refugiado"), "le réfugié", "le refusé", "le réfrigérateur", "le réformé"),
    Q(QE("pedir asilo"), "demander l'asile", "demander un lit", "aller à la crèche", "demander de l'aide à l'école"),
    Q(QE("la valla de Melilla"), "la clôture de Melilla", "la vallée de Melilla", "la ville de Melilla", "le valet de Melilla"),
    Q(QE("el coyote (en la frontera)"), "le passeur", "l'animal sauvage uniquement", "le douanier", "le garde-frontière"),
    Q(QE("las remesas"), "l'argent envoyé à la famille restée au pays", "les remises en magasin", "les entrepôts", "les ramées"),
    Q(QE("la fuga de cerebros"), "la fuite des cerveaux", "la fugue des enfants", "l'évasion d'une prison", "la fatigue mentale"),
])
lot("ide", "Le tourisme : *el turismo de masas*, *la masificación* (le surtourisme), *los alojamientos turísticos* (les meublés touristiques), *el mochilero* (routard).", [
    Q(QE("la masificación turística"), "le surtourisme", "le massage touristique", "la masse salariale", "la mastication"),
    Q(QE("el mochilero"), "le routard", "le moustique", "le mocassin", "le mouchoir"),
    Q(QE("los pisos turísticos"), "les meublés de tourisme", "les pistes de ski", "les étages d'un hôtel", "les piscines"),
    Q(QE("el turismo sostenible"), "le tourisme durable", "le tourisme soutenu par l'État", "le tourisme de luxe", "le tourisme de masse"),
    Q(QE("la temporada alta"), "la haute saison", "la grande température", "la longue saison", "la saison des pluies"),
    Q(QE("el crucero"), "la croisière", "le carrefour", "la croix", "le crustacé"),
    Q(QE("la gentrificación"), "l'embourgeoisement d'un quartier", "la gentillesse", "la générosité", "la génération"),
    Q(QE("el visitante"), "le visiteur", "le vice", "le visage", "la vitrine"),
])
lot("ide", "Les langues en Espagne et en Amérique : *el castellano*, *el catalán*, *el euskera* (basque), *el gallego*, *el quechua*, *el guaraní* ; *el voseo* (emploi de *vos*).", [
    Q("En espagnol, la langue basque s'appelle :", "*el euskera*", "*el vasco latino*", "*el gallego*", "*el bable*"),
    Q("Le *voseo*, c'est employer *vos* à la place de *tú*, notamment :", "en Argentine", "en Espagne", "au Mexique", "en Galice"),
    Q("Avec le *voseo*, « tu as » se dit :", "*vos tenés*", "*vos tienes*", "*vos tenéis*", "*vos tiene*"),
    Q("Le *seseo*, prononcer le *z* comme un *s*, est typique :", "de l'Amérique latine et de l'Andalousie", "de Madrid", "de la Catalogne uniquement", "du Pays basque"),
    Q("En Amérique latine, *ustedes* remplace :", "*vosotros*", "*nosotros*", "*ellos* uniquement", "*tú*"),
    Q("Au Mexique, « voiture » se dit souvent :", "*carro*", "*coche*", "*auto de caballo*", "*vehiculito*"),
    Q("En Espagne, « téléphone portable » se dit *móvil* ; en Amérique latine, on dit souvent :", "*celular*", "*telefonito*", "*portátil*", "*inalámbrico*"),
    Q("En Argentine, « jus » se dit *jugo* ; en Espagne, on dit :", "*zumo*", "*jugo*", "*refresco*", "*batido*"),
])
lot("ide", "Les stéréotypes et la diversité : *el tópico* (le cliché), *el prejuicio* (le préjugé), *la tolerancia*, *la convivencia* (le vivre-ensemble), *el rechazo* (le rejet).", [
    Q(QE("el tópico"), "le cliché", "le topique", "le sujet de dissertation", "la topographie"),
    Q(QE("el prejuicio"), "le préjugé", "le préjudice", "le procès", "le premier juge"),
    Q(QE("la convivencia"), "le vivre-ensemble", "la convenance", "la conviction", "la convivialité d'un repas"),
    Q(QE("el rechazo"), "le rejet", "le réchaud", "la recherche", "le récit"),
    Q(QE("la xenofobia"), "la peur ou le rejet des étrangers", "la peur des espaces fermés", "la peur du vide", "l'amour des étrangers"),
    Q(QE("superar los prejuicios"), "dépasser les préjugés", "supérer les préjudices", "avoir des préjugés", "créer des préjugés"),
    Q(QE("la mezcla de culturas"), "le mélange des cultures", "la mesure des cultures", "le mépris des cultures", "la messe des cultures"),
    Q(QE("sentirse extranjero"), "se sentir étranger", "se sentir étrange", "sentir l'étranger", "être de l'extérieur"),
])
lot("ide", "La nostalgie et l'exil : *echar de menos* / *extrañar* (manquer, regretter), *la añoranza* (nostalgie), *volver a su tierra* (rentrer chez soi).", [
    Q(SENS("Echo de menos mi país."), "Mon pays me manque.", "Je jette mon pays.", "Je vois moins mon pays.", "Je quitte mon pays."),
    Q(SENS("Extraño a mi familia."), "Ma famille me manque.", "Ma famille est étrange.", "J'ai une famille étrangère.", "J'oublie ma famille."),
    Q(SENS("Siento añoranza."), "J'ai de la nostalgie.", "Je sens l'année passer.", "Je suis en colère.", "J'ai de l'angoisse."),
    Q(SENS("Algún día volveré a mi tierra."), "Un jour, je retournerai dans mon pays.", "Un jour, j'ai quitté ma terre.", "Un jour, je volerai la terre.", "Chaque jour, je reviens chez moi."),
    Q(SENS("Me siento dividido entre dos culturas."), "Je me sens partagé entre deux cultures.", "Je me sens divisé par deux.", "Je déteste deux cultures.", "Je vis dans deux villes."),
    Q(SENS("Nunca olvidaré de dónde vengo."), "Je n'oublierai jamais d'où je viens.", "Je ne sais jamais où je vais.", "J'oublie toujours d'où je viens.", "Je ne reviendrai jamais."),
    Q(SENS("Tuvieron que dejarlo todo."), "Ils ont dû tout laisser.", "Ils ont tout gardé.", "Ils ont tout pris.", "Ils devaient tout acheter."),
    Q(SENS("Se marchó en busca de un futuro mejor."), "Il est parti à la recherche d'un avenir meilleur.", "Il a marché vers un meilleur avenir.", "Il a trouvé un avenir meilleur.", "Il est resté pour un avenir meilleur."),
])
lot("ide", "Les échanges : *el intercambio* (l'échange scolaire), *la beca* (la bourse d'études), *el Erasmus*, *el/la anfitrión/a* (l'hôte qui reçoit), *el/la corresponsal* (le correspondant).", [
    Q(QE("la beca"), "la bourse d'études", "le bec", "la bécasse", "le bécot"),
    Q(QE("el intercambio"), "l'échange", "l'interruption", "l'intérieur", "l'intervalle"),
    Q(QE("la familia de acogida"), "la famille d'accueil", "la famille d'origine", "la famille recomposée", "la famille cueillie"),
    Q(QE("el anfitrión"), "l'hôte (qui reçoit)", "l'amphithéâtre", "l'invité", "l'amphore"),
    Q(QE("el / la corresponsal"), "le / la correspondant(e)", "le / la responsable", "le / la courrier", "le / la correcteur(trice)"),
    Q(QE("aprender idiomas"), "apprendre des langues", "apprendre des idioties", "apprendre des idiomes uniquement régionaux", "apprendre à lire"),
    Q(QE("abrirse a otras culturas"), "s'ouvrir à d'autres cultures", "ouvrir d'autres cultures", "fermer les cultures", "abriter d'autres cultures"),
    Q(QE("enriquecerse"), "s'enrichir (personnellement)", "devenir riche uniquement en argent", "s'enfermer", "s'énerver"),
])
lot("ide", "Les migrations hispaniques en chiffres et en mots : *la diáspora*, *el éxodo rural*, *la frontera sur*, *el muro*, *la caravana migrante*.", [
    Q("La *caravana migrante* désigne des milliers de personnes marchant ensemble :", "d'Amérique centrale vers les États-Unis", "d'Espagne vers la France", "du Chili vers l'Argentine", "du Maroc vers l'Algérie"),
    Q("Les villes espagnoles en Afrique du Nord sont :", "Ceuta et Melilla", "Tanger et Rabat", "Oran et Alger", "Tenerife et Las Palmas"),
    Q("Beaucoup de *pateras* tentent d'atteindre :", "les Canaries et le sud de l'Espagne", "les Baléares depuis la France", "Madrid", "les Pyrénées"),
    Q("Le *Programa Bracero* (1942-1964) faisait venir aux États-Unis des travailleurs :", "mexicains", "espagnols", "argentins", "chiliens"),
    Q("La *diáspora venezolana* désigne :", "les millions de Vénézuéliens partis à l'étranger", "une danse vénézuélienne", "un parti politique", "une fête nationale"),
    Q("L'*éxodo rural* est :", "le départ des campagnes vers les villes", "un voyage touristique", "une fête paysanne", "une loi agricole"),
    Q("Les *Chicanos* sont :", "des Américains d'origine mexicaine", "des Espagnols du Sud", "des Argentins d'origine italienne", "des Indiens d'Amazonie"),
    Q("Dans les années 1950-1970, beaucoup d'Espagnols ont émigré pour travailler en :", "France, Allemagne et Suisse", "Chine", "Australie", "Russie"),
])

# ============================================================ ESPACE PRIVÉ ET ESPACE PUBLIC
lot("pub", "L'égalité femmes-hommes : *la igualdad de género*, *el machismo*, *la violencia de género*, *el techo de cristal* (le plafond de verre), *la brecha salarial* (l'écart de salaire).", [
    Q(QE("el techo de cristal"), "le plafond de verre", "le toit en verre d'une maison", "la vitre", "le plafond du cristal"),
    Q(QE("la brecha salarial"), "l'écart de salaire", "la brèche dans le salon", "la fiche de paie", "la hausse de salaire"),
    Q(QE("la violencia de género"), "les violences faites aux femmes", "la violence du genre littéraire", "la violence verbale entre amis", "la violence routière"),
    Q(QE("la conciliación familiar"), "l'équilibre vie familiale / vie professionnelle", "la réconciliation familiale", "le conseil de famille", "la réunion de famille"),
    Q(QE("el machismo"), "le sexisme", "le machinisme", "le mâchonnement", "le matérialisme"),
    Q(QE("las tareas domésticas"), "les tâches ménagères", "les tâches des domestiques uniquement", "les devoirs scolaires", "les animaux domestiques"),
    Q(QE("la paridad"), "la parité", "la parade", "la paresse", "la parenté"),
    Q(QE("el 8 de marzo"), "la Journée internationale des droits des femmes", "la fête nationale espagnole", "la fête du travail", "la fête des mères"),
])
lot("pub", "La vie privée et le numérique : *la privacidad*, *los datos personales*, *la huella digital* (l'empreinte numérique), *el ciberacoso*, *la desconexión digital*.", [
    Q(QE("la huella digital"), "l'empreinte numérique", "l'huile digitale", "l'empreinte de doigt uniquement", "la houle numérique"),
    Q(QE("la privacidad"), "la vie privée", "la privatisation", "la privation", "le privilège"),
    Q(QE("el derecho al olvido"), "le droit à l'oubli", "le droit à l'erreur", "le droit d'olive", "le droit d'auteur"),
    Q(QE("la desconexión digital"), "la déconnexion numérique", "la panne d'électricité", "la fin d'internet", "la déception numérique"),
    Q(QE("el usuario"), "l'utilisateur", "l'usurier", "l'usage", "l'usine"),
    Q(QE("los bulos"), "les fausses rumeurs", "les boules", "les bulles", "les bulletins"),
    Q(QE("el troleo"), "le trolling (provocation en ligne)", "le trolleybus", "le trousseau", "le trot"),
    Q(QE("la exposición en las redes"), "l'exposition sur les réseaux sociaux", "l'exposition de peinture", "l'explosion des réseaux", "l'exportation"),
])
lot("pub", "L'espace public : *la manifestación* (la manifestation), *la pancarta* (la banderole), *la protesta*, *reivindicar* (revendiquer), *la ciudadanía* (la citoyenneté).", [
    Q(QE("la pancarta"), "la banderole", "la pancarte de prix", "le panneau routier", "la pantoufle"),
    Q(QE("reivindicar"), "revendiquer", "revenir", "revendre", "venger"),
    Q(QE("la ciudadanía"), "la citoyenneté", "la cité", "la ville", "la civilité"),
    Q(QE("el voto"), "le vote", "le vœu", "la voûte", "la voix chantée"),
    Q(QE("los indignados"), "les indignés (mouvement de 2011)", "les indigènes", "les indigents", "les indiscrets"),
    Q(QE("la libertad de expresión"), "la liberté d'expression", "la libération express", "la liberté de presse uniquement", "l'expression libre"),
    Q(QE("el ayuntamiento"), "la mairie", "le gouvernement national", "le tribunal", "l'assemblée"),
    Q(QE("la plaza pública"), "la place publique", "la plage publique", "la plaque publique", "la place de parking"),
])
lot("pub", "La famille aujourd'hui : *la familia monoparental / reconstituida*, *el matrimonio igualitario* (mariage pour tous, Espagne 2005), *la natalidad* (natalité), *emanciparse*.", [
    Q(QE("emanciparse"), "quitter le foyer familial, devenir indépendant", "s'émanciper d'une religion uniquement", "émigrer", "se marier"),
    Q(QE("la natalidad"), "la natalité", "la nativité", "la natation", "la nationalité"),
    Q(QE("la familia reconstituida"), "la famille recomposée", "la famille reconstruite après une guerre", "la famille nombreuse", "la famille d'accueil"),
    Q("L'Espagne a autorisé le mariage entre personnes de même sexe en :", "2005", "1975", "1992", "2020"),
    Q(QE("la tasa de natalidad"), "le taux de natalité", "la tasse de natation", "la taxe de naissance", "le nombre de mariages"),
    Q(QE("el envejecimiento de la población"), "le vieillissement de la population", "l'envie de la population", "la population de vieux livres", "l'enrichissement de la population"),
    Q(QE("seguir viviendo con los padres"), "continuer à vivre chez ses parents", "suivre ses parents", "vivre comme ses parents", "aller vivre chez ses parents"),
    Q(QE("el divorcio"), "le divorce", "la division", "le dévouement", "le délire"),
])
lot("pub", "Exprimer l'opinion avec nuance : *creo que* + indicatif, *no creo que* + subjonctif ; *es lógico / normal / injusto que* + subjonctif ; *está claro que* + indicatif.", [
    Q(CP("No creo que la situación … fácil. (ser)"), "*sea*", "*es*", "*será*", "*fue*"),
    Q(CP("Está claro que las mujeres … menos. (cobrar)"), "*cobran*", "*cobren*", "*cobrasen*", "*cobrar*"),
    Q(CP("Es injusto que no … los mismos derechos. (tener, ellas)"), "*tengan*", "*tienen*", "*tendrán*", "*tener*"),
    Q(CP("Creo que la igualdad … importante. (ser)"), "*es*", "*sea*", "*fuera*", "*ser*"),
    Q(CP("Es normal que los jóvenes … independencia. (querer)"), "*quieran*", "*quieren*", "*querrán*", "*querer*"),
    Q(CP("Me parece lógico que … el teletrabajo. (crecer)"), "*crezca*", "*crece*", "*crecerá*", "*crecer*"),
    Q(CP("Es evidente que las redes … influencia. (tener)"), "*tienen*", "*tengan*", "*tuvieran*", "*tener*"),
    Q(CP("No me parece bien que … tus datos. (compartir, tú)"), "*compartas*", "*compartes*", "*compartirás*", "*compartir*"),
])
lot("pub", "Les institutions : *el Gobierno*, *el Congreso de los Diputados*, *el Senado*, *el Rey* (chef de l'État), *el presidente del Gobierno* (chef du gouvernement), *las elecciones*.", [
    Q("En Espagne, le chef de l'État est :", "le roi", "le président du gouvernement", "le président du Sénat", "le maire de Madrid"),
    Q("Le chef du gouvernement espagnol s'appelle :", "*el presidente del Gobierno*", "*el primer ministro de la Corona*", "*el canciller*", "*el gobernador*"),
    Q("Le Parlement espagnol (*Cortes Generales*) est composé du Congrès des députés et :", "du Sénat", "du Conseil d'État", "de la Cour suprême", "du roi"),
    Q("Au Mexique, le chef de l'État est :", "un président élu", "un roi", "un empereur", "un gouverneur nommé par l'Espagne"),
    Q("La Constitution espagnole actuelle date de :", "1978", "1931", "1812", "2004"),
    Q(QE("las elecciones generales"), "les élections législatives nationales", "les élections municipales", "le choix général", "les sélections sportives"),
    Q(QE("el escaño"), "le siège de député", "l'escalier", "l'échantillon", "l'escarpin"),
    Q(QE("la abstención"), "l'abstention", "l'abstraction", "l'absence d'eau", "l'attention"),
])
lot("pub", "Les connecteurs pour argumenter : *en primer lugar* (premièrement), *además* (de plus), *por un lado… por otro* (d'un côté… de l'autre), *en cambio* (en revanche), *por lo tanto* (donc), *en conclusión*.", [
    Q(SENS("por lo tanto"), "donc", "pour autant", "pour le moment", "par ailleurs"),
    Q(SENS("en cambio"), "en revanche", "en échange d'argent", "en changeant", "en plus"),
    Q(SENS("en primer lugar"), "premièrement", "en premier plan", "au premier étage", "le premier lieu touristique"),
    Q(SENS("es decir"), "c'est-à-dire", "il faut dire", "c'est dit", "il est dit que"),
    Q(SENS("sin embargo"), "cependant", "sans embargo commercial", "sans doute", "en effet"),
    Q(SENS("a pesar de"), "malgré", "à peser", "à cause de", "après"),
    Q(SENS("en resumen"), "en résumé", "en reprise", "en réserve", "en résidence"),
    Q(SENS("por consiguiente"), "par conséquent", "pour suivre", "par conviction", "pour commencer"),
])
lot("pub", "Traduction : attention aux faux amis ! *Embarazada* = enceinte, *constipado* = enrhumé, *la carpeta* = le classeur, *molestar* = déranger, *largo* = long.", [
    Q(SENS("Está embarazada."), "Elle est enceinte.", "Elle est embarrassée.", "Elle est embrassée.", "Elle est en colère."),
    Q(SENS("Estoy constipado."), "Je suis enrhumé.", "Je suis constipé.", "Je suis content.", "Je suis consterné."),
    Q(SENS("¿Te molesta?"), "Ça te dérange ?", "Il te moleste ?", "Tu es malade ?", "Tu as mal ?"),
    Q(SENS("la carpeta"), "le classeur (pochette)", "le tapis", "la carpe", "la casquette"),
    Q(SENS("un camino largo"), "un long chemin", "un large chemin", "un chemin lent", "un chemin léger"),
    Q(SENS("Estoy en el salón."), "Je suis dans le salon (la pièce).", "Je suis au salon de l'auto.", "Je suis sale.", "Je suis au salon de coiffure."),
    Q(SENS("Mi novia es muy simpática."), "Ma petite amie est très sympathique.", "Ma nouvelle est très sympathique.", "Ma fiancée de demain est très sympa.", "Ma voisine est très sympathique."),
    Q(SENS("el éxito"), "le succès", "la sortie", "l'excitation", "l'exil"),
])

# ============================================================ ART ET POUVOIR
lot("art", "L'art engagé : Goya (*Los desastres de la guerra*), Picasso (*Guernica*), les muralistes mexicains (Rivera, Orozco, Siqueiros), la *Nueva Canción* chilienne.", [
    Q("*Los desastres de la guerra* est une série de gravures de :", "Goya", "Picasso", "Velázquez", "Dalí"),
    Q("Les trois grands muralistes mexicains sont Rivera, Orozco et :", "Siqueiros", "Botero", "Miró", "Sorolla"),
    Q("La *Nueva Canción* chilienne (Víctor Jara, Violeta Parra) était une musique :", "engagée et populaire", "de cour royale", "religieuse", "électronique"),
    Q("*Guernica* est exposé aujourd'hui au musée :", "Reina Sofía de Madrid", "du Prado", "Guggenheim de Bilbao", "du Louvre"),
    Q("*Guernica* n'est revenu en Espagne qu'en 1981 car Picasso voulait attendre :", "le retour de la démocratie", "sa propre mort", "la fin de la guerre froide", "les Jeux olympiques"),
    Q("La chanson *Gracias a la vida* est de :", "Violeta Parra", "Shakira", "Julio Iglesias", "Rosalía"),
    Q("Les muralistes mexicains peignaient sur les murs pour que l'art soit :", "accessible à tous", "caché", "réservé aux riches", "temporaire"),
    Q("La gravure *El sueño de la razón produce monstruos*, de la série *Los caprichos*, est de :", "Goya", "Picasso", "Dalí", "Gaudí"),
])
lot("art", "Art et pouvoir : *la propaganda*, *la censura*, *el mecenas* (le mécène), *el retrato oficial* (le portrait officiel), *el artista comprometido* (l'artiste engagé).", [
    Q(QE("la censura"), "la censure", "le recensement", "la ceinture", "le centre"),
    Q(QE("el mecenas"), "le mécène", "le mécanicien", "le méchant", "le médecin"),
    Q(QE("el artista comprometido"), "l'artiste engagé", "l'artiste compromis dans un scandale", "l'artiste compris", "l'artiste promis"),
    Q(QE("la propaganda"), "la propagande", "la propriété", "la proposition", "la promenade"),
    Q(QE("el retrato"), "le portrait", "la retraite", "le retard", "le rétroviseur"),
    Q(QE("la obra maestra"), "le chef-d'œuvre", "l'œuvre du maître d'école", "le travail du maître d'œuvre", "l'œuvre d'un élève"),
    Q(QE("el lienzo"), "la toile (de peinture)", "le lien", "le linge", "le lion"),
    Q(QE("denunciar"), "dénoncer", "renoncer", "annoncer", "dénouer"),
])
lot("art", "Velázquez, peintre de cour de Philippe IV : *Las Meninas* (1656) montre l'infante Marguerite, ses suivantes, et le peintre lui-même au travail.", [
    Q("*Las Meninas* de Velázquez représente au centre :", "l'infante Marguerite", "la reine Isabelle", "le roi Philippe II à cheval", "une famille de paysans"),
    Q("Dans *Las Meninas*, le peintre s'est représenté lui-même :", "devant une grande toile", "à cheval", "dans un miroir uniquement", "endormi"),
    Q("Le roi et la reine apparaissent dans *Las Meninas* :", "dans un miroir au fond", "au premier plan", "sur un trône au centre", "ils n'apparaissent pas"),
    Q("Velázquez était le peintre officiel du roi :", "Philippe IV", "Charles Quint", "Ferdinand VII", "Alphonse XIII"),
    Q("Les *meninas* sont :", "les demoiselles d'honneur de l'infante", "les servantes de cuisine", "les sœurs du roi", "les danseuses de flamenco"),
    Q("Picasso a peint en 1957 une série de tableaux inspirés :", "des *Meninas* de Velázquez", "de *Guernica*", "de *Don Quijote*", "de la Sagrada Familia"),
    Q("Goya a peint *La familia de Carlos IV*, un portrait de cour souvent jugé :", "peu flatteur pour la famille royale", "très flatteur", "inachevé", "abstrait"),
    Q("Le musée où se trouvent *Las Meninas* est :", "le Prado", "le Reina Sofía", "le Guggenheim", "le musée Picasso de Barcelone"),
])
lot("art", "Décrire une image : *en primer plano* (au premier plan), *al fondo* (au fond), *a la izquierda / derecha*, *en el centro*, *los colores cálidos / fríos*, *el personaje*.", [
    Q(QE("al fondo"), "au fond", "au fondement", "au front", "en surface"),
    Q(QE("en primer plano"), "au premier plan", "en premier lieu", "sur le premier plan d'une maison", "au début du film"),
    Q(QE("los colores cálidos"), "les couleurs chaudes", "les couleurs calmes", "les couleurs claires", "les couleurs froides"),
    Q(QE("la mirada"), "le regard", "le miroir", "la mire", "la merveille"),
    Q(QE("la luz y la sombra"), "la lumière et l'ombre", "la lune et le sombre", "la lumière et le soleil", "le jour et la nuit"),
    Q(QE("el cuadro"), "le tableau", "le cadre uniquement", "le carré", "la cour"),
    Q(QE("el autorretrato"), "l'autoportrait", "l'auto-rétro", "le portrait d'auteur", "le rétroviseur"),
    Q(QE("la escultura"), "la sculpture", "l'écriture", "l'écurie", "la culture"),
])
lot("art", "Le cinéma hispanique : Almodóvar (Espagne), Buñuel (surréalisme), Guillermo del Toro et Alfonso Cuarón (Mexique), *el cortometraje*, *el guion* (le scénario).", [
    Q("Pedro Almodóvar est un réalisateur :", "espagnol", "mexicain", "argentin", "chilien"),
    Q("*Roma* (2018), film en noir et blanc, est d'Alfonso Cuarón, réalisateur :", "mexicain", "espagnol", "cubain", "colombien"),
    Q("Luis Buñuel a réalisé avec Dalí le film surréaliste :", "*Un chien andalou*", "*Volver*", "*Coco*", "*El laberinto del fauno*"),
    Q("*El laberinto del fauno* (2006) a été réalisé par :", "Guillermo del Toro", "Pedro Almodóvar", "Alejandro Amenábar", "Luis Buñuel"),
    Q(QE("el guion"), "le scénario", "le guide", "le guidon", "le tiret"),
    Q(QE("el rodaje"), "le tournage", "le rodage d'un moteur uniquement", "la ronde", "le rôle"),
    Q(QE("la cartelera"), "la programmation des films à l'affiche", "le cartel", "la carte routière", "le cartable"),
    Q(QE("los subtítulos"), "les sous-titres", "les sous-sols", "les surtitres", "les titres de chapitre"),
])
lot("art", "La musique et la société : *la letra* (les paroles), *el estribillo* (le refrain), *el cantautor* (auteur-compositeur), *la canción protesta* (chanson contestataire).", [
    Q(QE("la letra de una canción"), "les paroles d'une chanson", "la lettre d'une chanson", "la partition", "le rythme"),
    Q(QE("el estribillo"), "le refrain", "l'étrier", "la strophe", "le tribunal"),
    Q(QE("el cantautor"), "l'auteur-compositeur-interprète", "le chanteur d'opéra", "le cantonnier", "le chef de chœur"),
    Q(QE("la canción protesta"), "la chanson contestataire", "la chanson qui proteste contre la pluie", "la chanson d'amour", "la chanson pour enfants"),
    Q(QE("el ritmo"), "le rythme", "le rite", "la rime", "le risque"),
    Q(QE("la gira"), "la tournée", "la girafe", "le tournesol", "la girouette"),
    Q(QE("el éxito musical"), "le tube (succès)", "la sortie musicale", "l'excitation", "l'exit"),
    Q(QE("el himno"), "l'hymne", "l'hymen", "le hiver", "l'humour"),
])
lot("art", "Les dictateurs dans la fiction : *la novela del dictador* (García Márquez, *El otoño del patriarca* ; Vargas Llosa, *La fiesta del Chivo* sur Trujillo).", [
    Q("*La fiesta del Chivo* de Vargas Llosa raconte la dictature de Trujillo en :", "République dominicaine", "Argentine", "Espagne", "Cuba"),
    Q("*El otoño del patriarca* est un roman sur un dictateur, écrit par :", "Gabriel García Márquez", "Miguel de Cervantes", "Federico García Lorca", "Jorge Luis Borges"),
    Q("*Yo el Supremo* d'Augusto Roa Bastos porte sur le dictateur Francia, au :", "Paraguay", "Pérou", "Chili", "Mexique"),
    Q("La *novela del dictador* est un genre littéraire typique :", "d'Amérique latine", "du Moyen Âge espagnol", "de la poésie baroque", "du théâtre grec"),
    Q("*Ay, Carmela!* (Sanchis Sinisterra) se passe pendant :", "la guerre civile espagnole", "la conquête du Mexique", "la révolution cubaine", "les Jeux olympiques"),
    Q("*Los girasoles ciegos* et *La lengua de las mariposas* évoquent :", "la guerre civile et ses suites", "la conquête de l'Amérique", "la vie à la cour royale", "l'Espagne musulmane"),
    Q("*La casa de Bernarda Alba* de Lorca montre une mère qui :", "enferme ses filles dans le deuil", "part en voyage", "devient reine", "dirige une usine"),
    Q("Federico García Lorca a été assassiné en 1936 par :", "les nationalistes au début de la guerre civile", "les républicains", "l'armée française", "des bandits mexicains"),
])
lot("art", "L'architecture : Gaudí (modernisme catalan), l'Alhambra (art nazari), la Mezquita (art califal), le Guggenheim de Gehry, la Cité des arts et des sciences de Calatrava (Valence).", [
    Q("Le style de Gaudí s'appelle :", "le modernisme catalan", "le baroque", "le cubisme", "l'art roman"),
    Q("La Cité des arts et des sciences de Valence est l'œuvre de :", "Santiago Calatrava", "Antoni Gaudí", "Frank Gehry", "Ricardo Bofill"),
    Q("Le musée Guggenheim de Bilbao a été conçu par l'architecte :", "Frank Gehry", "Gaudí", "Le Corbusier", "Calatrava"),
    Q("L'Alhambra a été construite par la dynastie musulmane des :", "Nasrides", "Habsbourg", "Bourbons", "Incas"),
    Q("La *Casa Batlló* et la *Pedrera* sont à :", "Barcelone", "Madrid", "Séville", "Bilbao"),
    Q("La cathédrale de Burgos est un chef-d'œuvre de l'art :", "gothique", "aztèque", "moderne", "nasride"),
    Q("Le *Park Güell* de Barcelone est célèbre pour ses :", "mosaïques colorées", "statues romaines", "pyramides", "gratte-ciel"),
    Q("Le *mudéjar* est un style qui mélange :", "art chrétien et art musulman", "art inca et art aztèque", "art grec et art romain", "art moderne et art gothique uniquement"),
])

# ============================================================ CONJUGAISON AVANCÉE
TN = lambda es: f"À quel temps est le verbe « *{es}* » ?"
lot("con", "Reconnaître les temps : futur *-ré*, conditionnel *-ría*, imparfait *-aba/-ía*, subjonctif imparfait *-ra/-se*, prétérit *-é, -ó, -aron*.", [
    Q(TN("hablaríamos"), "conditionnel", "futur", "imparfait", "subjonctif imparfait"),
    Q(TN("hablaremos"), "futur", "conditionnel", "présent", "prétérit"),
    Q(TN("habláramos"), "subjonctif imparfait", "conditionnel", "imparfait", "futur"),
    Q(TN("hablábamos"), "imparfait", "subjonctif imparfait", "conditionnel", "prétérit"),
    Q(TN("hablemos"), "subjonctif présent", "présent", "prétérit", "impératif avec vosotros"),
    Q(TN("hablamos ayer"), "prétérit", "présent", "imparfait", "subjonctif présent"),
    Q(TN("habrá hablado"), "futur antérieur", "conditionnel passé", "plus-que-parfait", "passé composé"),
    Q(TN("habría hablado"), "conditionnel passé", "futur antérieur", "plus-que-parfait", "subjonctif plus-que-parfait"),
])
CDP = lambda v, s: f"Conjugue *{v}* au conditionnel passé avec « *{s}* »."
lot("con", "Conditionnel passé : *habría, habrías, habría, habríamos, habríais, habrían* + participe passé (*habría venido* = je serais venu).", [
    Q(CDP("venir", "yo"), "*habría venido*", "*habría venir*", "*hubiera venido*", "*vendría venido*"),
    Q(CDP("hacer", "tú"), "*habrías hecho*", "*habrías hacido*", "*harías hecho*", "*hubieras hecho*"),
    Q(CDP("decir", "ella"), "*habría dicho*", "*habría decido*", "*diría dicho*", "*habrá dicho*"),
    Q(CDP("ver", "nosotros"), "*habríamos visto*", "*habríamos veído*", "*veríamos visto*", "*habremos visto*"),
    Q(CDP("poder", "vosotros"), "*habríais podido*", "*podríais podido*", "*habréis podido*", "*habríais pudido*"),
    Q(CDP("ir", "ellos"), "*habrían ido*", "*habrían ído*", "*irían ido*", "*habrían yendo*"),
    Q(CDP("escribir", "yo"), "*habría escrito*", "*habría escribido*", "*escribiría escrito*", "*hube escrito*"),
    Q(CDP("volver", "tú"), "*habrías vuelto*", "*habrías volvido*", "*volverías vuelto*", "*habrás vuelto*"),
])
SPQ = lambda v, s: f"Conjugue *{v}* au subjonctif plus-que-parfait avec « *{s}* »."
lot("con", "Subjonctif plus-que-parfait : *hubiera* (ou *hubiese*), *hubieras, hubiera, hubiéramos, hubierais, hubieran* + participe passé.", [
    Q(SPQ("saber", "yo"), "*hubiera sabido*", "*habría sabido*", "*había sabido*", "*hubiera sepido*"),
    Q(SPQ("estudiar", "tú"), "*hubieras estudiado*", "*habrías estudiado*", "*hubieras estudiando*", "*has estudiado*"),
    Q(SPQ("llegar", "ella"), "*hubiera llegado*", "*habría llegado*", "*había llegado*", "*hubiera llegando*"),
    Q(SPQ("ganar", "nosotros"), "*hubiéramos ganado*", "*habríamos ganado*", "*hubiéramos ganando*", "*hubimos ganado*"),
    Q(SPQ("hacer", "vosotros"), "*hubierais hecho*", "*hubierais hacido*", "*habríais hecho*", "*hubisteis hecho*"),
    Q(SPQ("ver", "ellos"), "*hubieran visto*", "*hubieran veído*", "*habrían visto*", "*hubieron visto*"),
    Q(SPQ("decir", "yo"), "*hubiera dicho*", "*hubiera decido*", "*habría dicho*", "*hube dicho*"),
    Q(SPQ("poner", "ella"), "*hubiera puesto*", "*hubiera ponido*", "*habría puesto*", "*hubo puesto*"),
])
lot("con", "Hypothèse dans le passé (irréel du passé) : *si* + subjonctif plus-que-parfait → conditionnel passé : *si hubiera sabido, habría venido* (si j'avais su, je serais venu).", [
    Q(CP("Si lo … sabido, habría venido. (yo)"), "*hubiera*", "*habría*", "*había*", "*haya*"),
    Q(CP("Si hubieras estudiado, … aprobado."), "*habrías*", "*hubieras*", "*habías*", "*has*"),
    Q(CP("Si … llovido, no habríamos salido."), "*hubiera*", "*habría*", "*había*", "*ha*"),
    Q(CP("Si me lo hubieras dicho, te … ayudado. (yo)"), "*habría*", "*hubiera habido*", "*había*", "*he*"),
    Q(CP("Si … tenido dinero, habrían viajado. (ellos)"), "*hubieran*", "*habrían*", "*habían*", "*han*"),
    Q(CP("Si hubiéramos salido antes, no … perdido el tren."), "*habríamos*", "*hubiéramos habido*", "*habíamos*", "*hemos*"),
    Q(CP("Si … nacido en México, hablarías español. (tú)"), "*hubieras*", "*habrías*", "*habías*", "*has*"),
    Q(CP("Si hubiera sabido la verdad, no … aceptado. (ella)"), "*habría*", "*había*", "*hubo*", "*ha*"),
])
FA = lambda v, s: f"Conjugue *{v}* au futur antérieur avec « *{s}* »."
lot("con", "Futur antérieur : *habré, habrás, habrá, habremos, habréis, habrán* + participe passé. Il sert aussi à faire une supposition sur le passé (*habrá salido* = il a dû sortir).", [
    Q(FA("terminar", "yo"), "*habré terminado*", "*habría terminado*", "*hubiera terminado*", "*habré terminando*"),
    Q(FA("salir", "él"), "*habrá salido*", "*habría salido*", "*había salido*", "*habrá salir*"),
    Q(FA("llegar", "nosotros"), "*habremos llegado*", "*habríamos llegado*", "*habemos llegado*", "*hubimos llegado*"),
    Q(FA("comer", "tú"), "*habrás comido*", "*habrías comido*", "*has comido*", "*habrás comiendo*"),
    Q(FA("hacer", "ellos"), "*habrán hecho*", "*habrán hacido*", "*habrían hecho*", "*harán hecho*"),
    Q(SENS("Ya habrá llegado a casa."), "Il a dû déjà arriver chez lui.", "Il serait arrivé chez lui.", "Il arrivera chez lui.", "Il était arrivé chez lui."),
    Q(SENS("¿Dónde habré puesto las llaves?"), "Où ai-je bien pu mettre les clés ?", "Où mettrai-je les clés ?", "Où avais-je mis les clés ?", "Où mettrais-je les clés ?"),
    Q(SENS("Cuando vuelvas, habré terminado."), "Quand tu reviendras, j'aurai fini.", "Quand tu reviens, j'ai fini.", "Si tu revenais, j'aurais fini.", "Quand tu es revenu, j'avais fini."),
])
lot("con", "Verbes à irrégularité au prétérit : *andar → anduve*, *conducir → conduje*, *traer → traje*, *caber → cupe*, *querer → quise*, *saber → supe*, *poner → puse*, *dormir → durmió*.", [
    Q("Prétérit de *andar* avec *yo* :", "*anduve*", "*andé*", "*andí*", "*anduví*"),
    Q("Prétérit de *conducir* avec *ellos* :", "*condujeron*", "*conducieron*", "*condujieron*", "*conducían*"),
    Q("Prétérit de *traer* avec *yo* :", "*traje*", "*traí*", "*traigué*", "*trají*"),
    Q("Prétérit de *querer* avec *él* :", "*quiso*", "*querió*", "*quisió*", "*quería*"),
    Q("Prétérit de *saber* avec *nosotros* :", "*supimos*", "*sabimos*", "*sabíamos*", "*supemos*"),
    Q("Prétérit de *dormir* avec *ella* :", "*durmió*", "*dormió*", "*duermió*", "*dormía*"),
    Q("Prétérit de *pedir* avec *ellos* :", "*pidieron*", "*pedieron*", "*pidían*", "*pideron*"),
    Q("Prétérit de *poner* avec *tú* :", "*pusiste*", "*poniste*", "*pusistes*", "*ponías*"),
])
lot("con", "L'impératif négatif utilise toujours le subjonctif présent : *no hables*, *no comáis*, *no lo hagas*, *no te preocupes*, *no os vayáis*.", [
    Q(TR("Ne t'inquiète pas. (tú)"), "*No te preocupes.*", "*No te preocupas.*", "*No preocúpate.*", "*No te preocupar.*"),
    Q(TR("Ne partez pas. (vosotros)"), "*No os vayáis.*", "*No os vais.*", "*No idos.*", "*No os vayan.*"),
    Q(TR("Ne le fais pas. (tú)"), "*No lo hagas.*", "*No lo haces.*", "*No hazlo.*", "*No lo haz.*"),
    Q(TR("Ne me dis rien. (tú)"), "*No me digas nada.*", "*No me dices nada.*", "*No dime nada.*", "*No me di nada.*"),
    Q(TR("Ne fumez pas. (ustedes)"), "*No fumen.*", "*No fuman.*", "*No fumad.*", "*No fuméis ustedes.*"),
    Q(TR("Ne sors pas. (tú)"), "*No salgas.*", "*No sales.*", "*No sal.*", "*No salir tú.*"),
    Q(TR("Ne vous asseyez pas. (vosotros)"), "*No os sentéis.*", "*No sentaos.*", "*No os sentáis.*", "*No os sentad.*"),
    Q(TR("N'aie pas peur. (tú)"), "*No tengas miedo.*", "*No tienes miedo.*", "*No ten miedo.*", "*No tener miedo.*"),
])
lot("con", "*Ojalá* + subjonctif présent = souhait réalisable (*ojalá venga*) ; + subjonctif imparfait = souhait peu probable (*ojalá viniera*) ; + plus-que-parfait = regret (*ojalá hubiera venido*).", [
    Q(SENS("Ojalá apruebe."), "Pourvu que je réussisse.", "Si seulement j'avais réussi.", "J'ai réussi, heureusement.", "Je réussirai peut-être."),
    Q(SENS("Ojalá tuviera más tiempo."), "Si seulement j'avais plus de temps.", "Pourvu que j'aie eu le temps.", "J'aurai plus de temps.", "J'avais plus de temps."),
    Q(SENS("Ojalá hubiera estudiado más."), "Si seulement j'avais étudié davantage.", "Pourvu que j'étudie plus.", "J'étudierai plus.", "J'avais assez étudié."),
    Q(CP("Ojalá mañana … sol. (hacer)"), "*haga*", "*hace*", "*hará*", "*hizo*"),
    Q(CP("Ojalá … aquí ahora. (estar, tú)"), "*estuvieras*", "*estás*", "*estarás*", "*estabas*"),
    Q(CP("Ojalá no … ocurrido el accidente. (haber)"), "*hubiera*", "*habría*", "*había*", "*ha*"),
    Q(CP("Ojalá … la lotería algún día. (ganar, yo)"), "*gane*", "*gano*", "*ganaré*", "*gané*"),
    Q(CP("Ojalá … ricos, pero no lo somos. (ser, nosotros)"), "*fuéramos*", "*somos*", "*seremos*", "*seamos ya*"),
])

# ============================================================ GRAMMAIRE ET EXPRESSION
lot("gra", "Concession : *aunque* + indicatif (fait réel), + subjonctif (hypothèse) ; *a pesar de que* ; *por más que* / *por mucho que* + subjonctif (avoir beau).", [
    Q(BT("Il a beau crier, personne ne l'écoute."), "*Por más que grite, nadie lo escucha.*", "*Aunque grita bello, nadie lo escucha.*", "*Por gritar bien, nadie lo escucha.*", "*Grita mucho porque nadie lo escucha.*"),
    Q(BT("Même s'il pleut, nous sortirons."), "*Aunque llueva, saldremos.*", "*Aunque llueve, saldríamos.*", "*Si llueve, saldremos.*", "*Aunque lloverá, saldremos.*"),
    Q(BT("Bien qu'il soit tard, je travaille."), "*Aunque es tarde, trabajo.*", "*Aunque sea tarde, trabajé.*", "*Porque es tarde, trabajo.*", "*Aunque fue tarde, trabajaré.*"),
    Q(BT("Malgré la pluie, nous avons joué."), "*A pesar de la lluvia, jugamos.*", "*A pesar la lluvia, jugamos.*", "*Por la lluvia, jugamos.*", "*Pese a que la lluvia, jugamos.*"),
    Q(BT("Tu as beau étudier, c'est difficile."), "*Por mucho que estudies, es difícil.*", "*Por mucho que estudias bien, es difícil.*", "*Estudias bello, es difícil.*", "*Aunque estudiarás, es difícil.*"),
    Q(BT("Bien qu'il soit riche, il n'est pas heureux."), "*Aunque es rico, no es feliz.*", "*Aunque sea rico, no fue feliz.*", "*Como es rico, no es feliz.*", "*Aunque está rico, no es feliz.*"),
    Q(BT("Même si tu ne me crois pas, c'est vrai."), "*Aunque no me creas, es verdad.*", "*Aunque no me crees, sería verdad.*", "*Si no me crees, es verdad.*", "*Aunque no me creerás, es verdad.*"),
    Q(BT("Bien que nous ayons gagné, il est triste."), "*Aunque hemos ganado, está triste.*", "*Aunque ganemos, está triste.*", "*Aunque hubiéramos ganado, estará triste.*", "*Porque hemos ganado, está triste.*"),
])
lot("gra", "But : *para* + infinitif (même sujet), *para que* + subjonctif (sujets différents) ; *a fin de que*, *con el fin de* (afin de).", [
    Q(CP("Estudio … aprobar."), "*para*", "*para que*", "*por*", "*a fin que*"),
    Q(CP("Te lo explico para que lo … (entender, tú)"), "*entiendas*", "*entiendes*", "*entender*", "*entendieras*"),
    Q(CP("Lo dijo para que todos lo … (saber)"), "*supieran*", "*saben*", "*sepan ayer*", "*sabían*"),
    Q(CP("Trabajan con el fin de … su vida. (mejorar)"), "*mejorar*", "*mejoren*", "*mejoran*", "*mejoraran*"),
    Q(CP("Habla despacio para que te … (comprender, ellos)"), "*comprendan*", "*comprenden*", "*comprender*", "*comprendían*"),
    Q(CP("Ahorro dinero … viajar."), "*para*", "*para que*", "*por que*", "*porque*"),
    Q(CP("Los padres trabajaban para que sus hijos … estudiar. (poder)"), "*pudieran*", "*puedan ayer*", "*podían*", "*podrán*"),
    Q(CP("Cierra la ventana para que no … frío. (entrar)"), "*entre*", "*entra*", "*entrar*", "*entrará*"),
])
lot("gra", "Temps : *cuando* + subjonctif pour le futur ; *en cuanto* (dès que), *hasta que* (jusqu'à ce que), *antes de que* (avant que) + subjonctif ; *después de* + infinitif.", [
    Q(CP("En cuanto … te llamo. (llegar, yo)"), "*llegue*", "*llego*", "*llegaré*", "*llegara*"),
    Q(CP("Esperaré hasta que … (volver, tú)"), "*vuelvas*", "*vuelves*", "*volverás*", "*volvías*"),
    Q(CP("Después de … , salimos. (comer)"), "*comer*", "*comamos*", "*comemos*", "*comido*"),
    Q(CP("Cuando … mayor, seré piloto. (ser, yo)"), "*sea*", "*seré*", "*soy*", "*fuera*"),
    Q(CP("Antes de que … , termina el trabajo. (anochecer)"), "*anochezca*", "*anochece*", "*anochecerá*", "*anochecer*"),
    Q(CP("Cuando … pequeño, vivía en Lima. (ser, yo)"), "*era*", "*sea*", "*fuera*", "*seré*"),
    Q(CP("Me dijo que me llamaría en cuanto … (llegar, él)"), "*llegara*", "*llegue*", "*llegaba*", "*llegó*"),
    Q(CP("Siempre que … tiempo, leo. (tener, yo)"), "*tengo*", "*tenga*", "*tendré*", "*tuviera*"),
])
lot("gra", "Les relatifs avec préposition : *el que, la que, los que, las que* (*la casa en la que vivo*) ; *lo que* = ce que ; *cuyo/a/os/as* = dont (s'accorde avec ce qui suit).", [
    Q(CP("No entiendo … dices."), "*lo que*", "*el que*", "*que lo*", "*cual*"),
    Q(CP("Es la ciudad en … nací."), "*la que*", "*lo que*", "*el que*", "*cuya*"),
    Q(CP("El escritor … novelas leo es chileno."), "*cuyas*", "*cuyos*", "*cuya*", "*que sus*"),
    Q(CP("Los amigos con … viajé son mexicanos."), "*los que*", "*lo que*", "*las que*", "*cuyos*"),
    Q(CP("Todo … quiero es dormir."), "*lo que*", "*el que*", "*que*", "*cuyo*"),
    Q(CP("La razón por … no vino es un misterio."), "*la que*", "*lo que*", "*el que*", "*que*"),
    Q(CP("Es una artista … obra es famosa."), "*cuya*", "*cuyo*", "*que su*", "*la que*"),
    Q(CP("El problema del … te hablé está resuelto."), "*que*", "*cual que*", "*lo que*", "*cuyo*"),
])
lot("gra", "Traduire « c'est … qui / que » : *es … quien* (personne), *es … lo que* (chose), *es aquí donde* (lieu), *fue entonces cuando* (temps).", [
    Q(BT("C'est mon frère qui a gagné."), "*Es mi hermano quien ha ganado.*", "*Es mi hermano que ha ganado.*", "*Mi hermano es que ganó.*", "*Es mi hermano lo que ha ganado.*"),
    Q(BT("C'est ici que j'habite."), "*Es aquí donde vivo.*", "*Es aquí que vivo.*", "*Aquí es que vivo.*", "*Es aquí lo que vivo.*"),
    Q(BT("C'est la musique que j'aime."), "*Es la música lo que me gusta.*", "*Es la música que me gusta mucho que.*", "*Es la música quien me gusta.*", "*La música es que me gusta.*"),
    Q(BT("C'est alors qu'il est parti."), "*Fue entonces cuando se fue.*", "*Fue entonces que se fue.*", "*Es entonces que se va.*", "*Fue entonces donde se fue.*"),
    Q(BT("Ce sont les jeunes qui protestent."), "*Son los jóvenes quienes protestan.*", "*Son los jóvenes que protestan.*", "*Es los jóvenes quien protesta.*", "*Son los jóvenes lo que protestan.*"),
    Q(BT("C'est en 1492 que Colomb arrive."), "*Fue en 1492 cuando llegó Colón.*", "*Fue en 1492 que llega Colón.*", "*Es en 1492 donde llegó Colón.*", "*Fue en 1492 lo que llegó Colón.*"),
    Q(BT("C'est pour ça que je suis venu."), "*Por eso he venido.*", "*Es por eso que soy venido.*", "*Es por eso lo que vine de.*", "*Para eso es que vine.*"),
    Q(BT("C'est elle qui me l'a dit."), "*Fue ella quien me lo dijo.*", "*Fue ella que me lo dijo.*", "*Es ella lo que me lo dijo.*", "*Fue ella cuando me lo dijo.*"),
])
lot("gra", "Les diminutifs et augmentatifs : *-ito/-ita* (petit, affectueux : *casita*), *-illo*, *-ón/-ona* (grand : *casona*), *-azo* (coup ou très grand : *portazo*).", [
    Q(SENS("una casita"), "une petite maison", "une grande maison", "une maison abandonnée", "un casino"),
    Q(SENS("un portazo"), "un claquement de porte", "une grande porte", "un petit port", "un porte-avion"),
    Q(SENS("un cucharón"), "une louche", "une petite cuillère", "un cuisinier", "une cuillerée"),
    Q(SENS("un poquito"), "un tout petit peu", "un petit pot", "un poussin", "beaucoup"),
    Q(SENS("el abuelito"), "le papi (affectueux)", "le grand-père sévère", "l'arrière-grand-père", "le petit-fils"),
    Q(SENS("un golpazo"), "un grand coup", "un petit golfe", "un gros gâteau", "une gorgée"),
    Q(SENS("una ventanilla"), "un guichet (petite fenêtre)", "une grande baie vitrée", "la ventilation", "une vente"),
    Q(SENS("un cochecito"), "une poussette (ou petite voiture)", "un gros camion", "un cochon", "un cocher"),
])
lot("gra", "Traduire « il faut que » : *hay que* + infinitif (général), *tener que* + infinitif (personnel), *es necesario que* + subjonctif, *hace falta que* + subjonctif.", [
    Q(BT("Il faut que tu viennes."), "*Hace falta que vengas.*", "*Hay que vienes.*", "*Hace falta que vienes.*", "*Es necesario de venir tú.*"),
    Q(BT("Il faut protéger la nature."), "*Hay que proteger la naturaleza.*", "*Hay que protejamos la naturaleza.*", "*Falta proteger la naturaleza de.*", "*Es necesario que proteger la naturaleza.*"),
    Q(BT("Il faut que nous parlions."), "*Es necesario que hablemos.*", "*Es necesario que hablamos.*", "*Hay que hablemos.*", "*Hace falta hablamos.*"),
    Q(BT("Je dois partir."), "*Tengo que irme.*", "*Hay que me voy.*", "*Me falta irme.*", "*Tengo irme.*"),
    Q(BT("Il fallait que je travaille."), "*Hacía falta que trabajara.*", "*Hacía falta que trabaje.*", "*Había que trabajo.*", "*Hace falta que trabajaba.*"),
    Q(BT("Il faudra du courage."), "*Hará falta valor.*", "*Habrá que valor.*", "*Falta valor mañana de.*", "*Hay que valor.*"),
    Q(BT("Il ne faut pas oublier."), "*No hay que olvidar.*", "*No hay olvidar.*", "*Hay que no olvidas.*", "*No falta olvidar de.*"),
    Q(BT("Il faut que vous lisiez ce livre."), "*Es necesario que leáis este libro.*", "*Es necesario que leéis este libro.*", "*Hay que leáis este libro.*", "*Hace falta que leer este libro.*"),
])
lot("gra", "Traduire « plus… plus » : *cuanto más… más* ; « de plus en plus » : *cada vez más* ; « autant… que » : *tanto/a/os/as… como* ; « d'autant plus que » : *tanto más cuanto que*.", [
    Q(BT("Plus j'étudie, plus j'apprends."), "*Cuanto más estudio, más aprendo.*", "*Más estudio, más aprendo de.*", "*Tanto estudio como aprendo.*", "*Cada vez estudio, más aprendo.*"),
    Q(BT("de plus en plus cher"), "*cada vez más caro*", "*de más en más caro*", "*más y más caro de*", "*tanto más caro*"),
    Q(BT("autant de livres que toi"), "*tantos libros como tú*", "*tanto libros que tú*", "*tantos libros que tú*", "*tan libros como tú*"),
    Q(BT("de moins en moins de jeunes"), "*cada vez menos jóvenes*", "*de menos en menos jóvenes*", "*menos y menos de jóvenes*", "*tantos menos jóvenes*"),
    Q(BT("Plus il parle, moins je comprends."), "*Cuanto más habla, menos entiendo.*", "*Más habla, menos entiendo de.*", "*Tanto habla como entiendo.*", "*Cuanto habla, menos entiendo más.*"),
    Q(BT("autant d'eau que de lait"), "*tanta agua como leche*", "*tanto agua que leche*", "*tan agua como leche*", "*tanta agua que leche*"),
    Q(BT("Il travaille autant que moi."), "*Trabaja tanto como yo.*", "*Trabaja tan como yo.*", "*Trabaja tanto que yo.*", "*Trabaja tan mucho como yo.*"),
    Q(BT("de plus en plus souvent"), "*cada vez más a menudo*", "*más y más menudo*", "*de más en más a menudo*", "*cada más vez menudo*"),
])

# ============================================================ EXPRESSIONS IDIOMATIQUES
EXP = lambda es: f"Que signifie l'expression « *{es}* » ?"
lot("exp", "Les expressions avec le corps : *costar un ojo de la cara* (coûter les yeux de la tête), *no tener pelos en la lengua* (ne pas mâcher ses mots), *tomar el pelo* (se moquer).", [
    Q(EXP("costar un ojo de la cara"), "coûter très cher", "faire mal aux yeux", "avoir un œil au beurre noir", "regarder en face"),
    Q(EXP("no tener pelos en la lengua"), "ne pas mâcher ses mots", "avoir la langue bien rasée", "ne rien dire", "être chauve"),
    Q(EXP("tomar el pelo"), "se moquer de quelqu'un", "couper les cheveux", "attraper quelqu'un", "s'arracher les cheveux"),
    Q(EXP("estar hasta las narices"), "en avoir ras le bol", "avoir le nez bouché", "être très curieux", "être enrhumé"),
    Q(EXP("echar una mano"), "donner un coup de main", "jeter la main", "serrer la main", "lever la main"),
    Q(EXP("meter la pata"), "faire une gaffe", "mettre les pieds dans le plat de pâtes", "courir vite", "se cacher"),
    Q(EXP("ser uña y carne"), "être inséparables", "se griffer", "être en colère", "être carnivore"),
    Q(EXP("no pegar ojo"), "ne pas fermer l'œil de la nuit", "ne rien voir", "ne pas coller d'affiche", "ne pas frapper"),
])
lot("exp", "Les expressions avec les animaux : *estar como pez en el agua* (comme un poisson dans l'eau), *ponerse como un tomate*… (rougir), *matar dos pájaros de un tiro* (faire d'une pierre deux coups).", [
    Q(EXP("estar como pez en el agua"), "être très à l'aise", "avoir soif", "nager mal", "être mouillé"),
    Q(EXP("matar dos pájaros de un tiro"), "faire d'une pierre deux coups", "chasser les oiseaux", "rater sa cible", "faire deux erreurs"),
    Q(EXP("tener memoria de elefante"), "avoir une très bonne mémoire", "être très gros", "oublier tout", "avoir de grandes oreilles"),
    Q(EXP("ser un gallina"), "être une poule mouillée (peureux)", "être matinal", "être bavard", "être fermier"),
    Q(EXP("buscarle tres pies al gato"), "chercher la petite bête", "perdre son chat", "compter jusqu'à trois", "chercher midi à quatorze heures en courant"),
    Q(EXP("estar como una cabra"), "être un peu fou", "être têtu", "être agile", "vivre à la montagne"),
    Q(EXP("llevarse como el perro y el gato"), "s'entendre comme chien et chat", "aimer les animaux", "avoir deux animaux", "être inséparables"),
    Q(EXP("dar gato por liebre"), "rouler quelqu'un (tromper)", "offrir un chat", "courir vite", "échanger des cadeaux"),
])
lot("exp", "Les expressions avec la nourriture : *ser pan comido* (c'est du gâteau), *ponerse como un tomate* (rougir), *importar un pimiento* (s'en moquer), *estar en la luna* (être dans la lune).", [
    Q(EXP("ser pan comido"), "être très facile", "avoir déjà mangé", "être un gros mangeur", "être fauché"),
    Q(EXP("ponerse como un tomate"), "rougir", "grossir", "mûrir", "s'énerver"),
    Q(EXP("importar un pimiento"), "s'en moquer complètement", "importer des poivrons", "être épicé", "être important"),
    Q(EXP("dar calabazas"), "éconduire, refuser (un amoureux) ou faire échouer", "offrir des citrouilles", "faire la cuisine", "fêter Halloween"),
    Q(EXP("estar como un fideo"), "être très maigre", "être très grand", "avoir faim", "être tout mou"),
    Q(EXP("ser la media naranja"), "être l'âme sœur", "être à moitié d'accord", "être orange", "être à moitié endormi"),
    Q(EXP("ir al grano"), "aller droit au but", "aller au marché", "aller semer", "aller lentement"),
    Q(EXP("sacarle las castañas del fuego a alguien"), "tirer quelqu'un d'affaire", "faire griller des châtaignes", "éteindre un feu", "voler quelqu'un"),
])
lot("exp", "Expressions courantes : *¡Qué más da!* (qu'importe !), *¡Ni hablar!* (pas question !), *¡Menos mal!* (heureusement !), *¡Vaya!* (eh bien ! zut !), *¡Ojo!* (attention !).", [
    Q(EXP("¡Ni hablar!"), "Pas question !", "Ne parle pas !", "Personne ne parle !", "On en parle !"),
    Q(EXP("¡Menos mal!"), "Heureusement !", "Moins mal !", "C'est grave !", "Dommage !"),
    Q(EXP("¡Ojo!"), "Attention !", "Regarde mon œil !", "Bravo !", "Allez !"),
    Q(EXP("¡Qué más da!"), "Qu'importe !", "Donne-moi plus !", "Quel dommage !", "Encore !"),
    Q(EXP("¡No me digas!"), "Pas possible ! (étonnement)", "Ne me dis rien !", "Tais-toi !", "Dis-moi tout !"),
    Q(EXP("¡Venga!"), "Allez !", "Venge-toi !", "Viens demain !", "Attends !"),
    Q(EXP("¡Qué rollo!"), "Quelle barbe !", "Quel rouleau !", "Quelle chance !", "Quelle histoire d'amour !"),
    Q(EXP("¡Vale la pena!"), "Ça vaut la peine !", "Quelle peine !", "Ça fait de la peine !", "C'est pénible !"),
])
lot("exp", "Expressions de temps et de manière : *de vez en cuando* (de temps en temps), *a lo mejor* (peut-être), *de golpe* (d'un coup), *a la vez* (en même temps), *poco a poco*.", [
    Q(EXP("de vez en cuando"), "de temps en temps", "chaque fois", "une fois de plus", "jamais"),
    Q(EXP("a lo mejor"), "peut-être", "au mieux", "le meilleur", "à merveille"),
    Q(EXP("de golpe"), "d'un coup", "par coup de chance", "du golf", "par erreur"),
    Q(EXP("a la vez"), "en même temps", "à la fois suivante", "à la voix", "une fois"),
    Q(EXP("poco a poco"), "petit à petit", "un peu", "peu importe", "à peine"),
    Q(EXP("cuanto antes"), "le plus tôt possible", "autant qu'avant", "avant tout", "combien de temps avant"),
    Q(EXP("de repente"), "soudain", "en se repentant", "de temps en temps", "lentement"),
    Q(EXP("a menudo"), "souvent", "en menu", "rarement", "à la minute"),
])
lot("exp", "Les proverbes : *Más vale tarde que nunca* (mieux vaut tard que jamais), *Dime con quién andas y te diré quién eres*, *En boca cerrada no entran moscas*.", [
    Q(EXP("Más vale tarde que nunca."), "Mieux vaut tard que jamais.", "Il est trop tard.", "Il ne faut jamais être en retard.", "Le temps, c'est de l'argent."),
    Q(EXP("En boca cerrada no entran moscas."), "Le silence est d'or.", "Il faut fermer la porte.", "Les mouches sont dangereuses.", "Qui ne dit mot consent."),
    Q(EXP("Dime con quién andas y te diré quién eres."), "Dis-moi qui tu fréquentes, je te dirai qui tu es.", "Dis-moi où tu vas.", "Marche avec moi.", "Qui se ressemble se ressemble."),
    Q(EXP("A quien madruga, Dios le ayuda."), "Le monde appartient à ceux qui se lèvent tôt.", "Dieu aide les malades.", "Il faut dormir tard.", "Aide-toi et le ciel t'aidera en dormant."),
    Q(EXP("No hay mal que por bien no venga."), "À quelque chose malheur est bon.", "Le mal n'existe pas.", "Tout va mal.", "Le bien et le mal se valent."),
    Q(EXP("Ojos que no ven, corazón que no siente."), "Loin des yeux, loin du cœur.", "L'amour rend aveugle.", "Les yeux sont le miroir de l'âme.", "Il faut voir pour croire."),
    Q(EXP("Perro ladrador, poco mordedor."), "Chien qui aboie ne mord pas.", "Méfie-toi des chiens.", "Le chien est le meilleur ami de l'homme.", "Petit chien, grande voix."),
    Q(EXP("Del dicho al hecho hay mucho trecho."), "Il y a loin de la parole aux actes.", "Ce qui est dit est fait.", "Il faut tenir ses promesses.", "Les paroles s'envolent."),
])
lot("exp", "Expressions avec *dar*, *echar*, *hacer* : *dar la lata* (casser les pieds), *echar la culpa* (rejeter la faute), *hacer caso* (prêter attention), *darse cuenta* (se rendre compte).", [
    Q(EXP("darse cuenta"), "se rendre compte", "se donner un compte", "faire les comptes", "raconter"),
    Q(EXP("hacer caso"), "écouter, prêter attention", "faire un cas", "faire la cuisine", "casser"),
    Q(EXP("dar la lata"), "casser les pieds", "offrir une canette", "donner une claque", "faire du bruit avec une boîte"),
    Q(EXP("echar la culpa"), "rejeter la faute", "chasser le coupable", "avoir honte", "s'excuser"),
    Q(EXP("tener en cuenta"), "tenir compte de", "avoir un compte bancaire", "raconter", "compter sur ses doigts"),
    Q(EXP("dar igual"), "être égal, ça ne fait rien", "donner la même chose", "partager équitablement", "égaliser"),
    Q(EXP("echar una siesta"), "faire la sieste", "jeter une sieste", "rater la sieste", "interdire la sieste"),
    Q(EXP("hacer cola"), "faire la queue", "coller", "faire de la colle", "faire un collier"),
])
lot("exp", "Le registre familier des jeunes : *guay* (génial, Espagne), *chévere* (génial, Colombie / Venezuela), *chido* (génial, Mexique), *la pasta* (l'argent), *currar* (bosser).", [
    Q(SENS("¡Qué guay!"), "Trop bien !", "Quel gué !", "Quelle horreur !", "Quel gai luron !"),
    Q(SENS("¡Qué chévere!"), "Super ! (en Colombie, au Venezuela)", "Quelle chèvre !", "Quelle cheville !", "Quelle chaleur !"),
    Q(SENS("¡Qué chido!"), "Génial ! (au Mexique)", "Quel chien !", "Quelle chute !", "Quel chiffre !"),
    Q(SENS("No tengo pasta."), "Je n'ai pas d'argent.", "Je n'ai pas de pâtes.", "Je n'ai pas de pâte à modeler.", "Je n'ai pas faim."),
    Q(SENS("Mañana curro."), "Demain, je bosse.", "Demain, je cours.", "Demain, je me repose.", "Demain, je fais les courses."),
    Q(SENS("¡Tío, qué fuerte!"), "Mec, c'est dingue !", "Mon oncle est très fort !", "Oncle, c'est fort en goût !", "Mec, tu es costaud !"),
    Q(SENS("Estoy flipando."), "Je n'en reviens pas.", "Je flippe de peur uniquement.", "Je suis en train de flipper au flipper.", "Je m'ennuie."),
    Q(SENS("Es un pringado."), "C'est un pauvre type / un nul.", "C'est un printemps.", "C'est un prince.", "C'est un pique-nique."),
])


# ============================================================ BUILD
THEMES = {"ide": ("Identités et échanges", "C0392B"), "pub": ("Espace privé et espace public", "1F6FA8"),
          "art": ("Art et pouvoir", "2E7D6B"), "con": ("Conjugaison avancée", "6A4C93"),
          "gra": ("Grammaire et expression", "C77F0A"), "exp": ("Expressions idiomatiques", "8A5A2B")}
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
open(f"{OUT}/espagnol1.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'espagnol', "questions ; fallback:", FALLBACK)
