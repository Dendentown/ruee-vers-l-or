# Compléments Terminale spécialité (programme en vigueur ; mêmes domaines dans le programme 2027) : un type de questions par point du programme non couvert.
import random, math
from fractions import Fraction as Fr
THEMES = {"alg": ("Algèbre et géométrie", "1F6FA8"), "ana": ("Analyse", "C77F0A"), "pro": ("Probabilités", "2E7D6B"),
          "algo": ("Algorithmique et programmation", "6A4C93"), "log": ("Vocabulaire ensembliste et logique", "34495E")}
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
# ============================================================ ALGÈBRE ET GÉOMÉTRIE
def m_perm(r):
    n = r.randrange(3, 8); k = r.randrange(3)
    if k == 0: return (f"De combien de façons peut-on ranger {n} livres différents sur une étagère ?", F(math.factorial(n)), [F(n * n), F(2 ** n), F(math.factorial(n - 1))])
    if k == 1: p = r.randrange(2, n); return (f"Combien de podiums (1er, 2e, 3e…) de {p} places peut-on former avec {n} coureurs ?", F(math.perm(n, p)), [F(math.comb(n, p)), F(n ** p), F(n * p)])
    return (f"Combien un ensemble à {n} éléments a-t-il de parties ?", F(2 ** n), [F(n * n), F(math.factorial(n)), F(2 * n)])
gen("alg", "Permutations de n éléments : n! ; k-uplets d'éléments distincts : n × (n - 1) × … × (n - k + 1) ; nombre de parties d'un ensemble à n éléments : 2ⁿ.", m_perm, 1101)
fixed("alg", "Propriétés des coefficients binomiaux : C(n, 0) = C(n, n) = 1 ; C(n, k) = C(n, n - k) ; relation de Pascal C(n, k) + C(n, k + 1) = C(n + 1, k + 1).", [
    ("$\\binom{n}{0}$ =", "$1$", "$0$", "$n$", "$n!$"),
    ("$\\binom{10}{3}$ =", "$\\binom{10}{7}$", "$\\binom{7}{3}$", "$\\binom{10}{13}$", "$3 \\times 10$"),
    ("$\\binom{5}{2} + \\binom{5}{3}$ =", "$\\binom{6}{3}$", "$\\binom{10}{5}$", "$\\binom{5}{5}$", "$\\binom{6}{5}$"),
    ("$\\binom{6}{2}$ =", "$15$", "$12$", "$30$", "$36$"),
    ("$\\binom{n}{1}$ =", "$n$", "$1$", "$n - 1$", "$n!$"),
    ("La somme $\\binom{4}{0} + \\binom{4}{1} + \\binom{4}{2} + \\binom{4}{3} + \\binom{4}{4}$ =", "$16$", "$10$", "$24$", "$4$"),
    ("Dans le triangle de Pascal, la ligne $n = 4$ est :", "1, 4, 6, 4, 1", "1, 3, 3, 1", "1, 4, 4, 1", "1, 5, 10, 10, 5, 1"),
    ("$\\binom{n}{k}$ compte :", "les parties à $k$ éléments d'un ensemble à $n$ éléments", "les $k$-uplets", "les permutations", "les nombres pairs"),
])
fixed("alg", "Dans l'espace : deux droites peuvent être sécantes, parallèles ou non coplanaires ; une droite et un plan sécants ou parallèles ; trois vecteurs sont coplanaires si l'un est combinaison linéaire des deux autres.", [
    ("Deux droites de l'espace qui ne sont ni parallèles ni sécantes sont :", "non coplanaires", "perpendiculaires", "confondues", "impossibles"),
    ("Deux plans distincts non parallèles se coupent selon :", "une droite", "un point", "un plan", "rien"),
    ("Trois vecteurs $\\vec{u}, \\vec{v}, \\vec{w}$ sont coplanaires si :", "$\\vec{w} = a\\vec{u} + b\\vec{v}$ pour des réels $a, b$ (avec $\\vec{u}, \\vec{v}$ non colinéaires)", "ils ont la même norme", "ils sont orthogonaux deux à deux", "leur somme est nulle"),
    ("Une droite est parallèle à un plan si un vecteur directeur de la droite est :", "orthogonal à un vecteur normal du plan", "colinéaire à un vecteur normal", "nul", "de norme 1"),
    ("Une droite est orthogonale à un plan si un vecteur directeur est :", "colinéaire à un vecteur normal du plan", "orthogonal au vecteur normal", "nul", "dans le plan"),
    ("Un repère de l'espace est formé d'un point et de :", "trois vecteurs non coplanaires", "deux vecteurs", "un vecteur", "quatre vecteurs"),
    ("Deux plans de vecteurs normaux colinéaires sont :", "parallèles (ou confondus)", "perpendiculaires", "sécants", "non coplanaires"),
    ("Deux plans de vecteurs normaux orthogonaux sont :", "perpendiculaires", "parallèles", "confondus", "non sécants"),
])
def m_param(r):
    A = [r.randrange(-3, 4) for _ in range(3)]; u = [r.randrange(-3, 4) for _ in range(3)]
    if u == [0, 0, 0]: u = [1, 2, -1]
    sg = lambda v: f"+ {v}t" if v >= 0 else f"- {-v}t"
    good = "\\begin{cases} x = %d %s \\\\ y = %d %s \\\\ z = %d %s \\end{cases}" % (A[0], sg(u[0]), A[1], sg(u[1]), A[2], sg(u[2]))
    bad1 = "\\begin{cases} x = %d %s \\\\ y = %d %s \\\\ z = %d %s \\end{cases}" % (u[0], sg(A[0]), u[1], sg(A[1]), u[2], sg(A[2]))
    bad2 = "\\begin{cases} x = %d %s \\\\ y = %d %s \\\\ z = %d %s \\end{cases}" % (A[0], sg(-u[0] + 1), A[1], sg(u[1]), A[2], sg(u[2]))
    bad3 = "\\begin{cases} x = %d %s \\\\ y = %d %s \\\\ z = %d %s \\end{cases}" % (A[0] + 1, sg(u[0]), A[1], sg(u[1]), A[2] - 1, sg(u[2]))
    return (f"Une représentation paramétrique de la droite passant par $A({A[0]}\\,;\\,{A[1]}\\,;\\,{A[2]})$ de vecteur directeur $\\vec{{u}}({u[0]}\\,;\\,{u[1]}\\,;\\,{u[2]})$ est ($t \\in \\mathbb{{R}}$) :", M(good), [M(bad1), M(bad2), M(bad3)])
gen("alg", "La droite passant par A(x_A ; y_A ; z_A) de vecteur directeur u(a ; b ; c) : x = x_A + at, y = y_A + bt, z = z_A + ct (t réel).", m_param, 1102)
def m_distplan(r):
    a, b, c = r.choice([(1, 2, 2), (2, 1, 2), (2, 2, 1), (0, 3, 4), (3, 0, 4), (1, 0, 0), (2, 3, 6)]); n = math.isqrt(a * a + b * b + c * c)
    x, y, z = (r.randrange(-3, 4) for _ in range(3)); d = r.randrange(-9, 10)
    v = abs(a * x + b * y + c * z + d)
    return (f"Distance du point $M({x}\\,;\\,{y}\\,;\\,{z})$ au plan ${a}x + {b}y + {c}z {'+' if d >= 0 else '-'} {abs(d)} = 0$ :", FR(Fr(v, n)), [F(v), FR(Fr(v, n * n)), FR(Fr(v + 1, n))])
gen("alg", "Distance de M au plan ax + by + cz + d = 0 : |ax_M + by_M + cz_M + d| ÷ √(a² + b² + c²) ; c'est la distance MH, H projeté orthogonal de M sur le plan.", m_distplan, 1103)

# ============================================================ ANALYSE
fixed("ana", "Théorèmes de comparaison : si uₙ ≥ vₙ et vₙ → +∞, alors uₙ → +∞ ; gendarmes : si vₙ ≤ uₙ ≤ wₙ et vₙ, wₙ → ℓ, alors uₙ → ℓ. Toute suite croissante majorée converge.", [
    ("Si $u_n \\geqslant n^2$ pour tout $n$, alors $(u_n)$ tend vers :", "$+\\infty$", "$0$", "$1$", "on ne peut rien dire"),
    ("$\\dfrac{\\sin n}{n}$ tend vers :", "$0$ (gendarmes)", "$1$", "$+\\infty$", "n'a pas de limite"),
    ("Une suite croissante et majorée :", "converge", "tend vers $+\\infty$", "est constante", "diverge toujours"),
    ("Une suite croissante non majorée :", "tend vers $+\\infty$", "converge", "tend vers 0", "est bornée"),
    ("Une suite décroissante et minorée par 0 :", "converge vers une limite $\\geqslant 0$", "tend vers $-\\infty$", "tend forcément vers 0", "diverge"),
    ("Si $-\\dfrac{1}{n} \\leqslant u_n \\leqslant \\dfrac{1}{n}$, alors $u_n$ tend vers :", "$0$", "$1$", "$-1$", "$+\\infty$"),
    ("Pour $q > 1$, $q^n$ tend vers :", "$+\\infty$", "$0$", "$1$", "$q$"),
    ("Pour $-1 < q < 1$, $q^n$ tend vers :", "$0$", "$1$", "$+\\infty$", "$-1$"),
])
fixed("ana", "Limites de fonctions : formes indéterminées ∞ - ∞, 0 × ∞, ∞/∞, 0/0 ; asymptote horizontale y = ℓ si f(x) → ℓ en ±∞, verticale x = a si f(x) → ±∞ en a.", [
    ("$\\lim_{x \\to +\\infty} \\dfrac{1}{x}$ =", "$0$", "$1$", "$+\\infty$", "n'existe pas"),
    ("$\\lim_{x \\to 0^+} \\dfrac{1}{x}$ =", "$+\\infty$", "$0$", "$-\\infty$", "$1$"),
    ("$\\lim_{x \\to +\\infty} \\dfrac{3x^2 + 1}{x^2 - 5}$ =", "$3$", "$+\\infty$", "$0$", "$-\\dfrac{1}{5}$"),
    ("Si $\\lim_{x \\to +\\infty} f(x) = 2$, la courbe admet :", "une asymptote horizontale d'équation $y = 2$", "une asymptote verticale $x = 2$", "une tangente en 2", "rien"),
    ("$\\lim_{x \\to +\\infty} (x^2 - x)$ est une forme :", "indéterminée qu'on lève en factorisant : $+\\infty$", "égale à 0", "égale à $-\\infty$", "égale à 1"),
    ("$f(x) = \\dfrac{1}{x - 3}$ admet une asymptote verticale d'équation :", "$x = 3$", "$y = 3$", "$x = -3$", "$y = 0$"),
    ("$\\lim_{x \\to -\\infty} e^x$ =", "$0$", "$-\\infty$", "$1$", "$+\\infty$"),
    ("Laquelle est une forme indéterminée ?", "$\\dfrac{\\infty}{\\infty}$", "$\\infty + \\infty$", "$\\dfrac{1}{\\infty}$", "$2 \\times \\infty$"),
])
fixed("ana", "f est convexe sur I si f'' ≥ 0 (f' croissante, courbe au-dessus de ses tangentes) ; concave si f'' ≤ 0 ; un point d'inflexion est un point où la convexité change.", [
    ("Si $f''(x) \\geqslant 0$ sur $I$, alors $f$ est sur $I$ :", "convexe", "concave", "décroissante", "constante"),
    ("La fonction carré est :", "convexe sur $\\mathbb{R}$", "concave sur $\\mathbb{R}$", "ni l'un ni l'autre", "convexe seulement sur $\\mathbb{R}^+$"),
    ("La fonction exponentielle est :", "convexe sur $\\mathbb{R}$", "concave sur $\\mathbb{R}$", "affine", "décroissante"),
    ("La fonction logarithme népérien est :", "concave sur $]0\\,;\\,+\\infty[$", "convexe sur $]0\\,;\\,+\\infty[$", "affine", "décroissante"),
    ("La courbe d'une fonction convexe est située :", "au-dessus de ses tangentes", "en dessous de ses tangentes", "sur ses tangentes", "au-dessus de l'axe des abscisses"),
    ("$f(x) = x^3$ a un point d'inflexion en :", "$0$", "$1$", "$-1$", "aucun point"),
    ("Si $f$ est convexe, alors $f'$ est :", "croissante", "décroissante", "constante", "positive"),
    ("Grâce à la convexité de l'exponentielle, on obtient pour tout réel $x$ :", "$e^x \\geqslant x + 1$", "$e^x \\leqslant x + 1$", "$e^x \\geqslant x^2$", "$e^x \\leqslant 1$"),
])
fixed("ana", "Théorème des valeurs intermédiaires : si f est continue sur [a ; b] et k entre f(a) et f(b), l'équation f(x) = k a au moins une solution ; une seule si f est de plus strictement monotone.", [
    ("$f$ est continue sur $[0\\,;\\,2]$, $f(0) = -1$ et $f(2) = 3$. L'équation $f(x) = 0$ a :", "au moins une solution dans $[0\\,;\\,2]$", "aucune solution", "exactement deux solutions", "une solution hors de l'intervalle"),
    ("Pour avoir une solution unique, il faut en plus que $f$ soit :", "strictement monotone", "positive", "paire", "constante"),
    ("Le théorème des valeurs intermédiaires nécessite que $f$ soit :", "continue sur l'intervalle", "dérivable deux fois", "positive", "paire"),
    ("$f(x) = x^3 + x - 1$ est strictement croissante et continue, $f(0) = -1$, $f(1) = 1$. L'équation $f(x) = 0$ a :", "une unique solution dans $]0\\,;\\,1[$", "deux solutions", "aucune solution", "une solution égale à $0{,}5$ exactement"),
    ("Toute fonction dérivable sur un intervalle y est :", "continue", "monotone", "positive", "bornée"),
    ("La fonction partie entière est-elle continue en 1 ?", "non", "oui", "oui à gauche et à droite", "oui car elle est croissante"),
    ("Si $(u_n)$ converge vers $\\ell$, $u_{n+1} = f(u_n)$ et $f$ est continue, alors :", "$f(\\ell) = \\ell$", "$f(\\ell) = 0$", "$\\ell = 0$", "$f'(\\ell) = 0$"),
    ("Pour approcher la solution de $f(x) = 0$ on peut utiliser :", "la dichotomie", "la dérivée seconde", "le produit scalaire", "les coefficients binomiaux"),
])
fixed("ana", "ln est la fonction réciproque de exp : ln(ab) = ln a + ln b, ln(a/b) = ln a - ln b, ln(aⁿ) = n ln a, (ln x)' = 1/x, ln(1) = 0, ln(e) = 1.", [
    ("$\\ln(1)$ =", "$0$", "$1$", "$e$", "n'existe pas"),
    ("$\\ln(e)$ =", "$1$", "$0$", "$e$", "$-1$"),
    ("$\\ln(6)$ =", "$\\ln 2 + \\ln 3$", "$\\ln 2 \\times \\ln 3$", "$2\\ln 3$", "$\\ln 2 + 3$"),
    ("$\\ln(e^5)$ =", "$5$", "$e^5$", "$\\ln 5$", "$5e$"),
    ("$e^{\\ln 7}$ =", "$7$", "$\\ln 7$", "$e^7$", "$1$"),
    ("La dérivée de $\\ln x$ est :", "$\\dfrac{1}{x}$", "$\\ln x$", "$e^x$", "$x$"),
    ("$\\ln x$ est défini pour :", "$x > 0$", "$x \\geqslant 0$", "tout réel $x$", "$x > 1$"),
    ("$\\ln(\\sqrt{e})$ =", "$\\dfrac{1}{2}$", "$2$", "$\\sqrt{e}$", "$1$"),
])
fixed("ana", "Limites de ln : ln x → +∞ en +∞ et → -∞ en 0⁺ ; croissances comparées : ln(x)/x → 0 en +∞, x ln x → 0 en 0⁺.", [
    ("$\\lim_{x \\to +\\infty} \\ln x$ =", "$+\\infty$", "$0$", "$1$", "$e$"),
    ("$\\lim_{x \\to 0^+} \\ln x$ =", "$-\\infty$", "$0$", "$+\\infty$", "$1$"),
    ("$\\lim_{x \\to +\\infty} \\dfrac{\\ln x}{x}$ =", "$0$", "$+\\infty$", "$1$", "$e$"),
    ("$\\lim_{x \\to 0^+} x \\ln x$ =", "$0$", "$-\\infty$", "$1$", "$+\\infty$"),
    ("$\\lim_{x \\to +\\infty} \\dfrac{e^x}{x}$ =", "$+\\infty$", "$0$", "$1$", "$e$"),
    ("Au voisinage de $+\\infty$, laquelle croît le plus vite ?", "$e^x$", "$x^3$", "$\\ln x$", "$\\sqrt{x}$"),
    ("$\\lim_{x \\to +\\infty} \\dfrac{\\ln x}{\\sqrt{x}}$ =", "$0$", "$+\\infty$", "$1$", "$\\dfrac{1}{2}$"),
    ("La dérivée de $\\ln(u)$ est :", "$\\dfrac{u'}{u}$", "$\\dfrac{1}{u}$", "$u' \\ln u$", "$\\dfrac{u}{u'}$"),
])
fixed("ana", "Fonctions sinus et cosinus : (sin x)' = cos x, (cos x)' = -sin x ; (sin(ax + b))' = a cos(ax + b) ; lim sin(x)/x = 1 en 0.", [
    ("La dérivée de $\\sin x$ est :", "$\\cos x$", "$-\\cos x$", "$-\\sin x$", "$\\sin x$"),
    ("La dérivée de $\\cos x$ est :", "$-\\sin x$", "$\\sin x$", "$\\cos x$", "$-\\cos x$"),
    ("La dérivée de $\\sin(3x)$ est :", "$3\\cos(3x)$", "$\\cos(3x)$", "$-3\\cos(3x)$", "$3\\sin(3x)$"),
    ("La dérivée de $\\cos(2x + 1)$ est :", "$-2\\sin(2x + 1)$", "$2\\sin(2x + 1)$", "$-\\sin(2x + 1)$", "$\\cos(2)$"),
    ("$\\lim_{x \\to 0} \\dfrac{\\sin x}{x}$ =", "$1$", "$0$", "$+\\infty$", "n'existe pas"),
    ("Une primitive de $\\cos x$ est :", "$\\sin x$", "$-\\sin x$", "$\\cos x$", "$-\\cos x$"),
    ("Une primitive de $\\sin x$ est :", "$-\\cos x$", "$\\cos x$", "$\\sin x$", "$-\\sin x$"),
    ("La période de $x \\mapsto \\cos(2x)$ est :", "$\\pi$", "$2\\pi$", "$4\\pi$", "$\\dfrac{\\pi}{2}$"),
])
fixed("ana", "Propriétés de l'intégrale : linéarité, relation de Chasles, positivité (f ≥ 0 ⟹ ∫f ≥ 0), aire sous la courbe ; intégration par parties : ∫uv' = [uv] - ∫u'v.", [
    ("$\\int_1^3 f + \\int_3^5 f$ =", "$\\int_1^5 f$", "$\\int_3^5 f$", "$\\int_1^3 f \\times \\int_3^5 f$", "$0$"),
    ("$\\int_a^b (2f + g)$ =", "$2\\int_a^b f + \\int_a^b g$", "$\\int_a^b f + \\int_a^b g$", "$2\\int_a^b f \\times \\int_a^b g$", "$\\int_a^b 2fg$"),
    ("Si $f \\geqslant 0$ sur $[a\\,;\\,b]$ ($a < b$), alors $\\int_a^b f$ est :", "positive (c'est une aire)", "négative", "nulle", "quelconque"),
    ("$\\int_a^a f(x)\\,dx$ =", "$0$", "$f(a)$", "$1$", "$a$"),
    ("$\\int_b^a f$ =", "$-\\int_a^b f$", "$\\int_a^b f$", "$0$", "$\\dfrac{1}{\\int_a^b f}$"),
    ("$\\int_0^1 2x\\,dx$ =", "$1$", "$2$", "$\\dfrac{1}{2}$", "$0$"),
    ("Si $F$ est une primitive de $f$, $\\int_a^b f$ =", "$F(b) - F(a)$", "$F(a) - F(b)$", "$f(b) - f(a)$", "$F(b) + F(a)$"),
    ("La formule d'intégration par parties est :", "$\\int_a^b uv' = [uv]_a^b - \\int_a^b u'v$", "$\\int uv' = u'v$", "$\\int_a^b uv = \\int u \\int v$", "$\\int uv' = uv + u'v$"),
])
def m_edp(r):
    a = r.choice([-3, -2, -1, 2, 3]); b = a * r.choice([1, 2, -1, -2, 3]); y0 = r.randrange(-3, 6)
    if y0 == 0: y0 = 4
    c = y0 + Fr(b, a)
    if c == 0: y0 += 1; c = y0 + Fr(b, a)
    return (f"La solution de $y' = {a}y {'+' if b >= 0 else '-'} {abs(b)}$ telle que $y(0) = {y0}$ est :", M(f"y(x) = {f(c) if c not in (1,) else ''}e^{{{a}x}} {'+' if -Fr(b, a) >= 0 else '-'} {f(abs(Fr(b, a)))}".replace("y(x) = 0e", "y(x) = 0 \\times e")), [M(f"y(x) = {y0}e^{{{a}x}}"), M(f"y(x) = {f(c)}e^{{{-a}x}} {'+' if -Fr(b, a) >= 0 else '-'} {f(abs(Fr(b, a)))}"), M(f"y(x) = {f(c)}e^{{{a}x}} {'-' if -Fr(b, a) >= 0 else '+'} {f(abs(Fr(b, a)))}")])
gen("ana", "Les solutions de y' = ay + b sont y = Ce^{ax} - b/a ; on trouve C avec la condition initiale y(0).", m_edp, 1110)

# ============================================================ PROBABILITÉS
fixed("pro", "Pour deux variables aléatoires X et Y : E(X + Y) = E(X) + E(Y) ; si X et Y sont indépendantes, V(X + Y) = V(X) + V(Y). Pour un échantillon de taille n, la moyenne Mₙ a pour espérance E(X) et pour variance V(X)/n.", [
    ("$E(X) = 3$ et $E(Y) = 5$. Alors $E(X + Y)$ =", "$8$", "$15$", "$2$", "$4$"),
    ("$X$ et $Y$ indépendantes, $V(X) = 2$ et $V(Y) = 7$. Alors $V(X + Y)$ =", "$9$", "$14$", "$5$", "$\\sqrt{9}$"),
    ("$E(2X - 3Y)$ =", "$2E(X) - 3E(Y)$", "$2E(X) + 3E(Y)$", "$E(X) - E(Y)$", "$6E(X)E(Y)$"),
    ("Une loi binomiale $\\mathcal{B}(n, p)$ est la somme de $n$ variables de :", "Bernoulli indépendantes de paramètre $p$", "loi uniforme", "loi normale", "loi géométrique"),
    ("Pour un échantillon de taille $n$, la variance de la moyenne $M_n$ vaut :", "$\\dfrac{V(X)}{n}$", "$nV(X)$", "$V(X)$", "$\\dfrac{V(X)}{n^2}$"),
    ("L'espérance de la moyenne $M_n$ d'un échantillon vaut :", "$E(X)$", "$nE(X)$", "$\\dfrac{E(X)}{n}$", "$0$"),
    ("Si $V(X) = 4$, alors $V(3X)$ =", "$36$", "$12$", "$7$", "$4$"),
    ("Pour sommer les variances, il faut que les variables soient :", "indépendantes", "de même espérance", "positives", "binomiales"),
])
fixed("pro", "Inégalité de Bienaymé-Tchebychev : P(|X - E(X)| ≥ δ) ≤ V(X)/δ². Inégalité de concentration pour la moyenne Mₙ : P(|Mₙ - E(X)| ≥ δ) ≤ V(X)/(nδ²). Loi des grands nombres : Mₙ se rapproche de E(X).", [
    ("L'inégalité de Bienaymé-Tchebychev majore :", "$P(|X - E(X)| \\geqslant \\delta)$ par $\\dfrac{V(X)}{\\delta^2}$", "$E(X)$", "$P(X = 0)$", "$V(X)$ par $\\delta$"),
    ("Si $V(X) = 4$ et $\\delta = 4$, alors $P(|X - E(X)| \\geqslant 4)$ est au plus :", "$0{,}25$", "$1$", "$0{,}5$", "$4$"),
    ("Si $V(X) = 9$ et $\\delta = 6$, alors $P(|X - E(X)| \\geqslant 6)$ est au plus :", "$0{,}25$", "$1{,}5$", "$0{,}5$", "$0{,}09$"),
    ("Quand la taille $n$ de l'échantillon augmente, la majoration $\\dfrac{V(X)}{n\\delta^2}$ :", "diminue", "augmente", "reste constante", "devient négative"),
    ("La loi faible des grands nombres dit que la moyenne d'un échantillon :", "se rapproche de l'espérance quand $n$ devient grand", "est toujours égale à l'espérance", "s'éloigne de l'espérance", "vaut 0"),
    ("L'inégalité de Bienaymé-Tchebychev donne souvent :", "une majoration assez grossière", "la valeur exacte de la probabilité", "une minoration", "l'espérance"),
    ("$P(|X - E(X)| < \\delta)$ est au moins :", "$1 - \\dfrac{V(X)}{\\delta^2}$", "$\\dfrac{V(X)}{\\delta^2}$", "$1$", "$\\delta^2$"),
    ("Pour que $\\dfrac{V(X)}{n\\delta^2} \\leqslant 0{,}05$ avec $V(X) = 1$ et $\\delta = 0{,}1$, il faut $n \\geqslant$", "$2\\,000$", "$200$", "$20$", "$20\\,000$"),
])
fixed("pro", "Une épreuve de Bernoulli a deux issues (succès de probabilité p, échec 1 - p) ; un schéma de Bernoulli est la répétition de n épreuves de Bernoulli identiques et indépendantes ; le nombre de succès suit la loi binomiale B(n, p).", [
    ("Une épreuve de Bernoulli a :", "deux issues", "trois issues", "une seule issue", "une infinité d'issues"),
    ("Dans un schéma de Bernoulli, les épreuves sont :", "identiques et indépendantes", "toutes différentes", "dépendantes", "au nombre de deux"),
    ("Le nombre de succès dans un schéma de Bernoulli de paramètres $n$ et $p$ suit :", "la loi binomiale $\\mathcal{B}(n, p)$", "la loi uniforme", "la loi normale", "une loi de Bernoulli"),
    ("$X \\sim \\mathcal{B}(5\\,;\\,0{,}2)$. $P(X = 0)$ =", "$0{,}8^5$", "$0{,}2^5$", "$0$", "$1 - 0{,}2^5$"),
    ("$X \\sim \\mathcal{B}(10\\,;\\,0{,}3)$. $E(X)$ =", "$3$", "$0{,}3$", "$7$", "$2{,}1$"),
    ("On tire avec remise 3 boules dans une urne : le nombre de boules rouges suit une loi binomiale car les tirages sont :", "identiques et indépendants", "sans remise", "dépendants", "impossibles"),
    ("$X \\sim \\mathcal{B}(4\\,;\\,0{,}5)$. $P(X = 2)$ =", "$\\dfrac{6}{16}$", "$\\dfrac{1}{4}$", "$\\dfrac{2}{4}$", "$\\dfrac{1}{16}$"),
    ("Sur un arbre de Bernoulli à $n$ épreuves, le nombre de chemins à $k$ succès est :", "$\\binom{n}{k}$", "$n^k$", "$k!$", "$2^n$"),
])

# ============================================================ ALGORITHMIQUE ET LOGIQUE
fixed("algo", "Algorithmes du programme : seuil d'une suite (while), dichotomie pour approcher une solution, méthode d'Euler, calcul de sommes, simulation d'échantillons, listes.", [
    ("La dichotomie divise à chaque étape l'intervalle de recherche par :", "$2$", "$10$", "$3$", "rien"),
    ("Après 10 étapes de dichotomie sur un intervalle de longueur 1, la précision est environ :", "$10^{-3}$", "$10^{-10}$", "$0{,}1$", "$1$"),
    ("Pour trouver le premier rang $n$ tel que $u_n > 1\\,000$, on utilise une boucle :", PY("while"), PY("for i in range(10)"), PY("if"), PY("def")),
    ("La méthode d'Euler permet d'approcher :", "la solution d'une équation différentielle", "une intégrale de probabilité", "une racine carrée seulement", "un coefficient binomial"),
    ("Dans la méthode d'Euler, on utilise l'approximation :", "$f(x + h) \\approx f(x) + h f'(x)$", "$f(x + h) = f(x)$", "$f'(x) = 0$", "$f(x) = x$"),
    ("Pour calculer $\\binom{n}{k}$ en Python sans formule, on peut utiliser :", "le triangle de Pascal", "une boucle while infinie", "la dichotomie", "random()"),
    ("Pour simuler 1 000 échantillons de taille 100, on utilise :", "deux boucles imbriquées", "une seule instruction", "une équation", "aucune boucle"),
    ("Pour approcher $\\int_0^1 f$ par la méthode des rectangles, on calcule :", "une somme d'aires de rectangles", "une dérivée", "une limite de suite géométrique", "un produit scalaire"),
])
fixed("log", "Raisonnement par récurrence : on montre que P(n₀) est vraie (initialisation), puis que P(n) vraie entraîne P(n + 1) vraie (hérédité) ; alors P(n) est vraie pour tout n ≥ n₀.", [
    ("Les deux étapes d'une démonstration par récurrence sont :", "l'initialisation et l'hérédité", "l'analyse et la synthèse", "l'hypothèse et le contre-exemple", "la conjecture et le tableur"),
    ("L'initialisation consiste à vérifier que la propriété est vraie :", "au premier rang $n_0$", "pour tous les rangs", "au rang $n + 1$", "pour $n = 100$"),
    ("Dans l'hérédité, on suppose que $P(n)$ est vraie et on montre :", "$P(n + 1)$", "$P(n_0)$", "$P(n - 1)$", "$P(0)$"),
    ("L'hypothèse « $P(n)$ est vraie » dans l'hérédité s'appelle :", "l'hypothèse de récurrence", "la conclusion", "le contre-exemple", "l'initialisation"),
    ("Sans l'initialisation, une démonstration par récurrence :", "n'est pas valable", "reste valable", "est plus courte", "devient une analyse-synthèse"),
    ("La récurrence permet de démontrer par exemple que :", "$1 + 2 + \\ldots + n = \\dfrac{n(n + 1)}{2}$ pour tout $n \\geqslant 1$", "$\\sqrt{2}$ est irrationnel", "il existe un nombre premier pair", "$\\pi > 3$"),
    ("Pour montrer par récurrence que $u_n \\leqslant 2$ avec $u_{n+1} = \\dfrac{u_n + 2}{2}$ et $u_0 = 0$, l'hérédité utilise :", "$u_n \\leqslant 2 \\Rightarrow \\dfrac{u_n + 2}{2} \\leqslant 2$", "$u_0 = 0$", "$u_n = 2$", "$u_{n+1} = u_n$"),
    ("Une récurrence prouve une propriété :", "pour tous les entiers à partir d'un rang", "pour un seul entier", "pour tous les réels", "pour aucun entier"),
])
