# ---------- Terminale : programme de spécialité mathématiques de terminale générale (BO spécial n°8 du 25 juillet 2019)
def Z(x):
    if isinstance(x, Fr): return FR(x)
    if isinstance(x, float): return F(x)
    return M(str(x))
def sg(b): return f"+ {b}" if b >= 0 else f"- {-b}"
def co(a): return {1: "", -1: "-"}.get(a, str(a))
def ZS(q): return FR(Fr(q))[1:-1]
def lin(a, b, v="x"):
    if a == 0: return str(b)
    s = f"{co(a)}{v}"
    return s + (f" {sg(b)}" if b else "")
INF, MINF = "+\\infty", "-\\infty"
def k1(r):
    k = r.randint(0, 3); a, b = r.randint(1, 9), r.randint(1, 9)
    if k == 0:
        q = r.choice([Fr(1, 2), Fr(2, 3), Fr(3, 4), Fr(1, 5), Fr(-1, 2), 2, 3, Fr(3, 2), Fr(5, 4)])
        lim = "0" if abs(q) < 1 else INF
        return (f"$\\lim\\limits_{{n \\to +\\infty}} {a} \\times \\left({ZS(q)}\\right)^n = $", M(lim), [M(INF if lim == "0" else "0"), M(str(a)), "n'existe pas"])
    if k == 1: return (f"$\\lim\\limits_{{n \\to +\\infty}} \\dfrac{{{a}n {sg(b)}}}{{{b}n + {a}}} = $", M(ZS(Fr(a, b))), [M(ZS(Fr(b, a))) if a != b else M("0"), M("0") if a != b else M(INF), M(INF)])
    if k == 2: return (f"$\\lim\\limits_{{n \\to +\\infty}} \\left({a} {sg(-b)}\\dfrac{{1}}{{n}}\\right) = $".replace("+ -", "- "), M(str(a)), [M(str(a - b)), M("0"), M(INF)])
    return (f"$\\lim\\limits_{{n \\to +\\infty}} (n^2 - {a*10}n) = $", M(INF), [M(MINF), M("0"), "forme indéterminée, pas de limite"])
def k2(r):
    k = r.randint(0, 4); a, b = r.randint(1, 9), r.randint(1, 9)
    if k == 0: return (f"$\\lim\\limits_{{x \\to +\\infty}} \\dfrac{{{a}x^2 + {b}}}{{{b}x^2 - {a}x}} = $", M(ZS(Fr(a, b))), [M(ZS(Fr(b, a))) if a != b else M("0"), M(INF), M("0")])
    if k == 1: return (f"$\\lim\\limits_{{x \\to +\\infty}} \\dfrac{{e^x}}{{x^{{{a}}}}} = $", M(INF), [M("0"), M("1"), M(str(a))])
    if k == 2: return (f"$\\lim\\limits_{{x \\to -\\infty}} x^{{{a}}}e^{{x}} = $", M("0"), [M(INF if a % 2 == 0 else MINF), M("1"), "n'existe pas"])
    if k == 3: return (f"$\\lim\\limits_{{x \\to 0^+}} \\dfrac{{{a}}}{{x}} = $", M(INF), [M(MINF), M("0"), M(str(a))])
    return (f"$\\lim\\limits_{{x \\to +\\infty}} \\dfrac{{\\ln x}}{{x^{{{a}}}}} = $", M("0"), [M(INF), M("1"), M(str(a))])
def k3(r):
    a, b, n = r.randint(2, 20), r.randint(2, 20), r.randint(2, 6); k = r.randint(0, 3)
    if k == 0: return (f"$\\ln({a}) + \\ln({b}) = $", M(f"\\ln({a*b})"), [M(f"\\ln({a+b})"), M(f"\\ln({a})\\ln({b})"), M(f"\\ln\\left(\\dfrac{{{a}}}{{{b}}}\\right)")])
    if k == 1: return (f"$\\ln({a**n if a**n < 10**6 else a}) = $" if a**n < 10**6 else "", M(f"{n}\\ln({a})"), [M(f"\\ln({a*n})"), M(f"{a}\\ln({n})"), M(f"\\ln({a})^{{{n}}}")]) if a**n < 10**6 else (_ for _ in ()).throw(ValueError)
    if k == 2: return (f"$\\ln\\left(\\dfrac{{1}}{{{a}}}\\right) = $", M(f"-\\ln({a})"), [M(f"\\dfrac{{1}}{{\\ln({a})}}"), M(f"\\ln({a})"), M(f"\\ln(-{a})")])
    return (f"$e^{{\\ln({a})}} + \\ln(e^{{{b}}}) = $", M(str(a + b)), [M(str(a * b)), M(f"e^{{{a}}} + {b}"), M(str(a - b)) if a != b else M("1")])
def k4(r):
    a, b = r.randint(1, 9), r.randint(-9, 9); c = r.randint(-9, 9); k = r.randint(0, 3)
    if k == 0: return (f"Les solutions de $\\ln({lin(a, b)}) = {c}$ sont :", M(f"\\dfrac{{e^{{{c}}} {sg(-b)}}}{{{a}}}".replace(" + 0", "").replace(" - 0", "") if a != 1 else f"e^{{{c}}} {sg(-b)}".replace(" + 0", "").replace(" - 0", "")), [M(f"\\dfrac{{{c} {sg(-b)}}}{{{a}}}" if a != 1 else f"{c - b}"), M(f"e^{{{c}}}"), M(f"\\dfrac{{e^{{{c}}} {sg(b)}}}{{{a}}}" if a != 1 else f"e^{{{c}}} {sg(b)}") if b else M(f"e^{{{-c}}}")])
    if k == 1:
        m = r.randint(2, 30); return (f"Les solutions de $e^{{{lin(a, b)}}} = {m}$ sont :", M(f"\\dfrac{{\\ln({m}) {sg(-b)}}}{{{a}}}".replace(" + 0", "").replace(" - 0", "") if a != 1 else f"\\ln({m}) {sg(-b)}".replace(" + 0", "").replace(" - 0", "")), [M(f"\\dfrac{{{m} {sg(-b)}}}{{{a}}}" if a != 1 else f"{m - b}"), M(f"\\ln({m})"), M(f"e^{{{m}}}")])
    if k == 2: return (f"L'ensemble des solutions de $\\ln(x) < {c}$ est :", M(f"]0\\,;\\,e^{{{c}}}["), [M(f"]-\\infty\\,;\\,e^{{{c}}}["), M(f"]e^{{{c}}}\\,;\\,+\\infty["), M(f"]0\\,;\\,{c}[") if c > 0 else M(f"]0\\,;\\,e^{{{-c}}}[") if c else M("]0\\,;\\,e[")])
    m = r.randint(2, 30)
    return (f"L'ensemble des solutions de $e^{{x}} > {m}$ est :", M(f"]\\ln({m})\\,;\\,+\\infty["), [M(f"]-\\infty\\,;\\,\\ln({m})["), M(f"]e^{{{m}}}\\,;\\,+\\infty["), M(f"]{m}\\,;\\,+\\infty[")])
def k5(r):
    a, b, n = r.choice([x for x in range(-6, 7) if x]), r.randint(-9, 9), r.randint(2, 6); k = r.randint(0, 3)
    u = lin(a, b)
    if k == 0: return (f"Dérivée de $f(x) = ({u})^{{{n}}}$ ?", M(f"{n*a}({u})^{{{n-1}}}".replace("^{1}", "")), [M(f"{n}({u})^{{{n-1}}}".replace("^{1}", "")), M(f"{n*a}({u})^{{{n}}}"), M(f"{a}({u})^{{{n-1}}}".replace("^{1}", ""))])
    if k == 1: return (f"Dérivée de $f(x) = \\sqrt{{{u}}}$ ?", M(f"\\dfrac{{{a}}}{{2\\sqrt{{{u}}}}}"), [M(f"\\dfrac{{1}}{{2\\sqrt{{{u}}}}}"), M(f"\\dfrac{{{a}}}{{\\sqrt{{{u}}}}}"), M(f"{a}\\sqrt{{{u}}}")])
    if k == 2: return (f"Dérivée de $f(x) = \\cos({u})$ ?", M(f"{co(-a)}\\sin({u})"), [M(f"{co(a)}\\sin({u})"), M(f"-\\sin({u})"), M(f"{co(a)}\\cos({u})")])
    return (f"Dérivée de $f(x) = e^{{x^2 {sg(b)}}}$ ?" if b else f"Dérivée de $f(x) = e^{{x^2}}$ ?", M(f"2xe^{{x^2 {sg(b)}}}" if b else "2xe^{x^2}"), [M(f"e^{{x^2 {sg(b)}}}" if b else "e^{x^2}"), M(f"x^2e^{{x^2 {sg(b)}}}" if b else "x^2e^{x^2}"), M(f"2e^{{x^2 {sg(b)}}}" if b else "2e^{x^2}")])
def k6(r):
    a, b = r.choice([x for x in range(-6, 7) if x]), r.randint(-9, 9); c = r.randint(1, 9); k = r.randint(0, 2)
    u = lin(a, b)
    if k == 0: return (f"Dérivée de $f(x) = \\ln({u})$ (là où elle est définie) ?", M(f"\\dfrac{{{a}}}{{{u}}}"), [M(f"\\dfrac{{1}}{{{u}}}"), M(f"{co(a)}\\ln({u})"), M(f"\\dfrac{{{u}}}{{{a}}}")])
    if k == 1: return (f"Dérivée de $f(x) = x\\ln(x)$ ?", M("\\ln(x) + 1"), [M("\\dfrac{1}{x}"), M("\\ln(x)"), M("x + \\ln x")]) if c == 1 else (f"Dérivée de $f(x) = {c}\\ln(x) {sg(b)}x$ ?", M(f"\\dfrac{{{c}}}{{x}} {sg(b)}"), [M(f"\\dfrac{{1}}{{{c}x}} {sg(b)}"), M(f"{c}x {sg(b)}"), M(f"\\dfrac{{{c}}}{{x}}")])
    return (f"Dérivée de $f(x) = \\ln(x^2 + {c})$ ?", M(f"\\dfrac{{2x}}{{x^2 + {c}}}"), [M(f"\\dfrac{{1}}{{x^2 + {c}}}"), M(f"\\dfrac{{2}}{{x^2 + {c}}}"), M(f"2x\\ln(x^2 + {c})")])
def k7(r):
    a, n, b = r.randint(1, 20), r.randint(1, 7), r.choice([x for x in range(-9, 10) if x]); k = r.randint(0, 4)
    if k == 4:
        c = r.randint(1, 9); return (f"Une primitive de $f(x) = {c}e^{{x}} {sg(b)}$ est :", M(f"{c}e^{{x}} {sg(b)}x"), [M(f"{c}e^{{x}}"), M(f"{c}xe^{{x}} {sg(b)}x"), M(f"{c}e^{{x}} {sg(b)}")])
    if k == 0: return (f"Une primitive de $f(x) = {a}x^{{{n}}}$ est :", M(f"{ZS(Fr(a, n+1))}x^{{{n+1}}}".replace("{1}x", "x") if Fr(a, n + 1) != 1 else f"x^{{{n+1}}}"), [M(f"{a*n}x^{{{n-1}}}".replace("^{0}", "").replace("^{1}", "")), M(f"{a}x^{{{n+1}}}"), M(f"{ZS(Fr(a, n))}x^{{{n+1}}}")])
    if k == 1: return (f"Une primitive de $f(x) = e^{{{co(b)}x}}$ est :", M(f"{ZS(Fr(1, b))}e^{{{co(b)}x}}".replace("{1}e", "e") if b != 1 else "e^{x}"), [M(f"{b}e^{{{co(b)}x}}") if b != 1 else M("xe^{x}"), M(f"e^{{{co(b)}x}}") if b != 1 else M("e^{x+1}"), M(f"{ZS(Fr(1, b))}e^{{{co(b)}x + 1}}")])
    if k == 2: return (f"Une primitive de $f(x) = \\dfrac{{{a}}}{{x}}$ sur $]0\\,;\\,+\\infty[$ est :", M(f"{co(a)}\\ln(x)"), [M(f"-\\dfrac{{{a}}}{{x^2}}"), M(f"\\dfrac{{{a}}}{{x^2}}"), M(f"{a}x")])
    return (f"Une primitive de $f(x) = \\cos({co(b)}x)$ est :", M(f"{ZS(Fr(1, b))}\\sin({co(b)}x)".replace("{1}\\sin", "\\sin") if b != 1 else "\\sin(x)"), [M(f"{co(b)}\\sin({co(b)}x)") if b != 1 else M("-\\sin(x)"), M(f"{ZS(-Fr(1, b))}\\sin({co(b)}x)") if b != -1 else M("-\\cos(-x)"), M(f"\\sin({co(b)}x)") if b != 1 else M("\\cos(x)")])
def k8(r):
    a, b, n = r.randint(-3, 3), r.randint(1, 5), r.randint(1, 3); c = r.randint(1, 9); k = r.randint(0, 2)
    if a >= b: raise ValueError
    if k == 0:
        v = Fr(b**(n + 1) - a**(n + 1), n + 1) * c
        return (f"$\\displaystyle\\int_{{{a}}}^{{{b}}} {c}x^{{{n}}}\\,dx = $".replace("x^{1}", "x"), Z(v), [Z(t) for t in {c * (b**n - a**n), Fr(c * (b**(n + 1) - a**(n + 1)), n), c * (b - a)} - {v}])
    if k == 1: return (f"$\\displaystyle\\int_{{0}}^{{{b}}} e^{{x}}\\,dx = $", M(f"e^{{{b}}} - 1"), [M(f"e^{{{b}}}"), M(f"e^{{{b}}} + 1"), M(f"{b}e^{{{b}}}")])
    return (f"$\\displaystyle\\int_{{1}}^{{e^{{{b}}}}} \\dfrac{{{c}}}{{x}}\\,dx = $", M(str(b * c)), [M(str(c)), M(f"{c}e^{{{b}}}"), M(str(b))])
def k9(r):
    a, b = r.choice([x for x in range(-5, 6) if x]), r.randint(-9, 9); C = r.randint(-5, 5); k = r.randint(0, 2)
    if k == 0: return (f"Les solutions de $y' = {co(a)}y$ sont les fonctions :", M(f"x \\mapsto Ce^{{{co(a)}x}}"), [M(f"x \\mapsto Ce^{{{co(-a)}x}}"), M(f"x \\mapsto {a}x + C"), M(f"x \\mapsto e^{{{co(a)}x}} + C")])
    if k == 1:
        if b == 0: raise ValueError
        return (f"La solution constante de $y' = {co(a)}y {sg(b)}$ est :", M(f"y = {ZS(Fr(-b, a))}"), [M(f"y = {ZS(Fr(b, a))}"), M(f"y = {b}"), M(f"y = {ZS(Fr(a, -b))}") if Fr(a, -b) != Fr(-b, a) else M(f"y = {ZS(Fr(-b, a) + 1)}")])
    return (f"La solution de $y' = {co(a)}y$ telle que $y(0) = {C}$ est :", M(f"y = {C}e^{{{co(a)}x}}" if C not in (0, 1, -1) else (f"y = {co(C)}e^{{{co(a)}x}}" if C else "y = 0")), [M(f"y = e^{{{co(a)}x}} {sg(C)}") if C else M(f"y = e^{{{co(a)}x}}"), M(f"y = {C or 1}e^{{{co(-a)}x}}"), M(f"y = {a}e^{{{C}x}}") if C else M(f"y = {a}x")])
def k10(r):
    a, b, c = r.choice([x for x in range(-4, 5) if x]), r.randint(-6, 6), r.randint(-9, 9); k = r.randint(0, 1)
    if k == 0:
        return (f"$f(x) = {co(a)}x^3 {sg(b)}x^2 {sg(c)}x$. Sur quel intervalle $f$ est-elle convexe ?", M(f"[{ZS(Fr(-b, 3*a))}\\,;\\,+\\infty[" if a > 0 else f"]-\\infty\\,;\\,{ZS(Fr(-b, 3*a))}]"), [M(f"]-\\infty\\,;\\,{ZS(Fr(-b, 3*a))}]" if a > 0 else f"[{ZS(Fr(-b, 3*a))}\\,;\\,+\\infty["), M("\\mathbb{R}"), M(f"[{ZS(Fr(b, 3*a))}\\,;\\,+\\infty[") if b else M("[1\\,;\\,+\\infty[")])
    return (f"$f''(x) = {co(a)}x {sg(c)}$. Le point d'inflexion de la courbe a pour abscisse :", M(ZS(Fr(-c, a))), [M(ZS(Fr(c, a))) if c else M("1"), M(str(c)) if Fr(c) != Fr(-c, a) else M(str(a)), "il n'y en a pas"])
def k11(r):
    a, b = r.choice([x for x in range(-6, 7) if x]), r.randint(1, 9); k = r.randint(0, 2)
    if k == 0: return (f"Dérivée de $f(x) = \\sin({co(a)}x)$ ?", M(f"{co(a)}\\cos({co(a)}x)"), [M(f"\\cos({co(a)}x)"), M(f"{co(-a)}\\cos({co(a)}x)"), M(f"{co(a)}\\sin({co(a)}x)")])
    if k == 1: return (f"Dérivée de $f(x) = {b}\\cos(x) {sg(a)}\\sin(x)$ ?", M(f"-{b}\\sin(x) {sg(a)}\\cos(x)".replace("-1\\sin", "-\\sin").replace(" 1\\cos", " \\cos")), [M(f"{b}\\sin(x) {sg(a)}\\cos(x)".replace("1\\sin", "\\sin").replace(" 1\\cos", " \\cos")), M(f"-{b}\\sin(x) {sg(-a)}\\cos(x)".replace("-1\\sin", "-\\sin").replace(" 1\\cos", " \\cos")), M(f"{b}\\cos(x) {sg(-a)}\\sin(x)".replace("1\\cos", "\\cos").replace(" 1\\sin", " \\sin"))])
    return (f"La fonction $x \\mapsto \\cos({b}x)$ est périodique de période :", M(f"\\dfrac{{2\\pi}}{{{b}}}" if b > 1 else "2\\pi"), [M(f"{2*b}\\pi"), M(f"\\dfrac{{\\pi}}{{{b}}}") if b > 1 else M("\\pi"), M(f"{b}\\pi") if b > 2 else M("4\\pi")])
def k12(r):
    a = r.choice([Fr(1, 2), Fr(1, 3), Fr(2, 3), Fr(3, 4), Fr(1, 4), Fr(4, 5)]); b = r.randint(1, 12)
    l = Fr(b, 1 - a)
    k = r.randint(0, 1)
    if k == 0: return (f"$(u_n)$ converge et $u_{{n+1}} = {ZS(a)}u_n + {b}$. Sa limite $\\ell$ vérifie $\\ell = {ZS(a)}\\ell + {b}$, donc $\\ell = $", Z(l), [Z(t) for t in {Fr(b, 1 + a), b * a, b} - {l}])
    return (f"$u_n = {b} \\times \\left({ZS(a)}\\right)^n + {r.randint(1,9)}$. La suite $(u_n)$ :", "converge", ["diverge vers $+\\infty$", "diverge vers $-\\infty$", "n'a pas de limite"])
def k13(r):
    a, b = r.randint(-9, 0), r.randint(1, 9); fa, fb = r.randint(-20, -1), r.randint(1, 20); k = r.randint(0, 1)
    if k == 0: return (f"$f$ est continue et strictement croissante sur $[{a}\\,;\\,{b}]$, avec $f({a}) = {fa}$ et $f({b}) = {fb}$. L'équation $f(x) = 0$ a sur cet intervalle :", "exactement une solution", ["aucune solution", "deux solutions", "une infinité de solutions"])
    c = r.randint(fb + 1, fb + 20)
    return (f"$f$ est continue et strictement croissante sur $[{a}\\,;\\,{b}]$, $f({a}) = {fa}$, $f({b}) = {fb}$. L'équation $f(x) = {c}$ a sur cet intervalle :", "aucune solution", ["exactement une solution", "deux solutions", "une infinité de solutions"])
def k14(r):
    a, b, c = r.randint(-3, 2), r.randint(3, 8), r.randint(1, 9); k = r.randint(0, 1)
    if k == 0: return (f"Si $\\displaystyle\\int_{{{a}}}^{{{b}}} f(x)\\,dx = {c*(b-a)}$, la valeur moyenne de $f$ sur $[{a}\\,;\\,{b}]$ vaut :", M(str(c)), [M(str(c * (b - a))), M(str(c * (b - a) * 2)), M(ZS(Fr(c, b - a))) if Fr(c, b - a) != c else M(str(c + 1))])
    d = r.randint(1, 9)
    return (f"$\\displaystyle\\int_{{{a}}}^{{{b}}} f = {c}$ et $\\displaystyle\\int_{{{a}}}^{{{b}}} g = {d}$. $\\displaystyle\\int_{{{a}}}^{{{b}}} (2f - g) = $", M(str(2 * c - d)), [M(str(t)) for t in {2 * c + d, c - d, 2 * (c - d)} - {2 * c - d}])
def m1(r):
    n, p = r.randint(3, 12), r.randint(2, 5); k = r.randint(0, 8)
    if p > n: raise ValueError
    if k == 5:
        m = r.randint(4, 30); return (f"Course de va'a à {r.choice(LIEUX)} : {m} équipages. Nombre de podiums possibles (or, argent, bronze) ?", M(f(m * (m - 1) * (m - 2))), [M(f(math.comb(m, 3))), M(f(m**3)), M(f(3 * m))])
    if k == 6:
        m = r.randint(4, 40); return (f"{m} personnes se serrent toutes la main une fois. Nombre de poignées de main ?", M(f(math.comb(m, 2))), [M(f(m * (m - 1))), M(f(m * m)), M(f(2 * m))])
    if k == 7:
        w = r.choice(["MATHS", "LAGON", "NICKEL", "CAGOU", "KANAK", "PIROGUE", "RECIF", "NIAOULI"]); from collections import Counter as _C
        v = math.factorial(len(w))
        for c in _C(w).values(): v //= math.factorial(c)
        return (f"Nombre d'anagrammes (mots possibles, même sans sens) du mot {w} ?", M(f(v)), [M(f(math.factorial(len(w)))) if math.factorial(len(w)) != v else M(f(v * 2)), M(f(len(w)**len(w))), M(f(len(w) * (len(w) - 1)))])
    if k == 8:
        m, l = r.randint(5, 20), r.randint(2, 4); return (f"Un code est formé de {l} lettres (26 possibles) suivies de 2 chiffres. Nombre de codes ?", M(f(26**l * 100)), [M(f(26 * l * 100)), M(f(26**l + 100)), M(f(math.perm(26, l) * 90))])
    if k == 0: return (f"Nombre de {p}-uplets d'un ensemble à {n} éléments ?", M(f(n**p)), [M(f(math.perm(n, p))), M(f(math.comb(n, p))), M(f(n * p))])
    if k == 1: return (f"Nombre de façons de ranger {n} élèves sur {n} chaises ?" if n <= 10 else "", M(f(math.factorial(n))), [M(f(n**n)) if n**n < 10**12 else M(f(n * n)), M(f(n * (n - 1))), M(f(math.factorial(n - 1)))]) if n <= 10 else (_ for _ in ()).throw(ValueError)
    if k == 2: return (f"Nombre de façons de choisir un délégué et un suppléant parmi {n*3} élèves ?", M(f(n * 3 * (n * 3 - 1))), [M(f(math.comb(n * 3, 2))), M(f((n * 3)**2)), M(f(n * 3 * 2))])
    if k == 3: return (f"Nombre de façons de choisir {p} élèves parmi {n+5} pour une équipe ?", M(f(math.comb(n + 5, p))), [M(f(math.perm(n + 5, p))), M(f((n + 5)**p)), M(f(math.comb(n + 5, p - 1)))])
    return (f"Nombre de codes à {p} chiffres (de 0 à 9, répétitions permises) ?", M(f(10**p)), [M(f(math.perm(10, p))), M(f(math.comb(10, p))), M(f(9**p))])
def m2(r):
    n, p = r.randint(4, 15), r.randint(1, 4); k = r.randint(0, 2)
    if k == 0: return (f"$\\dbinom{{{n}}}{{{p}}} = $", M(f(math.comb(n, p))), [M(f(math.perm(n, p))), M(f(math.comb(n, p + 1))), M(f(n * p))])
    if k == 1: return (f"$\\dbinom{{{n}}}{{{p}}} + \\dbinom{{{n}}}{{{p+1}}} = $", M(f"\\dbinom{{{n+1}}}{{{p+1}}}"), [M(f"\\dbinom{{{n}}}{{{2*p+1}}}"), M(f"\\dbinom{{{2*n}}}{{{p+1}}}"), M(f"\\dbinom{{{n+1}}}{{{p}}}")])
    return (f"$\\dbinom{{{n}}}{{{n-p}}} = $", M(f"\\dbinom{{{n}}}{{{p}}}"), [M(f"\\dbinom{{{n-p}}}{{{p}}}"), M(f"\\dbinom{{{n}}}{{{p+1}}}"), M(f"{n-p}")])
def m3(r):
    a, b, c = [r.randint(-6, 6) for _ in range(3)]; d, e, g = [r.randint(-6, 6) for _ in range(3)]; k = r.randint(0, 2)
    if k == 0: return (f"$A({a}\\,;\\,{b}\\,;\\,{c})$, $B({d}\\,;\\,{e}\\,;\\,{g})$. $\\overrightarrow{{AB}}$ a pour coordonnées :", M(f"({d-a}\\,;\\,{e-b}\\,;\\,{g-c})"), [M(f"({a-d}\\,;\\,{b-e}\\,;\\,{c-g})"), M(f"({a+d}\\,;\\,{b+e}\\,;\\,{c+g})"), M(f"({d-a}\\,;\\,{g-c}\\,;\\,{e-b})") if e != g else M(f"({d-a+1}\\,;\\,{e-b}\\,;\\,{g-c})")])
    if k == 1:
        m = r.choice([2, -2, 3, -1]); col = r.random() < .5
        v = (m * a, m * b, m * c + (0 if col else r.choice([1, -1])))
        if (a, b, c) == (0, 0, 0): raise ValueError
        return (f"$\\vec u({a}\\,;\\,{b}\\,;\\,{c})$ et $\\vec v({v[0]}\\,;\\,{v[1]}\\,;\\,{v[2]})$ sont-ils colinéaires ?", "oui" if col else "non", ["non" if col else "oui", "seulement si leurs normes sont égales", "on ne peut pas savoir"])
    return (f"Milieu de $[AB]$, $A({a}\\,;\\,{b}\\,;\\,{c})$, $B({d}\\,;\\,{e}\\,;\\,{g})$ ?", M(f"({ZS(Fr(a+d,2))}\\,;\\,{ZS(Fr(b+e,2))}\\,;\\,{ZS(Fr(c+g,2))})"), [M(f"({a+d}\\,;\\,{b+e}\\,;\\,{c+g})"), M(f"({ZS(Fr(d-a,2))}\\,;\\,{ZS(Fr(e-b,2))}\\,;\\,{ZS(Fr(g-c,2))})"), M(f"({ZS(Fr(a+d,2))}\\,;\\,{ZS(Fr(c+g,2))}\\,;\\,{ZS(Fr(b+e,2))})") if b + e != c + g else M(f"({ZS(Fr(a+d,2)+1)}\\,;\\,{ZS(Fr(b+e,2))}\\,;\\,{ZS(Fr(c+g,2))})")])
def m4(r):
    a, b, c, d, e, g = [r.randint(-6, 6) for _ in range(6)]; k = r.randint(0, 1)
    ps = a * d + b * e + c * g
    if k == 0: return (f"$\\vec u({a}\\,;\\,{b}\\,;\\,{c}) \\cdot \\vec v({d}\\,;\\,{e}\\,;\\,{g}) = $", M(str(ps)), [M(str(t)) for t in {a * d + b * e, a * d - b * e + c * g, (a + b + c) * (d + e + g)} - {ps}])
    return (f"$\\vec u({a}\\,;\\,{b}\\,;\\,{c})$ et $\\vec v({d}\\,;\\,{e}\\,;\\,{g})$ sont-ils orthogonaux ?", "oui" if ps == 0 else f"non, $\\vec u \\cdot \\vec v = {ps}$", [f"non, $\\vec u \\cdot \\vec v = {ps+1}$" if ps == 0 else "oui", "seulement s'ils sont colinéaires", "on ne peut pas savoir"])
def m5(r):
    a, b, c = [r.randint(-6, 6) for _ in range(3)]; u = [r.randint(-5, 5) for _ in range(3)]; t = r.randint(-3, 3)
    if u == [0, 0, 0]: raise ValueError
    k = r.randint(0, 1)
    def rp(p, v): return "\\begin{cases} x = " + lin(v[0], p[0], "t") + " \\\\ y = " + lin(v[1], p[1], "t") + " \\\\ z = " + lin(v[2], p[2], "t") + "\\end{cases}"
    if k == 0: return (f"Représentation paramétrique de la droite passant par $A({a}\\,;\\,{b}\\,;\\,{c})$ de vecteur directeur $\\vec u({u[0]}\\,;\\,{u[1]}\\,;\\,{u[2]})$ ($t \\in \\mathbb{{R}}$) :", M(rp((a, b, c), u)), [M(rp(u, (a, b, c))), M(rp((-a, -b, -c), u)) if (a, b, c) != (0, 0, 0) else M(rp((1, 1, 1), u)), M(rp((a, b, c), (-u[0], u[1], -u[2] + 1)))])
    P = (a + t * u[0], b + t * u[1], c + t * u[2])
    return (f"Pour $t = {t}$, la droite $x = {lin(u[0], a, 't')}$, $y = {lin(u[1], b, 't')}$, $z = {lin(u[2], c, 't')}$ passe par :", M(f"({P[0]}\\,;\\,{P[1]}\\,;\\,{P[2]})"), [M(f"({a}\\,;\\,{b}\\,;\\,{c})") if t else M(f"({a+u[0]}\\,;\\,{b+u[1]}\\,;\\,{c+u[2]})"), M(f"({P[0]+1}\\,;\\,{P[1]}\\,;\\,{P[2]})"), M(f"({u[0]}\\,;\\,{u[1]}\\,;\\,{u[2]})") if tuple(u) != P else M(f"({P[0]}\\,;\\,{P[1]-1}\\,;\\,{P[2]})")])
def m6(r):
    a, b, c = [r.choice([x for x in range(-6, 7) if x]) for _ in range(3)]; x0, y0, z0 = [r.randint(-5, 5) for _ in range(3)]
    d = -(a * x0 + b * y0 + c * z0); k = r.randint(0, 1)
    def pl(a, b, c, d): return f"{co(a)}x {sg(b)}y {sg(c)}z {sg(d)} = 0".replace(" 1y", " y").replace(" 1z", " z").replace("+ 0 = 0", "= 0").replace("- 0 = 0", "= 0")
    if k == 0: return (f"Plan passant par $A({x0}\\,;\\,{y0}\\,;\\,{z0})$ de vecteur normal $\\vec n({a}\\,;\\,{b}\\,;\\,{c})$ :", M(pl(a, b, c, d)), [M(pl(a, b, c, -d)) if d else M(pl(a, b, c, 1)), M(pl(x0 or 1, y0, z0, d)), M(pl(-b, a, c, d)) if (-b, a) != (a, b) else M(pl(a, b, -c, d))])
    return (f"Un vecteur normal au plan ${pl(a, b, c, d)}$ est :", M(f"\\vec n({a}\\,;\\,{b}\\,;\\,{c})"), [M(f"\\vec n({b}\\,;\\,{c}\\,;\\,{d})"), M(f"\\vec n({-a}\\,;\\,{b}\\,;\\,{c})"), M(f"\\vec n({a}\\,;\\,{b}\\,;\\,{d})") if d != c else M(f"\\vec n({c}\\,;\\,{b}\\,;\\,{a})")])
def m7(r):
    a, b, c = [r.randint(-6, 6) for _ in range(3)]; n2 = a * a + b * b + c * c; s = int(n2**.5)
    if n2 == 0: raise ValueError
    return (f"Norme de $\\vec u({a}\\,;\\,{b}\\,;\\,{c})$ ?", M(str(s)) if s * s == n2 else M(f"\\sqrt{{{n2}}}"), [M(str(abs(a) + abs(b) + abs(c))), M(str(n2)), M(f"\\sqrt{{{abs(a)+abs(b)+abs(c)}}}") if abs(a) + abs(b) + abs(c) != n2 else M(f"\\sqrt{{{n2+1}}}")])
def p1(r):
    n, k = r.randint(3, 10), r.randint(0, 3); p = r.choice([Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(1, 5), Fr(2, 5), Fr(1, 6)])
    if k > n: raise ValueError
    q = 1 - p
    def pw(x, e): return "" if e == 0 else (f"\\left({ZS(x)}\\right)" + (f"^{{{e}}}" if e > 1 else ""))
    ans = (f"\\dbinom{{{n}}}{{{k}}}" if 0 < k < n else "") + pw(p, k) + pw(q, n - k)
    return (f"$X \\sim \\mathcal{{B}}({n}\\,;\\,{ZS(p)})$. $P(X = {k}) = $", M(ans), [M(pw(p, k) + pw(q, n - k)) if 0 < k < n else M(f"\\dbinom{{{n}}}{{1}}" + pw(p, 1) + pw(q, n - 1)), M((f"\\dbinom{{{n}}}{{{k}}}" if 0 < k < n else "") + pw(p, n - k) + pw(q, k)) if p != q and n != 2 * k else M(f"\\dbinom{{{n}}}{{{k+1}}}" + pw(p, k + 1) + pw(q, n - k - 1)), M(f"\\dbinom{{{n}}}{{{k}}}" + pw(p, k)) if k else M(pw(q, n - 1))])
def p2(r):
    n = r.choice([10, 20, 30, 40, 50, 60, 100, 200, 300, 500]); p = r.choice([Fr(1, 2), Fr(1, 4), Fr(1, 5), Fr(1, 10), Fr(3, 10), Fr(2, 5)]); k = r.randint(0, 1)
    E, V = n * p, n * p * (1 - p)
    if k == 0: return (f"$X \\sim \\mathcal{{B}}({n}\\,;\\,{f(float(p))})$. $E(X) = $", Z(E), [Z(t) for t in {V, n * (1 - p), p} - {E}])
    return (f"$X \\sim \\mathcal{{B}}({n}\\,;\\,{f(float(p))})$. $V(X) = $", Z(V), [Z(t) for t in {E, n * p * p, V + 1} - {V}])
def p3(r):
    E, V, a, b = r.randint(-5, 10), r.randint(1, 9), r.choice([x for x in range(-4, 5) if x]), r.randint(-9, 9); k = r.randint(0, 1)
    if k == 0: return (f"$E(X) = {E}$. $E({co(a)}X {sg(b)}) = $", M(str(a * E + b)), [M(str(t)) for t in {a * E, E + b, a * (E + b)} - {a * E + b}])
    return (f"$V(X) = {V}$. $V({co(a)}X {sg(b)}) = $", M(str(a * a * V)), [M(str(t)) for t in {a * V, a * a * V + b, a * V + b} - {a * a * V}])
def p4(r):
    e1, e2, v1, v2 = r.randint(-5, 9), r.randint(-5, 9), r.randint(1, 9), r.randint(1, 9); k = r.randint(0, 1)
    if k == 0: return (f"$E(X) = {e1}$, $E(Y) = {e2}$. $E(X + Y) = $", M(str(e1 + e2)), [M(str(t)) for t in {e1 * e2, e1 - e2, e1 + e2 + 1} - {e1 + e2}])
    return (f"$X$ et $Y$ indépendantes, $V(X) = {v1}$, $V(Y) = {v2}$. $V(X - Y) = $", M(str(v1 + v2)), [M(str(t)) for t in {v1 - v2, v1 * v2, abs(v1 - v2) + 1 if abs(v1 - v2) + 1 != v1 + v2 else v1 + v2 + 2} - {v1 + v2}])
def p5(r):
    V, d = r.randint(1, 20), r.randint(2, 10)
    return (f"Inégalité de Bienaymé-Tchebychev : si $V(X) = {V}$, alors $P(|X - E(X)| \\geq {d}) \\leq$", M(ZS(Fr(V, d * d))), [M(ZS(Fr(V, d))), M(ZS(Fr(d * d, V))) if Fr(d * d, V) != Fr(V, d * d) else M("1"), M(ZS(Fr(1, d * d)))])
def p6(r):
    n, V = r.choice([4, 9, 16, 25, 100, 400]), r.choice([2, 3, 5, 6, 7, 10, 11, 12, 13, 15, 17, 20, 30])
    k = r.randint(0, 1)
    if k == 0: return (f"$X_1, \\ldots, X_{{{n}}}$ indépendantes de même loi, de variance ${V}$. Variance de la moyenne $M_{{{n}}}$ ?", M(ZS(Fr(V, n))), [M(str(V)), M(ZS(Fr(V, int(n**.5)))), M(str(n * V))])
    return (f"Échantillon de taille ${n}$, variance ${V}$. Écart-type de la moyenne ?", M(f"\\dfrac{{\\sqrt{{{V}}}}}{{{int(n**.5)}}}"), [M(f"\\dfrac{{{V}}}{{{n}}}"), M(f"\\sqrt{{{V}}}"), M(f"\\dfrac{{\\sqrt{{{V}}}}}{{{n}}}")])
def p7(r):
    n, p = r.randint(2, 6), r.choice([Fr(1, 2), Fr(1, 3), Fr(1, 6), Fr(9, 10), Fr(4, 5)])
    k = r.randint(0, 1)
    if k == 0: return (f"On répète {n} fois, de façon indépendante, une épreuve de succès de probabilité ${ZS(p)}$. Probabilité de {n} succès ?", FR(p**n), [FR(p * n) if p * n <= 1 else FR(p / n), FR(p), FR(1 - (1 - p)**n)])
    return (f"On répète {n} fois, de façon indépendante, une épreuve de succès de probabilité ${ZS(p)}$. Probabilité d'au moins un succès ?", FR(1 - (1 - p)**n), [FR((1 - p)**n), FR(p**n), FR(1 - p**n)])
def pyt(r):
    a, b, n = r.randint(1, 5), r.randint(1, 9), r.randint(2, 6); k = r.randint(0, 1)
    if k == 0:
        u = b; i = 0
        while u < 100 * a: u = 2 * u + a; i += 1
        return (f"« u = {b} ; n = 0 ; while u < {100*a}: u = 2*u + {a} ; n = n + 1 ». Valeur finale de n ?", M(str(i)), [M(str(t)) for t in {i + 1, i - 1, u} - {i}])
    return (f"« def fact(n): return 1 if n == 0 else n * fact(n - 1) ». Que renvoie fact({n}) ?", M(str(math.factorial(n))), [M(str(math.factorial(n - 1))), M(str(n * n)), M(str(2**n))])
LGT = [("Pour démontrer « pour tout $n \\geq 0$, $P(n)$ » par récurrence, on prouve :", "$P(0)$, puis $P(n) \\Rightarrow P(n + 1)$", ["$P(0)$ et $P(1)$ seulement", "$P(n + 1) \\Rightarrow P(n)$", "$P(n)$ pour quelques valeurs"]),
       ("Une suite croissante et majorée est :", "convergente", ["divergente", "constante", "de limite $+\\infty$"]),
       ("Une suite croissante non majorée :", "tend vers $+\\infty$", ["converge", "est bornée", "tend vers 0"]),
       ("« $f$ dérivable en $a$ » implique :", "« $f$ continue en $a$ »", ["« $f'(a) = 0$ »", "« $f$ croissante »", "« $f$ positive en $a$ »"]),
       ("« $f$ continue en $a$ » implique-t-il « $f$ dérivable en $a$ » ?", "non (exemple : $|x|$ en 0)", ["oui", "oui si $f$ est positive", "non (exemple : $x^2$ en 0)"]),
       ("La négation de « $(u_n)$ est majorée » est :", "« pour tout $M$, il existe $n$ tel que $u_n > M$ »", ["« il existe $M$ tel que pour tout $n$, $u_n > M$ »", "« $(u_n)$ est minorée »", "« $(u_n)$ tend vers $+\\infty$ »"]),
       ("Si $u_n \\leq v_n$ pour tout $n$ et $\\lim u_n = +\\infty$, alors :", "$\\lim v_n = +\\infty$", ["$\\lim v_n = 0$", "$(v_n)$ converge", "on ne peut rien dire"]),
       ("Théorème des gendarmes : si $u_n \\leq w_n \\leq v_n$ et $u_n$, $v_n$ tendent vers $\\ell$, alors :", "$w_n$ tend vers $\\ell$", ["$w_n$ tend vers $2\\ell$", "$w_n$ diverge", "$w_n = \\ell$ pour tout $n$"]),
       ("Une fonction convexe sur $I$ a sa courbe :", "au-dessus de ses tangentes", ["en dessous de ses tangentes", "au-dessus de l'axe des abscisses", "croissante"]),
       ("Si $f''$ change de signe en $a$, la courbe de $f$ admet en $a$ :", "un point d'inflexion", ["un maximum", "un minimum", "une asymptote"])]
def lgt(r): return r.choice(LGT)
def lgt2(r):
    a, b = r.randint(-9, 9), r.randint(-9, 9); k = r.randint(0, 2)
    if k == 0: return (f"$(u_n)$ est croissante et $u_n \\leq {a}$ pour tout $n$. Alors $(u_n)$ :", f"converge vers une limite $\\ell \\leq {a}$", [f"converge vers ${a}$ forcément", "tend vers $+\\infty$", f"tend vers $-\\infty$"])
    if k == 1: return (f"Si $u_n \\geq {abs(a)+1}n$ pour tout $n$, alors $\\lim u_n = $", M(INF), [M("0"), M(str(abs(a) + 1)), "on ne peut rien dire"])
    return (f"$u_0 = {b}$ et $u_{{n+1}} = u_n + {abs(a)+1}$. On montre par récurrence que $u_n = $", M(f"{b} + {abs(a)+1}n".replace("+ 1n", "+ n")), [M(f"{b} \\times {abs(a)+1}^n"), M(f"{abs(a)+1} + {b}n"), M(f"{b} + {abs(a)+1}(n + 1)")])
PLANT = [("ana", "Limites de suites : q^n → 0 si |q| < 1, → +∞ si q > 1 ; pour un quotient de polynômes, on factorise par le terme de plus haut degré.", k1, 8),
 ("ana", "Croissances comparées : e^x/x^n → +∞ ; x^n e^x → 0 en −∞ ; ln x / x^n → 0 en +∞.", k2, 8),
 ("ana", "ln(ab) = ln a + ln b ; ln(a^n) = n ln a ; ln(1/a) = −ln a ; e^(ln a) = a ; ln(e^b) = b.", k3, 8),
 ("ana", "ln x = c ⟺ x = e^c ; e^x = a ⟺ x = ln a (a > 0) ; ln est croissante sur ]0 ; +∞[.", k4, 7),
 ("ana", "Dérivée d'une composée : (u^n)' = n u' u^(n−1) ; (√u)' = u'/(2√u) ; (cos u)' = −u' sin u ; (e^u)' = u' e^u.", k5, 8),
 ("ana", "(ln u)' = u'/u ; (ln x)' = 1/x.", k6, 6),
 ("ana", "Primitives : x^n → x^(n+1)/(n+1) ; e^(ax) → e^(ax)/a ; 1/x → ln x ; cos(ax) → sin(ax)/a.", k7, 9),
 ("ana", "∫_a^b f(x) dx = F(b) − F(a) où F est une primitive de f.", k8, 9),
 ("ana", "y' = ay : y = Ce^(ax) ; y' = ay + b : solution constante −b/a, solutions y = Ce^(ax) − b/a.", k9, 7),
 ("ana", "f convexe ⟺ f'' ≥ 0 ; un point d'inflexion correspond à un changement de signe de f''.", k10, 6),
 ("ana", "(sin(ax))' = a cos(ax) ; (cos x)' = −sin x ; cos(bx) est 2π/b-périodique.", k11, 5),
 ("ana", "Si u_(n+1) = f(u_n) converge vers ℓ et f est continue, alors ℓ = f(ℓ).", k12, 6),
 ("ana", "Théorème des valeurs intermédiaires (cas strictement monotone) : si k est entre f(a) et f(b), f(x) = k a une unique solution.", k13, 4),
 ("ana", "Valeur moyenne : (1/(b − a)) ∫_a^b f ; linéarité : ∫(αf + βg) = α∫f + β∫g.", k14, 4),
 ("alg", "k-uplets : n^k ; arrangements : n!/(n − k)! ; permutations : n! ; combinaisons : C(n, k).", m1, 12),
 ("alg", "C(n, k) = n!/(k!(n − k)!) ; C(n, k) = C(n, n − k) ; relation de Pascal C(n, k) + C(n, k+1) = C(n+1, k+1).", m2, 5),
 ("alg", "Dans l'espace : AB→(xB − xA ; yB − yA ; zB − zA) ; colinéarité : coordonnées proportionnelles.", m3, 6),
 ("alg", "Produit scalaire dans l'espace : xx' + yy' + zz' ; orthogonaux ⟺ produit scalaire nul.", m4, 6),
 ("alg", "Droite passant par A(x0 ; y0 ; z0) dirigée par u→(a ; b ; c) : x = x0 + at, y = y0 + bt, z = z0 + ct.", m5, 6),
 ("alg", "Plan de vecteur normal n→(a ; b ; c) : ax + by + cz + d = 0.", m6, 6),
 ("alg", "Norme dans un repère orthonormé : ‖u→‖ = √(x² + y² + z²).", m7, 4),
 ("pro", "Loi binomiale B(n ; p) : P(X = k) = C(n, k) p^k (1 − p)^(n − k).", p1, 8),
 ("pro", "Loi binomiale : E(X) = np ; V(X) = np(1 − p).", p2, 6),
 ("pro", "E(aX + b) = aE(X) + b ; V(aX + b) = a² V(X).", p3, 5),
 ("pro", "E(X + Y) = E(X) + E(Y) ; si X et Y sont indépendantes, V(X ± Y) = V(X) + V(Y).", p4, 4),
 ("pro", "Bienaymé-Tchebychev : P(|X − E(X)| ≥ δ) ≤ V(X)/δ².", p5, 4),
 ("pro", "Moyenne d'un échantillon de taille n : V(M_n) = V(X)/n ; σ(M_n) = σ(X)/√n.", p6, 3),
 ("pro", "Épreuves indépendantes répétées : P(n succès) = p^n ; P(au moins un succès) = 1 − (1 − p)^n.", p7, 3),
 ("algo", "Boucle while : on répète tant que la condition est vraie ; une fonction récursive s'appelle elle-même.", pyt, 5),
 ("log", "Récurrence, suites monotones et bornées, gendarmes, continuité et dérivabilité, convexité.", lgt, 1),
 ("log", "Toute suite croissante majorée converge ; si u_n ≥ v_n et v_n → +∞, alors u_n → +∞ ; la récurrence prouve une formule pour tout n.", lgt2, 4)]
for th, h, mk, k in PLANT:
    many(th, h, mk, k, 70000 + sum(map(ord, h)) % 9973)
