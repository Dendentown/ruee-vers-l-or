# Compléments 3ème (programme du cycle 4, BO n°10 du 5 mars 2026) : un type de questions par point du programme non couvert.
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

def FR(x):
    x = Fr(x)
    return F(x) if x.denominator == 1 else (M(r"-\dfrac{%d}{%d}" % (-x.numerator, x.denominator)) if x < 0 else fr(x.numerator, x.denominator))
# ============================================================ NOMBRES ET CALCULS
def m_opfr(r):
    a, b = Fr(r.randrange(1, 9), r.randrange(2, 9)), Fr(r.randrange(1, 9), r.randrange(2, 9)); op = r.choice(["+", "-", "\\times", "\\div"])
    v = a + b if op == "+" else a - b if op == "-" else a * b if op == "\\times" else a / b
    w = [Fr(a.numerator + b.numerator, a.denominator + b.denominator), a * b if op != "\\times" else a / b, a + b if op != "+" else a - b]
    return (f"Calcule $\\dfrac{{{a.numerator}}}{{{a.denominator}}} {op} \\dfrac{{{b.numerator}}}{{{b.denominator}}}$.", FR(v), [FR(x) for x in w] + [FR(v + 1)])
gen("num", "Addition et soustraction : même dénominateur. Multiplication : numérateurs entre eux, dénominateurs entre eux. Division : multiplier par l'inverse.", m_opfr, 801)
def m_pbfr3(r):
    tot = r.choice([60, 90, 120, 180, 240]); a = Fr(1, r.choice([3, 4, 5])); b = Fr(1, r.choice([2, 3, 4]))
    reste = 1 - a - b * (1 - a)
    return (f"On dépense {fr(a.numerator, a.denominator)} de son argent, puis {fr(b.numerator, b.denominator)} de ce qui reste. Quelle fraction de l'argent de départ reste-t-il ?", FR(reste), [FR(1 - a - b), FR(a * b), FR(1 - b)])
gen("num", "« b de ce qui reste » : le reste vaut 1 - a, on en dépense b × (1 - a) ; ce qui reste finalement = 1 - a - b(1 - a).", m_pbfr3, 802)
def m_puiss3(r):
    a = r.choice([2, 3, 5, 10, "x"]); m, n = r.randrange(-4, 8), r.randrange(-4, 8); k = r.randrange(3)
    if k == 0: return (f"Écris ${a}^{{{m}}} \\times {a}^{{{n}}}$ sous la forme ${a}^p$.", M(f"{a}^{{{m + n}}}"), [M(f"{a}^{{{m * n}}}"), M(f"{a}^{{{m - n}}}") if m - n != m + n else M(f"{a}^{{{m + n + 2}}}"), M(f"{a}^{{{abs(m) + abs(n)}}}") if abs(m) + abs(n) != m + n else M(f"{a}^{{{m + n - 1}}}")])
    if k == 1: return (f"Écris $\\dfrac{{{a}^{{{m}}}}}{{{a}^{{{n}}}}}$ sous la forme ${a}^p$.", M(f"{a}^{{{m - n}}}"), [M(f"{a}^{{{m + n}}}") if m + n != m - n else M(f"{a}^{{{m - n + 1}}}"), M(f"{a}^{{{n - m}}}") if n != m else M(f"{a}^{{1}}"), M(f"{a}^{{{f(Fr(m, n)) if n else m}}}") if (n and Fr(m, n) != m - n) else M(f"{a}^{{{m - n - 2}}}")])
    e = r.randrange(2, 5); return (f"Que vaut $({a}^{{{m}}})^{{{e}}}$ ?", M(f"{a}^{{{m * e}}}"), [M(f"{a}^{{{m + e}}}") if m + e != m * e else M(f"{a}^{{{m * e + 1}}}"), M(f"{a}^{{{m ** e if abs(m ** e) < 1000 else m - e}}}") if m ** e != m * e else M(f"{a}^{{{m - e}}}"), M(f"{e * (a if isinstance(a, int) else 1)}^{{{m}}}") if isinstance(a, int) else M(f"{e}x^{{{m}}}")])
gen("num", "aᵐ × aⁿ = aᵐ⁺ⁿ ; aᵐ ÷ aⁿ = aᵐ⁻ⁿ ; (aᵐ)ⁿ = aᵐˣⁿ ; a⁻ⁿ = 1/aⁿ.", m_puiss3, 803)
def m_scipb(r):
    k = r.randrange(3)
    if k == 0: a = Fr(r.randrange(11, 99), 10); e = r.randrange(3, 9); return (f"Quelle est l'écriture scientifique de ${f(a * 10 ** e)}$ ?", M(f"{f(a)} \\times 10^{{{e}}}"), [M(f"{f(a * 10)} \\times 10^{{{e - 1}}}"), M(f"{f(a)} \\times 10^{{{e + 1}}}"), M(f"{f(a / 10)} \\times 10^{{{e + 1}}}")])
    if k == 1: a = Fr(r.randrange(11, 99), 10); e = r.randrange(2, 7); return (f"Quelle est l'écriture scientifique de ${f(a / 10 ** e)}$ ?", M(f"{f(a)} \\times 10^{{{-e}}}"), [M(f"{f(a)} \\times 10^{{{e}}}"), M(f"{f(a * 10)} \\times 10^{{{-e - 1}}}"), M(f"{f(a)} \\times 10^{{{-e + 1}}}")])
    return (r.choice(["La distance Terre-Soleil vaut environ 150 millions de km, soit :", "Environ 150 000 000 km séparent la Terre du Soleil, soit :"]), M("1{,}5 \\times 10^{8}\\text{ km}"), [M("1{,}5 \\times 10^{6}\\text{ km}"), M("15 \\times 10^{8}\\text{ km}"), M("1{,}5 \\times 10^{9}\\text{ km}")])
gen("num", "Écriture scientifique : a × 10ⁿ avec 1 ≤ a < 10. Compte de combien de rangs la virgule se déplace (vers la gauche : n positif ; vers la droite : n négatif).", m_scipb, 804)
def m_racpb(r):
    n = r.randrange(2, 13); k = r.randrange(2)
    if k == 0: return (f"Un carré a une aire de {n * n} m². Son côté mesure :", M(f"{n}\\text{{ m}}"), [M(f"{n * n // 4 if n * n % 4 == 0 else n * n // 2}\\text{{ m}}") if n * n // 4 != n else M(f"{n + 1}\\text{{ m}}"), M(f"{2 * n}\\text{{ m}}"), M(f"{n * n // 2}\\text{{ m}}") if n * n // 2 != n else M(f"{n + 2}\\text{{ m}}")])
    m = r.choice([2, 3, 5, 7, 10]); return (f"Un carré a une aire de {m} cm². Son côté mesure exactement :", M(f"\\sqrt{{{m}}}\\text{{ cm}}"), [M(f"{f(Fr(m, 2))}\\text{{ cm}}"), M(f"{m * m}\\text{{ cm}}"), M(f"{f(Fr(m, 4))}\\text{{ cm}}")])
gen("num", "Le côté d'un carré d'aire A vaut √A ; graphiquement, les solutions de x² = a sont les abscisses des points de la parabole y = x² à la hauteur a.", m_racpb, 805)
def m_dencom(r):
    a, b = r.choice([(4, 6), (6, 8), (10, 15), (12, 18), (6, 9), (8, 12), (9, 12), (14, 21), (15, 20)])
    l = a * b // math.gcd(a, b)
    return (f"Quel est le plus petit dénominateur commun à $\\dfrac{{1}}{{{a}}}$ et $\\dfrac{{1}}{{{b}}}$ ?", F(l), [F(a * b) if a * b != l else F(l * 2), F(a + b), F(math.gcd(a, b))])
gen("num", "Le plus petit dénominateur commun est le plus petit multiple commun des deux dénominateurs (pas forcément leur produit).", m_dencom, 806)
def m_crit(r):
    d = r.choice([2, 3, 5, 9]); good = r.randrange(100, 9999) // d * d
    bad = [x for x in (r.randrange(100, 9999) for _ in range(50)) if x % d][:3]
    return (f"Lequel de ces nombres est divisible par {d} ?", F(good), [F(b) for b in bad])
gen("num", "Divisible par 2 : chiffre des unités pair ; par 5 : 0 ou 5 ; par 3 (ou 9) : la somme des chiffres est divisible par 3 (ou 9).", m_crit, 807)
def m_simplit(r):
    a, b, c, d = r.randrange(1, 9), r.randrange(1, 9), r.randrange(1, 9), r.randrange(1, 9)
    return (f"Réduis ${a}x + {b} + {c}x - {d}$.", M(f"{a + c}x {'+' if b - d >= 0 else '-'} {abs(b - d)}"), [M(f"{a + c}x {'+' if b + d >= 0 else '-'} {b + d}"), M(f"{a + b + c - d}x"), M(f"{a * c}x {'+' if b - d >= 0 else '-'} {abs(b - d)}")])
gen("num", "Réduire : on regroupe les termes en x entre eux et les nombres entre eux.", m_simplit, 808)
fixed("num", "La nature d'une expression est donnée par la dernière opération à effectuer : (x + 1)(x - 2) est un produit, x² + 3x est une somme.", [
    ("$(x + 1)(x - 2)$ est :", "un produit", "une somme", "une différence", "un quotient"),
    ("$x^2 + 3x$ est :", "une somme", "un produit", "un carré", "un quotient"),
    ("$3(x + 2)^2$ est :", "un produit", "une somme", "une différence", "une puissance seulement"),
    ("$(2x - 1)^2 - 4$ est :", "une différence", "un produit", "un carré", "une somme de produits"),
    ("$x(x + 5)$ est :", "un produit", "une somme", "une différence", "un quotient"),
    ("$5 - (x + 1)(x + 2)$ est :", "une différence", "un produit", "un quotient", "une somme de carrés"),
    ("Pour résoudre une équation produit nul, l'expression doit être :", "un produit", "une somme", "une différence", "un quotient"),
    ("$\\dfrac{x + 1}{3}$ est :", "un quotient", "une somme", "un produit", "une différence"),
])
fixed("num", "Un nombre pair s'écrit 2n, un nombre impair 2n + 1 (n entier) ; l'opposé de a - b + c est -a + b - c.", [
    ("Un nombre pair s'écrit :", "$2n$", "$2n + 1$", "$n + 2$", "$n^2$"),
    ("Un nombre impair s'écrit :", "$2n + 1$", "$2n$", "$n + 1$", "$3n$"),
    ("Le nombre pair qui suit $2n$ est :", "$2n + 2$", "$2n + 1$", "$2(n + 2)$", "$4n$"),
    ("L'opposé de $3x - 5$ est :", "$-3x + 5$", "$-3x - 5$", "$3x + 5$", "$5x - 3$"),
    ("L'opposé de $-x^2 + 2x - 1$ est :", "$x^2 - 2x + 1$", "$-x^2 - 2x + 1$", "$x^2 + 2x - 1$", "$-x^2 + 2x + 1$"),
    ("$-(2x + 7)$ =", "$-2x - 7$", "$-2x + 7$", "$2x - 7$", "$2x + 7$"),
    ("$5 - (x - 3)$ =", "$8 - x$", "$2 - x$", "$2 + x$", "$8 + x$"),
    ("La somme de deux nombres impairs $2n + 1$ et $2p + 1$ est :", "paire", "impaire", "nulle", "un multiple de 3"),
])
def m_simpq(r):
    a, b, k = r.randrange(2, 9), r.randrange(2, 9), r.choice(["x", "a", "(x + 1)"])
    if a == b: b += 1
    g = math.gcd(a, b)
    return (f"Simplifie $\\dfrac{{{a * 3} {k}}}{{{b * 3} {k}}}$ (pour les valeurs où le dénominateur n'est pas nul).", FR(Fr(a, b)), [FR(Fr(a * 3, b)), FR(Fr(a + 3, b + 3)), M(f"\\dfrac{{{a}{k}}}{{{b}}}")])
gen("num", "On peut simplifier un quotient par un facteur commun au numérateur et au dénominateur (un facteur, pas un terme d'une somme).", m_simpq, 809)
def m_idrem(r):
    a = r.randrange(1, 10); k = r.randrange(3); c = r.choice([1, 2, 3])
    cx = f"{c}x" if c > 1 else "x"
    if k == 0: return (f"Développe $({cx} + {a})^2$.", M(f"{c * c if c > 1 else ''}x^2 + {2 * a * c}x + {a * a}"), [M(f"{c * c if c > 1 else ''}x^2 + {a * a}"), M(f"{c * c if c > 1 else ''}x^2 + {a * c}x + {a * a}"), M(f"{c if c > 1 else ''}x^2 + {2 * a}x + {2 * a}")])
    if k == 1: return (f"Développe $({cx} - {a})^2$.", M(f"{c * c if c > 1 else ''}x^2 - {2 * a * c}x + {a * a}"), [M(f"{c * c if c > 1 else ''}x^2 - {a * a}"), M(f"{c * c if c > 1 else ''}x^2 + {2 * a * c}x - {a * a}"), M(f"{c * c if c > 1 else ''}x^2 - {2 * a * c}x - {a * a}")])
    return (f"Factorise $x^2 + {2 * a}x + {a * a}$.", M(f"(x + {a})^2"), [M(f"(x + {2 * a})^2"), M(f"(x + {a})(x - {a})"), M(f"x(x + {2 * a + a * a})")])
gen("num", "Identités remarquables : (a + b)² = a² + 2ab + b² ; (a - b)² = a² - 2ab + b² ; (a + b)(a - b) = a² - b².", m_idrem, 810)
fixed("num", "Raisonnement par analyse-synthèse : on suppose qu'une solution existe pour trouver sa valeur possible (analyse), puis on vérifie qu'elle convient (synthèse).", [
    ("Dans l'analyse, on suppose que :", "le problème a une solution et on cherche ce qu'elle vaut", "le problème n'a pas de solution", "la réponse est 0", "x est négatif"),
    ("Dans la synthèse, on :", "vérifie que la valeur trouvée convient vraiment", "suppose une solution", "dessine un graphique", "change d'équation"),
    ("En résolvant $\\sqrt{x} = -2$, l'analyse donne $x = 4$. La synthèse montre que :", "4 ne convient pas, il n'y a pas de solution", "4 est solution", "-4 est solution", "toutes les valeurs conviennent"),
    ("Pourquoi faut-il faire la synthèse ?", "certaines étapes de l'analyse peuvent ajouter des solutions fausses", "pour aller plus vite", "parce que c'est la règle sans raison", "pour changer le résultat"),
    ("On cherche un nombre dont le double augmenté de 3 vaut 11. L'analyse donne :", "$x = 4$", "$x = 7$", "$x = 5{,}5$", "$x = 8$"),
    ("Vérifier que 4 convient pour « le double augmenté de 3 vaut 11 » :", "$2 \\times 4 + 3 = 11$, donc oui", "$4 + 3 = 7$, donc non", "$4 \\times 3 = 12$, donc non", "on ne peut pas vérifier"),
    ("L'analyse-synthèse permet de prouver que la solution :", "existe et est unique (quand l'analyse en donne une seule qui convient)", "est toujours positive", "est toujours entière", "n'existe jamais"),
    ("Un nombre élevé au carré donne 9. L'analyse donne :", "$3$ ou $-3$", "$3$ seulement", "$4{,}5$", "$81$"),
])

# ============================================================ ESPACE ET GÉOMÉTRIE
def m_rep3(r):
    x, y = r.randrange(-8, 9), r.randrange(-8, 9)
    if x == 0: x = -4
    if y == 0: y = 3
    return (f"Le point M a pour abscisse ${x}$ et pour ordonnée ${y}$. Quelles sont ses coordonnées ?", M(f"({x}\\,;\\,{y})"), [M(f"({y}\\,;\\,{x})"), M(f"({-x}\\,;\\,{y})"), M(f"({x}\\,;\\,{-y})")])
gen("geo", "Les coordonnées s'écrivent (abscisse ; ordonnée) : d'abord la lecture sur l'axe horizontal, puis sur l'axe vertical.", m_rep3, 820)
fixed("geo", "Pyramide : base polygonale, faces latérales triangulaires ; son patron comprend la base et autant de triangles que de côtés de la base.", [
    ("Les faces latérales d'une pyramide sont des :", "triangles", "rectangles", "carrés", "disques"),
    ("Le patron d'une pyramide à base carrée comprend :", "1 carré et 4 triangles", "6 carrés", "2 carrés et 4 rectangles", "1 disque et 1 secteur"),
    ("Une pyramide à base pentagonale a combien de faces latérales ?", "$5$", "$6$", "$4$", "$10$"),
    ("Une pyramide régulière à base carrée a des faces latérales :", "isocèles, toutes identiques", "rectangles", "équilatérales obligatoirement", "de formes différentes"),
    ("Combien de sommets a une pyramide à base carrée ?", "$5$", "$4$", "$8$", "$6$"),
    ("Volume d'une pyramide de base 30 cm² et de hauteur 10 cm :", "$100\\text{ cm}^3$", "$300\\text{ cm}^3$", "$150\\text{ cm}^3$", "$40\\text{ cm}^3$"),
    ("Volume d'un cône de rayon 3 cm et de hauteur 5 cm :", "$15\\pi\\text{ cm}^3$", "$45\\pi\\text{ cm}^3$", "$30\\pi\\text{ cm}^3$", "$5\\pi\\text{ cm}^3$"),
    ("Le tétraèdre est une pyramide dont la base est :", "un triangle", "un carré", "un pentagone", "un disque"),
])
fixed("geo", "La sphère de centre O et de rayon r est l'ensemble des points à la distance r de O ; la boule contient aussi ses points intérieurs. Un grand cercle a même centre et même rayon que la sphère.", [
    ("La sphère de centre O et de rayon 5 cm est formée des points :", "situés à 5 cm exactement de O", "situés à moins de 5 cm de O", "situés à 10 cm de O", "d'un disque"),
    ("La boule de centre O et de rayon 5 cm est formée des points :", "situés à 5 cm ou moins de O", "situés à 5 cm exactement", "situés à plus de 5 cm", "de la surface seulement"),
    ("Un grand cercle d'une sphère a pour centre :", "le centre de la sphère", "un point de la sphère", "le pôle Nord", "un point extérieur"),
    ("Sur la Terre, l'équateur est :", "un grand cercle", "un petit cercle", "un diamètre", "un rayon"),
    ("Un diamètre d'une sphère de rayon 6 cm mesure :", "$12$ cm", "$6$ cm", "$3$ cm", "$36$ cm"),
    ("Volume d'une boule de rayon 3 cm :", "$36\\pi\\text{ cm}^3$", "$12\\pi\\text{ cm}^3$", "$27\\pi\\text{ cm}^3$", "$9\\pi\\text{ cm}^3$"),
    ("Volume d'une boule de rayon $r$ :", "$\\dfrac{4}{3}\\pi r^3$", "$4\\pi r^2$", "$\\pi r^2$", "$\\dfrac{1}{3}\\pi r^2$"),
    ("Aire d'une sphère de rayon $r$ :", "$4\\pi r^2$", "$\\dfrac{4}{3}\\pi r^3$", "$2\\pi r$", "$\\pi r^2$"),
])
fixed("geo", "Sections : un pavé coupé par un plan parallèle à une face donne un rectangle ; un cylindre coupé parallèlement à sa base donne un disque ; une boule coupée par un plan donne un disque.", [
    ("La section d'un pavé par un plan parallèle à une face est :", "un rectangle de mêmes dimensions que la face", "un triangle", "un disque", "un trapèze"),
    ("La section d'un cylindre par un plan parallèle à sa base est :", "un disque de même rayon", "un rectangle", "une ellipse quelconque", "un triangle"),
    ("La section d'un cylindre par un plan parallèle à son axe est :", "un rectangle", "un disque", "un cercle", "un triangle"),
    ("La section d'une boule par un plan est :", "un disque", "un carré", "un rectangle", "un triangle"),
    ("La section d'une sphère par un plan passant par son centre est :", "un grand cercle", "un point", "un petit cercle quelconque", "un segment"),
    ("La section d'un pavé par un plan parallèle à une arête est :", "un rectangle", "un disque", "un triangle", "un cercle"),
    ("Une boule de rayon 5 cm est coupée à 3 cm du centre. Le rayon de la section vaut :", "$4$ cm", "$2$ cm", "$8$ cm", "$5$ cm"),
    ("La section d'un cube par un plan parallèle à une face est :", "un carré", "un rectangle non carré", "un triangle", "un hexagone"),
])
fixed("geo", "Thalès : si (BM) et (CN) sont parallèles… ; réciproque : si les rapports AM/AB et AN/AC sont égaux (points dans le même ordre), alors (MN) // (BC) ; contraposée : si les rapports sont différents, les droites ne sont pas parallèles.", [
    ("Pour démontrer que deux droites ne sont pas parallèles, on utilise :", "la contraposée du théorème de Thalès", "la réciproque de Thalès", "le théorème de Pythagore", "la droite des milieux"),
    ("Pour démontrer que deux droites sont parallèles avec des longueurs, on utilise :", "la réciproque du théorème de Thalès", "la contraposée de Thalès", "la contraposée de Pythagore", "le cosinus"),
    ("A, M, B alignés et A, N, C alignés dans le même ordre ; AM/AB = 0,4 et AN/AC = 0,4. Alors :", "(MN) et (BC) sont parallèles", "(MN) et (BC) sont sécantes", "ABC est rectangle", "on ne peut rien dire"),
    ("AM/AB = 0,4 et AN/AC = 0,5. Alors :", "(MN) et (BC) ne sont pas parallèles", "(MN) // (BC)", "M est le milieu de [AB]", "ABC est isocèle"),
    ("Le théorème de Thalès permet de calculer :", "des longueurs", "des angles uniquement", "des aires uniquement", "des probabilités"),
    ("Dans une configuration de Thalès avec AM = 3, AB = 9 et AN = 2, on trouve AC =", "$6$", "$4{,}5$", "$13{,}5$", "$8$"),
    ("Une configuration « papillon » de Thalès a ses deux triangles :", "opposés par un sommet commun", "superposés", "rectangles", "équilatéraux"),
    ("Pour la réciproque de Thalès, il faut aussi vérifier que les points sont :", "alignés dans le même ordre", "sur un cercle", "à égale distance", "confondus"),
])
def m_cos(r):
    a = r.choice([30, 45, 60]); h = r.randrange(2, 20) * 2
    val = {30: "\\dfrac{\\sqrt{3}}{2}", 45: "\\dfrac{\\sqrt{2}}{2}", 60: "\\dfrac{1}{2}"}
    k = r.randrange(2)
    if k == 0: return (f"Dans un triangle rectangle, l'hypoténuse mesure {h} cm et un angle aigu mesure 60°. Le côté adjacent à cet angle mesure :", M(f"{h // 2}\\text{{ cm}}"), [M(f"{h * 2}\\text{{ cm}}"), M(f"{h}\\text{{ cm}}"), M(f"{h // 4 if h % 4 == 0 else h + 1}\\text{{ cm}}")])
    return ("Dans un triangle rectangle, cos(angle) =", "côté adjacent ÷ hypoténuse", ["côté opposé ÷ hypoténuse", "côté opposé ÷ côté adjacent", "hypoténuse ÷ côté adjacent"])
gen("geo", "Dans un triangle rectangle : cos = adjacent ÷ hypoténuse ; sin = opposé ÷ hypoténuse ; tan = opposé ÷ adjacent (moyen mnémotechnique : CAH SOH TOA).", m_cos, 821)
fixed("geo", "Un vecteur est défini par une direction, un sens et une longueur. Deux vecteurs égaux : ABDC est un parallélogramme. Le vecteur nul est AA ; l'opposé de AB est BA.", [
    ("Le vecteur $\\overrightarrow{AB}$ est caractérisé par :", "une direction, un sens et une longueur", "un point seulement", "un angle", "une aire"),
    ("$\\overrightarrow{AB} = \\overrightarrow{CD}$ signifie que :", "ABDC est un parallélogramme", "ABCD est un carré", "A = C", "AB = 2CD"),
    ("Le vecteur $\\overrightarrow{AA}$ est :", "le vecteur nul", "un vecteur unitaire", "l'opposé de lui-même seulement", "impossible"),
    ("L'opposé du vecteur $\\overrightarrow{AB}$ est :", "$\\overrightarrow{BA}$", "$\\overrightarrow{AB}$", "$\\overrightarrow{AA}$", "$2\\overrightarrow{AB}$"),
    ("Si M est le milieu de [AB], alors :", "$\\overrightarrow{AM} = \\overrightarrow{MB}$", "$\\overrightarrow{AM} = \\overrightarrow{BM}$", "$\\overrightarrow{AB} = \\overrightarrow{MA}$", "$\\overrightarrow{AM} = \\overrightarrow{AB}$"),
    ("ABCD est un parallélogramme. Alors $\\overrightarrow{AB}$ =", "$\\overrightarrow{DC}$", "$\\overrightarrow{CD}$", "$\\overrightarrow{AC}$", "$\\overrightarrow{BC}$"),
    ("La translation qui transforme A en B est la translation de vecteur :", "$\\overrightarrow{AB}$", "$\\overrightarrow{BA}$", "$\\overrightarrow{AA}$", "$\\overrightarrow{OB}$"),
    ("Deux vecteurs opposés ont :", "la même direction, la même longueur et des sens contraires", "le même sens", "des directions perpendiculaires", "des longueurs différentes"),
])
fixed("geo", "Relation de Chasles : AB + BC = AC (en vecteurs). Enchaîner la translation de vecteur u puis celle de vecteur v revient à la translation de vecteur u + v.", [
    ("D'après la relation de Chasles, $\\overrightarrow{AB} + \\overrightarrow{BC}$ =", "$\\overrightarrow{AC}$", "$\\overrightarrow{CA}$", "$\\overrightarrow{BA}$", "$\\overrightarrow{AB}$"),
    ("$\\overrightarrow{MN} + \\overrightarrow{NP} + \\overrightarrow{PQ}$ =", "$\\overrightarrow{MQ}$", "$\\overrightarrow{QM}$", "$\\overrightarrow{MP}$", "$\\overrightarrow{NQ}$"),
    ("$\\overrightarrow{AB} + \\overrightarrow{BA}$ =", "le vecteur nul", "$2\\overrightarrow{AB}$", "$\\overrightarrow{AA}$ et $\\overrightarrow{BB}$ différents", "$\\overrightarrow{BB} + \\overrightarrow{AB}$"),
    ("Enchaîner la translation de vecteur $\\overrightarrow{AB}$ puis celle de vecteur $\\overrightarrow{BC}$ revient à la translation de vecteur :", "$\\overrightarrow{AC}$", "$\\overrightarrow{CA}$", "$\\overrightarrow{AB}$", "$\\overrightarrow{BC}$"),
    ("ABCD est un parallélogramme. $\\overrightarrow{AB} + \\overrightarrow{AD}$ =", "$\\overrightarrow{AC}$", "$\\overrightarrow{BD}$", "$\\overrightarrow{CA}$", "$\\overrightarrow{DB}$"),
    ("$\\overrightarrow{AC} - \\overrightarrow{BC}$ =", "$\\overrightarrow{AB}$", "$\\overrightarrow{BA}$", "$\\overrightarrow{CB}$", "$\\overrightarrow{AC}$"),
    ("$\\overrightarrow{OA} + \\overrightarrow{AO}$ =", "le vecteur nul", "$2\\overrightarrow{OA}$", "$\\overrightarrow{OO}$ n'existe pas", "$\\overrightarrow{AA} + \\overrightarrow{OA}$"),
    ("La règle du parallélogramme sert à construire :", "la somme de deux vecteurs de même origine", "la médiatrice", "un angle droit", "un cercle"),
])
fixed("geo", "Symétrie axiale (retournement par rapport à une droite), demi-tour (rotation de 180° autour d'un point), translation (glissement) : toutes conservent longueurs, angles et aires.", [
    ("Quelle transformation fait glisser une figure sans la tourner ?", "la translation", "le demi-tour", "la symétrie axiale", "l'homothétie de rapport 2"),
    ("Quelle transformation retourne une figure comme un miroir ?", "la symétrie axiale", "la translation", "le demi-tour", "l'agrandissement"),
    ("Quelle transformation fait tourner une figure de 180° autour d'un point ?", "le demi-tour", "la translation", "la symétrie axiale", "la réduction"),
    ("Laquelle de ces transformations ne conserve pas les longueurs ?", "l'homothétie de rapport 3", "la translation", "le demi-tour", "la symétrie axiale"),
    ("Deux symétries axiales d'axes parallèles enchaînées donnent :", "une translation", "un demi-tour", "une symétrie axiale", "une homothétie"),
    ("Deux symétries axiales d'axes perpendiculaires enchaînées donnent :", "un demi-tour", "une translation", "rien", "une homothétie"),
    ("Dans un pavage de carreaux identiques, on passe d'un carreau à un carreau voisin par :", "une translation", "une homothétie de rapport 2", "un agrandissement", "une réduction"),
    ("Par une translation, une droite a pour image :", "une droite parallèle", "une droite perpendiculaire", "un point", "un cercle"),
])

# ============================================================ DONNÉES ET PROBABILITÉS
def m_cumul(r):
    vals = [r.randrange(1, 12) for _ in range(5)]; i = r.randrange(1, 5)
    tab = " ; ".join(f"note {k + 8} : {v}" for k, v in enumerate(vals))
    return (f"Effectifs ({tab}). L'effectif cumulé croissant de la note {i + 8} est :", F(sum(vals[:i + 1])), [F(vals[i]), F(sum(vals[i:])), F(sum(vals[:i]))] if sum(vals[:i]) != vals[i] else [F(vals[i] + 100), F(sum(vals[i:])), F(sum(vals))])
gen("ogd", "Effectif cumulé croissant d'une valeur = nombre de données inférieures ou égales à cette valeur (on additionne les effectifs jusqu'à elle).", m_cumul, 830)
def m_quart(r):
    n = r.choice([8, 12, 11, 9]); xs = sorted(r.randrange(1, 40) for _ in range(n))
    q1 = xs[math.ceil(n / 4) - 1]; q3 = xs[math.ceil(3 * n / 4) - 1]
    k = r.randrange(2)
    lst = ", ".join(map(str, xs))
    if k == 0: return (f"Série rangée : {lst}. Le premier quartile Q1 est :", F(q1), [F(xs[n // 4]) if xs[n // 4] != q1 else F(q1 + 1), F(q3), F(xs[0])] if q3 != q1 else [F(q1 + 1), F(q1 + 2), F(xs[0] - 1)])
    return (f"Série rangée : {lst}. Le troisième quartile Q3 est :", F(q3), [F(q1), F(xs[-1]) if xs[-1] != q3 else F(q3 + 1), F(xs[math.ceil(3 * n / 4)]) if xs[math.ceil(3 * n / 4)] != q3 else F(q3 + 2)] if q1 != q3 else [F(q3 + 1), F(q3 + 2), F(q3 - 1)])
gen("ogd", "Q1 est la plus petite valeur telle qu'au moins 25 % des données lui soient inférieures ou égales (rang : effectif ÷ 4, arrondi au-dessus) ; Q3 : même chose avec 75 %.", m_quart, 831)
fixed("ogd", "Une boîte à moustaches représente minimum, Q1, médiane, Q3 et maximum ; la boîte (de Q1 à Q3) contient environ la moitié des données.", [
    ("Une boîte à moustaches représente :", "minimum, Q1, médiane, Q3, maximum", "la moyenne et l'étendue seulement", "toutes les valeurs une par une", "les fréquences"),
    ("La boîte d'un diagramme en boîte va :", "de Q1 à Q3", "du minimum au maximum", "de la moyenne à la médiane", "de 0 à 100"),
    ("Le trait à l'intérieur de la boîte indique :", "la médiane", "la moyenne", "le maximum", "l'étendue"),
    ("L'écart interquartile vaut :", "$Q_3 - Q_1$", "$Q_1 + Q_3$", "max - min", "médiane - moyenne"),
    ("Environ quelle part des données se trouve dans la boîte ?", "la moitié", "un quart", "toutes", "les trois quarts"),
    ("Les moustaches vont :", "du minimum à Q1 et de Q3 au maximum", "de Q1 à la médiane", "de la moyenne aux quartiles", "de 0 au minimum"),
    ("Deux classes : la boîte de A est plus étroite que celle de B. Les notes de A sont :", "plus regroupées", "plus dispersées", "plus élevées", "plus faibles"),
    ("Si Q1 = 8, médiane = 11, Q3 = 14, alors l'écart interquartile vaut :", "$6$", "$3$", "$22$", "$11$"),
])
fixed("ogd", "Pour deux événements A et B : P(A ∪ B) = P(A) + P(B) - P(A ∩ B). Si A et B sont incompatibles, P(A ∪ B) = P(A) + P(B).", [
    ("$P(A \\cup B)$ =", "$P(A) + P(B) - P(A \\cap B)$", "$P(A) + P(B)$ toujours", "$P(A) \\times P(B)$", "$P(A) - P(B)$"),
    ("$P(A) = 0{,}5$, $P(B) = 0{,}4$, $P(A \\cap B) = 0{,}2$. Alors $P(A \\cup B)$ =", "$0{,}7$", "$0{,}9$", "$1{,}1$", "$0{,}2$"),
    ("Deux événements incompatibles sont :", "des événements qui ne peuvent pas se réaliser en même temps", "des événements certains", "des événements contraires obligatoirement", "des événements de probabilité 1/2"),
    ("A et B incompatibles, $P(A) = 0{,}3$ et $P(B) = 0{,}25$. $P(A \\cup B)$ =", "$0{,}55$", "$0{,}075$", "$0{,}05$", "$1$"),
    ("Dé : A « pair », B « multiple de 3 ». $P(A \\cup B)$ =", "$\\dfrac{4}{6}$", "$\\dfrac{5}{6}$", "$\\dfrac{1}{6}$", "$1$"),
    ("Dé : A « pair », B « multiple de 3 ». $P(A \\cap B)$ =", "$\\dfrac{1}{6}$", "$\\dfrac{2}{6}$", "$\\dfrac{5}{6}$", "$0$"),
    ("Si $A \\cap B$ est impossible, alors $P(A \\cap B)$ =", "$0$", "$1$", "$P(A)$", "$0{,}5$"),
    ("Un événement et son contraire sont :", "incompatibles et leur réunion est certaine", "toujours de même probabilité", "indépendants", "impossibles"),
])
fixed("ogd", "Simuler une expérience (avec un tableur ou un programme : ALEA, nombre aléatoire) permet de la répéter un grand nombre de fois ; la fréquence se stabilise alors autour de la probabilité.", [
    ("Pour simuler le lancer d'un dé dans un tableur, on peut utiliser :", "=ALEA.ENTRE.BORNES(1;6)", "=MOYENNE(1;6)", "=SOMME(1;6)", "=MAX(1;6)"),
    ("Pour simuler un pile ou face, on tire au hasard :", "un entier entre 0 et 1", "un entier entre 1 et 6", "un décimal entre 0 et 100", "toujours 1"),
    ("Deux tirages sont indépendants quand :", "le résultat du premier n'influence pas le second", "ils donnent le même résultat", "ils sont faits le même jour", "le second est impossible"),
    ("En simulant 10 000 lancers d'une pièce, la fréquence de pile est très probablement :", "proche de 0,5", "égale à 1", "égale à 0", "supérieure à 0,9"),
    ("Pour deux tirages indépendants, P(A puis B) =", "$P(A) \\times P(B)$", "$P(A) + P(B)$", "$P(A) - P(B)$", "$1$"),
    ("Avec 20 répétitions, les fréquences obtenues par différents élèves sont :", "assez variables", "toutes identiques", "toutes égales à la probabilité", "nulles"),
    ("La stabilisation des fréquences s'observe quand le nombre de répétitions :", "devient grand", "devient petit", "vaut 1", "vaut 0"),
    ("Un programme qui répète 1 000 fois « lancer un dé » et compte les 6 permet d'estimer :", "la probabilité d'obtenir 6", "la moyenne des faces seulement", "la médiane", "rien"),
])

# ============================================================ PROPORTIONNALITÉ, FONCTIONS
def m_partage3(r):
    a, b, c = r.randrange(1, 6), r.randrange(1, 6), r.randrange(1, 6); k = r.randrange(5, 50)
    t = (a + b + c) * k
    return (f"On partage {t} kg dans le ratio {a} : {b} : {c}. La plus grande part pèse :", M(f"{max(a, b, c) * k}\\text{{ kg}}"), [M(f"{min(a, b, c) * k}\\text{{ kg}}") if min(a, b, c) != max(a, b, c) else M(f"{t // 2}\\text{{ kg}}"), M(f"{t // 3 if t % 3 == 0 and t // 3 != max(a, b, c) * k else t - k}\\text{{ kg}}"), M(f"{max(a, b, c) * k + k}\\text{{ kg}}")])
gen("pfo", "Ratio a : b : c : on fait a + b + c parts égales, chaque part vaut total ÷ (a + b + c).", m_partage3, 840)
def m_lin(r):
    a = r.choice([2, 3, 4, 5, Fr(1, 2), Fr(3, 2), -2, -3]); x = r.randrange(-5, 10); k = r.randrange(3)
    if k == 0: return (f"$f$ est la fonction linéaire de coefficient ${f(a)}$. Combien vaut $f({x})$ ?", F(a * x), [F(a + x), F(x / a) if a else F(1), F(a * x + 1)])
    if k == 1: y = a * r.randrange(2, 9); xx = y / a; return (f"$f$ est linéaire et $f({f(xx)}) = {f(y)}$. Son coefficient est :", F(a), [F(xx / y) if y else F(2), F(y - xx), F(y * xx)])
    return ("Une fonction linéaire est représentée par :", "une droite passant par l'origine", ["une droite qui ne passe pas par l'origine", "une parabole", "un cercle"])
gen("pfo", "Fonction linéaire : f(x) = ax ; elle traduit une situation de proportionnalité de coefficient a, et sa courbe est une droite passant par l'origine.", m_lin, 841)
fixed("pfo", "Une fonction se représente par une formule, un tableau de valeurs ou une courbe ; l'image de x est f(x), un antécédent de y est un x tel que f(x) = y.", [
    ("Si $f(3) = 7$, alors 7 est :", "l'image de 3 par $f$", "un antécédent de 3", "le coefficient", "l'ordonnée à l'origine"),
    ("Si $f(3) = 7$, alors 3 est :", "un antécédent de 7", "l'image de 7", "le coefficient", "la pente"),
    ("Sur la courbe de $f$, l'image de 2 se lit :", "en ordonnée du point d'abscisse 2", "en abscisse du point d'ordonnée 2", "sur l'axe horizontal à 2", "à l'origine"),
    ("Un nombre peut avoir :", "une seule image mais plusieurs antécédents", "plusieurs images", "aucune image jamais", "toujours deux antécédents"),
    ("Le tableau de valeurs de $f$ contient « 4 → 10 ». Alors :", "$f(4) = 10$", "$f(10) = 4$", "$f(4) = 4$", "$f(14) = 0$"),
    ("Avec $f(x) = x^2$, les antécédents de 9 sont :", "$3$ et $-3$", "$3$ seulement", "$81$", "$4{,}5$"),
    ("La notation $f : x \\mapsto 2x + 1$ signifie :", "à $x$, $f$ associe $2x + 1$", "$f$ vaut 2", "$x = 2x + 1$", "$f$ est constante"),
    ("Le point $(5\\,;\\,-2)$ est sur la courbe de $f$. Donc :", "$f(5) = -2$", "$f(-2) = 5$", "$f(5) = 5$", "$f(0) = -2$"),
])
fixed("pfo", "Résoudre graphiquement f(x) = k : lire les abscisses des points de la courbe d'ordonnée k ; f(x) ≥ k : les abscisses des points de la courbe au-dessus de la droite y = k.", [
    ("Pour résoudre graphiquement $f(x) = 3$, on cherche :", "les abscisses des points de la courbe d'ordonnée 3", "l'ordonnée du point d'abscisse 3", "l'intersection avec l'axe des abscisses", "le point (3 ; 3)"),
    ("Pour résoudre $f(x) \\geqslant 0$, on cherche les abscisses des points de la courbe situés :", "au-dessus de l'axe des abscisses", "en dessous de l'axe des abscisses", "sur l'axe des ordonnées", "à gauche de l'origine"),
    ("La droite de $f(x) = 2x$ coupe la droite $y = 6$ au point d'abscisse :", "$3$", "$12$", "$6$", "$2$"),
    ("Résoudre $2x \\geqslant 6$ donne :", "$x \\geqslant 3$", "$x \\leqslant 3$", "$x \\geqslant 12$", "$x \\geqslant 4$"),
    ("Résoudre $-3x \\geqslant 9$ donne :", "$x \\leqslant -3$", "$x \\geqslant -3$", "$x \\geqslant 3$", "$x \\leqslant 3$"),
    ("Les solutions d'une inéquation se représentent sur une droite graduée par :", "une demi-droite (un intervalle)", "un seul point", "un cercle", "rien"),
    ("Deux courbes de $f$ et $g$ se coupent au point (2 ; 5). Alors la solution de $f(x) = g(x)$ est :", "$x = 2$", "$x = 5$", "$x = 7$", "$x = 2{,}5$"),
    ("Résoudre graphiquement $f(x) = 0$, c'est lire :", "les abscisses des points où la courbe coupe l'axe des abscisses", "l'ordonnée à l'origine", "le maximum", "le coefficient"),
])
fixed("pfo", "Fonction affine f(x) = ax + b : sa droite coupe l'axe des ordonnées en b (ordonnée à l'origine) ; a (coefficient directeur) est l'accroissement de f(x) quand x augmente de 1.", [
    ("La droite de $f(x) = 3x - 2$ coupe l'axe des ordonnées en :", "$-2$", "$3$", "$2$", "$0$"),
    ("Le coefficient directeur de $f(x) = -4x + 1$ est :", "$-4$", "$1$", "$4$", "$-3$"),
    ("Une droite passe par (0 ; 1) et (1 ; 4). Sa fonction est :", "$f(x) = 3x + 1$", "$f(x) = x + 4$", "$f(x) = 4x + 1$", "$f(x) = x + 3$"),
    ("Une droite passe par (0 ; 5) et (2 ; 1). Son coefficient directeur est :", "$-2$", "$2$", "$-4$", "$5$"),
    ("Si a > 0, la droite d'une fonction affine :", "monte de gauche à droite", "descend", "est horizontale", "est verticale"),
    ("Si a = 0, la fonction affine est :", "constante (droite horizontale)", "linéaire", "croissante", "décroissante"),
    ("Une fonction linéaire est une fonction affine avec :", "$b = 0$", "$a = 0$", "$a = 1$", "$b = 1$"),
    ("Quand x augmente de 1, $f(x) = 5x - 7$ augmente de :", "$5$", "$-7$", "$1$", "$-2$"),
])
fixed("pfo", "La fonction carré x ↦ x² est représentée par une parabole, symétrique par rapport à l'axe des ordonnées, de sommet l'origine ; x² est toujours positif.", [
    ("La courbe de la fonction carré s'appelle :", "une parabole", "une droite", "une hyperbole", "un cercle"),
    ("La parabole de $x \\mapsto x^2$ a pour sommet :", "l'origine (0 ; 0)", "le point (1 ; 1)", "le point (0 ; 1)", "elle n'en a pas"),
    ("La parabole de $x \\mapsto x^2$ est symétrique par rapport à :", "l'axe des ordonnées", "l'axe des abscisses", "l'origine", "la droite $y = x$"),
    ("L'image de $-3$ par la fonction carré est :", "$9$", "$-9$", "$6$", "$-6$"),
    ("Le point $(2\\,;\\,4)$ est sur la parabole. Le point symétrique sur la parabole est :", "$(-2\\,;\\,4)$", "$(2\\,;\\,-4)$", "$(-2\\,;\\,-4)$", "$(4\\,;\\,2)$"),
    ("Quel nombre n'a pas d'antécédent par la fonction carré ?", "$-1$", "$0$", "$1$", "$4$"),
    ("Combien d'antécédents a 16 par la fonction carré ?", "$2$ : $4$ et $-4$", "$1$", "$0$", "$4$"),
    ("La fonction carré est-elle affine ?", "non", "oui", "oui si $x > 0$", "oui avec $a = 2$"),
])
fixed("pfo", "Proportionnalité et Thalès : sur la droite d'une fonction linéaire, les triangles formés avec l'axe des abscisses sont en configuration de Thalès, d'où l'égalité des rapports y/x.", [
    ("Sur la droite d'une fonction linéaire, le rapport $\\dfrac{y}{x}$ est :", "le même pour tous les points (hors origine)", "différent pour chaque point", "toujours égal à 1", "nul"),
    ("Les points (2 ; 6) et (5 ; 15) sont sur une droite passant par l'origine car :", "$\\dfrac{6}{2} = \\dfrac{15}{5}$", "$6 + 2 = 8$", "$15 - 5 = 10$", "$2 \\times 5 = 10$"),
    ("Le théorème de Thalès explique que la représentation d'une situation de proportionnalité est :", "une droite passant par l'origine", "une parabole", "une droite quelconque", "un cercle"),
    ("Si (3 ; 9) est sur la droite d'une fonction linéaire, alors (6 ; ?) avec ? =", "$18$", "$12$", "$15$", "$27$"),
    ("Le coefficient d'une fonction linéaire passant par (4 ; 10) est :", "$2{,}5$", "$0{,}4$", "$14$", "$6$"),
    ("Un tableau de proportionnalité de coefficient 3 correspond à la fonction :", "$x \\mapsto 3x$", "$x \\mapsto x + 3$", "$x \\mapsto x^3$", "$x \\mapsto \\dfrac{x}{3}$"),
    ("Augmenter de 20 % correspond à la fonction linéaire :", "$x \\mapsto 1{,}2x$", "$x \\mapsto 0{,}2x$", "$x \\mapsto x + 20$", "$x \\mapsto 20x$"),
    ("Baisser de 10 % correspond à la fonction linéaire :", "$x \\mapsto 0{,}9x$", "$x \\mapsto 0{,}1x$", "$x \\mapsto x - 10$", "$x \\mapsto 1{,}1x$"),
])

# ============================================================ LA PENSÉE INFORMATIQUE
def m_var3(r):
    a, b = r.randrange(1, 10), r.randrange(1, 10); n = r.randrange(3, 7)
    k = r.randrange(2)
    if k == 0: return (f"« Mettre s à 0 ; pour i allant de 1 à {n} : ajouter i à s ». À la fin, s vaut :", F(n * (n + 1) // 2), [F(n), F(n * n), F(n * (n - 1) // 2)])
    return (f"« Mettre a à {a} ; mettre b à {b} ; mettre c à a ; mettre a à b ; mettre b à c ». À la fin, a et b valent :", M(f"a = {b},\\ b = {a}"), [M(f"a = {a},\\ b = {b}"), M(f"a = {b},\\ b = {b}"), M(f"a = {a},\\ b = {a}")] if a != b else [M(f"a = {a + 1},\\ b = {a}"), M(f"a = 0,\\ b = {a}"), M(f"a = {a},\\ b = 0")])
gen("inf", "Une variable garde la dernière valeur qu'on lui a donnée ; pour échanger deux variables, on passe par une troisième.", m_var3, 850)
def m_condcomp(r):
    x = r.randrange(0, 30); k = r.randrange(2)
    if k == 0: return (f"« Si (x > 10 et x < 20) ou x = 25 alors dire oui sinon dire non. » Pour x = {x} :", "oui" if (10 < x < 20) or x == 25 else "non", ["non" if (10 < x < 20) or x == 25 else "oui", "rien", str(x)])
    return (f"« Si non (x < 15) alors dire A sinon dire B. » Pour x = {x} :", "A" if not x < 15 else "B", ["B" if not x < 15 else "A", "rien", str(x)])
gen("inf", "« et » : les deux conditions doivent être vraies ; « ou » : au moins une ; « non » : inverse la condition.", m_condcomp, 851)
def m_bouclecond(r):
    s = r.randrange(1, 5); p = r.randrange(2, 4); lim = r.randrange(30, 200)
    v, n = s, 0
    while v <= lim: v *= p; n += 1
    return (f"« Mettre v à {s} ; répéter jusqu'à v > {lim} : mettre v à v × {p} ». À la fin, v vaut :", F(v), [F(v // p), F(lim), F(v * p)])
gen("inf", "« Répéter jusqu'à condition » recommence tant que la condition est fausse et s'arrête dès qu'elle devient vraie.", m_bouclecond, 852)
fixed("inf", "Structurer un programme : découper en sous-programmes (blocs personnalisés, fonctions) réutilisables, avec des paramètres.", [
    ("Un bloc personnalisé « carré (côté) » sert à :", "réutiliser le tracé d'un carré avec différentes tailles", "dessiner un seul carré fixe", "remplacer toutes les variables", "arrêter le programme"),
    ("Dans « carré (côté) », « côté » est :", "un paramètre", "une boucle", "une condition", "une couleur"),
    ("Découper un programme en sous-programmes permet de :", "le rendre plus lisible et éviter les répétitions", "le rendre plus long", "supprimer les erreurs automatiquement", "supprimer les variables"),
    ("Pour tracer 5 carrés de tailles différentes, le plus simple est :", "appeler 5 fois le bloc « carré » avec 5 valeurs", "écrire 20 fois « avancer »", "tracer un pentagone", "ne rien faire"),
    ("Une fonction en Python commence par :", "def", "if", "for", "print"),
    ("En Python, l'instruction qui répète tant qu'une condition est vraie est :", "while", "for", "def", "else"),
    ("En Python, « for i in range(4): » répète le bloc :", "4 fois", "3 fois", "5 fois", "une infinité de fois"),
    ("En Python, l'instruction conditionnelle est :", "if … else …", "while", "def", "range"),
])
fixed("inf", "Pour résoudre un problème par un programme : identifier les données (entrées), le résultat attendu (sortie), puis les étapes (calculs, boucles, tests).", [
    ("Pour trouver le premier entier dont le carré dépasse 1 000, on utilise :", "une boucle « répéter jusqu'à n² > 1 000 »", "une seule multiplication", "un tirage au hasard", "un tableau de 1 000 lignes"),
    ("Pour savoir si un nombre est premier, un programme peut :", "tester les divisions par tous les entiers de 2 à sa racine", "le multiplier par 2", "calculer son carré", "le comparer à 100"),
    ("Pour calculer la somme 1 + 2 + … + 100, on utilise :", "une variable somme et une boucle", "une condition seule", "un tirage aléatoire", "une seule addition"),
    ("Pour simuler 1 000 lancers de dé et compter les 6, il faut :", "une boucle, un nombre aléatoire et un compteur", "une seule instruction", "une équation", "un patron"),
    ("Un programme demande une note et dit « admis » si elle vaut au moins 10. Il utilise :", "une instruction conditionnelle", "une boucle infinie", "aucune entrée", "une fonction carré"),
    ("Pour afficher la table de 7 de 1 à 10, il faut :", "une boucle de 10 tours", "une condition seule", "10 variables différentes", "une division"),
    ("Pour trouver le plus grand de trois nombres a, b, c, on utilise :", "des comparaisons (conditions)", "une boucle de 100 tours", "une moyenne", "une racine carrée"),
    ("La première étape pour écrire un programme est :", "comprendre le problème : entrées et résultat attendu", "écrire des boucles au hasard", "choisir la couleur du lutin", "tester sans réfléchir"),
])
