# ---------- 3e : programme de mathématiques du cycle 4 (BO 2025), classe de 3e
def Z(x):
    if isinstance(x, Fr): return FR(x)
    return M(str(x))
def sg(b): return f"+ {b}" if b >= 0 else f"- {-b}"
def P(x): return f"({x})" if x < 0 else f"{x}"
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113]
def isp(n): return n > 1 and all(n % p for p in range(2, int(n**.5) + 1))
def t1(r):
    p = r.choice(PR[3:]); comp = [x for x in range(p - 12, p + 13) if x > 3 and not isp(x)]
    if r.random() < .6:
        L = r.sample(comp, 3)
        return (f"Parmi {', '.join(str(x) for x in sorted([p] + L))}, lequel est premier ?", M(str(p)), [M(str(x)) for x in L])
    n = r.choice(comp); d = min(q for q in range(2, n) if n % q == 0)
    return (f"Le nombre {n} n'est pas premier car il est divisible par :", M(str(d)), [M(str(x)) for x in {1, n, d + 1 if n % (d + 1) else d + 2, 11 if n % 11 else 13} - {d}])
def fact(n):
    out = {}; p = 2
    while n > 1:
        while n % p == 0: out[p] = out.get(p, 0) + 1; n //= p
        p += 1
    return out
def fs(d): return " \\times ".join(f"{p}^{{{e}}}" if e > 1 else f"{p}" for p, e in sorted(d.items()))
def t2(r):
    n = 1
    for _ in range(r.randint(3, 6)): n *= r.choice([2, 2, 3, 3, 5, 7, 11])
    if n > 5000: raise ValueError
    d = fact(n); w = []
    p0 = min(d)
    d2 = dict(d); d2[p0] += 1; w.append(fs(d2))
    d3 = dict(d); k = max(d); d3[k] = d3[k] - 1 or 1; d3[3 if 3 not in d else 5] = 1; w.append(fs(d3))
    w.append(" \\times ".join(str(p) for p in sorted(d)))
    return (f"Décomposition en produit de facteurs premiers de {f(n).replace(chr(92)+',', ' ')} :", M(fs(d)), [M(x) for x in w if x != fs(d)])
def t3(r):
    a, b = r.randint(2, 30), r.randint(2, 30)
    if math.gcd(a, b) != 1: raise ValueError
    k = r.choice([6, 12, 14, 15, 18, 21, 22, 24, 35, 45])
    q = Fr(a, b)
    return (f"La forme irréductible de $\\dfrac{{{a*k}}}{{{b*k}}}$ est :", FR(q), [fr(a * k // math.gcd(k, 2), b * k // math.gcd(k, 2)) if math.gcd(k, 2) > 1 else fr(a * 2, b * 2), fr(a + 1, b), fr(b, a), fr(a * 3, b * 3)])
def t4(r):
    k = r.randint(0, 3)
    if k == 0:
        a = r.randint(2, 20); return (f"$\\sqrt{{{a*a}}} = $", M(str(a)), [M(str(x)) for x in {a * a // 2, 2 * a, a + 1, a * a} - {a}])
    if k == 1:
        a, b = r.choice([(2, 2), (2, 3), (3, 2), (5, 2), (4, 3), (3, 5), (2, 5), (6, 2), (7, 2), (10, 3), (3, 3), (4, 5)])
        return (f"Simplifie $\\sqrt{{{a*a*b}}}$.", M(f"{a}\\sqrt{{{b}}}"), [M(f"{b}\\sqrt{{{a}}}"), M(f"{a*a}\\sqrt{{{b}}}"), M(f"\\sqrt{{{a}}}\\sqrt{{{b}}}")])
    if k == 2:
        a = r.randint(2, 15)
        return (f"$(\\sqrt{{{a}}})^2 = $", M(str(a)), [M(str(a * a)), M(f"\\sqrt{{{a}}}"), M(str(2 * a))])
    a, b = r.choice([(4, 9), (9, 16), (16, 25), (25, 36), (36, 64), (64, 36), (4, 25), (9, 100), (81, 4), (49, 4)])
    return (f"$\\sqrt{{{a}}} + \\sqrt{{{b}}} = $", M(str(int(a**.5 + b**.5))), [M(f"\\sqrt{{{a+b}}}"), M(str(int(a**.5 * b**.5))), M(str(int(a**.5 + b**.5) + 1))])
def t5(r):
    a, b = r.randint(1, 9), r.randint(1, 12); k = r.randint(0, 2)
    A = "x" if a == 1 else f"{a}x"
    if k == 0: return (f"Développe $({A} + {b})^2$.", M(f"{a*a}x^2 + {2*a*b}x + {b*b}"), [M(f"{a*a}x^2 + {b*b}"), M(f"{a}x^2 + {2*a*b}x + {b*b}"), M(f"{a*a}x^2 + {a*b}x + {b*b}")])
    if k == 1: return (f"Développe $({A} - {b})^2$.", M(f"{a*a}x^2 - {2*a*b}x + {b*b}"), [M(f"{a*a}x^2 - {b*b}"), M(f"{a*a}x^2 + {2*a*b}x - {b*b}"), M(f"{a*a}x^2 - {a*b}x + {b*b}")])
    return (f"Développe $({A} + {b})({A} - {b})$.", M(f"{a*a}x^2 - {b*b}"), [M(f"{a*a}x^2 + {b*b}"), M(f"{a*a}x^2 - {2*a*b}x - {b*b}"), M(f"{a}x^2 - {b*b}")])
def t6(r):
    a, b = r.randint(1, 9), r.randint(1, 12); k = r.randint(0, 1)
    A = "x" if a == 1 else f"{a}x"
    if k == 0: return (f"Factorise ${a*a}x^2 - {b*b}$.", M(f"({A} - {b})({A} + {b})"), [M(f"({A} - {b})^2"), M(f"({A} + {b})^2"), M(f"{a}x({a}x - {b*b})")])
    return (f"Factorise ${a*a}x^2 + {2*a*b}x + {b*b}$.", M(f"({A} + {b})^2"), [M(f"({A} - {b})^2"), M(f"({A} - {b})({A} + {b})"), M(f"({a*a}x + {b})^2")])
def t7(r):
    a, b, c, d = r.randint(1, 5), r.randint(-9, 9), r.randint(1, 5), r.randint(-9, 9)
    s1, s2 = Fr(-b, a), Fr(-d, c)
    if s1 == s2: raise ValueError
    A = "x" if a == 1 else f"{a}x"; C = "x" if c == 1 else f"{c}x"
    def S(u, v): return M(f"{u.numerator if u.denominator == 1 else chr(92)+'dfrac{'+str(abs(u.numerator))+'}{'+str(u.denominator)+'}' if u > 0 else '-'+chr(92)+'dfrac{'+str(abs(u.numerator))+'}{'+str(u.denominator)+'}'} \\text{{ et }} {v.numerator if v.denominator == 1 else chr(92)+'dfrac{'+str(abs(v.numerator))+'}{'+str(v.denominator)+'}' if v > 0 else '-'+chr(92)+'dfrac{'+str(abs(v.numerator))+'}{'+str(v.denominator)+'}'}")
    return (f"Les solutions de $({A} {sg(b)})({C} {sg(d)}) = 0$ sont :", S(s1, s2), [S(-s1, -s2), S(Fr(b, 1), Fr(d, 1)) if (b, d) != (s1, s2) else S(s1 + 1, s2), S(-s1, s2) if s1 else S(s1 + 1, s2 + 1)])
def t8(r):
    a = r.choice([r.randint(1, 20)**2, r.randint(2, 60), -r.randint(1, 50), 0])
    b = r.randint(1, 30)
    eq = pick(r, f"x^2 = {a}", f"x^2 + {b} = {a+b}", f"x^2 - {b} = {a-b}")
    if a > 0:
        s = int(a**.5)
        ans = f"${s}$ et $-{s}$" if s * s == a else f"$\\sqrt{{{a}}}$ et $-\\sqrt{{{a}}}$"
        return (f"Les solutions de ${eq}$ sont :", ans, [f"${s}$ seulement" if s * s == a else f"$\\sqrt{{{a}}}$ seulement", "aucune solution", f"${a//2 if a > 1 else 2}$ et $-{a//2 if a > 1 else 2}$" if a // 2 != s else f"${a}$ et $-{a}$"])
    if a == 0: return (f"Les solutions de ${eq}$ sont :", "$0$ seulement", ["$0$ et $1$", "aucune solution", "$1$ et $-1$"])
    return (f"L'équation ${eq}$ a :", "aucune solution", [f"deux solutions : ${int((-a)**.5)}$ et $-{int((-a)**.5)}$", f"une solution : $-{int((-a)**.5)}$", f"une solution : ${a}$"])
def t9(r):
    a = r.choice([x for x in range(-6, 7) if x]); b, c = r.randint(-10, 10), r.randint(-10, 10)
    s = Fr(c - b, a); op = r.choice(["<", ">", "\\leq", "\\geq"])
    inv = {"<": ">", ">": "<", "\\leq": "\\geq", "\\geq": "\\leq"}
    o = op if a > 0 else inv[op]
    A = {1: "x", -1: "-x"}.get(a, f"{a}x")
    sv = FR(s)[1:-1]
    return (f"Les solutions de ${A} {sg(b)} {op} {c}$ sont les nombres $x$ tels que :", M(f"x {o} {sv}"), [M(f"x {inv[o]} {sv}"), M(f"x {o} {FR(-s)[1:-1]}") if s else M(f"x {o} 1"), M(f"x {o} {FR(Fr(c + b, a))[1:-1]}") if Fr(c + b, a) != s else M(f"x {inv[o]} {FR(s + 1)[1:-1]}")])
def t10(r):
    a, b, c = r.randint(1, 9), r.randint(2, 6), r.randint(1, 9); x = r.randint(-5, 10)
    v = (x + a) * b - c
    return (f"Programme : choisir un nombre ; ajouter {a} ; multiplier par {b} ; soustraire {c}. Avec {x} au départ, on obtient :", Z(v), [Z(t) for t in {x + a * b - c, (x + a) * (b - c), v + c, (x * b + a) - c} - {v}])
def t11(r):
    a, n, p = r.randint(2, 7), r.randint(2, 6), r.randint(2, 5); k = r.randint(0, 2)
    if k == 0: return (f"${a}^{{{n}}} \\times {a}^{{{p}}} = $", M(f"{a}^{{{n+p}}}"), [M(f"{a}^{{{n*p}}}"), M(f"{a*a}^{{{n+p}}}"), M(f"{a}^{{{abs(n-p)}}}") if n != p else M(f"{2*a}^{{{n}}}")])
    if k == 1: return (f"$({a}^{{{n}}})^{{{p}}} = $", M(f"{a}^{{{n*p}}}"), [M(f"{a}^{{{n+p}}}") if n + p != n * p else M(f"{a}^{{{n*p+1}}}"), M(f"{a*p}^{{{n}}}"), M(f"{a}^{{{n**p}}}") if n**p != n * p else M(f"{a+1}^{{{n*p}}}")])
    return (f"$\\dfrac{{{a}^{{{n+p}}}}}{{{a}^{{{p}}}}} = $", M(f"{a}^{{{n}}}"), [M(f"{a}^{{{n+2*p}}}"), M(f"1^{{{n}}}"), M(f"{a}^{{{(n+p)//p}}}") if (n + p) // p != n else M(f"{a}^{{{n+1}}}")])
CTXG = [("{n} a {a} coquillages et {b} perles. Elle veut faire le plus grand nombre de colliers identiques en utilisant tout. Combien de colliers ?", "g"),
        ("Un fleuriste a {a} roses et {b} tulipes pour des bouquets identiques utilisant toutes les fleurs. Nombre maximal de bouquets ?", "g"),
        ("On veut carreler une pièce de {a} cm sur {b} cm avec des carreaux carrés les plus grands possibles, sans découpe. Côté du carreau ?", "g"),
        ("Plus grand diviseur commun de {a} et {b} ?", "g")]
def t12(r):
    t, _ = r.choice(CTXG); g = r.randint(2, 30); x, y = r.randint(2, 12), r.randint(2, 12)
    if math.gcd(x, y) != 1 or x == y: raise ValueError
    a, b = g * x, g * y
    return (t.format(n=r.choice(NOMS), a=a, b=b), M(str(g)), [M(str(v)) for v in {x, y, x + y, a * b // g // g, g * 2} - {g}])
def u1(r):
    a = r.choice([x for x in range(-9, 10) if x]) * r.choice([1, 1, 0.5]); x = r.randint(1, 12)
    return (pick(r, f"$f$ est une fonction linéaire telle que $f({x}) = {f(a*x)}$. Son coefficient est :", f"Une fonction linéaire transforme ${x}$ en ${f(a*x)}$. Quel est son coefficient ?"), F(a), [F(round(x / (a * x), 3)) if a * x else F(1), F(a * x - x), F(-a)])
def u2(r):
    a, b = r.randint(-6, 6), r.randint(-9, 9); x1, x2 = r.sample(range(-5, 8), 2)
    if a == 0: raise ValueError
    y1, y2 = a * x1 + b, a * x2 + b
    A = {1: "x", -1: "-x"}.get(a, f"{a}x")
    return (f"La fonction affine $f$ vérifie $f({x1}) = {y1}$ et $f({x2}) = {y2}$. Alors :", M(f"f(x) = {A} {sg(b)}"), [M(f"f(x) = {-a}x {sg(b)}"), M(f"f(x) = {A} {sg(-b)}") if b else M(f"f(x) = {A} + 1"), M(f"f(x) = {b}x {sg(a)}") if a != b else M(f"f(x) = {A} {sg(b+1)}")])
def u3(r):
    a, b = r.choice([x for x in range(-7, 8) if x]), r.randint(-10, 10); x = r.randint(-6, 6)
    A = {1: "x", -1: "-x"}.get(a, f"{a}x"); y = a * x + b
    if r.random() < .5: return (f"$g(x) = {A} {sg(b)}$. Image de ${x}$ ?", Z(y), [Z(t) for t in {a + x + b, -y if y else 4, a * x - b, y + a} - {y}])
    return (f"$g(x) = {A} {sg(b)}$. Antécédent de ${y}$ ?", Z(x), [Z(t) for t in {a * y + b, -x if x else 3, x + 1} - {x}])
def u4(r):
    a, b = r.choice([x for x in range(-7, 8) if x]), r.randint(-10, 10)
    A = {1: "x", -1: "-x"}.get(a, f"{a}x"); k = r.randint(0, 2)
    if k == 0: return (f"La droite représentant $f(x) = {A} {sg(b)}$ coupe l'axe des ordonnées en :", M(f"(0\\,;\\,{b})"), [M(f"({b}\\,;\\,0)"), M(f"(0\\,;\\,{a})"), M(f"(0\\,;\\,{-b})") if b else M("(1\\,;\\,0)")])
    if k == 1: return (f"La fonction $f(x) = {A} {sg(b)}$ est :", "croissante" if a > 0 else "décroissante", ["décroissante" if a > 0 else "croissante", "constante", "croissante puis décroissante"])
    return (f"Le coefficient directeur de la droite d'équation $y = {A} {sg(b)}$ est :", M(str(a)), [M(str(b)), M(str(-a)), M(str(a + b)) if a + b not in (a, b, -a) else M(str(a * 2))])
def u5(r):
    p, q = r.choice([10, 20, 25, 50, 5, 30]), r.choice([10, 20, 25, 50, 5, 30]); s1, s2 = r.choice([1, -1]), r.choice([1, -1])
    c = (1 + s1 * p / 100) * (1 + s2 * q / 100); g = round((c - 1) * 100, 2)
    st = f"Un prix subit une {'hausse' if s1 > 0 else 'baisse'} de {p} % puis une {'hausse' if s2 > 0 else 'baisse'} de {q} %. Évolution globale ?"
    def E(x): return f"{'hausse' if x > 0 else 'baisse'} de {f(abs(x)).replace('{,}', ',')} %" if x else "aucune évolution"
    return (st, E(g), [E(s1 * p + s2 * q) if s1 * p + s2 * q != g else E(g + 1), E(-g) if g else E(1), E(round(g + s1 * p * q / 100, 2)) if round(g + s1 * p * q / 100, 2) != g else E(g - 2)])
def u6(r):
    a, b, c = r.randint(2, 12), r.randint(10, 60), r.randint(3, 20)
    if c <= a: raise ValueError
    n = Fr(b, c - a)
    if n.denominator != 1 or n < 2: raise ValueError
    n = int(n)
    return (pick(r, f"Tarif A : {c} € par séance. Tarif B : abonnement de {b} € puis {a} € par séance. À partir de combien de séances les deux tarifs sont-ils égaux ?", f"Location de kayak à {r.choice(LIEUX)} : {c} €/h sans adhésion, ou {b} € d'adhésion puis {a} €/h. Pour combien d'heures le prix est-il le même ?"), M(str(n)), [M(str(x)) for x in {b // a if b // a != n else n + 2, n + 1, n - 1 if n > 1 else n + 3, b // c if b // c not in (n,) else n + 4} - {n}])
def u7(r):
    a = r.randint(2, 15) * r.choice([1, -1]); x, y = r.sample(range(2, 10), 2)
    return (f"$f$ est linéaire et $f({x}) = {a*x}$. Que vaut $f({y})$ ?", Z(a * y), [Z(t) for t in {a * x + y, a * y + a, x * y, -a * y} - {a * y}])
def u8(r):
    k = r.randint(0, 2)
    if k == 0:
        d, t = r.randint(2, 40), r.choice([2, 4, 5, 10, 20])
        return (f"Un robinet a un débit de {d} L/min. Quel volume s'écoule en {t} min ?", F(d * t, "L"), [F(x, "L") for x in (d + t, round(d / t, 2), d * t * 60)])
    if k == 1:
        rho, v = r.choice([(1, "l'eau"), (2.7, "l'aluminium"), (7.8, "le fer"), (0.9, "la glace")]), r.randint(2, 50)
        return (f"La masse volumique de {rho[1]} est {f(rho[0]).replace('{,}', ',')} g/cm³. Masse de {v} cm³ ?", F(round(rho[0] * v, 2), "g"), [F(round(x, 2), "g") for x in (v / rho[0] if rho[0] != 1 else v + 1, rho[0] + v, rho[0] * v * 10)])
    c, d = r.choice([4, 5, 6, 7, 8]), r.choice([100, 200, 250, 300, 450, 500])
    return (f"Une voiture consomme {c} L aux 100 km. Combien pour {d} km ?", F(c * d / 100, "L"), [F(x, "L") for x in (c * d, round(100 * c / d, 2), c + d / 100)])
def u9(r):
    p = r.choice([10, 20, 25, 50, 60, 5, 15, 30, 40]); s_ = r.choice([1, -1]); x = r.randint(2, 80) * r.choice([1, 2, 5, 10])
    fin = Fr(x * (100 + s_ * p), 100)
    if fin.denominator not in (1, 2, 4, 5, 10): raise ValueError
    fv = float(fin)
    return (f"Après une {'hausse' if s_ > 0 else 'baisse'} de {p} %, un article coûte {f(fv).replace('{,}', ',')} €. Prix avant {'la hausse' if s_ > 0 else 'la baisse'} ?", F(x, "€"), [F(round(fv - s_ * p, 2), "€"), F(round(fv * (1 - s_ * p / 100), 2), "€"), F(x + p, "€")])
def v1(r):
    k = r.choice([2, 3, 4, 5, 1.5, 2.5]); AM, AN = r.randint(2, 12), r.randint(2, 12); MN = r.randint(2, 12)
    AB = AM * k; AC = AN * k
    t = r.randint(0, 1)
    if t == 0: return (f"(MN) // (BC), M ∈ [AB], N ∈ [AC], AM = {AM}, AB = {f(AB)}, MN = {MN}. Combien vaut BC ?", F(MN * k), [F(round(MN / k, 2)), F(MN + AB - AM), F(round(MN * AB / AN, 2)) if round(MN * AB / AN, 2) != MN * k else F(MN * k + 1)])
    return (f"Dans la configuration de Thalès, (MN) // (BC), AM = {AM}, AB = {f(AB)} et AN = {AN}. AC vaut :", F(AN * k), [F(round(AN / k, 2)), F(AN + AB - AM), F(AB + AN)])
def v2(r):
    a, b, c, d = r.randint(2, 9), r.randint(10, 20), r.randint(2, 9), r.randint(10, 20)
    par = Fr(a, b) == Fr(c, d)
    if r.random() < .5 and not par: d = Fr(b * c, a); d = d if d.denominator == 1 else None
    if d is None: raise ValueError
    d = int(d); par = Fr(a, b) == Fr(c, d)
    return (f"A, M, B et A, N, C sont alignés dans le même ordre ; AM = {a}, AB = {b}, AN = {c}, AC = {d}. Les droites (MN) et (BC) sont-elles parallèles ?", "oui" if par else "non", ["non" if par else "oui", "on ne peut pas savoir", "seulement si ABC est rectangle"])
TRIG = {"cos": math.cos, "sin": math.sin, "tan": math.tan}
def v3(r):
    ang = r.randint(15, 75); fn = r.choice(["cos", "sin", "tan"]); L = r.randint(3, 20)
    v = TRIG[fn](math.radians(ang)); k = r.randint(0, 1)
    rel = {"cos": ("adjacent", "l'hypoténuse"), "sin": ("opposé", "l'hypoténuse"), "tan": ("opposé", "le côté adjacent")}[fn]
    if k == 0:
        res = L * v
        return (f"Triangle rectangle : angle de ${ang}°$, {rel[1]} mesure {L} cm. Le côté {rel[0]} à l'angle mesure environ :", F(round(res, 1), "cm"), [F(round(L / v, 1), "cm"), F(round(L * TRIG[{'cos': 'sin', 'sin': 'cos', 'tan': 'sin'}[fn]](math.radians(ang)), 1), "cm"), F(round(res + 1, 1), "cm")])
    res = L / v
    return (f"Triangle rectangle : angle de ${ang}°$, le côté {rel[0]} mesure {L} cm. {rel[1][0].upper()+rel[1][1:]} mesure environ :", F(round(res, 1), "cm"), [F(round(L * v, 1), "cm"), F(round(res + 2, 1), "cm"), F(round(L / TRIG['cos' if fn != 'cos' else 'sin'](math.radians(ang)), 1), "cm")])
def v4(r):
    a, b = r.randint(2, 15), r.randint(2, 15); fn = r.choice(["cos", "tan", "sin"])
    if fn != "tan" and a >= b: a, b = b - 1 if b > 2 else 1, b
    if a <= 0 or a == b: raise ValueError
    x = {"cos": math.acos, "sin": math.asin, "tan": math.atan}[fn](a / b); d = round(math.degrees(x))
    rel = {"cos": "côté adjacent / hypoténuse", "sin": "côté opposé / hypoténuse", "tan": "côté opposé / côté adjacent"}[fn]
    return (f"Dans un triangle rectangle, {rel} = {a}/{b}. L'angle mesure environ :", M(f"{d}°"), [M(f"{90-d}°") if 90 - d != d else M(f"{d+10}°"), M(f"{d+5}°"), M(f"{round(math.degrees(math.atan(a/b))) if fn != 'tan' else round(math.degrees(math.asin(min(a/b,1))))}°") if fn != "tan" or a < b else M(f"{d-7}°")])
def v5(r):
    k = r.choice([2, 3, -2, -1, 0.5, -0.5, 4, 1.5]); L = r.randint(2, 15); t = r.randint(0, 1)
    if t == 0: return (f"Une homothétie de rapport ${f(k)}$ transforme un segment de {L} cm en un segment de :", F(abs(k) * L, "cm"), [F(k * L, "cm") if k < 0 else F(L + k, "cm"), F(round(L / abs(k), 2), "cm"), F(abs(k) * L + 1, "cm")])
    return (f"Une homothétie de rapport ${f(k)}$ multiplie les aires par :", F(k * k), [F(abs(k)), F(2 * abs(k)), F(k * k * abs(k))])
def v6(r):
    R_ = r.randint(1, 15); t = r.randint(0, 1); u = r.choice(["cm", "m", "dm", "mm"]); dia = r.random() < .4
    don = f"de diamètre {2*R_} {u}" if dia else f"de rayon {R_} {u}"
    if t == 0: return (f"Aire d'une sphère {don} (valeur exacte) ?", M(f"{4*R_*R_}\\pi\\text{{ {u}}}^2"), [M(f"{R_*R_}\\pi\\text{{ {u}}}^2"), M(f"{2*R_*R_}\\pi\\text{{ {u}}}^2"), M(f"{16*R_*R_}\\pi\\text{{ {u}}}^2")])
    v = Fr(4 * R_**3, 3)
    return (f"Volume d'une boule {don} (valeur exacte) ?", M(f"{FR(v)[1:-1]}\\pi\\text{{ {u}}}^3"), [M(f"{4*R_*R_}\\pi\\text{{ {u}}}^3"), M(f"{FR(Fr(R_**3, 3))[1:-1]}\\pi\\text{{ {u}}}^3"), M(f"{FR(Fr(32*R_**3, 3))[1:-1]}\\pi\\text{{ {u}}}^3")])
def v7(r):
    a, b, c = r.randint(2, 15), r.randint(2, 15), r.randint(2, 15); t = r.randint(0, 2)
    if t == 0: return (f"On coupe un pavé droit de {a} cm × {b} cm × {c} cm par un plan parallèle à la face de {a} cm × {b} cm. La section est :", f"un rectangle de {a} cm sur {b} cm", [f"un rectangle de {a} cm sur {c} cm", f"un rectangle de {b} cm sur {c} cm", "un triangle"])
    if t == 1: return (f"On coupe un cylindre de rayon {a} cm par un plan parallèle à sa base. La section est :", f"un disque de rayon {a} cm", [f"un disque de rayon {a*2} cm", "un rectangle", "une ellipse quelconque"])
    d = r.randint(1, a - 1) if a > 1 else 1
    rr = round(math.sqrt(a * a - d * d), 2)
    return (f"Une boule de rayon {a} cm est coupée par un plan à {d} cm du centre. Rayon de la section (cercle) ?", F(rr, "cm"), [F(a - d, "cm"), F(round(math.sqrt(a * a + d * d), 2), "cm"), F(a, "cm")])
def v8(r):
    la, lo = r.randint(1, 80), r.randint(1, 179); ns, eo = r.choice(["N", "S"]), r.choice(["E", "O"])
    t = r.randint(0, 1)
    if t == 0: return (f"Un point de coordonnées ({la}° {ns} ; {lo}° {eo}) a pour latitude :", f"{la}° {ns}", [f"{lo}° {eo}", f"{la}° {'S' if ns == 'N' else 'N'}", f"{90-la}° {ns}"])
    return (f"Nouméa est vers 22° S et 166° E. Un lieu à 22° S et {lo}° O est :", "sur le même parallèle que Nouméa", ["sur le même méridien que Nouméa", "dans l'hémisphère nord", "à l'équateur"])
def w1(r):
    k = r.randint(0, 4)
    if k == 3:
        r1, b1 = r.randint(2, 7), r.randint(1, 7); t = r1 + b1
        return (f"Une urne contient {r1} boules rouges et {b1} vertes. On tire deux boules successivement, sans remise. Probabilité de deux rouges ?", FR(Fr(r1 * (r1 - 1), t * (t - 1))), [FR(Fr(r1 * r1, t * t)), FR(Fr(r1, t)), FR(Fr(r1 - 1, t))])
    if k == 4:
        n = r.randint(2, 6); nom = r.choice(["Pile", "Face"])
        return (f"On lance {n} fois une pièce équilibrée. Probabilité d'obtenir au moins une fois {nom} ?", FR(1 - Fr(1, 2**n)), [fr(1, 2**n), fr(1, 2), FR(Fr(n, 2**n)) if Fr(n, 2**n) != 1 - Fr(1, 2**n) else fr(1, 3)])
    if k == 0:
        a, b = r.randint(1, 6), r.randint(1, 6); s = r.randint(3, 11)
        nb = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == s)
        return (f"On lance deux dés équilibrés et on fait la somme. Probabilité d'obtenir {s} ?", FR(Fr(nb, 36)), [fr(1, 11), FR(Fr(nb + 1, 36)), fr(nb, 12) if nb != 3 else fr(1, 6)])
    if k == 1:
        r1, b1 = r.randint(1, 6), r.randint(1, 6)
        t = r1 + b1
        return (f"Une urne contient {r1} boules rouges et {b1} noires. On tire une boule, on la remet, puis on en tire une seconde. Probabilité de deux rouges ?", FR(Fr(r1 * r1, t * t)), [FR(Fr(r1, t)), FR(Fr(2 * r1, t)) if 2 * r1 < t else FR(Fr(r1, 2 * t)), FR(Fr(r1 * (r1 - 1), t * (t - 1))) if r1 > 1 else FR(Fr(1, t * t + 1))])
    n = r.randint(2, 4)
    return (f"On lance {n} fois une pièce équilibrée. Probabilité d'obtenir {n} fois Face ?", fr(1, 2**n), [fr(1, 2 * n), fr(1, 2), fr(n, 2**n)])
def w2(r):
    v = [r.randint(1, 20) for _ in range(r.randint(5, 9))]; n = len(v); s = sorted(v)
    med = Fr(s[n // 2]) if n % 2 else Fr(s[n // 2 - 1] + s[n // 2], 2)
    mean = Fr(sum(v), n)
    if mean.denominator not in (1, 2, 4, 5): raise ValueError
    k = r.randint(0, 1); lst = " ; ".join(map(str, v))
    if k == 0: return (f"Série : {lst}. Moyenne ?", F(float(mean)), [F(float(med)) if med != mean else F(float(mean) + 1), F(sum(v)), F(float(mean) + 0.5)])
    return (f"Série : {lst}. La médiane est :", F(float(med)), [F(float(mean)) if med != mean else F(float(med) + 1), F(s[n // 2 + 1] if n // 2 + 1 < n else s[0]) if Fr(s[n // 2 + 1] if n // 2 + 1 < n else s[0]) != med else F(float(med) + 2), F(max(v) - min(v)) if max(v) - min(v) != med else F(float(med) - 1)])
def w3(r):
    e = [r.randint(1, 12) for _ in range(4)]; vals = sorted(r.sample(range(8, 20), 4))
    tab = " ; ".join(f"{v} min : {x} élèves" for v, x in zip(vals, e))
    k = r.randint(0, 1)
    if k == 0: return (f"Temps de trajet ({tab}). Combien d'élèves mettent au plus {vals[2]} min ?", M(str(sum(e[:3]))), [M(str(x)) for x in {e[2], sum(e[:2]), sum(e)} - {sum(e[:3])}])
    tot = sum(e); return (f"Temps de trajet ({tab}). Fréquence des élèves mettant {vals[0]} min ?", FR(Fr(e[0], tot)), [fr(e[0], 100), FR(Fr(tot - e[0], tot)) if tot - e[0] != e[0] else fr(1, 3), fr(1, 4) if Fr(e[0], tot) != Fr(1, 4) else fr(1, 5)])
def w4(r):
    a, b = r.randint(1, 9), r.randint(2, 20); k = r.randint(0, 2)
    if k == 0: return (f"Dans un tableur, la formule qui calcule la moyenne des cellules A1 à A{b} est :", f"=MOYENNE(A1:A{b})", [f"=SOMME(A1:A{b})", f"=MOYENNE(A1;A{b})", f"=A1+A{b}/2"])
    if k == 1: return (f"La cellule B{a} contient =3*A{a}+{b}. Si A{a} vaut {a}, B{a} affiche :", M(str(3 * a + b)), [M(str(3 * (a + b))), M(str(3 + a + b)), M(str(3 * a))])
    return (f"On recopie vers le bas la formule =A1*{b} écrite en B1. En B{a+1}, on obtient :", f"=A{a+1}*{b}", [f"=A1*{b}", f"=A{a+1}*{b+a}", f"=B{a}*{b}"])
def w5(r):
    p = Fr(r.randint(1, 19), 20); q = Fr(r.randint(1, 19), 20)
    if p + q >= 1: raise ValueError
    k = r.randint(0, 1)
    if k == 0: return (f"Dans une expérience, P(A) = {M(f(float(p)))}, P(B) = {M(f(float(q)))}, A et B incompatibles. P(A ou B) = ?", M(f(float(p + q))), [M(f(float(p * q))), M(f(float(1 - p - q))), M(f(float(abs(p - q)))) if p != q else M("0")])
    return (f"La probabilité de gagner à un jeu de la fête de {r.choice(LIEUX)} est {M(f(float(p)))}. Probabilité de perdre ?", M(f(float(1 - p))), [M(f(float(p))) if p != Fr(1, 2) else M("1"), M(f(float(1 + p))), M(f(float(p / 2)))])
def x1(r):
    a, b = r.randint(1, 10), r.randint(20, 100); k = r.randint(0, 1)
    if k == 0:
        x, n = a, 0
        while x < b: x *= 2; n += 1
        return (f"x vaut {a}. Tant que x < {b}, on double x. Combien de fois la boucle est-elle exécutée ?", M(str(n)), [M(str(v)) for v in {n + 1, n - 1 if n > 1 else n + 2, b // a} - {n}])
    s, i = 0, 0
    while s <= b: i += 1; s += i
    return (f"s = 0, i = 0. Tant que s ≤ {b} : i augmente de 1 et s augmente de i. Valeur finale de i ?", M(str(i)), [M(str(v)) for v in {i + 1, i - 1, s} - {i}])
def x2(r):
    x, y = r.randint(-200, 200) // 10 * 10, r.randint(-150, 150) // 10 * 10; dx, dy = r.randint(-9, 9) * 10, r.randint(-9, 9) * 10
    k = r.randint(0, 1)
    if k == 0: return (f"Un lutin est en ({x} ; {y}). Il exécute « ajouter {dx} à x » puis « ajouter {dy} à y ». Nouvelle position ?", f"({x+dx} ; {y+dy})", [f"({x+dy} ; {y+dx})", f"({x-dx} ; {y-dy})", f"({dx} ; {dy})"])
    n = r.randint(10, 99)
    return (f"« Si n est pair, afficher n ÷ 2, sinon afficher 3n + 1. » Avec n = {n}, le programme affiche :", M(str(n // 2 if n % 2 == 0 else 3 * n + 1)), [M(str(v)) for v in {3 * n + 1 if n % 2 == 0 else n // 2, n, n + 1} - {n // 2 if n % 2 == 0 else 3 * n + 1}])
PLAN3 = [("num", "Un nombre premier a exactement deux diviseurs : 1 et lui-même (2, 3, 5, 7, 11, 13…).", t1, 4),
 ("num", "Décomposer : on divise successivement par 2, 3, 5, 7… tant que c'est possible.", t2, 4),
 ("num", "Une fraction est irréductible quand numérateur et dénominateur n'ont plus de diviseur commun autre que 1.", t3, 3),
 ("num", "√(a²) = a pour a ≥ 0 ; √(ab) = √a × √b ; (√a)² = a ; √a + √b ≠ √(a + b).", t4, 4),
 ("num", "(a + b)² = a² + 2ab + b² ; (a − b)² = a² − 2ab + b² ; (a + b)(a − b) = a² − b².", t5, 6),
 ("num", "Factoriser avec les identités : a² − b² = (a − b)(a + b) ; a² + 2ab + b² = (a + b)².", t6, 5),
 ("num", "Un produit est nul si et seulement si l'un de ses facteurs est nul.", t7, 5),
 ("num", "x² = a : deux solutions √a et −√a si a > 0 ; une seule (0) si a = 0 ; aucune si a < 0.", t8, 4),
 ("num", "Inéquation : on résout comme une équation, mais on change le sens de l'inégalité si l'on multiplie ou divise par un négatif.", t9, 5),
 ("num", "Programme de calcul : applique les étapes dans l'ordre, sans oublier les parenthèses.", t10, 4),
 ("num", "a^n × a^p = a^(n+p) ; (a^n)^p = a^(np) ; a^n / a^p = a^(n−p).", t11, 4),
 ("num", "Le plus grand nombre de lots identiques est le plus grand diviseur commun aux deux quantités.", t12, 6),
 ("pfo", "Fonction linéaire f(x) = ax : a = f(x) ÷ x.", u1, 5),
 ("pfo", "Fonction affine f(x) = ax + b : a = (f(x2) − f(x1)) ÷ (x2 − x1), puis b = f(x1) − a·x1.", u2, 5),
 ("pfo", "Image : on calcule f(x) ; antécédent : on résout f(x) = y.", u3, 5),
 ("pfo", "y = ax + b : a est le coefficient directeur (a > 0 croissante, a < 0 décroissante), b l'ordonnée à l'origine.", u4, 4),
 ("pfo", "Évolutions successives : on multiplie les coefficients multiplicateurs (+20 % puis −20 % ≠ 0 %).", u5, 5),
 ("pfo", "Comparer deux tarifs : écris chaque prix comme une fonction du nombre de séances et résous l'égalité.", u6, 5),
 ("pfo", "Une fonction linéaire modélise une situation de proportionnalité : f(y) = a × y.", u7, 4),
 ("pfo", "Grandeurs quotients : débit (L/min), masse volumique (g/cm³), consommation (L/100 km) ; on multiplie par la grandeur de référence.", u8, 4),
 ("pfo", "Retrouver le prix initial : on divise par le coefficient multiplicateur (et non on soustrait le pourcentage).", u9, 4),
 ("geo", "Thalès : si (MN) // (BC), alors AM/AB = AN/AC = MN/BC.", v1, 7),
 ("geo", "Réciproque de Thalès : si AM/AB = AN/AC (points dans le même ordre), alors (MN) // (BC).", v2, 3),
 ("geo", "SOH CAH TOA : sin = opposé/hypoténuse, cos = adjacent/hypoténuse, tan = opposé/adjacent.", v3, 7),
 ("geo", "Pour retrouver un angle, on utilise arccos, arcsin ou arctan à la calculatrice (en degrés).", v4, 4),
 ("geo", "Homothétie de rapport k : longueurs multipliées par |k|, aires par k² ; si k < 0, la figure est retournée de l'autre côté du centre.", v5, 4),
 ("geo", "Sphère : aire 4πR² ; boule : volume 4/3 πR³.", v6, 4),
 ("geo", "Sections : pavé par un plan parallèle à une face → rectangle identique à la face ; boule → disque (r² = R² − d²).", v7, 3),
 ("geo", "Sur la Terre, la latitude (N/S) se repère par rapport à l'équateur, la longitude (E/O) par rapport au méridien de Greenwich.", v8, 2),
 ("ogd", "Deux épreuves : on fait un arbre ou un tableau ; probabilité d'un chemin = produit des probabilités.", w1, 6),
 ("ogd", "Moyenne = somme ÷ effectif ; médiane : valeur qui partage la série rangée en deux groupes de même effectif.", w2, 5),
 ("ogd", "Effectifs cumulés : on ajoute les effectifs des valeurs inférieures ou égales.", w3, 4),
 ("ogd", "Tableur : une formule commence par = ; en recopiant vers le bas, les références de ligne changent.", w4, 4),
 ("ogd", "Événements incompatibles : P(A ou B) = P(A) + P(B) ; événement contraire : 1 − P(A).", w5, 5),
 ("inf", "Boucle « tant que » : on répète tant que la condition est vraie ; compte les passages.", x1, 5),
 ("inf", "Dans Scratch, x est l'abscisse et y l'ordonnée du lutin ; une condition « si… sinon » choisit une branche.", x2, 5)]
for th, h, mk, k in PLAN3:
    many(th, h, mk, k, 30000 + sum(map(ord, h)) % 9973)
