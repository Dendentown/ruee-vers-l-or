# Compléments 4ème (programme du cycle 4, BO n°10 du 5 mars 2026) : un type de questions par point du programme non couvert.
import random, math
from fractions import Fraction as Fr
THEMES = {"num": ("Nombres et calculs", "C0392B"), "geo": ("Espace et géométrie", "1F6FA8"),
          "ogd": ("Données et probabilités", "2E7D6B"), "pfo": ("Proportionnalité, fonctions", "C77F0A"),
          "inf": ("La pensée informatique", "6A4C93")}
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

# ============================================================ NOMBRES ET CALCULS
def m_oppsum(r):
    xs = [r.randrange(-20, 21) for _ in range(4)]; o = r.choice(xs)
    e = " + ".join(f"({'+' if x >= 0 else ''}{x})" for x in xs + [-o])
    return (f"Calcule ${e}$.", F(sum(xs) - o), [F(sum(xs)), F(sum(xs) - o + 2 * o) if o else F(sum(xs) + 1), F(sum(abs(x) for x in xs))])
gen("num", "La somme de deux nombres opposés est nulle : repère-les d'abord, puis additionne le reste.", m_oppsum, 701)
def m_vocab(r):
    a, b, c = r.randrange(2, 10), r.randrange(2, 10), r.randrange(2, 10); k = r.randrange(4)
    if k == 0: return (f"Quelle expression traduit « le produit de {a} par la somme de {b} et {c} » ?", M(f"{a} \\times ({b} + {c})"), [M(f"{a} \\times {b} + {c}"), M(f"({a} + {b}) \\times {c}"), M(f"{a} + {b} \\times {c}")])
    if k == 1: return (f"Quelle expression traduit « le quotient de la somme de {a} et {b} par {c} » ?", M(f"\\dfrac{{{a} + {b}}}{{{c}}}"), [M(f"{a} + \\dfrac{{{b}}}{{{c}}}"), M(f"\\dfrac{{{c}}}{{{a} + {b}}}"), M(f"({a} + {b}) \\times {c}")])
    if k == 2: return (f"Quelle phrase traduit ${a} - {b} \\times {c}$ ?", f"la différence de {a} et du produit de {b} par {c}", [f"le produit de la différence de {a} et {b} par {c}", f"la somme de {a} et du produit de {b} par {c}", f"le quotient de {a} par {b}"])
    return (f"Quelle phrase traduit $({a} - {b}) \\times {c}$ ?", f"le produit de la différence de {a} et {b} par {c}", [f"la différence de {a} et du produit de {b} par {c}", f"la somme de {a}, {b} et {c}", f"le quotient de {a} - {b} par {c}"])
gen("num", "Le dernier calcul donne le nom : « le produit de A par B » s'écrit A × B ; « le quotient de A par B » s'écrit A / B ; une somme dans un produit se met entre parenthèses.", m_vocab, 702)
def m_quotfr(r):
    a, b = r.randrange(1, 13), r.randrange(2, 13)
    k = r.randrange(2)
    if k == 0: return (f"Calcule $\\dfrac{{{a}}}{{{b}}} \\times {b}$.", F(a), [fr(a, b * b), F(b), fr(a * b, b * b) if a != b else F(1)])
    n = b * r.randrange(2, 9); return (f"Calcule $\\dfrac{{{a}}}{{{b}}}$ de ${n}$.", F(Fr(a * n, b)), [F(Fr(n, b)), F(n - a) if n - a != Fr(a * n, b) else F(n), F(a * n)])
gen("num", "a/b × b = a (le quotient multiplié par le diviseur redonne le dividende). Prendre la fraction a/b d'un nombre, c'est le multiplier par a/b.", m_quotfr, 703)
def m_simpl(r):
    a, b = r.randrange(1, 12), r.randrange(2, 13)
    g = math.gcd(a, b); a, b = a // g, b // g
    if b == 1: b = 7
    k = r.randrange(2, 9)
    return (f"Simplifie au maximum $\\dfrac{{{a * k}}}{{{b * k}}}$.", fr(a, b), [fr(a * k // 2 if k % 2 == 0 else a + 1, b * k // 2 if k % 2 == 0 else b + 1), fr(a + k, b + k), fr(b, a)])
gen("num", "Pour simplifier une fraction, divise le numérateur et le dénominateur par un même diviseur commun, jusqu'à ce qu'il n'y en ait plus.", m_simpl, 704)
fixed("num", "Un nombre rationnel est un quotient a/b de deux entiers (b ≠ 0). L'opposé de a/b est -a/b ; l'inverse de x (x ≠ 0) est 1/x.", [
    ("Un nombre rationnel est :", "un quotient de deux entiers", "un nombre entier seulement", "un nombre décimal seulement", "une racine carrée"),
    ("L'opposé de $\\dfrac{3}{5}$ est :", "$-\\dfrac{3}{5}$", "$\\dfrac{5}{3}$", "$-\\dfrac{5}{3}$", "$\\dfrac{3}{5}$"),
    ("L'inverse de $\\dfrac{3}{5}$ est :", "$\\dfrac{5}{3}$", "$-\\dfrac{3}{5}$", "$-\\dfrac{5}{3}$", "$\\dfrac{3}{5}$"),
    ("L'inverse de $4$ est :", "$\\dfrac{1}{4}$", "$-4$", "$0{,}4$", "$4$"),
    ("Quel nombre n'a pas d'inverse ?", "$0$", "$1$", "$-1$", "$0{,}5$"),
    ("Le produit d'un nombre et de son inverse vaut :", "$1$", "$0$", "$-1$", "le carré du nombre"),
    ("L'inverse de $x$ se note :", "$\\dfrac{1}{x}$ ou $x^{-1}$", "$-x$", "$x^2$", "$\\sqrt{x}$"),
    ("La somme d'un nombre et de son opposé vaut :", "$0$", "$1$", "$-1$", "le double du nombre"),
])
def m_fracfrac(r):
    a, b, c, d = r.randrange(1, 6), r.randrange(2, 7), r.randrange(1, 6), r.randrange(2, 7)
    return (f"Combien vaut $\\dfrac{{{a}}}{{{b}}}$ de $\\dfrac{{{c}}}{{{d}}}$ ?", M(r"\dfrac{%d}{%d}" % (Fr(a * c, b * d).numerator, Fr(a * c, b * d).denominator)), [fr(a + c, b + d), fr(a * d, b * c), fr(a * c, b + d)])
gen("num", "Prendre a/b de c/d, c'est calculer a/b × c/d : on multiplie les numérateurs entre eux et les dénominateurs entre eux.", m_fracfrac, 705)
def m_multiop(r):
    a, b, c = Fr(1, r.choice([2, 3, 4])), Fr(r.randrange(1, 5), r.choice([3, 5, 6])), Fr(r.randrange(1, 4), r.choice([2, 4]))
    v = a + b * c
    return (f"Calcule $\\dfrac{{{a.numerator}}}{{{a.denominator}}} + \\dfrac{{{b.numerator}}}{{{b.denominator}}} \\times \\dfrac{{{c.numerator}}}{{{c.denominator}}}$.", fr(v.numerator, v.denominator), [fr(((a + b) * c).numerator, ((a + b) * c).denominator), fr((a * b + c).numerator, (a * b + c).denominator), fr(a.numerator + b.numerator * c.numerator, a.denominator + b.denominator * c.denominator)])
gen("num", "Avec des fractions, les priorités restent les mêmes : d'abord la multiplication, puis l'addition (au même dénominateur).", m_multiop, 706)
def m_pbfrac4(r):
    tot = r.choice([24, 36, 48, 60, 72, 120]); a = Fr(1, r.choice([2, 3, 4])); b = Fr(1, r.choice([2, 3]))
    rest = tot * (1 - a) * b
    if rest.denominator != 1: tot = 120; rest = tot * (1 - a) * b
    return (f"Un club de {tot} membres : {fr(a.numerator, a.denominator)} font du foot ; parmi les autres, {fr(b.numerator, b.denominator)} font du tennis. Combien font du tennis ?", F(rest), [F(tot * b), F(tot * (1 - a)), F(tot * a * b)])
gen("num", "« Les b parmi les autres » : calcule d'abord le nombre des autres, puis prends la fraction b de ce nombre (fraction d'une fraction).", m_pbfrac4, 707)
def m_carparf(r):
    n = r.randrange(2, 13); k = r.randrange(2)
    if k == 0: c = [x * x for x in range(2, 13)]; nc = [x for x in range(10, 150) if int(x ** 0.5) ** 2 != x]; return ("Lequel de ces nombres est un carré parfait ?", F(r.choice(c)), [F(x) for x in r.sample(nc, 3)])
    return (f"Complète : ${n * n} = \\ldots^2$", F(n), [F(n * n // 2) if n * n // 2 != n else F(n + 2), F(n + 1), F(n - 1)])
gen("num", "Carrés parfaits : 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144.", m_carparf, 708)
def m_compl10(r):
    m = Fr(r.randrange(11, 99), 10); e = r.randrange(2, 6); n = m * 10 ** e
    return (f"Complète : ${f(n)} = {f(m)} \\times \\ldots$", M(f"10^{e}"), [M(f"10^{e + 1}"), M(f"10^{e - 1}"), M(f"{e} \\times 10")])
gen("num", "Compte de combien de rangs la virgule se déplace pour passer du petit nombre au grand : 1 200 = 1,2 × 10³.", m_compl10, 709)
def m_puissimp(r):
    a = r.choice([2, 3, 5, 10]); e = r.randrange(2, 5 if a < 5 else 4)
    return (f"Combien vaut ${a}^{e}$ ?", F(a ** e), [F(a * e), F(e ** a) if e ** a != a ** e else F(a ** e + 1), F(a ** (e + 1))])
gen("num", "Puissances à connaître : 2² = 4, 2³ = 8, 2⁴ = 16, 3² = 9, 3³ = 27, 10² = 100, 10³ = 1 000.", m_puissimp, 710)
def m_prodpui(r):
    a = r.choice([2, 3, 5, 7, "a", "x"]); m, n = r.randrange(2, 7), r.randrange(2, 7); k = r.randrange(2)
    if k == 0: return (f"Écris ${a}^{{{m}}} \\times {a}^{{{n}}}$ sous la forme d'une seule puissance.", M(f"{a}^{{{m + n}}}"), [M(f"{a}^{{{m * n}}}"), M(f"{a}^{{{abs(m - n)}}}") if m != n else M(f"{a}^{{{m + n + 1}}}"), M(f"({a} \\times {a})^{{{m + n}}}")])
    b = r.choice([2, 3, 5, "b", "y"]); return (f"Écris ${a}^{{{m}}} \\times {b}^{{{m}}}$ sous la forme d'une seule puissance.", M(f"({a} \\times {b})^{{{m}}}" if isinstance(a, int) == isinstance(b, int) == False or True else ""), [M(f"({a} \\times {b})^{{{2 * m}}}"), M(f"({a} + {b})^{{{m}}}"), M(f"{a}^{{{m}}}{b}")])
gen("num", "aᵐ × aⁿ = aᵐ⁺ⁿ (même nombre : on additionne les exposants) ; aⁿ × bⁿ = (a × b)ⁿ (même exposant).", m_prodpui, 711)
fixed("num", "Les puissances permettent d'écrire des doublements répétés ou des très grands nombres : une quantité qui double n fois est multipliée par 2ⁿ.", [
    ("Une bactérie se divise en 2 toutes les heures. Après 5 h, à partir d'une bactérie, il y en a :", "$2^5 = 32$", "$2 \\times 5 = 10$", "$5^2 = 25$", "$64$"),
    ("Une feuille pliée 3 fois en deux a combien d'épaisseurs ?", "$2^3 = 8$", "$6$", "$3^2 = 9$", "$4$"),
    ("Un cube de 10 cm d'arête a un volume de :", "$10^3\\text{ cm}^3$", "$10^2\\text{ cm}^3$", "$3 \\times 10\\text{ cm}^3$", "$10^4\\text{ cm}^3$"),
    ("Un message envoyé à 3 personnes, qui l'envoient chacune à 3 autres, etc. Au 4e envoi, combien le reçoivent ?", "$3^4 = 81$", "$12$", "$4^3 = 64$", "$27$"),
    ("Le nombre de cases d'un échiquier de 8 sur 8 est :", "$8^2 = 64$", "$16$", "$2^8$", "$8^3$"),
    ("$2^{10}$ vaut environ :", "$1\\,000$ (exactement $1\\,024$)", "$20$", "$100$", "$10\\,000$"),
    ("Un capital double tous les 10 ans. En 30 ans, il est multiplié par :", "$2^3 = 8$", "$6$", "$30$", "$2 \\times 30$"),
    ("$10^6$, c'est :", "un million", "mille", "un milliard", "cent mille"),
])
fixed("num", "Règles d'écriture : 3 × x = 3x ; x + x = 2x ; x × x = x² ; 3x × 2x = 6x².", [
    ("$3 \\times x$ s'écrit plus simplement :", "$3x$", "$x^3$", "$3 + x$", "$x3$"),
    ("$x + x$ s'écrit :", "$2x$", "$x^2$", "$xx$", "$2 + x$"),
    ("$x \\times x$ s'écrit :", "$x^2$", "$2x$", "$xx2$", "$x + 2$"),
    ("$3x \\times 2x$ =", "$6x^2$", "$5x$", "$6x$", "$5x^2$"),
    ("$4x + 3x$ =", "$7x$", "$12x$", "$7x^2$", "$12x^2$"),
    ("$5 \\times x \\times x$ s'écrit :", "$5x^2$", "$10x$", "$(5x)^2$", "$25x$"),
    ("$2x \\times 5$ =", "$10x$", "$7x$", "$10x^2$", "$25x$"),
    ("$x \\times x \\times x$ s'écrit :", "$x^3$", "$3x$", "$x^2$", "$3 + x$"),
])
def m_estsol(r):
    a, b, c = r.randrange(2, 7), r.randrange(1, 10), r.randrange(1, 6); x = r.randrange(-3, 6)
    if c == a: c = a + 1
    d = a * x + b - c * x
    cand = [x, x + 1, x - 1, -x if x else 2]
    return (f"Lequel de ces nombres est solution de l'équation ${a}x + {b} = {c}x {'+' if d >= 0 else '-'} {abs(d)}$ ?", F(x), [F(v) for v in cand[1:]])
gen("num", "Un nombre est solution d'une équation si, en remplaçant x par ce nombre, les deux membres ont la même valeur.", m_estsol, 712)
def m_eq1(r):
    a = r.randrange(2, 9); x = r.randrange(-8, 12); b = r.randrange(-15, 16); c = a * x + b
    return (f"Résous ${a}x {'+' if b >= 0 else '-'} {abs(b)} = {c}$.", M(f"x = {x}"), [M(f"x = {f(Fr(c + b, a))}"), M(f"x = {c - b}"), M(f"x = {f(Fr(c, a))}") if Fr(c, a) != x else M(f"x = {x + 1}")])
gen("num", "Pour résoudre ax + b = c : soustrais b aux deux membres, puis divise par a.", m_eq1, 713)
fixed("num", "Pour démontrer une propriété pour tous les nombres, on utilise le calcul littéral ; un tableur ou un algorithme permet seulement de conjecturer.", [
    ("$(n + 1) + (n + 2) + (n + 3)$ est toujours un multiple de :", "$3$", "$2$", "$5$", "$6$"),
    ("Pour tout entier $n$, $2n + 2n$ est toujours :", "un multiple de 4", "impair", "premier", "un carré"),
    ("Programme : « choisir x, ajouter 3, multiplier par 2, soustraire 6 ». Le résultat est toujours :", "$2x$", "$x$", "$2x + 6$", "$x + 3$"),
    ("Programme : « choisir x, multiplier par 4, ajouter 8, diviser par 4, soustraire x ». Le résultat est toujours :", "$2$", "$x$", "$8$", "$4x$"),
    ("Un tableur montre que la propriété est vraie pour mille nombres. Cela prouve :", "rien pour tous les nombres, c'est une conjecture", "la propriété pour tous les nombres", "qu'elle est fausse", "qu'elle est vraie pour mille et un nombres"),
    ("Pour prouver une conjecture vraie pour tous les nombres, on fait :", "une démonstration avec des lettres", "des essais nombreux", "un dessin", "un seul exemple"),
    ("La somme de deux nombres impairs $2n + 1$ et $2p + 1$ vaut $2(n + p + 1)$ ; elle est donc :", "paire", "impaire", "nulle", "premier"),
    ("Le produit de deux entiers consécutifs $n(n + 1)$ est toujours :", "pair", "impair", "un carré", "un multiple de 3"),
])
def m_eq2(r):
    a, c = r.randrange(2, 9), r.randrange(1, 8)
    if a == c: a += 1
    x = r.randrange(-6, 10); b = r.randrange(-10, 11); d = a * x + b - c * x
    return (f"Résous ${a}x {'+' if b >= 0 else '-'} {abs(b)} = {c}x {'+' if d >= 0 else '-'} {abs(d)}$.", M(f"x = {x}"), [M(f"x = {f(Fr(d - b, a + c))}") if Fr(d - b, a + c) != x else M(f"x = {x + 2}"), M(f"x = {-x}") if x else M("x = 1"), M(f"x = {f(Fr(d + b, a - c))}") if Fr(d + b, a - c) != x else M(f"x = {x - 1}")])
gen("num", "Regroupe les termes en x dans un membre (soustrais cx) et les nombres dans l'autre (soustrais b), puis divise par le coefficient de x.", m_eq2, 714)

# ============================================================ ESPACE ET GÉOMÉTRIE
fixed("geo", "Le demi-tour de centre O envoie M sur M' tel que O soit le milieu de [MM'] : dans un repère de centre l'origine, (x ; y) devient (-x ; -y).", [
    ("Par le demi-tour de centre O, l'image de M est le point M' tel que :", "O est le milieu de [MM']", "OM' = 2 OM", "(OM') est perpendiculaire à (OM)", "M' = M"),
    ("L'image de (4 ; -1) par le demi-tour de centre l'origine est :", "$(-4\\,;\\,1)$", "$(4\\,;\\,1)$", "$(-4\\,;\\,-1)$", "$(1\\,;\\,-4)$"),
    ("L'image de (-2 ; 5) par le demi-tour de centre l'origine est :", "$(2\\,;\\,-5)$", "$(-2\\,;\\,-5)$", "$(2\\,;\\,5)$", "$(5\\,;\\,-2)$"),
    ("Un demi-tour transforme une figure en une figure :", "superposable, retournée de 180°", "agrandie", "réduite", "déformée"),
    ("Deux figures symétriques par rapport à un point sont :", "images l'une de l'autre par un demi-tour", "images par une symétrie axiale", "toujours confondues", "de tailles différentes"),
    ("Une figure qui a deux axes de symétrie perpendiculaires a aussi :", "un centre de symétrie", "un troisième axe", "aucune symétrie centrale", "une forme de triangle"),
    ("Par un demi-tour, l'image d'un segment [AB] est :", "un segment parallèle de même longueur", "un segment perpendiculaire", "un segment deux fois plus long", "un point"),
    ("Par la symétrie d'axe (d), une figure est :", "retournée comme dans un miroir", "tournée de 180° sans retournement", "agrandie", "translatée"),
])
def m_rep(r):
    x, y = r.randrange(-6, 7), r.randrange(-6, 7)
    if x == 0: x = 3
    if y == 0: y = -2
    k = r.randrange(2)
    if k == 0: return (f"Le point A a pour abscisse ${x}$ et pour ordonnée ${y}$. On note :", M(f"A({x}\\,;\\,{y})"), [M(f"A({y}\\,;\\,{x})"), M(f"A({-x}\\,;\\,{y})"), M(f"A({x}\\,;\\,{-y})")])
    q = "en haut à droite" if x > 0 and y > 0 else "en haut à gauche" if x < 0 and y > 0 else "en bas à gauche" if x < 0 else "en bas à droite"
    return (f"Dans un repère, où se trouve le point $({x}\\,;\\,{y})$ par rapport à l'origine ?", q, [z for z in ["en haut à droite", "en haut à gauche", "en bas à gauche", "en bas à droite"] if z != q])
gen("geo", "Coordonnées (abscisse ; ordonnée) : l'abscisse se lit sur l'axe horizontal (positive à droite), l'ordonnée sur l'axe vertical (positive en haut).", m_rep, 720)
fixed("geo", "Pyramide : une base polygonale et des faces triangulaires qui se rejoignent au sommet. Cône de révolution : une base en forme de disque et un sommet.", [
    ("Une pyramide à base triangulaire a combien de faces ?", "$4$", "$3$", "$5$", "$6$"),
    ("Une pyramide à base hexagonale a combien de faces ?", "$7$", "$6$", "$12$", "$8$"),
    ("La base d'un cône de révolution est :", "un disque", "un carré", "un triangle", "un rectangle"),
    ("Le patron d'un cône est formé :", "d'un disque et d'un secteur de disque", "de deux disques et d'un rectangle", "de triangles", "d'un carré et de 4 triangles"),
    ("Le patron d'une pyramide à base carrée est formé :", "d'un carré et de 4 triangles", "de 6 carrés", "d'un disque et d'un secteur", "de 2 triangles et 3 rectangles"),
    ("Combien d'arêtes a une pyramide à base carrée ?", "$8$", "$5$", "$12$", "$4$"),
    ("Dans un prisme droit dessiné en perspective cavalière, les bases sont :", "les deux faces superposables et parallèles", "les faces rectangulaires", "les faces cachées", "les arêtes verticales"),
    ("Un prisme droit dont les bases sont des hexagones a combien de faces latérales ?", "$6$", "$8$", "$2$", "$12$"),
])
def m_volpc(r):
    k = r.randrange(2); B = r.randrange(3, 30) * 3; h = r.randrange(2, 13); R = r.randrange(1, 7)
    if k == 0: return (f"Quel est le volume d'une pyramide de base {B} cm² et de hauteur {h} cm ?", M(f"{B * h // 3}\\text{{ cm}}^3"), [M(f"{B * h}\\text{{ cm}}^3"), M(f"{B * h // 2 if B * h % 2 == 0 else B * h * 2}\\text{{ cm}}^3"), M(f"{B + h}\\text{{ cm}}^3")])
    hh = 3 * r.randrange(1, 5); return (f"Quel est le volume d'un cône de rayon {R} cm et de hauteur {hh} cm ?", M(f"{R * R * hh // 3}\\pi\\text{{ cm}}^3"), [M(f"{R * R * hh}\\pi\\text{{ cm}}^3"), M(f"{2 * R * hh // 3 if (2 * R * hh) % 3 == 0 else 2 * R * hh}\\pi\\text{{ cm}}^3"), M(f"{R * hh}\\pi\\text{{ cm}}^3") if R * hh != R * R * hh // 3 else M(f"{R * hh + 1}\\pi\\text{{ cm}}^3")])
gen("geo", "Volume d'une pyramide ou d'un cône = aire de la base × hauteur ÷ 3 (le tiers du prisme ou du cylindre de même base et même hauteur).", m_volpc, 721)
def m_aires(r):
    k = r.randrange(3); a, b = r.randrange(2, 15), r.randrange(2, 15)
    if k == 0: return (f"Aire d'un triangle de base {a} cm et de hauteur {b} cm :", M(f"{f(Fr(a * b, 2))}\\text{{ cm}}^2"), [M(f"{a * b}\\text{{ cm}}^2"), M(f"{a + b}\\text{{ cm}}^2"), M(f"{2 * (a + b)}\\text{{ cm}}^2")])
    if k == 1: return (f"Aire d'un rectangle de {a} cm sur {b} cm :", M(f"{a * b}\\text{{ cm}}^2"), [M(f"{2 * (a + b)}\\text{{ cm}}^2"), M(f"{f(Fr(a * b, 2))}\\text{{ cm}}^2"), M(f"{a + b}\\text{{ cm}}^2")])
    return (f"Aire d'un disque de diamètre {2 * a} cm :", M(f"{a * a}\\pi\\text{{ cm}}^2"), [M(f"{4 * a * a}\\pi\\text{{ cm}}^2"), M(f"{2 * a}\\pi\\text{{ cm}}^2"), M(f"{a}\\pi\\text{{ cm}}^2")])
gen("geo", "Aire du triangle = base × hauteur ÷ 2 ; du rectangle = longueur × largeur ; du disque = π × r² (r = diamètre ÷ 2).", m_aires, 722)
fixed("geo", "Une translation fait glisser une figure sans la tourner ni la retourner : elle conserve les longueurs, les angles, les aires, l'alignement et le parallélisme.", [
    ("Une translation conserve :", "les longueurs, les angles et les aires", "seulement les longueurs", "seulement les angles", "rien"),
    ("Par une translation, l'image d'une droite est :", "une droite parallèle", "une droite perpendiculaire", "un cercle", "un point"),
    ("Si la translation transforme A en B, alors elle transforme C en D tel que :", "ABDC est un parallélogramme", "ABCD est un carré", "D est le milieu de [AC]", "D = C"),
    ("Une translation est définie par :", "une direction, un sens et une longueur", "un centre", "un axe", "un angle seulement"),
    ("Par une translation, un carré de côté 3 cm devient :", "un carré de côté 3 cm", "un rectangle", "un carré de côté 6 cm", "un losange quelconque"),
    ("Dans une frise, on passe d'un motif au suivant par :", "une translation", "une symétrie axiale", "un agrandissement", "un demi-tour toujours"),
    ("Par une translation, une figure est :", "déplacée sans être tournée ni retournée", "retournée", "tournée de 180°", "agrandie"),
    ("Par une translation, l'image d'un angle de 50° mesure :", "$50°$", "$130°$", "$100°$", "$25°$"),
])
fixed("geo", "Dans un parallélogramme, les angles opposés sont égaux et deux angles consécutifs sont supplémentaires (180°) ; ce sont des angles alternes-internes ou correspondants.", [
    ("Dans un parallélogramme, un angle mesure 70°. L'angle opposé mesure :", "$70°$", "$110°$", "$20°$", "$290°$"),
    ("Dans un parallélogramme, un angle mesure 70°. Un angle consécutif mesure :", "$110°$", "$70°$", "$20°$", "$90°$"),
    ("Dans un parallélogramme, la somme des quatre angles vaut :", "$360°$", "$180°$", "$270°$", "$720°$"),
    ("Deux angles consécutifs d'un parallélogramme sont :", "supplémentaires", "égaux", "complémentaires", "opposés par le sommet"),
    ("Un parallélogramme qui a un angle droit a :", "quatre angles droits", "un seul angle droit", "deux angles droits", "trois angles droits"),
    ("Deux droites parallèles coupées par une sécante forment des angles alternes-internes :", "égaux", "supplémentaires", "complémentaires", "quelconques"),
    ("Deux droites parallèles coupées par une sécante forment des angles correspondants :", "égaux", "supplémentaires", "complémentaires", "droits"),
    ("Si deux angles alternes-internes sont égaux, les deux droites coupées sont :", "parallèles", "perpendiculaires", "sécantes en A", "confondues"),
])
fixed("geo", "Droites remarquables du triangle : médiatrice (perpendiculaire au milieu d'un côté), médiane (sommet → milieu du côté opposé), hauteur (sommet ⟂ côté opposé), bissectrice (partage un angle).", [
    ("La droite issue d'un sommet et perpendiculaire au côté opposé est :", "une hauteur", "une médiane", "une médiatrice", "une bissectrice"),
    ("La droite qui joint un sommet au milieu du côté opposé est :", "une médiane", "une hauteur", "une médiatrice", "une bissectrice"),
    ("La droite perpendiculaire à un côté en son milieu est :", "une médiatrice", "une médiane", "une hauteur", "une bissectrice"),
    ("La demi-droite qui partage un angle du triangle en deux angles égaux est :", "une bissectrice", "une hauteur", "une médiane", "une médiatrice"),
    ("Les médiatrices d'un triangle se coupent au centre :", "du cercle circonscrit", "de gravité", "du cercle inscrit", "de l'orthocentre"),
    ("Les médianes d'un triangle se coupent :", "au centre de gravité", "au centre du cercle circonscrit", "à l'orthocentre", "jamais"),
    ("Les hauteurs d'un triangle se coupent :", "à l'orthocentre", "au centre de gravité", "au centre du cercle circonscrit", "jamais"),
    ("Les bissectrices d'un triangle se coupent au centre :", "du cercle inscrit", "du cercle circonscrit", "de gravité", "de l'orthocentre"),
])
fixed("geo", "Droite des milieux : la droite qui joint les milieux de deux côtés est parallèle au 3e côté et le segment mesure la moitié de ce côté ; la parallèle à un côté passant par le milieu d'un autre coupe le 3e en son milieu.", [
    ("Dans ABC, I milieu de [AB] et J milieu de [AC]. Alors (IJ) est :", "parallèle à (BC)", "perpendiculaire à (BC)", "confondue avec (BC)", "la médiatrice de [BC]"),
    ("Dans ABC, I et J milieux de [AB] et [AC], BC = 10 cm. Alors IJ =", "$5$ cm", "$10$ cm", "$20$ cm", "$2{,}5$ cm"),
    ("Dans ABC, I et J milieux de [AB] et [AC], IJ = 4 cm. Alors BC =", "$8$ cm", "$4$ cm", "$2$ cm", "$16$ cm"),
    ("Dans ABC, I milieu de [AB], la parallèle à (BC) passant par I coupe [AC] :", "en son milieu", "en A", "au tiers", "en C"),
    ("Le théorème de la droite des milieux permet de démontrer :", "que deux droites sont parallèles", "qu'un triangle est rectangle", "qu'un angle mesure 60°", "qu'un nombre est premier"),
    ("En joignant les milieux des côtés d'un triangle, on obtient un triangle dont les côtés mesurent :", "la moitié de ceux du grand", "le double", "le tiers", "autant"),
    ("Pour utiliser la droite des milieux, il faut connaître :", "les milieux de deux côtés", "un angle droit", "les trois angles", "l'aire"),
    ("Dans ABC, I et J milieux de [AB] et [AC]. Le périmètre de AIJ par rapport à celui de ABC est :", "la moitié", "le même", "le double", "le quart"),
])
fixed("geo", "Pythagore : si ABC est rectangle en A, alors BC² = AB² + AC². Réciproque : si BC² = AB² + AC², alors ABC est rectangle en A. Contraposée : si BC² ≠ AB² + AC², alors ABC n'est pas rectangle en A.", [
    ("Le théorème de Pythagore s'applique dans un triangle :", "rectangle", "équilatéral", "isocèle quelconque", "obtus"),
    ("La réciproque de Pythagore sert à démontrer qu'un triangle :", "est rectangle", "n'est pas rectangle", "est isocèle", "est équilatéral"),
    ("La contraposée de Pythagore sert à démontrer qu'un triangle :", "n'est pas rectangle", "est rectangle", "est isocèle", "a un angle de 60°"),
    ("Un triangle de côtés 3, 4 et 5 cm est :", "rectangle", "équilatéral", "non rectangle", "isocèle"),
    ("Un triangle de côtés 4, 5 et 6 cm :", "n'est pas rectangle car $36 \\neq 16 + 25$", "est rectangle", "est isocèle", "est impossible"),
    ("La contraposée de « s'il pleut, le sol est mouillé » est :", "« si le sol n'est pas mouillé, il ne pleut pas »", "« si le sol est mouillé, il pleut »", "« s'il ne pleut pas, le sol n'est pas mouillé »", "« il pleut toujours »"),
    ("La réciproque de « si un nombre est multiple de 4, il est pair » est :", "« si un nombre est pair, il est multiple de 4 » (fausse)", "« si un nombre n'est pas pair, il n'est pas multiple de 4 »", "« tout nombre est pair »", "« si un nombre est multiple de 4, il est impair »"),
    ("Une propriété et sa contraposée sont :", "toujours vraies ou fausses en même temps", "toujours contraires", "toujours fausses", "sans rapport"),
])
fixed("geo", "Un triangle est rectangle si et seulement s'il est inscrit dans un demi-cercle dont l'hypoténuse est le diamètre ; le centre du cercle circonscrit est le milieu de l'hypoténuse. Un quadrilatère dont les diagonales ont même milieu et même longueur est un rectangle.", [
    ("Si un triangle ABC est inscrit dans un cercle de diamètre [BC], alors il est :", "rectangle en A", "rectangle en B", "équilatéral", "isocèle en A obligatoirement"),
    ("Le centre du cercle circonscrit à un triangle rectangle est :", "le milieu de l'hypoténuse", "le sommet de l'angle droit", "le centre de gravité", "hors du triangle"),
    ("Dans ABC rectangle en A avec BC = 10 cm, le rayon du cercle circonscrit est :", "$5$ cm", "$10$ cm", "$20$ cm", "on ne peut pas savoir"),
    ("Dans ABC rectangle en A, M milieu de [BC] et BC = 8 cm. Alors AM =", "$4$ cm", "$8$ cm", "$2$ cm", "$16$ cm"),
    ("Pour construire un rectangle sans équerre, on peut tracer :", "deux diagonales de même longueur et de même milieu", "deux côtés parallèles quelconques", "un cercle et un triangle équilatéral", "une seule diagonale"),
    ("Un quadrilatère dont les diagonales ont le même milieu et la même longueur est :", "un rectangle", "un losange", "un trapèze", "un cerf-volant"),
    ("Si M est le milieu de [BC] et MA = MB = MC, alors le triangle ABC est :", "rectangle en A", "équilatéral", "isocèle en B", "rectangle en B"),
    ("Un angle inscrit dans un demi-cercle (qui intercepte un diamètre) mesure :", "$90°$", "$180°$", "$45°$", "$60°$"),
])

# ============================================================ DONNÉES ET PROBABILITÉS
def m_moypet(r):
    xs = [r.randrange(5, 20) for _ in range(r.randrange(3, 5))]
    s = sum(xs); n = len(xs)
    if s % n: xs[-1] += n - s % n; s = sum(xs)
    return (f"Quelle est la moyenne de la série {', '.join(map(str, xs))} ?", F(Fr(s, n)), [F(s), F(Fr(s, n) + 1), F(sorted(xs)[n // 2])] if sorted(xs)[n // 2] != Fr(s, n) else (f"Quelle est la moyenne de la série {', '.join(map(str, xs))} ?", F(Fr(s, n)), [F(s), F(Fr(s, n) + 1), F(Fr(s, n) - 1)])[2])
gen("ogd", "Moyenne = somme des valeurs ÷ nombre de valeurs.", m_moypet, 730)
def m_effmanq(r):
    vals = [r.randrange(2, 15) for _ in range(4)]; tot = sum(vals); i = r.randrange(4)
    shown = ", ".join("?" if j == i else str(v) for j, v in enumerate(vals))
    return (f"Les effectifs d'une enquête sont {shown} pour un total de {tot}. L'effectif manquant est :", F(vals[i]), [F(tot - sum(vals) + vals[i] + 1), F(tot), F(abs(vals[i] - 2)) if vals[i] != 2 else F(5)])
gen("ogd", "Effectif manquant = effectif total - somme des effectifs connus.", m_effmanq, 731)
def m_moypond(r):
    v = r.sample(range(8, 19), 3); w = [r.randrange(1, 5) for _ in v]
    s = sum(a * b for a, b in zip(v, w)); n = sum(w)
    tab = " ; ".join(f"note {a} : {b} élève{'s' if b > 1 else ''}" for a, b in zip(v, w))
    return (f"Notes d'un groupe ({tab}). La moyenne est :", F(round(Fr(s, n), 2)), [F(round(Fr(sum(v), 3), 2)), F(round(Fr(s, 3), 2)), F(round(Fr(s, n), 2) + 1)])
gen("ogd", "Moyenne pondérée = (somme des valeurs × leurs effectifs) ÷ effectif total.", m_moypond, 732)
def m_med(r):
    n = r.choice([5, 7, 6, 8]); xs = sorted(r.randrange(1, 30) for _ in range(n))
    med = Fr(xs[n // 2]) if n % 2 else Fr(xs[n // 2 - 1] + xs[n // 2], 2)
    shuf = xs[:]; r.shuffle(shuf)
    return (f"Quelle est la médiane de la série {', '.join(map(str, shuf))} ?", F(med), [F(shuf[n // 2]) if shuf[n // 2] != med else F(med + 1), F(Fr(sum(xs), n)) if Fr(sum(xs), n) != med else F(med + 2), F(xs[-1] - xs[0]) if xs[-1] - xs[0] != med else F(med - 1)])
gen("ogd", "Médiane : range la série dans l'ordre croissant ; c'est la valeur du milieu (ou la moyenne des deux valeurs du milieu si l'effectif est pair).", m_med, 733)
fixed("ogd", "Une valeur extrême (très grande ou très petite) modifie beaucoup la moyenne mais presque pas la médiane ; l'étendue mesure la dispersion.", [
    ("On ajoute une valeur très grande à une série. Qu'est-ce qui change le plus ?", "la moyenne", "la médiane", "rien", "l'effectif des autres valeurs"),
    ("Série : 10, 11, 12, 13, 100. La médiane est :", "$12$", "$29{,}2$", "$100$", "$90$"),
    ("Série : 10, 11, 12, 13, 100. La moyenne est :", "$29{,}2$", "$12$", "$100$", "$11$"),
    ("Pour décrire des salaires où quelques-uns sont très élevés, on préfère souvent :", "la médiane", "la moyenne", "l'étendue", "le maximum"),
    ("La médiane d'une série partage les valeurs en :", "deux groupes de même effectif", "deux groupes de même somme", "quatre groupes", "valeurs paires et impaires"),
    ("Deux classes ont la même moyenne. La classe d'étendue plus grande a des notes :", "plus dispersées", "plus élevées", "plus faibles", "identiques"),
    ("L'étendue de la série 4, 9, 15, 7, 12 est :", "$11$", "$15$", "$9$", "$47$"),
    ("La moitié des élèves d'une classe ont au moins la note médiane. C'est :", "vrai", "faux", "vrai seulement si la moyenne est 10", "impossible"),
])
fixed("ogd", "Avec un tableur : =MOYENNE(A1:A10) donne la moyenne, =MEDIANE(A1:A10) la médiane, =MAX(...) - MIN(...) l'étendue.", [
    ("Quelle formule de tableur calcule la moyenne des cellules A1 à A10 ?", "=MOYENNE(A1:A10)", "=SOMME(A1:A10)", "=MEDIANE(A1:A10)", "=A1+A10"),
    ("Quelle formule de tableur calcule la médiane de B2 à B20 ?", "=MEDIANE(B2:B20)", "=MOYENNE(B2:B20)", "=MAX(B2:B20)", "=B2:B20/2"),
    ("Quelle formule donne l'étendue des valeurs de C1 à C9 ?", "=MAX(C1:C9)-MIN(C1:C9)", "=MOYENNE(C1:C9)", "=SOMME(C1:C9)", "=MIN(C1:C9)-MAX(C1:C9)"),
    ("Dans un tableur, une formule commence toujours par :", "le signe =", "le signe +", "une lettre", "un nombre"),
    ("La formule =SOMME(A1:A5)/5 calcule :", "la moyenne de 5 valeurs", "la médiane", "l'étendue", "le maximum"),
    ("Dans un tableur, la cellule B3 se trouve :", "colonne B, ligne 3", "colonne 3, ligne B", "à la 3e feuille", "dans la formule"),
    ("Si on recopie vers le bas la formule =A1*2 écrite en B1, en B2 on obtient :", "=A2*2", "=A1*2", "=B1*2", "=A1*3"),
    ("La formule =NB(A1:A30) donne :", "le nombre de valeurs", "la somme des valeurs", "la moyenne", "la plus grande valeur"),
])
fixed("ogd", "Vocabulaire : l'univers Ω est l'ensemble des issues ; A ∩ B (« A et B »), A ∪ B (« A ou B »), Ā (contraire de A), ∅ (événement impossible).", [
    ("Avec un dé, l'univers est :", "$\\{1, 2, 3, 4, 5, 6\\}$", "$\\{1, 6\\}$", "$\\{0, 1\\}$", "$\\{6\\}$"),
    ("A = « obtenir un nombre pair », B = « obtenir plus de 4 ». $A \\cap B$ =", "$\\{6\\}$", "$\\{2, 4, 5, 6\\}$", "$\\{5, 6\\}$", "$\\varnothing$"),
    ("A = « obtenir un nombre pair », B = « obtenir plus de 4 ». $A \\cup B$ =", "$\\{2, 4, 5, 6\\}$", "$\\{6\\}$", "$\\{2, 4\\}$", "$\\{1, 2, 3, 4, 5, 6\\}$"),
    ("Le contraire de « obtenir un nombre pair » avec un dé est :", "« obtenir un nombre impair »", "« obtenir 6 »", "« obtenir 0 »", "« obtenir un nombre pair »"),
    ("L'ensemble vide $\\varnothing$ correspond à un événement :", "impossible", "certain", "probable", "contraire"),
    ("$A \\cap B$ se lit :", "« A et B »", "« A ou B »", "« non A »", "« A moins B »"),
    ("$A \\cup B$ se lit :", "« A ou B »", "« A et B »", "« non B »", "« A plus B »"),
    ("Si $P(A) = 0{,}3$, alors $P(\\bar{A})$ =", "$0{,}7$", "$0{,}3$", "$1{,}3$", "$-0{,}3$"),
])
fixed("ogd", "Pour une expérience à deux épreuves (deux pièces, une pièce et un dé, deux dés), on liste toutes les issues avec un tableau ou un arbre.", [
    ("On lance deux pièces. Combien y a-t-il d'issues ?", "$4$", "$2$", "$3$", "$8$"),
    ("On lance deux pièces. La probabilité d'obtenir deux piles est :", "$\\dfrac{1}{4}$", "$\\dfrac{1}{2}$", "$\\dfrac{1}{3}$", "$1$"),
    ("On lance deux pièces. La probabilité d'obtenir un pile et un face est :", "$\\dfrac{1}{2}$", "$\\dfrac{1}{4}$", "$\\dfrac{1}{3}$", "$\\dfrac{3}{4}$"),
    ("On lance une pièce et un dé. Combien y a-t-il d'issues ?", "$12$", "$8$", "$6$", "$2$"),
    ("On lance deux dés. Combien y a-t-il d'issues ?", "$36$", "$12$", "$6$", "$11$"),
    ("On lance deux dés. La probabilité d'obtenir un double 6 est :", "$\\dfrac{1}{36}$", "$\\dfrac{1}{6}$", "$\\dfrac{1}{12}$", "$\\dfrac{2}{36}$"),
    ("On lance deux dés et on additionne. La somme la plus probable est :", "$7$", "$12$", "$2$", "$6$"),
    ("On lance deux dés. La probabilité que la somme fasse 2 est :", "$\\dfrac{1}{36}$", "$\\dfrac{1}{11}$", "$\\dfrac{2}{36}$", "$\\dfrac{1}{6}$"),
])
fixed("ogd", "Les fréquences observées fluctuent d'une série d'expériences à l'autre ; plus on répète, plus elles se stabilisent près de la probabilité.", [
    ("Deux élèves lancent chacun 20 fois une pièce : l'un obtient 12 piles, l'autre 9. C'est :", "normal, c'est la fluctuation", "impossible", "la preuve d'une triche", "une erreur de calcul"),
    ("Avec 10 000 lancers d'un dé, la fréquence du 3 sera probablement :", "proche de $\\dfrac{1}{6}$", "égale à $0{,}5$", "égale à $0$", "très variable"),
    ("Le diagramme des fréquences de 1 000 lancers d'un dé ressemble :", "à 6 barres de hauteurs voisines", "à une seule barre", "à des barres très différentes", "à une courbe croissante"),
    ("Pour estimer une probabilité inconnue (punaise qui tombe sur la pointe), on :", "répète l'expérience un grand nombre de fois", "fait un seul essai", "devine", "calcule 1/2"),
    ("La fluctuation d'échantillonnage est :", "la variation des fréquences d'une série d'essais à l'autre", "une erreur de mesure", "la probabilité", "un calcul de moyenne"),
    ("Sur 50 lancers, une fréquence de pile de 0,46 est :", "tout à fait possible", "impossible", "anormale", "égale à la probabilité"),
    ("Si on augmente le nombre de lancers, les fréquences fluctuent :", "de moins en moins", "de plus en plus", "toujours autant", "jusqu'à 1"),
    ("On compare le diagramme des fréquences et celui des probabilités. Avec beaucoup d'essais, ils sont :", "proches", "opposés", "sans rapport", "identiques dès 5 essais"),
])

# ============================================================ PROPORTIONNALITÉ, FONCTIONS
def m_pc20(r):
    p = r.choice([5, 15, 20, 30, 40, 60, 75, 12, 35]); n = r.choice([20, 40, 60, 80, 120, 160, 200, 240, 300])
    v = Fr(p * n, 100)
    return (f"Calcule {p} % de {n}.", F(v), [F(v * 10), F(n - p), F(v / 10) if v / 10 != v else F(v + 1)])
gen("pfo", "p % de n = n × p ÷ 100 ; par exemple 20 % de 120 = 2 × 10 % = 2 × 12 = 24.", m_pc20, 740)
def m_gquot(r):
    k = r.randrange(3)
    if k == 0: dd = r.choice([Fr(1, 2), Fr(4, 5), Fr(6, 5), 2, Fr(5, 2), Fr(39, 5)]); V = r.randrange(2, 20) * 10; m = int(dd * V); return (f"Un objet de {m} g a un volume de {V} cm³. Sa masse volumique est :", M(f"{f(Fr(m, V))}\\text{{ g/cm}}^3"), [M(f"{f(Fr(V, m))}\\text{{ g/cm}}^3"), M(f"{m * V}\\text{{ g/cm}}^3"), M(f"{m - V if m != V else 1}\\text{{ g/cm}}^3")])
    if k == 1: L, t = r.randrange(2, 40) * 6, r.choice([2, 3, 4, 6]); return (f"Un robinet remplit {L} L en {t} min. Son débit est :", M(f"{L // t}\\text{{ L/min}}"), [M(f"{L * t}\\text{{ L/min}}"), M(f"{f(Fr(t, L))}\\text{{ L/min}}"), M(f"{L - t}\\text{{ L/min}}")])
    p, q = r.randrange(2, 20) * 3, r.choice([3, 6, 1.5]); return (f"{f(q)} kg de fromage coûtent {p} €. Le prix au kilogramme est :", M(f"{f(round(p / q, 2))}\\text{{ €/kg}}"), [M(f"{f(round(p * q, 2))}\\text{{ €/kg}}"), M(f"{f(round(q / p, 3))}\\text{{ €/kg}}"), M(f"{f(round(p - q, 2))}\\text{{ €/kg}}")])
gen("pfo", "Une grandeur quotient est le quotient de deux grandeurs : vitesse (km/h), masse volumique (g/cm³), débit (L/min), prix unitaire (€/kg).", m_gquot, 741)
def m_ratios(r):
    a, b = r.randrange(2, 9), r.randrange(2, 9)
    if a == b: b += 1
    k = r.randrange(2, 7)
    return (f"Dans une recette, le ratio farine : sucre est {a} : {b}. Avec {a * k * 50} g de farine, il faut :", M(f"{b * k * 50}\\text{{ g de sucre}}"), [M(f"{a * k * 50 + (b - a) * 50}\\text{{ g de sucre}}") if (b - a) * 50 != (b - a) * k * 50 else M(f"{b * k * 50 + 50}\\text{{ g de sucre}}"), M(f"{a * k * 50}\\text{{ g de sucre}}"), M(f"{b * 50}\\text{{ g de sucre}}")])
gen("pfo", "Deux quantités dans le ratio a : b : quand l'une est multipliée par k, l'autre aussi ; le quotient des deux reste a/b.", m_ratios, 742)
def m_4e(r):
    a, b = r.randrange(2, 15), r.randrange(2, 15); c = a * r.randrange(2, 6)
    return (f"$\\dfrac{{{a}}}{{{b}}} = \\dfrac{{{c}}}{{x}}$. Quelle est la valeur de $x$ ?", F(Fr(b * c, a)), [F(Fr(a * c, b)), F(c + b - a), F(Fr(a * b, c))])
gen("pfo", "Quatrième proportionnelle : si a/b = c/x, alors x = b × c ÷ a (produit en croix).", m_4e, 743)
def m_coefmul(r):
    p = r.choice([5, 10, 12, 15, 20, 25, 30, 40, 50]); s = r.choice(["aug", "dim"])
    c = Fr(100 + p, 100) if s == "aug" else Fr(100 - p, 100)
    k = r.randrange(2)
    if k == 0: return (f"{'Augmenter' if s == 'aug' else 'Diminuer'} un prix de {p} % revient à le multiplier par :", F(c), [F(Fr(p, 100)), F(Fr(100 - p, 100) if s == "aug" else Fr(100 + p, 100)), F(1 + p) if s == "aug" else F(Fr(p, 10))])
    n = r.choice([40, 60, 80, 120, 200, 250]); return (f"Un article à {n} € {'augmente' if s == 'aug' else 'baisse'} de {p} %. Son nouveau prix est :", M(f"{f(n * c)}\\text{{ €}}"), [M(f"{f(n * Fr(p, 100))}\\text{{ €}}"), M(f"{f(n + p if s == 'aug' else n - p)}\\text{{ €}}"), M(f"{f(n * (Fr(100 - p, 100) if s == 'aug' else Fr(100 + p, 100)))}\\text{{ €}}")])
gen("pfo", "Augmenter de p % = multiplier par 1 + p/100 ; diminuer de p % = multiplier par 1 - p/100 (coefficient multiplicateur).", m_coefmul, 744)
def m_partage(r):
    a, b, c = r.randrange(1, 5), r.randrange(1, 5), r.randrange(1, 5); k = r.randrange(5, 40); tot = (a + b + c) * k
    return (f"On partage {tot} € entre trois personnes proportionnellement à {a}, {b} et {c}. La première reçoit :", M(f"{a * k}\\text{{ €}}"), [M(f"{tot // 3 if tot % 3 == 0 and tot // 3 != a * k else a * k + k}\\text{{ €}}"), M(f"{b * k}\\text{{ €}}") if b != a else M(f"{(a + 1) * k}\\text{{ €}}"), M(f"{tot - a * k}\\text{{ €}}")])
gen("pfo", "Partage proportionnel à a, b, c : on fait a + b + c parts égales, puis chacun en reçoit autant que son nombre.", m_partage, 745)
def m_progcalc(r):
    a, b, c = r.randrange(2, 6), r.randrange(1, 10), r.randrange(2, 5); x = r.randrange(-5, 10); k = r.randrange(3)
    if k == 0: return (f"Programme : « choisir un nombre, le multiplier par {a}, ajouter {b}, multiplier par {c} ». Avec {x}, on obtient :", F((a * x + b) * c), [F(a * x + b * c), F((a + b) * c * x), F(a * (x + b) * c)])
    if k == 1: return (f"Programme : « choisir x, le multiplier par {a}, ajouter {b}, multiplier par {c} ». Le résultat s'écrit :", M(f"{c}({a}x + {b})"), [M(f"{a}x + {b} \\times {c}"), M(f"{c}{a}x + {b}"), M(f"{a}(x + {b}){c}")])
    y = (a * x + b) * c; return (f"Programme : « choisir un nombre, le multiplier par {a}, ajouter {b}, multiplier par {c} ». On obtient {y}. Le nombre de départ était :", F(x), [F(Fr(y - b, a * c)) if Fr(y - b, a * c) != x else F(x + 1), F(Fr(y, a * c)) if Fr(y, a * c) != x else F(x + 2), F(y - b - c - a)])
gen("pfo", "Un programme de calcul s'applique étape par étape ; pour retrouver le nombre de départ, on remonte en faisant les opérations inverses dans l'ordre inverse.", m_progcalc, 746)
fixed("pfo", "Une formule exprime une grandeur en fonction d'une autre ; son graphique place la grandeur choisie en abscisse et la grandeur qui en dépend en ordonnée.", [
    ("Le prix $P$ de $n$ places de cinéma à 8 € s'écrit :", "$P = 8n$", "$P = n + 8$", "$n = 8P$", "$P = \\dfrac{n}{8}$"),
    ("Le périmètre $P$ d'un cercle de rayon $r$ s'écrit :", "$P = 2\\pi r$", "$P = \\pi r^2$", "$P = 2r$", "$P = \\pi + r$"),
    ("L'aire $A$ d'un carré de côté $c$ s'écrit :", "$A = c^2$", "$A = 4c$", "$A = 2c$", "$A = c + 4$"),
    ("Dans la formule $d = 60t$ (distance en km, temps en h), si $t = 2{,}5$ alors $d$ =", "$150$ km", "$62{,}5$ km", "$24$ km", "$600$ km"),
    ("Pour tracer le graphique de $d$ en fonction de $t$, on place $t$ :", "sur l'axe horizontal", "sur l'axe vertical", "dans la légende", "sur les deux axes"),
    ("Une location coûte 20 € plus 0,5 € par km. Le prix pour $x$ km est :", "$20 + 0{,}5x$", "$20{,}5x$", "$0{,}5 + 20x$", "$20x$"),
    ("Le graphique de « l'aire du carré en fonction du côté » est :", "une courbe qui n'est pas une droite", "une droite passant par l'origine", "une droite horizontale", "un cercle"),
    ("Dans « la température en fonction de l'altitude », la grandeur qui dépend de l'autre est :", "la température", "l'altitude", "aucune", "les deux"),
])

# ============================================================ LA PENSÉE INFORMATIQUE
def m_condtest(r):
    a = r.randrange(5, 20); x = r.randrange(0, 30); k = r.randrange(2)
    if k == 0: return (f"« Si x < {a} alors mettre y à 1, sinon mettre y à 2. » Pour x = {x}, y vaut :", F(1 if x < a else 2), [F(2 if x < a else 1), F(x), F(0)])
    b = r.randrange(a + 1, a + 15); return (f"« Si x > {a} et x < {b} alors dire oui, sinon dire non. » Pour x = {x}, le lutin dit :", "oui" if a < x < b else "non", ["non" if a < x < b else "oui", str(x), "rien"])
gen("inf", "Une condition est vraie ou fausse ; « et » exige que les deux conditions soient vraies, « ou » qu'au moins une le soit.", m_condtest, 750)
def m_var(r):
    a = r.randrange(1, 10); b = r.randrange(1, 6); n = r.randrange(2, 6); k = r.randrange(2)
    if k == 0: return (f"« Mettre s à {a} ; répéter {n} fois : mettre s à s × {b} ». À la fin, s vaut :", F(a * b ** n), [F(a * b * n), F(a + b * n), F(a * b ** (n - 1))])
    return (f"« Mettre a à {a} ; mettre b à {b} ; mettre a à a + b ; mettre b à a - b ». À la fin, b vaut :", F(a), [F(b), F(a + b), F(a - b) if a - b not in (a, b) else F(a + 2 * b)])
gen("inf", "Une variable est une case mémoire : « mettre a à a + b » calcule a + b avec les valeurs actuelles, puis range le résultat dans a.", m_var, 751)
fixed("inf", "Pour écrire un programme, on part du but à atteindre, on choisit les variables utiles, puis on enchaîne entrées, calculs (boucles, conditions) et sorties.", [
    ("Pour qu'un programme dise si un nombre est pair, on utilise :", "une condition sur le reste de la division par 2", "une boucle infinie", "un seul bloc « avancer »", "un dessin"),
    ("Pour faire compter un lutin de 1 à 10, on utilise :", "une variable et une boucle", "seulement une condition", "aucun bloc", "un bloc « tourner »"),
    ("Pour arrêter un jeu quand le score dépasse 100, on utilise :", "« répéter jusqu'à score > 100 »", "« répéter 100 fois »", "« si score = 0 »", "« tourner de 100 »"),
    ("Un programme demande l'âge et dit « mineur » ou « majeur ». Il faut :", "une entrée et une instruction conditionnelle", "seulement une boucle", "deux boucles", "aucune variable"),
    ("Pour modifier un programme qui dessine un carré en un programme qui dessine un hexagone, on change :", "le nombre de répétitions (6) et l'angle (60°)", "seulement la couleur", "seulement la longueur", "rien"),
    ("Un programme affiche les multiples de 3 jusqu'à 30 ; pour les multiples de 5, on change :", "le pas de 3 en 5", "la limite 30", "le bloc « dire »", "rien"),
    ("« Répéter jusqu'à » est une boucle :", "conditionnelle (on ne connaît pas toujours le nombre de tours)", "qui tourne exactement 10 fois", "qui ne s'arrête jamais", "sans instructions"),
    ("Pour qu'un programme calcule la moyenne de 3 notes, il faut :", "lire les 3 notes, les additionner, diviser par 3", "multiplier les notes", "dire « 3 »", "répéter 100 fois"),
])
