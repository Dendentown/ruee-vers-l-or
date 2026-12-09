# Compléments 6ème (programme du cycle 3, 2025) : un type de questions par point du programme non couvert.
import random, math
from fractions import Fraction as Fr
THEMES = {"num": ("Nombres, calcul et résolution de problèmes", "C0392B"), "gra": ("Grandeurs et mesures", "8A5A2B"),
          "geo": ("Espace et géométrie", "1F6FA8"), "ogd": ("Données et probabilités", "2E7D6B"),
          "pro": ("La proportionnalité", "C77F0A"), "inf": ("Initiation à la pensée informatique", "6A4C93")}
import re as _re
def _deg(x):
    return _re.sub(r"\$[^$]*\$", lambda m: m.group(0).replace("°", "^{\\circ}"), x)
def Q(ph, a, b, c, d):
    return tuple(_deg(x) for x in (ph, a, b, c, d))
def f(x):
    """nombre -> écriture française pour LaTeX (virgule)"""
    if isinstance(x, Fr):
        x = float(x)
    if abs(x - round(x)) < 1e-9:
        s = str(int(round(x)))
    else:
        s = ("%.4f" % x).rstrip("0").rstrip(".")
    neg = s.startswith("-"); s = s.lstrip("-")
    ip, _, dp = s.partition(".")
    if len(ip) >= 4:
        g = []
        while len(ip) > 3:
            g.insert(0, ip[-3:]); ip = ip[:-3]
        ip = "\\,".join([ip] + g)
    s = ip + ("{,}" + dp if dp else "")
    return ("-" if neg else "") + s
M = lambda s: f"${s}$"
F = lambda x: M(f(x))
def fr(a, b):
    return M(r"\dfrac{%s}{%s}" % (a, b))
def gen(theme, hint, make, seed, n=8, tries=400):
    """make(rng) -> (énoncé, bonne, [candidats faux…]) ; construit 8 questions distinctes à 4 réponses distinctes"""
    rng = random.Random(seed); out = []; seen = set()
    for _ in range(tries):
        if len(out) == n:
            break
        st, ans, cands = make(rng)
        if (st, ans) in seen or st + ans in seen:
            continue
        opts = [ans]
        for c in cands:
            if c not in opts:
                opts.append(c)
            if len(opts) == 4:
                break
        if len(opts) < 4:
            continue
        seen.add((st, ans)); out.append(Q(st, *opts))
    assert len(out) == n, (hint, len(out))
    lot(theme, hint, out)
def fixed(theme, hint, items):
    lot(theme, hint, [Q(*it) for it in items])

# ============================================================ NOMBRES, CALCUL ET RÉSOLUTION DE PROBLÈMES
fixed("num", "1 = 10 dixièmes = 100 centièmes = 1 000 millièmes ; 1/10 = 0,1 ; 1/100 = 0,01 ; 1/1 000 = 0,001.", [
    ("Combien de centièmes y a-t-il dans un dixième ?", "$10$", "$100$", "$1\\,000$", "$1$"),
    ("Combien de millièmes y a-t-il dans une unité ?", "$1\\,000$", "$100$", "$10$", "$10\\,000$"),
    ("Quelle est l'écriture décimale de $\\dfrac{1}{100}$ ?", "$0{,}01$", "$0{,}1$", "$0{,}001$", "$1{,}00$"),
    ("Quelle est l'écriture décimale de $\\dfrac{1}{1\\,000}$ ?", "$0{,}001$", "$0{,}01$", "$0{,}0001$", "$1\\,000$"),
    ("$\\dfrac{37}{100}$ s'écrit :", "$0{,}37$", "$3{,}7$", "$0{,}037$", "$37{,}100$"),
    ("$4 + \\dfrac{5}{10} + \\dfrac{3}{100}$ s'écrit :", "$4{,}53$", "$4{,}503$", "$45{,}3$", "$4{,}35$"),
    ("$2{,}07$ s'écrit aussi :", "$2 + \\dfrac{7}{100}$", "$2 + \\dfrac{7}{10}$", "$\\dfrac{27}{100}$", "$2 + \\dfrac{70}{10}$"),
    ("$\\dfrac{125}{1\\,000}$ s'écrit :", "$0{,}125$", "$1{,}25$", "$12{,}5$", "$0{,}0125$"),
])
fixed("num", "Un même nombre s'écrit de plusieurs façons : 1,5 = 3/2 = 1 + 1/2 (nombre mixte) ; un pourcentage est une fraction de dénominateur 100 : 30 % = 30/100.", [
    ("$30\\,\\%$ signifie :", "$\\dfrac{30}{100}$", "$\\dfrac{100}{30}$", "$\\dfrac{3}{100}$", "$30 \\times 100$"),
    ("$1{,}5$ s'écrit aussi :", "$1 + \\dfrac{1}{2}$", "$\\dfrac{1}{5}$", "$\\dfrac{15}{100}$", "$1 + \\dfrac{1}{5}$"),
    ("$\\dfrac{7}{2}$ s'écrit aussi :", "$3 + \\dfrac{1}{2}$", "$7{,}2$", "$2{,}7$", "$3 + \\dfrac{2}{7}$"),
    ("$0{,}25$ s'écrit aussi :", "$25\\,\\%$", "$2{,}5\\,\\%$", "$0{,}25\\,\\%$", "$250\\,\\%$"),
    ("Lequel de ces nombres est un nombre décimal ?", "$\\dfrac{3}{4}$", "$\\dfrac{1}{3}$", "$\\dfrac{2}{7}$", "$\\dfrac{5}{6}$"),
    ("Lequel de ces nombres n'est pas un nombre décimal ?", "$\\dfrac{1}{3}$", "$\\dfrac{1}{2}$", "$\\dfrac{3}{10}$", "$\\dfrac{7}{4}$"),
    ("$100\\,\\%$ d'une quantité, c'est :", "toute la quantité", "la moitié", "rien", "le double"),
    ("$2 + \\dfrac{3}{4}$ est égal à :", "$2{,}75$", "$2{,}34$", "$2{,}43$", "$5{,}4$"),
])
def m_demidroite(r):
    step = r.choice([Fr(1, 10), Fr(1, 100), Fr(1, 2), Fr(1, 4)]); start = r.randrange(0, 20) + (step * r.randrange(0, 4) if step < 1 else 0); k = r.randrange(2, 9)
    x = start + step * k
    return (f"Sur une demi-droite graduée, l'origine des graduations visibles est ${f(start)}$ et chaque graduation vaut ${f(step)}$. Quelle est l'abscisse du point situé {k} graduations plus loin ?", F(x), [F(start + k), F(start + step * (k + 1)), F(start + step * k * 10)])
gen("num", "Trouve la valeur d'une graduation (écart entre deux nombres ÷ nombre de graduations), puis compte les graduations à partir d'un nombre connu.", m_demidroite, 601)
def m_ordre(r):
    base = r.randrange(1, 20); xs = sorted({Fr(base * 100 + r.randrange(0, 99), 100) for _ in range(4)} | {Fr(base * 10 + r.randrange(0, 9), 10)})
    xs = list(xs)[:4]
    if len(xs) < 4: xs = [Fr(base) + Fr(i, 10) for i in range(4)]
    good = " < ".join(f(x) for x in sorted(xs)); bad1 = " < ".join(f(x) for x in sorted(xs, reverse=True))
    bad2 = " < ".join(f(x) for x in sorted(xs, key=lambda y: (len(f(y)), y))); bad3 = " < ".join(f(x) for x in [sorted(xs)[1], sorted(xs)[0]] + sorted(xs)[2:])
    return ("Quel est le bon rangement dans l'ordre croissant ?", M(good), [M(bad1), M(bad2), M(bad3)])
gen("num", "Pour ranger des décimaux, compare les parties entières, puis les dixièmes, puis les centièmes (2,5 > 2,45 car 5 dixièmes > 4 dixièmes).", m_ordre, 602)
def m_mul01(r):
    x = Fr(r.randrange(11, 9999), r.choice([1, 10, 100])); k = r.choice([Fr(1, 10), Fr(1, 100), Fr(1, 1000)])
    return (f"Calcule ${f(x)} \\times {f(k)}$.", F(x * k), [F(x / k), F(x * k * 10), F(x * k / 10)])
gen("num", "Multiplier par 0,1 revient à diviser par 10 ; par 0,01, à diviser par 100 ; par 0,001, à diviser par 1 000.", m_mul01, 603)
def m_odg(r):
    a = Fr(r.randrange(11, 99), 10); b = r.randrange(11, 99)
    p = a * b
    return (f"Quel est l'ordre de grandeur de ${f(a)} \\times {b}$ ?", F(round(float(a)) * round(b, -1)), [F(round(float(a)) * round(b, -1) * 10), F(round(float(a)) * round(b, -1) // 10) if round(float(a)) * round(b, -1) >= 10 else F(1), F(round(float(a)) + round(b, -1))])
gen("num", "Ordre de grandeur : arrondis chaque nombre (à l'unité, à la dizaine) puis calcule mentalement ; cela permet de vérifier un résultat.", m_odg, 604)
def m_pbmul(r):
    p = Fr(r.randrange(15, 99), 10); m = Fr(r.randrange(11, 49), 10); k = r.randrange(2)
    if k == 0: return (f"Le kilogramme de pommes coûte {f(p).replace('{,}', ',')} €. Combien paie-t-on pour {f(m).replace('{,}', ',')} kg ?", M(f"{f(round(p * m, 2))}\\text{{ €}}"), [M(f"{f(p + m)}\\text{{ €}}"), M(f"{f(round(p * m * 10, 2))}\\text{{ €}}"), M(f"{f(round(p / m, 2))}\\text{{ €}}")])
    q = r.randrange(2, 9); tot = p * q
    return (f"{q} cahiers identiques coûtent {f(tot).replace('{,}', ',')} €. Combien coûte un cahier ?", M(f"{f(p)}\\text{{ €}}"), [M(f"{f(tot * q)}\\text{{ €}}"), M(f"{f(tot - q)}\\text{{ €}}"), M(f"{f(p * 10)}\\text{{ €}}")])
gen("num", "Prix total = prix unitaire × quantité ; prix d'un objet = prix total ÷ nombre d'objets.", m_pbmul, 605)
def m_pbeucl(r):
    b = r.randrange(4, 13); n = b * r.randrange(3, 20) + r.randrange(1, b)
    k = r.randrange(2); q, rr = divmod(n, b)
    if k == 0: return (f"On range {n} œufs dans des boîtes de {b}. Combien de boîtes sont pleines ?", F(q), [F(q + 1), F(rr), F(n - b)])
    return (f"On range {n} œufs dans des boîtes de {b}. Combien d'œufs restent hors des boîtes pleines ?", F(rr), [F(q), F(b - rr) if b - rr != rr else F(rr + 1), F(0) if rr else F(1)])
gen("num", "Division euclidienne : le quotient donne le nombre de groupes complets, le reste ce qui ne suffit pas pour un groupe de plus.", m_pbeucl, 606)
fixed("num", "À connaître : 1/4 + 1/4 = 1/2 ; 1/2 + 1/4 = 3/4 ; 3/4 + 1/4 = 1 ; 1/2 = 0,5 ; 3/2 = 1,5 ; 4/2 = 2 ; 5/2 = 2,5.", [
    ("Complète : $\\dfrac{1}{4} + \\ldots = \\dfrac{1}{2}$", "$\\dfrac{1}{4}$", "$\\dfrac{1}{2}$", "$\\dfrac{3}{4}$", "$\\dfrac{2}{4}$ de plus que 1"),
    ("Complète : $\\dfrac{3}{4} + \\ldots = 1$", "$\\dfrac{1}{4}$", "$\\dfrac{3}{4}$", "$\\dfrac{1}{2}$", "$1$"),
    ("Complète : $\\dfrac{1}{2} + \\ldots = \\dfrac{3}{4}$", "$\\dfrac{1}{4}$", "$\\dfrac{1}{2}$", "$\\dfrac{2}{4}$", "$\\dfrac{3}{4}$"),
    ("$\\dfrac{3}{2}$ est égal à :", "$1{,}5$", "$3{,}2$", "$0{,}32$", "$2{,}3$"),
    ("$\\dfrac{5}{2}$ est égal à :", "$2{,}5$", "$5{,}2$", "$0{,}52$", "$3$"),
    ("$\\dfrac{4}{2}$ est égal à :", "$2$", "$4{,}2$", "$0{,}5$", "$8$"),
    ("Combien de quarts y a-t-il dans une unité ?", "$4$", "$2$", "$1$", "$8$"),
    ("$\\dfrac{1}{4}$ est égal à :", "$0{,}25$", "$0{,}4$", "$1{,}4$", "$0{,}14$"),
])
def m_fracdroite(r):
    d = r.choice([2, 3, 4, 5, 6, 8, 10]); n = r.randrange(1, 3 * d)
    if math.gcd(n, d) != 1 and r.random() < 0.6: n = n + 1 if math.gcd(n + 1, d) == 1 else n
    return (f"L'unité est partagée en {d} parts égales sur une demi-droite graduée d'origine 0. Le point A est à {n} graduations de 0. Son abscisse est :", fr(n, d), [fr(d, n), fr(n, d + 1), fr(n + 1, d)])
gen("num", "Si l'unité est partagée en d parts égales, chaque graduation vaut 1/d ; le point à n graduations de 0 a pour abscisse n/d.", m_fracdroite, 607)
fixed("num", "Une fraction peut être un entier (6/3 = 2), un décimal non entier (3/4 = 0,75) ou un nombre non décimal (1/3 = 0,333…).", [
    ("$\\dfrac{12}{4}$ est :", "un nombre entier", "un nombre décimal non entier", "un nombre non décimal", "plus petit que 1"),
    ("$\\dfrac{3}{5}$ est :", "un nombre décimal non entier", "un nombre entier", "un nombre non décimal", "plus grand que 1"),
    ("$\\dfrac{2}{3}$ est :", "un nombre non décimal", "un nombre entier", "un nombre décimal", "égal à 0,66"),
    ("Le quotient $1 \\div 3$ s'écrit :", "$0{,}333\\ldots$ sans fin", "$0{,}3$ exactement", "$0{,}33$ exactement", "$3$"),
    ("$\\dfrac{20}{5}$ est égal à :", "$4$", "$0{,}25$", "$15$", "$2{,}5$"),
    ("$\\dfrac{7}{10}$ est :", "un nombre décimal", "un nombre entier", "un nombre non décimal", "plus grand que 1"),
    ("Laquelle de ces fractions est égale à un nombre entier ?", "$\\dfrac{15}{5}$", "$\\dfrac{15}{4}$", "$\\dfrac{5}{15}$", "$\\dfrac{15}{2}$"),
    ("L'arrondi au centième de $\\dfrac{1}{3}$ est :", "$0{,}33$", "$0{,}3$", "$0{,}34$", "$3{,}33$"),
])
def m_cmpfrac(r):
    d1, d2 = r.choice([(2, 4), (3, 6), (4, 8), (5, 10), (2, 6), (3, 9), (4, 12)])
    a = r.randrange(1, 2 * d1); b = r.randrange(1, 2 * d2)
    x, y = Fr(a, d1), Fr(b, d2)
    if x == y: b += 1; y = Fr(b, d2)
    big = fr(a, d1) if x > y else fr(b, d2); small = fr(b, d2) if x > y else fr(a, d1)
    return (f"Quelle est la plus grande fraction entre {fr(a, d1)} et {fr(b, d2)} ?", big, [small, "elles sont égales", "on ne peut pas comparer"])
gen("num", "Pour comparer deux fractions, écris-les avec le même dénominateur, puis compare les numérateurs.", m_cmpfrac, 608)
def m_ordmixte(r):
    e = r.randrange(1, 5); d = r.choice([2, 3, 4, 5]); n = r.randrange(1, d)
    N = e * d + n
    return (f"Entre quels entiers consécutifs se trouve {fr(N, d)} ?", M(f"{e} \\text{{ et }} {e + 1}"), [M(f"{e + 1} \\text{{ et }} {e + 2}"), M(f"{N} \\text{{ et }} {N + 1}"), M(f"{e - 1} \\text{{ et }} {e}") if e > 0 else M("0 \\text{ et } 1")])
gen("num", "Pour encadrer une fraction entre deux entiers, cherche combien de fois le dénominateur tient dans le numérateur : 17/5 = 3 + 2/5, donc 3 < 17/5 < 4.", m_ordmixte, 609)
def m_fracxent(r):
    a, b = r.randrange(1, 9), r.randrange(2, 10); k = r.randrange(2, 10)
    return (f"Calcule ${k} \\times \\dfrac{{{a}}}{{{b}}}$.", fr(k * a, b), [fr(k * a, k * b), fr(a, k * b), fr(k + a, b)])
gen("num", "Pour multiplier une fraction par un entier, on multiplie le numérateur par l'entier et on garde le dénominateur.", m_fracxent, 610)
def m_pbfrac(r):
    tot = r.choice([12, 18, 24, 30, 36, 40, 60]); d = r.choice([x for x in (2, 3, 4, 5, 6) if tot % x == 0]); n = r.randrange(1, d)
    return (f"Une classe de {tot} élèves : les {fr(n, d)} sont demi-pensionnaires. Combien d'élèves ne le sont pas ?", F(tot - tot * n // d), [F(tot * n // d), F(tot - n), F(tot // d)])
gen("num", "Calcule d'abord la fraction de la quantité (÷ dénominateur, × numérateur), puis fais la différence avec le total si on demande « les autres ».", m_pbfrac, 611)
def m_proppc(r):
    t = r.choice([20, 25, 50, 200, 4, 10]); p = r.randrange(1, t)
    pc = Fr(p * 100, t)
    if pc.denominator != 1: p = t // 2; pc = Fr(p * 100, t)
    return (f"{p} élèves sur {t} pratiquent un sport. Quel pourcentage cela représente-t-il ?", M(f"{f(pc)}\\,\\%"), [M(f"{p}\\,\\%"), M(f"{t - p}\\,\\%"), M(f"{f(pc / 10) if pc >= 10 else f(pc * 10)}\\,\\%")])
gen("num", "Pour exprimer une proportion en pourcentage, écris-la avec le dénominateur 100 : 12 sur 50 = 24 sur 100 = 24 %.", m_proppc, 612)
def m_motif6(r):
    a = r.randrange(2, 6); b = r.randrange(0, 5); n = r.randrange(5, 12)
    seq = ", ".join(str(a * i + b) for i in range(1, 5))
    return (f"Un motif de bâtonnets grandit : {seq} bâtonnets aux étapes 1 à 4. Combien en faut-il à l'étape {n} ?", F(a * n + b), [F(a * n), F(a * (n + 1) + b), F(n + a + b)])
gen("num", "Observe ce qu'on ajoute d'une étape à la suivante, puis prolonge la régularité jusqu'à l'étape demandée.", m_motif6, 613)
def m_barres(r):
    a = r.randrange(5, 40); d = r.randrange(2, 20); k = r.randrange(2)
    if k == 0: return (f"Ensemble, Léa et Tom ont {2 * a + d} billes ; Tom en a {d} de plus que Léa. Combien Léa en a-t-elle ?", F(a), [F(a + d), F((2 * a + d) // 2), F(2 * a)])
    m = r.randrange(2, 5); return (f"Tom a {m} fois plus de cartes que Léa ; ensemble ils en ont {a * (m + 1)}. Combien Léa en a-t-elle ?", F(a), [F(a * m), F(a * (m + 1) // m), F(a * (m + 1) // 2) if a * (m + 1) % 2 == 0 else F(a + m)])
gen("num", "Représente les quantités par des barres : « d de plus » ajoute un morceau ; « m fois plus » met m barres identiques ; partage ensuite le total.", m_barres, 614)

# ============================================================ GRANDEURS ET MESURES
fixed("gra", "Préfixes : kilo = 1 000, hecto = 100, déca = 10, déci = 1/10, centi = 1/100, milli = 1/1 000.", [
    ("Que signifie le préfixe « kilo » ?", "$1\\,000$", "$100$", "$\\dfrac{1}{1\\,000}$", "$10$"),
    ("Que signifie le préfixe « milli » ?", "$\\dfrac{1}{1\\,000}$", "$1\\,000$", "$\\dfrac{1}{100}$", "$1\\,000\\,000$"),
    ("Que signifie le préfixe « centi » ?", "$\\dfrac{1}{100}$", "$100$", "$\\dfrac{1}{10}$", "$\\dfrac{1}{1\\,000}$"),
    ("Combien de centimètres dans un décimètre ?", "$10$", "$100$", "$1$", "$1\\,000$"),
    ("Combien de millimètres dans un mètre ?", "$1\\,000$", "$100$", "$10$", "$10\\,000$"),
    ("Combien de mètres dans un hectomètre ?", "$100$", "$10$", "$1\\,000$", "$10\\,000$"),
    ("$3{,}5\\text{ km}$ =", "$3\\,500\\text{ m}$", "$350\\text{ m}$", "$35\\text{ m}$", "$35\\,000\\text{ m}$"),
    ("$250\\text{ cm}$ =", "$2{,}5\\text{ m}$", "$25\\text{ m}$", "$0{,}25\\text{ m}$", "$2\\,500\\text{ m}$"),
])
def m_perim(r):
    k = r.randrange(3); c = r.randrange(2, 30)
    if k == 0: return (f"Quel est le périmètre d'un carré de côté {c} cm ?", M(f"{4 * c}\\text{{ cm}}"), [M(f"{c * c}\\text{{ cm}}"), M(f"{2 * c}\\text{{ cm}}"), M(f"{c + 4}\\text{{ cm}}")])
    if k == 1: p = 4 * c; return (f"Un carré a un périmètre de {p} cm. Son côté mesure :", M(f"{c}\\text{{ cm}}"), [M(f"{p // 2}\\text{{ cm}}"), M(f"{p - 4}\\text{{ cm}}"), M(f"{p * 4}\\text{{ cm}}")])
    L, l = c + r.randrange(1, 10), c; return (f"Deux rectangles identiques de {L} cm × {l} cm sont placés bout à bout par leur côté de {l} cm. Le périmètre du grand rectangle obtenu est :", M(f"{2 * (2 * L + l)}\\text{{ cm}}"), [M(f"{4 * (L + l)}\\text{{ cm}}"), M(f"{2 * (L + l)}\\text{{ cm}}"), M(f"{2 * L + l}\\text{{ cm}}")])
gen("gra", "Périmètre = longueur du tour de la figure. Carré : 4 × côté. Pour une figure composée, ajoute seulement les longueurs du contour.", m_perim, 620)
fixed("gra", "1 cm² est l'aire d'un carré de 1 cm de côté. 1 m² = 100 dm² ; 1 dm² = 100 cm² ; 1 cm² = 1/100 dm².", [
    ("1 cm² est l'aire :", "d'un carré de 1 cm de côté", "d'un rectangle de 1 cm sur 2 cm", "d'un cercle de 1 cm de rayon", "d'un cube de 1 cm"),
    ("$1\\text{ m}^2$ =", "$100\\text{ dm}^2$", "$10\\text{ dm}^2$", "$1\\,000\\text{ dm}^2$", "$1\\text{ dm}^2$"),
    ("$1\\text{ dm}^2$ =", "$100\\text{ cm}^2$", "$10\\text{ cm}^2$", "$1\\,000\\text{ cm}^2$", "$0{,}1\\text{ cm}^2$"),
    ("$1\\text{ cm}^2$ =", "$\\dfrac{1}{100}\\text{ dm}^2$", "$\\dfrac{1}{10}\\text{ dm}^2$", "$100\\text{ dm}^2$", "$10\\text{ dm}^2$"),
    ("$5\\text{ m}^2$ =", "$500\\text{ dm}^2$", "$50\\text{ dm}^2$", "$5\\,000\\text{ dm}^2$", "$0{,}05\\text{ dm}^2$"),
    ("$300\\text{ cm}^2$ =", "$3\\text{ dm}^2$", "$30\\text{ dm}^2$", "$0{,}3\\text{ dm}^2$", "$3\\,000\\text{ dm}^2$"),
    ("Sur un quadrillage de carreaux de 1 cm², une figure couvre 12 carreaux. Son aire est :", "$12\\text{ cm}^2$", "$12\\text{ cm}$", "$24\\text{ cm}^2$", "$6\\text{ cm}^2$"),
    ("Une figure couvre 8 carreaux entiers et 4 demi-carreaux de 1 cm². Son aire est :", "$10\\text{ cm}^2$", "$12\\text{ cm}^2$", "$8\\text{ cm}^2$", "$14\\text{ cm}^2$"),
])
def m_airecarre(r):
    c = r.randrange(2, 15); k = r.randrange(2)
    if k == 0: return (f"Quelle est l'aire d'un carré de côté {c} cm ?", M(f"{c * c}\\text{{ cm}}^2"), [M(f"{4 * c}\\text{{ cm}}^2"), M(f"{2 * c}\\text{{ cm}}^2"), M(f"{c * c * 2}\\text{{ cm}}^2")])
    return (f"Un carré a une aire de {c * c} cm². Son côté mesure :", M(f"{c}\\text{{ cm}}"), [M(f"{c * c // 4 if c * c % 4 == 0 else c * c // 2}\\text{{ cm}}"), M(f"{c * 2}\\text{{ cm}}"), M(f"{c + 1}\\text{{ cm}}")])
gen("gra", "Aire d'un carré = côté × côté ; aire d'un rectangle = longueur × largeur.", m_airecarre, 621)
fixed("gra", "Deux figures peuvent avoir la même aire sans avoir la même forme ; on peut comparer des aires par découpage et recollement, sans mesurer.", [
    ("Si on découpe un carré et qu'on recolle les morceaux autrement, l'aire :", "ne change pas", "double", "diminue", "devient nulle"),
    ("Un rectangle de 4 cm × 9 cm et un carré de 6 cm de côté ont :", "la même aire", "le même périmètre", "des aires différentes", "la même forme"),
    ("Deux figures de même aire ont-elles toujours le même périmètre ?", "non", "oui", "seulement les carrés", "seulement les triangles"),
    ("Un rectangle de 2 cm × 8 cm et un rectangle de 4 cm × 4 cm ont :", "la même aire mais des périmètres différents", "le même périmètre", "des aires différentes", "la même forme"),
    ("Un triangle obtenu en coupant un rectangle par sa diagonale a une aire :", "égale à la moitié de celle du rectangle", "égale à celle du rectangle", "égale au double", "égale au quart"),
    ("Quelle figure a la plus grande aire ?", "un carré de 5 cm de côté", "un rectangle de 2 cm × 10 cm", "un rectangle de 3 cm × 7 cm", "un carré de 4 cm de côté"),
    ("Pour comparer les aires de deux figures sur quadrillage, on peut :", "compter les carreaux de chacune", "comparer leurs périmètres", "mesurer leurs diagonales", "compter leurs sommets"),
    ("Quelle figure a la plus petite aire ?", "un rectangle de 1 cm × 9 cm", "un carré de 3 cm de côté", "un rectangle de 2 cm × 5 cm", "un carré de 4 cm de côté"),
])
fixed("gra", "1 cm³ est le volume d'un cube de 1 cm d'arête ; le volume d'un solide formé de petits cubes s'obtient en comptant les cubes.", [
    ("1 cm³ est le volume :", "d'un cube de 1 cm d'arête", "d'un carré de 1 cm de côté", "d'un cube de 10 cm d'arête", "d'un litre"),
    ("Un pavé formé de 3 couches de 4 cubes de 1 cm³ a un volume de :", "$12\\text{ cm}^3$", "$7\\text{ cm}^3$", "$34\\text{ cm}^3$", "$4\\text{ cm}^3$"),
    ("Une boîte de 5 cm × 2 cm × 3 cm peut contenir combien de cubes de 1 cm³ ?", "$30$", "$10$", "$15$", "$60$"),
    ("Quel solide a le plus grand volume ?", "un cube de 3 cm d'arête", "un pavé de 1 cm × 2 cm × 10 cm", "un cube de 2 cm d'arête", "un pavé de 2 cm × 2 cm × 5 cm"),
    ("Un cube de 2 cm d'arête est formé de combien de cubes de 1 cm³ ?", "$8$", "$4$", "$6$", "$2$"),
    ("Le volume s'exprime en :", "$\\text{cm}^3$", "$\\text{cm}^2$", "$\\text{cm}$", "le degré"),
    ("Deux solides formés du même nombre de cubes identiques ont :", "le même volume", "la même forme", "le même nombre de faces", "la même hauteur"),
    ("Un aquarium de 50 cm × 20 cm × 30 cm a un volume de :", "$30\\,000\\text{ cm}^3$", "$100\\text{ cm}^3$", "$3\\,000\\text{ cm}^3$", "$300\\text{ cm}^3$"),
])
def m_heure(r):
    h = r.randrange(1, 13); mi = r.choice([0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55]); k = r.randrange(2)
    if k == 0: return (f"La petite aiguille est un peu après le {h} et la grande aiguille est sur le {mi // 5 if mi else 12}. Il est (le matin) :", M(f"{h}\\text{{ h }} {mi:02d}"), [M(f"{mi // 5 if mi else 12}\\text{{ h }} {h * 5 % 60:02d}"), M(f"{h}\\text{{ h }} {(mi // 5 if mi else 12):02d}"), M(f"{h + 1}\\text{{ h }} {mi:02d}")])
    hh = h + 12; return (f"Un affichage numérique indique {hh}:{mi:02d}. Sur un cadran à aiguilles, cela correspond à :", M(f"{h}\\text{{ h }} {mi:02d}\\text{{ de l'après-midi}}"), [M(f"{hh - 10}\\text{{ h }} {mi:02d}"), M(f"{h}\\text{{ h }} {mi:02d}\\text{{ du matin}}"), M(f"{h + 2}\\text{{ h }} {mi:02d}")])
gen("gra", "Sur un cadran, la petite aiguille indique les heures, la grande les minutes (chaque chiffre vaut 5 minutes). Après midi, on ajoute 12 heures : 15 h = 3 h de l'après-midi.", m_heure, 622)
fixed("gra", "1 jour = 24 h ; 1 h = 60 min ; 1 min = 60 s ; 1 an = 365 jours (366 les années bissextiles) ; 1 siècle = 100 ans ; 1 millénaire = 1 000 ans.", [
    ("Combien d'heures dans une journée ?", "$24$", "$12$", "$60$", "$100$"),
    ("Combien de secondes dans une minute ?", "$60$", "$100$", "$24$", "$3\\,600$"),
    ("Combien de secondes dans une heure ?", "$3\\,600$", "$60$", "$600$", "$360$"),
    ("Combien de jours dans une année non bissextile ?", "$365$", "$366$", "$360$", "$52$"),
    ("Combien d'années dans un siècle ?", "$100$", "$1\\,000$", "$10$", "$50$"),
    ("Combien d'années dans un millénaire ?", "$1\\,000$", "$100$", "$10\\,000$", "$365$"),
    ("Trois quarts d'heure, c'est :", "$45$ min", "$34$ min", "$75$ min", "$30$ min"),
    ("Une demi-heure, c'est :", "$30$ min", "$50$ min", "$15$ min", "$20$ min"),
])
def m_convdur(r):
    k = r.randrange(3)
    if k == 0: m = r.randrange(61, 300); return (f"Convertis {m} min en heures et minutes.", M(f"{m // 60}\\text{{ h }} {m % 60}\\text{{ min}}"), [M(f"{m // 100}\\text{{ h }} {m % 100}\\text{{ min}}"), M(f"{m // 60 + 1}\\text{{ h }} {m % 60}\\text{{ min}}"), M(f"{f(Fr(m, 60))}\\text{{ h}}") if Fr(m, 60).denominator in (1, 2, 4, 5, 10) else M(f"{m // 60}\\text{{ h }} {(m % 60 + 10) % 60}\\text{{ min}}")])
    if k == 1: s = r.randrange(61, 600); return (f"Convertis {s} s en minutes et secondes.", M(f"{s // 60}\\text{{ min }} {s % 60}\\text{{ s}}"), [M(f"{s // 100}\\text{{ min }} {s % 100}\\text{{ s}}"), M(f"{s // 60 + 1}\\text{{ min }} {s % 60}\\text{{ s}}"), M(f"{s // 60}\\text{{ min }} {(s % 60 + 20) % 60}\\text{{ s}}")])
    j = r.randrange(2, 8); return (f"Combien d'heures dans {j} jours ?", M(f"{24 * j}\\text{{ h}}"), [M(f"{12 * j}\\text{{ h}}"), M(f"{60 * j}\\text{{ h}}"), M(f"{24 + j}\\text{{ h}}")])
gen("gra", "Pour convertir des minutes en heures, cherche combien de fois 60 tient dans le nombre : le quotient donne les heures, le reste les minutes.", m_convdur, 623)

# ============================================================ ESPACE ET GÉOMÉTRIE
fixed("geo", "La distance entre deux points A et B est la longueur du segment [AB]. Le milieu de [AB] est le point du segment situé à la même distance de A et de B.", [
    ("Le milieu M du segment [AB] vérifie :", "$M \\in [AB]$ et $MA = MB$", "$MA = 2MB$", "$M$ est sur la droite $(AB)$ hors du segment", "$MA = AB$"),
    ("Si AB = 9 cm et M est le milieu de [AB], alors AM =", "$4{,}5$ cm", "$9$ cm", "$18$ cm", "$3$ cm"),
    ("Si M est le milieu de [AB] et AM = 3,2 cm, alors AB =", "$6{,}4$ cm", "$3{,}2$ cm", "$1{,}6$ cm", "$9{,}6$ cm"),
    ("La distance entre deux points est :", "la longueur du segment qui les joint", "la longueur d'un chemin quelconque", "toujours égale à 1", "une droite"),
    ("Un point C tel que CA = CB est-il forcément le milieu de [AB] ?", "non, il faut aussi qu'il soit sur [AB]", "oui, toujours", "oui, s'il est à gauche", "non, jamais"),
    ("Le symbole $[AB]$ désigne :", "le segment d'extrémités A et B", "la droite passant par A et B", "la demi-droite d'origine A", "la longueur AB"),
    ("Le symbole $(AB)$ désigne :", "la droite passant par A et B", "le segment [AB]", "la longueur AB", "le milieu de [AB]"),
    ("Le symbole $AB$ (sans crochets) désigne :", "la longueur du segment [AB]", "la droite (AB)", "le segment lui-même", "le milieu de [AB]"),
])
fixed("geo", "Le cercle de centre O et de rayon r est formé de tous les points situés à r de O ; le disque est formé des points situés à r ou moins de O. Une corde joint deux points du cercle.", [
    ("Le cercle de centre O et de rayon 3 cm est formé des points :", "situés à 3 cm de O exactement", "situés à moins de 3 cm de O", "situés à 6 cm de O", "de la droite passant par O"),
    ("Le disque de centre O et de rayon 3 cm est formé des points :", "situés à 3 cm ou moins de O", "situés à 3 cm exactement", "situés à plus de 3 cm", "de la frontière seulement"),
    ("Une corde d'un cercle est :", "un segment qui joint deux points du cercle", "un rayon", "la droite tangente", "le centre"),
    ("Un diamètre est :", "une corde qui passe par le centre", "un rayon", "un arc", "un point du cercle"),
    ("Un point A est à 5 cm de O ; le cercle de centre O de rayon 4 cm laisse A :", "à l'extérieur", "à l'intérieur", "sur le cercle", "au centre"),
    ("Un point B est à 2 cm de O ; le disque de centre O de rayon 4 cm contient-il B ?", "oui", "non", "seulement s'il est sur le bord", "on ne peut pas savoir"),
    ("Tous les points à 2 km d'une antenne forment :", "un cercle de centre l'antenne", "une droite", "un carré", "un segment"),
    ("La plus longue corde d'un cercle est :", "un diamètre", "un rayon", "n'importe quelle corde", "la tangente"),
])
fixed("geo", "La médiatrice d'un segment est la droite perpendiculaire au segment en son milieu ; un point est sur la médiatrice de [AB] si et seulement s'il est à égale distance de A et de B.", [
    ("La médiatrice de [AB] est :", "la droite perpendiculaire à [AB] en son milieu", "une droite parallèle à (AB)", "la droite (AB)", "un cercle de diamètre [AB]"),
    ("Un point M tel que MA = MB est :", "sur la médiatrice de [AB]", "le milieu de [AB] obligatoirement", "sur la droite (AB)", "sur un cercle de centre A"),
    ("Si M est sur la médiatrice de [AB] et MA = 7 cm, alors MB =", "$7$ cm", "$14$ cm", "$3{,}5$ cm", "on ne peut pas savoir"),
    ("On cherche un point à égale distance de deux maisons A et B. On le cherche :", "sur la médiatrice de [AB]", "sur la droite (AB) uniquement", "sur un cercle de centre A", "au hasard"),
    ("Les médiatrices des trois côtés d'un triangle :", "se coupent en un même point", "sont parallèles", "ne se coupent jamais", "sont confondues"),
    ("Le point d'intersection des médiatrices d'un triangle est le centre :", "du cercle circonscrit (qui passe par les 3 sommets)", "d'un carré", "de la plus grande médiane", "du plus petit côté"),
    ("Pour tracer la médiatrice au compas, on trace des arcs de même rayon centrés en :", "A et B", "le milieu seulement", "un point au hasard", "A seulement"),
    ("La médiatrice de [AB] coupe [AB] :", "en son milieu, à angle droit", "en A", "en B", "à 45°"),
])
fixed("geo", "Angles adjacents : même sommet, un côté commun, de part et d'autre. Opposés par le sommet : même mesure. Supplémentaires : somme 180°.", [
    ("Deux angles opposés par le sommet ont :", "la même mesure", "une somme de 180°", "une somme de 90°", "des mesures quelconques"),
    ("Deux angles supplémentaires ont une somme de :", "$180°$", "$90°$", "$360°$", "$100°$"),
    ("Deux angles adjacents ont :", "le même sommet et un côté commun", "la même mesure", "une somme de 180°", "des côtés parallèles"),
    ("Un angle de 70° et un angle de 110° sont :", "supplémentaires", "complémentaires", "égaux", "opposés"),
    ("Un angle supplémentaire à 45° mesure :", "$135°$", "$45°$", "$315°$", "$55°$"),
    ("Deux droites sécantes forment des angles de 65° et :", "$115°$", "$65°$ seulement", "$25°$", "$295°$"),
    ("Un angle plein mesure :", "$360°$", "$180°$", "$90°$", "$0°$"),
    ("Un angle nul mesure :", "$0°$", "$360°$", "$90°$", "$1°$"),
])
fixed("geo", "Pour mesurer un angle au rapporteur : centre sur le sommet, zéro sur un côté, puis lire sur la graduation qui part de ce zéro.", [
    ("Pour mesurer un angle, on place le centre du rapporteur :", "sur le sommet de l'angle", "sur un côté au hasard", "au milieu d'un côté", "n'importe où"),
    ("On aligne le zéro du rapporteur :", "sur un des côtés de l'angle", "sur la bissectrice", "à 90° du côté", "sur le centre"),
    ("Un angle aigu mesure :", "moins de $90°$", "plus de $90°$", "exactement $90°$", "$180°$"),
    ("Si on lit 40° et 140° sur le rapporteur pour un angle visiblement obtus, la mesure est :", "$140°$", "$40°$", "$180°$", "$100°$"),
    ("Pour construire un angle de 70°, on trace d'abord :", "un côté, puis on place le rapporteur sur son origine", "un cercle", "une médiatrice", "un carré"),
    ("L'unité de mesure des angles au collège est :", "le degré", "le centimètre", "le gramme", "le radian"),
    ("Un angle qui mesure 95° est :", "obtus", "aigu", "droit", "plat"),
    ("L'instrument pour mesurer un angle est :", "le rapporteur", "le compas", "l'équerre seule", "la règle graduée"),
])
fixed("geo", "La bissectrice d'un angle est la demi-droite qui le partage en deux angles de même mesure.", [
    ("La bissectrice d'un angle de 60° forme deux angles de :", "$30°$", "$60°$", "$120°$", "$20°$"),
    ("La bissectrice d'un angle de 150° forme deux angles de :", "$75°$", "$150°$", "$30°$", "$50°$"),
    ("Si la bissectrice crée deux angles de 42°, l'angle de départ mesure :", "$84°$", "$42°$", "$21°$", "$138°$"),
    ("La bissectrice d'un angle droit forme deux angles de :", "$45°$", "$90°$", "$30°$", "$60°$"),
    ("La bissectrice d'un angle passe par :", "le sommet de l'angle", "le milieu d'un côté", "un point au hasard", "aucun point de l'angle"),
    ("La bissectrice d'un angle plat est :", "perpendiculaire aux côtés", "confondue avec un côté", "parallèle aux côtés", "inexistante"),
    ("Pour tracer une bissectrice au compas, on commence par tracer :", "un arc de centre le sommet", "un cercle de centre un point au hasard", "une parallèle", "un carré"),
    ("Une bissectrice partage un angle en :", "deux angles égaux", "trois angles égaux", "deux angles supplémentaires", "deux angles droits"),
])
fixed("geo", "Pour construire un triangle : 3 longueurs (règle et compas), 2 longueurs et l'angle compris (règle et rapporteur), 1 longueur et les 2 angles adjacents.", [
    ("Pour construire un triangle dont on connaît les trois côtés, on utilise :", "la règle et le compas", "l'équerre seule", "le rapporteur seul", "la calculatrice"),
    ("Peut-on construire un triangle de côtés 2 cm, 3 cm et 7 cm ?", "non", "oui", "oui, il est rectangle", "oui, il est isocèle"),
    ("Un triangle de côtés 5 cm, 5 cm et 5 cm est :", "équilatéral", "rectangle", "quelconque", "impossible"),
    ("On construit un triangle ABC avec AB = 6 cm, l'angle en A de 50° et AC = 4 cm. On utilise :", "la règle et le rapporteur", "seulement le compas", "seulement l'équerre", "aucun instrument"),
    ("Pour construire un triangle rectangle, on utilise surtout :", "l'équerre", "le compas seulement", "le rapporteur seulement", "un cercle"),
    ("Avec AB = 5 cm et deux angles de 40° et 60° en A et B, le troisième angle mesure :", "$80°$", "$100°$", "$20°$", "$40°$"),
    ("Le côté le plus long d'un triangle est toujours :", "plus court que la somme des deux autres", "égal à la somme des deux autres", "plus long que la somme des deux autres", "égal au plus petit"),
    ("Un triangle isocèle de côtés 4 cm, 4 cm et 6 cm a pour base :", "le côté de $6$ cm", "un côté de $4$ cm", "il n'a pas de base", "le côté le plus court"),
])
def m_somme(r):
    a = r.randrange(20, 100); b = r.randrange(20, 160 - a); k = r.randrange(3)
    if k == 0: return (f"Dans un triangle, deux angles mesurent {a}° et {b}°. Le troisième mesure :", M(f"{180 - a - b}°"), [M(f"{360 - a - b}°"), M(f"{abs(a - b)}°") if abs(a - b) != 180 - a - b else M(f"{a + b}°"), M(f"{90 - (a + b) % 90}°") if 90 - (a + b) % 90 != 180 - a - b else M("45°")])
    if k == 1: c = r.randrange(20, 80); return (f"Un triangle isocèle a un angle au sommet principal de {2 * c}°. Chaque angle à la base mesure :", M(f"{90 - c}°"), [M(f"{2 * c}°"), M(f"{180 - 2 * c}°"), M(f"{c}°") if c != 90 - c else M(f"{c + 5}°")])
    return (f"Dans un triangle rectangle, un angle aigu mesure {a % 80 + 5}°. L'autre angle aigu mesure :", M(f"{90 - a % 80 - 5}°"), [M(f"{180 - a % 80 - 5}°"), M(f"{a % 80 + 5}°") if a % 80 + 5 != 90 - a % 80 - 5 else M("30°"), M(f"{(a % 80 + 5) * 2}°")])
gen("geo", "La somme des angles d'un triangle vaut 180° ; dans un triangle rectangle, les deux angles aigus font 90° ; dans un triangle isocèle, les angles à la base sont égaux.", m_somme, 630)
fixed("geo", "Triangle équilatéral : 3 angles de 60° ; isocèle : 2 angles à la base égaux ; rectangle : un angle de 90°, les deux autres font 90° ensemble.", [
    ("Chaque angle d'un triangle équilatéral mesure :", "$60°$", "$90°$", "$45°$", "$120°$"),
    ("Dans un triangle isocèle, les deux angles égaux sont :", "les angles à la base", "l'angle au sommet et un angle à la base", "aucun", "les trois"),
    ("Un triangle rectangle isocèle a deux angles de :", "$45°$", "$60°$", "$30°$", "$90°$"),
    ("Un triangle peut-il avoir deux angles droits ?", "non", "oui", "oui s'il est isocèle", "oui s'il est grand"),
    ("Un triangle qui a deux angles de 60° est :", "équilatéral", "rectangle", "isocèle mais pas équilatéral", "quelconque"),
    ("Un triangle avec un angle de 100° est :", "obtusangle", "rectangle", "équilatéral", "impossible"),
    ("Dans un triangle rectangle, le côté opposé à l'angle droit s'appelle :", "l'hypoténuse", "la base", "la médiane", "la hauteur"),
    ("Un triangle avec des angles de 50°, 50° et 80° est :", "isocèle", "équilatéral", "rectangle", "impossible"),
])
fixed("geo", "Le symétrique d'un point M par rapport à une droite (d) est le point M' tel que (d) est la médiatrice de [MM']. La symétrie axiale conserve les longueurs, les angles, les aires et l'alignement.", [
    ("M' est le symétrique de M par rapport à (d) si (d) est :", "la médiatrice de [MM']", "parallèle à (MM')", "la droite (MM')", "un cercle"),
    ("Le symétrique d'un segment de 4 cm mesure :", "$4$ cm", "$8$ cm", "$2$ cm", "on ne peut pas savoir"),
    ("Le symétrique d'un angle de 35° mesure :", "$35°$", "$145°$", "$70°$", "$55°$"),
    ("Le symétrique d'un point de l'axe est :", "lui-même", "un autre point de l'axe", "à l'infini", "inexistant"),
    ("Le symétrique d'une droite est :", "une droite", "un cercle", "un segment", "un point"),
    ("Si trois points sont alignés, leurs symétriques sont :", "alignés", "sur un cercle", "en triangle", "confondus"),
    ("Pour construire le symétrique d'un point sur papier blanc, on peut utiliser :", "l'équerre et la règle graduée (ou le compas)", "le rapporteur seul", "la calculatrice", "rien"),
    ("Le symétrique d'un cercle de rayon 3 cm est :", "un cercle de rayon 3 cm", "un cercle de rayon 6 cm", "une droite", "un disque de rayon 1,5 cm"),
])
fixed("geo", "Solides : cube et pavé (6 faces), prisme droit (2 bases, faces latérales rectangles), pyramide (1 base, faces triangulaires), cylindre, cône, boule.", [
    ("Un ballon de football a la forme :", "d'une boule", "d'un cylindre", "d'un cône", "d'un pavé"),
    ("Une boîte de conserve a la forme :", "d'un cylindre", "d'un cône", "d'une pyramide", "d'un cube"),
    ("Un cornet de glace a la forme :", "d'un cône", "d'un cylindre", "d'un prisme", "d'une boule"),
    ("Un dé à jouer a la forme :", "d'un cube", "d'une pyramide", "d'un cylindre", "d'un cône"),
    ("Une pyramide à base carrée a combien de faces ?", "$5$", "$4$", "$6$", "$8$"),
    ("Les faces latérales d'une pyramide sont des :", "triangles", "rectangles", "disques", "carrés obligatoirement"),
    ("Une brique a la forme :", "d'un pavé droit", "d'un cône", "d'une boule", "d'une pyramide"),
    ("Un solide qui n'a aucune face plane est :", "la boule", "le cube", "le prisme", "la pyramide"),
])
fixed("geo", "Pour un assemblage de cubes, compte étage par étage, sans oublier les cubes cachés qui soutiennent ceux du dessus.", [
    ("Un assemblage forme un cube de 2 cubes d'arête. Il compte :", "$8$ cubes", "$4$ cubes", "$6$ cubes", "$12$ cubes"),
    ("Un mur de 5 cubes de long et 3 cubes de haut (1 d'épaisseur) compte :", "$15$ cubes", "$8$ cubes", "$10$ cubes", "$25$ cubes"),
    ("Une tour de 7 cubes empilés, vue de dessus, montre :", "un seul carré", "7 carrés", "un rectangle", "un triangle"),
    ("Un escalier de 4 marches (colonnes de 1, 2, 3 et 4 cubes) compte :", "$10$ cubes", "$4$ cubes", "$16$ cubes", "$8$ cubes"),
    ("Un pavé de 3 cubes de long, 3 de large et 3 de haut compte :", "$27$ cubes", "$9$ cubes", "$18$ cubes", "$12$ cubes"),
    ("Combien de cubes faut-il ajouter à un assemblage de 20 cubes pour faire un cube de 3 cubes d'arête ?", "$7$", "$27$", "$9$", "$5$"),
    ("Vu de face, un empilement de 2 rangées de 3 cubes posées l'une sur l'autre montre :", "6 carrés", "3 carrés", "2 carrés", "un seul carré"),
    ("Un assemblage en L de 4 cubes posés à plat vu de dessus montre :", "4 carrés en forme de L", "un carré", "un rectangle de 2 carrés", "8 carrés"),
])

# ============================================================ DONNÉES ET PROBABILITÉS
def m_lectab(r):
    cats = r.sample(["foot", "basket", "danse", "judo", "natation", "tennis", "rugby"], 4); vals = [r.randrange(2, 15) for _ in cats]
    i = r.randrange(4); k = r.randrange(2)
    tab = " ; ".join(f"{c} : {v}" for c, v in zip(cats, vals))
    if k == 0: return (f"Sport préféré des élèves ({tab}). Combien d'élèves préfèrent le {cats[i]} ?", F(vals[i]), [F(sum(vals)), F(vals[(i + 1) % 4]) if vals[(i + 1) % 4] != vals[i] else F(vals[i] + 1), F(max(vals) + 1)])
    return (f"Sport préféré des élèves ({tab}). Combien d'élèves ont répondu ?", F(sum(vals)), [F(max(vals)), F(sum(vals) - vals[0]), F(len(cats))])
gen("ogd", "Dans un tableau ou un diagramme, chaque valeur correspond à une catégorie ; le total s'obtient en additionnant toutes les valeurs.", m_lectab, 640)
fixed("ogd", "Mener une enquête : poser une question précise, recueillir les réponses, les ranger dans un tableau, puis trier ou filtrer selon un critère.", [
    ("Pour connaître le moyen de transport des élèves du collège, on commence par :", "poser une question précise à chaque élève", "faire un diagramme", "calculer une moyenne", "choisir une couleur"),
    ("On note la taille de 25 élèves. Ces mesures sont rangées dans :", "un tableau", "un patron", "une frise historique", "un programme"),
    ("Dans un tableau d'élèves, garder seulement ceux qui viennent à vélo, c'est :", "filtrer les données", "additionner les données", "inventer des données", "arrondir les données"),
    ("Pour savoir combien d'élèves sont nés en janvier, on peut :", "compter les lignes du tableau qui ont « janvier »", "faire la moyenne des dates", "multiplier par 12", "diviser par 30"),
    ("Pour mesurer la température de l'eau chaque matin pendant une semaine, on note :", "la date et la température dans un tableau", "seulement la plus haute", "seulement la moyenne", "rien"),
    ("Un tableau à double entrée permet de croiser :", "deux critères (par exemple classe et sport)", "une seule information", "uniquement des dates", "uniquement des noms"),
    ("Dans un tableau à double entrée, l'effectif des 6e A qui font du foot se lit :", "à l'intersection de la ligne 6e A et de la colonne foot", "en bas du tableau", "dans le titre", "dans la première case"),
    ("Pour que les résultats d'une enquête soient fiables, il faut :", "interroger assez de personnes, de la même façon", "interroger une seule personne", "changer de question à chaque fois", "deviner les réponses"),
])
fixed("ogd", "Une probabilité est un nombre compris entre 0 (impossible) et 1 (certain) ; en équiprobabilité : nombre de cas favorables ÷ nombre de cas possibles.", [
    ("Une probabilité est toujours :", "comprise entre 0 et 1", "supérieure à 1", "négative", "égale à 0,5"),
    ("Lequel de ces nombres ne peut pas être une probabilité ?", "$1{,}2$", "$0{,}7$", "$\\dfrac{1}{3}$", "$0$"),
    ("La probabilité d'obtenir un nombre pair avec un dé équilibré est :", "$\\dfrac{1}{2}$", "$\\dfrac{1}{6}$", "$\\dfrac{2}{6}$", "$1$"),
    ("Un sac contient 3 billes rouges et 1 bleue. La probabilité de tirer une rouge est :", "$\\dfrac{3}{4}$", "$\\dfrac{1}{4}$", "$\\dfrac{3}{1}$", "$\\dfrac{1}{3}$"),
    ("La probabilité d'obtenir 7 avec un dé à six faces est :", "$0$", "$1$", "$\\dfrac{1}{7}$", "$\\dfrac{7}{6}$"),
    ("Une roue a 8 secteurs égaux dont 2 jaunes. La probabilité de tomber sur jaune est :", "$\\dfrac{1}{4}$", "$\\dfrac{2}{6}$", "$\\dfrac{1}{2}$", "$\\dfrac{1}{8}$"),
    ("Dans une urne de 10 jetons numérotés de 1 à 10, la probabilité de tirer un multiple de 5 est :", "$\\dfrac{2}{10}$", "$\\dfrac{5}{10}$", "$\\dfrac{1}{10}$", "$\\dfrac{3}{10}$"),
    ("Un événement certain a une probabilité de :", "$1$", "$0$", "$100$", "$0{,}5$"),
])
fixed("ogd", "Quand on répète une expérience un grand nombre de fois, la fréquence d'un résultat se rapproche de sa probabilité.", [
    ("On lance une pièce 1 000 fois. On s'attend à obtenir pile environ :", "$500$ fois", "$1\\,000$ fois", "$100$ fois", "$0$ fois"),
    ("On lance un dé 600 fois. On s'attend à obtenir 6 environ :", "$100$ fois", "$6$ fois", "$600$ fois", "$300$ fois"),
    ("Sur 10 lancers d'une pièce, on a obtenu 7 piles. C'est :", "possible, le hasard varie sur peu de lancers", "impossible", "la preuve que la pièce est truquée", "une probabilité de 7"),
    ("Plus on fait de lancers, plus la fréquence d'un résultat :", "se rapproche de sa probabilité", "s'éloigne de sa probabilité", "devient nulle", "dépasse 1"),
    ("Sur 200 tirages dans une urne, on a obtenu 50 fois rouge. La fréquence de rouge est :", "$\\dfrac{1}{4}$", "$\\dfrac{1}{2}$", "$50$", "$\\dfrac{1}{50}$"),
    ("Après 1 000 lancers, un dé donne 6 seulement 40 fois. On peut penser que :", "le dé est peut-être truqué", "tout est normal", "la probabilité de 6 est 40", "le dé a 40 faces"),
    ("La fréquence d'un résultat se calcule par :", "nombre de fois obtenu ÷ nombre total d'essais", "nombre total ÷ nombre de fois obtenu", "nombre de fois obtenu × 100", "nombre de faces ÷ 6"),
    ("La fréquence de pile après 4 lancers vaut 0,75. On a obtenu pile :", "$3$ fois", "$75$ fois", "$4$ fois", "$1$ fois"),
])

# ============================================================ LA PROPORTIONNALITÉ
fixed("pro", "Relations simples : le double (× 2), la moitié (÷ 2), le tiers (÷ 3), le quart (÷ 4).", [
    ("La moitié de 46 est :", "$23$", "$92$", "$22$", "$24$"),
    ("Le tiers de 27 est :", "$9$", "$81$", "$3$", "$24$"),
    ("Le quart de 36 est :", "$9$", "$144$", "$12$", "$32$"),
    ("Le double de 3,5 est :", "$7$", "$1{,}75$", "$5{,}5$", "$6{,}10$"),
    ("Le quart de 100 est :", "$25$", "$400$", "$50$", "$20$"),
    ("Le tiers de 60 est :", "$20$", "$180$", "$30$", "$15$"),
    ("Si une recette pour 2 demande 150 g de sucre, pour 4 il faut :", "$300$ g", "$152$ g", "$75$ g", "$450$ g"),
    ("Si 4 stylos coûtent 6 €, 2 stylos coûtent :", "$3$ €", "$12$ €", "$4$ €", "$2$ €"),
])
fixed("pro", "« 4 fois plus » → multiplier par 4 ; « 5 fois moins » → diviser par 5.", [
    ("Léo a 12 billes ; Sam en a 4 fois plus. Sam a :", "$48$ billes", "$16$ billes", "$3$ billes", "$8$ billes"),
    ("Un vélo coûte 300 € ; une trottinette coûte 5 fois moins. Elle coûte :", "$60$ €", "$1\\,500$ €", "$295$ €", "$305$ €"),
    ("« 3 fois plus que 15 » vaut :", "$45$", "$18$", "$5$", "$12$"),
    ("« 4 fois moins que 32 » vaut :", "$8$", "$128$", "$28$", "$36$"),
    ("« 2 de plus que 15 » vaut :", "$17$", "$30$", "$13$", "$7{,}5$"),
    ("Un chat pèse 4 kg ; un chien pèse 6 fois plus. Le chien pèse :", "$24$ kg", "$10$ kg", "$2$ kg", "$46$ kg"),
    ("Une piscine contient 10 fois moins d'eau qu'un bassin de 50 000 L. Elle contient :", "$5\\,000$ L", "$500\\,000$ L", "$49\\,990$ L", "$50\\,010$ L"),
    ("« 5 fois moins » revient à :", "diviser par 5", "soustraire 5", "multiplier par 5", "ajouter 5"),
])
fixed("pro", "Deux grandeurs sont proportionnelles si on passe de l'une à l'autre en multipliant toujours par le même nombre : si l'une double, l'autre double.", [
    ("Deux grandeurs proportionnelles : si l'une est multipliée par 3, l'autre est :", "multipliée par 3", "augmentée de 3", "divisée par 3", "inchangée"),
    ("Le prix de l'essence payé est proportionnel :", "au nombre de litres", "à l'âge du conducteur", "à la couleur de la voiture", "au jour de la semaine"),
    ("La taille d'un enfant est-elle proportionnelle à son âge ?", "non", "oui", "oui avant 10 ans", "on ne peut pas savoir"),
    ("Dans le langage courant, « au prorata » signifie :", "proportionnellement", "au hasard", "gratuitement", "à moitié"),
    ("Si 1 kg coûte 3 €, alors $m$ kg coûtent :", "$3 \\times m$ €", "$3 + m$ €", "$m \\div 3$ €", "$m - 3$ €"),
    ("Le nombre de roues est-il proportionnel au nombre de vélos ?", "oui, 2 roues par vélo", "non", "seulement pour 10 vélos", "on ne peut pas savoir"),
    ("Un tableau de proportionnalité a pour colonnes 2 → 10 et 5 → … La valeur manquante est :", "$25$", "$13$", "$20$", "$50$"),
    ("Dans une situation de proportionnalité, 0 correspond toujours à :", "$0$", "$1$", "le coefficient", "100"),
])

# ============================================================ INITIATION À LA PENSÉE INFORMATIQUE
fixed("inf", "Une instruction est un ordre élémentaire (avancer, tourner, écrire…) ; une séquence est une suite d'instructions exécutées dans l'ordre.", [
    ("Laquelle de ces phrases est une instruction ?", "« avance d'une case »", "« il fait beau »", "« le robot est rouge »", "« la case est grise »"),
    ("Une séquence d'instructions est :", "une suite d'instructions exécutées dans l'ordre", "une seule instruction", "un dessin", "un nombre"),
    ("Un robot est en case (1 ; 1). Il exécute « avance à droite, avance à droite, monte ». Il arrive en :", "$(3\\,;\\,2)$", "$(2\\,;\\,3)$", "$(3\\,;\\,1)$", "$(1\\,;\\,3)$"),
    ("Le robot regarde vers le nord. Il exécute « tourne à droite ». Il regarde vers :", "l'est", "l'ouest", "le sud", "le nord"),
    ("Le robot regarde vers le nord. Il exécute deux fois « tourne à gauche ». Il regarde vers :", "le sud", "l'est", "l'ouest", "le nord"),
    ("Si on inverse l'ordre de deux instructions « avance » et « tourne », le chemin :", "peut changer", "ne change jamais", "s'arrête", "double"),
    ("Pour aller de (0 ; 0) à (2 ; 3) sur un quadrillage, il faut au minimum :", "$5$ déplacements d'une case", "$3$ déplacements", "$2$ déplacements", "$6$ déplacements"),
    ("Un robot exécute « avance de 2 », « recule de 1 », « avance de 3 ». Il a avancé au total de :", "$4$ cases", "$6$ cases", "$5$ cases", "$2$ cases"),
])
def m_chemin(r):
    x, y = 0, 0; seq = []
    for _ in range(r.randrange(3, 6)):
        d = r.choice(["→", "←", "↑", "↓"]); n = r.randrange(1, 4); seq.append(f"{n}{d}")
        x += n if d == "→" else -n if d == "←" else 0; y += n if d == "↑" else -n if d == "↓" else 0
    return (f"Un robot part de la case (0 ; 0) et suit le programme {' '.join(seq)} (le nombre indique combien de cases dans la direction de la flèche). Il arrive en :", M(f"({x}\\,;\\,{y})"), [M(f"({y}\\,;\\,{x})") if x != y else M(f"({x + 1}\\,;\\,{y})"), M(f"({-x}\\,;\\,{y})") if x else M(f"({x}\\,;\\,{y + 1})"), M(f"({x}\\,;\\,{-y})") if y else M(f"({x - 1}\\,;\\,{y})"), M(f"({x + 1}\\,;\\,{y - 1})")])
gen("inf", "Exécute le programme pas à pas en suivant le robot case par case : → ajoute à l'abscisse, ↑ ajoute à l'ordonnée.", m_chemin, 650)
def m_repete(r):
    n = r.randrange(2, 7); a = r.randrange(1, 4); b = r.randrange(1, 4)
    return (f"Le robot répète {n} fois la séquence « avance de {a} case{'s' if a > 1 else ''} à droite, monte de {b} case{'s' if b > 1 else ''} » depuis (0 ; 0). Il arrive en :", M(f"({n * a}\\,;\\,{n * b})"), [M(f"({a}\\,;\\,{b})"), M(f"({n * b}\\,;\\,{n * a})") if a != b else M(f"({n * a + 1}\\,;\\,{n * b})"), M(f"({n + a}\\,;\\,{n + b})")])
gen("inf", "Répéter n fois une séquence revient à faire n fois chacun de ses déplacements : on multiplie chaque déplacement par n.", m_repete, 651)
fixed("inf", "Pour programmer un chemin, on décompose le trajet en déplacements simples (avancer, tourner) dans le bon ordre.", [
    ("Pour tracer un carré, le lutin répète 4 fois :", "« avance de 50, tourne de 90° »", "« avance de 50, tourne de 60° »", "« tourne de 90° » seulement", "« avance de 200 »"),
    ("Pour tracer un rectangle de 100 sur 50, le lutin répète 2 fois :", "« avance de 100, tourne de 90°, avance de 50, tourne de 90° »", "« avance de 100, tourne de 90° »", "« avance de 150 »", "« avance de 50, tourne de 45° »"),
    ("Un robot doit aller de A à B en évitant un mur : on choisit :", "une suite de déplacements qui contourne le mur", "une seule instruction « avance »", "de tourner sur place", "de ne rien faire"),
    ("Pour faire un demi-tour, le robot tourne de :", "$180°$", "$90°$", "$360°$", "$45°$"),
    ("Pour tracer un triangle équilatéral, le lutin tourne à chaque coin de :", "$120°$", "$60°$", "$90°$", "$180°$"),
    ("Pour revenir à son point de départ après « avance de 3 cases », le robot peut :", "faire demi-tour puis avancer de 3 cases", "avancer de 3 cases", "tourner de 90°", "reculer de 6 cases"),
    ("Un chemin « avance 2, tourne à droite, avance 2, tourne à droite, avance 2, tourne à droite, avance 2 » dessine :", "un carré", "un triangle", "une ligne droite", "un cercle"),
    ("Le plus court chemin de (0 ; 0) à (3 ; 0) sur un quadrillage est :", "« avance de 3 vers la droite »", "« monte de 3 »", "« avance de 1 » répété 6 fois", "« tourne à droite » 3 fois"),
])
