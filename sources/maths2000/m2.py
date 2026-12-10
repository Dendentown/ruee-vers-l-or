# ---------- 2nde : programme de mathématiques de seconde générale et technologique (BO spécial n°1 du 22 janvier 2019)
def Z(x):
    if isinstance(x, Fr): return FR(x)
    if isinstance(x, float): return F(x)
    return M(str(x))
def sg(b): return f"+ {b}" if b >= 0 else f"- {-b}"
def co(a): return {1: "", -1: "-"}.get(a, str(a))
def P(x): return f"({x})" if x < 0 else f"{x}"
def ZS(q): return FR(q)[1:-1]
def a1(r):
    a, b = sorted(r.sample(range(-15, 16), 2)); k = r.randint(0, 3)
    if k == 0:
        return (f"L'ensemble des réels $x$ tels que ${a} \\leq x < {b}$ est :", M(f"[{a}\\,;\\,{b}["), [M(f"]{a}\\,;\\,{b}]"), M(f"[{a}\\,;\\,{b}]"), M(f"]{a}\\,;\\,{b}[")])
    if k == 1:
        return (f"L'ensemble des réels $x$ tels que $x > {a}$ est :", M(f"]{a}\\,;\\,+\\infty["), [M(f"[{a}\\,;\\,+\\infty["), M(f"]-\\infty\\,;\\,{a}["), M(f"]-\\infty\\,;\\,{a}]")])
    if k == 2:
        c, d = sorted(r.sample(range(-15, 16), 2))
        lo, hi = max(a, c), min(b, d)
        if lo >= hi: raise ValueError
        return (f"$[{a}\\,;\\,{b}] \\cap [{c}\\,;\\,{d}] = $", M(f"[{lo}\\,;\\,{hi}]"), [M(f"[{min(a,c)}\\,;\\,{max(b,d)}]"), M(f"]{lo}\\,;\\,{hi}["), M(f"[{a}\\,;\\,{d}]") if (a, d) != (lo, hi) else M(f"[{c}\\,;\\,{b}]")])
    x = r.choice([a - 1, a, b, (a + b) // 2, b + 1])
    ins = a <= x < b
    return (f"Le nombre ${x}$ appartient-il à $[{a}\\,;\\,{b}[$ ?", "oui" if ins else "non", ["non" if ins else "oui", "seulement si l'intervalle est fermé", "on ne peut pas savoir"])
def a2(r):
    a, rr = r.randint(-10, 10), r.randint(1, 8); k = r.randint(0, 2)
    if k == 0: return (f"$|x - {P(a) if a < 0 else a}| \\leq {rr}$ équivaut à $x \\in$ :".replace("- (", "- ("), M(f"[{a-rr}\\,;\\,{a+rr}]"), [M(f"[{-rr}\\,;\\,{rr}]"), M(f"[{a}\\,;\\,{a+rr}]"), M(f"[{a-rr}\\,;\\,{a}]")])
    if k == 1:
        b = r.randint(-10, 10)
        if b == a: raise ValueError
        return (f"La distance entre les réels ${a}$ et ${b}$ est :", M(str(abs(a - b))), [M(str(a - b if a - b != abs(a - b) else -abs(a - b))), M(str(abs(a + b))) if abs(a + b) != abs(a - b) else M(str(abs(a - b) + 1)), M(str(abs(a) + abs(b) + 1))])
    return (f"$|{a} - {P(rr+abs(a))}| = $", M(str(abs(a - rr - abs(a)))), [M(str(a - rr - abs(a))) if a - rr - abs(a) != abs(a - rr - abs(a)) else M(str(abs(a - rr - abs(a)) + 2)), M(str(abs(a) + rr + abs(a) + 1)), M(str(rr))])
def a3(r):
    a, b, n, p = r.randint(2, 9), r.randint(2, 9), r.randint(-5, 6), r.randint(-5, 6); k = r.randint(0, 2)
    if k == 0: return (f"$\\dfrac{{{a}^{{{n}}} \\times {a}^{{{p}}}}}{{{a}^{{{n+p-2}}}}} = $", M(f"{a*a}"), [M(f"{a}^{{{2*n+2*p-2}}}"), M(f"{a}"), M(f"{a}^{{{n*p}}}") if n * p != 2 else M(f"{a}^{{3}}")])
    if k == 1: return (f"$({a}{chr(92)}times {b})^{{{abs(n)+2}}} = $", M(f"{a}^{{{abs(n)+2}}} \\times {b}^{{{abs(n)+2}}}"), [M(f"{a}^{{{abs(n)+2}}} + {b}^{{{abs(n)+2}}}"), M(f"{a*b}^{{{2*(abs(n)+2)}}}"), M(f"{a} \\times {b}^{{{abs(n)+2}}}")])
    return (f"$\\left(\\dfrac{{{a}}}{{{b}}}\\right)^{{-1}} = $" if a != b else "$2^{-1} = $", fr(b, a) if a != b else fr(1, 2), [fr(a, b) if a != b else M("-2"), fr(-a, b) if a != b else M("-\\dfrac{1}{2}"), fr(1, a * b) if a != b else M("2")])
def a4(r):
    a, b = r.randint(2, 7), r.randint(2, 30); k = r.randint(0, 2)
    if k == 0:
        sq = [2, 3, 5, 6, 7]
        c = r.choice(sq); p, q = r.randint(1, 6), r.randint(1, 6)
        return (f"$\\sqrt{{{p*p*c}}} + \\sqrt{{{q*q*c}}} = $", M(f"{p+q}\\sqrt{{{c}}}"), [M(f"\\sqrt{{{(p*p+q*q)*c}}}"), M(f"{p*q}\\sqrt{{{c}}}"), M(f"{p+q}\\sqrt{{{2*c}}}")])
    if k == 1:
        return (f"$\\dfrac{{{a}}}{{\\sqrt{{{a}}}}} = $", M(f"\\sqrt{{{a}}}"), [M(f"{a}"), M("1"), M(f"{a}\\sqrt{{{a}}}")])
    c = r.choice([2, 3, 5, 6, 7, 10])
    return (f"$(1 + \\sqrt{{{c}}})^2 = $", M(f"{1+c} + 2\\sqrt{{{c}}}"), [M(f"{1+c}"), M(f"1 + {c}\\sqrt{{{c}}}"), M(f"{1+c} + \\sqrt{{{c}}}")])
def a5(r):
    a, b, c, d = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9), r.randint(1, 9); k = r.randint(0, 1)
    if k == 0:
        return (f"Écris sous forme d'une seule fraction : $\\dfrac{{{a}}}{{x}} + \\dfrac{{{b}}}{{{c}}}$ ($x \\neq 0$).", M(f"\\dfrac{{{a*c} + {b}x}}{{{c}x}}"), [M(f"\\dfrac{{{a+b}}}{{x + {c}}}"), M(f"\\dfrac{{{a} + {b}x}}{{{c}x}}"), M(f"\\dfrac{{{a*b}}}{{{c}x}}")])
    return (f"$\\dfrac{{{a}}}{{x}} - \\dfrac{{{b}}}{{x + {d}}} = $ (pour $x \\neq 0$, $x \\neq -{d}$)", M(f"\\dfrac{{{a-b}x + {a*d}}}{{x(x + {d})}}".replace("+ -", "- ")), [M(f"\\dfrac{{{a-b}}}{{x(x + {d})}}"), M(f"\\dfrac{{{a-b}}}{{{d}}}"), M(f"\\dfrac{{{a+b}x + {a*d}}}{{x(x + {d})}}")])
def a6(r):
    a, b, c = r.randint(1, 6), r.randint(-9, 9), r.choice([x for x in range(-9, 10) if x]); k = r.randint(0, 1)
    if k == 0:
        x0 = Fr(-b, a)
        if c == 0 or b == 0: raise ValueError
        sol = Fr(c * a + b, a) if False else None
        num, den = r.randint(1, 9), r.randint(1, 9)
        e = f"\\dfrac{{{co(a)}x {sg(b)}}}{{x - {den}}} = 0"
        return (f"Les solutions de ${e}$ sont :", M(ZS(x0)) if x0 != den else "aucune solution", [M(str(den)), M(ZS(-x0)) if x0 else M("1"), "aucune solution" if x0 != den else M(ZS(x0))])
    d = r.randint(1, 9)
    return (f"Les solutions de $x^2 = {d}x$ sont :", M(f"0 \\text{{ et }} {d}"), [M(f"{d}"), M(f"-{d} \\text{{ et }} {d}"), M(f"0 \\text{{ et }} -{d}")])
def a7(r):
    a = r.choice([x for x in range(-6, 7) if x]); b, c = r.randint(-12, 12), r.randint(-12, 12)
    s = Fr(c - b, a); op = r.choice(["<", "\\geq"])
    if a > 0: I = f"]-\\infty\\,;\\,{ZS(s)}[" if op == "<" else f"[{ZS(s)}\\,;\\,+\\infty["
    else: I = f"]{ZS(s)}\\,;\\,+\\infty[" if op == "<" else f"]-\\infty\\,;\\,{ZS(s)}]"
    J = I.replace("-\\infty", "@").replace("+\\infty", "-\\infty").replace("@", "+\\infty")
    J = f"]{ZS(s)}\\,;\\,+\\infty[" if "-\\infty" in I else f"]-\\infty\\,;\\,{ZS(s)}["
    return (f"L'ensemble des solutions de ${co(a)}x {sg(b)} {op} {c}$ est :", M(I), [M(J), M(I.replace(ZS(s), ZS(-s))) if s else M(I.replace("0", "1")), M(I.replace(ZS(s), ZS(Fr(c + b, a)))) if Fr(c + b, a) != s else M(J.replace(ZS(s), ZS(s + 1)))])
def a8(r):
    k = r.randint(0, 3); n = r.randint(1, 50)
    if k == 0: return (f"Si $n$ est un entier, le nombre $2n + {2*r.randint(0,9)+1}$ est :", "impair", ["pair", "multiple de 3", "premier"])
    if k == 1:
        a = r.randint(2, 9); return (f"La somme de {a} entiers consécutifs commençant par $n$ vaut :", M(f"{a}n + {a*(a-1)//2}"), [M(f"{a}n"), M(f"{a}n + {a}"), M(f"n + {a*(a-1)//2}")])
    if k == 2:
        x = r.randint(10, 300); d = r.choice([2, 3, 4, 5, 6, 7, 9, 11])
        m = x * d
        return (f"${m}$ est-il un multiple de ${d}$ ?", f"oui, car ${m} = {d} \\times {x}$", [f"non", f"oui, car ${m} = {d} + {m-d}$", f"non, car ${m}$ est pair"]) if True else None
    a = r.randint(1, 20); return (f"Le carré d'un nombre impair $2k + 1$ s'écrit :", M("4k^2 + 4k + 1"), [M("4k^2 + 1"), M("2k^2 + 1"), M("4k^2 + 2k + 1")]) if a == 1 else (f"Le produit de deux entiers consécutifs $n(n + 1)$ est toujours :", "pair", ["impair", "multiple de 3", "un carré parfait"]) if a == 2 else (f"La somme de deux nombres impairs est :", "paire", ["impaire", "toujours un multiple de 4", "toujours première"]) if a == 3 else (f"Quel est le reste de la division de ${n*7+3}$ par $7$ ?", M("3"), [M("0"), M(str(n)), M("4")])
def b1(r):
    xa, ya, xb, yb = [r.randint(-10, 10) for _ in range(4)]
    if (xa, ya) == (xb, yb): raise ValueError
    mx, my = Fr(xa + xb, 2), Fr(ya + yb, 2)
    return (pick(r, f"Coordonnées du milieu de $[AB]$ avec $A({xa}\\,;\\,{ya})$ et $B({xb}\\,;\\,{yb})$ ?", f"$I$ est le milieu de $[AB]$, $A({xa}\\,;\\,{ya})$, $B({xb}\\,;\\,{yb})$. Alors $I$ a pour coordonnées :"),
            M(f"({ZS(mx)}\\,;\\,{ZS(my)})"), [M(f"({ZS(Fr(xb - xa, 2))}\\,;\\,{ZS(Fr(yb - ya, 2))})"), M(f"({xa+xb}\\,;\\,{ya+yb})"), M(f"({ZS(my)}\\,;\\,{ZS(mx)})") if mx != my else M(f"({ZS(mx+1)}\\,;\\,{ZS(my)})")])
def b2(r):
    xa, ya = r.randint(-8, 8), r.randint(-8, 8); dx, dy = r.randint(-9, 9), r.randint(-9, 9)
    if dx == 0 and dy == 0: raise ValueError
    d2 = dx * dx + dy * dy; s = int(d2**.5)
    ans = M(str(s)) if s * s == d2 else M(f"\\sqrt{{{d2}}}")
    return (f"Distance $AB$ avec $A({xa}\\,;\\,{ya})$ et $B({xa+dx}\\,;\\,{ya+dy})$ ?", ans, [M(str(abs(dx) + abs(dy))), M(f"\\sqrt{{{abs(dx*dx - dy*dy)}}}") if dx * dx != dy * dy else M(f"\\sqrt{{{d2+1}}}"), M(str(d2))])
def b3(r):
    a, b, c, d = [r.randint(-9, 9) for _ in range(4)]; k = r.randint(0, 2)
    if k == 0: return (f"$\\vec u({a}\\,;\\,{b})$ et $\\vec v({c}\\,;\\,{d})$. Coordonnées de $\\vec u + \\vec v$ ?", M(f"({a+c}\\,;\\,{b+d})"), [M(f"({a-c}\\,;\\,{b-d})"), M(f"({a*c}\\,;\\,{b*d})"), M(f"({a+b}\\,;\\,{c+d})") if (a + b, c + d) != (a + c, b + d) else M(f"({a+c+1}\\,;\\,{b+d})")])
    if k == 1:
        m = r.choice([2, 3, -2, -3, 4]); return (f"$\\vec u({a}\\,;\\,{b})$. Coordonnées de ${m}\\vec u$ ?", M(f"({m*a}\\,;\\,{m*b})"), [M(f"({m*a}\\,;\\,{b})"), M(f"({a+m}\\,;\\,{b+m})"), M(f"({-m*a}\\,;\\,{-m*b})") if (a, b) != (0, 0) else M("(1\\,;\\,1)")])
    return (f"$A({a}\\,;\\,{b})$, $B({c}\\,;\\,{d})$. Coordonnées de $\\overrightarrow{{AB}}$ ?", M(f"({c-a}\\,;\\,{d-b})"), [M(f"({a-c}\\,;\\,{b-d})"), M(f"({a+c}\\,;\\,{b+d})"), M(f"({c-b}\\,;\\,{d-a})") if (c - b, d - a) != (c - a, d - b) else M(f"({c-a+1}\\,;\\,{d-b})")])
def b4(r):
    a, b = r.randint(-6, 6), r.randint(-6, 6); k = r.choice([2, 3, -2, Fr(1, 2), -1, 4]); col = r.random() < .5
    if (a, b) == (0, 0): raise ValueError
    c, d = k * a, k * b
    if not col: d = d + r.choice([1, -1, 2])
    det = a * d - b * c
    return (f"$\\vec u({a}\\,;\\,{b})$ et $\\vec v({ZS(Fr(c))}\\,;\\,{ZS(Fr(d))})$ sont-ils colinéaires ?", f"oui, $\\det(\\vec u, \\vec v) = 0$" if det == 0 else f"non, $\\det(\\vec u, \\vec v) = {ZS(Fr(det))}$", [f"non, $\\det(\\vec u, \\vec v) = {ZS(Fr(a*c + b*d))}$" if det == 0 and a * c + b * d != 0 else ("oui, $\\det(\\vec u, \\vec v) = 0$" if det else "non, ils n'ont pas la même norme"), "on ne peut pas savoir", f"oui, car ${a} \\times {ZS(Fr(c))} = {ZS(Fr(a*c))}$"])
def b5(r):
    xa, ya, xb, yb = [r.randint(-8, 8) for _ in range(4)]
    if xa == xb: raise ValueError
    m = Fr(yb - ya, xb - xa); p = ya - m * xa
    k = r.randint(0, 1)
    def eq(m, p):
        ms = "" if m == 1 else ("-" if m == -1 else ZS(m))
        if m == 0: return f"y = {ZS(p)}"
        return f"y = {ms}x {'+ ' + ZS(p) if p > 0 else ('- ' + ZS(-p) if p < 0 else '')}".strip()
    if k == 0: return (f"Équation réduite de la droite $(AB)$ avec $A({xa}\\,;\\,{ya})$ et $B({xb}\\,;\\,{yb})$ ?", M(eq(m, p)), [M(eq(-m, p)) if m else M(f"x = {xa}"), M(eq(m, -p)) if p else M(eq(m, 1)), M(eq(Fr(xb - xa, yb - ya) if yb != ya else 2, p)) if Fr(xb - xa, yb - ya if yb != ya else 1) != m else M(eq(m + 1, p))])
    return (f"Le coefficient directeur de la droite passant par $A({xa}\\,;\\,{ya})$ et $B({xb}\\,;\\,{yb})$ est :", FR(m), [FR(Fr(xb - xa, yb - ya)) if yb != ya and Fr(xb - xa, yb - ya) != m else FR(m + 1), FR(-m) if m else M("1"), FR(Fr(yb + ya, xb + xa)) if xb + xa and Fr(yb + ya, xb + xa) not in (m, -m) else FR(m + 2)])
def b6(r):
    m, p = r.randint(-5, 5), r.randint(-9, 9); x = r.randint(-5, 5); on = r.random() < .5
    y = m * x + p if on else m * x + p + r.choice([1, -1, 2])
    return (f"Le point $M({x}\\,;\\,{y})$ appartient-il à la droite d'équation $y = {co(m) if m else ''}{'x ' if m else ''}{sg(p) if m else p}$ ?".replace("y = x", "y = x").replace("$y = 0x", "$y = "), "oui" if on else "non", ["non" if on else "oui", "seulement si $x = 0$", "on ne peut pas savoir"])
def c1(r):
    a, b = r.sample(range(-9, 10), 2); k = r.randint(0, 2)
    if k == 0:
        if abs(a) == abs(b): raise ValueError
        return (f"Sans calculer, compare ${P(a)}^2$ et ${P(b)}^2$.", M(f"{P(a)}^2 {'<' if a*a < b*b else '>'} {P(b)}^2"), [M(f"{P(a)}^2 {'>' if a*a < b*b else '<'} {P(b)}^2"), M(f"{P(a)}^2 = {P(b)}^2"), "on ne peut pas comparer"])
    if k == 1:
        c = r.choice([1, 4, 9, 16, 25, 36, 49]); s = int(c**.5)
        return (f"Les solutions de $x^2 < {c}$ forment l'intervalle :", M(f"]-{s}\\,;\\,{s}["), [M(f"]-\\infty\\,;\\,{s}["), M(f"[-{s}\\,;\\,{s}]"), M(f"]{s}\\,;\\,+\\infty[")]) if r.random() < .5 else (f"Les solutions de $x^2 \\geq {c}$ sont :", M(f"]-\\infty\\,;\\,-{s}] \\cup [{s}\\,;\\,+\\infty["), [M(f"[{s}\\,;\\,+\\infty["), M(f"[-{s}\\,;\\,{s}]"), M(f"]-\\infty\\,;\\,-{s}]")])
    return (f"La fonction carré est :", "décroissante sur $]-\\infty\\,;\\,0]$ et croissante sur $[0\\,;\\,+\\infty[$", ["croissante sur $\\mathbb{R}$", "décroissante sur $\\mathbb{R}$", "croissante sur $]-\\infty\\,;\\,0]$ et décroissante sur $[0\\,;\\,+\\infty[$"]) if a == 0 else (f"Si ${a if a < b else b} \\leq x \\leq {b if a < b else a}$, alors $x^2$ appartient à :", M(f"[{min(a*a,b*b) if a*b > 0 else 0}\\,;\\,{max(a*a,b*b)}]"), [M(f"[{(min(a,b))**2}\\,;\\,{(max(a,b))**2}]") if (min(a, b))**2 != (min(a * a, b * b) if a * b > 0 else 0) or (max(a, b))**2 != max(a * a, b * b) else M(f"[{min(a,b)}\\,;\\,{max(a,b)}]"), M(f"[{min(a,b)*2}\\,;\\,{max(a,b)*2}]"), M(f"[0\\,;\\,{min(a*a,b*b)}]") if min(a * a, b * b) else M("[1\\,;\\,2]")])
def c2(r):
    a, b = r.sample([x for x in range(-9, 10) if x], 2); k = r.randint(0, 2)
    if k == 0:
        if a * b < 0: raise ValueError
        return (f"Sans calculer, compare $\\dfrac{{1}}{{{a}}}$ et $\\dfrac{{1}}{{{b}}}$.".replace("{-", "{-"), M(f"\\dfrac{{1}}{{{a}}} {'>' if a < b else '<'} \\dfrac{{1}}{{{b}}}"), [M(f"\\dfrac{{1}}{{{a}}} {'<' if a < b else '>'} \\dfrac{{1}}{{{b}}}"), M(f"\\dfrac{{1}}{{{a}}} = \\dfrac{{1}}{{{b}}}"), "on ne peut pas comparer"])
    if k == 1:
        return (f"L'image de ${ZS(Fr(a, abs(b)))}$ par la fonction inverse est :", FR(Fr(abs(b), a)), [FR(Fr(-abs(b), a)), FR(Fr(a, abs(b)) * -1), FR(Fr(abs(b), a) + 1)])
    return (f"Les solutions de $\\dfrac{{1}}{{x}} = {ZS(Fr(a, abs(b)))}$ sont :", M(ZS(Fr(abs(b), a))), [M(ZS(Fr(a, abs(b)))) if Fr(a, abs(b)) != Fr(abs(b), a) else M("0"), M(ZS(Fr(-abs(b), a))), "aucune solution"])
def c3(r):
    a = r.randint(1, 30); k = r.randint(0, 2)
    if k == 0:
        s = int(a**.5)
        return (f"Les solutions de $\\sqrt{{x}} = {a}$ sont :", M(str(a * a)), [M(f"\\sqrt{{{a}}}"), M(str(2 * a)), M(f"{a*a} \\text{{ et }} -{a*a}")])
    if k == 1:
        return (f"L'équation $\\sqrt{{x}} = -{a}$ :", "n'a aucune solution", [f"a pour solution ${a*a}$", f"a pour solution $-{a*a}$", f"a deux solutions"])
    b = r.randint(1, 30)
    if a == b: raise ValueError
    return (f"Sans calculer, compare $\\sqrt{{{a}}}$ et $\\sqrt{{{b}}}$.", M(f"\\sqrt{{{a}}} {'<' if a < b else '>'} \\sqrt{{{b}}}"), [M(f"\\sqrt{{{a}}} {'>' if a < b else '<'} \\sqrt{{{b}}}"), M(f"\\sqrt{{{a}}} = \\sqrt{{{b}}}"), "on ne peut pas comparer"])
def c4(r):
    a = r.randint(-10, 10); k = r.randint(0, 1)
    if k == 0: return (f"L'image de ${a}$ par la fonction cube est :", M(str(a**3)), [M(str(3 * a)), M(str(-a**3)) if a else M("1"), M(str(a * a))])
    c = a**3
    return (f"Les solutions de $x^3 = {c}$ sont :", M(str(a)), [M(f"{a} \\text{{ et }} {-a}") if a else M("0 \\text{ et } 1"), M(str(-a)) if a else M("1"), "aucune solution"])
def c5(r):
    xs = sorted(r.sample(range(-8, 9), 3)); ys = r.sample(range(-9, 10), 3)
    k = r.randint(0, 1)
    tab = f"$f$ croissante sur $[{xs[0]}\\,;\\,{xs[1]}]$ de ${ys[0]}$ à ${max(ys)+1}$, puis décroissante sur $[{xs[1]}\\,;\\,{xs[2]}]$ jusqu'à ${ys[2] if ys[2] < max(ys)+1 else ys[2]-12}$"
    mx = max(ys) + 1; end = ys[2] if ys[2] < mx else ys[2] - 12
    if ys[0] >= mx: raise ValueError
    if k == 0: return (f"D'après le tableau de variations ({tab}), le maximum de $f$ est :", M(str(mx)), [M(str(xs[1])), M(str(ys[0])), M(str(end)) if end != ys[0] else M(str(mx + 1))])
    return (f"D'après le tableau de variations ({tab}), ce maximum est atteint en $x =$ :", M(str(xs[1])), [M(str(mx)), M(str(xs[0])), M(str(xs[2]))])
def c6(r):
    a = r.choice([x for x in range(-7, 8) if x]); b = r.randint(-12, 12)
    x0 = Fr(-b, a)
    if r.random() < .5:
        return (f"$f(x) = {co(a)}x {sg(b)}$ est positive sur :", M(f"[{ZS(x0)}\\,;\\,+\\infty[" if a > 0 else f"]-\\infty\\,;\\,{ZS(x0)}]"), [M(f"]-\\infty\\,;\\,{ZS(x0)}]" if a > 0 else f"[{ZS(x0)}\\,;\\,+\\infty["), M(f"[{ZS(-x0)}\\,;\\,+\\infty[" if x0 else "[1\\,;\\,+\\infty["), M(f"[{ZS(Fr(b, a))}\\,;\\,+\\infty[" if Fr(b, a) != x0 else "[0\\,;\\,1]")])
    return (f"$f(x) = {co(a)}x {sg(b)}$ s'annule en :", M(ZS(x0)), [M(ZS(-x0)) if x0 else M("1"), M(ZS(Fr(a, -b))) if b and Fr(a, -b) not in (x0, -x0) else M(str(b if b not in (x0, -x0) else 99)), M(str(a)) if a not in (x0, -x0) else M(ZS(x0 + 2))])
def c7(r):
    a, b, c = r.randint(-3, 3), r.randint(-6, 6), r.randint(-9, 9); x = r.randint(-4, 4)
    if a == 0: raise ValueError
    v = a * x * x + b * x + c
    e = f"{co(a)}x^2 {sg(b)}x {sg(c)}" if b else f"{co(a)}x^2 {sg(c)}"
    return (pick(r, f"$f(x) = {e}$. Calcule $f({x})$.", f"Image de ${x}$ par $f : x \\mapsto {e}$ ?"), M(str(v)), [M(str(t)) for t in {-a * x * x + b * x + c, a * x * x - b * x + c, v + 1, (a * x)**2 + b * x + c} - {v}])
def c8(r):
    a = r.randint(-9, 9); k = r.randint(0, 3)
    if k == 0: return (f"Ensemble de définition de $f(x) = \\dfrac{{1}}{{x {sg(-a)}}}$ :", M(f"\\mathbb{{R}} \\setminus \\{{{a}\\}}"), [M(f"\\mathbb{{R}} \\setminus \\{{{-a}\\}}") if a else M("\\mathbb{R} \\setminus \\{1\\}"), M("\\mathbb{R}"), M(f"]{a}\\,;\\,+\\infty[")])
    if k == 1: return (f"Ensemble de définition de $f(x) = \\sqrt{{x {sg(-a)}}}$ :", M(f"[{a}\\,;\\,+\\infty["), [M(f"]{a}\\,;\\,+\\infty["), M(f"[{-a}\\,;\\,+\\infty[") if a else M("]-\\infty\\,;\\,0]"), M("\\mathbb{R}")])
    if k == 2: return (f"$f(x) = {a}x^2 + 1$ est-elle définie sur $\\mathbb{{R}}$ ?", "oui", ["non, pas en $0$", "non, seulement pour $x > 0$", f"non, pas en ${a if a else 1}$"])
    b = r.randint(1, 9)
    return (f"Ensemble de définition de $f(x) = \\dfrac{{x}}{{x^2 - {b*b}}}$ :", M(f"\\mathbb{{R}} \\setminus \\{{-{b}\\,;\\,{b}\\}}"), [M(f"\\mathbb{{R}} \\setminus \\{{{b}\\}}"), M(f"\\mathbb{{R}} \\setminus \\{{{b*b}\\}}"), M("\\mathbb{R}")])
def d1(r):
    v1 = r.randint(20, 500); t = r.choice([5, 10, 20, 25, 50, -10, -20, -25, -50, 12, 8, 15]); v2 = v1 * (100 + t) / 100
    if v2 != int(v2): raise ValueError
    v2 = int(v2); k = r.randint(0, 1)
    if k == 0: return (f"Une valeur passe de {v1} à {v2}. Taux d'évolution ?", F(t, "\\%"), [F(v2 - v1, "\\%") if v2 - v1 != t else F(t + 1, "\\%"), F(-t, "\\%"), F(round(100 * (v1 - v2) / v2, 2), "\\%") if round(100 * (v1 - v2) / v2, 2) != t else F(t * 2, "\\%")])
    return (f"Une évolution de {f(t).replace('-', '−')} % correspond au coefficient multiplicateur :".replace("−", "-"), M(f(1 + t / 100)), [M(f(t / 100)), M(f(1 - t / 100)), M(f(100 + t))])
def d2(r):
    p, q = r.choice([10, 20, 25, 30, 40, 50, 60, 75, 80]), r.choice([10, 20, 25, 40, 50, 60, 75, 80])
    pr = p * q / 100
    return (pick(r, f"{p} % des élèves d'un lycée de {r.choice(LIEUX)} sont internes, et {q} % des internes font du sport. Proportion des élèves internes sportifs ?", f"Dans une population, {p} % ont plus de 60 ans ; parmi eux, {q} % voyagent. Part de la population ayant plus de 60 ans et voyageant ?"), F(pr, "\\%"), [F(p + q, "\\%") if p + q <= 100 else F(pr + 10, "\\%"), F(abs(p - q), "\\%") if abs(p - q) != pr else F(pr + 5, "\\%"), F(round(p / q * 100, 2), "\\%") if round(p / q * 100, 2) != pr else F(pr * 2, "\\%")])
def d3(r):
    n = r.choice([8, 12, 16, 20]); v = sorted(r.randint(1, 30) for _ in range(n))
    import math as _m
    q1 = v[_m.ceil(n / 4) - 1]; q3 = v[_m.ceil(3 * n / 4) - 1]
    lst = " ; ".join(map(str, v)); k = r.randint(0, 2)
    if k == 0: return (f"Série rangée ({n} valeurs) : {lst}. Premier quartile $Q_1$ ?", M(str(q1)), [M(str(x)) for x in {v[n // 4], v[n // 2], q3, v[0]} - {q1}])
    if k == 1: return (f"Série rangée ({n} valeurs) : {lst}. Troisième quartile $Q_3$ ?", M(str(q3)), [M(str(x)) for x in {v[3 * n // 4], v[n // 2], q1, v[-1]} - {q3}])
    return (f"Série rangée ({n} valeurs) : {lst}. Écart interquartile $Q_3 - Q_1$ ?", M(str(q3 - q1)), [M(str(x)) for x in {v[-1] - v[0], q3 + q1, q3 - q1 + 1} - {q3 - q1}])
def d4(r):
    pa, pb = Fr(r.randint(1, 9), 10), Fr(r.randint(1, 9), 10); pab = Fr(r.randint(0, int(min(pa, pb) * 10)), 10)
    if pa + pb - pab > 1: raise ValueError
    k = r.randint(0, 1)
    if k == 0: return (f"$P(A) = {f(float(pa))}$, $P(B) = {f(float(pb))}$, $P(A \\cap B) = {f(float(pab))}$. $P(A \\cup B) = $", M(f(float(pa + pb - pab))), [M(f(float(pa + pb))) if pa + pb <= 1 and pab else M(f(float(pa * pb))), M(f(float(pa * pb))) if pab or pa * pb != pa + pb else M("1"), M(f(float(abs(pa + pb - 2 * pab)))) if pab else M(f(float(1 - pa)))])
    return (f"$P(A) = {f(float(pa))}$. $P(\\overline{{A}}) = $", M(f(float(1 - pa))), [M(f(float(pa))) if pa != Fr(1, 2) else M("1"), M(f(float(pa) - 1)), M(f(float(1 + pa)))])
def d5(r):
    n = r.choice([25, 50, 100, 200, 400, 1000]); x = r.randint(1, n - 1)
    k = r.randint(0, 1)
    if k == 0: return (f"Sur {n} lancers d'une punaise, elle tombe {x} fois pointe en haut. Fréquence observée ?", M(f(x / n)), [M(f(round(n / x, 3))), M(f(1 - x / n)), M(f(x / 100)) if n != 100 else M(f(x / 1000))])
    p = r.choice([0.1, 0.2, 0.25, 0.4, 0.5, 0.6, 0.75])
    return (f"Une pièce truquée donne Pile avec la probabilité {f(p).replace('{,}', ',')}. Sur {n} lancers, combien de Pile peut-on attendre environ ?", M(f(n * p)), [M(f(n * (1 - p))), M(f(p * 100)), M(f(n / 2)) if p != 0.5 else M(f(n))])
LOGI = [("$2 \\in \\mathbb{N}$ ?", "vrai", ["faux", "seulement dans $\\mathbb{Z}$", "on ne peut pas savoir"]),
        ("$-3 \\in \\mathbb{N}$ ?", "faux", ["vrai", "seulement si on arrondit", "on ne peut pas savoir"]),
        ("$\\dfrac{1}{3} \\in \\mathbb{D}$ (décimaux) ?", "faux", ["vrai", "vrai car $\\frac13 \\approx 0{,}33$", "on ne peut pas savoir"]),
        ("$\\sqrt{2} \\in \\mathbb{Q}$ ?", "faux", ["vrai", "vrai car $\\sqrt2 \\approx 1{,}414$", "on ne peut pas savoir"]),
        ("$0{,}25 \\in \\mathbb{D}$ ?", "vrai", ["faux", "seulement dans $\\mathbb{N}$", "on ne peut pas savoir"]),
        ("$\\dfrac{12}{4} \\in \\mathbb{N}$ ?", "vrai", ["faux", "seulement dans $\\mathbb{Q}$", "on ne peut pas savoir"]),
        ("$\\pi \\in \\mathbb{Q}$ ?", "faux", ["vrai", "vrai car $\\pi \\approx \\frac{22}{7}$", "on ne peut pas savoir"]),
        ("Quelle inclusion est vraie ?", "$\\mathbb{N} \\subset \\mathbb{Z} \\subset \\mathbb{D} \\subset \\mathbb{Q} \\subset \\mathbb{R}$", ["$\\mathbb{Z} \\subset \\mathbb{N}$", "$\\mathbb{Q} \\subset \\mathbb{D}$", "$\\mathbb{R} \\subset \\mathbb{Q}$"]),
        ("Le contraire de « tous les élèves ont un vélo » est :", "« au moins un élève n'a pas de vélo »", ["« aucun élève n'a de vélo »", "« tous les élèves n'ont pas de vélo » au sens de aucun", "« un seul élève a un vélo »"]),
        ("La réciproque de « si $x = 2$ alors $x^2 = 4$ » est :", "« si $x^2 = 4$ alors $x = 2$ »", ["« si $x \\neq 2$ alors $x^2 \\neq 4$ »", "« si $x^2 \\neq 4$ alors $x \\neq 2$ »", "« $x = 2$ et $x^2 = 4$ »"]),
        ("« Si $x^2 = 4$ alors $x = 2$ » est :", "fausse (contre-exemple : $x = -2$)", ["vraie", "fausse (contre-exemple : $x = 2$)", "vraie seulement pour $x > 0$ donc vraie"]),
        ("Pour prouver qu'une affirmation générale est fausse, il suffit :", "d'un contre-exemple", ["de trois exemples", "d'un exemple qui marche", "de la réciproque"]),
        ("« $x > 3$ » implique :", "« $x > 2$ »", ["« $x > 4$ »", "« $x = 3$ »", "« $x < 3$ »"]),
        ("La contraposée de « si A alors B » est :", "« si non B alors non A »", ["« si B alors A »", "« si non A alors non B »", "« A et non B »"]),
        ("« $x \\in [1\\,;\\,3]$ et $x \\in [2\\,;\\,5]$ » équivaut à :", "$x \\in [2\\,;\\,3]$", ["$x \\in [1\\,;\\,5]$", "$x \\in [1\\,;\\,2]$", "$x \\in [3\\,;\\,5]$"]),
        ("« $x \\in [1\\,;\\,3]$ ou $x \\in [2\\,;\\,5]$ » équivaut à :", "$x \\in [1\\,;\\,5]$", ["$x \\in [2\\,;\\,3]$", "$x \\in [1\\,;\\,2]$", "$x \\in [3\\,;\\,5]$"]),
        ("Le contraire de « $x < 5$ » est :", "« $x \\geq 5$ »", ["« $x > 5$ »", "« $x \\leq 5$ »", "« $x < -5$ »"]),
        ("Le contraire de « il existe un réel $x$ tel que $x^2 < 0$ » est :", "« pour tout réel $x$, $x^2 \\geq 0$ »", ["« il existe $x$ tel que $x^2 > 0$ »", "« pour tout $x$, $x^2 < 0$ »", "« pour tout $x$, $x^2 > 0$ »"]),
        ("« $n$ est multiple de 4 » implique :", "« $n$ est pair »", ["« $n$ est multiple de 8 »", "« $n$ est impair »", "« $n$ est premier »"]),
        ("Un contre-exemple à « tout nombre premier est impair » est :", "$2$", ["$3$", "$9$", "$1$"]),
        ("$A = \\{1, 2, 3\\}$, $B = \\{2, 3, 4\\}$. $A \\cap B = $", "$\\{2, 3\\}$", ["$\\{1, 2, 3, 4\\}$", "$\\{1, 4\\}$", "$\\varnothing$"]),
        ("$A = \\{1, 2, 3\\}$, $B = \\{2, 3, 4\\}$. $A \\cup B = $", "$\\{1, 2, 3, 4\\}$", ["$\\{2, 3\\}$", "$\\{1, 4\\}$", "$\\{1, 2, 2, 3, 3, 4\\}$"]),
        ("« Pour tout réel $x$, $x^2 \\geq x$ » est :", "fausse (contre-exemple $x = 0{,}5$)", ["vraie", "fausse (contre-exemple $x = 2$)", "vraie pour tout $x$ positif"]),
        ("« $x^2 = 9$ » équivaut à :", "« $x = 3$ ou $x = -3$ »", ["« $x = 3$ »", "« $x = 3$ et $x = -3$ »", "« $x = 9$ »"])]
def lg(r):
    st, a, w = r.choice(LOGI); return (st, a, w)
def lg2(r):
    k = r.randint(0, 3)
    def S(X): return "\\{" + ", ".join(map(str, sorted(X))) + "\\}" if X else "\\varnothing"
    A = set(r.sample(range(1, 13), r.randint(3, 5))); B = set(r.sample(range(1, 13), r.randint(3, 5)))
    if k == 0: return (f"$A = {S(A)}$, $B = {S(B)}$. $A \\cap B = $", M(S(A & B)), [M(S(A | B)), M(S(A - B)), M(S(B - A)) if B - A != A & B else M(S(A))])
    if k == 1: return (f"$A = {S(A)}$, $B = {S(B)}$. $A \\cup B = $", M(S(A | B)), [M(S(A & B)), M(S(A ^ B)) if A ^ B != A | B else M(S(A)), M(S(A))])
    a, b = r.randint(-9, 9), r.randint(-9, 9)
    if a == b: raise ValueError
    if k == 2: return (f"L'implication « $x > {a} \\Rightarrow x > {b}$ » est :", "vraie" if a >= b else f"fausse (contre-exemple $x = {a + (b - a) / 2:g}$)".replace(".", "{,}"), ["fausse" if a >= b else "vraie", "vraie seulement pour $x$ entier", "ni vraie ni fausse"])
    E_ = set(range(1, 11)); return (f"Dans $E = \\{{1, \\ldots, 10\\}}$, le complémentaire de $A = {S(A & E_)}$ est :", M(S(E_ - A)), [M(S(A & E_)), M(S((E_ - A) | {min(A)})), M(S(E_))])
PY = [("def f(x):\\n    return 2*x + 1", "f({a})", lambda a: 2 * a + 1), ("def g(n):\\n    return n**2 - n", "g({a})", lambda a: a * a - a),
      ("def h(x):\\n    if x > 0:\\n        return x\\n    return -x", "h({a})", lambda a: abs(a))]
def py1(r):
    k = r.randint(0, 3); a = r.randint(-9, 12)
    if k == 0: return (f"En Python, après « s = 0 » puis « for i in range({abs(a)+2}): s = s + i », que vaut s ?", M(str(sum(range(abs(a) + 2)))), [M(str(sum(range(abs(a) + 3)))), M(str(abs(a) + 2)), M(str(sum(range(abs(a) + 2)) + 1))])
    if k == 1: return (f"En Python, que renvoie « {a} % 3 » ?", M(str(a % 3)), [M(str(x)) for x in {a // 3, a / 3 if a % 3 == 0 else 3, (a % 3 + 1) % 3} - {a % 3}])
    if k == 2: return (f"En Python, que renvoie « {abs(a)+5} // 4 » ?", M(str((abs(a) + 5) // 4)), [M(str(x)) for x in {(abs(a) + 5) % 4, (abs(a) + 5) // 4 + 1, 4} - {(abs(a) + 5) // 4}])
    b = r.randint(1, 5); L = [r.randint(0, 9) for _ in range(r.randint(3, 6))]
    return (f"En Python, L = {L}. Que vaut len(L) ?", M(str(len(L))), [M(str(x)) for x in {len(L) - 1, len(L) + 1, sum(L)} - {len(L)}])
def py2(r):
    a, b = r.randint(-9, 9), r.randint(1, 9); k = r.randint(0, 2)
    if k == 0: return (f"La fonction Python « def f(x): return {b}*x - {b+1} » renvoie pour f({a}) :", M(str(b * a - b - 1)), [M(str(x)) for x in {b * a + b + 1, b * (a - b - 1), b * a} - {b * a - b - 1}])
    if k == 1: return (f"« def f(x): return x**2 - {b} ». Que vaut f({a}) ?", M(str(a * a - b)), [M(str(x)) for x in {2 * a - b, -(a * a) - b, a * a + b} - {a * a - b}])
    return (f"« def signe(x): if x >= 0: return 'positif' else: return 'négatif' ». Que renvoie signe({a}) ?", "'positif'" if a >= 0 else "'négatif'", ["'négatif'" if a >= 0 else "'positif'", "'nul'", str(a)])
def au(r):
    k = r.randint(0, 7)
    if k == 0:
        p, n = r.choice([10, 20, 25, 50, 5, 1]), r.choice([40, 60, 80, 120, 200, 360, 500]); return (f"{p} % de {n} = ?", F(n * p / 100), [F(n / p if n % p == 0 and n // p != n * p / 100 else n * p / 10), F(p + n), F(n - n * p / 100)])
    if k == 1:
        a, b = r.randint(1, 9), r.randint(2, 9); return (f"${a} \\times \\dfrac{{1}}{{{b}}} = $", fr(a, b), [fr(1, a * b), fr(a + 1, b), fr(b, a)])
    if k == 2:
        x = round(r.randint(1, 999) / 100, 2); return (f"${f(x)}\\text{{ km}} = \\ldots\\text{{ m}}$", F(x * 1000), [F(x * 100), F(round(x / 1000, 5)), F(x * 10000)])
    if k == 3:
        a, b = r.randint(2, 9), r.randint(2, 9); return (f"$\\dfrac{{{a}}}{{{b}}} \\times {b*r.randint(2,5)}$ ; le résultat est-il entier ?", "oui", ["non", "seulement si a est pair", "on ne peut pas savoir"]) if False else (f"$\\dfrac{{{a}}}{{{b}}} + \\dfrac{{{a}}}{{{b}}} = $", FR(Fr(2 * a, b)), [fr(2 * a, 2 * b), fr(a * a, b * b), fr(a, 2 * b)])
    if k == 4:
        a = r.randint(11, 99); return (f"${a}^2 - {a-1}^2 = $", M(str(2 * a - 1)), [M("1"), M(str(2 * a)), M(str((a - (a - 1))**2 + 2))])
    if k == 5:
        x = r.randint(2, 30) * 5; return (f"Ordre de grandeur de ${x} \\times {f(round(x/100+0.02,2))}$ ?", M(f(round(x * x / 100, -1) if x * x / 100 > 50 else round(x * x / 100)))if False else M(f(round(x * (x / 100 + 0.02) / 10) * 10 if x * (x / 100 + 0.02) > 50 else round(x * (x / 100 + 0.02)))), [M(f(round(x * (x / 100 + 0.02)) * 10)), M(f(round(x * (x / 100 + 0.02) / 10)) if round(x * (x / 100 + 0.02) / 10) else 2), M(f(x * 10))])
    if k == 6:
        h = r.randint(1, 5); m = r.choice([6, 12, 15, 18, 24, 30, 36, 42, 45, 48, 54]); return (f"${h}$ h ${m}$ min en heures décimales :", M(f(h + m / 60)), [M(f(h + m / 100)), M(f(h * 60 + m)), M(f(h + m / 60 + 0.1))])
    a, b = r.randint(-9, 9), r.randint(-9, 9); return (f"$({a}) \\times ({b}) + {a} = $", M(str(a * b + a)), [M(str(a * (b + 1) + 1)), M(str(-(a * b) + a)) if -(a * b) + a != a * b + a else M(str(a * b + a + 2)), M(str(a * b - a)) if a * b - a != a * b + a else M(str(a * b + 2 * a + 3))])
PLAN2 = [("num", "Intervalles : crochet tourné vers le nombre s'il est inclus ; l'intersection garde ce qui est commun.", a1, 5),
 ("num", "|x − a| est la distance entre x et a ; |x − a| ≤ r ⟺ x ∈ [a − r ; a + r].", a2, 4),
 ("num", "a^n × a^p = a^(n+p) ; (ab)^n = a^n b^n ; a^(−1) = 1/a.", a3, 4),
 ("num", "√(k²c) = k√c ; a/√a = √a ; (a + b)² = a² + 2ab + b² s'applique aux racines.", a4, 4),
 ("num", "Pour additionner des fractions algébriques, on réduit au même dénominateur (en le gardant non nul).", a5, 4),
 ("num", "Une équation quotient A/B = 0 équivaut à A = 0 et B ≠ 0 ; x² = dx ⟺ x(x − d) = 0.", a6, 5),
 ("num", "Inéquation du 1er degré : diviser par un négatif change le sens ; donne la solution sous forme d'intervalle.", a7, 5),
 ("num", "Un nombre pair s'écrit 2k, un impair 2k + 1 ; a est multiple de b s'il existe un entier k tel que a = kb.", a8, 5),
 ("geo", "Milieu de [AB] : ((xA + xB)/2 ; (yA + yB)/2).", b1, 5),
 ("geo", "Distance AB = √((xB − xA)² + (yB − yA)²) dans un repère orthonormé.", b2, 5),
 ("geo", "Coordonnées : AB→ (xB − xA ; yB − yA) ; u→ + v→ : on ajoute les coordonnées ; k·u→ : on les multiplie par k.", b3, 5),
 ("geo", "u→(x ; y) et v→(x' ; y') sont colinéaires si et seulement si det = xy' − yx' = 0.", b4, 5),
 ("geo", "Droite non verticale : y = mx + p, avec m = (yB − yA)/(xB − xA) et p l'ordonnée à l'origine.", b5, 6),
 ("geo", "Un point appartient à une droite si ses coordonnées vérifient l'équation de la droite.", b6, 4),
 ("fon", "Fonction carré : décroissante sur ]−∞ ; 0], croissante sur [0 ; +∞[ ; x² < c ⟺ −√c < x < √c.", c1, 6),
 ("fon", "Fonction inverse : décroissante sur ]−∞ ; 0[ et sur ]0 ; +∞[ ; deux nombres de même signe et leurs inverses sont rangés dans l'ordre contraire.", c2, 5),
 ("fon", "Fonction racine carrée : définie et croissante sur [0 ; +∞[ ; √x = a (a ≥ 0) ⟺ x = a².", c3, 4),
 ("fon", "Fonction cube : croissante sur ℝ ; x³ = c a une unique solution.", c4, 4),
 ("fon", "Un tableau de variations donne les extremums : maximum en haut d'une flèche montante puis descendante.", c5, 5),
 ("fon", "Signe de ax + b : nul en −b/a, du signe de a à droite de −b/a.", c6, 6),
 ("fon", "Calculer une image : remplace x par sa valeur entre parenthèses et respecte les priorités.", c7, 5),
 ("fon", "Ensemble de définition : pas de division par 0, racine carrée d'un nombre positif ou nul.", c8, 5),
 ("sta", "Taux d'évolution t = (V2 − V1)/V1 ; coefficient multiplicateur = 1 + t.", d1, 5),
 ("sta", "Proportion de proportion : on multiplie les proportions (30 % de 40 % = 12 %).", d2, 5),
 ("sta", "Q1 : plus petite valeur telle qu'au moins 25 % des données lui sont inférieures ou égales ; Q3 de même avec 75 %.", d3, 5),
 ("sta", "P(A ∪ B) = P(A) + P(B) − P(A ∩ B) ; P(Ā) = 1 − P(A).", d4, 6),
 ("sta", "Fréquence observée = effectif ÷ nombre d'essais ; elle se rapproche de la probabilité quand le nombre d'essais augmente.", d5, 5),
 ("log", "ℕ ⊂ ℤ ⊂ 𝔻 ⊂ ℚ ⊂ ℝ ; un contre-exemple suffit à prouver qu'une affirmation générale est fausse ; non(A ou B) = non A et non B.", lg, 3),
 ("log", "A ∩ B : éléments communs ; A ∪ B : éléments de A ou de B ; une implication fausse se prouve par un contre-exemple.", lg2, 5),
 ("algo", "range(n) donne 0, 1, …, n − 1 ; a % b est le reste, a // b le quotient de la division euclidienne.", py1, 5),
 ("algo", "Une fonction Python définie par def renvoie la valeur après return ; une instruction if choisit une branche.", py2, 5),
 ("aut", "Automatismes : pourcentages simples, fractions, conversions, ordres de grandeur, calcul mental.", au, 8)]
for th, h, mk, k in PLAN2:
    many(th, h, mk, k, 20000 + sum(map(ord, h)) % 9973)
