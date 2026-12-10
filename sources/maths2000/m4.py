# ---------- 4e : programme de mathématiques du cycle 4 (BO 2025), classe de 4e
def Z(x):
    """entier ou fraction -> LaTeX"""
    if isinstance(x, Fr): return FR(x)
    return M(str(x))
def sg(b, first=False):
    if first: return f"{b}"
    return f"+ {b}" if b >= 0 else f"- {-b}"
def P(x): return f"({x})" if x < 0 else f"{x}"
def q1(r):
    a, b = r.randint(-12, 12), r.randint(-12, 12)
    if 0 in (a, b) or (a > 0 and b > 0): raise ValueError
    k = r.randint(0, 2)
    if k == 0: return (f"${P(a)} \\times {P(b)} = $", Z(a * b), [Z(-a * b), Z(a + b), Z(a * b + 1) if a * b + 1 != -a * b else Z(a * b - 2)])
    if k == 1:
        c = a * b; return (f"${P(c)} \\div {P(b)} = $", Z(a), [Z(-a), Z(c - b) if c - b not in (a, -a) else Z(a + 3), Z(b)] if b not in (a, -a) else (_ for _ in ()).throw(ValueError))
    c = r.randint(-5, 5) or 2
    v = a * b * c
    return (f"${P(a)} \\times {P(b)} \\times {P(c)} = $", Z(v), [Z(-v), Z(a + b + c) if a + b + c not in (v, -v) else Z(v + 1), Z(v + c)])
def q2(r):
    a, b, c, d = [r.randint(1, 12) for _ in range(4)]
    s = r.choice([1, -1])
    x, y = Fr(s * a, b), Fr(c, d)
    st = pick(r, f"${'-' if s < 0 else ''}\\dfrac{{{a}}}{{{b}}} \\times \\dfrac{{{c}}}{{{d}}} = $", f"Calcule et simplifie : ${'-' if s < 0 else ''}\\dfrac{{{a}}}{{{b}}} \\times \\dfrac{{{c}}}{{{d}}}$")
    w = [x + y, -x * y, Fr(s * (a + c), b + d), x * y * 2]
    return (st, FR(x * y), [FR(v) for v in w if v != x * y])
def q3(r):
    a, b, c, d = [r.randint(1, 12) for _ in range(4)]
    x, y = Fr(a, b), Fr(c, d)
    st = pick(r, f"$\\dfrac{{{a}}}{{{b}}} \\div \\dfrac{{{c}}}{{{d}}} = $", f"Diviser $\\dfrac{{{a}}}{{{b}}}$ par $\\dfrac{{{c}}}{{{d}}}$ donne :")
    w = [x * y, y / x, Fr(a * c, b * d) + 1]
    return (st, FR(x / y), [FR(v) for v in w if v != x / y])
def q4(r):
    b, d = r.sample([2, 3, 4, 5, 6, 7, 8, 9, 10, 12], 2); a, c = r.randint(1, 15), r.randint(1, 15)
    op = r.choice(["+", "-"])
    x, y = Fr(a, b), Fr(c, d); v = x + y if op == "+" else x - y
    w = [Fr(a + c if op == "+" else a - c, b + d), Fr(a + c if op == "+" else a - c, b * d), x - y if op == "+" else x + y, v + Fr(1, b * d)]
    return (f"$\\dfrac{{{a}}}{{{b}}} {op} \\dfrac{{{c}}}{{{d}}} = $", FR(v), [FR(t) for t in w if t != v])
def q5(r):
    n, p = r.randint(-6, 9), r.randint(-6, 9)
    k = r.randint(0, 3)
    if k == 0: return (f"$10^{{{n}}} \\times 10^{{{p}}} = $", M(f"10^{{{n+p}}}"), [M(f"10^{{{n*p}}}"), M(f"100^{{{n+p}}}"), M(f"10^{{{n-p}}}") if n - p != n + p else M(f"10^{{{n+p+1}}}")])
    if k == 1: return (f"$\\dfrac{{10^{{{n}}}}}{{10^{{{p}}}}} = $", M(f"10^{{{n-p}}}"), [M(f"10^{{{n+p}}}") if n + p != n - p else M(f"10^{{{n-p+1}}}"), M(f"10^{{{n*p}}}") if n * p != n - p else M(f"1^{{{n-p}}}"), M(f"1^{{{n-p}}}")])
    if k == 2:
        if n < 0: return (f"$10^{{{n}}}$ s'écrit :", M(f(10.0**n)), [M(f(-10**(-n))), M(f(10**(-n))), M(f(10.0**(n - 1)))])
        return (f"$10^{{{n}}}$ s'écrit :", M(f(10**n)), [M(f(10 * n)) if 10 * n != 10**n else M("0"), M(f(10**(n + 1))), M(f(10.0**(-n))) if n else M("10")])
    return (f"$(10^{{{abs(n)+1}}})^{{2}} = $", M(f"10^{{{2*(abs(n)+1)}}}"), [M(f"10^{{{abs(n)+3}}}"), M(f"100^{{{abs(n)+1}}}") if False else M(f"20^{{{abs(n)+1}}}"), M(f"10^{{{(abs(n)+1)**2}}}") if (abs(n) + 1)**2 != 2 * (abs(n) + 1) else M("10^{6}")])
def sci(m, e): return M(f"{f(m)} \\times 10^{{{e}}}")
def q6(r):
    m = round(r.randint(101, 999) / 100, 2); e = r.randint(-7, 9)
    if e in (0, 1): raise ValueError
    x = m * 10**e
    k = r.randint(0, 1)
    if k == 0:
        return (f"L'écriture scientifique de ${f(x)}$ est :", sci(m, e), [sci(m * 10, e - 1), sci(m, -e), sci(m, e + 1)])
    ctx = pick(r, "La distance Terre-Soleil", "La masse d'un grain de sable", "La population mondiale", "La taille d'une bactérie", "Le nombre de grains de sable sur une plage")
    return (f"Écris {M(f(x))} en notation scientifique.", sci(m, e), [sci(m / 10, e + 1), sci(m, e - 1), M(f"{f(m)} \\times 10^{{{-e}}}")])
def q7(r):
    a, n = r.randint(-5, 6), r.randint(2, 5)
    if a in (0, 1): raise ValueError
    v = a**n
    return (pick(r, f"${P(a)}^{{{n}}} = $", f"Calcule ${P(a)}^{{{n}}}$."), Z(v), [Z(a * n), Z(-v), Z(v * a)] if a * n != v else [Z(-v), Z(v * a), Z(v + 1)]) if True else None
def q7b(r):
    a, n = r.randint(2, 6), r.randint(2, 4)
    return (f"$-{a}^{{{n}}} = $", Z(-a**n), [Z((-a)**n) if (-a)**n != -a**n else Z(a**n + 1), Z(-a * n), Z(a**n * 2)])
def q8(r):
    k, a, b = r.randint(-9, 9), r.randint(-9, 9), r.randint(-9, 9)
    if 0 in (k, a, b) or k == 1: raise ValueError
    e = f"{P(k) if k < 0 else k}({a}x {sg(b)})".replace(f"({k})(", f"{k}(")
    e = (f"{k}" if k > 0 else f"-{-k}") + f"({a}x {sg(b)})"
    ans = M(f"{k*a}x {sg(k*b)}")
    return (pick(r, f"Développe ${e}$.", f"La forme développée de ${e}$ est :"), ans, [M(f"{k*a}x {sg(b)}"), M(f"{k*a}x {sg(-k*b)}"), M(f"{k+a}x {sg(k+b)}"), M(f"{a}x {sg(k*b)}")])
def q9(r):
    a, b, c, d = [r.choice([x for x in range(-9, 10) if x]) for _ in range(4)]
    a, c = abs(a), abs(c)
    e = f"({a}x {sg(b)})({c}x {sg(d)})"
    A, B, C = a * c, a * d + b * c, b * d
    if B == 0: raise ValueError
    ans = M(f"{A}x^2 {sg(B)}x {sg(C)}")
    return (f"Développe et réduis ${e}$.", ans, [M(f"{A}x^2 {sg(C)}"), M(f"{A}x^2 {sg(-B)}x {sg(C)}"), M(f"{A}x {sg(B)}x {sg(C)}"), M(f"{a+c}x^2 {sg(B)}x {sg(C)}")])
def q10(r):
    k, a, b = r.randint(2, 9), r.randint(1, 9), r.randint(1, 9)
    if math.gcd(a, b) != 1: raise ValueError
    kk = r.choice([k, f"{k}x"])
    if kk == k:
        return (f"Factorise ${k*a}x + {k*b}$.", M(f"{k}({a}x + {b})"), [M(f"{k}({a}x + {k*b})"), M(f"{k*a}(x + {b})"), M(f"x({k*a} + {k*b})")])
    return (f"Factorise ${k*a}x^2 + {k*b}x$.", M(f"{k}x({a}x + {b})"), [M(f"{k}x({a}x + {b}x)"), M(f"{k}({a}x^2 + {b})"), M(f"x({k*a}x + {b})")])
def q11(r):
    a = r.choice([x for x in range(-9, 10) if x not in (0, 1)]); x = r.randint(-12, 12); b = r.randint(-20, 20)
    c = a * x + b
    st = pick(r, f"Résous $" + f"{a}x {sg(b)} = {c}$.", f"Quelle est la solution de l'équation ${a}x {sg(b)} = {c}$ ?", f"Trouve $x$ tel que ${a}x {sg(b)} = {c}$.")
    w = [Fr(c + b, a), Fr(c - b, -a) if a != -1 else x + 2, Fr(c, a) - b, x + 1]
    return (st, Z(x), [Z(v if not isinstance(v, Fr) or v.denominator != 1 else int(v)) for v in w if v != x])
def q12(r):
    a, c = r.randint(-9, 9), r.randint(-9, 9)
    if a == c or 0 in (a, c): raise ValueError
    x = r.randint(-10, 10); b = r.randint(-15, 15); d = (a - c) * x + b
    st = f"Résous ${a}x {sg(b)} = {c}x {sg(d)}$."
    sol = Fr(d - b, a - c)
    w = [Fr(d - b, a + c) if a + c else sol + 2, Fr(d + b, a - c), -sol, sol + 1]
    return (st, Z(int(sol)), [FR(v) for v in w if v != sol])
CTXE = [("{n} a {k} ans de plus que sa sœur ; à eux deux, ils ont {s} ans. Quel âge a la sœur ?", lambda k, s: Fr(s - k, 2)),
        ("Le triple d'un nombre augmenté de {k} vaut {s}. Quel est ce nombre ?", lambda k, s: Fr(s - k, 3)),
        ("Un rectangle a une longueur égale à sa largeur + {k} cm et un périmètre de {s} cm. Sa largeur est :", lambda k, s: Fr(s - 2 * k, 4)),
        ("{n} achète 4 cahiers et un stylo à {k} €. Il paie {s} €. Prix d'un cahier ?", lambda k, s: Fr(s - k, 4)),
        ("Trois nombres entiers consécutifs ont pour somme {s}. Le plus petit est :", lambda k, s: Fr(s - 3, 3)),
        ("Un nombre augmenté de {k} donne le double de ce nombre diminué de {s}. Ce nombre est :", lambda k, s: Fr(k + s, 1))]
def q13(r):
    t, fn = r.choice(CTXE); k, s = r.randint(1, 20), r.randint(10, 120)
    v = fn(k, s)
    if v.denominator != 1 or v <= 0: raise ValueError
    v = int(v)
    return (t.format(n=r.choice(NOMS), k=k, s=s), M(str(v)), [M(str(x)) for x in (v + k if v + k != v else v + 1, s - k, v + 1, abs(v - 2) if v > 2 else v + 3)])
def q14(r):
    a, b, x0 = r.randint(2, 7), r.randint(-9, 9), r.randint(-5, 5)
    c = a * x0 + b; cands = [x0, x0 + 1, x0 - 1, -x0 if x0 else 4]
    return (f"Lequel de ces nombres est solution de ${a}x {sg(b)} = {c}$ ?", M(str(x0)), [M(str(v)) for v in cands[1:]])
TRIP = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (7, 24, 25), (9, 12, 15), (12, 16, 20), (20, 21, 29), (9, 40, 41), (15, 20, 25), (10, 24, 26), (12, 35, 37)]
def G1(r):
    a, b, c = r.choice(TRIP); k = r.choice([1, 1, 2, 0.1, 10])
    if r.random() < .3:
        a, b = r.randint(1, 12), r.randint(1, 12); c2 = a * a + b * b
        return (f"Triangle ABC rectangle en A, AB = {a} cm, AC = {b} cm. $BC^2$ vaut :", M(str(c2)), [M(str(x)) for x in (a + b, (a + b)**2, abs(a * a - b * b) or 1)])
    A, B, C = a * k, b * k, c * k
    ctx = pick(r, f"Un triangle ABC est rectangle en A avec AB = {f(A)} cm et AC = {f(B)} cm. Combien mesure BC ?", f"Une échelle est posée contre un mur : son pied est à {f(A)} m du mur et elle touche le mur à {f(B)} m de hauteur. Longueur de l'échelle ?", f"Un écran a pour dimensions {f(A)} pouces et {f(B)} pouces. Longueur de sa diagonale ?")
    ctx = ctx.replace("{,}", ",")
    u = "m" if "échelle" in ctx else ("pouces" if "pouces" in ctx else "cm")
    return (ctx, F(C, u), [F(x, u) for x in (A + B, round(abs(B - A), 2), round((A + B) / 1.5, 2) if round((A + B) / 1.5, 2) != C else C + 1)])
def G2(r):
    a, b, c = r.choice(TRIP); k = r.choice([1, 2, 3])
    A, B, C = a * k, b * k, c * k
    if r.random() < .5:
        return (f"Triangle DEF rectangle en D, d'hypoténuse EF = {C} cm, et DE = {A} cm. Combien mesure DF ?", F(B, "cm"), [F(x, "cm") for x in (C - A, C + A if C + A != B else C + A + 1, round(math.sqrt(C * C + A * A), 2))])
    return (f"Une rampe de {C} m de long monte jusqu'à une hauteur de {A} m. Quelle distance horizontale couvre-t-elle ?", F(B, "m"), [F(x, "m") for x in (C - A, round(math.sqrt(C * C + A * A), 2), C + A)])
def G3(r):
    a, b, c = r.choice(TRIP) if r.random() < .5 else (r.randint(3, 15), r.randint(3, 15), r.randint(4, 20))
    a, b, c = sorted((a, b, c))
    if a + b <= c: raise ValueError
    rect = a * a + b * b == c * c
    return (f"Un triangle a des côtés de {a} cm, {b} cm et {c} cm. Est-il rectangle ?", f"oui, car ${a}^2 + {b}^2 = {c}^2$" if rect else f"non, car ${a}^2 + {b}^2 \\neq {c}^2$",
            [f"non, car ${a}^2 + {b}^2 = {c}^2$" if rect else f"oui, car ${a}^2 + {b}^2 = {c}^2$", "oui, car il a deux côtés plus petits que le troisième", "on ne peut pas savoir sans les angles"])
def G4(r):
    B, h = r.randint(3, 40) * 3, r.randint(2, 30); k = r.randint(0, 1)
    if k == 0: return (f"Volume d'une pyramide d'aire de base {B} cm² et de hauteur {h} cm ?", M(f"{B*h//3}\\text{{ cm}}^3"), [M(f"{x}\\text{{ cm}}^3") for x in (B * h, B * h // 2 if B * h % 2 == 0 else B * h + 3, B + h)])
    rr = r.randint(1, 9); h = r.randint(1, 10) * 3
    return (f"Avec $\\pi \\approx 3{{,}}14$, volume d'un cône de rayon {rr} cm et de hauteur {h} cm ?", M(f"{f(round(3.14*rr*rr*h/3,2))}\\text{{ cm}}^3"), [M(f"{f(round(x,2))}\\text{{ cm}}^3") for x in (3.14 * rr * rr * h, 3.14 * rr * h / 3, 3.14 * 2 * rr * h / 3)])
def G5(r):
    k = r.choice([2, 3, 4, 5, 0.5, 1.5, 10]); v = r.randint(2, 50); kind = r.randint(0, 2)
    nom = ["une longueur", "une aire", "un volume"][kind]; e = kind + 1
    res = v * k**e
    u = ["cm", "cm²", "cm³"][kind]
    return (f"Dans un agrandissement-réduction de rapport {f(k).replace('{,}', ',')}, {nom} de {v} {u} devient :", F(round(res, 4), u), [F(round(v * k**x, 4), u) for x in range(1, 4) if x != e] + [F(round(v * k + 1, 2), u)])
def G6(r):
    x, y, dx, dy = [r.randint(-8, 8) for _ in range(4)]
    if dx == 0 and dy == 0: raise ValueError
    return (f"La translation qui transforme $A(0\\,;\\,0)$ en $B({dx}\\,;\\,{dy})$ transforme $C({x}\\,;\\,{y})$ en :", M(f"({x+dx}\\,;\\,{y+dy})"), [M(f"({x-dx}\\,;\\,{y-dy})"), M(f"({x+dy}\\,;\\,{y+dx})"), M(f"({-x}\\,;\\,{-y})") if (x, y) != (0, 0) else M("(1\\,;\\,1)")])
def G7(r):
    k = r.randint(0, 3); x = round(r.randint(1, 999) / r.choice([1, 10]), 1)
    if k == 0: return (f"${f(x)}\\text{{ m}}^2 = \\ldots\\text{{ cm}}^2$", F(x * 10000), [F(x * 100), F(x * 1000), F(round(x / 100, 4))])
    if k == 1: return (f"${f(x)}\\text{{ dm}}^3 = \\ldots\\text{{ L}}$", F(x), [F(x * 10), F(x * 1000), F(round(x / 10, 3))])
    if k == 2: return (f"${f(x)}\\text{{ cm}}^3 = \\ldots\\text{{ mL}}$", F(x), [F(x * 10), F(round(x / 1000, 4)), F(x * 1000)])
    return (f"${f(x)}\\text{{ m}}^3 = \\ldots\\text{{ L}}$", F(x * 1000), [F(x * 100), F(x * 10), F(x)])
def F1(r):
    k = r.randint(0, 3)
    if k == 0:
        v, t = r.randint(30, 110), r.choice([0.5, 1.5, 2, 2.5, 3, 0.25, 0.75])
        return (pick(r, f"Une voiture roule à {v} km/h pendant {f(t)} h. Distance ?", f"Le car de {r.choice(LIEUX)} roule à {v} km/h de moyenne pendant {f(t)} h. Quelle distance parcourt-il ?").replace("{,}", ","), F(v * t, "km"), [F(x, "km") for x in (round(v / t, 2), v + t, v * t + v)])
    if k == 1:
        d, v = r.randint(1, 30) * 10, r.choice([20, 40, 50, 60, 80, 100])
        t = d / v; h = int(t); mn = round((t - h) * 60)
        if mn != int(mn) or abs((t - h) * 60 - mn) > 1e-9: raise ValueError
        s = f"{h} h {mn:02d} min" if h else f"{mn} min"
        return (f"Combien de temps faut-il pour parcourir {d} km à {v} km/h ?", s, [f"{f(t).replace('{,}', ',')} h" if mn else f"{h+1} h", f"{h} h {(mn+20)%60:02d} min", f"{d//v + 1} h {mn:02d} min"])
    if k == 2:
        v = r.choice([18, 36, 54, 72, 90, 108, 126, 144])
        return (f"{v} km/h, c'est combien de m/s ?", F(v / 3.6, "m/s"), [F(v * 3.6, "m/s"), F(round(v / 60, 2), "m/s"), F(v / 3.6 + 5, "m/s")])
    d, t = r.randint(2, 50) * 6, r.choice([2, 3, 4, 6])
    return (f"{r.choice(NOMS)} parcourt {d} km en {t} h. Vitesse moyenne ?", F(d / t, "km/h"), [F(d * t, "km/h"), F(d - t, "km/h"), F(d / t + 5, "km/h")])
def F2(r):
    p = r.choice([2, 3, 5, 8, 10, 12, 15, 20, 25, 30, 40, 60]); s = r.choice([1, -1])
    c = 1 + s * p / 100
    k = r.randint(0, 1)
    if k == 0: return (f"{'Augmenter' if s > 0 else 'Diminuer'} de {p} % revient à multiplier par :", M(f(c)), [M(f(1 - s * p / 100)), M(f(p / 100)), M(f(1 + s * p / 10)) if 1 + s * p / 10 > 0 else M(f(p))])
    x = r.choice([40, 80, 120, 150, 200, 250, 500, 1200])
    return (f"Le nombre d'abonnés d'un club passe de {x} avec une {'hausse' if s > 0 else 'baisse'} de {p} %. Nouvel effectif ?", F(x * c), [F(x + s * p), F(x * p / 100), F(x * (1 - s * p / 100))])
def F3(r):
    a, b = r.randint(-6, 6), r.randint(-9, 9); x = r.randint(-5, 5)
    if a == 0: raise ValueError
    k = r.randint(0, 2)
    if k == 0:
        e = f"{a}x^2 {sg(b)}" if r.random() < .4 else f"{a}x {sg(b)}"
        v = a * x * x + b if "^2" in e else a * x + b
        return (f"Soit $f(x) = {e}$. Que vaut $f({x})$ ?", Z(v), [Z(t) for t in {v + a, -v if v else 3, v - b, v + 1} - {v}])
    if k == 1:
        y = a * x + b
        return (f"Soit $f(x) = {a}x {sg(b)}$. Quel est l'antécédent de ${y}$ par $f$ ?", Z(x), [Z(t) for t in {a * y + b, x + 1, -x if x else 2, y} - {x}])
    return (f"Pour la fonction $f : x \\mapsto {a}x {sg(b)}$, l'image de ${x}$ est :", Z(a * x + b), [Z(t) for t in {a + x + b, a * x - b, x} - {a * x + b}])
def F4(r):
    a, b, c = r.randint(2, 30), r.randint(2, 30), r.randint(2, 30)
    d = Fr(b * c, a)
    if d.denominator not in (1, 2, 4, 5, 10): raise ValueError
    return (pick(r, f"Quatrième proportionnelle : ${a}$ correspond à ${b}$, ${c}$ correspond à :", f"Dans un tableau de proportionnalité, {a} → {b} et {c} → ? Valeur manquante :"), F(float(d)), [F(round(float(Fr(a * c, b)), 2)), F(b + c - a), F(round(float(d) + 1, 2))])
def F5(r):
    a, b = r.randint(1, 7), r.randint(1, 7)
    if a == b or math.gcd(a, b) != 1: raise ValueError
    tot = (a + b) * r.randint(2, 40)
    pa = tot * a // (a + b)
    return (pick(r, f"{r.choice(NOMS)} et {r.choice(NOMS)} se partagent {tot} € dans le ratio {a} : {b}. Combien reçoit le premier ?", f"Un jus est fait de sirop et d'eau dans le ratio {a} : {b}. Quelle quantité de sirop pour {tot} mL de jus ?"),
            M(str(pa)), [M(str(x)) for x in (tot * b // (a + b), tot // a if tot % a == 0 and tot // a != pa else pa + a, tot // 2 if tot // 2 != pa else pa + 1)])
def O1(r):
    v = r.sample(range(5, 20), 3); c = [r.randint(1, 4) for _ in range(3)]
    s = sum(x * y for x, y in zip(v, c)); n = sum(c)
    m = Fr(s, n)
    if m.denominator not in (1, 2, 4, 5, 10): raise ValueError
    t = ", ".join(f"{x} (coef. {y})" for x, y in zip(v, c))
    return (f"Notes : {t}. Moyenne pondérée ?", F(float(m)), [F(round(sum(v) / 3, 2)), F(float(m) + 1), F(round(s / 3, 2))])
def O2(r):
    n = r.randint(5, 10); v = sorted(r.randint(1, 30) for _ in range(n))
    med = Fr(v[n // 2]) if n % 2 else Fr(v[n // 2 - 1] + v[n // 2], 2)
    lst = " ; ".join(map(str, r.sample(v, n)))
    mean = Fr(sum(v), n)
    w = [mean, Fr(v[n // 2 + 1]) if n // 2 + 1 < n else med + 1, Fr(max(v) + min(v), 2), med + 1]
    return (pick(r, f"Médiane de la série {lst} ?", f"Durées de trajet (min) : {lst}. Médiane ?"), F(float(med)), [F(round(float(x), 2)) for x in w if x != med])
def O3(r):
    v = [r.randint(-5, 35) for _ in range(r.randint(4, 7))]
    lst = " ; ".join(map(str, v)); e = max(v) - min(v)
    return (pick(r, f"Étendue de la série {lst} ?", f"Températures relevées : {lst} (°C). Étendue ?"), M(str(e)), [M(str(x)) for x in {max(v), max(v) + min(v), e + 1, len(v)} - {e}])
def O4(r):
    k = r.randint(0, 2)
    if k == 0:
        n = r.choice([4, 6, 8, 10, 12, 20]); c = r.randint(1, n - 1)
        return (f"On lance un dé équilibré à {n} faces numérotées de 1 à {n}. Probabilité d'obtenir un nombre inférieur ou égal à {c} ?", FR(Fr(c, n)), [FR(Fr(c - 1, n)) if c > 1 else fr(1, n + 1), FR(Fr(n - c, n)) if n - c != c else fr(1, 3), fr(1, c) if c > 1 else fr(2, n)])
    if k == 1:
        p = Fr(r.randint(1, 9), 10)
        return (f"La probabilité qu'il pleuve demain à {r.choice(LIEUX)} est {M(f(float(p)))}. Probabilité qu'il ne pleuve pas ?", M(f(float(1 - p))), [M(f(float(p))) if p != Fr(1, 2) else M("1"), M(f(float(p) + 0.1)) if p != Fr(9, 10) else M("0"), M(f(float(1 + p)))])
    a, b = r.randint(1, 6), r.randint(1, 6)
    return ("On lance deux pièces équilibrées. Probabilité d'obtenir deux fois Pile ?", fr(1, 4), [fr(1, 2), fr(1, 3), fr(2, 4) if False else fr(3, 4)]) if a == 1 and b < 3 else (f"Une roue a {a + b} secteurs égaux : {a} rouges et {b} jaunes. Probabilité de tomber sur jaune ?", FR(Fr(b, a + b)), [FR(Fr(a, a + b)) if a != b else fr(1, 3), fr(b, a) if a != b else fr(1, 4), fr(1, a + b) if b != 1 else fr(2, a + b)])
def O5(r):
    n = r.choice([20, 25, 40, 50, 80, 100, 200, 500]); f_ = r.choice([0.1, 0.2, 0.25, 0.4, 0.5, 0.75, 0.05, 0.15]); k = int(n * f_)
    if k != n * f_: raise ValueError
    return (pick(r, f"Dans une enquête auprès de {n} personnes, la fréquence de la réponse « oui » est {f(f_).replace('{,}', ',')}. Combien ont répondu oui ?", f"Sur {n} lancers, la fréquence d'apparition du 6 est {f(f_).replace('{,}', ',')}. Combien de 6 ?"), M(str(k)), [M(str(x)) for x in {int(n * (1 - f_)), k + 5, int(f_ * 100)} - {k}])
def I1(r):
    a, b = r.randint(1, 20), r.randint(1, 20); k = r.randint(0, 1)
    if k == 0:
        s = a; n = r.randint(3, 6)
        for i in range(1, n + 1): s += i
        return (f"s vaut {a}. Pour i allant de 1 à {n}, on ajoute i à s. Valeur finale de s ?", M(str(s)), [M(str(x)) for x in {a + n, s + n, s - 1} - {s}])
    return (f"Programme : « si a > b alors afficher a − b sinon afficher b − a ». Avec a = {a} et b = {b}, il affiche :", M(str(abs(a - b))), [M(str(x)) for x in {a - b if a - b != abs(a - b) else -abs(a - b) or 1, a + b, max(a, b)} - {abs(a - b)}])
PLAN4 = [("num", "Produit ou quotient de deux relatifs : positif si les signes sont identiques, négatif sinon.", q1, 6),
 ("num", "Produit de fractions : on multiplie les numérateurs entre eux et les dénominateurs entre eux, puis on simplifie.", q2, 5),
 ("num", "Diviser par une fraction, c'est multiplier par son inverse.", q3, 4),
 ("num", "Pour ajouter ou soustraire des fractions, on les réduit au même dénominateur.", q4, 5),
 ("num", "10^n × 10^p = 10^(n+p) ; 10^n / 10^p = 10^(n−p) ; (10^n)^p = 10^(np) ; 10^(−n) = 1/10^n.", q5, 5),
 ("num", "Notation scientifique : a × 10^n avec 1 ≤ a < 10.", q6, 5),
 ("num", "a^n = a × a × … × a (n facteurs) ; une puissance paire d'un négatif est positive, impaire négative ; −a^n ≠ (−a)^n.", q7, 4),
 ("num", "Attention : −a^n = −(a^n), alors que (−a)^n porte sur le nombre négatif.", q7b, 1),
 ("num", "Distributivité simple : k(a + b) = ka + kb ; attention aux signes quand k est négatif.", q8, 5),
 ("num", "Double distributivité : (a + b)(c + d) = ac + ad + bc + bd, puis on réduit.", q9, 5),
 ("num", "Factoriser : on repère le facteur commun et on l'écrit devant la parenthèse.", q10, 4),
 ("num", "Résoudre ax + b = c : on soustrait b, puis on divise par a.", q11, 6),
 ("num", "Résoudre ax + b = cx + d : regroupe les x d'un côté et les nombres de l'autre.", q12, 5),
 ("num", "Mettre en équation : choisis l'inconnue, traduis l'énoncé en égalité, résous puis vérifie.", q13, 4),
 ("num", "Pour tester si un nombre est solution, on le remplace dans chaque membre et on compare.", q14, 2),
 ("geo", "Pythagore : dans un triangle rectangle, le carré de l'hypoténuse est égal à la somme des carrés des deux autres côtés.", G1, 7),
 ("geo", "Pour trouver un côté de l'angle droit : (côté)² = (hypoténuse)² − (autre côté)².", G2, 6),
 ("geo", "Réciproque : si le carré du plus grand côté est égal à la somme des carrés des deux autres, le triangle est rectangle.", G3, 5),
 ("geo", "Volume d'une pyramide ou d'un cône = aire de la base × hauteur ÷ 3.", G4, 5),
 ("geo", "Agrandissement-réduction de rapport k : longueurs × k, aires × k², volumes × k³.", G5, 5),
 ("geo", "Une translation déplace tous les points de la même façon (même direction, même sens, même longueur).", G6, 4),
 ("geo", "1 m² = 10 000 cm² ; 1 dm³ = 1 L ; 1 cm³ = 1 mL ; 1 m³ = 1 000 L.", G7, 4),
 ("pfo", "d = v × t ; t = d ÷ v ; v = d ÷ t ; pour passer de km/h à m/s, on divise par 3,6.", F1, 5),
 ("pfo", "Coefficient multiplicateur : hausse de p % → × (1 + p/100) ; baisse de p % → × (1 − p/100).", F2, 5),
 ("pfo", "f(x) est l'image de x ; un antécédent de y est un nombre x tel que f(x) = y.", F3, 5),
 ("pfo", "Quatrième proportionnelle : produit en croix, d = b × c ÷ a.", F4, 5),
 ("pfo", "Partager dans le ratio a : b : on divise le total en a + b parts égales.", F5, 4),
 ("ogd", "Moyenne pondérée = somme des (valeur × coefficient) ÷ somme des coefficients.", O1, 5),
 ("ogd", "Médiane : on range les valeurs ; c'est la valeur du milieu (ou la moyenne des deux valeurs du milieu).", O2, 5),
 ("ogd", "Étendue = plus grande valeur − plus petite valeur.", O3, 3),
 ("ogd", "Probabilité = cas favorables ÷ cas possibles ; P(contraire) = 1 − P.", O4, 5),
 ("ogd", "Effectif = fréquence × effectif total.", O5, 4),
 ("inf", "Boucle « pour i de 1 à n » : la variable i prend les valeurs 1, 2, …, n ; une condition choisit une branche.", I1, 5)]
for th, h, mk, k in PLAN4:
    many(th, h, mk, k, 40000 + sum(map(ord, h)) % 9973)
