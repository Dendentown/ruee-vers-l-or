# ---------- 6e : programme de mathématiques du cycle 3 (BO 2025), classe de 6e
U = "zéro un deux trois quatre cinq six sept huit neuf dix onze douze treize quatorze quinze seize dix-sept dix-huit dix-neuf".split()
D = {2: "vingt", 3: "trente", 4: "quarante", 5: "cinquante", 6: "soixante", 8: "quatre-vingt"}
def l100(n):
    if n < 20: return U[n]
    d, u = divmod(n, 10)
    if d in (7, 9): return D[d - 1] + ("-et-" if (d == 7 and u == 1) else "-") + U[10 + u]
    if u == 0: return D[d] + ("s" if d == 8 else "")
    return D[d] + ("-et-" if u == 1 and d != 8 else "-") + U[u]
def l1000(n):
    c, r = divmod(n, 100); s = []
    if c: s.append(("" if c == 1 else U[c] + " ") + "cent" + ("s" if c > 1 and r == 0 else ""))
    if r: s.append(l100(r))
    return " ".join(s)
def lettres(n):
    if n == 0: return "zéro"
    parts = []
    for val, nom in ((10**9, "milliard"), (10**6, "million"), (1000, "mille")):
        q, n = divmod(n, val)
        if q:
            if nom == "mille": parts.append("mille" if q == 1 else l1000(q).replace("cents", "cent") + " mille")
            else: parts.append(l1000(q) + " " + nom + ("s" if q > 1 else ""))
    if n: parts.append(l1000(n))
    return " ".join(parts)
def big(r):
    k = r.choice([4, 5, 6, 7])
    n = r.randint(10**(k - 1), 10**k - 1)
    if r.random() < .6: n = int(str(n)[:2] + "0" * (k - 3) + str(r.randint(0, 9)))
    return n
def n1(r):
    n = big(r); s = str(n)
    w = [int(s[0] + "0" + s[1:]), int(s[:-1]), int(s + "0"), int(s[:-2] + s[-1] + s[-2]) if s[-1] != s[-2] else n + 10]
    if r.random() < .5:
        return (f"Le nombre « {lettres(n)} » s'écrit :", M(f(n)), [M(f(x)) for x in w])
    return (f"Le nombre {M(f(n))} s'écrit en lettres :", lettres(n), [lettres(x) for x in w if x != n])
RANG = ["unités", "dizaines", "centaines", "unités de mille", "dizaines de mille", "centaines de mille"]
DEC = ["dixièmes", "centièmes", "millièmes"]
def n2(r):
    ip = r.randint(100, 99999); dp = r.randint(1, 999)
    if dp % 10 == 0: raise ValueError
    x = float(f"{ip}.{dp:03d}"); s = f"{ip}"; d = f"{dp:03d}"
    allr = [(RANG[i], s[-1 - i]) for i in range(len(s))] + [(DEC[i], d[i]) for i in range(3)]
    if len(set(c for _, c in allr)) < 4: raise ValueError
    nom, c = r.choice(allr)
    return (pick(r, f"Dans {M(f(x))}, quel est le chiffre des {nom} ?", f"Quel est le chiffre des {nom} du nombre {M(f(x))} ?"),
            M(c), [M(cc) for _, cc in allr if cc != c])
def n3(r):
    a, b, c, d = r.randint(1, 99), r.randint(0, 9), r.randint(0, 9), r.randint(1, 9)
    x = a + b / 10 + c / 100 + d / 1000
    st = pick(r, f"${a} + \\dfrac{{{b}}}{{10}} + \\dfrac{{{c}}}{{100}} + \\dfrac{{{d}}}{{1\\,000}}$ est égal à :",
              f"Quel nombre a {a} unités, {b} dixièmes, {c} centièmes et {d} millièmes ?")
    w = [a + b / 100 + c / 10 + d / 1000, a + d / 10 + c / 100 + b / 1000, a * 10 + b + c / 10 + d / 100, a + b / 10 + c / 1000 + d / 100]
    return (st, F(x), [F(y) for y in w if abs(y - x) > 1e-9])
def n4(r):
    a = r.randint(0, 30); ds = r.sample(range(1, 999), 4)
    L = [round(a + r.choice([d / 10, d / 100, d / 1000]) if False else a + float("0." + str(d)), 3) for d in ds]
    if len(set(L)) < 4: raise ValueError
    lst = " ; ".join(M(f(x)) for x in L)
    if r.random() < .5: return (pick(r, f"Quel est le plus grand nombre parmi {lst} ?", f"Range {lst} : lequel vient en dernier dans l'ordre croissant ?"), F(max(L)), [F(x) for x in L if x != max(L)])
    return (pick(r, f"Quel est le plus petit nombre parmi {lst} ?", f"Range {lst} : lequel vient en premier dans l'ordre croissant ?"), F(min(L)), [F(x) for x in L if x != min(L)])
def n5(r):
    x = round(r.randint(100, 99999) / 1000, 3)
    k = r.choice([0, 1, 2])
    nom = ["à l'unité", "au dixième", "au centième"][k]
    if round(x, k) == round(x, 3): raise ValueError
    v = float(f"{x:.{k}f}") if True else 0
    import decimal
    v = float(decimal.Decimal(str(x)).quantize(decimal.Decimal(1).scaleb(-k), rounding=decimal.ROUND_HALF_UP))
    tr = math.floor(x * 10**k) / 10**k
    w = [tr if tr != v else tr + 10**-k, v + 10**-k, round(x, k + 1) if k < 2 else v - 10**-k]
    return (f"L'arrondi {nom} de {M(f(x))} est :", F(v), [F(round(y, k + 1)) for y in w if abs(y - v) > 1e-9])
CTX_ADD = [("{n} achète un livre à {a} € et un stylo à {b} €. Combien paie-t-{p} ?", "€", "+"),
           ("{n} court {a} km le samedi et {b} km le dimanche. Quelle distance au total ?", "km", "+"),
           ("Un ruban de {a} m est coupé : on enlève {b} m. Quelle longueur reste-t-il ?", "m", "-"),
           ("{n} avait {a} € ; {p} dépense {b} € au marché de {l}. Combien lui reste-t-il ?", "€", "-"),
           ("Un pirogue parcourt {a} km puis {b} km. Distance totale ?", "km", "+"),
           ("Un sac pèse {a} kg ; on retire {b} kg de fruits. Combien pèse-t-il ensuite ?", "kg", "-"),
           ("Calcule : $\\,{A} + {B}$", "", "+"), ("Calcule : $\\,{A} - {B}$", "", "-")]
def n6(r):
    t, u, op = r.choice(CTX_ADD)
    a = round(r.randint(150, 9999) / 100, 2); b = round(r.randint(15, 999) / 100, 2)
    if op == "-" and b >= a: a, b = b + a, b
    res = round(a + b if op == "+" else a - b, 2)
    n = r.choice(NOMS)
    st = t.format(n=n, p=pick(r, "il", "elle"), a=f(a).replace("{,}", ","), b=f(b).replace("{,}", ","), l=r.choice(LIEUX), A=f(a), B=f(b))
    st = st.replace("Un pirogue", "Une pirogue")
    w = [round(res + 1, 2), round(res - 0.1, 2) if res > 1 else res + 0.1, round(res + 0.01 * r.choice([1, 10]), 2) + (0.9 if op == "-" else 0), round(a - b if op == "+" else a + b, 2)]
    return (st, F(res, u), [F(y, u) for y in w if abs(y - res) > 1e-9])
def n7(r):
    a = round(r.randint(11, 999) / r.choice([10, 100]), 2); b = r.choice([r.randint(2, 9), round(r.randint(11, 99) / 10, 1)])
    if a == int(a) or b == int(b) and a * 10 == int(a * 10) and False: raise ValueError
    res = round(a * b, 3)
    st = pick(r, f"Calcule : ${f(a)} \\times {f(b)}$", f"Un kilo de letchis coûte {F(a, '€')} ; combien coûtent {F(b, 'kg')} ?",
              f"Un tissu coûte {F(a, '€')} le mètre. Prix de {F(b, 'm')} ?", f"Quel est le produit de ${f(a)}$ par ${f(b)}$ ?")
    u = "€" if "€" in st else ""
    w = [res * 10, res / 10, round(a * b + a, 3), round(res + 1, 3)]
    return (st, F(res, u), [F(round(y, 4), u) for y in w])
def n8(r):
    x = round(r.randint(1, 99999) / r.choice([1, 10, 100, 1000]), 3)
    op, k = r.choice([("\\times", 10), ("\\times", 100), ("\\times", 1000), ("\\div", 10), ("\\div", 100), ("\\div", 1000), ("\\times", 0.1), ("\\times", 0.01)])
    res = x * k if op == "\\times" else x / k
    res = round(res, 6)
    w = [x / k if op == "\\times" and k >= 10 else x * (k if k >= 1 else 1 / k), res * 10, res / 10]
    if abs(res) > 10**7 or res < 1e-5: raise ValueError
    return (f"${f(x)} {op} {f(k)} = $", F(res, ) if True else 0, [F(round(y, 6)) for y in w if abs(y - res) > 1e-12])
CTX_EU = [("On range {a} œufs dans des boîtes de {b}. Combien de boîtes pleines ?", "q"),
          ("On range {a} œufs dans des boîtes de {b}. Combien d'œufs restent hors des boîtes ?", "r"),
          ("{a} élèves partent à {l} en minibus de {b} places. Combien de minibus faut-il au minimum ?", "q+"),
          ("Dans la division euclidienne de {a} par {b}, le quotient est :", "q"),
          ("Dans la division euclidienne de {a} par {b}, le reste est :", "r"),
          ("{n} partage {a} coquillages en {b} tas égaux, le plus grand possible. Combien en met-{p} par tas ?", "q"),
          ("Une bobine de {a} m de fil sert à faire des colliers de {b} m. Combien de colliers complets ?", "q")]
def n9(r):
    t, k = r.choice(CTX_EU); b = r.randint(3, 25); q = r.randint(4, 60); rr = r.randint(1, b - 1); a = b * q + rr
    ans = {"q": q, "r": rr, "q+": q + 1}[k]
    st = t.format(a=a, b=b, l=r.choice(LIEUX), n=r.choice(NOMS), p=pick(r, "il", "elle"))
    w = [q, rr, q + 1, q - 1, b]
    return (st, M(str(ans)), [M(str(x)) for x in w if x != ans])
def n10(r):
    d = r.choice([2, 3, 4, 5, 6, 8, 10]); n = r.randint(1, d - 1); tot = d * r.randint(2, 30)
    if math.gcd(n, d) != 1: raise ValueError
    obj, u = r.choice([("élèves", ""), ("€", "€"), ("km", "km"), ("minutes", "min"), ("kg de bananes", "kg")])
    res = tot * n // d
    st = pick(r, f"Combien valent les ${'' if True else ''}\\dfrac{{{n}}}{{{d}}}$ de {tot} {obj} ?",
              f"Une classe de {tot} élèves : les ${'' }\\dfrac{{{n}}}{{{d}}}$ font du va'a. Combien d'élèves ?" if obj == "élèves" else f"{r.choice(NOMS)} a parcouru les $\\dfrac{{{n}}}{{{d}}}$ d'un trajet de {tot} km vers {r.choice(LIEUX)}. Combien de km ?",
              f"Calcule $\\dfrac{{{n}}}{{{d}}} \\times {tot}$.")
    w = [tot // d, tot * d // n if (tot * d) % n == 0 else res + d, res + n, tot - res]
    return (st, M(str(res)), [M(str(x)) for x in w if x != res])
def n11(r):
    a, b = r.randint(1, 9), r.randint(2, 12)
    if a >= b or math.gcd(a, b) != 1: raise ValueError
    k = r.randint(2, 9)
    if r.random() < .5:
        return (f"Quelle fraction est égale à $\\dfrac{{{a}}}{{{b}}}$ ?", fr(a * k, b * k), [fr(a + k, b + k), fr(a * k, b + k), fr(a + 1, b * k), fr(a * k, b * k + 1)])
    return (f"Simplifie au maximum $\\dfrac{{{a*k}}}{{{b*k}}}$.", fr(a, b), [fr(a * k // 1, b), fr(a + 1, b + 1) if a + 1 < b + 1 else fr(b, a), fr(a, b * k), fr(a * k, b)])
def n12(r):
    d = r.choice([2, 4, 5, 10, 20, 25, 100, 1000]); n = r.randint(1, 3 * d)
    if n % d == 0: raise ValueError
    x = n / d
    if r.random() < .5:
        return (f"L'écriture décimale de $\\dfrac{{{n}}}{{{d}}}$ est :", F(x), [F(n / 10) if d != 10 else F(n / 100), F(float(f"{n}.{d}")), F(x * 10), F(round(d / n, 3)) if n else F(1)])
    q = Fr(n, d)
    return (f"Le nombre {M(f(x))} est égal à :", FR(q), [FR(1 / q), FR(q / 10), FR(q * 10), FR(Fr(q.numerator + 1, q.denominator))])
def n13(r):
    d = r.randint(2, 12); n = r.randint(1, 3 * d)
    if n % d == 0: raise ValueError
    ans = "supérieure à 1" if n > d else "inférieure à 1"
    if r.random() < .4:
        return (f"La fraction $\\dfrac{{{n}}}{{{d}}}$ est :", ans, ["supérieure à 1" if n < d else "inférieure à 1", "égale à 1", "négative"])
    e = n // d
    return (f"Entre quels entiers consécutifs se trouve $\\dfrac{{{n}}}{{{d}}}$ ?", M(f"{e} \\text{{ et }} {e+1}"), [M(f"{e+1} \\text{{ et }} {e+2}"), M(f"{max(e-1,0)} \\text{{ et }} {max(e,1)}") if e > 0 else M("1 \\text{ et } 2") if e + 1 != 1 else M("2 \\text{ et } 3"), M(f"{n} \\text{{ et }} {d}"), M(f"{d} \\text{{ et }} {d+1}")])
def n14(r):
    d = r.randint(3, 15); a, b = r.randint(1, 2 * d), r.randint(1, 2 * d)
    op = r.choice(["+", "-"])
    if op == "-" and a <= b: a, b = b + a, b
    res = a + b if op == "+" else a - b
    return (f"$\\dfrac{{{a}}}{{{d}}} {op} \\dfrac{{{b}}}{{{d}}} = $", fr(res, d), [fr(res, 2 * d), fr(a + b if op == '-' else abs(a - b) or 1, d), fr(res, d * d), fr(res + 1, d)])
def n15(r):
    k = r.choice(["mult", "div", "crit"])
    if k == "mult":
        b = r.randint(3, 15); m = b * r.randint(3, 30)
        w = [m + 1, m + b // 2 + 1 if (m + b // 2 + 1) % b else m + 2, m - 1]
        return (f"Lequel de ces nombres est un multiple de {b} ?", M(f(m)), [M(f(x)) for x in w if x % b])
    if k == "div":
        n = r.randint(20, 200); dv = [x for x in range(2, n) if n % x == 0]; nd = [x for x in range(2, 20) if n % x]
        if not dv or len(nd) < 3: raise ValueError
        a = r.choice(dv); return (f"Lequel de ces nombres est un diviseur de {n} ?", M(str(a)), [M(str(x)) for x in r.sample(nd, 3)])
    c = r.choice([2, 3, 5, 9, 10]); n = r.randint(100, 9999)
    ok = [x for x in range(n, n + 40) if x % c == 0][:1][0]
    bad = [x for x in range(n, n + 60) if x % c][:6]
    return (f"Lequel de ces nombres est divisible par {c} ?", M(f(ok)), [M(f(x)) for x in r.sample(bad, 3)])
def n16(r):
    a, b, c = r.randint(2, 20), r.randint(2, 12), r.randint(2, 12)
    T = [(f"{a} + {b} \\times {c}", a + b * c, (a + b) * c), (f"{a} \\times {b} - {c}", a * b - c, a * (b - c)), (f"({a} + {b}) \\times {c}", (a + b) * c, a + b * c),
         (f"{a*c} \\div {c} + {b}", a + b, a * c // (c + b) if (c + b) and a * c % (c + b) == 0 else a + b + c), (f"{a} + {b} \\times {c} - {b}", a + b * c - b, (a + b) * (c - b))]
    e, v, w = r.choice(T)
    if w == v or w < 0: w = v + 2
    return (f"Calcule ${e}$.", M(str(v)), [M(str(x)) for x in (w, v + 1, v - c, v + b)])
def n17(r):
    n = r.choice(NOMS); l = r.choice(LIEUX)
    k = r.randint(0, 3)
    if k == 0:
        p, q, s = r.randint(3, 9), r.randint(2, 6), r.choice([20, 50, 100])
        res = s - p * q
        if res <= 0: raise ValueError
        return (f"{n} achète {q} cahiers à {p} € et paie avec un billet de {s} €. Combien lui rend-on ?", F(res, "€"), [F(x, "€") for x in (p * q, s - p - q, res + p, s - p)])
    if k == 1:
        a, b, c = r.randint(20, 60), r.randint(10, 40), r.randint(2, 5)
        return (f"Un bus part de {l} avec {a} passagers ; {b} descendent, puis {c} groupes de 4 montent. Combien de passagers ?", M(str(a - b + 4 * c)), [M(str(x)) for x in (a + b + 4 * c, a - b + c, a - b - 4 * c, a - b + 4 * c + 4)])
    if k == 2:
        p, kg, g = r.randint(2, 9), r.randint(2, 6), r.randint(1, 4)
        return (f"Au marché de {l}, {n} achète {kg} kg de tomates à {p} €/kg et {g} ananas à 3 €. Total ?", F(p * kg + 3 * g, "€"), [F(x, "€") for x in (p * kg + g, p + kg + 3 * g, (p + 3) * (kg + g), p * kg * 3 * g)])
    j, h = r.randint(3, 12), r.randint(2, 9)
    return (f"{n} lit {h} pages par jour pendant {j} jours, puis encore 15 pages. Combien de pages en tout ?", M(str(h * j + 15)), [M(str(x)) for x in (h * j, (h + 15) * j, h + j + 15, h * (j + 15))])
def n18(r):
    k = r.randint(0, 3); a = r.randint(11, 99)
    if k == 0: return (f"Calcule mentalement ${a} \\times 99$.", M(f(a * 99)), [M(f(x)) for x in (a * 100, a * 99 + a, a * 100 - 99, a * 98)])
    if k == 1: return (f"Calcule mentalement $25 \\times {a} \\times 4$.", M(f(100 * a)), [M(f(x)) for x in (29 * a, 10 * a, 1000 * a, 100 * a + 4)])
    if k == 2: return (f"Calcule mentalement ${a} \\times 11$.", M(f(11 * a)), [M(f(x)) for x in (10 * a + 1, 11 * a + 10, 11 * a - 10, 12 * a)])
    return (f"Calcule mentalement ${a} \\times 5$ (astuce : $\\times 10$ puis $\\div 2$).", M(f(5 * a)), [M(f(x)) for x in (10 * a, a // 2 + 5 if a % 2 == 0 else 5 * a + 5, 5 * a - 5, 50 * a)])
# ----- grandeurs et mesures
def g1(r):
    k = r.randint(0, 3); a, b = r.randint(3, 40), r.randint(2, 30)
    if k == 0: return (pick(r, f"Périmètre d'un rectangle de {a} m sur {b} m ?", f"{r.choice(NOMS)} clôture un enclos rectangulaire de {a} m sur {b} m. Longueur de grillage ?"), F(2 * (a + b), "m"), [F(x, "m") for x in (a + b, a * b, 2 * a + b, 4 * (a + b))])
    if k == 1: return (f"Périmètre d'un carré de côté {a} cm ?", F(4 * a, "cm"), [F(x, "cm") for x in (2 * a, a * a, 4 * a + 4, 3 * a)])
    if k == 2:
        c = r.randint(3, 30); return (f"Périmètre d'un triangle de côtés {a} cm, {b} cm et {c} cm ?", F(a + b + c, "cm"), [F(x, "cm") for x in (a * b * c // 1 if a * b * c < 10**5 else a + b, 2 * (a + b + c), a + b, a + b + c + 1)])
    p = 4 * a; return (f"Un carré a un périmètre de {p} cm. Quelle est la longueur d'un côté ?", F(a, "cm"), [F(x, "cm") for x in (p // 2, p - 4, 2 * a, a + 4)])
def g2(r):
    k = r.randint(0, 3); a, b = r.randint(2, 30), r.randint(2, 25)
    if k == 0: return (pick(r, f"Aire d'un rectangle de {a} m sur {b} m ?", f"Un faré rectangulaire mesure {a} m sur {b} m. Quelle est son aire au sol ?"), M(f"{a*b} \\text{{ m}}^2"), [M(f"{x} \\text{{ m}}^2") for x in (2 * (a + b), a + b, a * b * 2)])
    if k == 1: return (f"Aire d'un carré de côté {a} cm ?", M(f"{a*a} \\text{{ cm}}^2"), [M(f"{x} \\text{{ cm}}^2") for x in (4 * a, 2 * a, a * a + a)])
    if k == 2:
        if (a * b) % 2: b += 1
        return (f"Aire d'un triangle rectangle dont les côtés de l'angle droit mesurent {a} cm et {b} cm ?", M(f"{a*b//2} \\text{{ cm}}^2"), [M(f"{x} \\text{{ cm}}^2") for x in (a * b, a + b, (a + b) * 2)])
    c = r.randint(1, min(a, b) - 1) if min(a, b) > 1 else 1
    return (f"Un terrain de {a} m sur {b} m contient un carré de potager de {c} m de côté. Aire du reste du terrain ?", M(f"{a*b-c*c} \\text{{ m}}^2"), [M(f"{x} \\text{{ m}}^2") for x in (a * b - 4 * c, a * b + c * c, a * b - c)])
LONG = ["km", "hm", "dam", "m", "dm", "cm", "mm"]
def conv(r, U, base):
    i, j = r.sample(range(len(U)), 2)
    if abs(i - j) > 4: raise ValueError
    x = round(r.randint(1, 9999) / r.choice([1, 10, 100]), 2)
    res = x * 10 ** (j - i)
    if res > 10**7 or res < 1e-4: raise ValueError
    w = [x * 10 ** (i - j), res * 10, res / 10]
    return (f"${f(x)}$ {U[i]} = … {U[j]}", F(round(res, 6)), [F(round(y, 6)) for y in w if abs(y - res) > 1e-12])
def g3(r): return conv(r, LONG, "m")
def g4(r): return conv(r, pick(r, ["kg", "hg", "dag", "g", "dg", "cg", "mg"], ["kL", "hL", "daL", "L", "dL", "cL", "mL"]), "")
def g5(r):
    k = r.randint(0, 3)
    if k == 0:
        h, m = r.randint(1, 5), r.randint(1, 59); t = 60 * h + m
        return (f"{t} minutes, c'est :", M(f"{h}\\text{{ h }}{m:02d}\\text{{ min}}"), [M(f"{t//100}\\text{{ h }}{t%100:02d}\\text{{ min}}") if t % 100 < 60 and t // 100 != h else M(f"{h+1}\\text{{ h }}{m:02d}\\text{{ min}}"), M(f"{h}\\text{{ h }}{(m+10)%60:02d}\\text{{ min}}"), M(f"{h-1 if h > 1 else h+2}\\text{{ h }}{m:02d}\\text{{ min}}")])
    h1, m1 = r.randint(6, 18), r.choice(range(0, 60, 5)); d = r.randint(20, 200)
    t2 = 60 * h1 + m1 + d; h2, m2 = divmod(t2, 60)
    if k == 1:
        return (pick(r, f"Le bus pour {r.choice(LIEUX)} part à {h1} h {m1:02d} et roule {d} min. Heure d'arrivée ?", f"Un film commence à {h1} h {m1:02d} et dure {d} min. À quelle heure finit-il ?"),
                f"{h2} h {m2:02d}", [f"{h1 + d // 100} h {(m1 + d % 100) % 100:02d}" if (m1 + d % 100) < 60 else f"{h2+1} h {m2:02d}", f"{h2} h {(m2+10)%60:02d}", f"{h2-1} h {m2:02d}", f"{h2+1} h {m2:02d}"])
    if k == 2:
        dh, dm = divmod(d, 60)
        return (f"Départ {h1} h {m1:02d}, arrivée {h2} h {m2:02d}. Durée du trajet ?", f"{dh} h {dm:02d} min" if dh else f"{dm} min", [f"{dh} h {(dm+10)%60:02d} min", f"{dh+1} h {dm:02d} min", f"{d} h", f"{dh} h {dm+40 if dm < 20 else dm-15:02d} min"])
    h = r.randint(1, 4); q = r.choice([("un quart d'heure", 15), ("une demi-heure", 30), ("trois quarts d'heure", 45)])
    return (f"{h} h et {q[0]}, c'est combien de minutes ?", M(str(60 * h + q[1])), [M(str(x)) for x in (100 * h + q[1], 60 * h + q[1] + 10, 60 * h, h * q[1])])
def g6(r):
    a = r.randint(1, 179)
    if a == 90: raise ValueError
    if r.random() < .5:
        nat = "aigu" if a < 90 else "obtus"
        return (f"Un angle de ${a}°$ est un angle :", nat, ["obtus" if nat == "aigu" else "aigu", "droit", "plat"])
    b = r.randint(10, 170 - 0); c = a
    if b + c >= 180: raise ValueError
    return (f"Deux angles adjacents mesurent ${b}°$ et ${c}°$. Mesure de l'angle formé par leurs côtés extérieurs ?", M(f"{b+c}°"), [M(f"{x}°") for x in (abs(b - c) or 1, 180 - b if 180 - b != b + c else 181, b + c + 10)])
def g7(r):
    d = r.randint(1, 30) * 2; rr = d // 2
    if r.random() < .5:
        return (f"Avec $\\pi \\approx 3{{,}}14$, le périmètre d'un cercle de diamètre {d} cm est environ :", F(round(3.14 * d, 2), "cm"), [F(round(x, 2), "cm") for x in (3.14 * rr, 3.14 * d * d, 2 * d, 3.14 * d * 2)])
    return (f"Un cercle a un rayon de {rr} cm. Son diamètre mesure :", F(d, "cm"), [F(x, "cm") for x in (rr // 2 if rr > 1 else 3, rr + 2, 3 * rr, d + 1)])
def g8(r):
    a, b, c = r.randint(2, 12), r.randint(2, 10), r.randint(2, 10)
    if r.random() < .5:
        return (f"Volume d'un pavé droit de {a} cm × {b} cm × {c} cm ?", M(f"{a*b*c} \\text{{ cm}}^3"), [M(f"{x} \\text{{ cm}}^3") for x in (a + b + c, 2 * (a * b + b * c + a * c), a * b * c + a)])
    return (f"Combien de cubes de 1 cm d'arête faut-il pour remplir une boîte de {a} cm sur {b} cm sur {c} cm ?", M(str(a * b * c)), [M(str(x)) for x in (a * b + c, a * b, 4 * (a + b + c))])
# ----- espace et géométrie
SOL = {"cube": (6, 12, 8), "pavé droit": (6, 12, 8), "prisme droit à base triangulaire": (5, 9, 6), "pyramide à base carrée": (5, 8, 5),
       "pyramide à base triangulaire": (4, 6, 4), "prisme droit à base hexagonale": (8, 18, 12), "prisme droit à base pentagonale": (7, 15, 10)}
def e1(r):
    s = r.choice(list(SOL)); k = r.randint(0, 2); nom = ["faces", "arêtes", "sommets"][k]; v = SOL[s][k]
    return ((f"Combien {'d’' if nom[0] in 'a' else 'de '}{nom} a un {s} ?" if "pyramide" not in s else f"Combien {'d’' if nom[0] in 'a' else 'de '}{nom} a une {s} ?").replace("’", "'"), M(str(v)), [M(str(x)) for x in set(SOL[s]) - {v}] + [M(str(v + 2)), M(str(v - 1))])
QUAD = [("Un quadrilatère qui a quatre angles droits est un :", "rectangle", ["losange", "trapèze", "cerf-volant"]),
        ("Un quadrilatère qui a quatre côtés de même longueur est un :", "losange", ["rectangle", "trapèze", "parallélogramme quelconque"]),
        ("Un rectangle qui a ses quatre côtés égaux est un :", "carré", ["losange quelconque", "trapèze", "parallélogramme quelconque"]),
        ("Les diagonales d'un rectangle sont :", "de même longueur", ["perpendiculaires", "toujours de longueurs différentes", "parallèles"]),
        ("Les diagonales d'un losange sont :", "perpendiculaires", ["de même longueur", "parallèles", "confondues"]),
        ("Les diagonales d'un carré sont :", "perpendiculaires et de même longueur", ["perpendiculaires seulement", "parallèles", "de longueurs différentes"]),
        ("Dans un rectangle, les côtés opposés sont :", "parallèles et de même longueur", ["perpendiculaires", "de longueurs différentes", "sécants"]),
        ("Un losange qui a un angle droit est un :", "carré", ["rectangle quelconque", "trapèze", "triangle"]),
        ("Combien d'axes de symétrie a un carré ?", "$4$", ["$2$", "$1$", "$0$"]),
        ("Combien d'axes de symétrie a un rectangle (non carré) ?", "$2$", ["$4$", "$1$", "$0$"]),
        ("Combien d'axes de symétrie a un losange (non carré) ?", "$2$", ["$4$", "$1$", "$0$"]),
        ("Un parallélogramme (quelconque) a combien d'axes de symétrie ?", "$0$", ["$2$", "$1$", "$4$"]),
        ("Un rectangle de {a} cm sur {b} cm : chaque diagonale coupe l'autre :", "en son milieu", ["au tiers", "en un sommet", "jamais"]),
        ("Le carré est à la fois :", "un rectangle et un losange", ["un trapèze seulement", "un triangle et un losange", "un cercle et un rectangle"]),
        ("Quelle figure a ses diagonales de même longueur ?", "le rectangle", ["le losange quelconque", "le cerf-volant", "le parallélogramme quelconque"]),
        ("Quelle figure a ses diagonales perpendiculaires ?", "le losange", ["le rectangle quelconque", "le parallélogramme quelconque", "le trapèze quelconque"])]
def fixed_make(L):
    def mk(r):
        st, a, w = r.choice(L)
        return (st.format(a=r.randint(3, 9), b=r.randint(10, 15)), a, w)
    return mk
TRI = [("Un triangle qui a deux côtés de même longueur est :", "isocèle", ["équilatéral", "rectangle", "scalène (quelconque)"]),
       ("Un triangle qui a trois côtés de même longueur est :", "équilatéral", ["isocèle seulement", "rectangle", "quelconque"]),
       ("Un triangle qui a un angle droit est :", "rectangle", ["isocèle", "équilatéral", "obtus"]),
       ("Dans un triangle équilatéral, chaque angle mesure :", "$60°$", ["$90°$", "$45°$", "$30°$"]),
       ("Un triangle {n} a des côtés de {a} cm, {a} cm et {b} cm. Il est :", "isocèle", ["équilatéral", "rectangle", "quelconque"]),
       ("Un triangle a des côtés de 3 cm, 4 cm et 5 cm. Il est :", "rectangle", ["isocèle", "équilatéral", "plat"]),
       ("Dans un triangle isocèle, les angles à la base sont :", "égaux", ["droits", "supplémentaires", "toujours de $60°$"]),
       ("Combien d'axes de symétrie a un triangle équilatéral ?", "$3$", ["$1$", "$0$", "$6$"]),
       ("Combien d'axes de symétrie a un triangle isocèle (non équilatéral) ?", "$1$", ["$2$", "$3$", "$0$"]),
       ("Le côté opposé à l'angle droit d'un triangle rectangle s'appelle :", "l'hypoténuse", ["la base", "la médiane", "le sommet"]),
       ("Peut-on construire un triangle de côtés 2 cm, 3 cm et 10 cm ?", "non", ["oui", "oui, il est isocèle", "oui, il est rectangle"]),
       ("Un triangle rectangle isocèle a deux angles de :", "$45°$", ["$60°$", "$30°$", "$90°$"])]
SYM = [("Par une symétrie axiale, les longueurs sont :", "conservées", ["doublées", "divisées par 2", "changées au hasard"]),
       ("Par une symétrie axiale, les angles sont :", "conservés", ["doublés", "toujours droits", "changés"]),
       ("Un point situé sur l'axe de symétrie a pour symétrique :", "lui-même", ["le point opposé", "aucun point", "le centre de la figure"]),
       ("L'axe de symétrie d'un segment [AB] est :", "sa médiatrice", ["la droite (AB)", "une diagonale", "un rayon"]),
       ("La médiatrice d'un segment est la droite :", "perpendiculaire au segment en son milieu", ["parallèle au segment", "qui passe par une extrémité", "perpendiculaire en une extrémité"]),
       ("Un point de la médiatrice de [AB] est :", "à égale distance de A et de B", ["plus près de A", "sur [AB] forcément", "plus près de B"]),
       ("Combien d'axes de symétrie a un cercle ?", "une infinité", ["$1$", "$2$", "$4$"]),
       ("Quelle lettre majuscule a un axe de symétrie vertical ?", "A", ["F", "G", "R"]),
       ("Quelle lettre majuscule a un axe de symétrie horizontal ?", "E", ["F", "G", "L"]),
       ("Combien d'axes de symétrie a un hexagone régulier ?", "$6$", ["$3$", "$2$", "$12$"]),
       ("Le symétrique d'une droite par une symétrie axiale est :", "une droite", ["un cercle", "un point", "un segment"]),
       ("Le symétrique d'un cercle de rayon {a} cm est un cercle de rayon :", "{a} cm", ["{b} cm", "le double", "la moitié"])]
PARA = [("Si deux droites sont perpendiculaires à une même troisième, alors elles sont :", "parallèles", ["perpendiculaires", "sécantes", "confondues forcément"]),
        ("Si deux droites sont parallèles et qu'une troisième est perpendiculaire à l'une, alors elle est :", "perpendiculaire à l'autre", ["parallèle à l'autre", "confondue avec l'autre", "sans lien avec l'autre"]),
        ("Deux droites qui ne se coupent jamais (dans le plan) sont :", "parallèles", ["perpendiculaires", "sécantes", "concourantes"]),
        ("Deux droites qui se coupent en formant un angle droit sont :", "perpendiculaires", ["parallèles", "confondues", "orthogonales à elles-mêmes"]),
        ("Le symbole $(d) \\parallel (d')$ signifie :", "$(d)$ et $(d')$ sont parallèles", ["elles sont perpendiculaires", "elles sont sécantes", "elles sont égales en longueur"]),
        ("Le symbole $(d) \\perp (d')$ signifie :", "$(d)$ et $(d')$ sont perpendiculaires", ["elles sont parallèles", "elles se croisent sans angle droit", "elles sont confondues"]),
        ("Par un point extérieur à une droite, combien de parallèles à cette droite peut-on tracer ?", "une seule", ["deux", "aucune", "une infinité"]),
        ("La distance d'un point à une droite se mesure :", "sur la perpendiculaire à la droite passant par ce point", ["sur n'importe quelle droite", "sur une parallèle", "en suivant la droite"]),
        ("Si $(a) \\parallel (b)$ et $(b) \\parallel (c)$, alors :", "$(a) \\parallel (c)$", ["$(a) \\perp (c)$", "$(a)$ et $(c)$ sont sécantes", "on ne peut rien dire"])]
def e6(r):
    k = r.randint(0, 3); x = r.randint(2, 40)
    if k == 0: return (f"Un cercle a un diamètre de {2*x} cm. Son rayon mesure :", F(x, "cm"), [F(y, "cm") for y in (4 * x, 2 * x + 2, x + 1)])
    if k == 1: return (f"A et B sont deux points du cercle de centre O et de rayon {x} cm. Quelle est la longueur OA + OB ?", F(2 * x, "cm"), [F(y, "cm") for y in (x, 4 * x, x // 2 if x > 2 else x + 3)])
    if k == 2: return (f"Le point M est à {x} cm du centre O d'un cercle de rayon {x+r.randint(1,5)} cm. M est :", "à l'intérieur du cercle", ["sur le cercle", "à l'extérieur du cercle", "au centre"])
    return (f"Le point M est à {x+r.randint(1,9)} cm du centre d'un cercle de rayon {x} cm. M est :", "à l'extérieur du cercle", ["sur le cercle", "à l'intérieur du cercle", "le centre"])
def e7(r):
    x, y = r.randint(0, 9), r.randint(0, 9); dx, dy = r.randint(1, 5), r.randint(1, 5)
    if x == y: raise ValueError
    k = r.randint(0, 1)
    if k == 0:
        return (f"On part du point $({x}\\,;\\,{y})$ et on se déplace de {dx} carreaux vers la droite et {dy} vers le haut. On arrive en :", M(f"({x+dx}\\,;\\,{y+dy})"), [M(f"({x+dy}\\,;\\,{y+dx})"), M(f"({y+dy}\\,;\\,{x+dx})"), M(f"({x-dx}\\,;\\,{y+dy})"), M(f"({x+dx}\\,;\\,{y-dy})")])
    return (f"Le point A a pour coordonnées $({x}\\,;\\,{y})$. Son abscisse est :", M(str(x)), [M(str(y)), M(str(x + y)), M(str(abs(x - y))) if abs(x - y) not in (x, y) else M(str(x + y + 1))])
PAT = [("Combien de carrés compte le patron d'un cube ?", "$6$", ["$4$", "$8$", "$12$"]),
       ("Le patron d'un pavé droit est formé de :", "6 rectangles", ["4 rectangles", "6 triangles", "8 carrés"]),
       ("Le patron d'une pyramide à base carrée compte :", "1 carré et 4 triangles", ["2 carrés et 4 triangles", "4 carrés", "1 carré et 3 triangles"]),
       ("Le patron d'un prisme droit à base triangulaire compte :", "2 triangles et 3 rectangles", ["3 triangles et 2 rectangles", "2 triangles et 4 rectangles", "1 triangle et 3 rectangles"]),
       ("Dans un cube, deux faces opposées sont :", "parallèles", ["perpendiculaires", "sécantes", "confondues"]),
       ("Toutes les arêtes d'un cube ont :", "la même longueur", ["des longueurs différentes", "deux longueurs possibles", "trois longueurs différentes"]),
       ("Un pavé droit a des faces qui sont des :", "rectangles", ["triangles", "disques", "losanges quelconques"]),
       ("La face sur laquelle repose une pyramide s'appelle :", "la base", ["le sommet", "l'arête", "la hauteur"]),
       ("Une boîte de conserve a la forme d'un :", "cylindre", ["cône", "prisme triangulaire", "pavé"]),
       ("Un cornet de glace a la forme d'un :", "cône", ["cylindre", "cube", "pavé droit"]),
       ("Un ballon a la forme d'une :", "boule (sphère)", ["pyramide", "cylindre", "cube"]),
       ("Combien d'arêtes partent de chaque sommet d'un cube ?", "$3$", ["$4$", "$2$", "$6$"])]
# ----- proportionnalité
CTXP = [("Pour {a} personnes, il faut {b} g de farine. Pour {c} personnes, il faut :", "g"),
        ("{a} kg de bananes coûtent {b} €. Combien coûtent {c} kg ?", "€"),
        ("Un véhicule consomme {b} L pour {a} km. Combien pour {c} km ?", "L"),
        ("{a} cahiers coûtent {b} €. Combien coûtent {c} cahiers ?", "€"),
        ("Une pirogue parcourt {b} km en {a} h à vitesse constante. Quelle distance en {c} h ?", "km"),
        ("Pour {a} bouteilles de jus de goyave, il faut {b} goyaves. Pour {c} bouteilles ?", "goyaves")]
def p1(r):
    t, u = r.choice(CTXP); a = r.randint(2, 10); k = r.randint(2, 30); c = r.randint(2, 20)
    if c == a: raise ValueError
    b = a * k; res = c * k
    w = [b + c - a, res + k, b * c, res - k if res > k else res + 2 * k]
    return (t.format(a=a, b=b, c=c), F(res, u), [F(x, u) for x in w])
def p2(r):
    p = r.choice([10, 20, 25, 50, 75, 5, 1]); n = r.choice([20, 40, 60, 80, 100, 120, 200, 300, 400, 500, 1000])
    res = n * p / 100
    st = pick(r, f"Calcule {p} % de {n}.", f"{p} % des {n} élèves du collège viennent en bus. Combien d'élèves ?", f"Un t-shirt à {n} € est soldé de {p} %. Montant de la réduction ?")
    u = "€" if "€" in st else ""
    w = [n / p if n % p == 0 else res + 1, res * 10, res + p, n - res]
    return (st, F(res, u), [F(x, u) for x in w if abs(x - res) > 1e-9])
def p3(r):
    e = r.choice([100, 1000, 10000, 25000, 50000, 100000]); d = r.randint(1, 20)
    real = d * e
    def H(cm):
        return f"{f(cm/100000)} km" if cm >= 100000 else (f"{f(cm/100)} m" if cm >= 100 else f"{f(cm)} cm")
    if r.random() < .5:
        return (f"Sur une carte à l'échelle $1/{f(e)}$, {d} cm représentent en réalité :", H(real), [H(real * 10), H(real / 10), H(d * 100)])
    return (f"À l'échelle $1/{f(e)}$, une distance réelle de {H(real)} mesure sur le plan :", f"{d} cm", [f"{d*10} cm", f"{d/10:g} cm".replace(".", ","), f"{d+e//1000} cm"])
def p4(r):
    a = r.randint(2, 9); k = r.randint(2, 9); prop = r.random() < .5
    xs = sorted(r.sample(range(1, 20), 3)); ys = [x * k for x in xs]
    if not prop: ys[2] += r.randint(1, 5)
    tab = " ; ".join(f"{x} → {y}" for x, y in zip(xs, ys))
    if prop:
        return (f"Le tableau ({tab}) est-il un tableau de proportionnalité ?", f"oui, coefficient {k}", [f"non", f"oui, coefficient {k+1}", f"oui, coefficient {xs[0]}"])
    return (f"Le tableau ({tab}) est-il un tableau de proportionnalité ?", "non", [f"oui, coefficient {k}", f"oui, coefficient {k+1}", "oui, coefficient 1"])
# ----- données et probabilités
def o1(r):
    noms = r.sample(["foot", "va'a", "basket", "natation", "surf", "rugby", "danse", "judo"], 4); v = [r.randint(2, 15) for _ in range(4)]
    if len(set(v)) < 4: raise ValueError
    tab = " ; ".join(f"{a} : {b}" for a, b in zip(noms, v))
    k = r.randint(0, 2)
    if k == 0: return (f"Sport préféré des élèves ({tab}). Combien d'élèves ont répondu ?", M(str(sum(v))), [M(str(sum(v) + x)) for x in (1, -2, 5)])
    if k == 1:
        i = v.index(max(v)); return (f"Sport préféré des élèves ({tab}). Quel sport est le plus cité ?", noms[i], [n for n in noms if n != noms[i]])
    i, j = r.sample(range(4), 2)
    return (f"Sport préféré des élèves ({tab}). Combien d'élèves de plus pour {noms[i]} que pour {noms[j]} ?" if v[i] > v[j] else f"Sport préféré des élèves ({tab}). Combien d'élèves de moins pour {noms[i]} que pour {noms[j]} ?", M(str(abs(v[i] - v[j]))), [M(str(x)) for x in (v[i] + v[j], abs(v[i] - v[j]) + 1, max(v))])
def o2(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(0, 6)
    t = a + b + c; col = r.choice([("rouges", a), ("bleues", b)])
    k = r.randint(0, 1)
    st = f"Un sac contient {a} billes rouges, {b} bleues" + (f" et {c} vertes" if c else "") + f". On tire une bille au hasard. Probabilité qu'elle soit {col[0][:-1]} ?"
    if k: st = f"On lance un dé équilibré à 6 faces. Probabilité d'obtenir un nombre {pick(r,'pair','supérieur à 4','égal à 3','inférieur à 3','multiple de 3')} ?"
    if k:
        m = st.split("nombre ")[1][:-2]
        fav = {"pair": 3, "supérieur à 4": 2, "égal à 3": 1, "inférieur à 3": 2, "multiple de 3": 2}[m]
        g = math.gcd(fav, 6); return (st, fr(fav // g, 6 // g), [fr(fav, 3) if fav < 3 else fr(1, 2) if fav != 3 else fr(1, 3), fr(1, fav + 6), fr(6, fav) if fav else fr(1, 4), fr(fav + 1, 6)])
    g = math.gcd(col[1], t)
    return (st, fr(col[1] // g, t // g), [fr(col[1], t - col[1]) if t != 2 * col[1] else fr(1, t), fr(1, col[1]) if col[1] > 1 else fr(1, 3), fr(t - col[1], t) if t - col[1] != col[1] else fr(col[1] + 1, t), fr(col[1], 10) if t != 10 else fr(col[1], 12)])
def o3(r):
    v = [r.randint(0, 20) for _ in range(r.randint(3, 5))]
    s = sum(v)
    k = r.randint(0, 1)
    if k == 0:
        rr = r.randint(5, 40); n = r.randint(rr + 1, 100)
        return (f"Sur {n} élèves, {rr} pratiquent la natation. Quelle fraction des élèves cela représente-t-il ?", fr(rr, n) if math.gcd(rr, n) == 1 else FR(Fr(rr, n)), [fr(n, rr), fr(rr, 100), fr(n - rr, n), fr(rr, n + rr)])
    return (f"Les températures de la semaine à {r.choice(LIEUX)} sont : " + ", ".join(f"{x + 18} °C" for x in v) + ". La plus haute est :", f"{max(v)+18} °C", [f"{min(v)+18} °C", f"{max(v)+19} °C", f"{sum(v)//len(v)+18} °C" if sum(v) // len(v) not in (max(v), min(v)) else f"{max(v)+20} °C"])
# ----- pensée informatique
def i1(r):
    n, a = r.randint(2, 10), r.choice([10, 20, 25, 30, 50]); ang = r.choice([90, 120, 72, 60])
    k = r.randint(0, 1)
    if k == 0: return (f"Un lutin exécute : « répéter {n} fois : avancer de {a} pas ». Combien de pas parcourt-il ?", M(str(n * a)), [M(str(x)) for x in (n + a, a, n * a + a, (n - 1) * a)])
    fig = {90: ("4", "un carré"), 120: ("3", "un triangle équilatéral"), 72: ("5", "un pentagone régulier"), 60: ("6", "un hexagone régulier")}[ang]
    return (f"Programme : « répéter {fig[0]} fois : avancer de {a} ; tourner de {ang}° ». Quelle figure est tracée ?", fig[1], [v[1] for k2, v in {90: ("4", "un carré"), 120: ("3", "un triangle équilatéral"), 72: ("5", "un pentagone régulier"), 60: ("6", "un hexagone régulier")}.items() if k2 != ang])
def i2(r):
    x0, a, n = r.randint(0, 10), r.randint(2, 9), r.randint(2, 6)
    k = r.randint(0, 2)
    if k == 0: return (f"x vaut {x0}. On répète {n} fois : « ajouter {a} à x ». Que vaut x à la fin ?", M(str(x0 + n * a)), [M(str(y)) for y in (x0 + a, x0 * a * n if x0 * a * n != x0 + n * a else x0 + n * a + 1, x0 + (n - 1) * a, n * a)])
    if k == 1: return (f"x vaut {x0+1}. On répète {n} fois : « multiplier x par 2 ». Que vaut x à la fin ?", M(str((x0 + 1) * 2**n)), [M(str(y)) for y in ((x0 + 1) * 2 * n, (x0 + 1) + 2 * n, (x0 + 1) * 2**(n - 1))])
    s = r.randint(5, 15)
    return (f"« Si la note est supérieure ou égale à 10, dire Admis, sinon dire Refusé. » Avec la note {s}, le programme dit :", "Admis" if s >= 10 else "Refusé", ["Refusé" if s >= 10 else "Admis", "rien", f"{s}"])
def e8(r):
    x, y, a = r.randint(0, 10), r.randint(0, 10), r.randint(1, 10)
    if x == a: raise ValueError
    if r.random() < .5:
        return (f"Dans un quadrillage, le symétrique du point $({x}\\,;\\,{y})$ par rapport à la droite verticale d'abscisse {a} est :", M(f"({2*a-x}\\,;\\,{y})"), [M(f"({x}\\,;\\,{2*a-y})"), M(f"({x+a}\\,;\\,{y})"), M(f"({a-x}\\,;\\,{y})"), M(f"({2*a-x}\\,;\\,{y+1})")])
    if y == a: raise ValueError
    return (f"Dans un quadrillage, le symétrique du point $({x}\\,;\\,{y})$ par rapport à la droite horizontale d'ordonnée {a} est :", M(f"({x}\\,;\\,{2*a-y})"), [M(f"({2*a-x}\\,;\\,{y})"), M(f"({x}\\,;\\,{y+a})"), M(f"({x}\\,;\\,{a-y})"), M(f"({x+1}\\,;\\,{2*a-y})")])
def e9(r):
    a = r.randint(5, 175); k = r.randint(0, 2)
    if k == 0:
        if a >= 90: raise ValueError
        return (f"Deux angles adjacents forment ensemble un angle droit. L'un mesure ${a}°$ ; l'autre mesure :", M(f"{90-a}°"), [M(f"{180-a}°"), M(f"{a}°") if a != 45 else M("35°"), M(f"{90+a}°")])
    if k == 1:
        return (f"Deux angles adjacents forment ensemble un angle plat. L'un mesure ${a}°$ ; l'autre mesure :", M(f"{180-a}°"), [M(f"{90-a}°") if a < 90 else M(f"{a-90}°"), M(f"{360-a}°"), M(f"{180-a+10}°")])
    b = r.randint(10, 80); c = a % 80 + 10
    return (f"L'angle $\\widehat{{xOz}}$ est partagé par [Oy] en deux angles de ${b}°$ et ${c}°$. Combien mesure $\\widehat{{xOz}}$ ?", M(f"{b+c}°"), [M(f"{abs(b-c) or 5}°"), M(f"{180-b-c}°") if 180 - b - c != b + c else M("200°"), M(f"{b*2}°") if b * 2 != b + c else M(f"{b+c+10}°")])
def e10(r):
    a, b, c = sorted([r.randint(1, 15) for _ in range(3)])
    ok = a + b > c
    if a + b == c: return (f"Avec des côtés de {a} cm, {b} cm et {c} cm, on obtient :", "un triangle aplati (points alignés)", ["un vrai triangle", "aucune figure possible", "un triangle rectangle"])
    return (f"Peut-on construire un triangle de côtés {a} cm, {b} cm et {c} cm ?", "oui" if ok else "non", ["non" if ok else "oui", "seulement s'il est rectangle", "seulement s'il est isocèle"])
PLAN6 = [("num", "Pour écrire un grand nombre, regroupe les chiffres par classes de trois (mille, millions) ; « vingt » et « cent » prennent un s quand ils sont multipliés et terminent le nombre.", n1, 4),
 ("num", "Chaque chiffre a une valeur selon son rang : unités, dizaines, centaines… à gauche de la virgule ; dixièmes, centièmes, millièmes à droite.", n2, 4),
 ("num", "Un nombre décimal se décompose : 3,45 = 3 + 4/10 + 5/100.", n3, 4),
 ("num", "Pour comparer des décimaux, compare les parties entières, puis les dixièmes, puis les centièmes…", n4, 4),
 ("num", "Arrondir : on regarde le chiffre suivant le rang voulu ; s'il est 5 ou plus, on arrondit au-dessus.", n5, 4),
 ("num", "Additionner ou soustraire des décimaux : aligne les virgules (unités sous unités) ; vérifie avec un ordre de grandeur.", n6, 5),
 ("num", "Multiplier des décimaux : calcule sans les virgules, puis place autant de chiffres après la virgule qu'il y en a dans les deux facteurs.", n7, 4),
 ("num", "×10, ×100, ×1 000 : les chiffres glissent de 1, 2, 3 rangs vers la gauche ; ÷10 ou ×0,1 : d'un rang vers la droite.", n8, 4),
 ("num", "Division euclidienne : dividende = diviseur × quotient + reste, avec reste < diviseur.", n9, 4),
 ("num", "Prendre a/b d'une quantité : diviser par b puis multiplier par a.", n10, 4),
 ("num", "On obtient une fraction égale en multipliant (ou divisant) numérateur et dénominateur par le même nombre.", n11, 3),
 ("num", "a/b est le quotient de a par b : 3/4 = 3 ÷ 4 = 0,75 ; 7/10 = 0,7 ; 7/100 = 0,07.", n12, 3),
 ("num", "Une fraction est plus grande que 1 quand le numérateur est plus grand que le dénominateur.", n13, 3),
 ("num", "Pour additionner des fractions de même dénominateur, on additionne les numérateurs et on garde le dénominateur.", n14, 3),
 ("num", "Critères : divisible par 2 (chiffre des unités pair), 5 (0 ou 5), 10 (0), 3 ou 9 (somme des chiffres divisible par 3 ou 9).", n15, 4),
 ("num", "Priorités : d'abord les parenthèses, puis × et ÷, puis + et − de gauche à droite.", n16, 4),
 ("num", "Problème à étapes : repère les données utiles, écris les calculs intermédiaires dans l'ordre, puis réponds à la question.", n17, 4),
 ("num", "Calcul mental : 99 = 100 − 1 ; 25 × 4 = 100 ; × 11 = × 10 + × 1 ; × 5 = × 10 ÷ 2.", n18, 2),
 ("gra", "Périmètre = longueur du contour : rectangle 2 × (L + l), carré 4 × c, triangle somme des 3 côtés.", g1, 4),
 ("gra", "Aire du rectangle L × l ; du carré c × c ; du triangle rectangle (côté × côté) ÷ 2.", g2, 4),
 ("gra", "km, hm, dam, m, dm, cm, mm : chaque unité vaut 10 fois la suivante.", g3, 3),
 ("gra", "Masses (kg, hg, dag, g…) et contenances (kL, hL, daL, L, dL, cL, mL) se convertissent de 10 en 10.", g4, 3),
 ("gra", "1 h = 60 min ; ajoute d'abord les minutes jusqu'à l'heure pleine, puis les heures.", g5, 4),
 ("gra", "Angle aigu : moins de 90° ; droit : 90° ; obtus : entre 90° et 180° ; plat : 180°.", g6, 3),
 ("gra", "Diamètre = 2 × rayon ; périmètre du cercle = π × diamètre (π ≈ 3,14).", g7, 2),
 ("gra", "Volume d'un pavé droit = longueur × largeur × hauteur (en cm³ si les longueurs sont en cm).", g8, 3),
 ("geo", "Cube et pavé : 6 faces, 12 arêtes, 8 sommets ; un prisme à base à n côtés : n + 2 faces, 3n arêtes, 2n sommets.", e1, 2),
 ("geo", "Rectangle : 4 angles droits, diagonales de même longueur ; losange : 4 côtés égaux, diagonales perpendiculaires ; carré : les deux.", fixed_make(QUAD), 2),
 ("geo", "Triangle isocèle : 2 côtés égaux ; équilatéral : 3 côtés égaux (angles de 60°) ; rectangle : un angle droit.", fixed_make(TRI), 1),
 ("geo", "La symétrie axiale conserve longueurs, angles et alignements ; l'axe de symétrie d'un segment est sa médiatrice.", fixed_make(SYM), 1),
 ("geo", "Deux droites perpendiculaires à une même droite sont parallèles ; si deux droites sont parallèles, toute perpendiculaire à l'une l'est à l'autre.", fixed_make(PARA), 1),
 ("geo", "Tous les points d'un cercle sont à la même distance du centre : le rayon ; diamètre = 2 × rayon.", e6, 5),
 ("geo", "Coordonnées (abscisse ; ordonnée) : d'abord le déplacement horizontal, puis le vertical.", e7, 6),
 ("geo", "Patron : figure plane qui, pliée, forme le solide ; un cube a 6 faces carrées.", fixed_make(PAT), 1),
 ("geo", "Symétrie dans un quadrillage : le point et son symétrique sont à la même distance de l'axe, de part et d'autre.", e8, 5),
 ("geo", "Angles adjacents : leurs mesures s'additionnent ; un angle droit mesure 90°, un angle plat 180°.", e9, 4),
 ("geo", "Inégalité triangulaire : on peut construire un triangle si le plus grand côté est plus petit que la somme des deux autres.", e10, 3),
 ("pro", "Proportionnalité : passage à l'unité (on divise) puis multiplication, ou utilisation du coefficient.", p1, 5),
 ("pro", "10 % = diviser par 10 ; 50 % = la moitié ; 25 % = le quart ; p % de n = n × p ÷ 100.", p2, 4),
 ("pro", "Échelle 1/e : 1 cm sur le plan représente e cm en réalité.", p3, 3),
 ("pro", "Un tableau est de proportionnalité si l'on passe de la 1re ligne à la 2e en multipliant toujours par le même nombre.", p4, 2),
 ("ogd", "Lire un tableau : repère la ligne et la colonne utiles ; l'effectif total est la somme des effectifs.", o1, 3),
 ("ogd", "Probabilité = nombre de cas favorables ÷ nombre de cas possibles (quand tous les cas ont la même chance).", o2, 3),
 ("ogd", "Une proportion s'écrit comme une fraction : partie ÷ total ; repère le maximum et le minimum d'une série.", o3, 2),
 ("inf", "Une boucle « répéter n fois » refait n fois les mêmes instructions ; pour un polygone régulier à n côtés, on tourne de 360° ÷ n.", i1, 3),
 ("inf", "Suis la valeur de la variable à chaque passage dans la boucle ; une condition « si… sinon » choisit une seule des deux actions.", i2, 3)]
for th, h, mk, k in PLAN6:
    many(th, h, mk, k, abs(hash(h)) % 100000 if False else sum(map(ord, h)) % 9973)
