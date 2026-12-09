# Compléments CAPES de mathématiques (programme bac+3, session 2027) : un type de questions par point du programme non couvert.
import random, math
from fractions import Fraction as Fr
THEMES = {"ens": ("Raisonnement et vocabulaire ensembliste", "34495E"), "cpx": ("Nombres complexes", "8E44AD"),
          "f1": ("Fonctions d'une variable réelle", "C77F0A"), "f2": ("Fonctions de deux variables réelles", "D35400"),
          "cpa": ("Courbes paramétrées", "B9770E"), "ied": ("Calcul intégral et équations différentielles", "A04000"),
          "sui": ("Nombres réels et suites réelles", "C0392B"), "ssf": ("Suites et séries de fonctions", "922B21"),
          "lin": ("Algèbre linéaire", "1F6FA8"), "gaf": ("Géométrie affine du plan et de l'espace", "2471A3"),
          "arp": ("Arithmétique et polynômes", "6A4C93"), "grp": ("Groupes", "5B2C6F"),
          "euc": ("Produit scalaire et espaces euclidiens", "1A5276"), "den": ("Dénombrement", "117A65"),
          "pro": ("Probabilités", "2E7D6B"), "st1": ("Série statistique à une variable", "196F3D"),
          "st2": ("Série statistique à deux variables", "0E6655")}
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
fixed("ens", "Image directe f(A) et image réciproque f⁻¹(B) ; f injective : f(x) = f(y) ⟹ x = y ; surjective : tout élément de l'arrivée a un antécédent ; bijective : les deux.", [
    ("$f : \\mathbb{R} \\to \\mathbb{R}$, $x \\mapsto x^2$ est :", "ni injective ni surjective", "bijective", "injective", "surjective"),
    ("$f : \\mathbb{R} \\to \\mathbb{R}^+$, $x \\mapsto x^2$ est :", "surjective mais pas injective", "injective", "bijective", "ni l'une ni l'autre"),
    ("$f : \\mathbb{R}^+ \\to \\mathbb{R}^+$, $x \\mapsto x^2$ est :", "bijective", "non injective", "non surjective", "constante"),
    ("$\\exp : \\mathbb{R} \\to \\mathbb{R}$ est :", "injective mais pas surjective", "bijective", "surjective", "ni l'une ni l'autre"),
    ("Avec $f(x) = x^2$, l'image réciproque $f^{-1}(\\{4\\})$ est :", "$\\{-2\\,;\\,2\\}$", "$\\{2\\}$", "$\\{16\\}$", "$\\varnothing$"),
    ("Avec $f(x) = x^2$, l'image directe $f([-1\\,;\\,2])$ est :", "$[0\\,;\\,4]$", "$[1\\,;\\,4]$", "$[-1\\,;\\,4]$", "$[0\\,;\\,2]$"),
    ("La composée de deux injections est :", "injective", "surjective", "non injective en général", "constante"),
    ("$A \\setminus (B \\cup C)$ =", "$(A \\setminus B) \\cap (A \\setminus C)$", "$(A \\setminus B) \\cup (A \\setminus C)$", "$A \\cap B \\cap C$", "$A \\cup B$"),
])
fixed("ens", "Raisonnements : récurrence (simple ou forte), contraposée, absurde, analyse-synthèse ; une relation d'équivalence est réflexive, symétrique et transitive.", [
    ("Une relation d'équivalence est :", "réflexive, symétrique et transitive", "réflexive, antisymétrique et transitive", "symétrique seulement", "totale"),
    ("Une relation d'ordre est :", "réflexive, antisymétrique et transitive", "réflexive, symétrique et transitive", "symétrique et transitive", "non réflexive"),
    ("La congruence modulo $n$ est une relation :", "d'équivalence", "d'ordre", "ni l'une ni l'autre", "antisymétrique"),
    ("La divisibilité sur $\\mathbb{N}^*$ est une relation :", "d'ordre partiel", "d'équivalence", "d'ordre total", "symétrique"),
    ("La récurrence forte suppose, pour prouver $P(n + 1)$ :", "$P(k)$ vraie pour tous les $k \\leqslant n$", "$P(n)$ seulement", "$P(n + 2)$", "rien"),
    ("Pour montrer que toute fonction est somme d'une fonction paire et d'une impaire, on utilise souvent :", "l'analyse-synthèse", "la récurrence", "un contre-exemple", "l'absurde uniquement"),
    ("La négation de « $\\forall \\varepsilon > 0,\\ \\exists N,\\ \\forall n \\geqslant N,\\ |u_n - \\ell| < \\varepsilon$ » commence par :", "$\\exists \\varepsilon > 0,\\ \\forall N,\\ \\exists n \\geqslant N$", "$\\forall \\varepsilon > 0,\\ \\exists N$", "$\\exists N,\\ \\forall \\varepsilon$", "$\\forall n$"),
    ("Le nombre de classes d'équivalence de la congruence modulo 5 sur $\\mathbb{Z}$ est :", "$5$", "$4$", "infini", "$1$"),
])
fixed("f2", "Fonctions de deux variables : dérivées partielles ∂f/∂x (y fixé) et ∂f/∂y (x fixé) ; un point critique annule le gradient ; f est de classe C¹ si ses dérivées partielles existent et sont continues.", [
    ("Pour $f(x, y) = x^2y + 3y$, $\\dfrac{\\partial f}{\\partial x}$ =", "$2xy$", "$x^2 + 3$", "$2x + 3$", "$2xy + 3$"),
    ("Pour $f(x, y) = x^2y + 3y$, $\\dfrac{\\partial f}{\\partial y}$ =", "$x^2 + 3$", "$2xy$", "$3$", "$x^2y$"),
    ("Pour $f(x, y) = e^{xy}$, $\\dfrac{\\partial f}{\\partial x}$ =", "$ye^{xy}$", "$xe^{xy}$", "$e^{xy}$", "$xye^{xy}$"),
    ("Un point critique de $f$ est un point où :", "le gradient est nul", "$f$ est nulle", "$f$ n'est pas continue", "$f$ est maximale"),
    ("Le point critique de $f(x, y) = x^2 + y^2 - 2x$ est :", "$(1\\,;\\,0)$", "$(0\\,;\\,0)$", "$(2\\,;\\,0)$", "$(0\\,;\\,1)$"),
    ("Le gradient de $f(x, y) = 3x - 2y$ est :", "$(3\\,;\\,-2)$", "$(3\\,;\\,2)$", "$(-2\\,;\\,3)$", "$(0\\,;\\,0)$"),
    ("En un extremum local intérieur d'une fonction de classe $C^1$ :", "les deux dérivées partielles sont nulles", "$f = 0$", "une seule dérivée partielle est nulle", "$f$ n'est pas dérivable"),
    ("$f(x, y) = x^2 - y^2$ admet en $(0\\,;\\,0)$ :", "un point col (ni max ni min)", "un minimum", "un maximum", "un point non critique"),
])
fixed("f2", "Développement à l'ordre 1 : f(a + h, b + k) = f(a, b) + h ∂f/∂x(a, b) + k ∂f/∂y(a, b) + o(‖(h, k)‖) ; dérivée de t ↦ f(x(t), y(t)) : x'(t)∂f/∂x + y'(t)∂f/∂y.", [
    ("Si $g(t) = f(t, t^2)$, alors $g'(t)$ =", "$\\dfrac{\\partial f}{\\partial x}(t, t^2) + 2t\\dfrac{\\partial f}{\\partial y}(t, t^2)$", "$\\dfrac{\\partial f}{\\partial x} \\times \\dfrac{\\partial f}{\\partial y}$", "$2t\\,f(t, t^2)$", "$\\dfrac{\\partial f}{\\partial x}(t, t^2)$"),
    ("Avec $f(1, 2) = 5$, $\\partial_x f(1, 2) = 3$, $\\partial_y f(1, 2) = -1$, une approximation de $f(1{,}1\\,;\\,2{,}2)$ est :", "$5{,}1$", "$5{,}5$", "$4{,}9$", "$5$"),
    ("Le plan tangent à la surface $z = f(x, y)$ en $(a, b)$ a pour équation :", "$z = f(a, b) + \\partial_x f(a, b)(x - a) + \\partial_y f(a, b)(y - b)$", "$z = f(a, b)$", "$z = x + y$", "$z = \\partial_x f\\,\\partial_y f$"),
    ("Une fonction dont les dérivées partielles existent en un point est-elle forcément continue en ce point ?", "non", "oui", "oui si elle est polynomiale seulement", "toujours différentiable"),
    ("Pour $f(x, y) = xy$, la dérivée de $g(t) = f(\\cos t, \\sin t)$ est :", "$\\cos^2 t - \\sin^2 t$", "$-\\sin t\\cos t$", "$2\\sin t\\cos t$", "$0$"),
    ("Les lignes de niveau de $f(x, y) = x^2 + y^2$ sont :", "des cercles centrés en O", "des droites", "des paraboles", "des hyperboles"),
    ("Le gradient de $f$ en un point est orthogonal :", "à la ligne de niveau passant par ce point", "à l'axe des abscisses", "au vecteur nul", "au plan tangent toujours"),
    ("Le théorème de Schwarz affirme, pour $f$ de classe $C^2$ :", "$\\partial_x\\partial_y f = \\partial_y\\partial_x f$", "$\\partial_x f = \\partial_y f$", "$\\partial_x^2 f = 0$", "$f$ est linéaire"),
])
fixed("cpa", "Courbe paramétrée t ↦ (x(t), y(t)) : vecteur vitesse (x'(t), y'(t)) tangent si non nul ; point stationnaire si x'(t) = y'(t) = 0. En polaires, r = ρ(θ) donne x = ρ cos θ, y = ρ sin θ.", [
    ("Le vecteur tangent à la courbe $t \\mapsto (t^2, t^3)$ en $t = 1$ est dirigé par :", "$(2\\,;\\,3)$", "$(1\\,;\\,1)$", "$(1\\,;\\,3)$", "$(2\\,;\\,1)$"),
    ("La courbe $t \\mapsto (\\cos t, \\sin t)$ est :", "le cercle unité", "une parabole", "une droite", "une ellipse non circulaire"),
    ("La courbe $t \\mapsto (2\\cos t, 3\\sin t)$ est :", "une ellipse", "un cercle", "une hyperbole", "une droite"),
    ("Pour $t \\mapsto (t^2, t^3)$, le point de paramètre 0 est :", "stationnaire", "régulier", "inexistant", "à l'infini"),
    ("La courbe polaire $r = 2$ est :", "le cercle de centre O et de rayon 2", "une droite", "une spirale", "une cardioïde"),
    ("La courbe polaire $r = \\theta$ est :", "une spirale d'Archimède", "un cercle", "une droite", "une ellipse"),
    ("En coordonnées polaires, $x$ =", "$r\\cos\\theta$", "$r\\sin\\theta$", "$r\\theta$", "$\\cos\\theta$"),
    ("La longueur de l'arc $t \\in [a, b] \\mapsto (x(t), y(t))$ vaut :", "$\\int_a^b \\sqrt{x'(t)^2 + y'(t)^2}\\,dt$", "$\\int_a^b (x' + y')\\,dt$", "$x(b) - x(a)$", "$\\sqrt{x(b)^2 + y(b)^2}$"),
])
fixed("cpa", "Étude d'une courbe paramétrée : domaine, symétries, variations de x et y, points stationnaires, branches infinies ; la courbe t ↦ (t, f(t)) est le graphe de f.", [
    ("La courbe $t \\mapsto (t, f(t))$ est :", "la courbe représentative de $f$", "un cercle", "une droite verticale", "un point"),
    ("Si $x(-t) = x(t)$ et $y(-t) = -y(t)$, la courbe est symétrique par rapport :", "à l'axe des abscisses", "à l'axe des ordonnées", "à l'origine", "à la droite $y = x$"),
    ("Si $x(-t) = -x(t)$ et $y(-t) = -y(t)$, la courbe est symétrique par rapport :", "à l'origine", "à l'axe des abscisses", "à l'axe des ordonnées", "à la droite $y = 1$"),
    ("Si $x(t)$ et $y(t)$ sont $2\\pi$-périodiques, on étudie la courbe sur :", "un intervalle de longueur $2\\pi$", "$\\mathbb{R}$ tout entier", "$[0\\,;\\,1]$", "un seul point"),
    ("La courbe $t \\mapsto (t, t^2)$ est :", "une parabole", "un cercle", "une droite", "une hyperbole"),
    ("Si $x'(t_0) = 0$ et $y'(t_0) \\neq 0$, la tangente au point de paramètre $t_0$ est :", "verticale", "horizontale", "inexistante", "la première bissectrice"),
    ("Si $y'(t_0) = 0$ et $x'(t_0) \\neq 0$, la tangente est :", "horizontale", "verticale", "inexistante", "oblique"),
    ("La courbe $t \\mapsto (\\cos^3 t, \\sin^3 t)$ s'appelle :", "l'astroïde", "la cardioïde", "la lemniscate", "la cycloïde"),
])
fixed("f1", "Théorèmes fondamentaux : Rolle (f(a) = f(b) ⟹ f' s'annule), accroissements finis (f(b) - f(a) = (b - a)f'(c)), inégalité des accroissements finis, fonctions continues sur un segment bornées et atteignant leurs bornes.", [
    ("Le théorème de Rolle s'applique si $f$ est continue sur $[a, b]$, dérivable sur $]a, b[$ et :", "$f(a) = f(b)$", "$f(a) = 0$", "$f'(a) = 0$", "$f$ croissante"),
    ("Le théorème des accroissements finis affirme qu'il existe $c \\in ]a, b[$ tel que :", "$f(b) - f(a) = (b - a)f'(c)$", "$f(c) = 0$", "$f'(c) = 0$", "$f(b) = f(a)$"),
    ("Si $|f'| \\leqslant M$ sur $[a, b]$, alors :", "$|f(b) - f(a)| \\leqslant M|b - a|$", "$|f(b)| \\leqslant M$", "$f$ est constante", "$f(a) = M$"),
    ("Une fonction continue sur un segment est :", "bornée et atteint ses bornes", "toujours monotone", "toujours dérivable", "toujours positive"),
    ("Une fonction continue et strictement monotone sur un intervalle réalise :", "une bijection sur son image", "une constante", "une fonction paire", "une surjection sur $\\mathbb{R}$"),
    ("$|\\sin x - \\sin y| \\leqslant$", "$|x - y|$", "$|x + y|$", "$1$ seulement", "$0$"),
    ("Une fonction dérivable de dérivée nulle sur un intervalle est :", "constante", "nulle", "linéaire", "périodique"),
    ("Une fonction continue est-elle forcément dérivable ?", "non (exemple : $|x|$ en 0)", "oui", "oui sur un segment", "oui si elle est bornée"),
])
fixed("f1", "Formule de Taylor-Young : f(a + h) = f(a) + hf'(a) + … + hⁿf⁽ⁿ⁾(a)/n! + o(hⁿ) ; développements usuels en 0 : eˣ, sin, cos, ln(1 + x), (1 + x)^α.", [
    ("Le développement limité à l'ordre 2 en 0 de $e^x$ est :", "$1 + x + \\dfrac{x^2}{2} + o(x^2)$", "$1 + x + x^2 + o(x^2)$", "$x + \\dfrac{x^2}{2}$", "$1 - x + \\dfrac{x^2}{2}$"),
    ("Le développement limité à l'ordre 3 en 0 de $\\sin x$ est :", "$x - \\dfrac{x^3}{6} + o(x^3)$", "$x + \\dfrac{x^3}{6}$", "$1 - \\dfrac{x^2}{2}$", "$x - x^3$"),
    ("Le développement limité à l'ordre 2 en 0 de $\\cos x$ est :", "$1 - \\dfrac{x^2}{2} + o(x^2)$", "$1 + \\dfrac{x^2}{2}$", "$x - \\dfrac{x^2}{2}$", "$1 - x^2$"),
    ("Le développement limité à l'ordre 1 en 0 de $(1 + x)^\\alpha$ est :", "$1 + \\alpha x + o(x)$", "$1 + x^\\alpha$", "$\\alpha + x$", "$1 - \\alpha x$"),
    ("$\\lim_{x \\to 0} \\dfrac{1 - \\cos x}{x^2}$ =", "$\\dfrac{1}{2}$", "$0$", "$1$", "$+\\infty$"),
    ("$\\lim_{x \\to 0} \\dfrac{\\sin x - x}{x^3}$ =", "$-\\dfrac{1}{6}$", "$0$", "$\\dfrac{1}{6}$", "$1$"),
    ("$\\ln(1 + x) \\sim$ en 0 :", "$x$", "$1$", "$x^2$", "$\\ln x$"),
    ("$\\tan x$ en 0 a pour développement à l'ordre 3 :", "$x + \\dfrac{x^3}{3} + o(x^3)$", "$x - \\dfrac{x^3}{3}$", "$x + \\dfrac{x^3}{6}$", "$1 + x$"),
])
fixed("f1", "Fonctions réciproques usuelles : arcsin, arccos, arctan ; (arctan)' = 1/(1 + x²), (arcsin)' = 1/√(1 - x²). Fonctions hyperboliques : ch' = sh, sh' = ch, ch² - sh² = 1.", [
    ("La dérivée de $\\arctan x$ est :", "$\\dfrac{1}{1 + x^2}$", "$\\dfrac{1}{\\sqrt{1 - x^2}}$", "$-\\dfrac{1}{1 + x^2}$", "$\\dfrac{1}{\\cos^2 x}$"),
    ("La dérivée de $\\arcsin x$ est :", "$\\dfrac{1}{\\sqrt{1 - x^2}}$", "$\\dfrac{1}{1 + x^2}$", "$-\\dfrac{1}{\\sqrt{1 - x^2}}$", "$\\cos x$"),
    ("$\\arctan 1$ =", "$\\dfrac{\\pi}{4}$", "$\\dfrac{\\pi}{2}$", "$1$", "$\\dfrac{\\pi}{3}$"),
    ("$\\arcsin\\dfrac{1}{2}$ =", "$\\dfrac{\\pi}{6}$", "$\\dfrac{\\pi}{3}$", "$\\dfrac{\\pi}{4}$", "$30$"),
    ("$\\lim_{x \\to +\\infty} \\arctan x$ =", "$\\dfrac{\\pi}{2}$", "$\\pi$", "$+\\infty$", "$1$"),
    ("$\\mathrm{ch}^2 x - \\mathrm{sh}^2 x$ =", "$1$", "$0$", "$\\mathrm{ch}(2x)$", "$-1$"),
    ("La dérivée de $\\mathrm{sh}$ est :", "$\\mathrm{ch}$", "$-\\mathrm{ch}$", "$\\mathrm{sh}$", "$\\mathrm{th}$"),
    ("$\\mathrm{ch}\\,x$ =", "$\\dfrac{e^x + e^{-x}}{2}$", "$\\dfrac{e^x - e^{-x}}{2}$", "$e^x$", "$\\cos(ix)$ seulement"),
])
fixed("sui", "ℝ vérifie la propriété de la borne supérieure ; suites adjacentes (une croissante, l'autre décroissante, différence → 0) convergent vers la même limite ; théorème de Bolzano-Weierstrass : toute suite bornée a une sous-suite convergente.", [
    ("Toute partie non vide et majorée de $\\mathbb{R}$ admet :", "une borne supérieure", "un plus grand élément", "un minimum", "une limite"),
    ("La borne supérieure de $]0\\,;\\,1[$ est :", "$1$ (non atteinte)", "$0$", "il n'y en a pas", "$1$, maximum"),
    ("Deux suites adjacentes :", "convergent vers la même limite", "divergent", "sont constantes", "ont des limites différentes"),
    ("Le théorème de Bolzano-Weierstrass affirme que toute suite bornée :", "admet une sous-suite convergente", "converge", "est monotone", "est constante"),
    ("Une suite de Cauchy réelle :", "converge", "diverge", "est monotone", "est nulle"),
    ("$u_n = \\sum_{k=0}^{n} \\dfrac{1}{k!}$ et $v_n = u_n + \\dfrac{1}{n \\cdot n!}$ sont adjacentes ; leur limite commune est :", "$e$", "$1$", "$2$", "$\\pi$"),
    ("Si $u_n \\sim v_n$ et $v_n \\to \\ell$, alors :", "$u_n \\to \\ell$", "$u_n \\to 0$", "$u_n = v_n$", "on ne peut rien dire"),
    ("$\\mathbb{Q}$ est dense dans $\\mathbb{R}$ signifie :", "entre deux réels distincts il existe un rationnel", "tout réel est rationnel", "$\\mathbb{Q}$ est fini", "$\\mathbb{Q} = \\mathbb{R}$"),
])
fixed("sui", "Comparaison de suites : uₙ = o(vₙ), uₙ ~ vₙ, uₙ = O(vₙ) ; croissances comparées : (ln n)^a = o(n^b), n^b = o(qⁿ) pour q > 1, qⁿ = o(n!).", [
    ("Laquelle est négligeable devant les autres en $+\\infty$ ?", "$\\ln n$", "$n$", "$2^n$", "$n!$"),
    ("$n^{100}$ est négligeable devant :", "$1{,}01^n$", "$n^{99}$", "$\\ln n$", "$100$"),
    ("$2^n$ est négligeable devant :", "$n!$", "$n^{10}$", "$n$", "$\\ln n$"),
    ("$n^2 + 3n + 1 \\sim$", "$n^2$", "$3n$", "$1$", "$n^3$"),
    ("$\\sqrt{n + 1} - \\sqrt{n} \\sim$", "$\\dfrac{1}{2\\sqrt{n}}$", "$1$", "$0$", "$\\sqrt{n}$"),
    ("Si $u_n = o(v_n)$, alors $\\dfrac{u_n}{v_n}$ tend vers :", "$0$", "$1$", "$+\\infty$", "$\\ell \\neq 0$"),
    ("La formule de Stirling donne $n! \\sim$", "$\\sqrt{2\\pi n}\\left(\\dfrac{n}{e}\\right)^n$", "$n^n$", "$e^n$", "$2^n$"),
    ("$\\left(1 + \\dfrac{1}{n}\\right)^n$ tend vers :", "$e$", "$1$", "$+\\infty$", "$0$"),
])
fixed("ied", "Intégrale de Riemann : sommes de Riemann (1/n)Σf(k/n) → ∫₀¹f ; changement de variable ; théorème fondamental : x ↦ ∫ₐˣ f(t)dt est la primitive de f (continue) nulle en a.", [
    ("$\\lim \\dfrac{1}{n}\\sum_{k=1}^{n} \\dfrac{k}{n}$ =", "$\\dfrac{1}{2}$", "$1$", "$0$", "$+\\infty$"),
    ("$\\lim \\dfrac{1}{n}\\sum_{k=1}^{n} \\left(\\dfrac{k}{n}\\right)^2$ =", "$\\dfrac{1}{3}$", "$\\dfrac{1}{2}$", "$1$", "$0$"),
    ("La dérivée de $F(x) = \\int_0^x e^{-t^2}\\,dt$ est :", "$e^{-x^2}$", "$-2xe^{-x^2}$", "$0$", "$\\int_0^x -2te^{-t^2}\\,dt$"),
    ("$\\int_0^1 \\dfrac{dx}{1 + x^2}$ =", "$\\dfrac{\\pi}{4}$", "$\\ln 2$", "$1$", "$\\dfrac{\\pi}{2}$"),
    ("$\\int_0^{\\pi} \\sin x\\,dx$ =", "$2$", "$0$", "$1$", "$\\pi$"),
    ("Avec le changement de variable $u = x^2$, $\\int_0^1 2x e^{x^2}\\,dx$ =", "$e - 1$", "$e$", "$1$", "$2e$"),
    ("L'intégrale $\\int_1^{+\\infty} \\dfrac{dx}{x^2}$ :", "converge et vaut 1", "diverge", "vaut 0", "vaut 2"),
    ("L'intégrale $\\int_1^{+\\infty} \\dfrac{dx}{x}$ :", "diverge", "converge vers 1", "vaut $\\ln 2$", "vaut 0"),
])
fixed("ied", "Équations différentielles linéaires d'ordre 2 à coefficients constants : y'' + ay' + by = 0 ; équation caractéristique r² + ar + b = 0 ; racines réelles distinctes, double ou complexes conjuguées.", [
    ("Les solutions de $y'' - y = 0$ sont :", "$Ae^x + Be^{-x}$", "$A\\cos x + B\\sin x$", "$(A + Bx)e^x$", "$Ae^x$"),
    ("Les solutions de $y'' + y = 0$ sont :", "$A\\cos x + B\\sin x$", "$Ae^x + Be^{-x}$", "$Ae^{ix}$ seulement", "$A + Bx$"),
    ("Les solutions de $y'' - 2y' + y = 0$ sont :", "$(A + Bx)e^x$", "$Ae^x + Be^{-x}$", "$A\\cos x + B\\sin x$", "$Ae^{2x}$"),
    ("Les solutions de $y'' + 4y = 0$ sont :", "$A\\cos 2x + B\\sin 2x$", "$A\\cos 4x + B\\sin 4x$", "$Ae^{2x} + Be^{-2x}$", "$A\\cos x + B\\sin x$"),
    ("L'équation caractéristique de $y'' + 3y' + 2y = 0$ est :", "$r^2 + 3r + 2 = 0$", "$r^2 + 2r + 3 = 0$", "$3r + 2 = 0$", "$r^2 = 0$"),
    ("Les solutions de $y'' + 3y' + 2y = 0$ sont :", "$Ae^{-x} + Be^{-2x}$", "$Ae^{x} + Be^{2x}$", "$A\\cos x + B\\sin 2x$", "$(A + Bx)e^{-x}$"),
    ("L'ensemble des solutions d'une équation linéaire homogène d'ordre 2 est un espace vectoriel de dimension :", "$2$", "$1$", "infinie", "$0$"),
    ("Pour $y' + a(x)y = 0$ ($a$ continue), les solutions sont :", "$Ce^{-A(x)}$ avec $A$ primitive de $a$", "$Ce^{A(x)}$", "$C + A(x)$", "$Ca(x)$"),
])
fixed("ssf", "Convergence simple et uniforme d'une suite de fonctions ; la limite uniforme de fonctions continues est continue ; une série entière converge sur un disque de rayon R (règle de d'Alembert).", [
    ("$f_n(x) = x^n$ sur $[0\\,;\\,1]$ converge simplement vers :", "la fonction nulle sur $[0, 1[$ et 1 en 1", "la fonction nulle", "la fonction 1", "$x$"),
    ("La convergence de $x^n$ sur $[0\\,;\\,1]$ est-elle uniforme ?", "non (la limite n'est pas continue)", "oui", "oui sur $[0\\,;\\,1]$ entier", "on ne peut pas savoir"),
    ("La limite uniforme d'une suite de fonctions continues est :", "continue", "dérivable", "constante", "discontinue"),
    ("Le rayon de convergence de $\\sum x^n$ est :", "$1$", "$0$", "$+\\infty$", "$2$"),
    ("Le rayon de convergence de $\\sum \\dfrac{x^n}{n!}$ est :", "$+\\infty$", "$1$", "$0$", "$e$"),
    ("$\\sum_{n \\geqslant 0} \\dfrac{x^n}{n!}$ =", "$e^x$", "$\\dfrac{1}{1 - x}$", "$\\ln(1 + x)$", "$\\cos x$"),
    ("Pour $|x| < 1$, $\\sum_{n \\geqslant 1} \\dfrac{x^n}{n}$ =", "$-\\ln(1 - x)$", "$\\ln(1 + x)$", "$e^x - 1$", "$\\dfrac{x}{1 - x}$"),
    ("Le rayon de convergence de $\\sum n^2 x^n$ est :", "$1$", "$0$", "$+\\infty$", "$\\dfrac{1}{2}$"),
])
fixed("lin", "Pour une application linéaire f : E → F, ker f et Im f sont des sous-espaces ; f injective ⟺ ker f = {0} ; en dimension finie, dim E = dim ker f + rg f.", [
    ("$f$ linéaire est injective si et seulement si :", "$\\ker f = \\{0\\}$", "$\\mathrm{Im} f = F$", "$f(0) = 0$", "$\\det f = 1$"),
    ("Un endomorphisme d'un espace de dimension finie injectif est :", "bijectif", "seulement injectif", "nul", "non surjectif"),
    ("Si $f : \\mathbb{R}^5 \\to \\mathbb{R}^3$ est linéaire, $\\dim \\ker f$ est au moins :", "$2$", "$0$", "$3$", "$5$"),
    ("Le rang d'une application linéaire est :", "la dimension de son image", "la dimension de son noyau", "son déterminant", "sa trace"),
    ("Une famille libre de $\\mathbb{R}^3$ a au plus :", "3 vecteurs", "2 vecteurs", "4 vecteurs", "une infinité"),
    ("Une famille génératrice de $\\mathbb{R}^3$ a au moins :", "3 vecteurs", "2 vecteurs", "1 vecteur", "4 vecteurs"),
    ("La dimension de $\\mathbb{R}_n[X]$ (polynômes de degré ≤ n) est :", "$n + 1$", "$n$", "$2n$", "infinie"),
    ("La dimension de $\\mathcal{M}_n(\\mathbb{R})$ est :", "$n^2$", "$n$", "$2n$", "$n!$"),
])
fixed("lin", "Matrice d'une application linéaire dans des bases ; changement de base : A' = P⁻¹AP ; une matrice est diagonalisable si elle admet une base de vecteurs propres (par exemple n valeurs propres distinctes).", [
    ("Deux matrices semblables ont :", "le même déterminant et la même trace", "les mêmes coefficients", "des rangs différents", "des valeurs propres différentes"),
    ("La formule de changement de base pour un endomorphisme est :", "$A' = P^{-1}AP$", "$A' = PAP$", "$A' = A + P$", "$A' = P^{-1}A$"),
    ("Une matrice de taille $n$ ayant $n$ valeurs propres distinctes est :", "diagonalisable", "nilpotente", "non inversible", "symétrique"),
    ("La matrice $\\begin{pmatrix} 1 & 1 \\\\ 0 & 1 \\end{pmatrix}$ est-elle diagonalisable ?", "non", "oui", "oui sur $\\mathbb{C}$", "oui car triangulaire"),
    ("Une matrice symétrique réelle est :", "diagonalisable dans une base orthonormée", "jamais diagonalisable", "toujours inversible", "nilpotente"),
    ("Le polynôme caractéristique de $A$ est :", "$\\det(XI - A)$", "$\\det A$", "$\\mathrm{tr} A$", "$A^2$"),
    ("Si $A$ est diagonalisable, $A^n$ =", "$PD^nP^{-1}$", "$P^nDP$", "$nA$", "$D^n$"),
    ("Une matrice nilpotente non nulle a pour seule valeur propre :", "$0$", "$1$", "$-1$", "aucune"),
])
fixed("gaf", "Géométrie affine : un sous-espace affine est un point + une direction vectorielle ; barycentres ; deux droites de l'espace peuvent être non coplanaires ; une application affine conserve les barycentres.", [
    ("Un sous-espace affine est défini par :", "un point et une direction (sous-espace vectoriel)", "un vecteur seulement", "deux points seulement", "un angle"),
    ("Le barycentre de $(A, 1)$ et $(B, 1)$ est :", "le milieu de [AB]", "le point A", "le point B", "le symétrique de A par rapport à B"),
    ("Le barycentre de $(A, 1)$, $(B, 1)$, $(C, 1)$ est :", "le centre de gravité du triangle", "l'orthocentre", "le centre du cercle circonscrit", "le centre du cercle inscrit"),
    ("Une application affine conserve :", "les barycentres et l'alignement", "les longueurs", "les angles", "les aires"),
    ("Dans l'espace, deux plans non parallèles se coupent selon :", "une droite", "un point", "un plan", "rien"),
    ("L'image d'un parallélogramme par une application affine bijective est :", "un parallélogramme", "un carré", "un rectangle", "un trapèze quelconque"),
    ("Une homothétie de rapport $k$ multiplie les aires par :", "$k^2$", "$k$", "$|k|$", "$k^3$"),
    ("Le barycentre de $(A, 2)$ et $(B, 1)$ est le point G tel que :", "$\\overrightarrow{AG} = \\dfrac{1}{3}\\overrightarrow{AB}$", "$\\overrightarrow{AG} = \\dfrac{2}{3}\\overrightarrow{AB}$", "$G$ est le milieu", "$\\overrightarrow{AG} = 2\\overrightarrow{AB}$"),
])
fixed("gaf", "Équations : une droite du plan ax + by + c = 0 ; un plan de l'espace ax + by + cz + d = 0 ; une droite de l'espace par un système de deux équations de plans ou une représentation paramétrique.", [
    ("Dans l'espace, une droite peut être définie par :", "deux équations de plans sécants", "une seule équation", "trois points quelconques", "une équation de cercle"),
    ("Le plan passant par O de vecteurs directeurs $(1, 0, 0)$ et $(0, 1, 0)$ a pour équation :", "$z = 0$", "$x = 0$", "$y = 0$", "$x + y = 0$"),
    ("Les plans $x + y + z = 1$ et $2x + 2y + 2z = 5$ sont :", "parallèles distincts", "sécants", "confondus", "perpendiculaires"),
    ("Les plans $x + y = 0$ et $x - y = 0$ sont :", "sécants (perpendiculaires)", "parallèles", "confondus", "disjoints"),
    ("Le point $(1\\,;\\,2\\,;\\,3)$ appartient-il au plan $x + y - z = 0$ ?", "oui", "non", "il est le vecteur normal", "on ne peut pas savoir"),
    ("Une droite du plan d'équation $2x - y + 3 = 0$ a pour vecteur directeur :", "$(1\\,;\\,2)$", "$(2\\,;\\,-1)$", "$(-1\\,;\\,2)$", "$(3\\,;\\,0)$"),
    ("Trois points non alignés de l'espace définissent :", "un unique plan", "une droite", "deux plans", "aucun plan"),
    ("Quatre points de l'espace sont coplanaires si :", "les vecteurs $\\overrightarrow{AB}, \\overrightarrow{AC}, \\overrightarrow{AD}$ sont liés", "ils sont alignés deux à deux", "ils forment un carré", "ils sont distincts"),
])
fixed("cpx", "Forme algébrique a + ib, conjugué, module ; formule de Moivre (cos θ + i sin θ)ⁿ = cos nθ + i sin nθ ; formules d'Euler cos θ = (e^{iθ} + e^{-iθ})/2 ; résolution de az² + bz + c = 0 dans ℂ.", [
    ("$(1 + i)^2$ =", "$2i$", "$2$", "$0$", "$1 + i$"),
    ("Le conjugué de $3 - 2i$ est :", "$3 + 2i$", "$-3 + 2i$", "$-3 - 2i$", "$2 - 3i$"),
    ("$|3 + 4i|$ =", "$5$", "$7$", "$25$", "$1$"),
    ("Les solutions de $z^2 + 1 = 0$ sont :", "$i$ et $-i$", "$1$ et $-1$", "aucune", "$i$ seulement"),
    ("$\\cos\\theta$ =", "$\\dfrac{e^{i\\theta} + e^{-i\\theta}}{2}$", "$\\dfrac{e^{i\\theta} - e^{-i\\theta}}{2i}$", "$e^{i\\theta}$", "$\\dfrac{e^{i\\theta} - e^{-i\\theta}}{2}$"),
    ("$\\dfrac{1}{i}$ =", "$-i$", "$i$", "$1$", "$-1$"),
    ("$z\\bar{z}$ =", "$|z|^2$", "$|z|$", "$2\\mathrm{Re}(z)$", "$z^2$"),
    ("Les solutions de $z^2 - 2z + 2 = 0$ sont :", "$1 + i$ et $1 - i$", "$2$ et $0$", "$1$ et $2$", "$i$ et $-i$"),
])
fixed("arp", "Bézout : a ∧ b = 1 ⟺ il existe u, v entiers tels que au + bv = 1 ; Gauss : si a | bc et a ∧ b = 1, alors a | c ; petit théorème de Fermat : aᵖ ≡ a (mod p).", [
    ("Le théorème de Bézout caractérise :", "deux entiers premiers entre eux", "les nombres premiers", "le PPCM", "les carrés parfaits"),
    ("Une solution de $3u + 5v = 1$ est :", "$(2\\,;\\,-1)$", "$(1\\,;\\,1)$", "$(-1\\,;\\,1)$", "$(5\\,;\\,3)$"),
    ("Si $7 \\mid 3c$, alors d'après Gauss :", "$7 \\mid c$", "$3 \\mid c$", "$21 \\mid c$", "rien"),
    ("D'après le petit théorème de Fermat, $2^{12} \\bmod 13$ =", "$1$", "$0$", "$2$", "$12$"),
    ("$\\mathrm{pgcd}(a, b) \\times \\mathrm{ppcm}(a, b)$ =", "$ab$", "$a + b$", "$1$", "$a^2b^2$"),
    ("Un polynôme $P$ est divisible par $X - a$ si et seulement si :", "$P(a) = 0$", "$P(0) = a$", "$P'(a) = 0$", "$\\deg P = a$"),
    ("Un polynôme de degré $n$ à coefficients réels a au plus :", "$n$ racines réelles", "$n + 1$ racines", "$2n$ racines", "une racine"),
    ("Tout polynôme non constant à coefficients complexes :", "a au moins une racine complexe", "a une racine réelle", "est irréductible", "est de degré 2"),
])
fixed("grp", "Un groupe (G, ∗) : loi associative, élément neutre, tout élément a un symétrique. Sous-groupes ; ordre d'un élément ; théorème de Lagrange : l'ordre d'un sous-groupe divise l'ordre du groupe.", [
    ("Lequel est un groupe ?", "$(\\mathbb{Z}, +)$", "$(\\mathbb{N}, +)$", "$(\\mathbb{Z}, \\times)$", "$(\\mathbb{R}, \\times)$"),
    ("$(\\mathbb{R}^*, \\times)$ est-il un groupe ?", "oui", "non, 0 manque", "non, pas d'élément neutre", "non, pas associatif"),
    ("Le neutre de $(\\mathbb{Z}, +)$ est :", "$0$", "$1$", "$-1$", "il n'y en a pas"),
    ("D'après le théorème de Lagrange, dans un groupe d'ordre 12, un sous-groupe peut avoir pour ordre :", "$4$", "$5$", "$7$", "$8$"),
    ("Dans $(\\mathbb{Z}/6\\mathbb{Z}, +)$, l'ordre de $\\bar{2}$ est :", "$3$", "$2$", "$6$", "$1$"),
    ("Un groupe d'ordre premier est :", "cyclique", "non commutatif", "trivial", "infini"),
    ("Le groupe des racines 4-ièmes de l'unité est :", "cyclique d'ordre 4", "non commutatif", "d'ordre 2", "infini"),
    ("Le groupe symétrique $\\mathfrak{S}_3$ a pour ordre :", "$6$", "$3$", "$9$", "$8$"),
])
fixed("grp", "Morphisme de groupes f : f(xy) = f(x)f(y) ; son noyau est un sous-groupe ; f injectif ⟺ ker f = {e}. Exemples : exp de (ℝ, +) dans (ℝ*₊, ×), le déterminant de GLₙ dans ℝ*, la signature de 𝔖ₙ dans {±1}.", [
    ("$\\exp : (\\mathbb{R}, +) \\to (\\mathbb{R}^*_+, \\times)$ est :", "un isomorphisme de groupes", "un morphisme non injectif", "non un morphisme", "constant"),
    ("Le noyau d'un morphisme de groupes est :", "un sous-groupe", "un ensemble vide", "toujours le groupe entier", "un singleton toujours"),
    ("$\\det : GL_n(\\mathbb{R}) \\to (\\mathbb{R}^*, \\times)$ a pour noyau :", "$SL_n(\\mathbb{R})$", "$GL_n(\\mathbb{R})$", "$\\{I_n\\}$", "les matrices nulles"),
    ("La signature d'une transposition vaut :", "$-1$", "$1$", "$0$", "$2$"),
    ("Le groupe des isométries du plan qui conservent un carré a pour ordre :", "$8$", "$4$", "$2$", "$16$"),
    ("Les rotations de centre O forment un groupe isomorphe à :", "$\\mathbb{U}$ (complexes de module 1)", "$(\\mathbb{Z}, +)$", "$\\mathbb{R}^*$", "$\\mathfrak{S}_3$"),
    ("La composée de deux rotations de même centre est :", "une rotation de même centre", "une translation", "une réflexion", "une homothétie"),
    ("Un morphisme de groupes envoie le neutre sur :", "le neutre", "lui-même toujours", "0", "un élément d'ordre 2"),
])
fixed("euc", "Espace euclidien : base orthonormée, procédé de Gram-Schmidt, projection orthogonale sur un sous-espace (le projeté minimise la distance), inégalité de Cauchy-Schwarz |⟨u, v⟩| ≤ ‖u‖‖v‖.", [
    ("L'inégalité de Cauchy-Schwarz s'écrit :", "$|\\langle u, v\\rangle| \\leqslant \\|u\\|\\,\\|v\\|$", "$\\|u + v\\| = \\|u\\| + \\|v\\|$", "$\\langle u, v\\rangle \\geqslant 0$", "$\\|u\\| \\leqslant \\|v\\|$"),
    ("Le procédé de Gram-Schmidt transforme une base en :", "une base orthonormée", "une base quelconque", "une famille liée", "une matrice diagonale"),
    ("Le projeté orthogonal de $x$ sur un sous-espace $F$ est :", "le point de $F$ le plus proche de $x$", "le point le plus éloigné", "le vecteur nul", "$x$ lui-même toujours"),
    ("Une matrice orthogonale $Q$ vérifie :", "$Q^TQ = I$", "$Q^2 = I$", "$\\det Q = 0$", "$Q = Q^T$ toujours"),
    ("Le déterminant d'une matrice orthogonale vaut :", "$1$ ou $-1$", "$0$", "$2$", "n'importe quelle valeur"),
    ("$\\langle u, v\\rangle = \\dfrac{1}{4}(\\|u + v\\|^2 - \\|u - v\\|^2)$ est l'identité :", "de polarisation", "de Pythagore", "du parallélogramme", "de Cauchy-Schwarz"),
    ("$\\|u + v\\|^2 + \\|u - v\\|^2$ =", "$2(\\|u\\|^2 + \\|v\\|^2)$", "$4\\langle u, v\\rangle$", "$\\|u\\|^2$", "$0$"),
    ("Dans $\\mathbb{R}^3$, l'orthogonal d'un plan est :", "une droite", "un plan", "l'espace entier", "un point seulement"),
])
fixed("den", "Dénombrement : principe additif et multiplicatif, p-listes (nᵖ), arrangements n!/(n - p)!, combinaisons C(n, p) ; tirages avec ou sans ordre, avec ou sans remise.", [
    ("Nombre de mots de 4 lettres (avec répétition) sur un alphabet de 26 lettres :", "$26^4$", "$4^{26}$", "$\\binom{26}{4}$", "$26 \\times 4$"),
    ("Nombre de façons de choisir 3 délégués parmi 25 élèves :", "$\\binom{25}{3}$", "$25^3$", "$25 \\times 24 \\times 23$", "$3!$"),
    ("Nombre de tiercés dans l'ordre avec 10 chevaux :", "$10 \\times 9 \\times 8$", "$\\binom{10}{3}$", "$10^3$", "$3!$"),
    ("Nombre d'anagrammes de « MATHS » :", "$120$", "$25$", "$60$", "$5$"),
    ("Nombre de mains de 5 cartes dans un jeu de 32 :", "$\\binom{32}{5}$", "$32^5$", "$\\dfrac{32!}{27!}$", "$5!$"),
    ("Nombre de chemins sur un quadrillage de (0,0) à (3,2) avec des pas droite/haut :", "$\\binom{5}{2} = 10$", "$6$", "$5$", "$32$"),
    ("Nombre de surjections d'un ensemble à 3 éléments sur un ensemble à 2 éléments :", "$6$", "$8$", "$2$", "$9$"),
    ("Nombre d'applications d'un ensemble à 3 éléments dans un ensemble à 4 éléments :", "$64$", "$81$", "$12$", "$24$"),
])
fixed("st1", "Série statistique à une variable : moyenne x̄, variance (1/n)Σ(xᵢ - x̄)² = (1/n)Σxᵢ² - x̄², écart type, médiane, quartiles, écart interquartile ; la moyenne minimise Σ(xᵢ - a)², la médiane minimise Σ|xᵢ - a|.", [
    ("La variance d'une série vaut aussi :", "la moyenne des carrés moins le carré de la moyenne", "le carré de la moyenne", "la moyenne des écarts", "l'étendue au carré"),
    ("Série : 2, 4, 6. Sa variance est :", "$\\dfrac{8}{3}$", "$4$", "$2$", "$\\dfrac{4}{3}$"),
    ("La valeur $a$ qui minimise $\\sum (x_i - a)^2$ est :", "la moyenne", "la médiane", "le mode", "le maximum"),
    ("La valeur $a$ qui minimise $\\sum |x_i - a|$ est :", "une médiane", "la moyenne", "l'étendue", "le minimum"),
    ("Si on multiplie toutes les valeurs par 3, l'écart type est :", "multiplié par 3", "multiplié par 9", "inchangé", "augmenté de 3"),
    ("Un indicateur de dispersion robuste aux valeurs extrêmes est :", "l'écart interquartile", "l'écart type", "l'étendue", "la moyenne"),
    ("Série : 1, 2, 3, 4, 100. La médiane vaut :", "$3$", "$22$", "$50$", "$100$"),
    ("Série : 1, 2, 3, 4, 100. La moyenne vaut :", "$22$", "$3$", "$50{,}5$", "$100$"),
])
fixed("st2", "Série statistique à deux variables : covariance cov(x, y) = (1/n)Σ(xᵢ - x̄)(yᵢ - ȳ), coefficient de corrélation r = cov/(σₓσᵧ) ∈ [-1 ; 1] ; droite des moindres carrés y = ax + b avec a = cov/Var(x), passant par (x̄ ; ȳ).", [
    ("La droite de régression de $y$ en $x$ passe par :", "le point moyen $(\\bar{x}\\,;\\,\\bar{y})$", "l'origine", "le premier point", "le point de plus grande abscisse"),
    ("Son coefficient directeur vaut :", "$\\dfrac{\\mathrm{cov}(x, y)}{\\mathrm{Var}(x)}$", "$\\dfrac{\\mathrm{Var}(x)}{\\mathrm{cov}(x, y)}$", "$r$", "$\\bar{y} / \\bar{x}$"),
    ("Le coefficient de corrélation linéaire $r$ appartient à :", "$[-1\\,;\\,1]$", "$[0\\,;\\,1]$", "$\\mathbb{R}$", "$[0\\,;\\,+\\infty[$"),
    ("$|r|$ proche de 1 signifie :", "une forte corrélation linéaire", "aucune relation", "une relation causale", "des données fausses"),
    ("$r = 0$ signifie :", "pas de corrélation linéaire (mais il peut y avoir une autre relation)", "aucune relation possible", "une parfaite corrélation", "des variables égales"),
    ("Une forte corrélation entre deux variables prouve-t-elle une causalité ?", "non", "oui", "oui si $r > 0{,}9$", "oui si $r = 1$"),
    ("Si $\\mathrm{cov}(x, y) < 0$, le nuage de points est plutôt :", "décroissant", "croissant", "horizontal", "vertical"),
    ("La méthode des moindres carrés minimise :", "la somme des carrés des écarts verticaux", "la somme des écarts horizontaux", "la distance à l'origine", "le coefficient de corrélation"),
])
fixed("pro", "Espace probabilisé fini ou dénombrable ; probabilités conditionnelles et formule des probabilités totales ; indépendance ; espérance linéaire, V(X) = E(X²) - E(X)² ; Bienaymé-Tchebychev et loi faible des grands nombres.", [
    ("$P(A \\cap B) = P(A)P(B)$ définit :", "l'indépendance de A et B", "l'incompatibilité", "l'égalité de A et B", "la partition"),
    ("Deux événements incompatibles de probabilités non nulles sont :", "dépendants", "indépendants", "égaux", "complémentaires toujours"),
    ("La formule des probabilités totales utilise :", "un système complet d'événements", "deux événements indépendants", "une loi binomiale", "une variable continue"),
    ("$E(aX + b)$ =", "$aE(X) + b$", "$a^2E(X)$", "$aE(X)$", "$E(X) + b^2$"),
    ("$V(aX + b)$ =", "$a^2V(X)$", "$aV(X) + b$", "$a^2V(X) + b$", "$V(X)$"),
    ("Si $X$ et $Y$ sont indépendantes, $V(X + Y)$ =", "$V(X) + V(Y)$", "$V(X)V(Y)$", "$V(X) - V(Y)$", "$2V(X)$"),
    ("La loi faible des grands nombres affirme que la moyenne empirique :", "converge en probabilité vers l'espérance", "est toujours égale à l'espérance", "diverge", "suit une loi uniforme"),
    ("L'espérance de la loi géométrique de paramètre $p$ est :", "$\\dfrac{1}{p}$", "$p$", "$\\dfrac{1 - p}{p}$", "$np$"),
])
