# Compléments 2nde (programme de seconde, BO n°14 du 2 avril 2026) : un type de questions par point du programme non couvert.
import random, math
from fractions import Fraction as Fr
THEMES = {"num": ("Nombres et calculs, algèbre", "C0392B"), "geo": ("Géométrie", "1F6FA8"), "fon": ("Fonctions", "C77F0A"),
          "sta": ("Statistiques et probabilités", "2E7D6B"), "log": ("Vocabulaire ensembliste et logique", "34495E"),
          "algo": ("Algorithmique et programmation", "6A4C93"), "aut": ("Automatismes", "8A5A2B")}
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
PY = lambda s: "\\texttt{" + s.replace("_", "\\_").replace("%", "\\%") + "}"
def lin(m, p):
    t = "" if m == 0 else ("x" if m == 1 else "-x" if m == -1 else f"{m}x")
    if p == 0: return t or "0"
    if not t: return str(p)
    return f"{t} {'+' if p > 0 else '-'} {abs(p)}"
# ============================================================ VOCABULAIRE ENSEMBLISTE ET LOGIQUE
fixed("log", "∈ : « appartient à » (un élément) ; ⊂ : « est inclus dans » (un ensemble) ; ∅ : ensemble vide. Ā (ou E∖A) : complémentaire de A dans E.", [
    ("Quelle écriture est correcte ?", "$3 \\in \\mathbb{N}$", "$3 \\subset \\mathbb{N}$", "$\\mathbb{N} \\in 3$", "$\\{3\\} \\in \\mathbb{N}$"),
    ("Quelle écriture est correcte ?", "$\\mathbb{N} \\subset \\mathbb{Z}$", "$\\mathbb{Z} \\subset \\mathbb{N}$", "$\\mathbb{N} \\in \\mathbb{Z}$", "$\\mathbb{Z} = \\mathbb{N}$"),
    ("$-2$ appartient à :", "$\\mathbb{Z}$ mais pas à $\\mathbb{N}$", "$\\mathbb{N}$", "aucun ensemble", "$\\mathbb{N}$ et $\\mathbb{Z}$"),
    ("L'ensemble vide se note :", "$\\varnothing$", "$\\{0\\}$", "$0$", "$\\mathbb{N}$"),
    ("Dans $E = \\{1, 2, 3, 4, 5\\}$, le complémentaire de $A = \\{1, 2\\}$ est :", "$\\{3, 4, 5\\}$", "$\\{1, 2\\}$", "$\\varnothing$", "$\\{0\\}$"),
    ("$\\{1, 3\\} \\cup \\{3, 5\\}$ =", "$\\{1, 3, 5\\}$", "$\\{3\\}$", "$\\{1, 3, 3, 5\\}$ (4 éléments)", "$\\varnothing$"),
    ("$\\{1, 3\\} \\cap \\{3, 5\\}$ =", "$\\{3\\}$", "$\\{1, 3, 5\\}$", "$\\varnothing$", "$\\{1, 5\\}$"),
    ("$\\{2, 4\\} \\cap \\{1, 3\\}$ =", "$\\varnothing$", "$\\{1, 2, 3, 4\\}$", "$\\{0\\}$", "$\\{2\\}$"),
])
fixed("log", "Le produit cartésien A × B est l'ensemble des couples (a ; b) avec a ∈ A et b ∈ B ; Card(A × B) = Card(A) × Card(B). Card(A) est le nombre d'éléments de A.", [
    ("Si $A = \\{1, 2\\}$ et $B = \\{x, y, z\\}$, Card$(A \\times B)$ =", "$6$", "$5$", "$3$", "$2$"),
    ("Card$(\\{a, b, c, d\\})$ =", "$4$", "$1$", "$3$", "$d$"),
    ("Quel couple appartient à $\\{1, 2\\} \\times \\{3, 4\\}$ ?", "$(2\\,;\\,3)$", "$(3\\,;\\,2)$", "$(1\\,;\\,2)$", "$(4\\,;\\,4)$"),
    ("Les issues du lancer de deux dés forment l'ensemble :", "$\\{1,\\ldots,6\\} \\times \\{1,\\ldots,6\\}$", "$\\{1,\\ldots,12\\}$", "$\\{2,\\ldots,12\\}$", "$\\{1,\\ldots,6\\}$"),
    ("Card$(\\{1,\\ldots,6\\} \\times \\{1,\\ldots,6\\})$ =", "$36$", "$12$", "$6$", "$11$"),
    ("Le couple $(a\\,;\\,b)$ est-il égal au couple $(b\\,;\\,a)$ si $a \\neq b$ ?", "non, l'ordre compte", "oui", "seulement si $a = 0$", "toujours"),
    ("Card$(\\varnothing)$ =", "$0$", "$1$", "$\\infty$", "n'existe pas"),
    ("Un menu : 3 entrées et 4 plats. Combien de couples (entrée ; plat) ?", "$12$", "$7$", "$3$", "$4$"),
])
fixed("log", "« P et Q » est vraie si P et Q sont vraies ; « P ou Q » si au moins l'une l'est. La négation de « P et Q » est « non P ou non Q » ; celle de « P ou Q » est « non P et non Q ».", [
    ("« 4 est pair et 4 est premier » est :", "fausse", "vraie", "ni vraie ni fausse", "une question"),
    ("« 4 est pair ou 4 est premier » est :", "vraie", "fausse", "impossible", "une définition"),
    ("La négation de « x > 3 » est :", "$x \\leqslant 3$", "$x < 3$", "$x > -3$", "$x \\geqslant 3$"),
    ("La négation de « il pleut et il fait froid » est :", "« il ne pleut pas ou il ne fait pas froid »", "« il ne pleut pas et il ne fait pas froid »", "« il pleut ou il fait froid »", "« il fait chaud »"),
    ("La négation de « $x = 0$ ou $y = 0$ » est :", "« $x \\neq 0$ et $y \\neq 0$ »", "« $x \\neq 0$ ou $y \\neq 0$ »", "« $x = 0$ et $y = 0$ »", "« $xy = 0$ »"),
    ("Une proposition mathématique est :", "un énoncé qui est soit vrai, soit faux", "une question", "un calcul sans résultat", "une figure"),
    ("« $x^2 = 4$ » est une proposition dont la vérité :", "dépend de la valeur de $x$", "est toujours vraie", "est toujours fausse", "ne dépend de rien"),
    ("Pour réfuter « tout nombre premier est impair », il suffit de citer :", "$2$", "$3$", "$9$", "$1$"),
])
fixed("log", "Implication P ⟹ Q ; réciproque Q ⟹ P ; contraposée non Q ⟹ non P (même valeur de vérité que l'implication). Équivalence : implication et réciproque vraies.", [
    ("La réciproque de « si $x = 2$, alors $x^2 = 4$ » est :", "« si $x^2 = 4$, alors $x = 2$ »", "« si $x \\neq 2$, alors $x^2 \\neq 4$ »", "« si $x^2 \\neq 4$, alors $x \\neq 2$ »", "« $x = 4$ »"),
    ("La contraposée de « si $x = 2$, alors $x^2 = 4$ » est :", "« si $x^2 \\neq 4$, alors $x \\neq 2$ »", "« si $x^2 = 4$, alors $x = 2$ »", "« si $x \\neq 2$, alors $x^2 \\neq 4$ »", "« $x^2 = 2$ »"),
    ("« si $x = 2$, alors $x^2 = 4$ » est vraie ; sa réciproque est :", "fausse ($x = -2$)", "vraie", "équivalente", "sans sens"),
    ("Une implication et sa contraposée sont :", "toujours vraies ou fausses ensemble", "toujours contraires", "toujours vraies", "toujours fausses"),
    ("« $x^2 = 9 \\iff x = 3$ » est :", "fausse", "vraie", "une définition", "la contraposée"),
    ("« $2x = 6 \\iff x = 3$ » est :", "vraie", "fausse", "une réciproque fausse", "sans sens"),
    ("Le symbole $\\Rightarrow$ se lit :", "« implique » (si… alors…)", "« équivaut à »", "« appartient à »", "« est inclus dans »"),
    ("Pour prouver une équivalence, il faut prouver :", "l'implication et sa réciproque", "seulement l'implication", "seulement la contraposée", "un exemple"),
])
fixed("log", "« Pour tout x… » (quantificateur universel) se réfute par un contre-exemple ; « il existe x… » (existentiel) se prouve par un exemple.", [
    ("« Pour tout réel $x$, $x^2 \\geqslant 0$ » est :", "vraie", "fausse", "vraie seulement pour $x > 0$", "sans sens"),
    ("« Pour tout réel $x$, $x^2 > x$ » est fausse ; un contre-exemple est :", "$x = 0{,}5$", "$x = 3$", "$x = -2$", "$x = 10$"),
    ("« Il existe un réel $x$ tel que $x^2 = 2$ » est :", "vraie ($x = \\sqrt{2}$)", "fausse", "vraie seulement pour les entiers", "impossible à décider"),
    ("« Il existe un entier $n$ tel que $2n = 7$ » est :", "fausse", "vraie", "vraie pour $n = 3{,}5$ entier", "sans sens"),
    ("La négation de « pour tout $x$, $f(x) > 0$ » est :", "« il existe $x$ tel que $f(x) \\leqslant 0$ »", "« pour tout $x$, $f(x) \\leqslant 0$ »", "« il existe $x$ tel que $f(x) > 0$ »", "« $f(x) = 0$ »"),
    ("Pour prouver « il existe un nombre premier pair », il suffit de :", "donner l'exemple 2", "faire une démonstration générale", "citer 3", "dire que c'est évident"),
    ("Pour réfuter « pour tout entier $n$, $n^2 + n + 41$ est premier », il suffit :", "d'un contre-exemple ($n = 40$)", "de vérifier pour $n = 1$", "d'une démonstration avec des lettres", "de rien"),
    ("« Pour tout réel $x$, $(x + 1)^2 = x^2 + 1$ » est :", "fausse", "vraie", "vraie pour $x > 0$", "sans sens"),
])
fixed("log", "Disjonction des cas : on étudie séparément tous les cas possibles (n pair / n impair). Raisonnement par l'absurde : on suppose le contraire et on aboutit à une contradiction.", [
    ("Pour montrer que $n(n + 1)$ est pair, on peut étudier :", "le cas $n$ pair et le cas $n$ impair", "seulement $n = 1$", "le cas $n$ négatif", "aucun cas"),
    ("Dans un raisonnement par l'absurde, on commence par :", "supposer le contraire de ce qu'on veut prouver", "supposer ce qu'on veut prouver", "donner un exemple", "dessiner une figure"),
    ("Le raisonnement par l'absurde sert classiquement à prouver que :", "$\\sqrt{2}$ est irrationnel", "$2 + 2 = 4$", "$3$ est impair", "un carré a 4 côtés"),
    ("Si $n$ est impair, $n = 2k + 1$, alors $n^2 = 4k^2 + 4k + 1$ est :", "impair", "pair", "un multiple de 4", "premier"),
    ("Dans une disjonction des cas, les cas doivent :", "couvrir toutes les possibilités", "être deux exactement", "être tous vrais", "être inventés"),
    ("Pour montrer que $|x| \\geqslant x$ pour tout réel, on distingue :", "$x \\geqslant 0$ et $x < 0$", "$x = 1$ et $x = 2$", "$x$ entier ou non", "$x$ pair ou impair"),
    ("Un raisonnement par l'absurde se termine quand on obtient :", "une contradiction", "un exemple", "une égalité vraie", "un dessin"),
    ("Pour prouver qu'il n'existe pas de plus grand entier, on suppose qu'il existe un plus grand entier N, puis on considère :", "$N + 1$", "$N - 1$", "$0$", "$N^2$ uniquement"),
])

# ============================================================ ALGORITHMIQUE ET PROGRAMMATION
fixed("algo", "Types de variables en Python : entier (int), flottant (float), booléen (bool : True/False), chaîne de caractères (str, entre guillemets).", [
    ("Quel est le type de la valeur " + PY("3.5") + " ?", "flottant (float)", "entier (int)", "booléen (bool)", "chaîne (str)"),
    ("Quel est le type de la valeur " + PY("12") + " ?", "entier (int)", "flottant (float)", "chaîne (str)", "booléen (bool)"),
    ("Quel est le type de la valeur " + PY("True") + " ?", "booléen (bool)", "chaîne (str)", "entier (int)", "flottant (float)"),
    ("Quel est le type de la valeur " + PY('"bonjour"') + " ?", "chaîne de caractères (str)", "booléen (bool)", "entier (int)", "flottant (float)"),
    ("Quel est le type du résultat de " + PY("7 / 2") + " ?", "flottant (3.5)", "entier (3)", "booléen", "chaîne"),
    ("Quel est le résultat de " + PY("7 // 2") + " ?", "$3$", "$3{,}5$", "$1$", "$4$"),
    ("Quel est le résultat de " + PY("7 % 2") + " ?", "$1$", "$3{,}5$", "$3$", "$0$"),
    ("Quel est le type du résultat de " + PY("5 > 3") + " ?", "booléen (True)", "entier (1)", "flottant", "chaîne"),
])
def m_affect(r):
    a, b = r.randrange(1, 10), r.randrange(1, 10); k = r.randrange(3)
    if k == 0: return (f"Après {PY(f'a = {a}')} puis {PY(f'b = a + {b}')} puis {PY('a = b * 2')}, que vaut " + PY("a") + " ?", F(2 * (a + b)), [F(a), F(a + b), F(2 * a + b)])
    if k == 1: return (f"Après {PY(f'x = {a}')} puis {PY('x = x + 1')} puis {PY('x = x * x')}, que vaut " + PY("x") + " ?", F((a + 1) ** 2), [F(a * a + 1), F(a + 1), F(2 * (a + 1))])
    return (f"Après {PY(f'a = {a}')}, {PY(f'b = {b}')}, {PY('a = a + b')}, {PY('b = a - b')}, {PY('a = a - b')}, que vaut " + PY("a") + " ?", F(b), [F(a), F(a + b), F(a - b) if a - b not in (a, b) else F(0)])
gen("algo", "L'affectation a = expression calcule d'abord l'expression avec les valeurs actuelles, puis range le résultat dans a ; les instructions s'exécutent dans l'ordre.", m_affect, 901)
def m_if(r):
    x = r.randrange(-10, 20); s = r.randrange(0, 10)
    return (f"Avec {PY(f'x = {x}')} : {PY(f'if x > {s}: y = 2*x')} {PY('else: y = -x')}. Que vaut " + PY("y") + " ?", F(2 * x if x > s else -x), [F(-x if x > s else 2 * x) if x else F(1), F(x), F(s)])
gen("algo", "L'instruction if teste une condition : si elle est vraie on exécute le premier bloc, sinon (else) le second.", m_if, 902)
def m_loop(r):
    n = r.randrange(3, 8); k = r.randrange(3)
    if k == 0: return (f"Que vaut " + PY("s") + f" après {PY('s = 0')} puis {PY(f'for i in range({n}): s = s + i')} ?", F(n * (n - 1) // 2), [F(n * (n + 1) // 2), F(n), F(n - 1)])
    if k == 1: return (f"Combien de fois la boucle {PY(f'for i in range(2, {n + 2})')} s'exécute-t-elle ?", F(n), [F(n + 2), F(n + 1), F(n - 1)])
    lim = r.randrange(20, 300); u, c = 1, 0
    while u < lim: u *= 2; c += 1
    return (f"Que vaut " + PY("u") + f" après {PY('u = 1')} puis {PY(f'while u < {lim}: u = 2*u')} ?", F(u), [F(u // 2), F(lim), F(2 * u)])
gen("algo", "for i in range(n) répète n fois avec i = 0, 1, …, n - 1 (boucle bornée) ; while condition répète tant que la condition est vraie (boucle non bornée).", m_loop, 903)
fixed("algo", "Une fonction Python se définit avec def nom(paramètres): et renvoie un résultat avec return ; on l'appelle par nom(arguments).", [
    ("Quel mot-clé définit une fonction en Python ?", PY("def"), PY("return"), PY("for"), PY("if")),
    ("Quel mot-clé renvoie le résultat d'une fonction ?", PY("return"), PY("print"), PY("def"), PY("input")),
    ("Avec " + PY("def f(x): return 3*x - 1") + ", que vaut " + PY("f(4)") + " ?", "$11$", "$12$", "$7$", "$3$"),
    ("Avec " + PY("def aire(L, l): return L*l") + ", que renvoie " + PY("aire(5, 3)") + " ?", "$15$", "$8$", "$16$", "$53$"),
    ("Avec " + PY("def g(n): return n % 2 == 0") + ", que renvoie " + PY("g(7)") + " ?", PY("False"), PY("True"), "$1$", "$3{,}5$"),
    ("Une fonction peut avoir :", "un ou plusieurs arguments", "aucun résultat jamais", "un seul argument obligatoirement", "seulement des chaînes"),
    ("Avec " + PY("def moy(a, b): return (a + b) / 2") + ", que renvoie " + PY("moy(3, 8)") + " ?", "$5{,}5$", "$11$", "$5$", "$7$"),
    ("Pour tester si $a$ est un multiple de $b$, on peut écrire :", PY("a % b == 0"), PY("a / b == 0"), PY("a * b == 0"), PY("a - b == 0")),
])
fixed("algo", "Le module random fournit des nombres aléatoires : random() renvoie un flottant de [0 ; 1[, randint(a, b) un entier entre a et b inclus ; répéter un tirage donne une série statistique.", [
    ("Que renvoie " + PY("randint(1, 6)") + " ?", "un entier aléatoire entre 1 et 6 inclus", "un nombre entre 0 et 1", "toujours 6", "un nombre entre 1 et 5"),
    ("Que renvoie " + PY("random()") + " ?", "un flottant aléatoire dans [0 ; 1[", "un entier entre 0 et 10", "toujours 0,5", "un booléen"),
    ("Pour simuler pile ou face, on peut utiliser :", PY("randint(0, 1)"), PY("randint(1, 6)"), PY("random() * 6"), PY("range(2)")),
    (PY("random() < 0.3") + " est vrai avec une probabilité de :", "$0{,}3$", "$0{,}7$", "$0{,}5$", "$3$"),
    ("Une fonction qui lance 100 fois un dé et compte les 6 renvoie :", "une fréquence observée de 6", "exactement 1/6", "toujours 16", "rien"),
    ("Pour répéter 1 000 fois une expérience, on utilise :", PY("for i in range(1000):"), PY("if i == 1000:"), PY("def range(1000):"), PY("return 1000")),
    ("En simulant beaucoup d'échantillons, on observe que la fréquence :", "se rapproche de la probabilité", "s'en éloigne", "vaut toujours 0", "dépasse 1"),
    ("Pour utiliser randint, il faut d'abord écrire :", PY("from random import randint"), PY("import math"), PY("def randint():"), "rien"),
])

# ============================================================ AUTOMATISMES
def m_compar(r):
    a, b = Fr(r.randrange(2, 9), r.randrange(2, 9)), Fr(r.randrange(2, 9), r.randrange(2, 9))
    if a == b: b += Fr(1, 7)
    k = r.randrange(2)
    if k == 0: return (f"Pour comparer {FR(a)} et {FR(b)}, on calcule leur différence. Elle est :", "positive, donc le premier est plus grand" if a > b else "négative, donc le premier est plus petit", ["négative, donc le premier est plus petit" if a > b else "positive, donc le premier est plus grand", "nulle", "impossible à calculer"])
    x, y = r.randrange(2, 50), r.randrange(2, 50)
    if x == y: y += 1
    return (f"Le quotient de {x} par {y} est ${f(round(x / y, 3))}$. Donc :", M(f"{x} > {y}") if x > y else M(f"{x} < {y}"), [M(f"{x} < {y}") if x > y else M(f"{x} > {y}"), M(f"{x} = {y}"), "on ne peut pas conclure"])
gen("aut", "Comparer a et b : étudier le signe de a - b ; si a et b sont strictement positifs, on peut aussi comparer a/b à 1.", m_compar, 910)
def m_conv(r):
    k = r.randrange(5)
    if k == 0: v = r.choice([18, 36, 54, 72, 90, 108, 126]); return (f"Convertis ${v}\\text{{ km/h}}$ en m/s.", M(f"{v // 3.6:g}\\text{{ m/s}}".replace(".0", "")), [M(f"{f(v * 3.6)}\\text{{ m/s}}"), M(f"{v // 10}\\text{{ m/s}}"), M(f"{v * 1000}\\text{{ m/s}}")])
    if k == 1: v = r.randrange(2, 40); return (f"Convertis ${v}\\text{{ m/s}}$ en km/h.", M(f"{f(v * Fr(18, 5))}\\text{{ km/h}}"), [M(f"{f(v / Fr(18, 5))}\\text{{ km/h}}"), M(f"{v * 60}\\text{{ km/h}}"), M(f"{v * 1000}\\text{{ km/h}}")])
    if k == 2: v = r.randrange(2, 50); return (f"Convertis ${v}\\text{{ m}}^3$ en litres.", M(f"{f(v * 1000)}\\text{{ L}}"), [M(f"{v * 100}\\text{{ L}}"), M(f"{v * 10}\\text{{ L}}"), M(f"{f(v * 1000000)}\\text{{ L}}")])
    if k == 3: v = r.randrange(2, 90); return (f"Convertis ${v}\\text{{ cm}}^2$ en $\\text{{m}}^2$.", M(f"{f(Fr(v, 10000))}\\text{{ m}}^2"), [M(f"{f(Fr(v, 100))}\\text{{ m}}^2"), M(f"{f(Fr(v, 1000))}\\text{{ m}}^2"), M(f"{f(v * 100)}\\text{{ m}}^2")])
    v = r.randrange(2, 30) * 100; return (f"Convertis ${f(v)}\\text{{ g}}$ en kg.", M(f"{f(Fr(v, 1000))}\\text{{ kg}}"), [M(f"{f(Fr(v, 100))}\\text{{ kg}}"), M(f"{f(v * 1000)}\\text{{ kg}}"), M(f"{f(Fr(v, 10))}\\text{{ kg}}")])
gen("aut", "Vitesses : 1 m/s = 3,6 km/h. Volumes : 1 m³ = 1 000 L. Aires : 1 m² = 10 000 cm². Masses : 1 kg = 1 000 g.", m_conv, 911)
def m_odg2(r):
    a = r.randrange(21, 99) * 10 ** r.randrange(1, 4); b = Fr(r.randrange(11, 99), 10)
    p = a * b; o = round(float(a), -len(str(a)) + 1) * round(float(b))
    return (f"Quel est l'ordre de grandeur de ${f(a)} \\times {f(b)}$ ?", F(o), [F(o * 10), F(o / 10), F(o * 100)])
gen("aut", "Pour un ordre de grandeur, arrondis chaque nombre à un seul chiffre significatif, puis calcule de tête.", m_odg2, 912)
def m_isoler(r):
    k = r.randrange(5)
    forms = [("U = RI", "R", "\\dfrac{U}{I}", ["UI", "\\dfrac{I}{U}", "U - I"]), ("d = vt", "t", "\\dfrac{d}{v}", ["dv", "\\dfrac{v}{d}", "d - v"]),
             ("P = 2(L + \\ell)", "L", "\\dfrac{P}{2} - \\ell", ["\\dfrac{P - \\ell}{2}", "2P - \\ell", "\\dfrac{P}{2\\ell}"]), ("E = mc^2", "m", "\\dfrac{E}{c^2}", ["Ec^2", "\\dfrac{c^2}{E}", "E - c^2"]),
             ("V = \\pi r^2 h", "h", "\\dfrac{V}{\\pi r^2}", ["V\\pi r^2", "\\dfrac{\\pi r^2}{V}", "V - \\pi r^2"]),
             ("A = \\dfrac{bh}{2}", "h", "\\dfrac{2A}{b}", ["\\dfrac{A}{2b}", "2Ab", "\\dfrac{b}{2A}"]), ("C = 2\\pi r", "r", "\\dfrac{C}{2\\pi}", ["2\\pi C", "C - 2\\pi", "\\dfrac{2\\pi}{C}"]),
             ("F = ma", "a", "\\dfrac{F}{m}", ["Fm", "\\dfrac{m}{F}", "F - m"])]
    e, v, a, w = forms[r.randrange(len(forms))]
    return (f"Dans la formule ${e}$, exprime ${v}$ en fonction des autres grandeurs.", M(f"{v} = {a}"), [M(f"{v} = {x}") for x in w])
gen("aut", "Pour isoler une grandeur, on applique aux deux membres les opérations inverses (diviser par ce qui la multiplie, soustraire ce qu'on lui ajoute).", m_isoler, 913)
def m_ax(r):
    a = r.randrange(2, 12); x = r.randrange(1, 9); k = r.randrange(2)
    if k == 0: return (f"Résous $\\dfrac{{{a * x}}}{{x}} = {a}$ (avec $x \\neq 0$).", M(f"x = {x}"), [M(f"x = {a * x * a}"), M(f"x = {f(Fr(a, a * x))}"), M(f"x = {a * x - a}")])
    b = r.randrange(1, 15); return (f"Résous l'inéquation ${a}x - {b} < {a * x - b}$.", M(f"x < {x}"), [M(f"x > {x}"), M(f"x < {a * x}"), M(f"x < {f(Fr(a * x, a) - b)}") if Fr(a * x, a) - b != x else M(f"x < {x + 1}")])
gen("aut", "a/x = b donne x = a/b ; pour ax + b < c, isole x en changeant le sens de l'inégalité si tu divises par un nombre négatif.", m_ax, 914)
def m_partie(r):
    t = r.choice([200, 250, 400, 500, 800, 1200]); p = r.choice([10, 20, 25, 30, 40, 60, 75]); k = r.randrange(2)
    if k == 0: return (f"{p} % d'un lycée de {t} élèves sont internes. Combien sont-ils ?", F(t * p // 100), [F(t * p // 10), F(t - p), F(t * p // 1000)])
    part = t * p // 100; return (f"{part} élèves, soit {p} % du lycée, sont internes. Combien le lycée compte-t-il d'élèves ?", F(t), [F(part * p // 100), F(part + p), F(part * 100)])
gen("aut", "Partie = proportion × tout ; tout = partie ÷ proportion (avec la proportion en écriture décimale : 25 % = 0,25).", m_partie, 915)
def m_trigo(r):
    k = r.randrange(3); a, b = r.choice([(3, 4), (6, 8), (5, 12), (8, 15), (9, 12), (12, 16)])
    c = int((a * a + b * b) ** 0.5)
    if k == 0: return (f"Un triangle rectangle a des côtés de l'angle droit de {a} et {b}. L'hypoténuse mesure :", F(c), [F(a + b), F(a * b), F(c + 1)])
    if k == 1: return (f"Dans un triangle rectangle d'hypoténuse {c} et de côtés {a} et {b}, le cosinus de l'angle adjacent au côté {a} vaut :", fr(a, c), [fr(b, c), fr(a, b), fr(c, a)])
    return (f"Dans un triangle rectangle de côtés {a}, {b} et d'hypoténuse {c}, la tangente de l'angle opposé au côté {a} vaut :", fr(a, b), [fr(b, a), fr(a, c), fr(b, c)])
gen("aut", "Pythagore : hypoténuse² = somme des carrés des deux autres côtés. cos = adjacent/hypoténuse, sin = opposé/hypoténuse, tan = opposé/adjacent.", m_trigo, 916)
fixed("aut", "Lire un graphique : identifier les axes et les unités ; dans une boîte à moustaches, lire min, Q1, médiane, Q3, max.", [
    ("Dans un diagramme circulaire, un secteur de 72° représente :", "$20\\,\\%$", "$72\\,\\%$", "$7{,}2\\,\\%$", "$36\\,\\%$"),
    ("Dans un diagramme semi-circulaire, la totalité correspond à :", "$180°$", "$360°$", "$90°$", "$100°$"),
    ("Un nuage de points sert à représenter :", "deux variables pour chaque individu", "une seule valeur", "des pourcentages uniquement", "une évolution sans données"),
    ("Deux boîtes à moustaches ont la même médiane, mais la boîte A est plus large. La série A est :", "plus dispersée", "plus élevée", "plus faible", "identique"),
    ("Sur une courbe de températures, le maximum se lit :", "au point le plus haut", "au point le plus à droite", "à l'origine", "au point le plus bas"),
    ("Dans un diagramme en barres, la hauteur d'une barre indique :", "l'effectif ou la fréquence de la catégorie", "la largeur de la catégorie", "la moyenne", "l'année"),
    ("Si Q1 = 12 et Q3 = 18, au moins la moitié des valeurs est :", "entre 12 et 18", "inférieure à 12", "supérieure à 18", "égale à 15"),
    ("Pour comparer deux distributions, on utilise souvent :", "des boîtes à moustaches", "un patron", "un tableau de variations", "une frise"),
])

# ============================================================ NOMBRES ET CALCULS, ALGÈBRE
fixed("num", "ℕ : entiers naturels ; ℤ : entiers relatifs ; 𝔻 : décimaux ; ℚ : rationnels ; ℝ : réels. √2 et π sont irrationnels ; 1/3 est rationnel mais pas décimal.", [
    ("$\\sqrt{2}$ est :", "irrationnel", "rationnel", "décimal", "entier"),
    ("$\\pi$ appartient à :", "$\\mathbb{R}$ mais pas à $\\mathbb{Q}$", "$\\mathbb{Q}$", "$\\mathbb{D}$", "$\\mathbb{Z}$"),
    ("$\\dfrac{1}{3}$ appartient à :", "$\\mathbb{Q}$ mais pas à $\\mathbb{D}$", "$\\mathbb{D}$", "$\\mathbb{Z}$", "aucun ensemble"),
    ("$-7$ appartient à :", "$\\mathbb{Z}$ mais pas à $\\mathbb{N}$", "$\\mathbb{N}$", "aucun ensemble", "$\\mathbb{N}$ et $\\mathbb{Z}$"),
    ("$0{,}125$ appartient à :", "$\\mathbb{D}$", "$\\mathbb{Z}$", "$\\mathbb{N}$", "aucun"),
    ("$\\sqrt{16}$ appartient à :", "$\\mathbb{N}$", "seulement $\\mathbb{R}$", "seulement $\\mathbb{Q}$", "aucun"),
    ("L'écriture décimale de $\\dfrac{1}{3}$ est :", "illimitée et périodique", "finie", "illimitée non périodique", "égale à $0{,}3$"),
    ("Quelle inclusion est vraie ?", "$\\mathbb{N} \\subset \\mathbb{Z} \\subset \\mathbb{D} \\subset \\mathbb{Q} \\subset \\mathbb{R}$", "$\\mathbb{Q} \\subset \\mathbb{D}$", "$\\mathbb{R} \\subset \\mathbb{Q}$", "$\\mathbb{Z} \\subset \\mathbb{N}$"),
])
def m_absval(r):
    a, b = r.randrange(-15, 16), r.randrange(-15, 16)
    if a == b: b += 3
    k = r.randrange(2)
    if k == 0: return (f"Quelle est la distance entre ${a}$ et ${b}$ sur la droite des réels ?", F(abs(a - b)), [F(abs(a + b)) if abs(a + b) != abs(a - b) else F(abs(a - b) + 1), F(a - b) if a - b != abs(a - b) else F(-(a - b)), F(abs(a) + abs(b) + 1)])
    return (f"Combien vaut $|{a} - ({b})|$ ?", F(abs(a - b)), [F(a - b) if a - b < 0 else F(-(a - b)) if a != b else F(1), F(abs(a) - abs(b)) if abs(a) - abs(b) != abs(a - b) else F(abs(a - b) + 2), F(abs(a + b) + 1)])
gen("num", "|a - b| est la distance entre a et b sur la droite des réels ; une valeur absolue est toujours positive.", m_absval, 920)
def m_encad(r):
    x = r.choice([(math.sqrt(2), "\\sqrt{2}"), (math.pi, "\\pi"), (math.sqrt(3), "\\sqrt{3}"), (math.sqrt(5), "\\sqrt{5}"), (1 / 3, "\\dfrac{1}{3}"), (2 / 7, "\\dfrac{2}{7}")]); n = r.randrange(1, 4)
    lo = math.floor(x[0] * 10 ** n) / 10 ** n; hi = lo + 10 ** -n
    fmt = lambda v: f(round(v, n))
    return (f"Quel est l'encadrement décimal de ${x[1]}$ à $10^{{-{n}}}$ près ?", M(f"{fmt(lo)} < {x[1]} < {fmt(hi)}"), [M(f"{fmt(lo - 10 ** -n)} < {x[1]} < {fmt(lo)}"), M(f"{fmt(hi)} < {x[1]} < {fmt(hi + 10 ** -n)}"), M(f"{fmt(lo)} < {x[1]} < {fmt(lo + 10 ** -(n - 1) if n > 1 else lo + 1)}")])
gen("num", "Un encadrement à 10⁻ⁿ près est un encadrement par deux décimaux qui ont n chiffres après la virgule et diffèrent de 10⁻ⁿ.", m_encad, 921)
fixed("num", "Règles : √(ab) = √a × √b et √(a/b) = √a / √b (a, b ≥ 0) ; √(a²) = |a| ; mais √(a + b) ≠ √a + √b en général.", [
    ("$\\sqrt{(-5)^2}$ =", "$5$", "$-5$", "$25$", "n'existe pas"),
    ("$\\sqrt{a^2}$ =", "$|a|$", "$a$ toujours", "$-a$", "$a^2$"),
    ("$\\sqrt{9 + 16}$ =", "$5$", "$7$", "$25$", "$\\sqrt{9} + \\sqrt{16}$"),
    ("$\\sqrt{4 \\times 25}$ =", "$10$", "$29$", "$100$", "$7$"),
    ("$\\sqrt{\\dfrac{49}{4}}$ =", "$\\dfrac{7}{2}$", "$\\dfrac{49}{2}$", "$\\dfrac{7}{4}$", "$12{,}25$"),
    ("Pour $a, b > 0$, on a toujours :", "$\\sqrt{a + b} < \\sqrt{a} + \\sqrt{b}$", "$\\sqrt{a + b} = \\sqrt{a} + \\sqrt{b}$", "$\\sqrt{a + b} > \\sqrt{a} + \\sqrt{b}$", "rien"),
    ("$(\\sqrt{7})^2$ =", "$7$", "$49$", "$\\sqrt{14}$", "$14$"),
    ("$\\sqrt{3} \\times \\sqrt{12}$ =", "$6$", "$\\sqrt{15}$", "$36$", "$15$"),
])
fixed("num", "On peut additionner membre à membre deux inégalités de même sens ; multiplier par un réel positif conserve le sens, par un réel négatif l'inverse.", [
    ("Si $a < b$, alors $-2a$ … $-2b$ :", "$>$", "$<$", "$=$", "on ne peut pas savoir"),
    ("Si $a < b$, alors $3a$ … $3b$ :", "$<$", "$>$", "$=$", "on ne peut pas savoir"),
    ("Si $a < b$ et $c < d$, alors :", "$a + c < b + d$", "$a + c > b + d$", "$ac < bd$ toujours", "$a - c < b - d$ toujours"),
    ("Si $x > 2$, alors $-x$ :", "$< -2$", "$> -2$", "$> 2$", "$= -2$"),
    ("Si $1 < x < 3$, alors $2x + 1$ est compris entre :", "$3$ et $7$", "$2$ et $6$", "$1$ et $3$", "$4$ et $8$"),
    ("Si $-1 < x < 2$, alors $-x$ est compris entre :", "$-2$ et $1$", "$-1$ et $2$", "$1$ et $-2$ dans cet ordre strict", "$0$ et $2$"),
    ("Résoudre $-4x > 8$ donne :", "$x < -2$", "$x > -2$", "$x > 2$", "$x < 2$"),
    ("Si $0 < a < b$, alors $\\dfrac{1}{a}$ … $\\dfrac{1}{b}$ :", "$>$", "$<$", "$=$", "on ne peut pas savoir"),
])
def m_signe(r):
    a, b = r.randrange(-6, 7), r.randrange(-6, 7)
    if a == b: b += 2
    k = r.randrange(2)
    if k == 0: return (f"Quel est l'ensemble des solutions de $(x - ({a}))(x - ({b})) = 0$ ?", M(f"\\{{{min(a, b)}\\,;\\,{max(a, b)}\\}}"), [M(f"\\{{{-max(a, b)}\\,;\\,{-min(a, b)}\\}}") if a != -b else M(f"\\{{{a}\\}}"), M(f"\\{{{a * b}\\}}"), M("\\varnothing")])
    lo, hi = min(a, b), max(a, b)
    return (f"Quel est l'ensemble des solutions de $(x - ({a}))(x - ({b})) < 0$ ?", M(f"]{lo}\\,;\\,{hi}["), [M(f"]-\\infty\\,;\\,{lo}[ \\cup ]{hi}\\,;\\,+\\infty["), M(f"[{lo}\\,;\\,{hi}]"), M(f"]{-hi}\\,;\\,{-lo}[") if lo != -hi else M(f"]{lo - 1}\\,;\\,{hi + 1}[")])
gen("num", "Un produit est nul si l'un des facteurs est nul ; pour le signe d'un produit ou d'un quotient, on fait un tableau de signes (le produit est négatif entre les racines).", m_signe, 922)
fixed("num", "Démonstrations arithmétiques : un multiple de a s'écrit ka ; un nombre impair 2k + 1 ; on développe puis on factorise pour conclure.", [
    ("Si $m = ka$ et $n = k'a$, alors $m + n$ =", "$(k + k')a$, donc un multiple de $a$", "$kk'a$", "$(k + k')$", "$a^2$"),
    ("Si $n = 2k + 1$, alors $n^2$ =", "$2(2k^2 + 2k) + 1$, donc impair", "$4k^2 + 1$, donc pair", "$2k^2 + 1$", "$4k + 1$"),
    ("Le produit de deux nombres impairs est :", "impair", "pair", "un multiple de 4", "nul"),
    ("La somme de deux nombres pairs est :", "paire", "impaire", "un multiple de 3", "premier"),
    ("La somme de trois entiers consécutifs est toujours un multiple de :", "$3$", "$2$", "$6$", "$5$"),
    ("Si $a$ divise $b$ et $b$ divise $c$, alors :", "$a$ divise $c$", "$c$ divise $a$", "$a = c$", "rien"),
    ("Si $n$ est pair, alors $n^2$ est :", "pair (multiple de 4)", "impair", "premier", "un multiple de 3"),
    ("Pour prouver que $n^2 + n$ est pair, on peut écrire :", "$n^2 + n = n(n + 1)$, produit de deux entiers consécutifs", "$n^2 + n = 2n$", "$n^2 + n = n^3$", "un seul exemple"),
])

# ============================================================ GÉOMÉTRIE
fixed("geo", "Le projeté orthogonal de M sur la droite (d) est le point H de (d) tel que (MH) ⟂ (d) ; c'est le point de (d) le plus proche de M, et MH est la distance de M à (d).", [
    ("Le projeté orthogonal de M sur (d) est le point H de (d) tel que :", "$(MH) \\perp (d)$", "$(MH) \\parallel (d)$", "$MH = 1$", "H est le milieu de (d)"),
    ("Parmi tous les points de (d), le projeté orthogonal H de M est :", "le plus proche de M", "le plus éloigné de M", "quelconque", "à l'infini"),
    ("La distance d'un point M à une droite (d) est :", "la longueur MH, H projeté orthogonal de M", "la longueur d'un segment quelconque", "toujours nulle", "l'angle entre M et (d)"),
    ("Dans un triangle ABC, le projeté orthogonal de A sur (BC) est :", "le pied de la hauteur issue de A", "le milieu de [BC]", "le centre de gravité", "le point B"),
    ("Si M est sur (d), son projeté orthogonal sur (d) est :", "M lui-même", "un autre point", "le milieu", "inexistant"),
    ("Dans un repère orthonormé, le projeté orthogonal de $M(3\\,;\\,5)$ sur l'axe des abscisses est :", "$(3\\,;\\,0)$", "$(0\\,;\\,5)$", "$(3\\,;\\,5)$", "$(5\\,;\\,3)$"),
    ("Dans un repère orthonormé, la distance de $M(3\\,;\\,5)$ à l'axe des abscisses est :", "$5$", "$3$", "$8$", "$\\sqrt{34}$"),
    ("Pourquoi a-t-on $MH \\leqslant MP$ pour tout point P de (d) ?", "car MP est l'hypoténuse du triangle MHP rectangle en H", "car H est le milieu", "par définition du cercle", "car P est plus loin de l'origine"),
])
def m_norme(r):
    a, b = r.choice([(3, 4), (6, 8), (5, 12), (1, 1), (2, 2), (1, 2), (0, 5), (-3, 4)]); k = r.randrange(2)
    n2 = a * a + b * b; n = math.isqrt(n2)
    nm = M(f"{n}") if n * n == n2 else M(f"\\sqrt{{{n2}}}")
    if k == 0: return (f"Dans un repère orthonormé, quelle est la norme du vecteur $\\vec{{u}}({a}\\,;\\,{b})$ ?", nm, [M(f"{abs(a) + abs(b)}") if abs(a) + abs(b) != n else M(f"{n + 1}"), M(f"{n2}"), M(f"\\sqrt{{{abs(a + b)}}}") if abs(a + b) not in (n2, n * n) else M(f"{n2 + 1}")])
    c = r.randrange(2, 5); return (f"Si $\\vec{{u}}({a}\\,;\\,{b})$, quelles sont les coordonnées de ${c}\\vec{{u}}$ ?", M(f"({c * a}\\,;\\,{c * b})"), [M(f"({c + a}\\,;\\,{c + b})"), M(f"({c * a}\\,;\\,{b})"), M(f"({a}\\,;\\,{c * b})")])
gen("geo", "Dans une base orthonormée, ‖u(x ; y)‖ = √(x² + y²) ; k·u a pour coordonnées (kx ; ky).", m_norme, 930)
fixed("geo", "Dans un triangle rectangle, cos²(α) + sin²(α) = 1 (conséquence de Pythagore) ; sin α = cos(90° - α).", [
    ("Pour tout angle aigu $\\alpha$, $\\cos^2\\alpha + \\sin^2\\alpha$ =", "$1$", "$0$", "$2$", "$\\tan\\alpha$"),
    ("Si $\\cos\\alpha = 0{,}6$, alors $\\sin\\alpha$ =", "$0{,}8$", "$0{,}4$", "$0{,}36$", "$1{,}6$"),
    ("Si $\\sin\\alpha = \\dfrac{5}{13}$, alors $\\cos\\alpha$ =", "$\\dfrac{12}{13}$", "$\\dfrac{8}{13}$", "$\\dfrac{13}{5}$", "$\\dfrac{5}{12}$"),
    ("La relation $\\cos^2\\alpha + \\sin^2\\alpha = 1$ se démontre avec :", "le théorème de Pythagore", "le théorème de Thalès", "la droite des milieux", "le produit en croix"),
    ("$\\cos 60°$ =", "$\\dfrac{1}{2}$", "$\\dfrac{\\sqrt{3}}{2}$", "$\\dfrac{\\sqrt{2}}{2}$", "$1$"),
    ("$\\sin 30°$ =", "$\\dfrac{1}{2}$", "$\\dfrac{\\sqrt{3}}{2}$", "$0$", "$1$"),
    ("$\\cos 45°$ =", "$\\dfrac{\\sqrt{2}}{2}$", "$\\dfrac{1}{2}$", "$\\dfrac{\\sqrt{3}}{2}$", "$1$"),
    ("$\\tan\\alpha$ =", "$\\dfrac{\\sin\\alpha}{\\cos\\alpha}$", "$\\sin\\alpha \\times \\cos\\alpha$", "$\\cos\\alpha - \\sin\\alpha$", "$\\dfrac{\\cos\\alpha}{\\sin\\alpha}$"),
])
def m_droite(r):
    a, b = r.randrange(-5, 6), r.randrange(-5, 6); c = r.randrange(-9, 10); k = r.randrange(3)
    if a == 0: a = 2
    if b == 0: b = -1
    if k == 0: return (f"Un vecteur directeur de la droite d'équation ${a}x {'+' if b >= 0 else '-'} {abs(b)}y {'+' if c >= 0 else '-'} {abs(c)} = 0$ est :", M(f"({-b}\\,;\\,{a})"), [M(f"({a}\\,;\\,{b})"), M(f"({b}\\,;\\,{a})"), M(f"({a}\\,;\\,{c})")])
    if k == 1:
        m = r.choice([-4, -3, -2, 2, 3, 4]); p = r.randrange(-6, 7); return (f"Quelle est la pente de la droite d'équation $y = {lin(m, p)}$ ?", F(m), [F(p) if p != m else F(m + 1), F(-m) if m else F(1), F(Fr(1, m)) if m not in (0, 1, -1) else F(m + 2)])
    x0, y0, m = r.randrange(-4, 5), r.randrange(-4, 5), r.choice([-3, -2, 2, 3]); p = y0 - m * x0
    return (f"Équation réduite de la droite de pente ${m}$ passant par $A({x0}\\,;\\,{y0})$ :", M(f"y = {lin(m, p)}"), [M(f"y = {lin(m, y0)}") if y0 != p else M(f"y = {lin(m, p + 1)}"), M(f"y = {lin(x0, y0)}") if (x0, y0) != (m, p) else M(f"y = {lin(m, -p - 1)}"), M(f"y = {lin(-m, p)}")])
gen("geo", "La droite ax + by + c = 0 a pour vecteur directeur (-b ; a) ; la droite y = mx + p a pour pente m ; pour trouver p, remplace x et y par les coordonnées d'un point.", m_droite, 931)
def m_parsec(r):
    m1 = r.choice([-4, -3, -2, 2, 3, 4]); p1 = r.randrange(-5, 6); same = r.random() < 0.5; m2 = m1 if same else m1 + r.choice([-5, 5, 1, -1]); p2 = p1 + r.choice([1, 2, 3, -2])
    return (f"Les droites $y = {lin(m1, p1)}$ et $y = {lin(m2, p2)}$ sont :", "parallèles (même pente)" if same else "sécantes (pentes différentes)", ["sécantes (pentes différentes)" if same else "parallèles (même pente)", "confondues", "perpendiculaires toujours"])
gen("geo", "Deux droites non verticales sont parallèles si elles ont la même pente, sécantes sinon ; parallèles et même ordonnée à l'origine : confondues.", m_parsec, 932)
def m_align(r):
    x1, y1 = r.randrange(-4, 5), r.randrange(-4, 5); u = (r.randrange(1, 4), r.randrange(-3, 4)); t = r.randrange(2, 4)
    al = r.random() < 0.5
    x3, y3 = x1 + t * u[0], y1 + t * u[1] + (0 if al else r.choice([1, -1]))
    return (f"Les points $A({x1}\\,;\\,{y1})$, $B({x1 + u[0]}\\,;\\,{y1 + u[1]})$ et $C({x3}\\,;\\,{y3})$ sont-ils alignés ?", "oui, $\\det(\\overrightarrow{AB}, \\overrightarrow{AC}) = 0$" if al else "non, $\\det(\\overrightarrow{AB}, \\overrightarrow{AC}) \\neq 0$", ["non, $\\det(\\overrightarrow{AB}, \\overrightarrow{AC}) \\neq 0$" if al else "oui, $\\det(\\overrightarrow{AB}, \\overrightarrow{AC}) = 0$", "on ne peut pas savoir", "oui, car ils ont des coordonnées entières"])
gen("geo", "A, B, C sont alignés si et seulement si les vecteurs AB et AC sont colinéaires, c'est-à-dire det(AB, AC) = xy' - yx' = 0.", m_align, 933)

# ============================================================ FONCTIONS
fixed("fon", "Ensemble de définition : on exclut les valeurs qui annulent un dénominateur et celles qui rendent négatif un nombre sous une racine carrée.", [
    ("L'ensemble de définition de $x \\mapsto \\dfrac{1}{x}$ est :", "$\\mathbb{R} \\setminus \\{0\\}$", "$\\mathbb{R}$", "$[0\\,;\\,+\\infty[$", "$]0\\,;\\,+\\infty[$"),
    ("L'ensemble de définition de $x \\mapsto \\sqrt{x}$ est :", "$[0\\,;\\,+\\infty[$", "$\\mathbb{R}$", "$]0\\,;\\,+\\infty[$", "$\\mathbb{R} \\setminus \\{0\\}$"),
    ("L'ensemble de définition de $x \\mapsto \\dfrac{3}{x - 2}$ est :", "$\\mathbb{R} \\setminus \\{2\\}$", "$\\mathbb{R} \\setminus \\{3\\}$", "$\\mathbb{R}$", "$]2\\,;\\,+\\infty[$"),
    ("L'ensemble de définition de $x \\mapsto x^2 + 1$ est :", "$\\mathbb{R}$", "$[0\\,;\\,+\\infty[$", "$\\mathbb{R} \\setminus \\{0\\}$", "$[1\\,;\\,+\\infty[$"),
    ("L'ensemble de définition de $x \\mapsto \\sqrt{x - 5}$ est :", "$[5\\,;\\,+\\infty[$", "$]5\\,;\\,+\\infty[$", "$\\mathbb{R}$", "$]-\\infty\\,;\\,5]$"),
    ("L'ensemble de définition de $x \\mapsto x^3$ est :", "$\\mathbb{R}$", "$[0\\,;\\,+\\infty[$", "$\\mathbb{R}^*$", "$\\mathbb{N}$"),
    ("L'ensemble de définition de $x \\mapsto |x|$ est :", "$\\mathbb{R}$", "$[0\\,;\\,+\\infty[$", "$\\mathbb{R}^*$", "$\\mathbb{Z}$"),
    ("L'ensemble de définition de $x \\mapsto \\dfrac{1}{x^2 - 9}$ est :", "$\\mathbb{R} \\setminus \\{-3\\,;\\,3\\}$", "$\\mathbb{R} \\setminus \\{9\\}$", "$\\mathbb{R} \\setminus \\{3\\}$", "$\\mathbb{R}$"),
])
fixed("fon", "Fonctions de référence : carré (parabole), inverse (hyperbole), racine carrée, cube, valeur absolue (en V). Sur [0 ; 1], x³ ≤ x² ; sur [1 ; +∞[, x³ ≥ x².", [
    ("La courbe de la fonction inverse s'appelle :", "une hyperbole", "une parabole", "une droite", "un cercle"),
    ("La courbe de la fonction valeur absolue a la forme :", "d'un V", "d'un U arrondi", "d'une droite", "d'un S"),
    ("La fonction racine carrée est :", "croissante sur $[0\\,;\\,+\\infty[$", "décroissante", "paire", "définie sur $\\mathbb{R}$"),
    ("La fonction cube est :", "croissante sur $\\mathbb{R}$", "décroissante sur $\\mathbb{R}$", "paire", "positive"),
    ("La fonction inverse est :", "décroissante sur $]0\\,;\\,+\\infty[$", "croissante sur $]0\\,;\\,+\\infty[$", "définie en 0", "paire"),
    ("Pour $x \\in [0\\,;\\,1]$, on a :", "$x^3 \\leqslant x^2$", "$x^3 \\geqslant x^2$", "$x^3 = x^2$", "$x^3 > 1$"),
    ("Pour $x \\geqslant 1$, on a :", "$x^3 \\geqslant x^2$", "$x^3 \\leqslant x^2$", "$x^3 < 1$", "$x^2 < x$"),
    ("La fonction carré est décroissante sur :", "$]-\\infty\\,;\\,0]$", "$[0\\,;\\,+\\infty[$", "$\\mathbb{R}$", "aucun intervalle"),
])
fixed("fon", "f est paire si f(-x) = f(x) (courbe symétrique par rapport à l'axe des ordonnées) ; impaire si f(-x) = -f(x) (courbe symétrique par rapport à l'origine).", [
    ("La fonction carré est :", "paire", "impaire", "ni paire ni impaire", "constante"),
    ("La fonction cube est :", "impaire", "paire", "ni paire ni impaire", "constante"),
    ("La fonction inverse est :", "impaire", "paire", "ni paire ni impaire", "croissante"),
    ("La fonction valeur absolue est :", "paire", "impaire", "ni l'une ni l'autre", "décroissante"),
    ("La fonction $x \\mapsto x + 1$ est :", "ni paire ni impaire", "paire", "impaire", "constante"),
    ("La courbe d'une fonction paire est symétrique par rapport :", "à l'axe des ordonnées", "à l'origine", "à l'axe des abscisses", "à la droite $y = x$"),
    ("La courbe d'une fonction impaire est symétrique par rapport :", "à l'origine", "à l'axe des ordonnées", "à l'axe des abscisses", "à la droite $y = 1$"),
    ("Si $f$ est paire et $f(3) = 5$, alors $f(-3)$ =", "$5$", "$-5$", "$3$", "$-3$"),
])
def m_variat(r):
    k = r.randrange(3); a, b = r.randrange(-5, 0), r.randrange(1, 6)
    if k == 0: return (f"$f$ est croissante sur $[{a}\\,;\\,{b}]$. Que peut-on dire de $f({a})$ et $f({b})$ ?", M(f"f({a}) \\leqslant f({b})"), [M(f"f({a}) \\geqslant f({b})"), M(f"f({a}) = f({b})"), "on ne peut rien dire"])
    if k == 1: return (f"$f$ est décroissante sur $[{a}\\,;\\,{b}]$. Son maximum sur cet intervalle est atteint en :", M(f"x = {a}"), [M(f"x = {b}"), M("x = 0"), "on ne peut pas savoir"])
    m = r.choice([-3, -2, 2, 3]); return (f"Comment varie $f(x) = {lin(m, b)}$ sur $\\mathbb{{R}}$ ?", "elle est croissante" if m > 0 else "elle est décroissante", ["elle est décroissante" if m > 0 else "elle est croissante", "elle est constante", "elle change de sens en 0"])
gen("fon", "Croissante : les images sont rangées dans le même ordre que les nombres ; décroissante : dans l'ordre inverse. Une fonction affine mx + p est croissante si m > 0, décroissante si m < 0.", m_variat, 940)
def m_tabsig(r):
    a = r.randrange(-6, 7); s = r.choice([1, -1])
    return (f"Quel est le signe de $f(x) = {'' if s == 1 else '-'}(x {'-' if a >= 0 else '+'} {abs(a)})$ ?", f"négatif avant ${a}$, positif après" if s == 1 else f"positif avant ${a}$, négatif après", [f"positif avant ${a}$, négatif après" if s == 1 else f"négatif avant ${a}$, positif après", "toujours positif", f"nul seulement en ${-a}$" if a else "nul seulement en 1"])
gen("fon", "Une fonction affine mx + p change de signe en -p/m : du signe de -m avant, du signe de m après.", m_tabsig, 941)

# ============================================================ STATISTIQUES ET PROBABILITÉS
def m_linmoy(r):
    m = r.randrange(8, 15); a, b = r.choice([2, 3, Fr(1, 2)]), r.randrange(-3, 6)
    return (f"Une série a pour moyenne {m}. On multiplie chaque valeur par ${f(a)}$ puis on ajoute ${b}$. La nouvelle moyenne est :", F(a * m + b), [F(m + b), F(a * m), F(a * (m + b))])
gen("sta", "Linéarité de la moyenne : si chaque valeur x devient ax + b, la moyenne m devient am + b.", m_linmoy, 950)
fixed("sta", "L'écart type mesure la dispersion des valeurs autour de la moyenne : plus il est grand, plus les valeurs sont éloignées de la moyenne. Il s'exprime dans la même unité que les données.", [
    ("L'écart type mesure :", "la dispersion autour de la moyenne", "la valeur la plus fréquente", "la valeur du milieu", "le nombre de valeurs"),
    ("Une série dont toutes les valeurs sont égales a un écart type :", "nul", "égal à 1", "égal à la moyenne", "négatif"),
    ("Deux séries ont la même moyenne ; la série A a un écart type plus grand. Elle est :", "plus dispersée", "plus élevée", "moins dispersée", "identique"),
    ("Si on ajoute 5 à toutes les valeurs, l'écart type :", "ne change pas", "augmente de 5", "est multiplié par 5", "devient nul"),
    ("Si on multiplie toutes les valeurs par 2, l'écart type :", "est multiplié par 2", "ne change pas", "est divisé par 2", "augmente de 2"),
    ("Un écart type peut-il être négatif ?", "non", "oui", "oui si la moyenne est négative", "oui pour les petites séries"),
    ("Avec moyenne et écart type, on décrit une série par :", "sa position et sa dispersion", "sa médiane et ses quartiles", "son effectif seulement", "sa plus grande valeur"),
    ("Pour une série « normale », environ 95 % des valeurs sont dans :", "$[m - 2s\\,;\\,m + 2s]$", "$[m - s\\,;\\,m]$", "$[0\\,;\\,m]$", "$[s\\,;\\,2s]$"),
])
def m_classes(r):
    cls = [(0, 10), (10, 20), (20, 30), (30, 40)]; eff = [r.randrange(1, 10) for _ in cls]; n = sum(eff)
    moy = Fr(sum((a + b) * e for (a, b), e in zip(cls, eff)), 2 * n)
    k = r.randrange(2)
    tab = " ; ".join(f"[{a} ; {b}[ : {e}" for (a, b), e in zip(cls, eff))
    if k == 0: return (f"Série en classes ({tab}). La moyenne calculée avec les centres des classes est environ :", F(round(moy, 1)), [F(round(Fr(sum(eff), 4), 1)), F(round(moy + 5, 1)), F(round(Fr(sum(a * e for (a, b), e in zip(cls, eff)), n), 1)) if round(Fr(sum(a * e for (a, b), e in zip(cls, eff)), n), 1) != round(moy, 1) else F(round(moy - 3, 1))])
    c, i = 0, 0
    while c + eff[i] < n / 2: c += eff[i]; i += 1
    a, b = cls[i]; return (f"Série en classes ({tab}). La classe médiane est :", M(f"[{a}\\,;\\,{b}["), [M(f"[{x}\\,;\\,{y}[") for (x, y) in cls if (x, y) != (a, b)])
gen("sta", "Pour une série en classes, on prend le centre de chaque classe pour calculer la moyenne ; la classe médiane contient la valeur du milieu (effectifs cumulés ≥ moitié).", m_classes, 951)
def m_croise(r):
    a, b, c, d = (r.randrange(5, 40) for _ in range(4)); k = r.randrange(2)
    tab = f"filles : {a} externes, {b} internes ; garçons : {c} externes, {d} internes"
    if k == 0: return (f"Tableau croisé ({tab}). Parmi les filles, la fréquence des internes est :", fr(b, a + b), [fr(b, a + b + c + d), fr(b, b + d), fr(a, a + b)])
    return (f"Tableau croisé ({tab}). La fréquence marginale des internes (sur tout l'effectif) est :", fr(b + d, a + b + c + d), [fr(b, a + b), fr(d, c + d), fr(b + d, a + c)])
gen("sta", "Fréquence conditionnelle : on se restreint à une ligne ou une colonne (« parmi les filles ») ; fréquence marginale : par rapport à l'effectif total.", m_croise, 952)
fixed("sta", "P_A(B) = P(A ∩ B) / P(A) ; sur un arbre, la probabilité d'un chemin est le produit des probabilités des branches. Ne pas confondre P_A(B) et P_B(A).", [
    ("$P_A(B)$ se lit :", "probabilité de B sachant A", "probabilité de A sachant B", "probabilité de A et B", "probabilité de A ou B"),
    ("$P_A(B)$ =", "$\\dfrac{P(A \\cap B)}{P(A)}$", "$\\dfrac{P(A \\cap B)}{P(B)}$", "$P(A) \\times P(B)$", "$P(A) + P(B)$"),
    ("$P(A) = 0{,}5$ et $P_A(B) = 0{,}4$. Alors $P(A \\cap B)$ =", "$0{,}2$", "$0{,}9$", "$0{,}8$", "$0{,}1$"),
    ("Sur un arbre pondéré, la somme des probabilités des branches issues d'un même nœud vaut :", "$1$", "$0$", "$0{,}5$", "le nombre de branches"),
    ("La probabilité d'un chemin d'un arbre s'obtient en :", "multipliant les probabilités des branches", "additionnant les probabilités des branches", "prenant la plus grande", "divisant par 2"),
    ("Un test : P(positif sachant malade) = 0,99. Cela signifie-t-il que P(malade sachant positif) = 0,99 ?", "non, ce sont deux probabilités différentes", "oui, toujours", "oui si la maladie est rare", "oui si le test est bon"),
    ("Une maladie touche 1 % de la population et le test a des faux positifs. Parmi les positifs, beaucoup :", "peuvent ne pas être malades", "sont tous malades", "sont tous sains", "n'existent pas"),
    ("$P(A) = 0{,}3$, $P(A \\cap B) = 0{,}12$. $P_A(B)$ =", "$0{,}4$", "$0{,}036$", "$0{,}42$", "$0{,}18$"),
])
fixed("sta", "Échantillonnage : la fréquence f observée sur un échantillon de taille n fluctue ; dans environ 95 % des échantillons, |f - p| ≤ 1/√n (loi des grands nombres : f se rapproche de p quand n grandit).", [
    ("Pour un échantillon de taille 100, l'écart $\\dfrac{1}{\\sqrt{n}}$ vaut :", "$0{,}1$", "$0{,}01$", "$10$", "$1$"),
    ("Pour un échantillon de taille 400, l'écart $\\dfrac{1}{\\sqrt{n}}$ vaut :", "$0{,}05$", "$0{,}02$", "$0{,}0025$", "$20$"),
    ("Quand la taille de l'échantillon augmente, la fluctuation des fréquences :", "diminue", "augmente", "reste la même", "devient infinie"),
    ("La loi des grands nombres dit que, sur un très grand nombre d'essais, la fréquence :", "se rapproche de la probabilité", "vaut toujours 0,5", "s'éloigne de la probabilité", "dépasse 1"),
    ("On estime une proportion inconnue $p$ par :", "la fréquence observée sur un échantillon", "une valeur choisie au hasard", "toujours 0,5", "le nombre d'essais"),
    ("Avec $p = 0{,}5$ et $n = 100$, dans environ 95 % des échantillons la fréquence est comprise entre :", "$0{,}4$ et $0{,}6$", "$0{,}49$ et $0{,}51$", "$0$ et $1$", "$0{,}3$ et $0{,}7$"),
    ("Un échantillon aléatoire de taille $n$ est obtenu en :", "répétant $n$ fois la même expérience de façon indépendante", "faisant une seule expérience", "choisissant les résultats", "copiant un autre échantillon"),
    ("Pour diviser par 2 la fluctuation, il faut multiplier la taille de l'échantillon par :", "$4$", "$2$", "$\\sqrt{2}$", "$8$"),
])
