# ---------- 1re : programme de spécialité mathématiques de première générale (BO spécial n°1 du 22 janvier 2019)
def Z(x):
    if isinstance(x, Fr): return FR(x)
    if isinstance(x, float): return F(x)
    return M(str(x))
def sg(b): return f"+ {b}" if b >= 0 else f"- {-b}"
def co(a): return {1: "", -1: "-"}.get(a, str(a))
def ZS(q): return FR(Fr(q))[1:-1]
def poly(cs):
    """cs : liste (coef, degré) -> LaTeX"""
    out = ""
    for c, d in cs:
        if c == 0: continue
        v = "" if d == 0 else ("x" if d == 1 else f"x^{{{d}}}")
        cc = ZS(abs(c)) if (abs(c) != 1 or d == 0) else ""
        sgn = ("-" if c < 0 else "") if not out else (" - " if c < 0 else " + ")
        out += sgn + cc + v
    return out or "0"
def e1(r):
    n = r.randint(2, 4); cs = [(r.randint(-9, 9), d) for d in range(n, -1, -1)]
    if cs[0][0] == 0: raise ValueError
    d = [(c * k, k - 1) for c, k in cs if k > 0]
    w1 = [(c * k, k) for c, k in cs if k > 0]; w2 = [(c, k - 1) for c, k in cs if k > 0]; w3 = d + [(cs[-1][0], 0)] if cs[-1][0] else d + [(1, 0)]
    return (pick(r, f"Dérivée de $f(x) = {poly(cs)}$ ?", f"Si $f(x) = {poly(cs)}$, alors $f'(x) = $"), M(poly(d)), [M(poly(w1)), M(poly(w2)), M(poly(w3))])
U = [("\\sqrt{x}", "\\dfrac{1}{2\\sqrt{x}}", ["\\dfrac{1}{\\sqrt{x}}", "2\\sqrt{x}", "\\dfrac{\\sqrt{x}}{2}"]), ("\\dfrac{1}{x}", "-\\dfrac{1}{x^2}", ["\\dfrac{1}{x^2}", "\\ln x", "-\\dfrac{1}{x}"]),
     ("e^{x}", "e^{x}", ["xe^{x-1}", "e^{x-1}", "\\dfrac{e^x}{x}"]), ("x^{n}", "nx^{n-1}", ["x^{n-1}", "nx^{n}", "(n-1)x^{n}"])]
def e2(r):
    a, b, c = r.randint(1, 9), r.randint(-9, 9), r.randint(1, 9); k = r.randint(0, 4)
    if k == 0: return (f"Dérivée de $f(x) = ({a}x {sg(b)})({c}x + 1)$ ?", M(poly([(2 * a * c, 1), (a + b * c, 0)])), [M(poly([(a * c, 0)])), M(poly([(a * c, 1), (a + b * c, 0)])), M(poly([(2 * a * c, 1), (a * c, 0)])) if a * c != a + b * c else M(poly([(2 * a * c, 1)]))])
    if k == 1: return (f"Dérivée de $f(x) = \\dfrac{{1}}{{{a}x {sg(b)}}}$ ?", M(f"-\\dfrac{{{a}}}{{({a}x {sg(b)})^2}}".replace("{1x", "{x").replace("(1x", "(x")), [M(f"\\dfrac{{{a}}}{{({a}x {sg(b)})^2}}"), M(f"-\\dfrac{{1}}{{({a}x {sg(b)})^2}}"), M(f"\\dfrac{{1}}{{{a}}}")])
    if k == 2: return (f"Dérivée de $f(x) = {a}\\sqrt{{x}}$ (pour $x > 0$) ?", M(f"\\dfrac{{{a}}}{{2\\sqrt{{x}}}}"), [M(f"\\dfrac{{{a}}}{{\\sqrt{{x}}}}"), M(f"{2*a}\\sqrt{{x}}"), M(f"\\dfrac{{1}}{{{2*a}\\sqrt{{x}}}}")])
    if k == 3: return (f"Dérivée de $f(x) = x^{{{a+1}}} {sg(b)}x$ ?", M(f"{a+1}x^{{{a}}} {sg(b)}".replace("x^{1}", "x")), [M(f"x^{{{a}}} {sg(b)}".replace("x^{1}", "x")), M(f"{a+1}x^{{{a+1}}} {sg(b)}"), M(f"{a}x^{{{a+1}}}")])
    st, ans, w = r.choice(U)
    return (f"La dérivée de $x \\mapsto {st}$ est :", M(ans), [M(x) for x in w])
def e3(r):
    a, b, c = r.randint(-3, 3), r.randint(-6, 6), r.randint(-9, 9); x0 = r.randint(-3, 3)
    if a == 0: raise ValueError
    f0 = a * x0 * x0 + b * x0 + c; d0 = 2 * a * x0 + b; k = r.randint(0, 1)
    fx = poly([(a, 2), (b, 1), (c, 0)])
    if k == 0: return (f"$f(x) = {fx}$. Nombre dérivé $f'({x0})$ ?", Z(d0), [Z(t) for t in {f0, a * x0 + b, d0 + 2 * a, 2 * a + b} - {d0}])
    p = f0 - d0 * x0
    return (f"$f(x) = {fx}$. Tangente à la courbe au point d'abscisse ${x0}$ ?", M(f"y = {poly([(d0, 1), (p, 0)])}"), [M(f"y = {poly([(f0, 1), (d0, 0)])}"), M(f"y = {poly([(d0, 1), (f0, 0)])}") if f0 != p else M(f"y = {poly([(d0, 1), (p + 1, 0)])}"), M(f"y = {poly([(-d0, 1), (p, 0)])}") if d0 else M(f"y = {poly([(1, 1), (p, 0)])}")])
def e4(r):
    a, b = r.choice([x for x in range(-6, 7) if x]), r.randint(-9, 9); x0 = Fr(-b, a)
    k = r.randint(0, 1)
    if k == 0: return (f"$f'(x) = {co(a)}x {sg(b)}$. Sur quel intervalle $f$ est-elle croissante ?", M(f"[{ZS(x0)}\\,;\\,+\\infty[" if a > 0 else f"]-\\infty\\,;\\,{ZS(x0)}]"), [M(f"]-\\infty\\,;\\,{ZS(x0)}]" if a > 0 else f"[{ZS(x0)}\\,;\\,+\\infty["), M(f"[{ZS(-x0)}\\,;\\,+\\infty[") if x0 else M("[1\\,;\\,+\\infty["), M("\\mathbb{R}")])
    return (f"$f'(x) = {co(a)}x {sg(b)}$. En $x = {ZS(x0)}$, $f$ admet :", "un minimum" if a > 0 else "un maximum", ["un maximum" if a > 0 else "un minimum", "ni maximum ni minimum", "une valeur interdite"])
def e5(r):
    a, b = r.randint(-9, 9), r.randint(-9, 9); k = r.randint(0, 4)
    if k == 0: return (f"$e^{{{a}}} \\times e^{{{b}}} = $", M(f"e^{{{a+b}}}"), [M(f"e^{{{a*b}}}") if a * b != a + b else M(f"e^{{{a+b+1}}}"), M(f"e^{{{a-b}}}") if a - b != a + b else M(f"2e^{{{a+b}}}"), M(f"2e^{{{a+b}}}")])
    if k == 1: return (f"$\\dfrac{{e^{{{a}}}}}{{e^{{{b}}}}} = $", M(f"e^{{{a-b}}}"), [M(f"e^{{{a+b}}}") if a + b != a - b else M(f"e^{{{a-b+1}}}"), M(f"e^{{{ZS(Fr(a, b))}}}") if b and Fr(a, b) != a - b else M("1"), M(f"e^{{{b-a}}}") if b != a else M("0")])
    if k == 2: return (f"$(e^{{{a}}})^{{{abs(b)+2}}} = $", M(f"e^{{{a*(abs(b)+2)}}}"), [M(f"e^{{{a+abs(b)+2}}}"), M(f"e^{{{a**2}}}") if a * a != a * (abs(b) + 2) else M(f"e^{{{a}}}"), M(f"{abs(b)+2}e^{{{a}}}")])
    if k == 3: return (f"$e^{{-{abs(a)+1}}} = $", M(f"\\dfrac{{1}}{{e^{{{abs(a)+1}}}}}"), [M(f"-e^{{{abs(a)+1}}}"), M(f"\\dfrac{{-1}}{{e^{{{abs(a)+1}}}}}"), M(f"e^{{\\frac{{1}}{{{abs(a)+1}}}}}")])
    c = r.randint(-9, 9)
    return (f"Les solutions de $e^{{x}} = e^{{{c}}}$ sont :", M(str(c)), [M(str(-c)) if c else M("1"), M(f"e^{{{c}}}"), "aucune solution"])
def e6(r):
    a, b, c = r.choice([x for x in range(-6, 7) if x]), r.randint(-9, 9), r.randint(1, 9); k = r.randint(0, 2)
    if k == 0: return (f"Dérivée de $f(x) = e^{{{co(a)}x {sg(b)}}}$ ?", M(f"{co(a)}e^{{{co(a)}x {sg(b)}}}"), [M(f"e^{{{co(a)}x {sg(b)}}}"), M(f"({co(a)}x {sg(b)})e^{{{co(a)}x {sg(b)} - 1}}"), M(f"{co(a) or 1}xe^{{{co(a)}x {sg(b)}}}")])
    if k == 1: return (f"Dérivée de $f(x) = {c}e^{{x}} {sg(b)}x$ ?", M(f"{c}e^{{x}} {sg(b)}"), [M(f"{c}e^{{x}}"), M(f"{c}xe^{{x-1}} {sg(b)}"), M(f"e^{{x}} {sg(b)}")])
    return (f"La fonction $x \\mapsto {c}e^{{x}}$ est :", "strictement croissante sur $\\mathbb{R}$", ["strictement décroissante sur $\\mathbb{R}$", "croissante puis décroissante", "négative pour $x < 0$"]) if r.random() < .5 else (f"La fonction $x \\mapsto e^{{-{c}x}}$ est :", "strictement décroissante sur $\\mathbb{R}$", ["strictement croissante sur $\\mathbb{R}$", "négative", "constante"])
ANG = [(0, "0", "1", "0"), (30, "\\dfrac{\\pi}{6}", "\\dfrac{\\sqrt{3}}{2}", "\\dfrac{1}{2}"), (45, "\\dfrac{\\pi}{4}", "\\dfrac{\\sqrt{2}}{2}", "\\dfrac{\\sqrt{2}}{2}"), (60, "\\dfrac{\\pi}{3}", "\\dfrac{1}{2}", "\\dfrac{\\sqrt{3}}{2}"),
       (90, "\\dfrac{\\pi}{2}", "0", "1"), (120, "\\dfrac{2\\pi}{3}", "-\\dfrac{1}{2}", "\\dfrac{\\sqrt{3}}{2}"), (135, "\\dfrac{3\\pi}{4}", "-\\dfrac{\\sqrt{2}}{2}", "\\dfrac{\\sqrt{2}}{2}"), (150, "\\dfrac{5\\pi}{6}", "-\\dfrac{\\sqrt{3}}{2}", "\\dfrac{1}{2}"),
       (180, "\\pi", "-1", "0"), (210, "\\dfrac{7\\pi}{6}", "-\\dfrac{\\sqrt{3}}{2}", "-\\dfrac{1}{2}"), (240, "\\dfrac{4\\pi}{3}", "-\\dfrac{1}{2}", "-\\dfrac{\\sqrt{3}}{2}"), (270, "\\dfrac{3\\pi}{2}", "0", "-1"),
       (300, "\\dfrac{5\\pi}{3}", "\\dfrac{1}{2}", "-\\dfrac{\\sqrt{3}}{2}"), (315, "\\dfrac{7\\pi}{4}", "\\dfrac{\\sqrt{2}}{2}", "-\\dfrac{\\sqrt{2}}{2}"), (330, "\\dfrac{11\\pi}{6}", "\\dfrac{\\sqrt{3}}{2}", "-\\dfrac{1}{2}"),
       (-30, "-\\dfrac{\\pi}{6}", "\\dfrac{\\sqrt{3}}{2}", "-\\dfrac{1}{2}"), (-60, "-\\dfrac{\\pi}{3}", "\\dfrac{1}{2}", "-\\dfrac{\\sqrt{3}}{2}"), (-90, "-\\dfrac{\\pi}{2}", "0", "-1"), (-45, "-\\dfrac{\\pi}{4}", "\\dfrac{\\sqrt{2}}{2}", "-\\dfrac{\\sqrt{2}}{2}")]
VALS = ["0", "1", "-1", "\\dfrac{1}{2}", "-\\dfrac{1}{2}", "\\dfrac{\\sqrt{2}}{2}", "-\\dfrac{\\sqrt{2}}{2}", "\\dfrac{\\sqrt{3}}{2}", "-\\dfrac{\\sqrt{3}}{2}"]
def e7(r):
    d, rad, c, s = r.choice(ANG); fn = r.choice(["cos", "sin"]); v = c if fn == "cos" else s
    w = [x for x in VALS if x != v]; r.shuffle(w)
    other = s if fn == "cos" else c
    w = ([other] if other != v else []) + [x for x in w if x != other]
    return (f"$\\{fn}\\left({rad}\\right) = $", M(v), [M(x) for x in w[:3]])
def RAD(q):
    q = Fr(q)
    if q == 0: return "0"
    n, d = abs(q.numerator), q.denominator
    num = "\\pi" if n == 1 else f"{n}\\pi"
    s_ = "-" if q < 0 else ""
    return s_ + (num if d == 1 else f"\\dfrac{{{num}}}{{{d}}}")
def e8(r):
    d = r.choice([x for x in range(-360, 721, 15) if x]); q = Fr(d, 180); k = r.randint(0, 1)
    if k == 0: return (f"${d}°$ en radians :", M(RAD(q)), [M(RAD(q * 2)), M(RAD(-q)), M(RAD(Fr(180, d)) if d not in (180,) else RAD(Fr(1, 2)))])
    return (f"${RAD(q)}$ radians en degrés :", M(f"{d}°"), [M(f"{-d}°"), M(f"{d*2}°"), M(f"{d//2}°") if d % 2 == 0 and d // 2 != -d else M(f"{d+30}°")])
TR = [("\\cos(-x)", "\\cos x", ["-\\cos x", "\\sin x", "-\\sin x"]), ("\\sin(-x)", "-\\sin x", ["\\sin x", "\\cos x", "-\\cos x"]), ("\\cos(\\pi - x)", "-\\cos x", ["\\cos x", "\\sin x", "-\\sin x"]),
      ("\\sin(\\pi - x)", "\\sin x", ["-\\sin x", "\\cos x", "-\\cos x"]), ("\\cos(\\pi + x)", "-\\cos x", ["\\cos x", "-\\sin x", "\\sin x"]), ("\\sin(\\pi + x)", "-\\sin x", ["\\sin x", "\\cos x", "-\\cos x"]),
      ("\\cos\\left(\\dfrac{\\pi}{2} - x\\right)", "\\sin x", ["\\cos x", "-\\sin x", "-\\cos x"]), ("\\sin\\left(\\dfrac{\\pi}{2} - x\\right)", "\\cos x", ["\\sin x", "-\\cos x", "-\\sin x"]),
      ("\\cos^2 x + \\sin^2 x", "1", ["0", "2", "\\cos 2x"]), ("\\cos(x + 2\\pi)", "\\cos x", ["-\\cos x", "\\sin x", "\\cos x + 1"]), ("\\sin(x + 2\\pi)", "\\sin x", ["-\\sin x", "\\cos x", "\\sin x + 1"]),
      ("\\cos\\left(\\dfrac{\\pi}{2} + x\\right)", "-\\sin x", ["\\sin x", "\\cos x", "-\\cos x"]), ("\\sin\\left(\\dfrac{\\pi}{2} + x\\right)", "\\cos x", ["-\\cos x", "\\sin x", "-\\sin x"])]
def e9(r):
    k = r.randint(0, 2)
    if k == 0:
        st, a, w = r.choice(TR); return (f"Pour tout réel $x$, ${st} = $", M(a), [M(x) for x in w])
    if k == 1:
        n = r.randint(1, 30); b = r.choice([1, 2, 3, 4, 5, 6]); m = r.choice([6, 4, 3])
        tot = Fr(b, m) + 2 * n
        return (f"Mesure principale (dans $]-\\pi\\,;\\,\\pi]$) de $\\dfrac{{{tot.numerator}\\pi}}{{{tot.denominator}}}$ ?" if tot.denominator > 1 else "", M(f"\\dfrac{{{Fr(b,m).numerator}\\pi}}{{{Fr(b,m).denominator}}}".replace("{1\\pi}", "{\\pi}")) if Fr(b, m) <= 1 and Fr(b, m).denominator > 1 else (_ for _ in ()).throw(ValueError), [M(f"\\dfrac{{{(Fr(b,m)+1).numerator}\\pi}}{{{(Fr(b,m)+1).denominator}}}"), M(f"-\\dfrac{{{Fr(b,m).numerator}\\pi}}{{{Fr(b,m).denominator}}}".replace("{1\\pi}", "{\\pi}")), M(f"{2*n}\\pi")])
    c = Fr(r.choice([1, 2, 3, 4, 5, 6, 7, 8, 9]), 10) * r.choice([1, -1])
    return (f"Si $\\cos x = {ZS(c)}$, alors $\\sin^2 x = $", M(ZS(1 - c * c)), [M(ZS(1 - c)), M(ZS(c * c)), M(ZS(1 + c * c))])
def f1(r):
    a, b, c = r.choice([x for x in range(-5, 6) if x]), r.randint(-9, 9), r.randint(-9, 9); D = b * b - 4 * a * c
    k = r.randint(0, 1); p = poly([(a, 2), (b, 1), (c, 0)])
    if k == 0: return (f"Discriminant de ${p}$ ?", M(str(D)), [M(str(t)) for t in {b * b + 4 * a * c, b - 4 * a * c, -D if D else 4} - {D}])
    return (f"Combien de racines réelles a ${p}$ ?", "deux" if D > 0 else ("une seule" if D == 0 else "aucune"), [x for x in ["deux", "une seule", "aucune", "une infinité"] if x != ("deux" if D > 0 else ("une seule" if D == 0 else "aucune"))])
def f2(r):
    a = r.choice([1, 1, 2, -1, 3]); x1, x2 = r.sample(range(-9, 10), 2)
    p = poly([(a, 2), (-a * (x1 + x2), 1), (a * x1 * x2, 0)])
    k = r.randint(0, 1); s = sorted((x1, x2))
    if k == 0: return (f"Racines de ${p}$ ?", M(f"{s[0]} \\text{{ et }} {s[1]}"), [M(f"{-s[1]} \\text{{ et }} {-s[0]}"), M(f"{s[0]} \\text{{ et }} {-s[1]}") if s[1] != 0 else M(f"{s[0]+1} \\text{{ et }} {s[1]}"), M(f"{x1+x2} \\text{{ et }} {x1*x2}") if {x1 + x2, x1 * x2} != set(s) else M(f"{s[0]-1} \\text{{ et }} {s[1]+1}")])
    return (f"Forme factorisée de ${p}$ ?", M(f"{co(a)}(x {sg(-x1)})(x {sg(-x2)})".replace("+ 0", "").replace("- 0", "")), [M(f"{co(a)}(x {sg(x1)})(x {sg(x2)})".replace("+ 0", "").replace("- 0", "")), M(f"(x {sg(-x1)})(x {sg(-x2)})") if a != 1 else M(f"2(x {sg(-x1)})(x {sg(-x2)})"), M(f"{co(a)}(x {sg(-x1-x2)})(x {sg(-x1*x2)})")])
def f3(r):
    a, al, be = r.choice([x for x in range(-4, 5) if x]), r.randint(-6, 6), r.randint(-9, 9)
    p = poly([(a, 2), (-2 * a * al, 1), (a * al * al + be, 0)])
    k = r.randint(0, 1)
    if k == 0: return (f"Coordonnées du sommet de la parabole d'équation $y = {p}$ ?", M(f"({al}\\,;\\,{be})"), [M(f"({-al}\\,;\\,{be})"), M(f"({be}\\,;\\,{al})") if be != al else M(f"({al}\\,;\\,{-be})"), M(f"({al}\\,;\\,{a*al*al+be})") if a * al * al != 0 else M(f"({al+1}\\,;\\,{be})")])
    return (f"Forme canonique de ${p}$ ?", M(f"{co(a)}(x {sg(-al)})^2 {sg(be)}".replace("(x + 0)", "x").replace("(x - 0)", "x")), [M(f"{co(a)}(x {sg(al)})^2 {sg(be)}".replace("(x + 0)", "x").replace("(x - 0)", "x")), M(f"{co(a)}(x {sg(-al)})^2 {sg(-be)}".replace("(x + 0)", "x").replace("(x - 0)", "x")), M(f"(x {sg(-al)})^2 {sg(be)}".replace("(x + 0)", "x").replace("(x - 0)", "x")) if a != 1 else M(f"2(x {sg(-al)})^2 {sg(be)}")])
def f4(r):
    a = r.choice([1, -1, 2, -2]); x1, x2 = sorted(r.sample(range(-8, 9), 2))
    p = poly([(a, 2), (-a * (x1 + x2), 1), (a * x1 * x2, 0)])
    inner = f"]{x1}\\,;\\,{x2}["; outer = f"]-\\infty\\,;\\,{x1}[ \\cup ]{x2}\\,;\\,+\\infty["
    pos = outer if a > 0 else inner; neg = inner if a > 0 else outer
    if r.random() < .5: return (f"${p} > 0$ pour $x \\in$ :", M(pos), [M(neg), M(f"]{-x2}\\,;\\,{-x1}["), M("\\mathbb{R}")])
    return (f"${p} < 0$ pour $x \\in$ :", M(neg), [M(pos), M(f"]{-x2}\\,;\\,{-x1}["), M("\\varnothing")])
def f5(r):
    u0, rr, n = r.randint(-20, 20), r.choice([x for x in range(-9, 10) if x]), r.randint(3, 50); k = r.randint(0, 2)
    if k == 0: return (f"$(u_n)$ arithmétique, $u_0 = {u0}$, raison ${rr}$. $u_{{{n}}} = $", M(str(u0 + n * rr)), [M(str(t)) for t in {u0 + (n - 1) * rr, u0 * rr**1 + n, u0 + (n + 1) * rr} - {u0 + n * rr}])
    if k == 1:
        p = r.randint(1, 9); return (f"$(u_n)$ arithmétique, $u_{{{p}}} = {u0}$ et $u_{{{p+n}}} = {u0+n*rr}$. Raison ?", M(str(rr)), [M(str(t)) for t in {n * rr, -rr, rr + 1, (u0 + n * rr) // max(n, 1) if (u0 + n * rr) // max(n, 1) != rr else rr + 2} - {rr}])
    return (f"$u_n = {u0} {sg(rr)}n$. La suite $(u_n)$ est :", f"arithmétique de raison ${rr}$", [f"arithmétique de raison ${u0}$" if u0 != rr else "géométrique", f"géométrique de raison ${rr}$", f"arithmétique de raison ${-rr}$"])
def f6(r):
    u0, q, n = r.choice([1, 2, 3, 5, -1, -2, 4, 10]), r.choice([2, 3, -2, Fr(1, 2), -1, 5, 10]), r.randint(2, 6); k = r.randint(0, 2)
    if k == 0: return (f"$(v_n)$ géométrique, $v_0 = {u0}$, raison ${ZS(q)}$. $v_{{{n}}} = $", Z(u0 * q**n), [Z(t) for t in {u0 * q**(n - 1), u0 + n * q, u0 * q * n} - {u0 * q**n}])
    if k == 1: return (f"$(v_n)$ géométrique avec $v_{{{n}}} = {ZS(u0*q**n)}$ et $v_{{{n+1}}} = {ZS(u0*q**(n+1))}$. Raison ?", Z(q), [Z(t) for t in {u0 * q**(n + 1) - u0 * q**n, 1 / q, -q} - {q}])
    return (f"$v_n = {u0} \\times {('(' + ZS(q) + ')') if q < 0 or Fr(q).denominator > 1 else ZS(q)}^{{n}}$. La suite est :", f"géométrique de raison ${ZS(q)}$", [f"géométrique de raison ${u0}$" if u0 != q else "arithmétique", f"arithmétique de raison ${ZS(q)}$", f"géométrique de raison ${ZS(-q)}$"])
def f7(r):
    k = r.randint(0, 2); n = r.randint(5, 100)
    if k == 0: return (f"$1 + 2 + 3 + \\cdots + {n} = $", M(f(n * (n + 1) // 2)), [M(f(n * n // 2)), M(f(n * (n - 1) // 2)), M(f(n * (n + 1)))])
    if k == 1:
        q, m = r.choice([2, 3]), r.randint(3, 10); S = (q**(m + 1) - 1) // (q - 1)
        return (f"$1 + {q} + {q}^2 + \\cdots + {q}^{{{m}}} = $", M(f(S)), [M(f(q**(m + 1))), M(f(q**m - 1)), M(f(S - 1))])
    a, rr, m = r.randint(-10, 10), r.randint(1, 9), r.randint(5, 30)
    S = (m + 1) * (2 * a + m * rr) // 2
    return (f"$(u_n)$ arithmétique, $u_0 = {a}$, raison ${rr}$. $u_0 + u_1 + \\cdots + u_{{{m}}} = $", M(f(S)), [M(f(m * (2 * a + m * rr) // 2)), M(f((m + 1) * (a + m * rr))), M(f(S + rr))])
def f8(r):
    k = r.randint(0, 2); a = r.randint(-9, 9); b = r.choice([x for x in range(-9, 10) if x])
    if k == 0: return (f"$u_n = {a} {sg(b)}n$. La suite est :", "croissante" if b > 0 else "décroissante", ["décroissante" if b > 0 else "croissante", "constante", "ni croissante ni décroissante"])
    if k == 1:
        q = r.choice([2, 3, Fr(1, 2), Fr(1, 3), 5]); u0 = r.choice([1, 2, 4, -1, -3])
        inc = (q > 1) == (u0 > 0)
        return (f"$v_n = {u0} \\times ({ZS(q)})^n$. La suite est :", "croissante" if inc else "décroissante", ["décroissante" if inc else "croissante", "constante", "alternée"])
    c = r.randint(1, 9)
    return (f"$u_{{n+1}} - u_n = {c}n^2 + {r.randint(1,9)}$ pour tout $n$. La suite est :", "croissante", ["décroissante", "constante", "on ne peut pas savoir"])
def g1(r):
    a, b, c, d = [r.randint(-9, 9) for _ in range(4)]
    return (f"$\\vec u({a}\\,;\\,{b})\\cdot\\vec v({c}\\,;\\,{d}) = $", M(str(a * c + b * d)), [M(str(t)) for t in {a * d - b * c, a * c - b * d, a * b + c * d, (a + c) * (b + d)} - {a * c + b * d}])
def g2(r):
    k = r.randint(0, 2); a, b = r.randint(1, 10), r.randint(1, 10)
    if k == 0:
        d, rad, c, s = r.choice(ANG[1:9]); cv = {"\\dfrac{\\sqrt{3}}{2}": None, "\\dfrac{1}{2}": Fr(1, 2), "0": 0, "-\\dfrac{1}{2}": Fr(-1, 2), "-1": -1, "1": 1}.get(c)
        if cv is None: raise ValueError
        v = a * b * cv
        return (f"$\\|\\vec u\\| = {a}$, $\\|\\vec v\\| = {b}$, angle $({d}°)$. $\\vec u \\cdot \\vec v = $", Z(v), [Z(t) for t in {a * b, -v if v else 1, a + b} - {v}])
    if k == 1:
        x, y = r.randint(-9, 9), r.randint(-9, 9); n2 = x * x + y * y; s = int(n2**.5)
        return (f"Norme de $\\vec u({x}\\,;\\,{y})$ ?", M(str(s)) if s * s == n2 else M(f"\\sqrt{{{n2}}}"), [M(str(abs(x) + abs(y))), M(str(n2)), M(f"\\sqrt{{{abs(x*x-y*y)}}}") if x * x != y * y else M(f"\\sqrt{{{n2+2}}}")])
    x, y = r.randint(-9, 9), r.randint(-9, 9); m = r.randint(-5, 5)
    ok = r.random() < .5
    z, t = (-y * m, x * m) if ok else (y + 1, x)
    if (z, t) == (0, 0): raise ValueError
    return (f"$\\vec u({x}\\,;\\,{y})$ et $\\vec v({z}\\,;\\,{t})$ sont-ils orthogonaux ?", "oui" if x * z + y * t == 0 else "non", ["non" if x * z + y * t == 0 else "oui", "seulement s'ils ont même norme", "on ne peut pas savoir"])
def g3(r):
    a, b, R = r.randint(-9, 9), r.randint(-9, 9), r.randint(1, 9); k = r.randint(0, 1)
    def sq(v, c): return f"({v} {sg(-c)})^2" if c else f"{v}^2"
    if k == 0: return (f"Cercle de centre $\\Omega({a}\\,;\\,{b})$ et de rayon ${R}$ : son équation est", M(f"{sq('x', a)} + {sq('y', b)} = {R*R}"), [M(f"{sq('x', -a)} + {sq('y', -b)} = {R*R}") if (a, b) != (0, 0) else M(f"x^2 + y^2 = {R}"), M(f"{sq('x', a)} + {sq('y', b)} = {R}"), M(f"{sq('x', b)} + {sq('y', a)} = {R*R}") if a != b else M(f"{sq('x', a)} - {sq('y', b)} = {R*R}")])
    return (f"Centre et rayon du cercle ${sq('x', a)} + {sq('y', b)} = {R*R}$ ?", f"$\\Omega({a}\\,;\\,{b})$, $R = {R}$", [f"$\\Omega({-a}\\,;\\,{-b})$, $R = {R}$" if (a, b) != (0, 0) else f"$\\Omega(1\\,;\\,1)$, $R = {R}$", f"$\\Omega({a}\\,;\\,{b})$, $R = {R*R}$", f"$\\Omega({b}\\,;\\,{a})$, $R = {R}$" if a != b else f"$\\Omega({a}\\,;\\,{b})$, $R = {2*R}$"])
def g4(r):
    a, b, c = r.choice([x for x in range(-9, 10) if x]), r.randint(-9, 9), r.randint(-9, 9); k = r.randint(0, 1)
    eq = f"{co(a)}x {sg(b)}y {sg(c)} = 0".replace("+ 0y ", "").replace("- 0y ", "")
    if k == 0: return (f"Un vecteur normal à la droite ${eq}$ est :", M(f"\\vec n({a}\\,;\\,{b})"), [M(f"\\vec n({-b}\\,;\\,{a})") if (-b, a) != (a, b) else M(f"\\vec n({a}\\,;\\,{c})"), M(f"\\vec n({b}\\,;\\,{a})") if b != a else M(f"\\vec n({a}\\,;\\,{-c})"), M(f"\\vec n({a}\\,;\\,{c})") if c != b else M(f"\\vec n({b+1}\\,;\\,{a})")])
    x0, y0 = r.randint(-5, 5), r.randint(-5, 5); cc = -(a * x0 + b * y0)
    return (f"Droite passant par $A({x0}\\,;\\,{y0})$ de vecteur normal $\\vec n({a}\\,;\\,{b})$ ?", M(f"{co(a)}x {sg(b)}y {sg(cc)} = 0".replace("+ 0y ", "").replace("- 0y ", "")), [M(f"{co(a)}x {sg(b)}y {sg(-cc)} = 0".replace("+ 0y ", "").replace("- 0y ", "")) if cc else M(f"{co(a)}x {sg(b)}y + 1 = 0"), M(f"{co(-b)}x {sg(a)}y {sg(-(-b*x0+a*y0))} = 0".replace("+ 0y ", "").replace("- 0y ", "")) if b else M(f"y {sg(-y0)} = 0"), M(f"{co(x0) if x0 else 1}x {sg(y0)}y {sg(cc)} = 0")])
def h1(r):
    pa, pab = Fr(r.randint(2, 9), 10), Fr(r.randint(1, 9), 10)
    pab = pa * Fr(r.randint(1, 9), 10)
    k = r.randint(0, 1)
    if k == 0: return (f"$P(A) = {f(float(pa))}$ et $P(A \\cap B) = {f(float(pab))}$. $P_A(B) = $", M(f(float(pab / pa))), [M(f(float(pab * pa))), M(f(float(pa - pab))), M(f(float(pab / pa) + 0.1)) if pab / pa < 0.9 else M("0{,}5")])
    pb_a = pab / pa
    return (f"$P(A) = {f(float(pa))}$ et $P_A(B) = {f(float(pb_a))}$. $P(A \\cap B) = $", M(f(float(pab))), [M(f(float(pa + pb_a))) if pa + pb_a <= 1 else M(f(float(pa))), M(f(float(pb_a / pa))) if pb_a / pa <= 1 else M(f(float(pb_a))), M(f(float(1 - pab)))])
def h2(r):
    pa = Fr(r.randint(1, 9), 10); pba, pbna = Fr(r.randint(1, 9), 10), Fr(r.randint(1, 9), 10)
    pb = pa * pba + (1 - pa) * pbna
    ctx = pick(r, "Un test", "Une machine", "Un élève")
    return (f"Arbre : $P(A) = {f(float(pa))}$, $P_A(B) = {f(float(pba))}$, $P_{{\\overline{{A}}}}(B) = {f(float(pbna))}$. $P(B) = $", M(f(float(pb))), [M(f(float(pba + pbna) if pba + pbna <= 1 else float(pa * pba))), M(f(float(pa * pba))) if pa * pba != pb else M(f(float(pb) + 0.1)), M(f(float((pba + pbna) / 2))) if (pba + pbna) / 2 != pb else M(f(float(pb) + 0.05))])
def h3(r):
    pa, pb = Fr(r.randint(1, 9), 10), Fr(r.randint(1, 9), 10); ind = r.random() < .5
    pab = pa * pb if ind else pa * pb + Fr(r.choice([1, -1]), 100) * r.randint(1, 3)
    if pab < 0 or pab > min(pa, pb): raise ValueError
    return (f"$P(A) = {f(float(pa))}$, $P(B) = {f(float(pb))}$, $P(A \\cap B) = {f(float(pab))}$. A et B sont-ils indépendants ?", "oui" if ind else "non", ["non" if ind else "oui", "seulement si $P(A) = P(B)$", "on ne peut pas savoir"])
def h4(r):
    xs = sorted(r.sample(range(-10, 21), 3)); ps = r.choice([(Fr(1, 2), Fr(1, 4), Fr(1, 4)), (Fr(1, 5), Fr(3, 10), Fr(1, 2)), (Fr(1, 3), Fr(1, 3), Fr(1, 3)), (Fr(1, 10), Fr(2, 5), Fr(1, 2)), (Fr(3, 5), Fr(1, 5), Fr(1, 5))])
    E = sum(x * p for x, p in zip(xs, ps))
    tab = " ; ".join(f"$P(X = {x}) = {ZS(p)}$" for x, p in zip(xs, ps))
    return (pick(r, f"Loi de $X$ : {tab}. $E(X) = $", f"Gain $X$ à un jeu de kermesse : {tab}. Espérance ?"), Z(E), [Z(t) for t in {Fr(sum(xs), 3), E + 1, sum(xs)} - {E}])
def h5(r):
    ps = [Fr(r.randint(1, 4), 10) for _ in range(3)]
    if sum(ps) >= 1: raise ValueError
    last = 1 - sum(ps); xs = sorted(r.sample(range(0, 10), 4))
    tab = " ; ".join(f"$P(X = {x}) = {f(float(p))}$" for x, p in zip(xs, ps))
    return (f"{tab}. Que vaut $P(X = {xs[3]})$ ?", M(f(float(last))), [M(f(float(sum(ps)))), M(f(float(last) + 0.1)), M(f(float(ps[0])) if ps[0] != last else "0{,}05")])
def au1(r):
    k = r.randint(0, 5); a, b = r.randint(2, 9), r.randint(2, 9)
    if k == 0: return (f"$\\dfrac{{{a}}}{{{b}}} - 1 = $", FR(Fr(a, b) - 1), [fr(a - 1, b - 1) if b > 1 and Fr(a - 1, b - 1) != Fr(a, b) - 1 else fr(1, b), fr(a - 1, b) if Fr(a - 1, b) != Fr(a, b) - 1 else fr(a, b), FR(Fr(b - a, b)) if Fr(b - a, b) != Fr(a, b) - 1 else fr(1, b + 1)])
    if k == 1:
        p = r.choice([5, 10, 20, 25, 50]); return (f"Augmenter de {p} % puis diminuer de {p} % revient à multiplier par :", M(f(round((1 + p / 100) * (1 - p / 100), 4))), [M("1"), M(f(1 + p / 100)), M(f(round(1 - (p / 100)**2 * 2, 4)))])
    if k == 2: return (f"$({a}x)^2 = $", M(f"{a*a}x^2"), [M(f"{a}x^2"), M(f"{2*a}x^2"), M(f"{a*a}x")])
    if k == 3: return (f"Développe $(x + {a})^2$.", M(f"x^2 + {2*a}x + {a*a}"), [M(f"x^2 + {a*a}"), M(f"x^2 + {a}x + {a*a}"), M(f"x^2 + {2*a}x + {2*a}")])
    if k == 4: return (f"$\\dfrac{{x^{{{a+b}}}}}{{x^{{{b}}}}} = $", M(f"x^{{{a}}}"), [M(f"x^{{{a+2*b}}}"), M(f"x^{{{Fr(a+b, b)}}}") if Fr(a + b, b).denominator == 1 and a + b != a * b else M(f"x^{{{a*b}}}"), M(f"x^{{{a+1}}}")])
    return (f"Le coefficient directeur de la droite $y = {a}x - {b}$ est :", M(str(a)), [M(str(-b)), M(str(b)), M(str(-a))])
LG1 = [("« $x > 2$ » est une condition … pour « $x > 1$ ».", "suffisante", ["nécessaire mais pas suffisante", "ni nécessaire ni suffisante", "contradictoire"]),
       ("« $x > 1$ » est une condition … pour « $x > 2$ ».", "nécessaire mais pas suffisante", ["suffisante", "ni nécessaire ni suffisante", "équivalente"]),
       ("La négation de « pour tout $n$, $u_n > 0$ » est :", "« il existe $n$ tel que $u_n \\leq 0$ »", ["« pour tout $n$, $u_n \\leq 0$ »", "« il existe $n$ tel que $u_n > 0$ »", "« pour tout $n$, $u_n < 0$ »"]),
       ("La négation de « il existe $x$ tel que $f(x) = 0$ » est :", "« pour tout $x$, $f(x) \\neq 0$ »", ["« il existe $x$ tel que $f(x) \\neq 0$ »", "« pour tout $x$, $f(x) = 0$ »", "« $f(0) \\neq 0$ »"]),
       ("« $\\Delta > 0$ » équivaut, pour un trinôme, à :", "« le trinôme a deux racines distinctes »", ["« le trinôme est positif »", "« le trinôme a une racine double »", "« la parabole est tournée vers le haut »"]),
       ("« $f'(x) > 0$ sur $I$ » implique :", "« $f$ est strictement croissante sur $I$ »", ["« $f$ est positive sur $I$ »", "« $f$ est décroissante sur $I$ »", "« $f$ s'annule sur $I$ »"]),
       ("« $f$ est croissante » implique-t-il « $f$ est positive » ?", "non (contre-exemple : $f(x) = x$ sur $\\mathbb{R}$)", ["oui", "oui si $f$ est dérivable", "non car $f$ peut être constante"]),
       ("« $n^2$ est pair » équivaut à :", "« $n$ est pair »", ["« $n$ est impair »", "« $n$ est multiple de 4 »", "« $n^2$ est multiple de 4 » seulement si $n$ impair"]),
       ("Raisonnement par l'absurde : on suppose :", "le contraire de ce que l'on veut démontrer", ["ce que l'on veut démontrer", "la réciproque", "un cas particulier"]),
       ("$A \\Rightarrow B$ est fausse lorsque :", "A est vraie et B est fausse", ["A est fausse et B vraie", "A et B sont fausses", "A et B sont vraies"]),
       ("« Pour tout $x \\in \\mathbb{R}$, $e^x > 0$ » est :", "vraie", ["fausse pour $x < 0$", "fausse pour $x = 0$", "vraie seulement pour $x > 0$"]),
       ("« Il existe $x$ réel tel que $x^2 + 1 = 0$ » est :", "fausse", ["vraie pour $x = -1$", "vraie pour $x = 1$", "vraie pour $x = 0$"]),
       ("La contraposée de « si $u_n$ converge alors $(u_n)$ est bornée » est :", "« si $(u_n)$ n'est pas bornée alors elle ne converge pas »", ["« si $(u_n)$ est bornée alors elle converge »", "« si $(u_n)$ ne converge pas alors elle n'est pas bornée »", "« $(u_n)$ converge et n'est pas bornée »"]),
       ("« $x^2 > 4$ » équivaut à :", "« $x < -2$ ou $x > 2$ »", ["« $x > 2$ »", "« $-2 < x < 2$ »", "« $x > 4$ »"]),
       ("« $ab = 0$ » équivaut à :", "« $a = 0$ ou $b = 0$ »", ["« $a = 0$ et $b = 0$ »", "« $a = b$ »", "« $a = -b$ »"]),
       ("Un contre-exemple à « tout trinôme a deux racines » est :", "$x^2 + 1$", ["$x^2 - 1$", "$x^2 - 3x + 2$", "$2x^2 - 8$"])]
def lg1(r): return r.choice(LG1)
def lg1b(r):
    a, b = r.randint(-9, 9), r.randint(-9, 9)
    if a == b: raise ValueError
    k = r.randint(0, 1)
    if k == 0: return (f"« $x \\geq {a}$ » est-elle une condition suffisante pour « $x \\geq {b}$ » ?", "oui" if a >= b else "non", ["non" if a >= b else "oui", "seulement si $x$ est entier", "seulement si $x > 0$"])
    return (f"« $x \\geq {a}$ » est-elle une condition nécessaire pour « $x \\geq {b}$ » ?", "oui" if b >= a else "non", ["non" if b >= a else "oui", "seulement si $x$ est entier", "seulement si $x > 0$"])
def py3(r):
    u0, a, b, n = r.randint(0, 9), r.choice([2, 3, -1, 2]), r.randint(-5, 5), r.randint(2, 5)
    u = u0
    for _ in range(n): u = a * u + b
    k = r.randint(0, 1)
    if k == 0: return (f"« u = {u0} ; for i in range({n}): u = {a}*u {sg(b).replace(' ', ' ')} ». Valeur finale de u ?", M(str(u)), [M(str(t)) for t in {a * u + b, (u - b) // a if a not in (0,) else u + 1, u0 + n * b} - {u}])
    L = [u0 + i * a for i in range(n)]
    return (f"« L = [{u0} + {a}*i for i in range({n})] ». Que vaut L ?", str(L), [str([u0 + i * a for i in range(1, n + 1)]), str([u0 * a for _ in range(n)]), str([u0 + i * a for i in range(n - 1)])])
PLAN1 = [("ana", "Dérivées : (x^n)' = n x^(n−1) ; (ku)' = k u' ; (u + v)' = u' + v'.", e1, 7),
 ("ana", "(uv)' = u'v + uv' ; (1/u)' = −u'/u² ; (√x)' = 1/(2√x) ; (e^x)' = e^x.", e2, 6),
 ("ana", "Nombre dérivé f'(a) = pente de la tangente en a ; tangente : y = f'(a)(x − a) + f(a).", e3, 8),
 ("ana", "f' > 0 sur un intervalle ⟹ f croissante ; f' change de signe en a ⟹ extremum en a.", e4, 5),
 ("ana", "e^a × e^b = e^(a+b) ; e^a / e^b = e^(a−b) ; (e^a)^n = e^(na) ; e^(−a) = 1/e^a ; e^a = e^b ⟺ a = b.", e5, 8),
 ("ana", "(e^(ax+b))' = a e^(ax+b) ; e^x > 0 donc k e^x a le signe de k.", e6, 5),
 ("ana", "Valeurs remarquables : cos(π/3) = 1/2, sin(π/6) = 1/2, cos(π/4) = sin(π/4) = √2/2, cos(π/6) = √3/2 ; utilise le cercle trigonométrique.", e7, 4),
 ("ana", "180° = π rad : pour convertir des degrés en radians, on multiplie par π/180.", e8, 5),
 ("ana", "cos(−x) = cos x ; sin(−x) = −sin x ; cos(π − x) = −cos x ; sin(π − x) = sin x ; cos² + sin² = 1.", e9, 7),
 ("alg", "Δ = b² − 4ac : Δ > 0 deux racines, Δ = 0 une racine double, Δ < 0 aucune racine réelle.", f1, 6),
 ("alg", "Si Δ ≥ 0 : x = (−b ± √Δ)/(2a) ; forme factorisée a(x − x1)(x − x2).", f2, 6),
 ("alg", "Forme canonique a(x − α)² + β : sommet S(α ; β) avec α = −b/(2a).", f3, 5),
 ("alg", "Un trinôme est du signe de a à l'extérieur des racines, du signe contraire entre les racines.", f4, 5),
 ("alg", "Suite arithmétique : u_n = u_0 + n r ; u_n − u_p = (n − p) r.", f5, 5),
 ("alg", "Suite géométrique : v_n = v_0 × q^n ; q = v_(n+1) / v_n.", f6, 5),
 ("alg", "1 + 2 + … + n = n(n + 1)/2 ; 1 + q + … + q^n = (q^(n+1) − 1)/(q − 1) ; somme arithmétique = nb de termes × (premier + dernier)/2.", f7, 5),
 ("alg", "Sens de variation : signe de u_(n+1) − u_n ; arithmétique selon le signe de r ; géométrique (v_0 > 0) croissante si q > 1.", f8, 5),
 ("pro", "P_A(B) = P(A ∩ B) / P(A) ; P(A ∩ B) = P(A) × P_A(B).", h1, 6),
 ("pro", "Formule des probabilités totales : P(B) = P(A)P_A(B) + P(Ā)P_Ā(B).", h2, 6),
 ("pro", "A et B sont indépendants si P(A ∩ B) = P(A) × P(B).", h3, 4),
 ("pro", "Espérance E(X) = Σ x_i × P(X = x_i).", h4, 6),
 ("pro", "La somme des probabilités d'une loi vaut 1.", h5, 4),
 ("geo", "Produit scalaire en coordonnées : u→·v→ = xx' + yy'.", g1, 6),
 ("geo", "u→·v→ = ‖u‖‖v‖cos θ ; ‖u→(x ; y)‖ = √(x² + y²) ; orthogonaux ⟺ u→·v→ = 0.", g2, 6),
 ("geo", "Cercle de centre Ω(a ; b) et de rayon R : (x − a)² + (y − b)² = R².", g3, 6),
 ("geo", "La droite ax + by + c = 0 admet n→(a ; b) comme vecteur normal.", g4, 6),
 ("aut", "Automatismes : fractions, pourcentages successifs, puissances, développements simples.", au1, 11),
 ("log", "Condition nécessaire / suffisante, négation d'une phrase quantifiée, contraposée, raisonnement par l'absurde.", lg1, 2),
 ("log", "P ⟹ Q : P est une condition suffisante pour Q, et Q une condition nécessaire pour P.", lg1b, 5),
 ("algo", "Une boucle for répète une affectation ; une liste en compréhension construit une liste terme à terme.", py3, 7)]
for th, h, mk, k in PLAN1:
    many(th, h, mk, k, 10000 + sum(map(ord, h)) % 9973)
