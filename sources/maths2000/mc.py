# ---------- CAPES externe de mathématiques « bac+3 », programme de la session 2027 (écrit)
def Z(x):
    if isinstance(x, Fr): return FR(x)
    if isinstance(x, float): return F(x)
    return M(str(x))
def sg(b): return f"+ {b}" if b >= 0 else f"- {-b}"
def co(a): return {1: "", -1: "-"}.get(a, str(a))
def ZS(q): return FR(Fr(q))[1:-1]
def mat(Mx): return "\\begin{pmatrix}" + " \\\\ ".join(" & ".join(ZS(x) for x in row) for row in Mx) + "\\end{pmatrix}"
def det2(m): return m[0][0] * m[1][1] - m[0][1] * m[1][0]
def det3(m): return sum(m[0][j] * (m[1][(j+1)%3] * m[2][(j+2)%3] - m[1][(j+2)%3] * m[2][(j+1)%3]) for j in range(3))
def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def ens(r):
    n, p = r.randint(2, 9), r.randint(2, 6); k = r.randint(0, 4)
    if k == 0: return (f"Si $\\mathrm{{card}}(E) = {n}$, $\\mathrm{{card}}(\\mathcal{{P}}(E)) = $", M(str(2**n)), [M(str(n * n)), M(str(2 * n)), M(str(math.factorial(n)))])
    if k == 1: return (f"Nombre d'applications d'un ensemble à {p} éléments dans un ensemble à {n} éléments ?", M(f(n**p)), [M(f(p**n)) if p**n != n**p else M(f(n * p)), M(f(math.perm(n, p))) if p <= n else M(f(n * p)), M(f(n * p))])
    if k == 2:
        if p > n: raise ValueError
        return (f"Nombre d'injections d'un ensemble à {p} éléments dans un ensemble à {n} éléments ?", M(f(math.perm(n, p))), [M(f(n**p)), M(f(math.comb(n, p))), M(f(p**n)) if p**n != math.perm(n, p) else M("0")])
    if k == 3:
        a, b, c = r.randint(5, 30), r.randint(5, 30), r.randint(1, 5); return (f"$|A| = {a}$, $|B| = {b}$, $|A \\cap B| = {c}$. $|A \\cup B| = $", M(str(a + b - c)), [M(str(a + b)), M(str(a + b - 2 * c)), M(str(a * b - c))])
    S = [("La négation de « $\\forall \\varepsilon > 0, \\exists N, \\forall n \\geq N, |u_n - \\ell| < \\varepsilon$ » est :", "$\\exists \\varepsilon > 0, \\forall N, \\exists n \\geq N, |u_n - \\ell| \\geq \\varepsilon$", ["$\\forall \\varepsilon > 0, \\exists N, \\forall n \\geq N, |u_n - \\ell| \\geq \\varepsilon$", "$\\exists \\varepsilon > 0, \\exists N, \\forall n \\geq N, |u_n - \\ell| \\geq \\varepsilon$", "$\\forall \\varepsilon > 0, \\forall N, \\exists n, |u_n - \\ell| < \\varepsilon$"]),
         ("$f : E \\to F$ est bijective si et seulement si :", "tout élément de $F$ a exactement un antécédent", ["tout élément de $E$ a une image", "$\\mathrm{card}(E) \\leq \\mathrm{card}(F)$", "$f$ est injective"]),
         ("La composée de deux injections est :", "une injection", ["une surjection", "une bijection", "quelconque"]),
         ("Si $g \\circ f$ est injective, alors :", "$f$ est injective", ["$g$ est injective", "$f$ est surjective", "$g$ est bijective"]),
         ("Si $g \\circ f$ est surjective, alors :", "$g$ est surjective", ["$f$ est surjective", "$g$ est injective", "$f$ est bijective"]),
         ("$A \\setminus (B \\cup C) = $", "$(A \\setminus B) \\cap (A \\setminus C)$", ["$(A \\setminus B) \\cup (A \\setminus C)$", "$A \\cap B \\cap C$", "$(A \\setminus B) \\cup C$"]),
         ("$\\overline{A \\cap B} = $", "$\\overline{A} \\cup \\overline{B}$", ["$\\overline{A} \\cap \\overline{B}$", "$A \\cup B$", "$\\overline{A} \\setminus B$"])]
    return r.choice(S)
def cpx(r):
    a, b, c, d = [r.randint(-6, 6) for _ in range(4)]; k = r.randint(0, 5)
    def z(x, y): return f"{x} {sg(y)}i".replace("+ 1i", "+ i").replace("- 1i", "- i") if y else f"{x}"
    if k == 0: return (f"$({z(a, b)})({z(c, d)}) = $", M(z(a * c - b * d, a * d + b * c)), [M(z(a * c + b * d, a * d + b * c)), M(z(a * c, b * d)), M(z(a * c - b * d, a * d - b * c)) if b * c else M(z(a * c - b * d + 1, a * d))])
    if k == 1:
        n2 = a * a + b * b; s = int(n2**.5)
        if n2 == 0: raise ValueError
        return (f"Module de ${z(a, b)}$ ?", M(str(s)) if s * s == n2 else M(f"\\sqrt{{{n2}}}"), [M(str(abs(a) + abs(b))), M(str(n2)), M(f"\\sqrt{{{abs(a*a-b*b)}}}") if a * a != b * b else M(f"\\sqrt{{{n2+1}}}")])
    if k == 2:
        th = r.choice([("1", "\\dfrac{\\pi}{4}", (1, 1)), ("1", "\\dfrac{3\\pi}{4}", (-1, 1)), ("1", "-\\dfrac{\\pi}{4}", (1, -1)), ("2", "\\dfrac{\\pi}{3}", (1, "\\sqrt3")), ("2", "\\dfrac{\\pi}{6}", ("\\sqrt3", 1)), ("1", "\\dfrac{\\pi}{2}", (0, 1)), ("1", "\\pi", (-1, 0))])
        m = r.randint(1, 9)
        return (f"Un argument de ${m}\\left(\\cos\\left({th[1]}\\right) + i\\sin\\left({th[1]}\\right)\\right)$ est :".replace("\\left(\\pi\\right)", "(\\pi)"), M(th[1]), [M(f"-{th[1]}") if not th[1].startswith("-") else M(th[1][1:]), M(f"{m}"), M("0") if th[1] != "0" else M("\\pi")])
    if k == 3: return (f"Conjugué de ${z(a, b)}$ ?", M(z(a, -b)), [M(z(-a, b)), M(z(-a, -b)), M(z(b, a))] if b and (a, -b) != (-a, b) and (a, -b) != (b, a) else (_ for _ in ()).throw(ValueError))
    if k == 4:
        n = r.randint(3, 12); return (f"Somme des racines ${n}$-ièmes de l'unité ?", M("0"), [M("1"), M(str(n)), M("-1")]) if r.random() < .5 else (f"Nombre de racines ${n}$-ièmes de l'unité dans $\\mathbb{{C}}$ ?", M(str(n)), [M(str(n - 1)), M("2"), M(str(2 * n))])
    m = r.randint(1, 30); s = int(m**.5)
    return (f"Les solutions de $z^2 = -{m}$ dans $\\mathbb{{C}}$ sont :", M(f"\\pm {s}i" if s * s == m else f"\\pm i\\sqrt{{{m}}}"), [M(f"\\pm {s}" if s * s == m else f"\\pm\\sqrt{{{m}}}"), "aucune solution", M(f"{s}i" if s * s == m else f"i\\sqrt{{{m}}}")])
def f1(r):
    k = r.randint(0, 8); a, n = r.randint(1, 12), r.randint(2, 7); b = r.randint(2, 12)
    if k == 6: return (f"$\\lim\\limits_{{x \\to 0}} \\dfrac{{\\sin({a}x)}}{{\\sin({b}x)}} = $".replace("(1x)", "(x)"), M(ZS(Fr(a, b))), [M(ZS(Fr(b, a))) if a != b else M("0"), M("1") if a != b else M("2"), M(ZS(Fr(a * a, b * b))) if a != b else M("+\\infty")])
    if k == 7: return (f"Coefficient de $x^{{{n}}}$ dans le DL en 0 de $\\ln(1 + {a}x)$ ?".replace("+ 1x", "+ x"), M(ZS(Fr((-1)**(n + 1) * a**n, n))), [M(ZS(Fr(a**n, n))) if n % 2 == 0 else M(ZS(Fr(-a**n, n))), M(ZS(Fr((-1)**(n + 1) * a**n, math.factorial(n)))), M(ZS(Fr((-1)**(n + 1) * a, n)))])
    if k == 8:
        al = r.choice([Fr(1, 2), Fr(-1, 2), Fr(1, 3), 2, 3, -1, Fr(3, 2)]); c2 = al * (al - 1) / 2
        return (f"Coefficient de $x^2$ dans le DL en 0 de $(1 + x)^{{{ZS(al)}}}$ ?", M(ZS(c2)), [M(ZS(al)), M(ZS(al * (al - 1))) if al * (al - 1) != c2 else M("1"), M(ZS(al * al / 2)) if al * al / 2 != c2 else M("2")])
    if k == 0: return (f"Coefficient de $x^{{{n}}}$ dans le développement limité en 0 de $e^{{{a}x}}$ ?", M(ZS(Fr(a**n, math.factorial(n)))), [M(ZS(Fr(a**n, n))), M(ZS(Fr(a, math.factorial(n)))), M(ZS(Fr(1, math.factorial(n))))])
    if k == 1: return (f"$\\lim\\limits_{{x \\to 0}} \\dfrac{{\\sin({a}x)}}{{x}} = $", M(str(a)), [M("1"), M("0"), M(ZS(Fr(1, a))) if a != 1 else M("+\\infty")])
    if k == 2: return (f"$\\lim\\limits_{{x \\to 0}} \\dfrac{{\\ln(1 + {a}x)}}{{x}} = $", M(str(a)), [M("1"), M("0"), M(f"\\ln({a})") if a > 1 else M("e")])
    if k == 3: return (f"$\\lim\\limits_{{x \\to 0}} \\dfrac{{1 - \\cos({a}x)}}{{x^2}} = $", M(ZS(Fr(a * a, 2))), [M(ZS(Fr(a, 2))) if a != 1 else M("1"), M("0"), M(str(a * a))])
    if k == 4: return (f"Équivalent en 0 de $e^{{{a}x}} - 1$ ?", M(f"{co(a)}x"), [M(f"e^{{{a}x}}"), M("x"), M(f"{a}x^2") if a != 1 else M("x^2")]) if a != 1 else (f"Équivalent en 0 de $\\tan(x) - x$ ?", M("\\dfrac{x^3}{3}"), [M("x"), M("\\dfrac{x^2}{2}"), M("\\dfrac{x^3}{6}")])
    return (f"Dérivée $n$-ième de $x \\mapsto e^{{{a}x}}$ ?", M(f"{a}^n e^{{{a}x}}") if a > 1 else M("e^{x}"), [M(f"n{a}e^{{{a}x}}") if a > 1 else M("ne^{x}"), M(f"{a}e^{{{a}x}}") if a > 1 else M("xe^{x}"), M(f"{a}^n e^{{x}}") if a > 1 else M("e^{nx}")])
def f2(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(-9, 9); x0, y0 = r.randint(-3, 3), r.randint(-3, 3); k = r.randint(0, 2)
    f_ = f"{a}x^2y {sg(b)}xy^2 {sg(c)}x"
    if k == 0: return (f"$f(x, y) = {f_}$. $\\dfrac{{\\partial f}}{{\\partial x}}(x, y) = $", M(f"{2*a}xy {sg(b)}y^2 {sg(c)}"), [M(f"{a}x^2 {sg(2*b)}xy"), M(f"{2*a}xy {sg(b)}y^2"), M(f"{2*a}x {sg(b)}y^2 {sg(c)}")])
    if k == 1: return (f"$f(x, y) = {f_}$. $\\dfrac{{\\partial f}}{{\\partial y}}(x, y) = $", M(f"{a}x^2 {sg(2*b)}xy"), [M(f"{2*a}xy {sg(b)}y^2 {sg(c)}"), M(f"{a}x^2 {sg(b)}y"), M(f"{a}x^2 {sg(2*b)}xy {sg(c)}")])
    gx, gy = 2 * a * x0 * y0 + b * y0 * y0 + c, a * x0 * x0 + 2 * b * x0 * y0
    return (f"$f(x, y) = {f_}$. Gradient de $f$ en $({x0}, {y0})$ ?", M(f"({gx}\\,;\\,{gy})"), [M(f"({gy}\\,;\\,{gx})") if gx != gy else M(f"({gx+1}\\,;\\,{gy})"), M(f"({gx-c}\\,;\\,{gy})") if c else M(f"({gx}\\,;\\,{gy+1})"), M(f"({-gx}\\,;\\,{-gy})") if (gx, gy) != (0, 0) else M("(1\\,;\\,1)")])
def cpa(r):
    a, b, t0 = r.randint(1, 5), r.randint(1, 5), r.randint(-3, 3); k = r.randint(0, 1)
    if k == 0: return (f"Courbe $t \\mapsto (t^2 {sg(a)}t,\\ t^3 {sg(-b)}t)$. Vecteur vitesse en $t = {t0}$ ?", M(f"({2*t0+a}\\,;\\,{3*t0*t0-b})"), [M(f"({t0*t0+a*t0}\\,;\\,{t0**3-b*t0})"), M(f"({2*t0}\\,;\\,{3*t0*t0})"), M(f"({3*t0*t0-b}\\,;\\,{2*t0+a})") if (3 * t0 * t0 - b, 2 * t0 + a) != (2 * t0 + a, 3 * t0 * t0 - b) else M(f"({2*t0+a+1}\\,;\\,{3*t0*t0-b})")])
    return (f"La courbe $t \\mapsto ({co(a)}\\cos t,\\ {co(b)}\\sin t)$ est :", "un cercle" if a == b else "une ellipse (non circulaire)", ["une ellipse (non circulaire)" if a == b else "un cercle", "une parabole", "une hyperbole"])
def ied(r):
    k = r.randint(0, 4); a, b = r.randint(1, 6), r.randint(1, 6)
    if k == 0: return (f"$\\displaystyle\\int_0^1 x e^{{{a}x}}\\,dx$ s'obtient par :", "une intégration par parties", ["un changement de variable $u = x^2$", "la linéarité seule", "une décomposition en éléments simples"])
    if k == 1:
        r1, r2 = r.sample(range(-5, 6), 2); p, q = -(r1 + r2), r1 * r2
        return (f"Solutions réelles de $y'' {sg(p)}y' {sg(q)}y = 0$ ?".replace("+ 0y'", "").replace("- 0y'", "").replace(" + 0y", "").replace(" - 0y", ""), M(f"x \\mapsto Ae^{{{r1}x}} + Be^{{{r2}x}}".replace("e^{0x}", "1").replace("e^{1x}", "e^{x}")), [M(f"x \\mapsto Ae^{{{-r1}x}} + Be^{{{-r2}x}}".replace("e^{0x}", "1").replace("e^{1x}", "e^{x}")), M(f"x \\mapsto (A + Bx)e^{{{r1}x}}".replace("e^{1x}", "e^{x}")), M(f"x \\mapsto A\\cos({abs(r1) or 1}x) + B\\sin({abs(r2) or 1}x)")])
    if k == 2:
        w = r.randint(1, 9); return (f"Solutions réelles de $y'' + {w*w}y = 0$ ?", M(f"x \\mapsto A\\cos({w}x) + B\\sin({w}x)".replace("(1x)", "(x)")), [M(f"x \\mapsto Ae^{{{w}x}} + Be^{{-{w}x}}".replace("{1x}", "{x}").replace("{-1x}", "{-x}")), M(f"x \\mapsto A\\cos({w*w}x) + B\\sin({w*w}x)"), M(f"x \\mapsto (A + Bx)e^{{{w}x}}".replace("{1x}", "{x}"))])
    if k == 3: return (f"$\\displaystyle\\int_0^{{\\pi}} \\sin^2({a}x)\\,dx = $", M("\\dfrac{\\pi}{2}"), [M("\\pi"), M("0"), M(f"\\dfrac{{\\pi}}{{{2*a}}}") if a > 1 else M("1")])
    return (f"$\\displaystyle\\int_0^{{1}} \\dfrac{{{a}x}}{{x^2 + 1}}\\,dx = $", M(f"\\dfrac{{{a}}}{{2}}\\ln 2" if a % 2 else (f"{a//2}\\ln 2" if a != 2 else "\\ln 2")), [M(f"{a}\\ln 2"), M(f"\\dfrac{{{a}\\pi}}{{4}}"), M(f"\\dfrac{{{a}}}{{2}}")])
def sui(r):
    k = r.randint(0, 3); a, b = r.randint(1, 9), r.randint(1, 9)
    if k == 0: return (f"$\\lim\\limits_{{n \\to +\\infty}} \\left(1 + \\dfrac{{{a}}}{{n}}\\right)^n = $", M(f"e^{{{a}}}" if a > 1 else "e"), [M("1"), M("+\\infty"), M(f"{a}e") if a > 1 else M("e^2")])
    if k == 1: return (f"$\\lim\\limits_{{n \\to +\\infty}} \\sqrt[n]{{{a*b+1}}} = $", M("1"), [M("0"), M("+\\infty"), M(str(a * b + 1))])
    if k == 2:
        r1, r2 = r.sample([1, 2, 3, -1, -2, 4, 5, -3], 2); p, q = r1 + r2, -r1 * r2
        return (f"$u_{{n+2}} = {p}u_{{n+1}} {sg(q)}u_n$. Le terme général s'écrit :", M(f"u_n = \\lambda ({r1})^n + \\mu ({r2})^n".replace("(1)^n", "1").replace("(", "(")), [M(f"u_n = \\lambda ({-r1})^n + \\mu ({-r2})^n"), M(f"u_n = (\\lambda + \\mu n)({r1})^n"), M(f"u_n = \\lambda ({p})^n + \\mu ({q})^n")])
    return (f"$\\sup\\left\\{{ {a} - \\dfrac{{1}}{{n}},\\ n \\geq 1 \\right\\}} = $", M(str(a)), [M(str(a - 1)), M(f"{a} - \\dfrac{{1}}{{2}}") if True else "", "n'existe pas"])
def ssf(r):
    k = r.randint(0, 7); a, b = r.randint(1, 20), r.randint(2, 30)
    if k == 0:
        al = r.choice([Fr(1, 2), 1, Fr(3, 2), 2, 3, Fr(1, 3), Fr(5, 4), Fr(2, 3), Fr(4, 3), 4, Fr(7, 5), Fr(9, 10)]); pre = r.choice(["", f"{a}"])
        return (f"La série $\\sum \\dfrac{{{pre or 1}}}{{n^{{{ZS(al)}}}}}$ est :", "convergente" if al > 1 else "divergente", ["divergente" if al > 1 else "convergente", "de somme nulle", "géométrique"])
    if k == 1: return (f"$\\displaystyle\\sum_{{n=0}}^{{+\\infty}} \\left(\\dfrac{{1}}{{{b}}}\\right)^n = $", M(ZS(Fr(b, b - 1))), [M(ZS(Fr(1, b - 1))), M(ZS(Fr(b - 1, b))), "la série diverge"])
    if k == 2: return (f"Rayon de convergence de $\\sum {b}^n x^n$ ?", M(ZS(Fr(1, b))), [M(str(b)), M("1"), M("+\\infty")])
    if k == 3: return (f"$\\displaystyle\\sum_{{n=0}}^{{+\\infty}} \\dfrac{{{a}^n}}{{n!}} = $" if a > 1 else "$\\displaystyle\\sum_{n=0}^{+\\infty} \\dfrac{1}{n!} = $", M(f"e^{{{a}}}" if a > 1 else "e"), [M(f"{a}e") if a > 1 else M("1"), M("+\\infty"), M(f"e^{{{a+1}}}")])
    if k == 4: return (f"Rayon de convergence de $\\sum \\dfrac{{x^n}}{{n^{{{a}}}}}$ ?", M("1"), [M("+\\infty"), M(str(a)) if a > 1 else M("2"), M("0")])
    if k == 5: return (f"$\\displaystyle\\sum_{{n=1}}^{{+\\infty}} \\left(\\dfrac{{1}}{{{b}}}\\right)^n = $", M(ZS(Fr(1, b - 1))), [M(ZS(Fr(b, b - 1))), M(ZS(Fr(1, b))), "la série diverge"])
    if k == 6: return (f"Rayon de convergence de $\\sum \\dfrac{{x^n}}{{{b}^n}}$ ?", M(str(b)), [M(ZS(Fr(1, b))), M("1"), M("+\\infty")])
    al = r.choice([Fr(1, 2), 1, 2, Fr(1, 3), 3])
    return (f"La série alternée $\\sum \\dfrac{{(-1)^n}}{{n^{{{ZS(al)}}}}}$ est :", "convergente" if al > 0 and al <= 1 else "absolument convergente", ["absolument convergente" if al <= 1 else "convergente mais pas absolument", "divergente", "grossièrement divergente"])
def lin(r):
    k = r.randint(0, 7)
    A = [[r.randint(-5, 5) for _ in range(2)] for _ in range(2)]; B = [[r.randint(-5, 5) for _ in range(2)] for _ in range(2)]
    if k == 0: return (f"$\\det{mat(A)} = $", M(str(det2(A))), [M(str(A[0][0] * A[1][1] + A[0][1] * A[1][0])), M(str(-det2(A))) if det2(A) else M("1"), M(str(A[0][0] + A[1][1]))])
    if k == 1:
        C = [[r.randint(-3, 3) for _ in range(3)] for _ in range(3)]; d = det3(C)
        return (f"$\\det{mat(C)} = $", M(str(d)), [M(str(-d)) if d else M("1"), M(str(d + C[0][0])), M(str(C[0][0] * C[1][1] * C[2][2]))] if C[0][0] * C[1][1] * C[2][2] not in (d, -d, d + C[0][0]) else [M(str(-d)) if d else M("1"), M(str(d + 1)), M(str(d + 2))])
    if k == 2: return (f"${mat(A)}{mat(B)} = $", M(mat(mul(A, B))), [M(mat(mul(B, A))) if mul(B, A) != mul(A, B) else M(mat([[x + 1 for x in row] for row in mul(A, B)])), M(mat([[A[i][j] * B[i][j] for j in range(2)] for i in range(2)])), M(mat([[x * -1 for x in row] for row in mul(A, B)])) if any(any(row) for row in mul(A, B)) else M(mat([[1, 0], [0, 1]]))])
    if k == 3:
        d = det2(A)
        if d == 0: raise ValueError
        inv = [[Fr(A[1][1], d), Fr(-A[0][1], d)], [Fr(-A[1][0], d), Fr(A[0][0], d)]]
        return (f"Inverse de ${mat(A)}$ ?", M(mat(inv)), [M(mat([[Fr(A[0][0], d), Fr(A[0][1], d)], [Fr(A[1][0], d), Fr(A[1][1], d)]])), M(mat([[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]])) if d not in (1,) else M(mat([[A[1][1], A[0][1]], [A[1][0], A[0][0]]])), M(mat([[Fr(-A[1][1], d), Fr(A[0][1], d)], [Fr(A[1][0], d), Fr(-A[0][0], d)]]))])
    if k == 4:
        a, b, c = r.randint(-5, 5), r.randint(-5, 5), r.randint(-5, 5); T = [[a, r.randint(-5, 5)], [0, c]]
        return (f"Valeurs propres de ${mat(T)}$ ?", M(f"{a} \\text{{ et }} {c}") if a != c else M(f"{a} \\text{{ (double)}}"), [M(f"{a} \\text{{ et }} {T[0][1]}") if T[0][1] not in (a, c) else M(f"{-a} \\text{{ et }} {-c}"), M(f"{-a} \\text{{ et }} {-c}") if (a, c) != (0, 0) else M("1 \\text{ et } 2"), M(f"{a+c} \\text{{ et }} {a*c}")])
    if k == 5:
        n, rg = r.randint(3, 9), r.randint(1, 8)
        if rg > n: raise ValueError
        return (f"$u : \\mathbb{{R}}^{{{n}}} \\to \\mathbb{{R}}^{{p}}$ linéaire de rang ${rg}$. $\\dim \\ker u = $", M(str(n - rg)), [M(str(rg)), M(str(n)), M(str(n + rg))])
    if k == 6: return (f"Trace de ${mat(A)}$ ?", M(str(A[0][0] + A[1][1])), [M(str(det2(A))) if det2(A) != A[0][0] + A[1][1] else M(str(A[0][0] - A[1][1] + 7)), M(str(A[0][1] + A[1][0])) if A[0][1] + A[1][0] != A[0][0] + A[1][1] else M(str(A[0][0] + A[1][1] + 1)), M(str(sum(map(sum, A)))) if sum(map(sum, A)) != A[0][0] + A[1][1] else M(str(A[0][0] + A[1][1] - 1))])
    n = r.randint(2, 6); lam = r.randint(2, 5)
    return (f"$A \\in \\mathcal{{M}}_{{{n}}}(\\mathbb{{R}})$, $\\det A = {lam}$. $\\det({2}A) = $", M(str(2**n * lam)), [M(str(2 * lam)), M(str(2 * n * lam)), M(str(lam**2))])
def gaf(r):
    a, b, c = [r.randint(-5, 5) for _ in range(3)]; d = r.randint(-9, 9); k = r.randint(0, 3)
    if (a, b, c) == (0, 0, 0): raise ValueError
    def pl(a, b, c, d): return f"{co(a)}x {sg(b)}y {sg(c)}z {sg(d)} = 0".replace(" 1y", " y").replace(" 1z", " z").replace("+ 0y ", "").replace("- 0y ", "").replace("+ 0z ", "").replace("- 0z ", "")
    if k == 0:
        x0, y0, z0 = [r.randint(-4, 4) for _ in range(3)]; on = r.random() < .5
        dd = -(a * x0 + b * y0 + c * z0) + (0 if on else r.choice([1, -1, 2]))
        return (f"Le point $({x0}, {y0}, {z0})$ appartient-il au plan ${pl(a, b, c, dd)}$ ?".replace("$0x", "$").replace("= 0x", "= "), "oui" if on else "non", ["non" if on else "oui", "seulement si le plan passe par l'origine", "on ne peut pas savoir"])
    if k == 1:
        a2, b2, c2 = [r.randint(-5, 5) for _ in range(3)]; m = r.choice([2, -1, 3]); par = r.random() < .5
        if par: a2, b2, c2 = m * a, m * b, m * c
        para = (a * b2 - b * a2, b * c2 - c * b2, a * c2 - c * a2) == (0, 0, 0)
        return (f"Les plans ${pl(a, b, c, d)}$ et ${pl(a2, b2, c2, r.randint(-9,9))}$ sont :".replace("$0x", "$"), "parallèles ou confondus" if para else "sécants selon une droite", ["sécants selon une droite" if para else "parallèles ou confondus", "sécants en un seul point", "orthogonaux forcément"])
    if k == 2:
        n2 = a * a + b * b + c * c; v = abs(d); s = int(n2**.5)
        return (f"Distance de l'origine au plan ${pl(a, b, c, d)}$ ?".replace("$0x", "$"), M(ZS(Fr(v, s))) if s * s == n2 else M(f"\\dfrac{{{v}}}{{\\sqrt{{{n2}}}}}"), [M(str(v)), M(ZS(Fr(v, n2))), M(f"\\sqrt{{{n2}}}")])
    al, be = r.randint(1, 5), r.randint(1, 5)
    return (f"Barycentre de $(A, {al})$ et $(B, {be})$ : $\\overrightarrow{{AG}} = $", M(f"\\dfrac{{{be}}}{{{al+be}}}\\overrightarrow{{AB}}"), [M(f"\\dfrac{{{al}}}{{{al+be}}}\\overrightarrow{{AB}}") if al != be else M("\\overrightarrow{AB}"), M(f"\\dfrac{{{be}}}{{{al}}}\\overrightarrow{{AB}}") if al != al + be else M("2\\overrightarrow{AB}"), M(f"{be}\\overrightarrow{{AB}}")])
def arp(r):
    k = r.randint(0, 7)
    if k == 0:
        g = r.randint(2, 30); a, b = g * r.randint(2, 40), g * r.randint(2, 40)
        G = math.gcd(a, b); return (f"$\\mathrm{{pgcd}}({a}, {b}) = $", M(str(G)), [M(str(x)) for x in {G * 2, a * b // G if a * b // G < 10**6 else G + 1, G + 1 if G > 1 else 3} - {G}])
    if k == 1:
        a, b = r.randint(2, 40), r.randint(2, 40); L = a * b // math.gcd(a, b)
        return (f"$\\mathrm{{ppcm}}({a}, {b}) = $", M(str(L)), [M(str(x)) for x in {a * b if a * b != L else L * 2, math.gcd(a, b), L + a} - {L}])
    if k == 2:
        a, n, m = r.randint(2, 9), r.randint(10, 200), r.choice([3, 5, 7, 9, 10, 11, 13])
        return (f"Reste de ${a}^{{{n}}}$ modulo ${m}$ ?", M(str(pow(a, n, m))), [M(str(x)) for x in {(pow(a, n, m) + 1) % m, a % m, (n * a) % m, 0, 1} - {pow(a, n, m)}])
    if k == 3:
        m = r.choice([7, 11, 13, 17, 19, 23, 26, 9, 10, 15]); a = r.randint(2, m - 1)
        if math.gcd(a, m) != 1: raise ValueError
        inv = pow(a, -1, m)
        return (f"Inverse de ${a}$ modulo ${m}$ ?", M(str(inv)), [M(str(x)) for x in {(m - inv) % m, a, (inv + 1) % m} - {inv}])
    if k == 4:
        n = r.choice([12, 15, 16, 18, 20, 21, 24, 28, 30, 36, 40, 45, 49, 50, 60, 72, 81, 100])
        ph = sum(1 for i in range(1, n + 1) if math.gcd(i, n) == 1)
        return (f"Indicatrice d'Euler $\\varphi({n}) = $", M(str(ph)), [M(str(x)) for x in {n - 1, n // 2, ph + 2} - {ph}])
    if k == 5:
        n = r.randint(12, 400); nd = sum(1 for i in range(1, n + 1) if n % i == 0)
        return (f"Nombre de diviseurs positifs de ${n}$ ?", M(str(nd)), [M(str(x)) for x in {nd + 1, nd - 1, nd * 2} - {nd}])
    if k == 6:
        a, b, c = r.randint(-5, 5), r.randint(-5, 5), r.randint(-5, 5); x0 = r.randint(-4, 4)
        P = "x^3" + (f" {sg(a)}x^2" if a else "") + (f" {sg(b)}x" if b else "") + (f" {sg(c)}" if c else "")
        rv = x0**3 + a * x0 * x0 + b * x0 + c
        return (f"Reste de la division euclidienne de ${P}$ par $x {sg(-x0)}$ ?".replace("x - 0$", "x$").replace("x + 0$", "x$"), M(str(rv)), [M(str(x)) for x in {-rv, rv + 1, c} - {rv}])
    a, b = r.randint(2, 40), r.randint(2, 40)
    if math.gcd(a, b) != 1: raise ValueError
    u = pow(a, -1, b); v = (1 - a * u) // b
    return (f"Un couple $(u, v)$ tel que ${a}u + {b}v = 1$ est :", M(f"({u}, {v})"), [M(f"({v}, {u})"), M(f"({-u}, {-v})"), M(f"({u+1}, {v})")])
def grp(r):
    k = r.randint(0, 3); n = r.randint(4, 30)
    if k == 0:
        a = r.randint(1, n - 1); o = n // math.gcd(a, n)
        return (f"Ordre de $\\bar{{{a}}}$ dans $(\\mathbb{{Z}}/{n}\\mathbb{{Z}}, +)$ ?", M(str(o)), [M(str(x)) for x in {n, a, math.gcd(a, n) if math.gcd(a, n) != o else o + 1} - {o}])
    if k == 1:
        m = r.choice([6, 8, 10, 12, 15, 20, 21, 30]); d = r.choice([x for x in range(1, m + 1)])
        return (f"Un groupe d'ordre ${m}$ peut-il avoir un sous-groupe d'ordre ${d}$ ?", "oui, $d$ divise l'ordre du groupe" if m % d == 0 else "non (théorème de Lagrange)", ["non (théorème de Lagrange)" if m % d == 0 else "oui, $d$ divise l'ordre du groupe", "toujours oui", "seulement si le groupe est abélien"])
    if k == 2:
        p = r.choice([3, 4, 5, 6, 7, 8]); return (f"Ordre du groupe symétrique $\\mathfrak{{S}}_{{{p}}}$ ?", M(f(math.factorial(p))), [M(str(p * p)), M(str(2**p)), M(f(math.factorial(p - 1)))])
    p = r.choice([3, 4, 5, 6, 8, 10, 12]); return (f"Ordre du groupe des isométries d'un polygone régulier à ${p}$ côtés ?", M(str(2 * p)), [M(str(p)), M(f(math.factorial(p))) if math.factorial(p) < 10**6 else M(str(p * p)), M(str(p * p))])
def euc(r):
    u = [r.randint(-4, 4) for _ in range(3)]; v = [r.randint(-4, 4) for _ in range(3)]; k = r.randint(0, 3)
    ps = sum(a * b for a, b in zip(u, v)); nu = sum(a * a for a in u); nv = sum(a * a for a in v)
    if nu == 0 or nv == 0: raise ValueError
    if k == 0: return (f"Dans $\\mathbb{{R}}^3$ euclidien, $\\langle ({u[0]},{u[1]},{u[2]}), ({v[0]},{v[1]},{v[2]}) \\rangle = $", M(str(ps)), [M(str(x)) for x in {ps + 1, -ps if ps else 2, nu + nv} - {ps}])
    if k == 1: return (f"Projeté orthogonal de $v = ({v[0]},{v[1]},{v[2]})$ sur la droite dirigée par $u = ({u[0]},{u[1]},{u[2]})$ : $p(v) = \\lambda u$ avec $\\lambda = $", M(ZS(Fr(ps, nu))), [M(ZS(Fr(ps, nv))) if Fr(ps, nv) != Fr(ps, nu) else M(ZS(Fr(ps, nu) + 1)), M(str(ps)) if Fr(ps) != Fr(ps, nu) else M(ZS(Fr(ps, nu) + 2)), M(ZS(Fr(nu, ps))) if ps and Fr(nu, ps) != Fr(ps, nu) else M(ZS(Fr(ps, nu) - 1))])
    if k == 2: return (f"Inégalité de Cauchy-Schwarz : $|\\langle u, v \\rangle| \\leq$", M("\\|u\\| \\, \\|v\\|"), [M("\\|u\\| + \\|v\\|"), M("\\|u + v\\|"), M("\\|u\\|^2 \\|v\\|^2")])
    n2 = nu + nv + 2 * ps
    return (f"$\\|u\\|^2 = {nu}$, $\\|v\\|^2 = {nv}$, $\\langle u, v \\rangle = {ps}$. $\\|u + v\\|^2 = $", M(str(n2)), [M(str(x)) for x in {nu + nv, nu + nv + ps, nu + nv - 2 * ps} - {n2}])
def den(r):
    n, k = r.randint(4, 12), r.randint(2, 4); t = r.randint(0, 3)
    if k > n: raise ValueError
    if t == 0:
        a, b = r.randint(1, 5), r.randint(1, 5); return (f"Coefficient de $x^{{{k}}}$ dans $({a}x + {b})^{{{n}}}$ ?", M(f(math.comb(n, k) * a**k * b**(n - k))), [M(f(math.comb(n, k))), M(f(math.comb(n, k) * a**(n - k) * b**k)) if a != b else M(f(math.comb(n, k) * a**k)), M(f(a**k * b**(n - k)))])
    if t == 1: return (f"$\\displaystyle\\sum_{{k=0}}^{{{n}}} \\dbinom{{{n}}}{{k}} = $", M(f(2**n)), [M(f(n * n)), M(f(math.factorial(n))), M(f(2**n - 1))])
    if t == 2:
        if n > 8: raise ValueError
        sur = sum((-1)**i * math.comb(k, i) * (k - i)**n for i in range(k + 1))
        return (f"Nombre de surjections d'un ensemble à {n} éléments sur un ensemble à {k} éléments ?", M(f(sur)), [M(f(k**n)), M(f(math.comb(n, k))), M(f(k**n - k))])
    return (f"Nombre de mots de longueur {n} sur l'alphabet $\\{{0, 1\\}}$ contenant exactement {k} fois le chiffre 1 ?", M(f(math.comb(n, k))), [M(f(2**n)), M(f(math.perm(n, k))), M(f(n * k))])
def pro(r):
    t = r.randint(0, 7)
    if t == 0:
        p = r.choice([Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(1, 5), Fr(1, 6), Fr(2, 3)]); return (f"$X$ suit la loi géométrique de paramètre ${ZS(p)}$. $E(X) = $", Z(1 / p), [Z(p), Z((1 - p) / p) if (1 - p) / p != 1 / p else Z(2), Z((1 - p) / (p * p))])
    if t == 1:
        p = r.choice([Fr(1, 2), Fr(1, 3), Fr(1, 4), Fr(1, 5)]); return (f"$X$ suit la loi géométrique de paramètre ${ZS(p)}$. $V(X) = $", Z((1 - p) / (p * p)), [Z(1 / p), Z(1 - p), Z(1 / (p * p))])
    if t == 2:
        l = r.randint(1, 9); return (f"$X \\sim \\mathcal{{P}}({l})$ (Poisson). $E(X) + V(X) = $", M(str(2 * l)), [M(str(l)), M(str(l * l)), M(str(l * l + l))])
    if t == 3:
        l, k = r.randint(1, 6), r.randint(0, 4); return (f"$X \\sim \\mathcal{{P}}({l})$. $P(X = {k}) = $", M(f"e^{{-{l}}}\\dfrac{{{l}^{{{k}}}}}{{{k}!}}".replace(f"{{{l}^{{0}}}}", "{1}").replace("{0!}", "{1}")), [M(f"e^{{{l}}}\\dfrac{{{l}^{{{k}}}}}{{{k}!}}".replace(f"{{{l}^{{0}}}}", "{1}").replace("{0!}", "{1}")), M(f"\\dfrac{{{l}^{{{k}}}}}{{{k}!}}".replace(f"{{{l}^{{0}}}}", "{1}").replace("{0!}", "{1}")), M(f"e^{{-{l}}}{l}^{{{k}}}")])
    if t == 4:
        n = r.randint(2, 20); return (f"$X$ suit la loi uniforme sur $\\{{1, \\ldots, {n}\\}}$. $E(X) = $", M(ZS(Fr(n + 1, 2))), [M(ZS(Fr(n, 2))), M(str(n)), M(ZS(Fr(n * n - 1, 12)))])
    if t == 5:
        a, b, vx, vy, cov = r.randint(-3, 3), r.randint(-3, 3), r.randint(1, 9), r.randint(1, 9), r.randint(-3, 3)
        if a == 0 or b == 0: raise ValueError
        v = a * a * vx + b * b * vy + 2 * a * b * cov
        return (f"$V(X) = {vx}$, $V(Y) = {vy}$, $\\mathrm{{Cov}}(X, Y) = {cov}$. $V({co(a)}X {sg(b)}Y) = $".replace(" 1Y", " Y"), M(str(v)), [M(str(x)) for x in {a * a * vx + b * b * vy, a * vx + b * vy + 2 * a * b * cov, v + 2 * a * b * cov if cov else v + 3} - {v}])
    if t == 6:
        pa = Fr(r.randint(1, 9), 100); se, sp = Fr(r.randint(90, 99), 100), Fr(r.randint(90, 99), 100)
        pt = pa * se + (1 - pa) * (1 - sp)
        return (f"Prévalence {f(float(pa*100))} %, sensibilité {f(float(se*100))} %, spécificité {f(float(sp*100))} %. $P(\\text{{malade}} \\mid \\text{{test}} +)$ ≈", M(f(round(float(pa * se / pt), 3))), [M(f(round(float(se), 3))), M(f(round(float(pa), 3))), M(f(round(float(pa * se), 4)))])
    a, b = r.randint(0, 5), r.randint(6, 15)
    return (f"$X$ suit la loi uniforme sur $[{a}\\,;\\,{b}]$. $E(X) = $ et $V(X) = $", M(f"{ZS(Fr(a+b,2))} \\text{{ et }} {ZS(Fr((b-a)**2,12))}"), [M(f"{ZS(Fr(a+b,2))} \\text{{ et }} {ZS(Fr(b-a,12))}"), M(f"{ZS(Fr(b-a,2))} \\text{{ et }} {ZS(Fr((b-a)**2,12))}"), M(f"{ZS(Fr(a+b,2))} \\text{{ et }} {ZS(Fr((b-a)**2,4))}")])
def st1(r):
    v = [r.randint(1, 20) for _ in range(r.randint(4, 6))]; n = len(v); m = Fr(sum(v), n)
    var = Fr(sum(x * x for x in v), n) - m * m
    if m.denominator not in (1, 2, 4, 5): raise ValueError
    if r.random() < .5: return (f"Variance (non corrigée) de la série {', '.join(map(str, v))} ?", Z(var), [Z(var * n / (n - 1)), Z(Fr(sum(x * x for x in v), n)), Z(var + 1)])
    return (f"Moyenne de la série {', '.join(map(str, v))} ?", Z(m), [Z(m + 1), Z(Fr(sum(v), n - 1)), Z(sorted(v)[n // 2]) if Fr(sorted(v)[n // 2]) != m else Z(m + 2)])
def st2(r):
    xs = list(range(1, 6)); a, b = r.randint(-5, 5), r.randint(-10, 10)
    if a == 0: raise ValueError
    ys = [a * x + b + r.choice([0, 0, 1, -1]) for x in xs]
    mx, my = Fr(sum(xs), 5), Fr(sum(ys), 5)
    cov = Fr(sum(x * y for x, y in zip(xs, ys)), 5) - mx * my; vx = Fr(sum(x * x for x in xs), 5) - mx * mx
    A = cov / vx; B = my - A * mx
    if r.random() < .5: return (f"Points $(x_i, y_i)$ : " + ", ".join(f"({x},{y})" for x, y in zip(xs, ys)) + ". Covariance $\\mathrm{Cov}(x, y)$ ?", Z(cov), [Z(cov * 5 / 4), Z(A), Z(-cov) if cov else Z(1)])
    return (f"Points : " + ", ".join(f"({x},{y})" for x, y in zip(xs, ys)) + ". Pente de la droite des moindres carrés de $y$ en $x$ ?", Z(A), [Z(cov), Z(B) if B != A else Z(A + 1), Z(-A) if A else Z(1)])
PLANC = [("ens", "card P(E) = 2^n ; nombre d'applications p → n : n^p ; injections : n!/(n − p)! ; |A ∪ B| = |A| + |B| − |A ∩ B|.", ens, 7),
 ("cpx", "|a + ib| = √(a² + b²) ; arg(re^(iθ)) = θ ; la somme des racines n-ièmes de l'unité (n ≥ 2) est nulle.", cpx, 11),
 ("f1", "DL en 0 : e^x = Σ x^k/k! ; sin x ~ x, ln(1 + x) ~ x, 1 − cos x ~ x²/2.", f1, 14),
 ("f2", "Dérivées partielles : on dérive par rapport à une variable, l'autre étant fixée ; ∇f = (∂f/∂x, ∂f/∂y).", f2, 5),
 ("cpa", "Courbe paramétrée t ↦ (x(t), y(t)) : vecteur vitesse (x'(t), y'(t)) ; (a cos t, b sin t) décrit une ellipse.", cpa, 4),
 ("ied", "Intégration par parties ; y'' + py' + qy = 0 : équation caractéristique r² + pr + q = 0.", ied, 9),
 ("sui", "(1 + a/n)^n → e^a ; récurrence linéaire d'ordre 2 : racines de l'équation caractéristique.", sui, 9),
 ("ssf", "Σ 1/n^α converge ⟺ α > 1 ; Σ q^n = 1/(1 − q) si |q| < 1 ; Σ a^n/n! = e^a.", ssf, 9),
 ("lin", "det, produit, inverse 2×2 (1/det × comatrice transposée), théorème du rang dim E = rg u + dim ker u, det(λA) = λ^n det A.", lin, 25),
 ("gaf", "Plans parallèles ⟺ vecteurs normaux colinéaires ; distance de O au plan ax + by + cz + d = 0 : |d|/√(a² + b² + c²).", gaf, 11),
 ("arp", "pgcd, ppcm, Bézout, inverse modulaire, petit théorème de Fermat, indicatrice d'Euler, reste de P par (X − a) = P(a).", arp, 20),
 ("grp", "Ordre de k̄ dans ℤ/nℤ : n/pgcd(k, n) ; Lagrange : l'ordre d'un sous-groupe divise l'ordre du groupe.", grp, 5),
 ("euc", "Projeté de v sur la droite dirigée par u : (⟨u, v⟩/‖u‖²) u ; ‖u + v‖² = ‖u‖² + 2⟨u, v⟩ + ‖v‖².", euc, 11),
 ("den", "Binôme : (a + b)^n = Σ C(n, k) a^k b^(n−k) ; Σ C(n, k) = 2^n ; surjections par inclusion-exclusion.", den, 7),
 ("pro", "Géométrique G(p) : E = 1/p, V = (1 − p)/p² ; Poisson P(λ) : E = V = λ ; V(aX + bY) = a²V(X) + b²V(Y) + 2ab Cov(X, Y) ; Bayes.", pro, 22),
 ("st1", "Variance = moyenne des carrés − carré de la moyenne.", st1, 2),
 ("st2", "Cov(x, y) = moyenne(xy) − moyenne(x)·moyenne(y) ; pente des moindres carrés a = Cov(x, y)/V(x).", st2, 2)]
for th, h, mk, k in PLANC:
    many(th, h, mk, k, 90000 + sum(map(ord, h)) % 9973)
