"""Banque Espagnol 4ème (LV2, programme du cycle 4, niveau A1+/A2) :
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

# Banque Espagnol 4ème (LV2, cycle 4, niveau A1+/A2) : 6 thèmes x 8 types x 8 questions.
def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)
TR = lambda fr: f"Comment dit-on « {fr} » en espagnol ?"
SENS = lambda es: f"Que signifie « *{es}* » ?"
QE = lambda es: f"Que veut dire « *{es}* » ?"
BT = lambda fr: f"Quelle est la bonne traduction de « {fr} » ?"
CP = lambda es: f"Quel mot complète la phrase « *{es}* » ?"
CJ = lambda v, s: f"Conjugue *{v}* au présent avec « *{s}* »."
PD = lambda fr: f"Que dit-on en espagnol pour {fr} ?"

# ============================================================ ACHATS, VÊTEMENTS ET ARGENT
lot("ach", "Les vêtements : *la falda* (jupe), *los vaqueros* (jean), *la chaqueta* (veste), *el abrigo* (manteau), *el vestido* (robe).", [
    Q(QE("la falda"), "la jupe", "la robe", "le foulard", "la veste"),
    Q(QE("los vaqueros"), "le jean", "les bottes", "le short", "les chaussettes"),
    Q(QE("la chaqueta"), "la veste", "la chaussette", "la chemise", "la casquette"),
    Q(QE("el abrigo"), "le manteau", "l'abri", "le pull", "le bonnet"),
    Q(QE("la gorra"), "la casquette", "la gorge", "l'écharpe", "la ceinture"),
    Q(QE("los calcetines"), "les chaussettes", "les chaussures", "les caleçons", "les gants"),
    Q(QE("la camisa"), "la chemise", "le tee-shirt", "la jupe", "la veste"),
    Q(QE("el vestido"), "la robe", "le vêtement de sport", "le gilet", "le pantalon"),
])
lot("ach", "Au magasin : *costar* (coûter), *la talla* (la taille), *probarse* (essayer), *caro* (cher), *las rebajas* (les soldes).", [
    Q(SENS("¿Cuánto cuesta?"), "Combien ça coûte ?", "Combien en veux-tu ?", "C'est quelle taille ?", "Quand est-ce que ça ouvre ?"),
    Q(SENS("¿Qué talla tienes?"), "Quelle taille fais-tu ?", "Quelle couleur veux-tu ?", "Quel âge as-tu ?", "Combien as-tu d'argent ?"),
    Q(SENS("Me lo pruebo."), "Je l'essaie.", "Je le prouve.", "Je le prends.", "Je le paie."),
    Q(SENS("Es demasiado caro."), "C'est trop cher.", "C'est assez cher.", "C'est très bon marché.", "C'est trop grand."),
    Q(SENS("Está de rebajas."), "C'est en soldes.", "C'est en rayon.", "C'est épuisé.", "C'est à la caisse."),
    Q(SENS("¿Puedo pagar con tarjeta?"), "Je peux payer par carte ?", "Je peux payer en espèces ?", "Je peux avoir un ticket ?", "Je peux essayer la veste ?"),
    Q(SENS("Me queda grande."), "C'est trop grand pour moi.", "Il me reste un grand.", "Je le garde.", "C'est trop petit pour moi."),
    Q(SENS("¿Algo más?"), "Autre chose ?", "Plus cher ?", "Quelque chose de moins ?", "Encore une fois ?"),
])
PR = lambda es: f"Combien coûte un article à « *{es}* » ?"
lot("ach", "Centaines : *doscientos, trescientos, cuatrocientos, quinientos…* ; *ciento* devant un autre nombre (*ciento veinte*), *cien* tout seul.", [
    Q(PR("cuarenta y dos euros"), "42 euros", "24 euros", "402 euros", "52 euros"),
    Q(PR("ciento veinte euros"), "120 euros", "100 euros", "1 020 euros", "102 euros"),
    Q(PR("quince euros con veinte"), "15,20 euros", "50,20 euros", "15,02 euros", "20,15 euros"),
    Q(PR("noventa y nueve euros"), "99 euros", "19 euros", "79 euros", "90 euros"),
    Q(PR("doscientos euros"), "200 euros", "12 euros", "2 000 euros", "20 euros"),
    Q(PR("trescientos cincuenta euros"), "350 euros", "315 euros", "3 050 euros", "253 euros"),
    Q(PR("setenta y cinco céntimos"), "0,75 euro", "0,65 euro", "75 euros", "0,57 euro"),
    Q(PR("quinientos euros"), "500 euros", "5 000 euros", "50 euros", "105 euros"),
])
DM = lambda es, fr: f"Quel démonstratif traduit « {fr} » dans « *{es}* » ?"
lot("ach", "Ce…-ci : *este, esta, estos, estas* ; ce…-là : *ese, esa, esos, esas*. Accorde avec le nom qui suit.", [
    Q(DM("… camiseta es bonita.", "ce… -ci"), "*Esta*", "*Este*", "*Estas*", "*Esa*"),
    Q(DM("… zapatos son caros.", "ces… -ci"), "*Estos*", "*Estas*", "*Este*", "*Esos*"),
    Q(DM("… jersey es de lana.", "ce… -ci"), "*Este*", "*Esta*", "*Estos*", "*Ese*"),
    Q(DM("… gafas son nuevas.", "ces… -ci"), "*Estas*", "*Estos*", "*Esta*", "*Esas*"),
    Q(DM("… pantalón es azul.", "ce… -là"), "*Ese*", "*Esa*", "*Esos*", "*Este*"),
    Q(DM("… falda es larga.", "ce… -là"), "*Esa*", "*Ese*", "*Esas*", "*Esta*"),
    Q(DM("… calcetines son blancos.", "ces… -là"), "*Esos*", "*Esas*", "*Ese*", "*Estos*"),
    Q(DM("… botas son de cuero.", "ces… -là"), "*Esas*", "*Esos*", "*Esa*", "*Estas*"),
])
AC = lambda es, adj: f"Accorde l'adjectif *{adj}* : « *{es}* »"
lot("ach", "Les couleurs en *-o* s'accordent (*negro, negra, negros, negras*) ; *verde, azul, gris* ne changent qu'au pluriel ; *rosa* et *naranja* sont souvent invariables.", [
    Q(AC("unas botas …", "negro"), "*negras*", "*negros*", "*negra*", "*negro*"),
    Q(AC("una camisa …", "blanco"), "*blanca*", "*blanco*", "*blancas*", "*blancos*"),
    Q(AC("unos pantalones …", "azul"), "*azules*", "*azuls*", "*azul*", "*azulos*"),
    Q(AC("una falda …", "verde"), "*verde*", "*verda*", "*verdes*", "*verdas*"),
    Q(AC("unos calcetines …", "rojo"), "*rojos*", "*rojas*", "*rojo*", "*roja*"),
    Q(AC("unas gorras …", "amarillo"), "*amarillas*", "*amarillos*", "*amarilla*", "*amarillo*"),
    Q(AC("un jersey …", "gris"), "*gris*", "*grisa*", "*grises*", "*griso*"),
    Q(AC("unas chaquetas …", "marrón"), "*marrones*", "*marróns*", "*marrón*", "*marronas*"),
])
lot("ach", "Comparer : *más… que* (plus… que), *menos… que* (moins… que), *tan… como* (aussi… que). Irréguliers : *mejor* (meilleur), *peor* (pire).", [
    Q(TR("plus cher que"), "*más caro que*", "*más caro como*", "*tan caro que*", "*más caro de*"),
    Q(TR("moins grand que"), "*menos grande que*", "*menos grande como*", "*más pequeño de*", "*tan grande que*"),
    Q(TR("aussi beau que"), "*tan bonito como*", "*tan bonito que*", "*más bonito como*", "*tanto bonito como*"),
    Q(TR("meilleur que"), "*mejor que*", "*más bueno como*", "*mejor como*", "*peor que*"),
    Q(TR("pire que"), "*peor que*", "*más malo como*", "*peor como*", "*mejor que*"),
    Q(TR("le plus cher"), "*el más caro*", "*el más caro que*", "*lo más caro como*", "*el muy caro*"),
    Q(TR("aussi grand que"), "*tan alto como*", "*tan alto que*", "*tanto alto como*", "*más alto como*"),
    Q(TR("moins cher que"), "*menos caro que*", "*menos caro como*", "*tan caro que*", "*más barato como*"),
])
lot("ach", "*Gustar*, *encantar* et *quedar* (aller bien, mal…) s'accordent avec la chose : *me queda* + singulier, *me quedan* + pluriel.", [
    Q(CP("Estos pantalones me … bien."), "*quedan*", "*queda*", "*quedo*", "*quedas*"),
    Q(CP("Esta chaqueta te … grande."), "*queda*", "*quedan*", "*quedas*", "*quedo*"),
    Q(CP("¡Me … las zapatillas!"), "*encantan*", "*encanta*", "*encanto*", "*encantas*"),
    Q(CP("¿Te … este color?"), "*gusta*", "*gustan*", "*gustas*", "*gusto*"),
    Q(CP("A ella le … los vestidos largos."), "*encantan*", "*encanta*", "*encantas*", "*encanto*"),
    Q(CP("No nos … la ropa cara."), "*gusta*", "*gustan*", "*gustamos*", "*gusto*"),
    Q(CP("Estas botas me … pequeñas."), "*quedan*", "*queda*", "*quedamos*", "*quedo*"),
    Q(CP("¿Os … las camisetas?"), "*gustan*", "*gusta*", "*gustáis*", "*gusto*"),
])
lot("ach", "Formules utiles en magasin : *¿Cuánto cuesta?*, *¿Tiene otra talla?*, *los probadores* (cabines d'essayage), *en efectivo* (en espèces).", [
    Q(PD("demander le prix"), "*¿Cuánto cuesta?*", "*¿Cuántos años tiene?*", "*¿Qué hora es?*", "*¿Cuántos hay?*"),
    Q(PD("demander une taille plus grande"), "*¿Tiene una talla más grande?*", "*¿Tiene un color más grande?*", "*¿Es más grande que yo?*", "*¿Tiene una talla más pequeña?*"),
    Q(PD("dire que c'est trop cher"), "*Es demasiado caro.*", "*Es muy barato.*", "*Es bastante bonito.*", "*Es demasiado grande.*"),
    Q(PD("demander où sont les cabines d'essayage"), "*¿Dónde están los probadores?*", "*¿Dónde están las cajas?*", "*¿Dónde están los servicios?*", "*¿Dónde está la salida?*"),
    Q(PD("dire qu'on paie en espèces"), "*Pago en efectivo.*", "*Pago con tarjeta.*", "*Pago a plazos.*", "*No pago nada.*"),
    Q(PD("dire qu'on regarde seulement"), "*Solo estoy mirando.*", "*Solo estoy comprando.*", "*Solo estoy probando.*", "*Solo estoy pagando.*"),
    Q(PD("demander une autre couleur"), "*¿Lo tiene en otro color?*", "*¿Lo tiene en otra talla?*", "*¿Lo tiene más barato?*", "*¿Lo tiene en otra tienda?*"),
    Q(PD("demander le ticket de caisse"), "*¿Me da el tique?*", "*¿Me da la vuelta?*", "*¿Me da una bolsa?*", "*¿Me da la talla?*"),
])

# ============================================================ VILLE, TRANSPORTS ET MÉTÉO
lot("vil", "En ville : *la estación* (gare), *el aeropuerto*, *la farmacia*, *la comisaría* (commissariat), *la tienda* (magasin).", [
    Q(QE("la estación de tren"), "la gare", "la station-service", "le port", "l'arrêt de bus"),
    Q(QE("el aeropuerto"), "l'aéroport", "le port", "la gare routière", "le parking"),
    Q(QE("la farmacia"), "la pharmacie", "la ferme", "l'hôpital", "le cabinet médical"),
    Q(QE("la comisaría"), "le commissariat", "la mairie", "la boutique", "la caserne des pompiers"),
    Q(QE("el museo"), "le musée", "la mosquée", "la mairie", "le monument"),
    Q(QE("el supermercado"), "le supermarché", "le marché couvert", "la supérette", "le centre commercial"),
    Q(QE("el estadio"), "le stade", "la station", "le gymnase", "la piscine"),
    Q(QE("la tienda"), "le magasin", "la tente", "le marché", "la tante"),
])
lot("vil", "Indiquer le chemin : *gira a la derecha / a la izquierda* (tourne à droite / à gauche), *sigue todo recto* (continue tout droit), *cruza* (traverse).", [
    Q(SENS("Gira a la derecha."), "Tourne à droite.", "Tourne à gauche.", "Continue tout droit.", "Fais demi-tour."),
    Q(SENS("Sigue todo recto."), "Continue tout droit.", "Suis la rue à droite.", "Arrête-toi ici.", "Retourne en arrière."),
    Q(SENS("Cruza la calle."), "Traverse la rue.", "Longe la rue.", "Prends la rue.", "Quitte la rue."),
    Q(SENS("Está al lado del banco."), "C'est à côté de la banque.", "C'est en face de la banque.", "C'est derrière la banque.", "C'est dans la banque."),
    Q(SENS("Está enfrente de la escuela."), "C'est en face de l'école.", "C'est devant l'école.", "C'est derrière l'école.", "C'est loin de l'école."),
    Q(SENS("Gira a la izquierda."), "Tourne à gauche.", "Tourne à droite.", "Continue tout droit.", "Traverse la place."),
    Q(SENS("Está muy lejos."), "C'est très loin.", "C'est très près.", "C'est très long.", "C'est très tard."),
    Q(SENS("Está detrás del museo."), "C'est derrière le musée.", "C'est devant le musée.", "C'est à côté du musée.", "C'est après le musée."),
])
lot("vil", "Les transports : *en* + véhicule (*en tren, en coche, en avión*), mais *a pie* (à pied).", [
    Q(TR("en train"), "*en tren*", "*a tren*", "*por tren*", "*con tren*"),
    Q(TR("à pied"), "*a pie*", "*en pie*", "*con pies*", "*a pies*"),
    Q(TR("en avion"), "*en avión*", "*a avión*", "*en avion*", "*por avión*"),
    Q(TR("à vélo"), "*en bici*", "*a bici*", "*con bici*", "*de bici*"),
    Q(TR("en voiture"), "*en coche*", "*en carro de caballos*", "*a coche*", "*en voitura*"),
    Q(TR("en bateau"), "*en barco*", "*en bateo*", "*a barco*", "*en barca de pesca*"),
    Q(TR("en métro"), "*en metro*", "*a metro*", "*por metros*", "*en tranvía*"),
    Q(TR("en bus"), "*en autobús*", "*a autobús*", "*en autobuses*", "*en camión*"),
])
lot("vil", "Le temps qu'il fait : *hace calor / frío / sol / viento*, *llueve* (il pleut), *nieva* (il neige), *está nublado* (c'est nuageux).", [
    Q(SENS("Hace calor."), "Il fait chaud.", "Il fait froid.", "Il fait beau.", "Il fait humide."),
    Q(SENS("Llueve."), "Il pleut.", "Il neige.", "Il fait nuit.", "Il y a du vent."),
    Q(SENS("Hace frío."), "Il fait froid.", "Il fait chaud.", "Il fait frais.", "Il fait gris."),
    Q(SENS("Hace sol."), "Il y a du soleil.", "Il fait seul.", "Il fait sec.", "Il y a des nuages."),
    Q(SENS("Nieva."), "Il neige.", "Il pleut.", "C'est nuageux.", "Il gèle."),
    Q(SENS("Hace viento."), "Il y a du vent.", "Il fait beau.", "Il fait vingt degrés.", "Il y a un orage."),
    Q(SENS("Está nublado."), "C'est nuageux.", "Il y a du brouillard.", "Il neige.", "C'est ensoleillé."),
    Q(SENS("Hay tormenta."), "Il y a un orage.", "Il fait doux.", "Il y a de la tourmente.", "Il y a du soleil."),
])
lot("vil", "*Hace* + nom pour le temps (*hace buen tiempo, hace treinta grados*), *hay* pour ce qu'il y a (*hay niebla*). *¿Qué tiempo hace?* = Quel temps fait-il ?", [
    Q(TR("Il fait beau."), "*Hace buen tiempo.*", "*Es buen tiempo.*", "*Hace bien tiempo.*", "*Hay buen tiempo.*"),
    Q(TR("Il fait mauvais."), "*Hace mal tiempo.*", "*Hace malo tiempo.*", "*Está mal tiempo.*", "*Es mal tiempo.*"),
    Q(TR("Il fait 30 degrés."), "*Hace treinta grados.*", "*Es treinta grados.*", "*Hay treinta grados de calor.*", "*Hace trece grados.*"),
    Q(TR("Quel temps fait-il ?"), "*¿Qué tiempo hace?*", "*¿Qué hora es?*", "*¿Cuánto tiempo hace?*", "*¿Qué tiempo es?*"),
    Q(TR("Il fait très chaud."), "*Hace mucho calor.*", "*Hace muy calor.*", "*Es mucho calor.*", "*Hace mucho frío.*"),
    Q(TR("Il y a du brouillard."), "*Hay niebla.*", "*Hace niebla.*", "*Es niebla.*", "*Hay nieve.*"),
    Q(TR("Il pleut beaucoup."), "*Llueve mucho.*", "*Llueve muy.*", "*Nieva mucho.*", "*Hace mucha lluvia de frío.*"),
    Q(TR("En hiver, il neige."), "*En invierno, nieva.*", "*En verano, nieva.*", "*En invierno, llueve.*", "*En invierno, hace nieve.*"),
])
lot("vil", "Situer : *al lado de* (à côté de), *enfrente de* (en face de), *delante de / detrás de* (devant / derrière), *cerca de / lejos de* (près / loin de).", [
    Q(TR("à côté de"), "*al lado de*", "*a lado de*", "*cerca a*", "*al fondo de*"),
    Q(TR("en face de"), "*enfrente de*", "*en cara de*", "*delante a*", "*frente a frente*"),
    Q(TR("derrière"), "*detrás de*", "*delante de*", "*después de*", "*encima de*"),
    Q(TR("devant"), "*delante de*", "*detrás de*", "*antes de*", "*debajo de*"),
    Q(TR("entre"), "*entre*", "*dentro*", "*encima*", "*junto*"),
    Q(TR("près de"), "*cerca de*", "*lejos de*", "*pres de*", "*al lado a*"),
    Q(TR("loin de"), "*lejos de*", "*cerca de*", "*luego de*", "*lejano a*"),
    Q(TR("sous"), "*debajo de*", "*encima de*", "*detrás de*", "*bajo a*"),
])
PRP = lambda es: f"Quelle préposition complète « *{es}* » ?"
lot("vil", "*a* pour la direction (*voy a Madrid*, *a + el = al*), *en* pour le lieu où l'on est et le moyen de transport, *de* pour la provenance (*de + el = del*).", [
    Q(PRP("Voy … cine."), "*al*", "*a el*", "*en el*", "*del*"),
    Q(PRP("Vamos … playa."), "*a la*", "*al*", "*en la*", "*de la*"),
    Q(PRP("Viajo … tren."), "*en*", "*a*", "*de*", "*por el*"),
    Q(PRP("Vengo … colegio."), "*del*", "*de el*", "*al*", "*en el*"),
    Q(PRP("Salgo … casa a las ocho."), "*de*", "*a*", "*en*", "*del*"),
    Q(PRP("Vivo … Nouméa."), "*en*", "*a*", "*al*", "*de*"),
    Q(PRP("Voy … pie al colegio."), "*a*", "*en*", "*de*", "*al*"),
    Q(PRP("El autobús va … aeropuerto."), "*al*", "*en el*", "*del*", "*a la*"),
])
lot("vil", "Le voyage : *viajar* (voyager), *el billete* (le billet), *la habitación* (la chambre), *la maleta* (la valise), *sacar fotos* (prendre des photos).", [
    Q(SENS("Voy a viajar a México."), "Je vais voyager au Mexique.", "Je viens de voyager au Mexique.", "Je voyage souvent au Mexique.", "Je veux habiter au Mexique."),
    Q(SENS("Hacemos una excursión."), "Nous faisons une excursion.", "Nous faisons une exception.", "Nous ratons une excursion.", "Vous faites une excursion."),
    Q(SENS("Reservo una habitación."), "Je réserve une chambre.", "Je garde une habitude.", "Je range une chambre.", "Je loue une maison."),
    Q(SENS("Tengo el billete de avión."), "J'ai le billet d'avion.", "J'ai le billet de banque.", "J'ai raté l'avion.", "J'ai peur de l'avion."),
    Q(SENS("Visitamos el centro histórico."), "Nous visitons le centre historique.", "Nous visitons le centre commercial.", "Vous visitez le centre historique.", "Nous quittons le centre historique."),
    Q(SENS("Me baño en el mar."), "Je me baigne dans la mer.", "Je me lave dans la mer.", "Je me promène au bord de la mer.", "Je bronze à la mer."),
    Q(SENS("Saco muchas fotos."), "Je prends beaucoup de photos.", "Je regarde beaucoup de photos.", "Je supprime beaucoup de photos.", "Je sors beaucoup de photos de mon sac."),
    Q(SENS("Hacemos la maleta."), "Nous faisons la valise.", "Nous défaisons la valise.", "Nous achetons une valise.", "Nous faisons le malin."),
])

# ============================================================ CORPS, SANTÉ ET SPORT
lot("cor", "*Doler* fonctionne comme *gustar* : *me duele* + singulier (*la cabeza*), *me duelen* + pluriel (*los pies*).", [
    Q(CP("Me … la cabeza."), "*duele*", "*duelen*", "*dolor*", "*duelo*"),
    Q(CP("Me … los pies."), "*duelen*", "*duele*", "*duelo*", "*dolores*"),
    Q(CP("¿Te … la garganta?"), "*duele*", "*duelen*", "*dueles*", "*dolor*"),
    Q(CP("A Juan le … las piernas."), "*duelen*", "*duele*", "*duelan*", "*dolor*"),
    Q(CP("Nos … el estómago."), "*duele*", "*duelen*", "*dolemos*", "*duelo*"),
    Q(CP("A mi abuela le … los ojos."), "*duelen*", "*duele*", "*duelo*", "*dueles*"),
    Q(CP("Me … mucho la espalda."), "*duele*", "*duelen*", "*dolor*", "*dueles*"),
    Q(CP("¿Os … los brazos?"), "*duelen*", "*duele*", "*doléis*", "*duelo*"),
])
lot("cor", "Chez le médecin : *tener fiebre* (avoir de la fièvre), *tener tos* (tousser), *estar resfriado* (être enrhumé), *¿Qué te pasa?* (qu'est-ce qui t'arrive ?).", [
    Q(SENS("Tengo fiebre."), "J'ai de la fièvre.", "J'ai faim.", "J'ai froid.", "J'ai peur."),
    Q(SENS("Estoy resfriado."), "Je suis enrhumé.", "Je suis rafraîchi.", "Je suis reposé.", "J'ai froid."),
    Q(SENS("Tengo tos."), "Je tousse.", "J'ai tout.", "J'ai mal au dos.", "J'ai sommeil."),
    Q(SENS("Me duele una muela."), "J'ai mal à une dent.", "J'ai mal au genou.", "J'ai mal à l'oreille.", "J'ai mal au ventre."),
    Q(SENS("Tengo que ir al médico."), "Je dois aller chez le médecin.", "Je viens de chez le médecin.", "Je veux être médecin.", "Je vais à la pharmacie."),
    Q(SENS("Me he roto el brazo."), "Je me suis cassé le bras.", "Je me suis fait mal au bras.", "J'ai un bras rouge.", "Je me suis tordu la cheville."),
    Q(SENS("Tómate este jarabe."), "Prends ce sirop.", "Bois ce jus.", "Mange ce gâteau.", "Prends ce cachet."),
    Q(SENS("¿Qué te pasa?"), "Qu'est-ce qui t'arrive ?", "Qu'est-ce que tu fais ?", "Qu'est-ce que tu passes ?", "Où vas-tu ?"),
])
lot("cor", "Le corps (suite) : *el hombro* (épaule), *la rodilla* (genou), *el cuello* (cou), *la espalda* (dos), *el dedo* (doigt), *la oreja* (oreille).", [
    Q(QE("el hombro"), "l'épaule", "l'homme", "le coude", "la hanche"),
    Q(QE("la rodilla"), "le genou", "la cheville", "la roue", "le mollet"),
    Q(QE("el cuello"), "le cou", "le coude", "le col du pull", "la nuque"),
    Q(QE("la espalda"), "le dos", "l'épaule", "l'épée", "la poitrine"),
    Q(QE("el pie"), "le pied", "la jambe", "le genou", "la pie"),
    Q(QE("el dedo"), "le doigt", "le dé", "l'orteil du pied droit", "le poignet"),
    Q(QE("la oreja"), "l'oreille", "l'œil", "la joue", "l'oreiller"),
    Q(QE("los dientes"), "les dents", "les doigts", "les lèvres", "les gencives"),
])
lot("cor", "Les sports : *el baloncesto* (basket), *la natación* (natation), *el balonmano* (handball), *la vela* (voile), *el buceo* (plongée).", [
    Q(QE("el baloncesto"), "le basket", "le volley", "le football", "le handball"),
    Q(QE("la natación"), "la natation", "la nation", "la plongée", "la voile"),
    Q(QE("el balonmano"), "le handball", "le basket", "le volley", "le rugby"),
    Q(QE("el ciclismo"), "le cyclisme", "le cirque", "le patinage", "la course à pied"),
    Q(QE("el atletismo"), "l'athlétisme", "la gymnastique", "la musculation", "l'aviron"),
    Q(QE("la vela"), "la voile", "la vélo", "le ski", "le surf"),
    Q(QE("el ajedrez"), "les échecs", "les dames", "l'escrime", "le judo"),
    Q(QE("el buceo"), "la plongée", "la boxe", "le bowling", "la pêche"),
])
CO = lambda fr: f"Quel conseil signifie « {fr} » ?"
lot("cor", "L'impératif avec *tú* : même forme que *él* au présent (*bebe, come, descansa*). Irréguliers : *haz* (fais), *ve* (va), *pon* (mets), *sal* (sors).", [
    Q(CO("Bois de l'eau."), "*Bebe agua.*", "*Bebes agua.*", "*Beber agua.*", "*Bebo agua.*"),
    Q(CO("Dors bien."), "*Duerme bien.*", "*Dormes bien.*", "*Dormir bien.*", "*Duermo bien.*"),
    Q(CO("Mange des fruits."), "*Come fruta.*", "*Comes fruta.*", "*Comer fruta.*", "*Como fruta.*"),
    Q(CO("Fais du sport."), "*Haz deporte.*", "*Haces deporte.*", "*Hace deporte.*", "*Hago deporte.*"),
    Q(CO("Repose-toi."), "*Descansa.*", "*Descansas.*", "*Descansar.*", "*Descanso.*"),
    Q(CO("Va chez le médecin."), "*Ve al médico.*", "*Vas al médico.*", "*Ir al médico.*", "*Voy al médico.*"),
    Q(CO("Mets un pull."), "*Ponte un jersey.*", "*Pones un jersey.*", "*Poner un jersey.*", "*Pongo un jersey.*"),
    Q(CO("Sors avec tes amis."), "*Sal con tus amigos.*", "*Sales con tus amigos.*", "*Salir con tus amigos.*", "*Salgo con tus amigos.*"),
])
lot("cor", "L'obligation : *tener que* + infinitif (je dois : *tengo que*) ; *hay que* + infinitif (il faut, pour tout le monde).", [
    Q(TR("Il faut manger équilibré."), "*Hay que comer equilibrado.*", "*Tiene comer equilibrado.*", "*Hay comer equilibrado.*", "*Es que comer equilibrado.*"),
    Q(TR("Je dois m'entraîner."), "*Tengo que entrenar.*", "*Tengo entrenar.*", "*Hay que entreno.*", "*Debo de que entrenar.*"),
    Q(TR("Tu dois dormir."), "*Tienes que dormir.*", "*Tiene que dormir.*", "*Tienes dormir.*", "*Hay que duermes.*"),
    Q(TR("Il ne faut pas fumer."), "*No hay que fumar.*", "*No tiene fumar.*", "*Hay no fumar.*", "*No hay fumar.*"),
    Q(TR("Nous devons courir."), "*Tenemos que correr.*", "*Tienen que correr.*", "*Tenemos correr.*", "*Hay que corremos.*"),
    Q(TR("Il faut boire de l'eau."), "*Hay que beber agua.*", "*Hay beber agua.*", "*Tiene que bebo agua.*", "*Es beber agua.*"),
    Q(TR("Vous devez vous reposer."), "*Tenéis que descansar.*", "*Tenemos que descansar.*", "*Tenéis descansar.*", "*Hay que descansáis.*"),
    Q(TR("Elle doit aller chez le médecin."), "*Tiene que ir al médico.*", "*Tengo que ir al médico.*", "*Tiene ir al médico.*", "*Hay que va al médico.*"),
])
lot("cor", "La fréquence : *siempre* (toujours), *a menudo* (souvent), *a veces* (parfois), *casi nunca* (presque jamais), *nunca* (jamais).", [
    Q(SENS("a menudo"), "souvent", "jamais", "parfois", "à midi"),
    Q(SENS("nunca"), "jamais", "toujours", "souvent", "maintenant"),
    Q(SENS("siempre"), "toujours", "simplement", "parfois", "jamais"),
    Q(SENS("a veces"), "parfois", "à vous", "souvent", "à la fin"),
    Q(SENS("todos los días"), "tous les jours", "toute la journée", "un jour sur deux", "tous les soirs"),
    Q(SENS("una vez a la semana"), "une fois par semaine", "une fois par mois", "il était une fois", "toute la semaine"),
    Q(SENS("dos veces al mes"), "deux fois par mois", "deux fois par semaine", "deux mois", "deux fois par an"),
    Q(SENS("casi nunca"), "presque jamais", "presque toujours", "à la maison", "de temps en temps"),
])
lot("cor", "*Jugar a* + sport de ballon (*juego al fútbol*) ; *el equipo* (l'équipe), *el partido* (le match), *ganar* (gagner), *ser aficionado a* (être fan de).", [
    Q(BT("Je joue au basket le mercredi."), "*Juego al baloncesto los miércoles.*", "*Jugo al baloncesto los miércoles.*", "*Juego el baloncesto en miércoles.*", "*Toco al baloncesto los miércoles.*"),
    Q(BT("Il court tous les matins."), "*Corre todas las mañanas.*", "*Corre todos los mañanas.*", "*Corro todas las mañanas.*", "*Corre toda la mañana.*"),
    Q(BT("Nous nageons à la piscine."), "*Nadamos en la piscina.*", "*Nadamos a la piscina.*", "*Nadan en la piscina.*", "*Nadamos en la pescina.*"),
    Q(BT("Mon équipe a gagné."), "*Mi equipo ha ganado.*", "*Mi equipo ha perdido.*", "*Mi equipa ha ganado.*", "*Mi equipo es ganado.*"),
    Q(BT("Elle fait du vélo."), "*Monta en bici.*", "*Hace en bici.*", "*Monta a bici.*", "*Juega a la bici.*"),
    Q(BT("Tu aimes le sport ?"), "*¿Te gusta el deporte?*", "*¿Te gustas el deporte?*", "*¿Le gusta el deporte?*", "*¿Te gusta la sporte?*"),
    Q(BT("Le match commence à 5 h."), "*El partido empieza a las cinco.*", "*El partido empeza a las cinco.*", "*La partida empieza a las cinco.*", "*El partido termina a las cinco.*"),
    Q(BT("Je suis fan de foot."), "*Soy aficionado al fútbol.*", "*Estoy aficionado al fútbol.*", "*Soy fan del fútbol de mi padre.*", "*Soy aficionado del fútbol de playa.*"),
])

# ============================================================ VERBES AU PRÉSENT
lot("ver", "Diphtongue *e → ie* aux personnes 1, 2, 3 et 6 (*quiero, quieres, quiere, queremos, queréis, quieren*), jamais avec *nosotros* et *vosotros*.", [
    Q(CJ("querer", "yo"), "*quiero*", "*quero*", "*quiere*", "*queremos*"),
    Q(CJ("pensar", "tú"), "*piensas*", "*pensas*", "*piensa*", "*pienso*"),
    Q(CJ("empezar", "ella"), "*empieza*", "*empeza*", "*empiezas*", "*empiezo*"),
    Q(CJ("preferir", "nosotros"), "*preferimos*", "*prefierimos*", "*prefieren*", "*prefiero*"),
    Q(CJ("cerrar", "ellos"), "*cierran*", "*cerran*", "*cierra*", "*cierras*"),
    Q(CJ("entender", "yo"), "*entiendo*", "*entendo*", "*entiende*", "*entienden*"),
    Q(CJ("querer", "vosotros"), "*queréis*", "*quieréis*", "*quieren*", "*queremos*"),
    Q(CJ("despertarse", "yo"), "*me despierto*", "*me desperto*", "*se despierta*", "*me despiertas*"),
])
lot("ver", "Diphtongue *o → ue* (et *u → ue* pour *jugar*) aux personnes 1, 2, 3 et 6 : *puedo, puedes, puede, podemos, podéis, pueden*.", [
    Q(CJ("poder", "yo"), "*puedo*", "*podo*", "*puede*", "*podemos*"),
    Q(CJ("dormir", "tú"), "*duermes*", "*dormes*", "*duerme*", "*duermo*"),
    Q(CJ("volver", "ella"), "*vuelve*", "*volve*", "*vuelves*", "*vuelvo*"),
    Q(CJ("poder", "nosotros"), "*podemos*", "*puedemos*", "*pueden*", "*puedo*"),
    Q(CJ("contar", "ellos"), "*cuentan*", "*contan*", "*cuenta*", "*cuentas*"),
    Q(CJ("encontrar", "yo"), "*encuentro*", "*encontro*", "*encuentra*", "*encontramos*"),
    Q(CJ("jugar", "ellos"), "*juegan*", "*jugan*", "*juega*", "*juego*"),
    Q(CJ("dormir", "vosotros"), "*dormís*", "*duermís*", "*duermen*", "*dormimos*"),
])
lot("ver", "Changement *e → i* (*pedir, servir, repetir, vestirse, seguir*) aux personnes 1, 2, 3 et 6 : *pido, pides, pide, pedimos, pedís, piden*.", [
    Q(CJ("pedir", "yo"), "*pido*", "*pedo*", "*pide*", "*pedimos*"),
    Q(CJ("servir", "ella"), "*sirve*", "*serve*", "*sirves*", "*sirvo*"),
    Q(CJ("repetir", "tú"), "*repites*", "*repetes*", "*repite*", "*repito*"),
    Q(CJ("vestirse", "yo"), "*me visto*", "*me vesto*", "*se viste*", "*me vistes*"),
    Q(CJ("pedir", "nosotros"), "*pedimos*", "*pidimos*", "*piden*", "*pido*"),
    Q(CJ("seguir", "ellos"), "*siguen*", "*seguen*", "*sigue*", "*sigo*"),
    Q(CJ("elegir", "yo"), "*elijo*", "*elego*", "*elige*", "*eligo*"),
    Q(CJ("decir", "yo"), "*digo*", "*dico*", "*dice*", "*deco*"),
])
lot("ver", "Certains verbes ont un *g* seulement à la 1re personne : *hago, pongo, salgo, traigo, oigo* ; d'autres un *zc* : *conozco*.", [
    Q(CJ("hacer", "yo"), "*hago*", "*haco*", "*hace*", "*hazo*"),
    Q(CJ("poner", "yo"), "*pongo*", "*pono*", "*pone*", "*puengo*"),
    Q(CJ("salir", "yo"), "*salgo*", "*salo*", "*sale*", "*salimo*"),
    Q(CJ("tener", "yo"), "*tengo*", "*teno*", "*tiene*", "*tieno*"),
    Q(CJ("venir", "yo"), "*vengo*", "*veno*", "*viene*", "*vienco*"),
    Q(CJ("traer", "yo"), "*traigo*", "*trao*", "*trae*", "*traego*"),
    Q(CJ("oír", "yo"), "*oigo*", "*oyo*", "*oye*", "*oío*"),
    Q(CJ("conocer", "yo"), "*conozco*", "*conoco*", "*conoce*", "*conozo*"),
])
lot("ver", "À connaître par cœur : *ir* (*voy, vas, va, vamos, vais, van*), *estar* (*estoy*), *dar* (*doy*), *saber* (*sé*), *ver* (*veo*).", [
    Q(CJ("ir", "yo"), "*voy*", "*vo*", "*va*", "*iro*"),
    Q(CJ("ir", "tú"), "*vas*", "*vais*", "*va*", "*ires*"),
    Q(CJ("ir", "nosotros"), "*vamos*", "*imos*", "*van*", "*vayamos*"),
    Q(CJ("ir", "ellos"), "*van*", "*vais*", "*van a*", "*iren*"),
    Q(CJ("estar", "yo"), "*estoy*", "*esto*", "*está*", "*soy*"),
    Q(CJ("dar", "yo"), "*doy*", "*do*", "*da*", "*dano*"),
    Q(CJ("saber", "yo"), "*sé*", "*sabo*", "*sabe*", "*se*"),
    Q(CJ("ver", "yo"), "*veo*", "*vo*", "*ve*", "*vio*"),
])
lot("ver", "Les verbes pronominaux : le pronom change avec la personne : *me levanto, te levantas, se levanta, nos levantamos, os levantáis, se levantan*.", [
    Q(CJ("levantarse", "tú"), "*te levantas*", "*se levantas*", "*me levantas*", "*te levanta*"),
    Q(CJ("ducharse", "ella"), "*se ducha*", "*te ducha*", "*se duchas*", "*me ducha*"),
    Q(CJ("acostarse", "yo"), "*me acuesto*", "*me acosto*", "*se acuesta*", "*me acuestas*"),
    Q(CJ("vestirse", "nosotros"), "*nos vestimos*", "*se vestimos*", "*nos vistimos*", "*os vestimos*"),
    Q(CJ("llamarse", "ellos"), "*se llaman*", "*le llaman*", "*nos llaman*", "*se llama*"),
    Q(CJ("lavarse", "vosotros"), "*os laváis*", "*se laváis*", "*nos laváis*", "*os lavan*"),
    Q(CJ("peinarse", "yo"), "*me peino*", "*se peino*", "*me peina*", "*mi peino*"),
    Q(CJ("despertarse", "tú"), "*te despiertas*", "*te despertas*", "*se despiertas*", "*te despierta*"),
])
SE = lambda es: f"*Ser* ou *estar* ? Complète : « *{es}* »"
lot("ver", "*Ser* : identité, métier, origine, caractère, date, possession. *Estar* : lieu, état passager, résultat (*abierto, cansado, frío*).", [
    Q(SE("Mi padre … médico."), "*es*", "*está*", "*son*", "*están*"),
    Q(SE("Madrid … en España."), "*está*", "*es*", "*están*", "*son*"),
    Q(SE("La sopa … fría."), "*está*", "*es*", "*están*", "*son*"),
    Q(SE("Nosotros … cansados."), "*estamos*", "*somos*", "*están*", "*son*"),
    Q(SE("Hoy … lunes."), "*es*", "*está*", "*son*", "*hay*"),
    Q(SE("El libro … de Ana."), "*es*", "*está*", "*son*", "*están*"),
    Q(SE("Las ventanas … abiertas."), "*están*", "*son*", "*está*", "*es*"),
    Q(SE("Mis primos … de Chile."), "*son*", "*están*", "*es*", "*está*"),
])
lot("ver", "« Être en train de » = *estar* + gérondif : *-ando* pour les verbes en *-ar*, *-iendo* pour *-er/-ir* (*leer → leyendo*, *dormir → durmiendo*).", [
    Q(TR("Je suis en train de manger."), "*Estoy comiendo.*", "*Estoy comendo.*", "*Soy comiendo.*", "*Estoy comer.*"),
    Q(TR("Elle est en train de lire."), "*Está leyendo.*", "*Está leiendo.*", "*Es leyendo.*", "*Está leendo.*"),
    Q(TR("Nous sommes en train de jouer."), "*Estamos jugando.*", "*Estamos jugiendo.*", "*Somos jugando.*", "*Estamos juegando.*"),
    Q(TR("Tu es en train de dormir."), "*Estás durmiendo.*", "*Estás dormiendo.*", "*Eres durmiendo.*", "*Estás duermiendo.*"),
    Q(TR("Ils sont en train d'écrire."), "*Están escribiendo.*", "*Están escribando.*", "*Son escribiendo.*", "*Están escrito.*"),
    Q(TR("Je suis en train de parler."), "*Estoy hablando.*", "*Estoy habliendo.*", "*Soy hablando.*", "*Estoy hablado.*"),
    Q(TR("Il est en train de courir."), "*Está corriendo.*", "*Está corrando.*", "*Es corriendo.*", "*Está correndo.*"),
    Q(TR("Vous êtes en train de chanter."), "*Estáis cantando.*", "*Estáis cantiendo.*", "*Sois cantando.*", "*Estamos cantando.*"),
])

# ============================================================ GRAMMAIRE
lot("gra", "Le futur proche : *ir* conjugué + *a* + infinitif : *voy a comer* (je vais manger). N'oublie pas le *a* !", [
    Q(TR("Je vais manger."), "*Voy a comer.*", "*Voy comer.*", "*Vas a comer.*", "*Voy a como.*"),
    Q(TR("Nous allons voyager."), "*Vamos a viajar.*", "*Vamos viajar.*", "*Van a viajar.*", "*Vamos a viajamos.*"),
    Q(TR("Tu vas jouer."), "*Vas a jugar.*", "*Va a jugar.*", "*Vas jugar.*", "*Vas a juegas.*"),
    Q(TR("Elle va étudier."), "*Va a estudiar.*", "*Va estudiar.*", "*Voy a estudiar.*", "*Va a estudia.*"),
    Q(TR("Ils vont danser."), "*Van a bailar.*", "*Van bailar.*", "*Vamos a bailar.*", "*Van a bailan.*"),
    Q(TR("Vous allez sortir."), "*Vais a salir.*", "*Vais salir.*", "*Van a salir.*", "*Vais a salís.*"),
    Q(TR("Je vais me lever tôt."), "*Voy a levantarme temprano.*", "*Voy levantarme temprano.*", "*Me voy levantar temprano.*", "*Voy a levanto temprano.*"),
    Q(TR("Il va pleuvoir."), "*Va a llover.*", "*Va llover.*", "*Va a llueve.*", "*Hay a llover.*"),
])
HB = lambda es: f"Quelle forme de *haber* complète « *{es}* » ?"
lot("gra", "Le passé composé : *haber* (*he, has, ha, hemos, habéis, han*) + participe passé, jamais séparés : *hoy he comido*.", [
    Q(HB("Hoy (yo) … comido paella."), "*he*", "*ha*", "*has*", "*hemos*"),
    Q(HB("¿(Tú) … visto la película?"), "*Has*", "*Ha*", "*He*", "*Habéis*"),
    Q(HB("Esta mañana Ana … llegado tarde."), "*ha*", "*he*", "*has*", "*han*"),
    Q(HB("Este año (nosotros) … viajado mucho."), "*hemos*", "*han*", "*habéis*", "*he*"),
    Q(HB("¿(Vosotros) … terminado?"), "*Habéis*", "*Hemos*", "*Han*", "*Has*"),
    Q(HB("Mis padres … salido."), "*han*", "*ha*", "*hemos*", "*habéis*"),
    Q(HB("Esta semana (yo) me … levantado tarde."), "*he*", "*ha*", "*has*", "*han*"),
    Q(HB("Hoy (vosotros) … trabajado bien."), "*habéis*", "*han*", "*hemos*", "*has*"),
])
PP = lambda v: f"Quel est le participe passé de *{v}* ?"
lot("gra", "Participe passé : *-ado* (verbes en *-ar*), *-ido* (*-er/-ir*). Irréguliers : *hecho, visto, escrito, dicho, vuelto, puesto, abierto, roto*.", [
    Q(PP("hablar"), "*hablado*", "*hablido*", "*hablo*", "*hablando*"),
    Q(PP("comer"), "*comido*", "*comado*", "*comiendo*", "*comed*"),
    Q(PP("vivir"), "*vivido*", "*vivado*", "*vivo*", "*viviendo*"),
    Q(PP("hacer"), "*hecho*", "*hacido*", "*hacho*", "*haciendo*"),
    Q(PP("ver"), "*visto*", "*veído*", "*vido*", "*viendo*"),
    Q(PP("escribir"), "*escrito*", "*escribido*", "*escribado*", "*escribiendo*"),
    Q(PP("decir"), "*dicho*", "*decido*", "*dicido*", "*diciendo*"),
    Q(PP("volver"), "*vuelto*", "*volvido*", "*vuelvido*", "*volviendo*"),
])
RP = lambda es: f"Quel pronom remplace le complément dans « *{es}* » ?"
lot("gra", "Pronoms compléments : *lo, la, los, las* pour le COD (le, la, les) ; *le, les* pour le COI (lui, leur). Ils se placent devant le verbe conjugué.", [
    Q(RP("Compro el pan. → … compro."), "*Lo*", "*La*", "*Le*", "*Los*"),
    Q(RP("Veo a María. → … veo."), "*La*", "*Lo*", "*Le*", "*Las*"),
    Q(RP("Tengo los libros. → … tengo."), "*Los*", "*Las*", "*Les*", "*Lo*"),
    Q(RP("Busco las llaves. → … busco."), "*Las*", "*Los*", "*La*", "*Les*"),
    Q(RP("Doy un regalo a Pedro. → … doy un regalo."), "*Le*", "*Lo*", "*La*", "*Les*"),
    Q(RP("Escribo a mis abuelos. → … escribo."), "*Les*", "*Los*", "*Le*", "*Las*"),
    Q(RP("Quiero mucho a mi perro. → … quiero mucho."), "*Lo*", "*Le*", "*La*", "*Los*"),
    Q(RP("Como la manzana. → … como."), "*La*", "*Lo*", "*Le*", "*Las*"),
])
MM = lambda es: f"*Muy* ou *mucho* ? Complète : « *{es}* »"
lot("gra", "*Muy* devant un adjectif ou un adverbe (*muy alto, muy rápido*) ; *mucho/a/os/as* devant un nom (s'accorde) ou après un verbe (*trabaja mucho*).", [
    Q(MM("Hace … calor."), "*mucho*", "*muy*", "*mucha*", "*muchos*"),
    Q(MM("Es … simpático."), "*muy*", "*mucho*", "*muchos*", "*mucha*"),
    Q(MM("Tengo … hambre."), "*mucha*", "*mucho*", "*muy*", "*muchas*"),
    Q(MM("Hay … personas."), "*muchas*", "*muchos*", "*muy*", "*mucha*"),
    Q(MM("Estoy … cansado."), "*muy*", "*mucho*", "*mucha*", "*muchos*"),
    Q(MM("Tienes … amigos."), "*muchos*", "*muchas*", "*muy*", "*mucho*"),
    Q(MM("Corre … rápido."), "*muy*", "*mucho*", "*mucha*", "*muchas*"),
    Q(MM("Mi madre trabaja …."), "*mucho*", "*muy*", "*mucha*", "*muchas*"),
])
lot("gra", "*nadie* (personne), *nada* (rien), *nunca* (jamais), *ningún/ninguna* (aucun), *tampoco* (non plus) ; *alguien* (quelqu'un), *algo* (quelque chose). Après le verbe, on ajoute *no* devant.", [
    Q(TR("Je ne vois personne."), "*No veo a nadie.*", "*No veo a nada.*", "*Veo a nadie.*", "*No veo a alguien.*"),
    Q(TR("Il n'y a rien."), "*No hay nada.*", "*No hay nadie.*", "*Hay nada no.*", "*No hay algo.*"),
    Q(TR("Je ne vais jamais au cinéma."), "*Nunca voy al cine.*", "*Voy nunca al cine.*", "*No voy siempre al cine.*", "*Nunca no voy al cine.*"),
    Q(TR("Personne ne vient."), "*Nadie viene.*", "*Nada viene.*", "*No nadie viene.*", "*Ninguno vengo.*"),
    Q(TR("Je n'ai aucun livre."), "*No tengo ningún libro.*", "*No tengo ninguno libro.*", "*Tengo ningún libro.*", "*No tengo algún libro.*"),
    Q(TR("Moi non plus."), "*Yo tampoco.*", "*Yo también.*", "*Yo no más.*", "*Yo tan poco.*"),
    Q(TR("quelqu'un"), "*alguien*", "*algo*", "*alguno*", "*nadie*"),
    Q(TR("quelque chose"), "*algo*", "*alguien*", "*nada*", "*alguna cosa nada*"),
])
lot("gra", "Les mots de liaison : *pero* (mais), *porque* (parce que), *también* (aussi), *luego* (ensuite), *sin embargo* (cependant), *además* (de plus).", [
    Q(SENS("pero"), "mais", "pour", "donc", "parce que"),
    Q(SENS("porque"), "parce que", "pourquoi", "pour que", "puisque"),
    Q(SENS("también"), "aussi", "non plus", "tant pis", "très bien"),
    Q(SENS("cuando"), "quand", "combien", "comment", "pendant"),
    Q(SENS("luego"), "ensuite", "loin", "longtemps", "avant"),
    Q(SENS("sin embargo"), "cependant", "sans problème", "en plus", "par exemple"),
    Q(SENS("además"), "de plus", "à demain", "assez", "au moins"),
    Q(SENS("entonces"), "alors", "en ce moment", "entre-temps", "pourtant"),
])
lot("gra", "Ordinaux : *primero, segundo, tercero, cuarto, quinto, sexto, séptimo, octavo, noveno, décimo*. *Primero* et *tercero* perdent le *o* devant un nom masculin.", [
    Q(TR("le premier"), "*el primero*", "*el primo*", "*el uno*", "*el principio*"),
    Q(TR("le deuxième"), "*el segundo*", "*el dos*", "*el secundo*", "*el doble*"),
    Q(TR("le troisième"), "*el tercero*", "*el tres*", "*el treceavo*", "*el tresero*"),
    Q(TR("le quatrième"), "*el cuarto*", "*el cuatro*", "*el cuatrieme*", "*el cuadrado*"),
    Q(TR("le cinquième"), "*el quinto*", "*el cinco*", "*el cinquenta*", "*el quince*"),
    Q(TR("le dixième"), "*el décimo*", "*el diez*", "*el diezmo*", "*el decena*"),
    Q(TR("le dernier"), "*el último*", "*el ultimo de todos*", "*el final*", "*el pasado*"),
    Q(TR("le sixième"), "*el sexto*", "*el seis*", "*el sesto*", "*el sexteto*"),
])

# ============================================================ CULTURE : CIVILISATIONS, ESPAGNE ET AMÉRIQUE LATINE
lot("cul", "Trois grandes civilisations précolombiennes : les Aztèques (centre du Mexique), les Mayas (Yucatán, Amérique centrale), les Incas (Andes, Pérou).", [
    Q("Quelle civilisation a construit le *Machu Picchu* ?", "les Incas", "les Aztèques", "les Mayas", "les Olmèques"),
    Q("*Tenochtitlan*, sur laquelle a été bâtie Mexico, était la capitale :", "des Aztèques", "des Incas", "des Mayas", "des Romains"),
    Q("La cité de *Chichén Itzá*, avec sa grande pyramide, a été construite par :", "les Mayas", "les Incas", "les Aztèques", "les Espagnols"),
    Q("*Cuzco* était la capitale de l'empire :", "inca", "aztèque", "maya", "espagnol"),
    Q("Quel conquistador a vaincu l'empire aztèque ?", "Hernán Cortés", "Francisco Pizarro", "Christophe Colomb", "Simón Bolívar"),
    Q("Quel conquistador a conquis l'empire inca ?", "Francisco Pizarro", "Hernán Cortés", "Vasco de Gama", "Magellan"),
    Q("En 1492, Christophe Colomb atteint :", "l'Amérique", "l'Inde", "l'Afrique du Sud", "l'Australie"),
    Q("Les Mayas vivaient surtout dans la péninsule :", "du Yucatán", "Ibérique", "Arabique", "de Basse-Californie"),
])
lot("cul", "Grandes villes d'Espagne : Madrid (Prado), Barcelone (Catalogne), Séville et Grenade (Andalousie), Bilbao (Pays basque), Saint-Jacques (Galice).", [
    Q("Dans quelle ville se trouve l'*Alhambra* ?", "Grenade", "Madrid", "Tolède", "Barcelone"),
    Q("Le musée du *Prado* se trouve à :", "Madrid", "Barcelone", "Séville", "Valence"),
    Q("Le musée *Guggenheim* au bâtiment de titane se trouve à :", "Bilbao", "Madrid", "Malaga", "Saragosse"),
    Q("Saint-Jacques-de-Compostelle, but d'un célèbre pèlerinage, est en :", "Galice", "Andalousie", "Catalogne", "Castille"),
    Q("Quelle est la capitale de la Catalogne ?", "Barcelone", "Gérone", "Valence", "Tarragone"),
    Q("L'Andalousie se trouve dans quelle partie de l'Espagne ?", "au sud", "au nord", "à l'est", "au centre"),
    Q("Les Pyrénées séparent l'Espagne :", "de la France", "du Portugal", "du Maroc", "de l'Italie"),
    Q("La célèbre *Mezquita*, ancienne mosquée, se trouve à :", "Cordoue", "Madrid", "Bilbao", "Salamanque"),
])
lot("cul", "Merveilles d'Amérique latine : chutes d'Iguazú, lac Titicaca, îles Galápagos, Patagonie, Teotihuacan, Salar d'Uyuni, île de Pâques.", [
    Q("Les chutes d'*Iguazú* sont à la frontière entre l'Argentine et :", "le Brésil", "le Chili", "le Pérou", "l'Uruguay"),
    Q("Le lac *Titicaca* est partagé entre le Pérou et :", "la Bolivie", "le Chili", "l'Équateur", "la Colombie"),
    Q("Les îles *Galápagos* appartiennent :", "à l'Équateur", "au Pérou", "au Chili", "à la Colombie"),
    Q("La Patagonie est partagée entre l'Argentine et :", "le Chili", "le Paraguay", "la Bolivie", "le Pérou"),
    Q("*Teotihuacan* et ses pyramides du Soleil et de la Lune sont :", "au Mexique", "au Pérou", "en Bolivie", "au Guatemala"),
    Q("Le *Salar de Uyuni*, immense désert de sel, est :", "en Bolivie", "au Chili", "en Argentine", "au Mexique"),
    Q("L'île de Pâques et ses statues *moai* appartiennent :", "au Chili", "au Pérou", "au Mexique", "à l'Équateur"),
    Q("*Cartagena de Indias*, ville coloniale fortifiée, est :", "en Colombie", "en Espagne", "au Venezuela", "à Cuba"),
])
lot("cul", "Personnalités : Nadal (tennis, Espagne), Messi (football, Argentine), Shakira (Colombie), Neruda (poète chilien), García Márquez (écrivain colombien).", [
    Q("Rafael Nadal est un champion espagnol de :", "tennis", "football", "cyclisme", "basket"),
    Q("Lionel Messi est un footballeur :", "argentin", "espagnol", "uruguayen", "mexicain"),
    Q("La chanteuse Shakira est :", "colombienne", "mexicaine", "espagnole", "cubaine"),
    Q("Pablo Neruda est un poète :", "chilien", "argentin", "espagnol", "péruvien"),
    Q("Gabriel García Márquez, auteur de *Cien años de soledad*, est un écrivain :", "colombien", "mexicain", "argentin", "espagnol"),
    Q("Quel tableau célèbre a peint Diego Velázquez ?", "*Las Meninas*", "*Guernica*", "*La persistencia de la memoria*", "*Los girasoles*"),
    Q("Antoni Gaudí était :", "un architecte", "un peintre", "un footballeur", "un chanteur"),
    Q("Quel héros de l'indépendance sud-américaine est surnommé *el Libertador* ?", "Simón Bolívar", "Hernán Cortés", "Che Guevara", "Pancho Villa"),
])
lot("cul", "Musiques et danses : cumbia (Colombie), mariachi (Mexique), salsa (Cuba), reggaeton (Porto Rico), sardane (Catalogne), jota (Aragon).", [
    Q("La *cumbia* est une musique née :", "en Colombie", "en Espagne", "en Argentine", "au Chili"),
    Q("Les *mariachis*, avec leurs grands sombreros, jouent une musique :", "mexicaine", "espagnole", "cubaine", "péruvienne"),
    Q("La *salsa* est très liée à la musique de :", "Cuba", "Madrid", "la Patagonie", "la Galice"),
    Q("Le *reggaeton* est surtout né à :", "Porto Rico", "Séville", "Buenos Aires", "Lima"),
    Q("La *sardana* est une danse en cercle traditionnelle de :", "Catalogne", "Andalousie", "Mexique", "Colombie"),
    Q("La *jota* est une danse traditionnelle surtout de :", "l'Aragon", "Cuba", "l'Argentine", "la Bolivie"),
    Q("En Galice, on joue de la *gaita*, qui est :", "une cornemuse", "une guitare", "un tambour", "une flûte de Pan"),
    Q("Le *charango*, petite guitare, est un instrument :", "des Andes", "de Catalogne", "de Cuba", "des Canaries"),
])
lot("cul", "Spécialités : *guacamole* (avocat), *chorizo* (saucisse épicée), *empanadas* (chaussons farcis), *arepas* (galettes de maïs), *mate* (infusion).", [
    Q("Le *guacamole* est préparé à base :", "d'avocat", "de tomate", "de haricots", "de piment vert"),
    Q("Le *chorizo* est :", "une saucisse épicée", "un fromage", "une soupe", "un gâteau"),
    Q("Les *empanadas* sont :", "des chaussons farcis", "des crêpes sucrées", "des salades", "des boissons"),
    Q("Le *turrón*, mangé en Espagne à Noël, est :", "une confiserie aux amandes", "une dinde farcie", "un vin chaud", "une soupe de poisson"),
    Q("Les *arepas* du Venezuela et de Colombie sont des galettes de :", "maïs", "riz", "blé noir", "pommes de terre"),
    Q("Le *dulce de leche* est :", "une confiture de lait", "un lait chaud salé", "un fromage doux", "une glace à la vanille"),
    Q("Le *jamón serrano* est :", "un jambon sec", "un poisson grillé", "un ragoût", "un pain"),
    Q("Le *mate*, très bu en Argentine et en Uruguay, est :", "une infusion", "un jus de fruits", "un soda", "un lait chocolaté"),
])
lot("cul", "Coutumes : dîner tard en Espagne, *Semana Santa* (Pâques), 12 octobre (fête nationale), *castells* (tours humaines), *quinceañera* (15 ans).", [
    Q("En Espagne, on dîne souvent vers :", "21 h ou 22 h", "18 h", "19 h", "minuit passé"),
    Q("La *Semana Santa* est :", "la semaine de Pâques", "la semaine de Noël", "la rentrée scolaire", "la semaine des vacances d'été"),
    Q("Le 12 octobre, en Espagne, c'est :", "la fête nationale", "la fête des Rois", "la fête du travail", "le carnaval"),
    Q("En Catalogne, les *castells* sont :", "des tours humaines", "des châteaux de sable", "des feux d'artifice", "des courses de chevaux"),
    Q("La fête de la *quinceañera*, en Amérique latine, célèbre :", "les 15 ans d'une jeune fille", "la fin de l'école", "un mariage", "la récolte"),
    Q("Le *Día de los Inocentes*, le 28 décembre, ressemble à notre :", "1er avril", "14 juillet", "Toussaint", "jour de l'An"),
    Q("Au Mexique, les *posadas* sont des fêtes qui ont lieu avant :", "Noël", "Pâques", "la rentrée", "l'été"),
    Q("En Espagne, la *siesta* est :", "un petit repos après le déjeuner", "un dessert", "une fête de village", "un jeu de cartes"),
])
lot("cul", "Repères : 711-1492 présence musulmane (al-Andalus) ; 1492 prise de Grenade et voyage de Colomb ; 1936-1939 guerre civile ; 1939-1975 dictature de Franco.", [
    Q("En 1492, les Rois catholiques prennent la dernière ville musulmane d'Espagne :", "Grenade", "Cordoue", "Tolède", "Séville"),
    Q("Les Rois catholiques sont Isabelle de Castille et :", "Ferdinand d'Aragon", "Philippe II", "Charles Quint", "Alphonse XIII"),
    Q("Les musulmans ont été présents dans la péninsule Ibérique pendant environ :", "8 siècles", "8 ans", "80 ans", "2 siècles"),
    Q("Quel dictateur a gouverné l'Espagne de 1939 à 1975 ?", "Franco", "Mussolini", "Pinochet", "Primo de Rivera"),
    Q("La guerre civile espagnole a eu lieu de :", "1936 à 1939", "1914 à 1918", "1939 à 1945", "1808 à 1814"),
    Q("Après la mort de Franco en 1975, l'Espagne devient :", "une démocratie", "une république communiste", "une colonie", "un empire"),
    Q("En quelle année l'Espagne est-elle entrée dans la Communauté européenne ?", "1986", "1957", "1975", "2002"),
    Q("Le voyage de Christophe Colomb en 1492 a été financé par :", "les Rois catholiques", "le roi de France", "le roi du Portugal", "le pape"),
])


# ============================================================ BUILD
THEMES = {"ach": ("Achats, vêtements et argent", "C0392B"), "vil": ("Ville, transports et météo", "1F6FA8"),
          "cor": ("Corps, santé et sport", "2E7D6B"), "ver": ("Verbes au présent", "6A4C93"),
          "gra": ("Grammaire", "C77F0A"), "cul": ("Civilisations, Espagne et Amérique latine", "8A5A2B")}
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
open(f"{OUT}/espagnol4.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'espagnol', "questions ; fallback:", FALLBACK)
