# Compléments 1ère spécialité (BO n°14 du 2 avril 2026) : un type de questions par point du programme non couvert.
import random, math
from fractions import Fraction as Fr
THEMES = {"alg": ("Algèbre", "C0392B"), "ana": ("Analyse", "C77F0A"), "geo": ("Géométrie", "1F6FA8"),
          "pro": ("Probabilités et statistiques", "2E7D6B"), "log": ("Vocabulaire ensembliste et logique", "34495E"),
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
# ============================================================ LOGIQUE
fixed("log", "« P ⟹ Q » : P est une condition suffisante pour Q, et Q est une condition nécessaire pour P.", [
    ("« Être un carré » est, pour « être un rectangle », une condition :", "suffisante mais pas nécessaire", "nécessaire mais pas suffisante", "nécessaire et suffisante", "ni nécessaire ni suffisante"),
    ("« $x > 2$ » est, pour « $x > 0$ », une condition :", "suffisante", "nécessaire seulement", "ni l'une ni l'autre", "équivalente"),
    ("« $x^2 = 4$ » est, pour « $x = 2$ », une condition :", "nécessaire mais pas suffisante", "suffisante", "nécessaire et suffisante", "ni l'une ni l'autre"),
    ("« $2x = 8$ » est, pour « $x = 4$ », une condition :", "nécessaire et suffisante", "seulement nécessaire", "seulement suffisante", "ni l'une ni l'autre"),
    ("« Être divisible par 4 » est, pour « être pair », une condition :", "suffisante", "nécessaire", "nécessaire et suffisante", "ni l'une ni l'autre"),
    ("Si P ⟹ Q, alors Q est une condition … pour P :", "nécessaire", "suffisante", "contraire", "inutile"),
    ("Une condition nécessaire et suffisante correspond à :", "une équivalence", "une implication seule", "une négation", "un contre-exemple"),
    ("« Avoir 18 ans ou plus » est, pour « avoir le droit de vote en France », une condition :", "nécessaire (mais il faut aussi la nationalité…)", "suffisante", "inutile", "contraire"),
])
fixed("log", "Une identité est vraie pour toutes les valeurs ; une équation n'est vraie que pour certaines valeurs (inconnue) ; un paramètre est une lettre fixée dans un problème.", [
    ("$(x + 1)^2 = x^2 + 2x + 1$ est :", "une identité (vraie pour tout $x$)", "une équation à résoudre", "une définition", "fausse"),
    ("$x^2 + 2x = 3$ est :", "une équation", "une identité", "toujours vraie", "toujours fausse"),
    ("Dans $f(x) = mx + 2$ où l'on étudie les droites selon $m$, la lettre $m$ est :", "un paramètre", "l'inconnue", "la variable", "une constante universelle"),
    ("Dans l'équation $3x - 1 = 5$, $x$ est :", "une inconnue", "un paramètre", "une variable libre", "une constante"),
    ("Dans $f : x \\mapsto x^2$, la lettre $x$ est :", "une variable", "une inconnue", "un paramètre", "un nombre fixé"),
    ("$a^2 - b^2 = (a - b)(a + b)$ est :", "une identité", "une équation", "une inéquation", "fausse en général"),
    ("Résoudre une équation, c'est :", "trouver toutes les valeurs de l'inconnue qui la vérifient", "la développer", "montrer qu'elle est toujours vraie", "trouver un paramètre"),
    ("« Pour tout réel $x$, $x^2 \\geqslant 0$ » contient une quantification :", "universelle", "existentielle", "aucune", "conditionnelle"),
])
fixed("log", "Négation : « pour tout x, P(x) » devient « il existe x tel que non P(x) » ; « il existe x, P(x) » devient « pour tout x, non P(x) ».", [
    ("La négation de « tous les élèves ont réussi » est :", "« au moins un élève n'a pas réussi »", "« aucun élève n'a réussi »", "« tous ont échoué »", "« un élève a réussi »"),
    ("La négation de « il existe un réel $x$ tel que $x^2 < 0$ » est :", "« pour tout réel $x$, $x^2 \\geqslant 0$ »", "« pour tout réel $x$, $x^2 < 0$ »", "« il existe $x$ tel que $x^2 \\geqslant 0$ »", "« $x^2 = 0$ »"),
    ("La négation de « pour tout $n$, $u_n > 0$ » est :", "« il existe $n$ tel que $u_n \\leqslant 0$ »", "« pour tout $n$, $u_n < 0$ »", "« il existe $n$ tel que $u_n > 0$ »", "« $u_n = 0$ »"),
    ("La négation de « certains triangles sont rectangles » est :", "« aucun triangle n'est rectangle »", "« tous les triangles sont rectangles »", "« certains triangles ne sont pas rectangles »", "« un triangle est rectangle »"),
    ("La négation de « $f$ est positive sur $\\mathbb{R}$ » est :", "« il existe $x$ tel que $f(x) < 0$ »", "« $f$ est négative sur $\\mathbb{R}$ »", "« pour tout $x$, $f(x) < 0$ »", "« $f(0) = 0$ »"),
    ("Pour prouver qu'une affirmation « pour tout… » est fausse, on donne :", "un contre-exemple", "une démonstration générale", "rien", "deux exemples"),
    ("Le raisonnement par contraposée prouve « P ⟹ Q » en prouvant :", "« non Q ⟹ non P »", "« Q ⟹ P »", "« non P ⟹ non Q »", "« P et Q »"),
    ("Pour prouver « si $n^2$ est pair, alors $n$ est pair », on montre souvent par contraposée que :", "si $n$ est impair, alors $n^2$ est impair", "si $n$ est pair, alors $n^2$ est pair", "$n^2$ est toujours pair", "$n$ est toujours pair"),
])
# ============================================================ ALGORITHMIQUE ET PROGRAMMATION
fixed("algo", "Une liste Python se crée en extension [1, 4, 9], par ajouts avec append, ou en compréhension [k**2 for k in range(n)].", [
    ("Que contient " + PY("[k**2 for k in range(4)]") + " ?", PY("[0, 1, 4, 9]"), PY("[1, 4, 9, 16]"), PY("[0, 2, 4, 6]"), PY("[4]")),
    ("Que contient " + PY("[2*k+1 for k in range(3)]") + " ?", PY("[1, 3, 5]"), PY("[2, 4, 6]"), PY("[0, 1, 2]"), PY("[3, 5, 7]")),
    ("Après " + PY("L = [3, 5]") + " puis " + PY("L.append(8)") + ", " + PY("L") + " vaut :", PY("[3, 5, 8]"), PY("[8, 3, 5]"), PY("[3, 8, 5]"), PY("[11, 5]")),
    ("Que renvoie " + PY("len([4, 7, 1, 9])") + " ?", "$4$", "$21$", "$9$", "$3$"),
    ("Que contient " + PY("[k for k in range(10) if k % 3 == 0]") + " ?", PY("[0, 3, 6, 9]"), PY("[3, 6, 9]"), PY("[0, 3, 6]"), PY("[1, 4, 7]")),
    ("Pour créer une liste vide, on écrit :", PY("L = []"), PY("L = 0"), PY("L = ()"), PY("L = [0]")),
    ("Après " + PY("L = [1, 2, 3]") + " puis " + PY("L.pop()") + ", " + PY("L") + " vaut :", PY("[1, 2]"), PY("[2, 3]"), PY("[1, 2, 3]"), PY("[]")),
    ("Une liste permet de stocker :", "plusieurs valeurs dans une seule variable", "une seule valeur", "uniquement du texte", "uniquement des booléens"),
])
fixed("algo", "Les indices d'une liste commencent à 0 : L[0] est le premier élément, L[-1] le dernier ; for x in L parcourt les éléments, for i in range(len(L)) les indices.", [
    ("Avec " + PY("L = [5, 8, 2, 7]") + ", que vaut " + PY("L[1]") + " ?", "$8$", "$5$", "$2$", "$7$"),
    ("Avec " + PY("L = [5, 8, 2, 7]") + ", que vaut " + PY("L[-1]") + " ?", "$7$", "$5$", "$2$", "une erreur"),
    ("Avec " + PY("L = [5, 8, 2, 7]") + ", que vaut " + PY("L[0] + L[3]") + " ?", "$12$", "$13$", "$7$", "$10$"),
    ("Que calcule " + PY("s = 0") + " puis " + PY("for x in L: s = s + x") + " ?", "la somme des éléments de L", "le nombre d'éléments", "le plus grand élément", "le dernier élément"),
    ("Avec " + PY("L = [3, 1, 4]") + ", après " + PY("L[1] = 9") + ", " + PY("L") + " vaut :", PY("[3, 9, 4]"), PY("[9, 1, 4]"), PY("[3, 1, 9]"), PY("[3, 1, 4, 9]")),
    ("L'indice du dernier élément d'une liste de longueur $n$ est :", "$n - 1$", "$n$", "$1$", "$0$"),
    ("Que fait " + PY("for i in range(len(L)): print(i)") + " ?", "affiche les indices 0, 1, …, len(L) - 1", "affiche les éléments", "affiche len(L)", "rien"),
    ("Pour trouver le maximum d'une liste en la parcourant, on garde :", "le plus grand élément rencontré jusque-là", "le premier élément seulement", "la somme", "le nombre d'éléments"),
])
def m_seuil(r):
    u0 = r.randrange(50, 200); q = r.choice([2, 3]); lim = u0 * q ** r.randrange(3, 7) - r.randrange(1, 20)
    n, u = 0, u0
    while u <= lim: u *= q; n += 1
    return (f"Que renvoie l'algorithme de seuil : {PY(f'u, n = {u0}, 0')} puis {PY(f'while u <= {lim}: u, n = {q}*u, n+1')}, et on renvoie {PY('n')} ?", F(n), [F(n - 1), F(n + 1), F(u)])
gen("algo", "Un algorithme de seuil calcule les termes successifs d'une suite tant que la condition est vraie et renvoie le premier rang n où elle devient fausse.", m_seuil, 1001)

# ============================================================ AUTOMATISMES
def m_taux(r):
    k = r.randrange(3); v = r.choice([80, 120, 150, 200, 250, 400, 500]); t = r.choice([10, 20, 25, 30, 40, 50])
    if k == 0: return (f"Après une hausse de {t} %, un prix vaut {f(v * Fr(100 + t, 100))} €. Le prix initial était :", M(f"{v}\\text{{ €}}"), [M(f"{f(v * Fr(100 + t, 100) * Fr(100 - t, 100))}\\text{{ €}}"), M(f"{f(v * Fr(100 + t, 100) - t)}\\text{{ €}}"), M(f"{f(v * Fr(100 + t, 100) * Fr(100 + t, 100))}\\text{{ €}}")])
    if k == 1: a = v; b = v * Fr(100 + t, 100); return (f"Une grandeur passe de {a} à {f(b)}. Le taux d'évolution est :", M(f"+{t}\\,\\%"), [M(f"+{f(b - a)}\\,\\%"), M(f"+{f(round(Fr(t * 100, 100 + t), 1))}\\,\\%"), M(f"-{t}\\,\\%")])
    t2 = r.choice([10, 20, 50]); c = Fr(100 + t, 100) * Fr(100 - t2, 100); return (f"Une hausse de {t} % suivie d'une baisse de {t2} % équivaut à une évolution globale de :", M(f"{'+' if c >= 1 else ''}{f((c - 1) * 100)}\\,\\%"), [M(f"{'+' if t - t2 >= 0 else ''}{t - t2}\\,\\%"), M(f"{'+' if t + t2 >= 0 else ''}{t + t2}\\,\\%"), M(f"{f((c - 1) * 100 + 5)}\\,\\%")])
gen("aut", "Taux t : valeur finale = valeur initiale × (1 + t) ; évolutions successives : on multiplie les coefficients ; valeur initiale = valeur finale ÷ (1 + t).", m_taux, 1010)
def m_reciproque(r):
    t = r.choice([20, 25, 50, 100, 60, 10, -20, -50, -25, -60])
    c = Fr(100 + t, 100); rec = (1 / c - 1) * 100
    word = "hausse" if t > 0 else "baisse"; w2 = "baisse" if t > 0 else "hausse"
    return (f"Quelle {w2} annule une {word} de {abs(t)} % ?", M(f"{f(round(abs(rec), 2))}\\,\\%"), [M(f"{abs(t)}\\,\\%"), M(f"{f(round(abs(rec), 2) + 5)}\\,\\%"), M(f"{f(Fr(abs(t), 2))}\\,\\%")])
gen("aut", "L'évolution réciproque d'une évolution de coefficient c a pour coefficient 1/c : après +25 % (× 1,25), il faut × 0,8, soit -20 %.", m_reciproque, 1011)
def m_signaff(r):
    a, b = r.randrange(-5, 6), r.randrange(-5, 6)
    if a == b: b += 2
    s = r.choice([1, -1])
    lo, hi = min(a, b), max(a, b)
    ans = f"négative entre ${lo}$ et ${hi}$" if s == 1 else f"positive entre ${lo}$ et ${hi}$"
    other = f"positive entre ${lo}$ et ${hi}$" if s == 1 else f"négative entre ${lo}$ et ${hi}$"
    return (f"L'expression ${'' if s == 1 else '-'}(x {'-' if a >= 0 else '+'} {abs(a)})(x {'-' if b >= 0 else '+'} {abs(b)})$ est :", ans, [other, "toujours positive", "toujours négative"])
gen("aut", "Un produit de deux facteurs du premier degré (ou un trinôme factorisé) est du signe de a à l'extérieur des racines et du signe contraire entre les racines.", m_signaff, 1012)
def m_coefdir(r):
    x1, y1 = r.randrange(-5, 5), r.randrange(-5, 6); dx = r.randrange(1, 5); m = r.choice([-3, -2, -1, 1, 2, 3, Fr(1, 2)]); x2 = x1 + dx; y2 = y1 + m * dx
    if Fr(y2).denominator != 1: x2 = x1 + 2; y2 = y1 + m * 2
    return (f"Le coefficient directeur de la droite passant par $A({x1}\\,;\\,{y1})$ et $B({x2}\\,;\\,{f(y2)})$ est :", F(m), [F(1 / m) if m not in (1, -1) else F(m * 2), F(-m), F(y2 - y1)])
gen("aut", "Coefficient directeur de (AB) : (y_B - y_A) ÷ (x_B - x_A).", m_coefdir, 1013)
fixed("aut", "P(A ∩ B) : A et B ; P_A(B) : B sachant A ; P_B(A) : A sachant B. Dans un tableau croisé, on divise par l'effectif total ou par celui de la ligne/colonne.", [
    ("Dans un lycée, 60 % des élèves sont des filles et 30 % des filles font du sport. 30 % représente :", "$P_F(S)$", "$P(F \\cap S)$", "$P_S(F)$", "$P(S)$"),
    ("Avec les mêmes données, la proportion d'élèves qui sont des filles sportives est :", "$0{,}18$", "$0{,}3$", "$0{,}9$", "$0{,}5$"),
    ("Tableau : 40 filles dont 10 sportives, 60 garçons dont 30 sportifs. $P_{\\text{sportif}}(\\text{fille})$ =", "$\\dfrac{1}{4}$", "$\\dfrac{1}{10}$", "$\\dfrac{2}{5}$", "$\\dfrac{3}{4}$"),
    ("Tableau : 40 filles dont 10 sportives, 60 garçons dont 30 sportifs. $P(\\text{fille} \\cap \\text{sportif})$ =", "$0{,}1$", "$0{,}25$", "$0{,}4$", "$0{,}3$"),
    ("Tableau : 40 filles dont 10 sportives, 60 garçons dont 30 sportifs. $P_{\\text{fille}}(\\text{sportif})$ =", "$0{,}25$", "$0{,}1$", "$0{,}4$", "$0{,}75$"),
    ("$P_A(B)$ et $P_B(A)$ sont-elles égales en général ?", "non", "oui", "oui si $P(A) = 0{,}5$", "toujours"),
    ("Dans un arbre, la probabilité inscrite sur la branche de A vers B est :", "$P_A(B)$", "$P(A \\cap B)$", "$P(B)$", "$P_B(A)$"),
    ("$P(A \\cap B)$ =", "$P(A) \\times P_A(B)$", "$P(A) + P_A(B)$", "$P_A(B)$", "$\\dfrac{P(A)}{P(B)}$"),
])

# ============================================================ ALGÈBRE
fixed("alg", "Une suite peut être définie de façon explicite (uₙ = f(n)) ou par récurrence (u_{n+1} = f(uₙ) et u₀ donné) ; on peut aussi la générer par un algorithme ou un motif.", [
    ("$u_n = 3n + 2$ est une définition :", "explicite", "par récurrence", "par algorithme seulement", "géométrique"),
    ("$u_0 = 1$ et $u_{n+1} = 2u_n + 1$ est une définition :", "par récurrence", "explicite", "impossible", "constante"),
    ("Avec une définition par récurrence, pour calculer $u_{10}$ il faut :", "calculer les termes précédents un par un", "remplacer $n$ par 10 directement", "connaître $u_{11}$", "c'est impossible"),
    ("Avec $u_n = n^2 - 1$, le terme $u_5$ vaut :", "$24$", "$25$", "$9$", "$16$"),
    ("Un motif : 1 carré, puis 4, puis 9, puis 16 carrés… À l'étape $n$ (en partant de 1), on a :", "$n^2$ carrés", "$3n$ carrés", "$2n$ carrés", "$n + 3$ carrés"),
    ("La suite de Fibonacci est définie par $F_0 = 0$, $F_1 = 1$ et :", "$F_{n+2} = F_{n+1} + F_n$", "$F_{n+1} = 2F_n$", "$F_n = n^2$", "$F_{n+1} = F_n + 1$"),
    ("Les termes de Fibonacci 0, 1, 1, 2, 3, 5, 8 sont suivis de :", "$13$", "$11$", "$16$", "$10$"),
    ("Dans la suite de Syracuse, si $u_n$ est pair alors $u_{n+1} = u_n / 2$, sinon $u_{n+1} = 3u_n + 1$. Après 6, on obtient :", "$3$", "$19$", "$12$", "$2$"),
])
fixed("alg", "Suite arithmétique ↔ croissance linéaire (fonction affine) ; suite géométrique ↔ croissance exponentielle. Une suite peut tendre vers l'infini, vers une limite finie, ou ne pas avoir de limite.", [
    ("Un salaire augmente de 50 € par an : la suite des salaires est :", "arithmétique", "géométrique", "constante", "ni l'une ni l'autre"),
    ("Un salaire augmente de 2 % par an : la suite des salaires est :", "géométrique de raison 1,02", "arithmétique de raison 2", "géométrique de raison 2", "arithmétique de raison 1,02"),
    ("Les points $(n\\,;\\,u_n)$ d'une suite arithmétique sont :", "alignés", "sur une parabole", "sur un cercle", "au hasard"),
    ("La suite $u_n = \\left(\\dfrac{1}{2}\\right)^n$ semble tendre vers :", "$0$", "$\\dfrac{1}{2}$", "$1$", "$+\\infty$"),
    ("La suite $u_n = 2^n$ semble tendre vers :", "$+\\infty$", "$0$", "$2$", "$1$"),
    ("La suite $u_n = (-1)^n$ :", "n'a pas de limite", "tend vers $0$", "tend vers $1$", "tend vers $+\\infty$"),
    ("La suite $u_n = 3 + \\dfrac{1}{n}$ ($n \\geqslant 1$) semble tendre vers :", "$3$", "$0$", "$4$", "$+\\infty$"),
    ("À long terme, une croissance exponentielle (raison > 1) dépasse toujours :", "une croissance linéaire", "aucune autre", "une constante seulement si elle est petite", "rien"),
])
fixed("alg", "Choisir la forme d'un trinôme : développée pour f(0) ; canonique a(x - α)² + β pour le sommet et l'extremum ; factorisée a(x - x₁)(x - x₂) pour les racines et le signe.", [
    ("Pour trouver le sommet de la parabole, la forme la plus adaptée est :", "la forme canonique", "la forme développée", "la forme factorisée", "aucune"),
    ("Pour résoudre $f(x) = 0$, la forme la plus adaptée est :", "la forme factorisée", "la forme canonique", "la forme développée", "aucune"),
    ("Pour calculer $f(0)$, la forme la plus adaptée est :", "la forme développée", "la forme canonique", "la forme factorisée", "aucune"),
    ("$f(x) = 2(x - 3)^2 + 1$ a pour minimum :", "$1$, atteint en $x = 3$", "$3$, atteint en $x = 1$", "$2$", "$-3$"),
    ("$f(x) = -(x + 1)^2 + 4$ a pour maximum :", "$4$, atteint en $x = -1$", "$-1$", "$4$, atteint en $x = 1$", "$1$"),
    ("$f(x) = 3(x - 1)(x + 2)$ s'annule en :", "$1$ et $-2$", "$-1$ et $2$", "$3$", "$1$ seulement"),
    ("Un trinôme qui s'annule en 2 et 5 et vaut $-10$ en 0 est :", "$-(x - 2)(x - 5)$", "$(x - 2)(x - 5)$", "$(x + 2)(x + 5)$", "$-(x + 2)(x + 5)$"),
    ("Une racine évidente de $x^2 - 5x + 4$ est :", "$1$", "$2$", "$-1$", "$5$"),
])

# ============================================================ ANALYSE
def m_tauxvar(r):
    a, b, c = r.randrange(1, 4), r.randrange(-3, 4), r.randrange(-5, 6); x1 = r.randrange(-2, 3); h = r.randrange(1, 4); x2 = x1 + h
    fx = lambda x: a * x * x + b * x + c
    return (f"Quel est le taux de variation de $f(x) = {a if a > 1 else ''}x^2 {'+' if b >= 0 else '-'} {abs(b)}x {'+' if c >= 0 else '-'} {abs(c)}$ entre ${x1}$ et ${x2}$ ?", F(Fr(fx(x2) - fx(x1), h)), [F(fx(x2) - fx(x1)) if h != 1 else F(fx(x2) - fx(x1) + 1), F(Fr(fx(x2) + fx(x1), h)), F(2 * a * x1 + b)])
gen("ana", "Taux de variation entre a et b : (f(b) - f(a)) ÷ (b - a) ; c'est la pente de la sécante passant par les points d'abscisses a et b.", m_tauxvar, 1020)
def m_approx(r):
    k = r.randrange(2)
    if k == 0: a = r.randrange(2, 10); h = r.choice([Fr(1, 10), Fr(1, 100), Fr(2, 100)]); return (f"Avec $f(x) = x^2$, l'approximation affine de $f({f(a + h)})$ au voisinage de ${a}$ est :", F(a * a + 2 * a * h), [F(a * a), F(a * a + h), F((a + h) * 2)])
    a = r.choice([4, 9, 16, 25, 36, 49, 64, 81, 100]); h = r.choice([Fr(1, 10), Fr(2, 10), Fr(1, 100)]); s = int(a ** 0.5); return (f"Avec $f(x) = \\sqrt{{x}}$, $f'(x) = \\dfrac{{1}}{{2\\sqrt{{x}}}}$. L'approximation affine de $\\sqrt{{{f(a + h)}}}$ est :", F(s + h / (2 * s)), [F(s + h), F(s + h * 2 * s), F(s)])
gen("ana", "Approximation affine : f(a + h) ≈ f(a) + f'(a) × h pour h proche de 0.", m_approx, 1021)
def m_deriv2(r):
    k = r.randrange(4); a, b = r.randrange(1, 6), r.randrange(-5, 6)
    if k == 0: n = r.randrange(2, 6); return (f"Dérivée de $f(x) = (\\,{a}x {'+' if b >= 0 else '-'} {abs(b)}\\,)^{n}$ :", M(f"{n * a}({a}x {'+' if b >= 0 else '-'} {abs(b)})^{{{n - 1}}}"), [M(f"{n}({a}x {'+' if b >= 0 else '-'} {abs(b)})^{{{n - 1}}}"), M(f"{n * a}({a}x {'+' if b >= 0 else '-'} {abs(b)})^{{{n}}}"), M(f"{a}^{n}x^{{{n - 1}}}")])
    if k == 1: n = r.randrange(2, 6); return (f"Dérivée de $f(x) = \\dfrac{{1}}{{x^{n}}}$ (pour $x \\neq 0$) :", M(f"-\\dfrac{{{n}}}{{x^{{{n + 1}}}}}"), [M(f"\\dfrac{{{n}}}{{x^{{{n + 1}}}}}"), M(f"-\\dfrac{{1}}{{{n}x^{{{n - 1}}}}}"), M(f"-\\dfrac{{{n}}}{{x^{{{n - 1}}}}}")])
    if k == 2: return (f"Dérivée de $f(x) = \\dfrac{{1}}{{{a}x {'+' if b >= 0 else '-'} {abs(b)}}}$ :", M(f"-\\dfrac{{{a}}}{{({a}x {'+' if b >= 0 else '-'} {abs(b)})^2}}"), [M(f"\\dfrac{{{a}}}{{({a}x {'+' if b >= 0 else '-'} {abs(b)})^2}}"), M(f"-\\dfrac{{1}}{{({a}x {'+' if b >= 0 else '-'} {abs(b)})^2}}"), M(f"\\dfrac{{1}}{{{a}}}")])
    c, d = r.randrange(1, 6), r.randrange(1, 6); return (f"Dérivée de $f(x) = \\dfrac{{x + {c}}}{{x + {d}}}$ :", M(f"\\dfrac{{{d - c}}}{{(x + {d})^2}}"), [M(f"\\dfrac{{{c - d}}}{{(x + {d})^2}}"), M("1"), M(f"\\dfrac{{{c + d}}}{{(x + {d})^2}}")] if c != d else [M(f"\\dfrac{{1}}{{(x + {d})^2}}"), M("1"), M(f"\\dfrac{{{2 * c}}}{{(x + {d})^2}}")])
gen("ana", "(u/v)' = (u'v - uv')/v² ; (1/v)' = -v'/v² ; (xⁿ)' = nxⁿ⁻¹ pour n entier relatif ; [g(ax + b)]' = a × g'(ax + b).", m_deriv2, 1022)
fixed("ana", "Le nombre dérivé f'(a) est la pente de la tangente en a ; en contexte, c'est une vitesse instantanée ou un coût marginal. Les fonctions racine carrée et valeur absolue ne sont pas dérivables en 0.", [
    ("Si $d(t)$ est la distance parcourue, $d'(t)$ représente :", "la vitesse instantanée", "la distance totale", "l'accélération moyenne", "la durée"),
    ("Si $C(q)$ est le coût de production de $q$ objets, $C'(q)$ s'interprète comme :", "le coût marginal", "le coût moyen", "le bénéfice", "le prix de vente"),
    ("Sur la courbe, la tangente au point d'abscisse 2 passe par (2 ; 3) et (4 ; 7). Alors $f'(2)$ =", "$2$", "$3$", "$7$", "$\\dfrac{1}{2}$"),
    ("Si la tangente en $a$ est horizontale, alors :", "$f'(a) = 0$", "$f(a) = 0$", "$f'(a) = 1$", "$f$ n'est pas dérivable en $a$"),
    ("La fonction racine carrée est-elle dérivable en 0 ?", "non", "oui, $f'(0) = 0$", "oui, $f'(0) = 1$", "oui, $f'(0) = \\dfrac{1}{2}$"),
    ("La fonction valeur absolue est-elle dérivable en 0 ?", "non (pointe en 0)", "oui", "oui, avec $f'(0) = 1$", "oui, avec $f'(0) = -1$"),
    ("Une tangente de pente négative indique que la fonction est localement :", "décroissante", "croissante", "constante", "nulle"),
    ("Le nombre dérivé est la limite, quand $h$ tend vers 0, de :", "$\\dfrac{f(a + h) - f(a)}{h}$", "$f(a + h) - f(a)$", "$\\dfrac{f(a)}{h}$", "$f(a) \\times h$"),
])
fixed("ana", "En un extremum (dans un intervalle ouvert), f'(a) = 0 et la tangente est horizontale. Pour comparer deux courbes, on étudie le signe de f(x) - g(x).", [
    ("Si $f$ admet un maximum en $a$ (intérieur à l'intervalle) et est dérivable, alors :", "$f'(a) = 0$", "$f(a) = 0$", "$f'(a) > 0$", "$f'(a) < 0$"),
    ("Si $f'(a) = 0$, $f$ admet-elle forcément un extremum en $a$ ?", "non (exemple : $x^3$ en 0)", "oui, toujours", "oui, un maximum", "oui, un minimum"),
    ("Si $f'$ s'annule en $a$ en passant du signe + au signe $-$, alors $f$ admet en $a$ :", "un maximum local", "un minimum local", "aucun extremum", "une racine"),
    ("Pour savoir si la courbe de $f$ est au-dessus de celle de $g$, on étudie :", "le signe de $f(x) - g(x)$", "le signe de $f'(x)$", "$f(0)$ et $g(0)$", "les racines de $f$"),
    ("Si $f(x) - g(x) > 0$ sur un intervalle, alors sur cet intervalle :", "la courbe de $f$ est au-dessus de celle de $g$", "les courbes se coupent", "la courbe de $f$ est en dessous", "$f = g$"),
    ("Si $f' > 0$ sur un intervalle, $f$ y est :", "strictement croissante", "strictement décroissante", "constante", "positive"),
    ("Si $f' = 0$ sur un intervalle, $f$ y est :", "constante", "nulle", "croissante", "décroissante"),
    ("Pour démontrer que $e^x \\geqslant x + 1$, on étudie les variations de :", "$g(x) = e^x - x - 1$", "$e^x$", "$x + 1$", "$e^x + x + 1$"),
])
fixed("ana", "exp est l'unique fonction dérivable sur ℝ telle que f' = f et f(0) = 1 ; exp(x + y) = exp(x)exp(y), exp(x) × exp(-x) = 1, e = exp(1) ≈ 2,718, et (1 + 1/n)ⁿ tend vers e.", [
    ("La fonction exponentielle vérifie :", "$f' = f$ et $f(0) = 1$", "$f' = 1$ et $f(0) = 0$", "$f' = -f$", "$f(1) = 0$"),
    ("$e^0$ =", "$1$", "$0$", "$e$", "$-1$"),
    ("$e \\approx$", "$2{,}718$", "$3{,}14$", "$1{,}618$", "$2{,}5$"),
    ("$e^x \\times e^{-x}$ =", "$1$", "$0$", "$e^{x^2}$", "$-1$"),
    ("$\\dfrac{e^{5}}{e^{2}}$ =", "$e^3$", "$e^{2{,}5}$", "$e^7$", "$e^{10}$"),
    ("$\\left(1 + \\dfrac{1}{n}\\right)^n$ se rapproche, quand $n$ devient grand, de :", "$e$", "$1$", "$+\\infty$", "$2$"),
    ("Pour tout réel $x$, $e^x$ est :", "strictement positif", "positif ou nul", "négatif pour $x < 0$", "nul en 0"),
    ("$(e^{x})^2$ =", "$e^{2x}$", "$e^{x^2}$", "$2e^x$", "$e^{x + 2}$"),
])
def m_dexp(r):
    a = r.choice([2, 3, -1, -2, Fr(1, 2), 5]); c = r.randrange(1, 6); k = r.randrange(2)
    if k == 0: return (f"Dérivée de $f(t) = e^{{{f(a)}t}}$ :", M(f"{f(a)}e^{{{f(a)}t}}"), [M(f"e^{{{f(a)}t}}"), M(f"{f(a)}te^{{{f(a) }t - 1}}"), M(f"e^{{{f(a - 1) if a != 1 else 0}t}}")])
    return (f"Dérivée de $f(t) = {c}e^{{{f(a)}t}}$ :", M(f"{f(c * a)}e^{{{f(a)}t}}"), [M(f"{c}e^{{{f(a)}t}}"), M(f"{f(a)}e^{{{f(a)}t}}") if a != c * a else M(f"{c + 1}e^{{{f(a)}t}}"), M(f"{f(c * a)}e^{{t}}")])
gen("ana", "(e^{at})' = a e^{at} ; plus généralement (e^{u})' = u' e^{u}.", m_dexp, 1023)
fixed("ana", "Pour k > 0, t ↦ e^{kt} est croissante (croissance exponentielle) et t ↦ e^{-kt} est décroissante vers 0 (décroissance radioactive). La suite (e^{na}) est géométrique de raison e^a.", [
    ("$t \\mapsto e^{-0{,}5t}$ est :", "décroissante", "croissante", "constante", "négative"),
    ("$t \\mapsto e^{2t}$ est :", "croissante", "décroissante", "constante", "périodique"),
    ("La suite $u_n = e^{3n}$ est géométrique de raison :", "$e^3$", "$3$", "$e$", "$3e$"),
    ("Un capital placé à intérêts composés évolue selon :", "une croissance exponentielle", "une croissance linéaire", "une décroissance", "une suite constante"),
    ("La quantité de matière radioactive évolue selon :", "une décroissance exponentielle", "une croissance linéaire", "une croissance exponentielle", "une fonction constante"),
    ("$N(t) = 1\\,000e^{-0{,}1t}$ : la quantité initiale vaut :", "$1\\,000$", "$0$", "$100$", "$e$"),
    ("La courbe de $t \\mapsto e^{-kt}$ ($k > 0$) se rapproche, quand $t$ grandit, de :", "l'axe des abscisses", "la droite $y = 1$", "l'axe des ordonnées", "la droite $y = t$"),
    ("La fonction exponentielle est :", "strictement croissante sur $\\mathbb{R}$", "décroissante sur $\\mathbb{R}$", "paire", "négative pour $x < 0$"),
])
fixed("ana", "Sur le cercle trigonométrique (rayon 1), un arc de longueur x correspond à un angle de x radians ; un tour complet mesure 2π. cos et sin sont 2π-périodiques ; cos est paire, sin est impaire.", [
    ("La longueur du cercle trigonométrique est :", "$2\\pi$", "$\\pi$", "$1$", "$360$"),
    ("Un angle d'un radian intercepte sur le cercle trigonométrique un arc de longueur :", "$1$", "$\\pi$", "$180$", "$2\\pi$"),
    ("Les réels $x$ et $x + 2\\pi$ ont sur le cercle trigonométrique :", "le même point image", "des points opposés", "des points symétriques par rapport à l'axe des abscisses", "aucun point"),
    ("La fonction cosinus est :", "paire et $2\\pi$-périodique", "impaire et $\\pi$-périodique", "paire et non périodique", "impaire et $2\\pi$-périodique"),
    ("La fonction sinus est :", "impaire et $2\\pi$-périodique", "paire et $2\\pi$-périodique", "impaire et $\\pi$-périodique", "croissante sur $\\mathbb{R}$"),
    ("Le point image de $\\pi$ sur le cercle trigonométrique a pour coordonnées :", "$(-1\\,;\\,0)$", "$(1\\,;\\,0)$", "$(0\\,;\\,1)$", "$(0\\,;\\,-1)$"),
    ("Le point image de $\\dfrac{\\pi}{2}$ a pour coordonnées :", "$(0\\,;\\,1)$", "$(1\\,;\\,0)$", "$(-1\\,;\\,0)$", "$(0\\,;\\,-1)$"),
    ("$\\cos\\dfrac{\\pi}{3}$ =", "$\\dfrac{1}{2}$", "$\\dfrac{\\sqrt{3}}{2}$", "$\\dfrac{\\sqrt{2}}{2}$", "$0$"),
])

# ============================================================ GÉOMÉTRIE
fixed("geo", "Produit scalaire par projection : u · v = AB × AH (H projeté orthogonal de C sur (AB)), positif si même sens, négatif sinon. Bilinéarité et symétrie : u · (v + w) = u · v + u · w ; ‖u - v‖² = ‖u‖² - 2u · v + ‖v‖².", [
    ("Si H est le projeté orthogonal de C sur (AB), avec H sur [AB] et AH = 3, AB = 5, alors $\\overrightarrow{AB} \\cdot \\overrightarrow{AC}$ =", "$15$", "$8$", "$-15$", "$\\dfrac{3}{5}$"),
    ("Si le projeté de C sur (AB) est du côté opposé à B par rapport à A, le produit scalaire $\\overrightarrow{AB} \\cdot \\overrightarrow{AC}$ est :", "négatif", "positif", "nul", "égal à AB²"),
    ("$\\vec{u} \\cdot (\\vec{v} + \\vec{w})$ =", "$\\vec{u} \\cdot \\vec{v} + \\vec{u} \\cdot \\vec{w}$", "$\\vec{u} \\cdot \\vec{v} \\times \\vec{w}$", "$\\vec{u} + \\vec{v} \\cdot \\vec{w}$", "$0$"),
    ("$\\|\\vec{u} - \\vec{v}\\|^2$ =", "$\\|\\vec{u}\\|^2 - 2\\vec{u} \\cdot \\vec{v} + \\|\\vec{v}\\|^2$", "$\\|\\vec{u}\\|^2 - \\|\\vec{v}\\|^2$", "$\\|\\vec{u}\\|^2 + \\|\\vec{v}\\|^2$", "$(\\|\\vec{u}\\| - \\|\\vec{v}\\|)^2$ toujours"),
    ("$\\vec{u} \\cdot \\vec{u}$ =", "$\\|\\vec{u}\\|^2$", "$\\|\\vec{u}\\|$", "$0$", "$1$"),
    ("$(2\\vec{u}) \\cdot \\vec{v}$ =", "$2(\\vec{u} \\cdot \\vec{v})$", "$4(\\vec{u} \\cdot \\vec{v})$", "$\\vec{u} \\cdot \\vec{v}$", "$\\vec{u} \\cdot 2$"),
    ("$\\vec{u} \\cdot \\vec{v}$ et $\\vec{v} \\cdot \\vec{u}$ sont :", "égaux", "opposés", "sans rapport", "égaux seulement si les vecteurs sont égaux"),
    ("Si $\\|\\vec{u}\\| = 3$, $\\|\\vec{v}\\| = 4$ et $\\vec{u} \\cdot \\vec{v} = 0$, alors $\\|\\vec{u} + \\vec{v}\\|$ =", "$5$", "$7$", "$1$", "$25$"),
])
fixed("geo", "L'ensemble des points M tels que MA · MB = 0 est le cercle de diamètre [AB]. Un cercle de centre Ω(a ; b) et de rayon r a pour équation (x - a)² + (y - b)² = r².", [
    ("L'ensemble des points M tels que $\\overrightarrow{MA} \\cdot \\overrightarrow{MB} = 0$ est :", "le cercle de diamètre [AB]", "la médiatrice de [AB]", "la droite (AB)", "le point milieu de [AB]"),
    ("Le cercle d'équation $(x - 2)^2 + (y + 1)^2 = 9$ a pour centre et rayon :", "$(2\\,;\\,-1)$ et $3$", "$(-2\\,;\\,1)$ et $3$", "$(2\\,;\\,-1)$ et $9$", "$(2\\,;\\,1)$ et $3$"),
    ("$x^2 + y^2 = 25$ est l'équation du cercle :", "de centre O et de rayon 5", "de centre O et de rayon 25", "de centre (5 ; 5)", "de diamètre 5"),
    ("$x^2 - 4x + y^2 = 0$ s'écrit :", "$(x - 2)^2 + y^2 = 4$", "$(x - 4)^2 + y^2 = 0$", "$(x - 2)^2 + y^2 = 0$", "$(x + 2)^2 + y^2 = 4$"),
    ("Le point $(3\\,;\\,4)$ appartient-il au cercle $x^2 + y^2 = 25$ ?", "oui", "non", "il est le centre", "on ne peut pas savoir"),
    ("Équation du cercle de centre $(1\\,;\\,3)$ et de rayon 2 :", "$(x - 1)^2 + (y - 3)^2 = 4$", "$(x + 1)^2 + (y + 3)^2 = 4$", "$(x - 1)^2 + (y - 3)^2 = 2$", "$x^2 + y^2 = 4$"),
    ("$\\overrightarrow{MA} \\cdot \\overrightarrow{MB} = MI^2 - \\dfrac{AB^2}{4}$ où I est :", "le milieu de [AB]", "le point A", "le centre de gravité", "un point quelconque"),
    ("Le triangle AMB, avec M sur le cercle de diamètre [AB] (M ≠ A, B), est :", "rectangle en M", "équilatéral", "rectangle en A", "isocèle en A"),
])
def m_proj(r):
    x0, y0 = r.randrange(-4, 6), r.randrange(-4, 6); k = r.randrange(2)
    if k == 0: return (f"Coordonnées du projeté orthogonal de $M({x0}\\,;\\,{y0})$ sur la droite d'équation $y = x$ :", M(f"({f(Fr(x0 + y0, 2))}\\,;\\,{f(Fr(x0 + y0, 2))})"), [M(f"({y0}\\,;\\,{x0})"), M(f"({x0}\\,;\\,{x0})"), M(f"({f(Fr(x0 - y0, 2))}\\,;\\,{f(Fr(x0 - y0, 2))})") if x0 - y0 != x0 + y0 else M(f"({x0 + 1}\\,;\\,{x0 + 1})")])
    c = r.randrange(-3, 4); return (f"Coordonnées du projeté orthogonal de $M({x0}\\,;\\,{y0})$ sur la droite d'équation $y = {c}$ :", M(f"({x0}\\,;\\,{c})"), [M(f"({c}\\,;\\,{y0})"), M(f"({x0}\\,;\\,{y0})") if y0 != c else M(f"({x0}\\,;\\,{c + 1})"), M(f"(0\\,;\\,{c})") if x0 else M(f"(1\\,;\\,{c})")])
gen("geo", "Le projeté orthogonal H de M sur (d) est le point de (d) tel que (MH) soit perpendiculaire à (d) : on utilise un vecteur normal ou un produit scalaire nul.", m_proj, 1030)

# ============================================================ PROBABILITÉS ET STATISTIQUES
def m_bern(r):
    p = r.choice([Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(2, 5), Fr(1, 6)]); n = r.randrange(2, 5); k = r.randrange(2)
    if k == 0: return (f"On répète {n} fois une épreuve de Bernoulli de succès $p = {f(p) if p.denominator in (2, 4, 5) else ''}$" .replace("$p = $", f"$p = \\dfrac{{{p.numerator}}}{{{p.denominator}}}$") + ". Probabilité de n'obtenir que des succès :", FR(p ** n), [FR(p * n), FR(p ** (n - 1)), FR(1 - (1 - p) ** n)])
    return (f"On répète {n} fois une épreuve de Bernoulli de succès $p = \\dfrac{{{p.numerator}}}{{{p.denominator}}}$. Probabilité d'au moins un succès :", FR(1 - (1 - p) ** n), [FR(p * n) if p * n <= 1 else FR(p), FR((1 - p) ** n), FR(p ** n)])
gen("pro", "Pour n épreuves de Bernoulli indépendantes, on multiplie les probabilités le long d'un chemin ; « au moins un succès » est le contraire de « aucun succès » : 1 - (1 - p)ⁿ.", m_bern, 1040)
def m_loiX(r):
    vals = sorted(r.sample(range(-5, 11), 3)); ps = r.choice([(Fr(1, 2), Fr(1, 4), Fr(1, 4)), (Fr(1, 5), Fr(2, 5), Fr(2, 5)), (Fr(1, 3), Fr(1, 3), Fr(1, 3)), (Fr(1, 10), Fr(3, 10), Fr(3, 5))])
    E = sum(v * p for v, p in zip(vals, ps)); k = r.randrange(2)
    loi = " ; ".join(f"P(X = {v}) = {f(p)}" for v, p in zip(vals, ps))
    if k == 0: return (f"Loi de X : {loi}. L'espérance $E(X)$ vaut :", F(E), [F(Fr(sum(vals), 3)) if Fr(sum(vals), 3) != E else F(E + 1), F(sum(vals)), F(E * 2) if E else F(1)])
    a, b = r.randrange(2, 5), r.randrange(-3, 6); return (f"$E(X) = {f(E)}$. Que vaut $E({a}X {'+' if b >= 0 else '-'} {abs(b)})$ ?", F(a * E + b), [F(a * E), F(E + b), F(a * (E + b))])
gen("pro", "E(X) = somme des xᵢ × P(X = xᵢ) ; linéarité : E(aX + b) = aE(X) + b.", m_loiX, 1041)
fixed("pro", "Variance : V(X) = E((X - E(X))²) = E(X²) - E(X)² (König-Huygens) ; écart type σ(X) = √V(X). Un jeu est équitable si l'espérance du gain est nulle.", [
    ("$V(X) = E(X^2) - E(X)^2$ s'appelle la formule de :", "König-Huygens", "Bayes", "Pythagore", "Al-Kashi"),
    ("Si $E(X) = 2$ et $E(X^2) = 13$, alors $V(X)$ =", "$9$", "$11$", "$4$", "$15$"),
    ("Si $V(X) = 16$, alors l'écart type $\\sigma(X)$ =", "$4$", "$16$", "$256$", "$8$"),
    ("Un jeu est équitable si :", "l'espérance du gain est nulle", "on gagne à chaque fois", "la probabilité de gagner vaut 1/2", "la mise est nulle"),
    ("Un jeu : on mise 2 €, on gagne 10 € avec probabilité 0,1, sinon rien. L'espérance du gain net est :", "$-1$ €", "$1$ €", "$8$ €", "$0$ €"),
    ("Pour que le jeu « gagner 10 € avec probabilité 0,1 » soit équitable, la mise doit être :", "$1$ €", "$2$ €", "$10$ €", "$0{,}1$ €"),
    ("L'écart type mesure :", "la dispersion de X autour de son espérance", "la valeur la plus probable", "la moyenne", "la probabilité de gagner"),
    ("$V(aX + b)$ =", "$a^2 V(X)$", "$aV(X) + b$", "$a^2V(X) + b$", "$V(X)$"),
])
fixed("pro", "Méthode de Monte-Carlo : on tire au hasard un grand nombre de points dans un carré ; la proportion de points dans une zone estime l'aire de cette zone (par exemple π/4 pour un quart de disque de rayon 1).", [
    ("On tire 10 000 points au hasard dans le carré $[0\\,;\\,1]^2$, et 7 850 sont dans le quart de disque de rayon 1. Une estimation de $\\pi$ est :", "$3{,}14$", "$0{,}785$", "$7{,}85$", "$2{,}5$"),
    ("Dans la méthode de Monte-Carlo, la précision s'améliore quand :", "le nombre de points augmente", "le nombre de points diminue", "on choisit les points", "on utilise un seul point"),
    ("Un point $(x\\,;\\,y)$ tiré dans $[0\\,;\\,1]^2$ est sous la parabole $y = x^2$ si :", "$y \\leqslant x^2$", "$y \\geqslant x^2$", "$x \\leqslant y^2$", "$x + y \\leqslant 1$"),
    ("Un point $(x\\,;\\,y)$ est dans le quart de disque de rayon 1 si :", "$x^2 + y^2 \\leqslant 1$", "$x + y \\leqslant 1$", "$x^2 + y^2 \\geqslant 1$", "$x \\leqslant y$"),
    ("La proportion de points dans le quart de disque estime :", "$\\dfrac{\\pi}{4}$", "$\\pi$", "$\\dfrac{1}{4}$", "$2\\pi$"),
    ("En Python, un point au hasard dans le carré unité s'obtient avec :", PY("x, y = random(), random()"), PY("x, y = 1, 1"), PY("x = randint(0, 1)"), PY("x, y = 0.5, 0.5")),
    ("La méthode de Monte-Carlo utilise :", "le hasard et un grand nombre d'essais", "une formule exacte", "un seul calcul", "la dérivation"),
    ("Si 33 % des points tombent sous la courbe $y = x^2$ dans le carré unité, l'aire sous la courbe est estimée à :", "$0{,}33$", "$0{,}67$", "$3{,}3$", "$1$"),
])
