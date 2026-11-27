"""Banque Espagnol 5ème (LV2, programme du cycle 4, niveau A1) :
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

# Banque Espagnol 5ème (LV2, cycle 4, niveau A1) : 6 thèmes x 8 types x 8 questions.
# Chaque question : (énoncé, bonne réponse, 3 distracteurs). *texte* = mot espagnol en italique.
# Les questions 0-1 d'un type vont en série A, 2-3 en B, 4-5 en C, 6-7 en D.

def Q(ph, a, b, c, d):
    return (ph, a, b, c, d)

TR = lambda fr: f"Comment dit-on « {fr} » en espagnol ?"
SENS = lambda es: f"Que signifie « *{es}* » ?"

# ============================================================ SALUER ET SE PRÉSENTER
lot("sal", "Le matin : *buenos días* ; l'après-midi : *buenas tardes* ; le soir et la nuit : *buenas noches*. Pour partir : *adiós*, *hasta luego*, *hasta mañana*.", [
    Q(TR("Bonjour") + " (le matin)", "*Buenos días*", "*Buenas tardes*", "*Buenas noches*", "*Hasta mañana*"),
    Q(TR("Bonne nuit"), "*Buenas noches*", "*Buenos días*", "*Buenas tardes*", "*Hasta luego*"),
    Q(TR("Au revoir"), "*Adiós*", "*Hola*", "*Gracias*", "*Perdón*"),
    Q(TR("À demain"), "*Hasta mañana*", "*Hasta luego*", "*Buenos días*", "*Por la mañana*"),
    Q(TR("Salut"), "*Hola*", "*Adiós*", "*Gracias*", "*Vale*"),
    Q(TR("À bientôt"), "*Hasta pronto*", "*Hasta mañana*", "*Buenas tardes*", "*Hasta siempre*"),
    Q(TR("Merci beaucoup"), "*Muchas gracias*", "*De nada*", "*Mucho gusto*", "*Por favor*"),
    Q(TR("S'il te plaît"), "*Por favor*", "*De nada*", "*Gracias*", "*Lo siento*"),
])
lot("sal", "Repère le mot interrogatif : *cómo* (comment), *dónde* (où), *cuántos* (combien), *cuándo* (quand), *de dónde* (d'où).", [
    Q(SENS("¿Qué tal?"), "Comment ça va ?", "Qu'est-ce que c'est ?", "Comment tu t'appelles ?", "Quel âge as-tu ?"),
    Q(SENS("¿Cómo te llamas?"), "Comment tu t'appelles ?", "Comment ça va ?", "Où habites-tu ?", "Quel âge as-tu ?"),
    Q(SENS("¿Cuántos años tienes?"), "Quel âge as-tu ?", "Combien de frères as-tu ?", "Comment tu t'appelles ?", "Quand est ton anniversaire ?"),
    Q(SENS("¿Dónde vives?"), "Où habites-tu ?", "D'où viens-tu ?", "Comment ça va ?", "Où vas-tu ?"),
    Q(SENS("¿De dónde eres?"), "D'où es-tu ?", "Où habites-tu ?", "Qui es-tu ?", "Où vas-tu ?"),
    Q(SENS("Mucho gusto"), "Enchanté", "Beaucoup de goût", "Merci beaucoup", "J'aime beaucoup"),
    Q(SENS("De nada"), "De rien", "Rien du tout", "Pas du tout", "Merci"),
    Q(SENS("¿Cuándo es tu cumpleaños?"), "Quand est ton anniversaire ?", "Quel âge as-tu ?", "Quelle heure est-il ?", "Quel jour sommes-nous ?"),
])
REP = lambda es: f"Quelle réponse convient à la question « *{es}* » ?"
lot("sal", "Traduis d'abord la question, puis cherche la réponse qui parle de la même chose (nom, âge, lieu, date…).", [
    Q(REP("¿Cómo te llamas?"), "*Me llamo Lucía.*", "*Tengo doce años.*", "*Vivo en Nouméa.*", "*Estoy bien.*"),
    Q(REP("¿Cuántos años tienes?"), "*Tengo doce años.*", "*Me llamo Pablo.*", "*Soy francés.*", "*Son las doce.*"),
    Q(REP("¿Qué tal?"), "*Muy bien, gracias.*", "*Me llamo Ana.*", "*Tengo trece años.*", "*Soy de Francia.*"),
    Q(REP("¿Dónde vives?"), "*Vivo en Nouméa.*", "*Soy alto.*", "*Me llamo Hugo.*", "*Tengo un hermano.*"),
    Q(REP("¿De dónde eres?"), "*Soy de Nueva Caledonia.*", "*Estoy cansado.*", "*Tengo once años.*", "*Me llamo Eva.*"),
    Q(REP("¿Cuándo es tu cumpleaños?"), "*Es el 3 de mayo.*", "*Tengo 12 años.*", "*Son las tres.*", "*Es mi hermano.*"),
    Q(REP("¿Hablas español?"), "*Sí, un poco.*", "*Sí, tengo dos.*", "*Me llamo Sofía.*", "*Son las cinco.*"),
    Q(REP("¿Tienes hermanos?"), "*Sí, tengo una hermana.*", "*Sí, soy alto.*", "*No, vivo en París.*", "*Me llamo Leo.*"),
])
BT = lambda fr: f"Quelle est la bonne traduction de « {fr} » ?"
lot("sal", "Nationalité : *ser* (*soy, eres, es…*). Âge : *tener* (*tengo… años*). L'adjectif s'accorde : *francés / francesa*.", [
    Q(BT("Je suis français."), "*Soy francés.*", "*Estoy francés.*", "*Soy francesa.*", "*Tengo francés.*"),
    Q(BT("Elle est espagnole."), "*Es española.*", "*Es español.*", "*Está española.*", "*Son españolas.*"),
    Q(BT("Il est mexicain."), "*Es mexicano.*", "*Es mexicana.*", "*Está mexicano.*", "*Soy mexicano.*"),
    Q(BT("Nous sommes argentins."), "*Somos argentinos.*", "*Son argentinos.*", "*Estamos argentinos.*", "*Sois argentinos.*"),
    Q(BT("Je m'appelle Marie."), "*Me llamo María.*", "*Te llamas María.*", "*Se llama María.*", "*Llamo María.*"),
    Q(BT("J'ai douze ans."), "*Tengo doce años.*", "*Soy doce años.*", "*Tengo dos años.*", "*Estoy doce años.*"),
    Q(BT("J'habite à Nouméa."), "*Vivo en Nouméa.*", "*Vivo a Nouméa.*", "*Vive en Nouméa.*", "*Soy en Nouméa.*"),
    Q(BT("Tu es colombienne ?"), "*¿Eres colombiana?*", "*¿Es colombiana?*", "*¿Estás colombiana?*", "*¿Eres colombiano?*"),
])
OR = lambda fr: f"Quel mot espagnol, qui signifie « {fr} », est bien écrit ?"
lot("sal", "Le son « gn » s'écrit *ñ* ; le son « y » s'écrit souvent *ll* ou *y*. Les doubles consonnes sont rares en espagnol.", [
    Q(OR("année"), "*año*", "*anio*", "*anyo*", "*agno*"),
    Q(OR("Espagne"), "*España*", "*Espana*", "*Espagna*", "*Españia*"),
    Q(OR("enfant"), "*niño*", "*ninio*", "*nigno*", "*niñyo*"),
    Q(OR("demain"), "*mañana*", "*manana*", "*magnana*", "*mañiana*"),
    Q(OR("montagne"), "*montaña*", "*montagna*", "*montania*", "*montanya*"),
    Q(OR("pluie"), "*lluvia*", "*yuvia*", "*lubia*", "*lluvía*"),
    Q(OR("rue"), "*calle*", "*caye*", "*cale*", "*calley*"),
    Q(OR("plage"), "*playa*", "*plalla*", "*plaia*", "*plaja*"),
])
CL = lambda es: f"En classe, que veut dire « *{es}* » ?"
lot("sal", "Les consignes de classe sont souvent à l'impératif : *escucha* (écoute), *escribe* (écris), *lee* (lis), *repite* (répète).", [
    Q(CL("¿Puedo ir al baño?"), "Je peux aller aux toilettes ?", "Je peux ouvrir la fenêtre ?", "Je peux sortir mon cahier ?", "Je peux boire de l'eau ?"),
    Q(CL("No entiendo."), "Je ne comprends pas.", "Je ne sais pas.", "Je n'entends pas.", "Je n'ai pas fini."),
    Q(CL("Repite, por favor."), "Répète, s'il te plaît.", "Réponds, s'il te plaît.", "Lis, s'il te plaît.", "Écris, s'il te plaît."),
    Q(CL("¿Cómo se dice…?"), "Comment dit-on… ?", "Comment ça s'écrit… ?", "Que signifie… ?", "Qui a dit… ?"),
    Q(CL("Abrid los cuadernos."), "Ouvrez vos cahiers.", "Fermez vos cahiers.", "Sortez vos livres.", "Écrivez la date."),
    Q(CL("Escucha."), "Écoute.", "Écris.", "Regarde.", "Lis."),
    Q(CL("Lo siento."), "Je suis désolé.", "Je le sens.", "Je suis assis.", "Je le sais."),
    Q(CL("¡Silencio, por favor!"), "Silence, s'il vous plaît !", "Doucement, s'il vous plaît !", "Asseyez-vous, s'il vous plaît !", "Levez-vous, s'il vous plaît !"),
])
CP = lambda es: f"Quel mot complète la phrase « *{es}* » ?"
lot("sal", "*Me llamo, te llamas, se llama* (s'appeler) ; *tengo, tienes, tiene* (avoir) ; *soy, eres, es* (être).", [
    Q(CP("… llamo Pedro."), "*Me*", "*Te*", "*Se*", "*Mi*"),
    Q(CP("¿Cómo … llamas?"), "*te*", "*me*", "*se*", "*tu*"),
    Q(CP("Mi hermana … llama Carmen."), "*se*", "*me*", "*te*", "*la*"),
    Q(CP("Yo … trece años."), "*tengo*", "*tiene*", "*soy*", "*tienes*"),
    Q(CP("¿Cuántos años … (tú)?"), "*tienes*", "*tengo*", "*tiene*", "*eres*"),
    Q(CP("Yo … de Francia."), "*soy*", "*estoy*", "*es*", "*tengo*"),
    Q(CP("Ella … en Madrid. (vivir)"), "*vive*", "*vivo*", "*vives*", "*viven*"),
    Q(CP("Nosotros … franceses."), "*somos*", "*son*", "*estamos*", "*sois*"),
])
PD = lambda fr: f"Que dit-on en espagnol pour {fr} ?"
lot("sal", "Les formules de politesse : *gracias* (merci), *perdón* (pardon), *vale* (d'accord), *¡Buen provecho!* (bon appétit), *¡Feliz…!* (joyeux…).", [
    Q(PD("dire au revoir"), "*Hasta luego.*", "*Buenos días.*", "*¿Qué tal?*", "*Encantado.*"),
    Q(PD("remercier"), "*Gracias.*", "*Perdón.*", "*Por favor.*", "*De nada.*"),
    Q(PD("s'excuser"), "*Perdón.*", "*Gracias.*", "*Hola.*", "*Vale.*"),
    Q(PD("dire « d'accord »"), "*Vale.*", "*Hola.*", "*Nada.*", "*Adiós.*"),
    Q(PD("souhaiter la bienvenue"), "*¡Bienvenido!*", "*¡Buen provecho!*", "*¡Felicidades!*", "*¡Salud!*"),
    Q(PD("souhaiter bon appétit"), "*¡Buen provecho!*", "*¡Bienvenido!*", "*¡Buena suerte!*", "*¡Salud!*"),
    Q(PD("souhaiter un joyeux anniversaire"), "*¡Feliz cumpleaños!*", "*¡Feliz Navidad!*", "*¡Buen viaje!*", "*¡Enhorabuena!*"),
    Q(PD("souhaiter bonne chance"), "*¡Buena suerte!*", "*¡Buen viaje!*", "*¡Buen provecho!*", "*¡Que aproveche!*"),
])

# ============================================================ NOMBRES, DATES ET HEURE
NB = lambda es: f"Quel nombre s'écrit « *{es}* » ?"
lot("num", "De 16 à 29, on écrit en un seul mot (*dieciséis, veintiuno…*) ; à partir de 31, avec *y* : *treinta y uno*.", [
    Q(NB("quince"), "15", "5", "50", "14"),
    Q(NB("veintiséis"), "26", "62", "20", "16"),
    Q(NB("treinta y ocho"), "38", "83", "18", "28"),
    Q(NB("doce"), "12", "2", "20", "11"),
    Q(NB("cuarenta y cinco"), "45", "54", "15", "40"),
    Q(NB("diecisiete"), "17", "7", "70", "16"),
    Q(NB("sesenta"), "60", "70", "16", "6"),
    Q(NB("noventa y uno"), "91", "19", "71", "81"),
])
EC = lambda n: f"Comment s'écrit {n} en espagnol ?"
lot("num", "11 à 15 : *once, doce, trece, catorce, quince*. Dizaines : *veinte, treinta, cuarenta, cincuenta, sesenta, setenta, ochenta, noventa, cien*.", [
    Q(EC(13), "*trece*", "*tres*", "*treinta*", "*doce*"),
    Q(EC(21), "*veintiuno*", "*veinte y uno*", "*dos uno*", "*doce*"),
    Q(EC(50), "*cincuenta*", "*quince*", "*cinco*", "*sesenta*"),
    Q(EC(16), "*dieciséis*", "*seis*", "*sesenta*", "*diecisiete*"),
    Q(EC(70), "*setenta*", "*sesenta*", "*siete*", "*diecisiete*"),
    Q(EC(100), "*cien*", "*mil*", "*diez*", "*ciento uno*"),
    Q(EC(14), "*catorce*", "*cuatro*", "*cuarenta*", "*cuatorce*"),
    Q(EC(29), "*veintinueve*", "*veinte nueve*", "*noventa y dos*", "*diecinueve*"),
])
CA = lambda es: f"Combien font « *{es}* » ?"
lot("num", "*más* = plus, *menos* = moins, *por* = fois. Calcule en chiffres, puis écris le résultat en espagnol.", [
    Q(CA("cuatro más cinco"), "*nueve*", "*ocho*", "*diez*", "*nuevo*"),
    Q(CA("diez más seis"), "*dieciséis*", "*dieciocho*", "*sesenta*", "*catorce*"),
    Q(CA("veinte menos ocho"), "*doce*", "*once*", "*dos*", "*veintiocho*"),
    Q(CA("tres por cuatro"), "*doce*", "*siete*", "*trece*", "*catorce*"),
    Q(CA("quince más quince"), "*treinta*", "*trece*", "*cincuenta*", "*veinte*"),
    Q(CA("cien menos cincuenta"), "*cincuenta*", "*quince*", "*cien*", "*cuarenta*"),
    Q(CA("once más nueve"), "*veinte*", "*diecinueve*", "*doce*", "*veintiuno*"),
    Q(CA("seis por cinco"), "*treinta*", "*once*", "*trece*", "*treinta y cinco*"),
])
AP = lambda es: f"Quel jour vient après « *{es}* » ?"
lot("num", "La semaine : *lunes, martes, miércoles, jueves, viernes, sábado, domingo*. Les jours ne prennent pas de majuscule.", [
    Q(AP("lunes"), "*martes*", "*miércoles*", "*domingo*", "*jueves*"),
    Q(AP("martes"), "*miércoles*", "*jueves*", "*lunes*", "*viernes*"),
    Q(AP("miércoles"), "*jueves*", "*martes*", "*viernes*", "*sábado*"),
    Q(AP("jueves"), "*viernes*", "*miércoles*", "*sábado*", "*lunes*"),
    Q(AP("viernes"), "*sábado*", "*domingo*", "*jueves*", "*martes*"),
    Q(AP("sábado"), "*domingo*", "*lunes*", "*viernes*", "*miércoles*"),
    Q(AP("domingo"), "*lunes*", "*sábado*", "*martes*", "*jueves*"),
    Q(TR("le week-end"), "*el fin de semana*", "*la semana*", "*el domingo*", "*el fin del día*"),
])
lot("num", "Les mois : *enero, febrero, marzo, abril, mayo, junio, julio, agosto, septiembre, octubre, noviembre, diciembre*.", [
    Q("Quel mois vient après « *enero* » ?", "*febrero*", "*marzo*", "*diciembre*", "*junio*"),
    Q(TR("juillet"), "*julio*", "*junio*", "*julia*", "*agosto*"),
    Q(TR("août"), "*agosto*", "*abril*", "*octubre*", "*julio*"),
    Q("Quel mois vient avant « *mayo* » ?", "*abril*", "*junio*", "*marzo*", "*agosto*"),
    Q(TR("décembre"), "*diciembre*", "*noviembre*", "*deciembre*", "*dicembre*"),
    Q(TR("septembre"), "*septiembre*", "*octubre*", "*septembre*", "*noviembre*"),
    Q("Que fête-t-on le *25 de diciembre* ?", "*la Navidad*", "*el Año Nuevo*", "*los Reyes Magos*", "*la Semana Santa*"),
    Q(TR("le printemps"), "*la primavera*", "*el verano*", "*el otoño*", "*el invierno*"),
])
HR = lambda es: f"Quelle heure est-il ? « *{es}* »"
lot("num", "*y cuarto* = et quart, *y media* = et demie, *menos cuarto* = moins le quart : *las cinco menos cuarto* = 4 h 45.", [
    Q(HR("Son las tres y media."), "3 h 30", "3 h 15", "2 h 30", "3 h 45"),
    Q(HR("Es la una y cuarto."), "1 h 15", "1 h 45", "12 h 45", "1 h 30"),
    Q(HR("Son las cinco menos cuarto."), "4 h 45", "5 h 15", "5 h 45", "4 h 15"),
    Q(HR("Son las diez y diez."), "10 h 10", "10 h 00", "10 h 20", "9 h 50"),
    Q(HR("Son las ocho menos diez."), "7 h 50", "8 h 10", "8 h 50", "7 h 10"),
    Q(HR("Son las doce en punto."), "12 h 00", "12 h 30", "2 h 00", "11 h 00"),
    Q(HR("Son las siete y veinte."), "7 h 20", "7 h 40", "6 h 40", "8 h 20"),
    Q(HR("Son las nueve menos veinticinco."), "8 h 35", "9 h 25", "8 h 25", "9 h 35"),
])
IL = lambda h: f"Comment dit-on « Il est {h} » en espagnol ?"
lot("num", "*Es la una*, mais *son las dos, las tres…* Après la demie, on part de l'heure suivante avec *menos* : 2 h 45 = *las tres menos cuarto*.", [
    Q(IL("6 h 30"), "*Son las seis y media.*", "*Son las seis y cuarto.*", "*Es la seis y media.*", "*Son las media seis.*"),
    Q(IL("1 h"), "*Es la una.*", "*Son las una.*", "*Es el uno.*", "*Son la una.*"),
    Q(IL("9 h 15"), "*Son las nueve y cuarto.*", "*Son las nueve menos cuarto.*", "*Son las nueve y media.*", "*Es la nueve y cuarto.*"),
    Q(IL("2 h 45"), "*Son las tres menos cuarto.*", "*Son las dos menos cuarto.*", "*Son las dos y cuarto.*", "*Son las tres y cuarto.*"),
    Q(IL("11 h 05"), "*Son las once y cinco.*", "*Son las cinco y once.*", "*Son las once menos cinco.*", "*Es la once y cinco.*"),
    Q(IL("4 h 40"), "*Son las cinco menos veinte.*", "*Son las cuatro menos veinte.*", "*Son las cinco y veinte.*", "*Son las cuatro y veinte.*"),
    Q(IL("midi"), "*Es mediodía.*", "*Es medianoche.*", "*Son las doce de la noche.*", "*Es la mañana.*"),
    Q(IL("8 h pile"), "*Son las ocho en punto.*", "*Son las ocho y punto.*", "*Es la ocho.*", "*Son las ocho y media.*"),
])
lot("num", "La date : *el* + nombre + *de* + mois : *el catorce de julio*. *Hoy* = aujourd'hui, *mañana* = demain.", [
    Q(TR("le 14 juillet"), "*el catorce de julio*", "*el cuarenta de julio*", "*el catorce de junio*", "*el cuatro de julio*"),
    Q(TR("le 2 mars"), "*el dos de marzo*", "*el doce de marzo*", "*el dos de mayo*", "*el dos de martes*"),
    Q(TR("le 24 septembre"), "*el veinticuatro de septiembre*", "*el veinticinco de septiembre*", "*el veinticuatro de octubre*", "*el cuarenta y dos de septiembre*"),
    Q("Quelle date est « *el treinta de noviembre* » ?", "le 30 novembre", "le 13 novembre", "le 30 décembre", "le 3 novembre"),
    Q("Quelle date est « *el quince de agosto* » ?", "le 15 août", "le 5 août", "le 15 avril", "le 50 août"),
    Q(SENS("Hoy es martes."), "Aujourd'hui, c'est mardi.", "Aujourd'hui, c'est mercredi.", "Demain, c'est mardi.", "Hier, c'était mardi."),
    Q(SENS("Mañana es sábado."), "Demain, c'est samedi.", "Aujourd'hui, c'est samedi.", "Ce matin, c'est samedi.", "Demain, c'est dimanche."),
    Q(SENS("Mi hermano tiene once años."), "Mon frère a 11 ans.", "Mon frère a 12 ans.", "Mon frère a 10 ans.", "Mon frère a 15 ans."),
])

# ============================================================ FAMILLE, CORPS ET PORTRAIT
QE = lambda es: f"Que veut dire « *{es}* » ?"
lot("fam", "*padre / madre* (père / mère), *hermano* (frère), *abuelo* (grand-père), *tío* (oncle), *primo* (cousin), *hijo* (fils).", [
    Q(QE("el abuelo"), "le grand-père", "l'oncle", "le père", "le cousin"),
    Q(QE("la tía"), "la tante", "la sœur", "la grand-mère", "la cousine"),
    Q(QE("el hermano"), "le frère", "le cousin", "le père", "l'oncle"),
    Q(QE("la prima"), "la cousine", "la sœur", "la tante", "la première"),
    Q(QE("los padres"), "les parents", "les grands-parents", "les frères", "les oncles"),
    Q(QE("el hijo"), "le fils", "le frère", "le neveu", "l'oncle"),
    Q(QE("la madre"), "la mère", "la grand-mère", "la tante", "la sœur"),
    Q(QE("el tío"), "l'oncle", "le grand-père", "le cousin", "le père"),
])
FA = lambda es: f"Complète : « *{es}* »"
lot("fam", "Dessine l'arbre généalogique : les parents de tes parents sont tes *abuelos*, leurs frères et sœurs tes *tíos*, leurs enfants tes *primos*.", [
    Q(FA("La madre de mi padre es mi…"), "*abuela*", "*tía*", "*madre*", "*prima*"),
    Q(FA("El hermano de mi madre es mi…"), "*tío*", "*abuelo*", "*primo*", "*hermano*"),
    Q(FA("La hija de mi tío es mi…"), "*prima*", "*hermana*", "*tía*", "*sobrina*"),
    Q(FA("El padre de mi madre es mi…"), "*abuelo*", "*tío*", "*padre*", "*primo*"),
    Q(FA("La hermana de mi padre es mi…"), "*tía*", "*abuela*", "*prima*", "*madre*"),
    Q(FA("Los hijos de mis tíos son mis…"), "*primos*", "*hermanos*", "*tíos*", "*abuelos*"),
    Q(FA("Los padres de mis padres son mis…"), "*abuelos*", "*tíos*", "*primos*", "*hermanos*"),
    Q(FA("El hijo de mi tía es mi…"), "*primo*", "*hermano*", "*tío*", "*sobrino*"),
])
lot("fam", "Le corps : *la cabeza* (tête), *los ojos* (yeux), *la boca* (bouche), *la mano* (main), *el brazo* (bras), *la pierna* (jambe).", [
    Q(QE("la cabeza"), "la tête", "le cou", "le cheveu", "le bras"),
    Q(QE("el brazo"), "le bras", "la jambe", "la main", "le dos"),
    Q(QE("la pierna"), "la jambe", "le pied", "la main", "le bras"),
    Q(QE("los ojos"), "les yeux", "les oreilles", "les dents", "les cheveux"),
    Q(QE("la boca"), "la bouche", "le nez", "la joue", "l'oreille"),
    Q(QE("el pelo"), "les cheveux", "la peau", "la tête", "le cou"),
    Q(QE("la mano"), "la main", "le pied", "le bras", "le doigt"),
    Q(QE("la nariz"), "le nez", "la bouche", "l'oreille", "le menton"),
])
lot("fam", "Taille : *alto / bajo* ; corpulence : *delgado / gordo* ; cheveux : *rubio* (blond), *moreno* (brun), *pelirrojo* (roux).", [
    Q(TR("grand") + " (pour une personne)", "*alto*", "*bajo*", "*gordo*", "*delgado*"),
    Q(TR("mince"), "*delgado*", "*gordo*", "*alto*", "*bajo*"),
    Q(TR("blond"), "*rubio*", "*moreno*", "*pelirrojo*", "*rojo*"),
    Q(TR("gentil"), "*simpático*", "*antipático*", "*tímido*", "*serio*"),
    Q(TR("drôle"), "*divertido*", "*aburrido*", "*serio*", "*triste*"),
    Q(TR("paresseux"), "*perezoso*", "*trabajador*", "*pesado*", "*presumido*"),
    Q(SENS("Tiene el pelo largo."), "Il a les cheveux longs.", "Il a les cheveux courts.", "Il est grand.", "Il a les yeux bleus."),
    Q(SENS("Es pelirroja."), "Elle est rousse.", "Elle est brune.", "Elle est blonde.", "Elle est polie."),
])
AC = lambda es, adj: f"Accorde l'adjectif *{adj}* : « *{es}* »"
lot("fam", "L'adjectif s'accorde : *-o* → *-a* au féminin ; on ajoute *-s* (voyelle) ou *-es* (consonne) au pluriel. *Inteligente* ne change pas au féminin.", [
    Q(AC("Mi hermana es muy …", "alto"), "*alta*", "*alto*", "*altas*", "*altos*"),
    Q(AC("Mis primos son …", "rubio"), "*rubios*", "*rubio*", "*rubias*", "*rubia*"),
    Q(AC("Las chicas son …", "simpático"), "*simpáticas*", "*simpáticos*", "*simpática*", "*simpático*"),
    Q(AC("Mi padre es …", "trabajador"), "*trabajador*", "*trabajadora*", "*trabajadores*", "*trabajadoras*"),
    Q(AC("Mi abuela es …", "inteligente"), "*inteligente*", "*inteligenta*", "*inteligentes*", "*inteligento*"),
    Q(AC("Mis hermanas son …", "moreno"), "*morenas*", "*morenos*", "*morena*", "*moreno*"),
    Q(AC("El profesor es …", "divertido"), "*divertido*", "*divertida*", "*divertidos*", "*divertidas*"),
    Q(AC("Mis tíos son …", "joven"), "*jóvenes*", "*jóvens*", "*joven*", "*jovenas*"),
])
lot("fam", "Un état passager (fatigué, malade, content, en colère…) s'exprime avec *estar* : *estoy, estás, está, estamos, estáis, están*.", [
    Q(SENS("Estoy cansado."), "Je suis fatigué.", "Je suis malade.", "Je suis content.", "Je suis marié."),
    Q(SENS("Estoy enfermo."), "Je suis malade.", "Je suis enfermé.", "Je suis fatigué.", "Je suis en colère."),
    Q(SENS("Está contenta."), "Elle est contente.", "Il est content.", "Elle est triste.", "Elle compte."),
    Q(SENS("Estamos nerviosos."), "Nous sommes nerveux.", "Nous sommes en colère.", "Vous êtes nerveux.", "Nous sommes calmes."),
    Q(SENS("Estás triste."), "Tu es triste.", "Il est triste.", "Tu es tranquille.", "Je suis triste."),
    Q(SENS("Está enfadado."), "Il est en colère.", "Il est fatigué.", "Il s'ennuie.", "Il est enfermé."),
    Q(SENS("Estoy aburrido."), "Je m'ennuie.", "Je suis occupé.", "Je suis heureux.", "Je suis perdu."),
    Q(SENS("Están preocupados."), "Ils sont inquiets.", "Ils sont occupés.", "Ils sont pressés.", "Nous sommes inquiets."),
])
lot("fam", "Couleurs : *rojo, verde, amarillo, azul, negro, blanco*. Vêtements : *la camiseta* (tee-shirt), *los zapatos* (chaussures).", [
    Q(QE("rojo"), "rouge", "rose", "orange", "jaune"),
    Q(QE("verde"), "vert", "violet", "bleu", "gris"),
    Q(QE("amarillo"), "jaune", "marron", "blanc", "bleu ciel"),
    Q(QE("negro"), "noir", "blanc", "gris", "marron"),
    Q(QE("azul"), "bleu", "gris", "vert", "violet"),
    Q(QE("blanco"), "blanc", "bleu", "noir", "beige"),
    Q(QE("la camiseta"), "le tee-shirt", "la chemise", "le pantalon", "la casquette"),
    Q(QE("los zapatos"), "les chaussures", "les chaussettes", "les sacs", "les bottes"),
])
lot("fam", "Pour décrire : *ser* (*es alto*), *tener* (*tiene los ojos azules*), *llevar* pour ce qu'on porte (*lleva gafas*).", [
    Q(BT("Il a les yeux bleus."), "*Tiene los ojos azules.*", "*Es los ojos azules.*", "*Tiene los ojos azul.*", "*Tiene las ojas azules.*"),
    Q(BT("Elle a les cheveux bruns."), "*Tiene el pelo moreno.*", "*Es el pelo moreno.*", "*Tiene el pelo rubio.*", "*Tiene los pelos morena.*"),
    Q(BT("Il porte des lunettes."), "*Lleva gafas.*", "*Lleva gorra.*", "*Es gafas.*", "*Mira gafas.*"),
    Q(BT("Elle est grande et mince."), "*Es alta y delgada.*", "*Es alta y gorda.*", "*Está alta y delgada.*", "*Es alto y delgado.*"),
    Q(BT("Il a une barbe."), "*Tiene barba.*", "*Es barba.*", "*Tiene bigote.*", "*Lleva bata.*"),
    Q(BT("J'ai les cheveux courts."), "*Tengo el pelo corto.*", "*Tengo el pelo largo.*", "*Soy el pelo corto.*", "*Tienes el pelo corto.*"),
    Q(BT("Mon frère est brun."), "*Mi hermano es moreno.*", "*Mi hermana es morena.*", "*Mi hermano está moreno.*", "*Mi hermano es rubio.*"),
    Q(BT("Ils sont sympathiques."), "*Son simpáticos.*", "*Son simpático.*", "*Están simpáticos.*", "*Somos simpáticos.*"),
])

# ============================================================ ÉCOLE ET VIE QUOTIDIENNE
lot("vid", "Le matériel : *el cuaderno* (cahier), *el libro* (livre), *la mochila* (cartable), *el estuche* (trousse), *el bolígrafo* (stylo).", [
    Q(QE("el cuaderno"), "le cahier", "le livre", "le cartable", "la trousse"),
    Q(QE("la mochila"), "le cartable", "la trousse", "la règle", "la gomme"),
    Q(QE("el lápiz"), "le crayon", "la gomme", "le stylo", "le taille-crayon"),
    Q(QE("la regla"), "la règle", "la gomme", "la colle", "la trousse"),
    Q(QE("el bolígrafo"), "le stylo", "le crayon", "le feutre", "le classeur"),
    Q(QE("la goma"), "la gomme", "la colle", "la règle", "les ciseaux"),
    Q(QE("las tijeras"), "les ciseaux", "les crayons", "les feuilles", "les règles"),
    Q(QE("la pizarra"), "le tableau", "la craie", "le bureau", "la fenêtre"),
])
MA = lambda es: f"Quelle matière est « *{es}* » ?"
lot("vid", "Les matières ressemblent souvent au français : *la historia, la geografía, la música*. Attention : *la educación física* = l'EPS.", [
    Q(MA("la historia"), "l'histoire", "la géographie", "les arts plastiques", "la musique"),
    Q(MA("la educación física"), "l'EPS", "les sciences", "la technologie", "les arts plastiques"),
    Q(MA("las ciencias naturales"), "les SVT", "la physique", "la géographie", "les mathématiques"),
    Q(MA("la música"), "la musique", "les mathématiques", "l'anglais", "les arts plastiques"),
    Q(MA("el inglés"), "l'anglais", "l'espagnol", "l'allemand", "le français"),
    Q(MA("la plástica"), "les arts plastiques", "la technologie", "la musique", "l'EPS"),
    Q(TR("les mathématiques"), "*las matemáticas*", "*los matemáticas*", "*las matematicás*", "*las mathemáticas*"),
    Q(MA("la geografía"), "la géographie", "la géologie", "l'histoire", "la physique"),
])
lot("vid", "*Gustar* s'accorde avec ce qui plaît : *me gusta* + singulier ou verbe, *me gustan* + pluriel. *Me, te, le, nos, os, les* indiquent à qui.", [
    Q(CP("Me … el fútbol."), "*gusta*", "*gustan*", "*gusto*", "*gustas*"),
    Q(CP("Me … los videojuegos."), "*gustan*", "*gusta*", "*gustamos*", "*gusto*"),
    Q(CP("¿Te … las matemáticas?"), "*gustan*", "*gusta*", "*gustas*", "*gusto*"),
    Q(CP("A mi hermano le … leer."), "*gusta*", "*gustan*", "*gusto*", "*gustas*"),
    Q(CP("No me … las verduras."), "*gustan*", "*gusta*", "*gusto*", "*gustáis*"),
    Q(CP("¿A ti te … bailar?"), "*gusta*", "*gustas*", "*gustan*", "*gusto*"),
    Q(CP("Nos … la playa."), "*gusta*", "*gustan*", "*gustamos*", "*gustáis*"),
    Q(CP("A mis padres les … el cine."), "*gusta*", "*gustan*", "*gusto*", "*gustáis*"),
])
lot("vid", "Les loisirs : *jugar a* (jouer à), *montar en bici* (faire du vélo), *ver la tele* (regarder la télé), *escuchar* (écouter), *nadar* (nager).", [
    Q(SENS("jugar al fútbol"), "jouer au football", "regarder le football", "jouer aux cartes", "faire du vélo"),
    Q(SENS("montar en bici"), "faire du vélo", "faire de la moto", "faire du cheval", "réparer le vélo"),
    Q(SENS("ver la tele"), "regarder la télé", "écouter la radio", "aller au cinéma", "jouer à la console"),
    Q(SENS("escuchar música"), "écouter de la musique", "jouer de la musique", "chanter", "danser"),
    Q(SENS("nadar"), "nager", "danser", "naviguer", "marcher"),
    Q(SENS("ir de compras"), "faire les magasins", "aller à la plage", "se promener", "cuisiner"),
    Q(SENS("leer un libro"), "lire un livre", "écrire un livre", "acheter un livre", "prêter un livre"),
    Q(SENS("pasear al perro"), "promener le chien", "laver le chien", "nourrir le chien", "dessiner le chien"),
])
lot("vid", "La maison : *la cocina* (cuisine), *el dormitorio* (chambre), *el salón* (salon), *el cuarto de baño* (salle de bains).", [
    Q(QE("la cocina"), "la cuisine", "la chambre", "le salon", "la salle de bains"),
    Q(QE("el dormitorio"), "la chambre", "le salon", "le grenier", "la salle à manger"),
    Q(QE("el cuarto de baño"), "la salle de bains", "la cuisine", "le jardin", "le couloir"),
    Q(QE("el salón"), "le salon", "la cuisine", "le garage", "le jardin"),
    Q(QE("la cama"), "le lit", "la chambre", "le canapé", "la table"),
    Q(QE("la ventana"), "la fenêtre", "la porte", "le mur", "le toit"),
    Q(QE("el jardín"), "le jardin", "le garage", "la terrasse", "le balcon"),
    Q(QE("la mesa"), "la table", "la chaise", "l'armoire", "le lit"),
])
lot("vid", "Les repas : *el desayuno* (petit déjeuner), *la comida* (déjeuner), *la merienda* (goûter), *la cena* (dîner).", [
    Q(QE("el desayuno"), "le petit déjeuner", "le déjeuner", "le dîner", "le goûter"),
    Q(QE("la cena"), "le dîner", "le déjeuner", "le petit déjeuner", "le goûter"),
    Q(QE("el pan"), "le pain", "la pomme de terre", "le poisson", "le fromage"),
    Q(QE("el agua"), "l'eau", "le jus", "le lait", "le café"),
    Q(QE("la manzana"), "la pomme", "la banane", "la poire", "l'orange"),
    Q(QE("el pescado"), "le poisson", "la viande", "le poulet", "le pêcheur"),
    Q(QE("el queso"), "le fromage", "le beurre", "le jambon", "les œufs"),
    Q(QE("la leche"), "le lait", "le jus", "l'eau", "les légumes"),
])
lot("vid", "La journée : *me levanto* (je me lève), *me ducho* (je me douche), *desayuno*, *voy al colegio*, *como*, *vuelvo a casa*, *me acuesto* (je me couche).", [
    Q(SENS("Me levanto a las siete."), "Je me lève à 7 h.", "Je me couche à 7 h.", "Je me lave à 7 h.", "Il se lève à 7 h."),
    Q(SENS("Me ducho por la mañana."), "Je me douche le matin.", "Je me douche le soir.", "Je m'habille le matin.", "Je déjeune le matin."),
    Q(SENS("Desayuno a las siete y media."), "Je prends mon petit déjeuner à 7 h 30.", "Je dîne à 7 h 30.", "Je déjeune à 7 h 30.", "Je me réveille à 7 h 30."),
    Q(SENS("Voy al colegio en autobús."), "Je vais au collège en bus.", "Je vais au collège à pied.", "Je rentre du collège en bus.", "Je vais au collège en voiture."),
    Q(SENS("Como en el comedor."), "Je mange à la cantine.", "Je mange dans le salon.", "Je mange au restaurant.", "Je cuisine à la cantine."),
    Q(SENS("Hago los deberes."), "Je fais mes devoirs.", "Je fais les courses.", "Je fais le ménage.", "Je dois partir."),
    Q(SENS("Me acuesto a las diez."), "Je me couche à 10 h.", "Je me lève à 10 h.", "Je m'assois à 10 h.", "Je me repose à 10 h."),
    Q(SENS("Vuelvo a casa a las cuatro."), "Je rentre à la maison à 4 h.", "Je pars de la maison à 4 h.", "Je reste à la maison à 4 h.", "Je range la maison à 4 h."),
])
lot("vid", "En ville : *la playa* (plage), *la biblioteca* (bibliothèque), *la panadería* (boulangerie), *el ayuntamiento* (mairie). *Hay* = il y a.", [
    Q(QE("la playa"), "la plage", "la place", "la pluie", "le port"),
    Q(QE("la biblioteca"), "la bibliothèque", "la librairie", "le bureau", "le collège"),
    Q(QE("el ayuntamiento"), "la mairie", "la gare", "l'hôpital", "le stade"),
    Q(QE("la panadería"), "la boulangerie", "la boucherie", "la pharmacie", "la poissonnerie"),
    Q(QE("el mercado"), "le marché", "la mer", "le parc", "la poste"),
    Q(QE("la iglesia"), "l'église", "l'école", "le musée", "la mosquée"),
    Q(QE("el parque"), "le parc", "le parking", "le port", "la place"),
    Q(SENS("En mi barrio hay un cine."), "Dans mon quartier, il y a un cinéma.", "Dans ma rue, il y a un cinéma.", "Dans mon quartier, il n'y a pas de cinéma.", "Dans ma ville, il y avait un cinéma."),
])

# ============================================================ GRAMMAIRE
CJ = lambda v, s: f"Conjugue *{v}* au présent avec « *{s}* »."
lot("gra", "*Ser* au présent : *soy, eres, es, somos, sois, son*. *Usted* et *ustedes* se conjuguent comme *él* et *ellos*.", [
    Q(CJ("ser", "yo"), "*soy*", "*eres*", "*es*", "*estoy*"),
    Q(CJ("ser", "tú"), "*eres*", "*es*", "*soy*", "*estás*"),
    Q(CJ("ser", "ella"), "*es*", "*está*", "*eres*", "*son*"),
    Q(CJ("ser", "nosotros"), "*somos*", "*sois*", "*son*", "*estamos*"),
    Q(CJ("ser", "vosotros"), "*sois*", "*somos*", "*son*", "*estáis*"),
    Q(CJ("ser", "ellos"), "*son*", "*sois*", "*están*", "*es*"),
    Q(CJ("ser", "usted"), "*es*", "*eres*", "*está*", "*son*"),
    Q(CJ("ser", "ustedes"), "*son*", "*sois*", "*somos*", "*están*"),
])
lot("gra", "*Tener* au présent : *tengo, tienes, tiene, tenemos, tenéis, tienen*.", [
    Q(CJ("tener", "yo"), "*tengo*", "*tienes*", "*tiene*", "*tenemos*"),
    Q(CJ("tener", "tú"), "*tienes*", "*tiene*", "*tengo*", "*tenéis*"),
    Q(CJ("tener", "ella"), "*tiene*", "*tienes*", "*tengo*", "*tienen*"),
    Q(CJ("tener", "nosotros"), "*tenemos*", "*tenéis*", "*tienen*", "*tengamos*"),
    Q(CJ("tener", "vosotros"), "*tenéis*", "*tenemos*", "*tienen*", "*tienes*"),
    Q(CJ("tener", "ellos"), "*tienen*", "*tiene*", "*tenéis*", "*tenemos*"),
    Q(CJ("tener", "usted"), "*tiene*", "*tienes*", "*tienen*", "*tengo*"),
    Q(CJ("tener", "mi madre y yo"), "*tenemos*", "*tienen*", "*tenéis*", "*tengo*"),
])
lot("gra", "Verbes en *-ar* : *-o, -as, -a, -amos, -áis, -an* (*hablo, hablas, habla…*). *Jugar* est irrégulier : *juego, juegas…*", [
    Q(CJ("hablar", "yo"), "*hablo*", "*habla*", "*hablas*", "*hablé*"),
    Q(CJ("cantar", "tú"), "*cantas*", "*canta*", "*canto*", "*cantáis*"),
    Q(CJ("bailar", "ella"), "*baila*", "*bailo*", "*bailas*", "*bailan*"),
    Q(CJ("estudiar", "nosotros"), "*estudiamos*", "*estudiáis*", "*estudian*", "*estudiemos*"),
    Q(CJ("trabajar", "vosotros"), "*trabajáis*", "*trabajamos*", "*trabajan*", "*trabajas*"),
    Q(CJ("escuchar", "ellos"), "*escuchan*", "*escucha*", "*escucháis*", "*escuchamos*"),
    Q(CJ("mirar", "yo"), "*miro*", "*mira*", "*miras*", "*miran*"),
    Q(CJ("jugar", "yo"), "*juego*", "*jugo*", "*juega*", "*jugamos*"),
])
lot("gra", "Verbes en *-er* : *-o, -es, -e, -emos, -éis, -en*. Verbes en *-ir* : *-o, -es, -e, -imos, -ís, -en*.", [
    Q(CJ("comer", "yo"), "*como*", "*come*", "*comes*", "*comemos*"),
    Q(CJ("beber", "tú"), "*bebes*", "*bebe*", "*bebo*", "*bebéis*"),
    Q(CJ("vivir", "nosotros"), "*vivimos*", "*vivemos*", "*viven*", "*vivís*"),
    Q(CJ("leer", "ella"), "*lee*", "*lees*", "*leo*", "*leen*"),
    Q(CJ("escribir", "vosotros"), "*escribís*", "*escribéis*", "*escribimos*", "*escriben*"),
    Q(CJ("aprender", "ellos"), "*aprenden*", "*aprende*", "*aprendéis*", "*aprendan*"),
    Q(CJ("abrir", "tú"), "*abres*", "*abre*", "*abro*", "*abrís*"),
    Q(CJ("correr", "nosotros"), "*corremos*", "*corrimos*", "*corréis*", "*corren*"),
])
AR = lambda es: f"Quel article convient : « *… {es}* » ?"
lot("gra", "*El* (masculin), *la* (féminin), *los* et *las* au pluriel. Souvent *-o* = masculin et *-a* = féminin, mais attention : *la mano, el día, el problema*.", [
    Q(AR("casa"), "*la*", "*el*", "*los*", "*las*"),
    Q(AR("libro"), "*el*", "*la*", "*los*", "*las*"),
    Q(AR("chicas"), "*las*", "*los*", "*la*", "*el*"),
    Q(AR("perros"), "*los*", "*las*", "*el*", "*la*"),
    Q(AR("mano"), "*la*", "*el*", "*los*", "*las*"),
    Q(AR("día"), "*el*", "*la*", "*los*", "*las*"),
    Q(AR("problema"), "*el*", "*la*", "*los*", "*las*"),
    Q(AR("ciudades"), "*las*", "*los*", "*la*", "*el*"),
])
PL = lambda es: f"Quel est le pluriel de « *{es}* » ?"
lot("gra", "Pluriel : *-s* après une voyelle, *-es* après une consonne. Le *z* devient *c* : *el lápiz* → *los lápices*.", [
    Q(PL("el lápiz"), "*los lápices*", "*los lápizes*", "*los lápiz*", "*las lápices*"),
    Q(PL("la flor"), "*las flores*", "*las flors*", "*los flores*", "*las flore*"),
    Q(PL("el chico"), "*los chicos*", "*los chicoes*", "*el chicos*", "*las chicos*"),
    Q(PL("el profesor"), "*los profesores*", "*los profesors*", "*los profesoras*", "*las profesores*"),
    Q(PL("la ciudad"), "*las ciudades*", "*las ciudads*", "*las ciudadas*", "*los ciudades*"),
    Q(PL("el pez"), "*los peces*", "*los pezes*", "*los pez*", "*las peces*"),
    Q(PL("el autobús"), "*los autobuses*", "*los autobúses*", "*los autobús*", "*los autobusos*"),
    Q(PL("la mujer"), "*las mujeres*", "*las mujers*", "*las mujeras*", "*los mujeres*"),
])
PO = lambda fr, es: f"Quel possessif traduit « {fr} » dans « *{es}* » ?"
lot("gra", "Possessifs : *mi/mis* (mon, ma, mes), *tu/tus* (ton, tes), *su/sus* (son, sa, ses, leur, leurs), *nuestro/a* (notre), *vuestro/a* (votre).", [
    Q(PO("ma", "… hermana se llama Ana"), "*mi*", "*mía*", "*tu*", "*su*"),
    Q(PO("mes", "… padres son simpáticos"), "*mis*", "*mi*", "*mios*", "*sus*"),
    Q(PO("ton", "… perro es grande"), "*tu*", "*tú*", "*su*", "*mi*"),
    Q(PO("sa", "Pablo vive con … madre"), "*su*", "*sus*", "*tu*", "*se*"),
    Q(PO("notre", "… profesora es de Madrid"), "*nuestra*", "*nuestro*", "*nuestras*", "*vuestra*"),
    Q(PO("vos", "¿Dónde viven … amigos? (à vous deux)"), "*vuestros*", "*vuestras*", "*nuestros*", "*vuestro*"),
    Q(PO("leurs", "Mis tíos y … hijos"), "*sus*", "*su*", "*suyos*", "*tus*"),
    Q(PO("tes", "¿Dónde están … zapatos?"), "*tus*", "*tu*", "*tús*", "*sus*"),
])
IN = lambda es: f"Quel mot interrogatif complète « *¿… {es}* » ?"
lot("gra", "*¿Cómo?* comment, *¿Dónde?* où, *¿Cuándo?* quand, *¿Quién?* qui, *¿Qué?* que/quel, *¿Cuántos/as?* combien, *¿Por qué?* pourquoi. Ils portent un accent.", [
    Q(IN("te llamas?"), "*Cómo*", "*Qué*", "*Dónde*", "*Cuándo*"),
    Q(IN("vives?"), "*Dónde*", "*Cómo*", "*Quién*", "*Cuánto*"),
    Q(IN("años tienes?"), "*Cuántos*", "*Cuántas*", "*Qué*", "*Cuál*"),
    Q(IN("es tu profesor de español?"), "*Quién*", "*Qué*", "*Dónde*", "*Cuándo*"),
    Q(IN("es tu cumpleaños?"), "*Cuándo*", "*Dónde*", "*Quién*", "*Cuántos*"),
    Q(IN("hora es?"), "*Qué*", "*Cuál*", "*Cómo*", "*Cuánta*"),
    Q(IN("hermanas tienes?"), "*Cuántas*", "*Cuántos*", "*Cuánto*", "*Qué tal*"),
    Q(IN("no vienes? — Porque estoy enfermo."), "*Por qué*", "*Porque*", "*Qué*", "*Cuándo*"),
])

# ============================================================ LE MONDE HISPANIQUE
CAP = lambda p: f"Quelle est la capitale {p} ?"
lot("cul", "Pense à la carte de l'Espagne et de l'Amérique latine : la capitale n'est pas toujours la ville la plus connue des touristes.", [
    Q(CAP("de l'Espagne"), "Madrid", "Barcelone", "Séville", "Lisbonne"),
    Q(CAP("du Mexique"), "Mexico", "Guadalajara", "Cancún", "Bogota"),
    Q(CAP("de l'Argentine"), "Buenos Aires", "Santiago", "Montevideo", "Lima"),
    Q(CAP("du Pérou"), "Lima", "Quito", "La Paz", "Cuzco"),
    Q(CAP("de la Colombie"), "Bogota", "Medellín", "Caracas", "Quito"),
    Q(CAP("du Chili"), "Santiago", "Valparaíso", "Buenos Aires", "Lima"),
    Q(CAP("de Cuba"), "La Havane", "Saint-Domingue", "San Juan", "Caracas"),
    Q(CAP("du Venezuela"), "Caracas", "Bogota", "Maracaibo", "Panama"),
])
HP = "Dans lequel de ces pays l'espagnol est-il langue officielle ?"
lot("cul", "On parle espagnol en Espagne, dans presque toute l'Amérique latine (sauf au Brésil, où l'on parle portugais) et en Guinée équatoriale.", [
    Q(HP, "le Mexique", "le Brésil", "le Portugal", "la Belgique"),
    Q(HP, "le Pérou", "le Brésil", "l'Italie", "le Canada"),
    Q(HP, "l'Uruguay", "le Brésil", "Haïti", "la Jamaïque"),
    Q(HP, "la Guinée équatoriale", "le Sénégal", "l'Angola", "le Cameroun"),
    Q(HP, "l'Équateur", "le Guyana", "le Suriname", "le Brésil"),
    Q(HP, "le Costa Rica", "le Belize", "la Jamaïque", "Haïti"),
    Q(HP, "la Bolivie", "le Brésil", "le Portugal", "le Mozambique"),
    Q(HP, "le Paraguay", "le Brésil", "le Cap-Vert", "l'Angola"),
])
lot("cul", "Chaque région a ses fêtes : *Día de Muertos* au Mexique, *Fallas* à Valence, *Sanfermines* à Pampelune, *Feria de abril* à Séville.", [
    Q("Le *Día de Muertos*, où l'on honore les défunts avec des autels colorés, est surtout célébré :", "au Mexique", "en Espagne", "en Argentine", "au Chili"),
    Q("La *Tomatina*, une grande bataille de tomates, a lieu :", "en Espagne", "au Mexique", "en Italie", "au Pérou"),
    Q("En Espagne, les enfants reçoivent les cadeaux des *Reyes Magos* le :", "6 janvier", "25 décembre", "1er janvier", "6 décembre"),
    Q("Les *Sanfermines*, avec leurs courses de taureaux dans les rues, ont lieu à :", "Pampelune", "Madrid", "Séville", "Valence"),
    Q("Les *Fallas*, où l'on brûle d'immenses figures en carton, sont la fête de :", "Valence", "Barcelone", "Bilbao", "Grenade"),
    Q("En Espagne, le 31 décembre, au rythme des 12 coups de minuit, on mange :", "12 grains de raisin", "12 olives", "12 bonbons", "12 churros"),
    Q("L'*Inti Raymi*, la fête du Soleil héritée des Incas, est célébrée :", "au Pérou", "au Mexique", "en Espagne", "à Cuba"),
    Q("La *Feria de abril* est une grande fête de :", "Séville", "Madrid", "Saint-Sébastien", "Saragosse"),
])
lot("cul", "Spécialités : *paella* (riz, Espagne), *tacos* (Mexique), *gazpacho* (soupe froide), *tortilla española* (omelette aux pommes de terre), *ceviche* (Pérou).", [
    Q("La *paella* est un plat à base de :", "riz", "pâtes", "maïs", "pommes de terre"),
    Q("Les *tacos* sont une spécialité :", "du Mexique", "de l'Espagne", "de l'Argentine", "du Pérou"),
    Q("Les *churros* se mangent souvent trempés dans :", "du chocolat chaud", "de la mayonnaise", "du fromage fondu", "de la sauce tomate"),
    Q("Le *gazpacho* est :", "une soupe froide de légumes", "un dessert au chocolat", "une omelette", "un gâteau de riz"),
    Q("La *tortilla española* est :", "une omelette aux pommes de terre", "une galette de maïs", "un sandwich", "une soupe"),
    Q("Le *ceviche*, du poisson cru mariné dans du citron vert, est un plat typique :", "du Pérou", "de l'Espagne", "de l'Argentine", "de la Bolivie"),
    Q("L'*asado*, un grand barbecue de viande, est une tradition :", "de l'Argentine", "de l'Espagne", "de Cuba", "de l'Équateur"),
    Q("En Espagne, les *tapas* sont :", "de petites portions à partager", "des gâteaux secs", "des chapeaux", "des danses"),
])
lot("cul", "Artistes à connaître : Picasso (*Guernica*), Dalí (surréalisme), Frida Kahlo (Mexique), Cervantes (*Don Quijote*), Gaudí (Barcelone).", [
    Q("Qui a peint *Guernica* ?", "Pablo Picasso", "Salvador Dalí", "Diego Velázquez", "Francisco de Goya"),
    Q("Frida Kahlo est une peintre :", "mexicaine", "espagnole", "argentine", "cubaine"),
    Q("Qui a écrit *Don Quijote* ?", "Miguel de Cervantes", "Federico García Lorca", "Pablo Neruda", "Gabriel García Márquez"),
    Q("Le *flamenco* est une musique et une danse venue :", "d'Andalousie", "du Mexique", "d'Argentine", "de Cuba"),
    Q("Le *tango* est né :", "en Argentine et en Uruguay", "en Espagne", "au Mexique", "en Colombie"),
    Q("La *Sagrada Familia*, la basilique de Gaudí, se trouve à :", "Barcelone", "Madrid", "Séville", "Valence"),
    Q("Salvador Dalí est un peintre :", "surréaliste espagnol", "impressionniste français", "cubiste mexicain", "réaliste argentin"),
    Q("Le *Machu Picchu*, ancienne cité inca, se trouve :", "au Pérou", "au Mexique", "au Chili", "en Colombie"),
])
lot("cul", "Situe-toi sur une carte : l'Espagne est dans la péninsule Ibérique ; les Andes longent l'ouest de l'Amérique du Sud.", [
    Q("Quel fleuve traverse Séville ?", "le Guadalquivir", "l'Èbre", "le Tage", "l'Amazone"),
    Q("Les îles Canaries appartiennent :", "à l'Espagne", "au Portugal", "au Maroc", "au Mexique"),
    Q("La cordillère des Andes traverse notamment :", "le Chili et l'Argentine", "l'Espagne et le Portugal", "le Mexique et Cuba", "l'Uruguay et le Paraguay"),
    Q("Quel est le pays hispanophone le plus peuplé ?", "le Mexique", "l'Espagne", "l'Argentine", "la Colombie"),
    Q("Avec quels grands pays l'Espagne a-t-elle une frontière en Europe ?", "la France et le Portugal", "la France et l'Italie", "le Portugal et l'Italie", "la France et la Suisse"),
    Q("Les îles Baléares se trouvent dans :", "la mer Méditerranée", "l'océan Atlantique", "la mer du Nord", "l'océan Pacifique"),
    Q("Le canal de Panama relie :", "l'Atlantique et le Pacifique", "la Méditerranée et l'Atlantique", "le Pacifique et l'océan Indien", "la mer Rouge et la Méditerranée"),
    Q("Le désert d'Atacama, l'un des plus secs du monde, est :", "au Chili", "au Mexique", "en Espagne", "à Cuba"),
])
HA = lambda p: f"Comment appelle-t-on les habitants {p} en espagnol ?"
lot("cul", "Les noms d'habitants se terminent souvent par *-ano* ou *-ino* : *mexicano, peruano, argentino*. Ils ne prennent pas de majuscule.", [
    Q(HA("du Pérou"), "*los peruanos*", "*los peruvianos*", "*los perusinos*", "*los perúes*"),
    Q(HA("du Chili"), "*los chilenos*", "*los chilianos*", "*los chilis*", "*los chilinos*"),
    Q(HA("de la Colombie"), "*los colombianos*", "*los colombinos*", "*los colombos*", "*los colombienses*"),
    Q(HA("du Venezuela"), "*los venezolanos*", "*los venezuelanos*", "*los venecianos*", "*los venezuelos*"),
    Q(HA("de Cuba"), "*los cubanos*", "*los cubos*", "*los cubenses*", "*los cubitos*"),
    Q(HA("de l'Argentine"), "*los argentinos*", "*los argentenses*", "*los argentanos*", "*los argentes*"),
    Q(HA("de l'Équateur"), "*los ecuatorianos*", "*los ecuadorianos*", "*los ecuatores*", "*los ecuadoreños*"),
    Q(HA("du Mexique"), "*los mexicanos*", "*los mexiqueños*", "*los méxicos*", "*los mexicinos*"),
])
lot("cul", "Drapeau espagnol : rouge et jaune ; mexicain : vert, blanc, rouge. L'Espagne utilise l'euro ; le Mexique, le peso. L'espagnol s'appelle aussi le castillan.", [
    Q("Quelles sont les couleurs du drapeau espagnol ?", "rouge et jaune", "rouge et blanc", "bleu et blanc", "vert et rouge"),
    Q("Quelles sont les couleurs du drapeau mexicain ?", "vert, blanc et rouge", "bleu, blanc et rouge", "jaune, bleu et rouge", "rouge et jaune"),
    Q("Quelles sont les couleurs du drapeau argentin ?", "bleu ciel et blanc", "rouge et blanc", "vert et jaune", "bleu, blanc et rouge"),
    Q("Quelle est la monnaie de l'Espagne ?", "l'euro", "la peseta", "le peso", "le dollar"),
    Q("Quelle est la monnaie du Mexique ?", "le peso", "l'euro", "le dollar", "la peseta"),
    Q("Quel roi a succédé à Juan Carlos Ier en Espagne en 2014 ?", "Felipe VI", "Philippe II", "Alphonse XIII", "Charles Quint"),
    Q("Quel autre nom donne-t-on à la langue espagnole ?", "le castillan", "le catalan", "le galicien", "le basque"),
    Q("Quelles autres langues parle-t-on dans certaines régions d'Espagne ?", "le catalan, le basque et le galicien", "le portugais et l'italien", "le quechua et le guarani", "le breton et le corse"),
])


# ============================================================ BUILD
THEMES = {"sal": ("Saluer et se présenter", "C0392B"), "num": ("Nombres, dates et heure", "1F6FA8"),
          "fam": ("Famille, corps et portrait", "6A4C93"), "vid": ("École et vie quotidienne", "2E7D6B"),
          "gra": ("Grammaire", "C77F0A"), "cul": ("Le monde hispanique", "8A5A2B")}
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
open(f"{OUT}/espagnol5.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n if n <= HALF else str((n - 1) % HALF + 1) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), 'espagnol', "questions ; fallback:", FALLBACK)
