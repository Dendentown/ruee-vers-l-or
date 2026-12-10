# ---------- 5e : programme de mathématiques du cycle 4 (BO 2025), classe de 5e
def R(x): return M(f"{x}" if x >= 0 else f"-{abs(x)}") if isinstance(x, int) else F(x)
def P(x): return f"({x})" if x < 0 else f"{x}"
CT = [("Un congélateur affiche {a} °C ; sa température varie de {b} °C. Nouvelle température ?", "+"),
      ("Un plongeur est à {a} m (altitude) puis varie de {b} m. Nouvelle altitude ?", "+"),
      ("Le compte de {n} affiche {a} € ; une opération de {b} € est enregistrée. Nouveau solde ?", "+"),
      ("Calcule : ${A} + {B}$", "+"), ("Calcule : ${A} - {B}$", "-"), ("Calcule : ${A} - {B} + {C}$", "3")]
def r1(r):
    t, op = r.choice(CT); a, b, c = r.randint(-30, 30), r.randint(-30, 30), r.randint(-20, 20)
    if 0 in (a, b) or (op == "+" and "Calcule" not in t and b > 0 and r.random() < .5): raise ValueError
    res = a + b if op == "+" else (a - b if op == "-" else a - b + c)
    st = t.format(l=r.choice(LIEUX), n=r.choice(NOMS), a=P(a) if "Calcule" in t else f"{a}".replace("-", "−"), b=f"{b:+d}".replace("-", "−"), A=P(a), B=P(b), C=P(c))
    st = st.replace("−", "-")
    w = [a - b if op == "+" else a + b, -res if res else 1, res + 2, abs(a) + abs(b)]
    return (st, R(res), [R(x) for x in w if x != res])
def r2(r):
    L = r.sample(range(-40, 41), 4)
    L = [x / r.choice([1, 1, 10]) for x in L]
    if len(set(L)) < 4: raise ValueError
    lst = " ; ".join(M(f(x)) for x in L)
    if r.random() < .5: return (f"Quel est le plus petit nombre parmi {lst} ?", F(min(L)), [F(x) for x in L if x != min(L)])
    return (f"Quel nombre de la liste {lst} est le plus éloigné de zéro ?", F(max(L, key=abs)), [F(x) for x in L if x != max(L, key=abs)]) if len({abs(x) for x in L}) == 4 else (_ for _ in ()).throw(ValueError)
def r3(r):
    d1, d2 = r.choice([(3, 6), (4, 8), (5, 10), (2, 6), (3, 9), (4, 12), (2, 8), (5, 15), (6, 12), (7, 14)])
    a, b = r.randint(1, 2 * d1), r.randint(1, 2 * d2)
    k = r.randint(0, 1)
    if k == 0:
        res = Fr(a, d1) + Fr(b, d2)
        return (f"$\\dfrac{{{a}}}{{{d1}}} + \\dfrac{{{b}}}{{{d2}}} = $", FR(res), [fr(a + b, d1 + d2), fr(a + b, d2), FR(res + Fr(1, d2)), fr(a * b, d1 * d2)])
    x, y = Fr(a, d1), Fr(b, d2)
    if x == y: raise ValueError
    return (f"Compare $\\dfrac{{{a}}}{{{d1}}}$ et $\\dfrac{{{b}}}{{{d2}}}$.", M(f"\\dfrac{{{a}}}{{{d1}}} {'<' if x < y else '>'} \\dfrac{{{b}}}{{{d2}}}"), [M(f"\\dfrac{{{a}}}{{{d1}}} {'>' if x < y else '<'} \\dfrac{{{b}}}{{{d2}}}"), M(f"\\dfrac{{{a}}}{{{d1}}} = \\dfrac{{{b}}}{{{d2}}}"), "on ne peut pas comparer"])
def r4(r):
    x = r.randint(-6, 9); a, b, c = r.randint(2, 9), r.randint(-9, 9), r.randint(1, 5)
    sg = (f"+ {b}" if b >= 0 else f"- {-b}")
    E = [(f"{a}x {sg}", a * x + b), (f"{a}x^2", a * x * x), (f"x^2 + {c}x", x * x + c * x), (f"{a}(x - {c})", a * (x - c)), (f"{a} - {c}x", a - c * x)]
    e, v = r.choice(E)
    w = [v + a, -v if v else 2, v - c, v + 1]
    return (pick(r, f"Calcule ${e}$ pour $x = {x}$.", f"Que vaut l'expression ${e}$ quand $x = {x}$ ?", f"On remplace $x$ par ${x}$ dans ${e}$. On obtient :"), R(v), [R(y) for y in w if y != v])
def r5(r):
    a, b, c, d = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    k = r.randint(0, 2)
    if k == 0: return (f"Réduis ${a}x + {b} + {c}x + {d}$.", M(f"{a+c}x + {b+d}"), [M(f"{a+b+c+d}x"), M(f"{a+c}x^2 + {b+d}"), M(f"{a*c}x + {b+d}")])
    if k == 1: return (f"Réduis ${a}x \\times {c}$.", M(f"{a*c}x"), [M(f"{a+c}x"), M(f"{a*c}x^2"), M(f"{a}x + {c}")])
    return (f"Développe ${a}({b}x + {c})$.", M(f"{a*b}x + {a*c}"), [M(f"{a*b}x + {c}"), M(f"{a+b}x + {a+c}"), M(f"{b}x + {a*c}")])
def a1(r):
    a, b = r.randint(15, 120), r.randint(15, 120)
    if a + b >= 175: raise ValueError
    c = 180 - a - b
    t = pick(r, f"Dans un triangle ABC, $\\widehat{{A}} = {a}°$ et $\\widehat{{B}} = {b}°$. Combien mesure $\\widehat{{C}}$ ?", f"Un triangle a deux angles de ${a}°$ et ${b}°$. Son troisième angle mesure :")
    return (t, M(f"{c}°"), [M(f"{x}°") for x in (360 - a - b, 90 - min(a, b) if 90 - min(a, b) != c else c + 10, a + b, c + 5)])
def a1b(r):
    a = r.randint(20, 160)
    k = r.randint(0, 1)
    if k == 0:
        if a % 2: a += 1
        return (f"Un triangle isocèle a un angle au sommet principal de ${a}°$. Chaque angle à la base mesure :", M(f"{(180-a)//2}°"), [M(f"{180-a}°"), M(f"{a//2}°"), M(f"{(180-a)//2+10}°")])
    if a >= 90: raise ValueError
    return (f"Un triangle rectangle a un angle aigu de ${a}°$. L'autre angle aigu mesure :", M(f"{90-a}°"), [M(f"{180-a}°"), M(f"{a}°") if a != 45 else M("55°"), M(f"{90-a+10}°")])
def s1(r):
    x, y, a, b = [r.randint(-8, 8) for _ in range(4)]
    if (x, y) == (a, b): raise ValueError
    k = r.randint(0, 1)
    if k == 0:
        return (f"Le symétrique du point $A({x}\\,;\\,{y})$ par rapport à l'origine O est :", M(f"({-x}\\,;\\,{-y})"), [M(f"({x}\\,;\\,{-y})"), M(f"({-x}\\,;\\,{y})"), M(f"({y}\\,;\\,{x})")])
    return (f"A' est le symétrique de $A({x}\\,;\\,{y})$ par rapport au point $I({a}\\,;\\,{b})$. A' a pour coordonnées :", M(f"({2*a-x}\\,;\\,{2*b-y})"), [M(f"({a-x}\\,;\\,{b-y})"), M(f"({x+a}\\,;\\,{y+b})"), M(f"({2*x-a}\\,;\\,{2*y-b})")])
def s2(r):
    b, h = r.randint(2, 20), r.randint(2, 20); k = r.randint(0, 2)
    if k == 0: return (f"Aire d'un parallélogramme de base {b} cm et de hauteur {h} cm ?", M(f"{b*h}\\text{{ cm}}^2"), [M(f"{x}\\text{{ cm}}^2") for x in (b * h // 2 if b * h % 2 == 0 else b * h + 1, 2 * (b + h), b + h)])
    if k == 1:
        if b * h % 2: h += 1
        return (f"Aire d'un triangle de base {b} m et de hauteur {h} m ?", M(f"{b*h//2}\\text{{ m}}^2"), [M(f"{x}\\text{{ m}}^2") for x in (b * h, b + h, 2 * b * h)])
    return (f"Avec $\\pi \\approx 3{{,}}14$, l'aire d'un disque de rayon {b} cm vaut environ :", M(f"{f(round(3.14*b*b,2))}\\text{{ cm}}^2"), [M(f"{f(round(x,2))}\\text{{ cm}}^2") for x in (6.28 * b, 3.14 * 2 * b * 2 * b, 3.14 * b)])
def s3(r):
    a, h = r.randint(2, 30), r.randint(2, 20); k = r.randint(0, 1)
    if k == 0: return (f"Un prisme droit a une base d'aire {a} cm² et une hauteur de {h} cm. Son volume est :", M(f"{a*h}\\text{{ cm}}^3"), [M(f"{x}\\text{{ cm}}^3") for x in (a + h, a * h // 3 if a * h % 3 == 0 else a * h * 2, a * h * h)])
    rr = r.randint(1, 10)
    return (f"Avec $\\pi \\approx 3{{,}}14$, volume d'un cylindre de rayon {rr} cm et de hauteur {h} cm ?", M(f"{f(round(3.14*rr*rr*h,2))}\\text{{ cm}}^3"), [M(f"{f(round(x,2))}\\text{{ cm}}^3") for x in (3.14 * 2 * rr * h, 3.14 * rr * h, 3.14 * rr * rr)])
def st1(r):
    n = r.randint(3, 6); v = [r.randint(5, 20) for _ in range(n)]
    s = sum(v)
    if s % n: v[0] += n - s % n
    m = sum(v) // n
    lst = " ; ".join(str(x) for x in v)
    st = pick(r, f"Notes de {r.choice(NOMS)} : {lst}. Quelle est sa moyenne ?", f"Nombre de poissons pêchés chaque jour à {r.choice(LIEUX)} : {lst}. Moyenne par jour ?", f"Moyenne de la série {lst} ?")
    return (st, M(str(m)), [M(str(x)) for x in (sum(v), m + 1, (max(v) + min(v)) // 2 if (max(v) + min(v)) // 2 != m else m - 1, max(v))])
def st2(r):
    n = r.choice([20, 25, 40, 50, 200]); k = r.randint(1, n - 1)
    p = 100 * k / n
    return (pick(r, f"Sur {n} élèves, {k} viennent à vélo. Quelle est la fréquence en pourcentage ?", f"{k} des {n} familles interrogées ont un chien. Fréquence en % ?"), F(round(p, 2), "\\%"), [F(x, "\\%") for x in (k, round(100 - p, 2), round(n / k, 2) if k else 1, round(p / 10, 2))])
def pb(r):
    rouge, bleu, vert = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    t = rouge + bleu + vert; c = r.choice([("rouge", rouge), ("bleu", bleu), ("vert", vert)])
    k = r.randint(0, 1)
    if k == 0: return (f"Une urne contient {rouge} jetons rouges, {bleu} bleus et {vert} verts. Probabilité de tirer un jeton {c[0]} ?", FR(Fr(c[1], t)), [fr(c[1], t - c[1]), FR(Fr(t - c[1], t)), fr(1, 3), FR(Fr(c[1], t) + Fr(1, t))])
    return (f"Une urne contient {rouge} jetons rouges, {bleu} bleus et {vert} verts. Probabilité de ne pas tirer un jeton {c[0]} ?", FR(Fr(t - c[1], t)), [FR(Fr(c[1], t)), fr(t - c[1], c[1]), FR(Fr(t - c[1] - 1, t)) if t - c[1] > 1 else fr(1, 2), fr(2, 3)])
def pf1(r):
    k = r.randint(0, 2)
    if k == 0:
        v, t = r.randint(3, 90), r.choice([0.5, 1.5, 2, 3, 0.25])
        return (f"Un vélo roule à {v} km/h pendant {f(t).replace('{,}', ',')} h. Distance parcourue ?", F(v * t, "km"), [F(x, "km") for x in (v / t, v + t, v * t * 2)])
    if k == 1:
        p, x = r.choice([5, 10, 15, 20, 25, 30, 50]), r.choice([20, 40, 60, 80, 120, 200, 500])
        return (f"Un prix de {x} € augmente de {p} %. Nouveau prix ?", F(x * (1 + p / 100), "€"), [F(x + p, "€"), F(x * p / 100, "€"), F(x * (1 - p / 100), "€")])
    p, x = r.choice([10, 20, 25, 30, 40, 50]), r.choice([20, 40, 60, 80, 150, 300])
    return (f"Un article à {x} € est soldé à -{p} %. Prix soldé ?", F(x * (1 - p / 100), "€"), [F(x - p, "€"), F(x * p / 100, "€"), F(x * (1 + p / 100), "€")])
def pf2(r):
    a = r.randint(2, 9); x = r.randint(2, 12)
    k = r.randint(0, 1)
    if k == 0: return (f"Une situation de proportionnalité est représentée par des points alignés avec :", "l'origine du repère", ["le point $(1\\,;\\,0)$", "le point $(0\\,;\\,1)$", "aucun point particulier"]) if False else (f"Dans un repère, les points $(1\\,;\\,{a})$, $(2\\,;\\,{2*a})$ et $({x}\\,;\\,y)$ sont alignés avec l'origine. Que vaut $y$ ?", M(str(a * x)), [M(str(x)) for x in (a + x, a * x + a, 2 * a * x)])
    b = r.randint(1, 9)
    return (f"Les points $(0\\,;\\,{b})$, $(1\\,;\\,{a+b})$, $(2\\,;\\,{2*a+b})$ représentent-ils une situation de proportionnalité ?", "non, la droite ne passe pas par l'origine", ["oui, ils sont alignés", f"oui, de coefficient {a}", f"oui, de coefficient {b}"])
def in1(r):
    a, b, n = r.randint(1, 9), r.randint(2, 5), r.randint(2, 4)
    x = a
    for _ in range(n): x = x * b - 1
    return (f"On part de {a}. On répète {n} fois : « multiplier par {b} puis soustraire 1 ». Résultat ?", M(str(x)), [M(str(y)) for y in (a * b**n - n, a * b**n, x + 1, x * b)])
PLAN5 = [("num", "Ajouter deux relatifs : même signe → on ajoute les distances à zéro ; signes contraires → on soustrait et on garde le signe du plus éloigné de zéro. Soustraire = ajouter l'opposé.", r1, 5),
 ("num", "Le plus petit de deux relatifs est le plus à gauche sur la droite graduée ; la distance à zéro ne tient pas compte du signe.", r2, 2),
 ("num", "Pour additionner ou comparer des fractions, on les écrit avec le même dénominateur.", r3, 3),
 ("num", "Substituer : on remplace la lettre par sa valeur, on rétablit les signes × et on respecte les priorités.", r4, 3),
 ("num", "Réduire : on regroupe les termes en x et les constantes ; k(a + b) = ka + kb.", r5, 3),
 ("geo", "La somme des angles d'un triangle vaut 180°.", a1, 2),
 ("geo", "Triangle isocèle : angles à la base égaux ; triangle rectangle : les deux angles aigus sont complémentaires (somme 90°).", a1b, 2),
 ("geo", "Symétrie centrale de centre I : I est le milieu de [AA'] ; par rapport à l'origine, (x ; y) devient (−x ; −y).", s1, 2),
 ("geo", "Aire du parallélogramme = base × hauteur ; du triangle = base × hauteur ÷ 2 ; du disque = π × r².", s2, 2),
 ("geo", "Volume d'un prisme droit ou d'un cylindre = aire de la base × hauteur.", s3, 1),
 ("ogd", "Moyenne = somme des valeurs ÷ nombre de valeurs.", st1, 3),
 ("ogd", "Fréquence = effectif ÷ effectif total ; en pourcentage, on multiplie par 100.", st2, 2),
 ("ogd", "Probabilité d'un événement = cas favorables ÷ cas possibles ; P(non A) = 1 − P(A).", pb, 2),
 ("pfo", "Distance = vitesse × durée ; augmenter de p % : multiplier par (1 + p/100) ; diminuer de p % : par (1 − p/100).", pf1, 2),
 ("pfo", "Une situation de proportionnalité se représente par des points alignés avec l'origine du repère.", pf2, 2),
 ("inf", "Pour suivre un programme, note la valeur après chaque répétition de la boucle.", in1, 1)]
for th, h, mk, k in PLAN5:
    many(th, h, mk, k, 50000 + sum(map(ord, h)) % 9973)
