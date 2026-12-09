# Compléments 5ème (programme du cycle 4, BO n°10 du 5 mars 2026) : un type de questions par point du programme non couvert.
import random, math
from fractions import Fraction as Fr
THEMES = {"num": ("Nombres et calculs", "C0392B"), "geo": ("Espace et géométrie", "1F6FA8"),
          "ogd": ("Données et probabilités", "2E7D6B"), "pfo": ("Proportionnalité, fonctions", "C77F0A"),
          "inf": ("La pensée informatique", "6A4C93")}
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

# ============================================================ NOMBRES ET CALCULS — OPÉRATIONS
def m_div2510(r):
    d = r.choice([2, 5, 10])
    good = r.randrange(10, 999) * d
    bad = [x for x in (r.randrange(101, 9999) for _ in range(40)) if x % d][:3]
    return (f"Lequel de ces nombres est divisible par {d} ?", F(good), [F(b) for b in bad])
gen("num", "Divisible par 2 : chiffre des unités pair ; par 5 : il se termine par 0 ou 5 ; par 10 : il se termine par 0.", m_div2510, 501)
def m_div39(r):
    d = r.choice([3, 9])
    good = r.randrange(12, 999) * d
    bad = [x for x in (r.randrange(101, 9999) for _ in range(60)) if x % d][:3]
    return (f"Lequel de ces nombres est divisible par {d} ?", F(good), [F(b) for b in bad])
gen("num", "Divisible par 3 (ou par 9) : la somme des chiffres est divisible par 3 (ou par 9).", m_div39, 502)
def m_eucl(r):
    b = r.randrange(3, 13); q = r.randrange(4, 40); rest = r.randrange(1, b); a = b * q + rest
    return (f"Dans la division euclidienne de {a} par {b}, quels sont le quotient $q$ et le reste $r$ ?",
            M(f"q = {q},\\ r = {rest}"), [M(f"q = {q},\\ r = {rest + b}" if rest + b < 2 * b else f"q = {q - 1},\\ r = {rest + b}"),
                                          M(f"q = {q + 1},\\ r = {rest - 1}" if rest > 1 else f"q = {q + 1},\\ r = {b - rest}"), M(f"q = {rest},\\ r = {q}"), M(f"q = {q - 1},\\ r = {rest}")])
gen("num", "Division euclidienne : a = b × q + r avec un reste r plus petit que le diviseur b.", m_eucl, 503)
def m_fact(r):
    a, b = r.randrange(3, 10), r.randrange(3, 10)
    return (f"Complète : ${a * b} = {a} \\times \\ldots$", F(b), [F(b + 1), F(b - 1), F(a * b - a), F(a + b)])
gen("num", "Utilise les tables de multiplication : cherche le nombre qui, multiplié par le premier facteur, donne le produit.", m_fact, 504)
def m_tabdec(r):
    a, b = r.randrange(2, 10), r.randrange(2, 10); k = r.choice([10, 100])
    x = Fr(a, k)
    return (f"Calcule ${f(x)} \\times {b}$.", F(x * b), [F(x * b * 10), F(x * b / 10), F(Fr(a * b, k) + 1), F(a + b)])
gen("num", "Calcule le produit avec les tables (ici sans la virgule), puis place la virgule : autant de chiffres après la virgule que dans le facteur décimal.", m_tabdec, 505)
def m_p10(r):
    x = Fr(r.randrange(11, 9999), r.choice([10, 100, 1000])); k = r.choice([10, 100, 1000]); op = r.choice(["\\times", "\\div"])
    res = x * k if op == "\\times" else x / k
    return (f"Calcule ${f(x)} {op} {f(k)}$.", F(res), [F(res * 10), F(res / 10), F(x * k / 100 if op == '\\times' else x / k * 100), F(x * k * 100 if op == '\\times' else x / k / 100)])
gen("num", "Multiplier par 10, 100, 1 000 : la virgule se décale de 1, 2, 3 rangs vers la droite ; diviser : vers la gauche.", m_p10, 506)
def m_adddec(r):
    a = Fr(r.randrange(10, 999), r.choice([10, 100])); b = Fr(r.randrange(10, 999), r.choice([10, 100])); op = r.choice(["+", "-"])
    if op == "-" and b > a: a, b = b, a
    res = a + b if op == "+" else a - b
    return (f"Calcule ${f(a)} {op} {f(b)}$.", F(res), [F(res + Fr(1, 10)), F(res - 1), F(res + Fr(1, 100) * 9), F(res * 10)])
gen("num", "Pose l'opération en alignant les virgules (unités sous unités, dixièmes sous dixièmes).", m_adddec, 507)
def m_divdec(r):
    d = Fr(r.choice([2, 4, 5, 25]), r.choice([10, 100])); q = r.randrange(2, 30); a = d * q
    return (f"Calcule ${f(a)} \\div {f(d)}$.", F(q), [F(Fr(q, 10)), F(q * 10), F(a * d), F(q + 1)])
gen("num", "Diviser par un décimal : multiplie le dividende et le diviseur par 10 ou 100 pour avoir un diviseur entier, le quotient ne change pas.", m_divdec, 508)
def m_traduire(r):
    a, b, c = r.randrange(2, 10), r.randrange(2, 10), r.randrange(2, 10)
    k = r.randrange(4)
    if k == 0: st, g, w = f"Choisir {a}, ajouter {b}, puis multiplier le résultat par {c}.", f"({a} + {b}) \\times {c}", [f"{a} + {b} \\times {c}", f"{a} \\times {c} + {b}", f"{a} + ({b} \\times {c})"]
    elif k == 1: st, g, w = f"Choisir {a}, le multiplier par {b}, puis ajouter {c}.", f"{a} \\times {b} + {c}", [f"{a} \\times ({b} + {c})", f"({a} + {c}) \\times {b}", f"{a} + {b} \\times {c}"]
    elif k == 2: st, g, w = f"Choisir {a * 2 + b}, soustraire {b}, puis diviser par 2.", f"({a * 2 + b} - {b}) \\div 2", [f"{a * 2 + b} - {b} \\div 2", f"{a * 2 + b} \\div 2 - {b}", f"{a * 2 + b} - ({b} \\div 2)"]
    else: st, g, w = f"Choisir {a}, le multiplier par la somme de {b} et {c}.", f"{a} \\times ({b} + {c})", [f"{a} \\times {b} + {c}", f"({a} \\times {b}) + {c}", f"{a} + {b} \\times {c}"]
    return (f"Quelle expression traduit le programme : « {st} » ?", M(g), [M(x) for x in w])
gen("num", "Les parenthèses indiquent le calcul à faire en premier : on les met quand l'addition doit passer avant la multiplication.", m_traduire, 509)
fixed("num", "Le dernier calcul effectué donne le nom de l'expression : addition → somme, multiplication → produit ; dans un produit, on parle de facteurs, dans une somme, de termes.", [
    ("L'expression $3 \\times (4 + 5)$ est :", "un produit", "une somme", "une différence", "un quotient"),
    ("L'expression $3 \\times 4 + 5$ est :", "une somme", "un produit", "une différence", "un quotient"),
    ("Dans $7 \\times 9$, les nombres 7 et 9 sont appelés :", "les facteurs", "les termes", "les quotients", "les dividendes"),
    ("Dans $12 + 8$, les nombres 12 et 8 sont appelés :", "les termes", "les facteurs", "les produits", "les diviseurs"),
    ("L'expression $(10 - 2) \\div 4$ est :", "un quotient", "une différence", "un produit", "une somme"),
    ("L'expression $10 - 2 \\div 4$ est :", "une différence", "un quotient", "un produit", "une somme"),
    ("Le résultat d'une multiplication s'appelle :", "un produit", "une somme", "un quotient", "une différence"),
    ("Le résultat d'une soustraction s'appelle :", "une différence", "un produit", "une somme", "un quotient"),
])
def m_prio(r):
    a, b, c, d = (r.randrange(2, 10) for _ in range(4)); k = r.randrange(4)
    if k == 0: e, v, w = f"{a} + {b} \\times {c}", a + b * c, [(a + b) * c, a * b + c, a + b + c]
    elif k == 1: e, v, w = f"{a * b} - {b} \\times {c}" if a * b > b * c else f"{b * c + a} - {b} \\times {c}", (a * b - b * c) if a * b > b * c else a, [abs(a * b - b) * c, a * b - b + c, a + c]
    elif k == 2: e, v, w = f"({a} + {b}) \\times {c} - {d}", (a + b) * c - d, [a + b * c - d, (a + b) * (c - d), a + b + c - d]
    else: e, v, w = f"{a * c} \\div {c} + {b} \\times {d}", a + b * d, [(a * c // c + b) * d, a * c // (c + b) * d if c + b else 0, a + b + d]
    return (f"Calcule ${e}$.", F(v), [F(x) for x in w] + [F(v + 1), F(v - 2)])
gen("num", "Priorités : d'abord les calculs entre parenthèses, puis les multiplications et divisions, puis les additions et soustractions, de gauche à droite.", m_prio, 510)
def m_distnum(r):
    a = r.randrange(3, 10); b = r.choice([99, 101, 98, 102, 999, 1001])
    near = 100 if b < 500 else 1000; dlt = b - near
    sg = "+" if dlt > 0 else "-"
    return (f"Quelle égalité permet de calculer facilement ${a} \\times {b}$ ?", M(f"{a} \\times {near} {sg} {a} \\times {abs(dlt)}"),
            [M(f"{a} \\times {near} {sg} {abs(dlt)}"), M(f"{a} + {near} \\times {abs(dlt)}"), M(f"{a} \\times {near} {'-' if sg == '+' else '+'} {a} \\times {abs(dlt)}")])
gen("num", "Distributivité : k × (a + b) = k × a + k × b. Par exemple 7 × 102 = 7 × 100 + 7 × 2.", m_distnum, 511)
def m_multdiv(r):
    n = r.choice([24, 30, 36, 40, 42, 48, 54, 56, 60, 72, 84, 90]); k = r.randrange(3)
    divs = [d for d in range(2, n) if n % d == 0]; nd = [d for d in range(2, n) if n % d]
    if k == 0: return (f"Lequel de ces nombres est un diviseur de {n} ?", F(r.choice(divs)), [F(x) for x in r.sample(nd, 3)])
    if k == 1: m = n * r.randrange(2, 6); return (f"Lequel de ces nombres est un multiple de {n} ?", F(m), [F(m + r.randrange(1, n)) , F(m - r.randrange(1, n)), F(n + r.randrange(1, n))])
    return (f"Combien {n} a-t-il de diviseurs (y compris 1 et {n}) ?", F(len(divs) + 2), [F(len(divs)), F(len(divs) + 1), F(len(divs) + 3)])
gen("num", "a est un multiple de b (et b un diviseur de a) quand la division de a par b tombe juste : a = b × k.", m_multdiv, 512)
P30 = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
def m_prem(r):
    k = r.randrange(2)
    if k == 0:
        p = r.choice(P30); comp = [x for x in range(4, 31) if x not in P30 and x != 1]
        return ("Lequel de ces nombres est premier ?", F(p), [F(x) for x in r.sample(comp, 3)])
    c = r.choice([x for x in range(4, 31) if x not in P30]); return ("Lequel de ces nombres n'est pas premier ?", F(c), [F(x) for x in r.sample(P30, 3)])
gen("num", "Un nombre premier a exactement deux diviseurs : 1 et lui-même. Premiers jusqu'à 30 : 2, 3, 5, 7, 11, 13, 17, 19, 23, 29.", m_prem, 513)
def m_decomp(r):
    ps = [r.choice([2, 2, 3, 3, 5, 7]) for _ in range(r.randrange(2, 5))]; ps.sort(); n = math.prod(ps)
    good = " \\times ".join(map(str, ps))
    w1 = list(ps); w1[-1] = w1[-1] + 1; w2 = ps[:-1] + [ps[-1] * 2]; w3 = [ps[0] * ps[1]] + ps[2:] if len(ps) > 2 else [1] + ps
    return (f"Quelle est la décomposition de {n} en produit de facteurs premiers ?", M(good),
            [M(" \\times ".join(map(str, w))) for w in (w1, w2, w3)] + [M(f"2 \\times {n // 2}" if n % 2 == 0 else f"3 \\times {n // 3}")])
gen("num", "Divise le nombre par 2 tant que c'est possible, puis par 3, 5, 7… : tous les facteurs doivent être premiers et leur produit redonne le nombre.", m_decomp, 514)
def m_durees(r):
    k = r.randrange(4)
    if k == 0: h = r.randrange(1, 5); mi = r.randrange(5, 56, 5); return (f"Combien de minutes y a-t-il dans {h} h {mi} min ?", M(f"{h * 60 + mi}\\text{{ min}}"), [M(f"{h * 100 + mi}\\text{{ min}}"), M(f"{h + mi}\\text{{ min}}"), M(f"{h * 60 + mi + 10}\\text{{ min}}")])
    if k == 1: h = r.randrange(1, 5); q = r.choice([(0.5, 30), (0.25, 15), (0.75, 45), (0.1, 6), (0.2, 12)]); return (f"À combien de temps correspond une durée de {f(h + q[0])} h ?", M(f"{h}\\text{{ h }} {q[1]}\\text{{ min}}"), [M(f"{h}\\text{{ h }} {int(round(q[0] * 100))}\\text{{ min}}"), M(f"{h}\\text{{ h }} {int(round(q[0] * 10))}\\text{{ min}}"), M(f"{h + 1}\\text{{ h }} {q[1]}\\text{{ min}}")])
    if k == 2:
        s = r.randrange(7, 12); sm = r.randrange(0, 56, 5); d = r.randrange(20, 170, 5); e = s * 60 + sm + d
        return (f"Un film commence à {s} h {sm:02d} et dure {d} min. À quelle heure finit-il ?", M(f"{e // 60}\\text{{ h }} {e % 60:02d}"), [M(f"{(e + 40) // 60}\\text{{ h }} {(e + 40) % 60:02d}"), M(f"{s + d // 100}\\text{{ h }} {(sm + d % 100) % 100:02d}"), M(f"{(e - 10) // 60}\\text{{ h }} {(e - 10) % 60:02d}")])
    a = r.randrange(8, 11) * 60 + r.randrange(0, 56, 5); b = a + r.randrange(35, 200, 5); d = b - a
    return (f"Combien de temps s'écoule entre {a // 60} h {a % 60:02d} et {b // 60} h {b % 60:02d} ?", M(f"{d // 60}\\text{{ h }} {d % 60:02d}\\text{{ min}}" if d >= 60 else f"{d}\\text{{ min}}"), [M(f"{(d + 40) // 60}\\text{{ h }} {(d + 40) % 60:02d}\\text{{ min}}"), M(f"{(d - 10) // 60}\\text{{ h }} {(d - 10) % 60:02d}\\text{{ min}}"), M(f"{d + 60}\\text{{ min}}")])
gen("num", "Une heure = 60 minutes : compte d'abord jusqu'à l'heure pleine, puis ajoute les heures et les minutes restantes.", m_durees, 515)
def m_vraisemb(r):
    a = r.randrange(21, 99); b = r.randrange(21, 99); p = a * b
    return (f"Sans poser l'opération, quel est le résultat le plus vraisemblable de ${a} \\times {b}$ ?", F(p), [F(p * 10), F(p // 10), F(a + b)])
gen("num", "Arrondis les nombres (à la dizaine par exemple) pour obtenir un ordre de grandeur et vérifier qu'un résultat est vraisemblable.", m_vraisemb, 516)
fixed("num", "Choisis l'opération selon la situation : réunir → addition ; écart ou reste → soustraction ; plusieurs fois la même quantité → multiplication ; partage équitable → division.", [
    ("Léo a 45 billes et en gagne 18. Quelle opération donne son nombre de billes ?", "$45 + 18$", "$45 - 18$", "$45 \\times 18$", "$45 \\div 18$"),
    ("Un livre coûte 12 € ; combien coûtent 7 livres ?", "$12 \\times 7$", "$12 + 7$", "$12 \\div 7$", "$12 - 7$"),
    ("On partage 84 bonbons entre 6 enfants. Chacun en reçoit :", "$84 \\div 6$", "$84 - 6$", "$84 \\times 6$", "$84 + 6$"),
    ("Un trajet de 230 km : on a déjà fait 145 km. Il reste :", "$230 - 145$", "$230 + 145$", "$230 \\div 145$", "$145 \\times 2$"),
    ("Combien de boîtes de 6 œufs faut-il pour ranger 50 œufs ?", "$9$ boîtes", "$8$ boîtes", "$6$ boîtes", "$300$ boîtes"),
    ("Un bus transporte 52 élèves. Combien de bus faut-il pour 160 élèves ?", "$4$ bus", "$3$ bus", "$108$ bus", "$5$ bus"),
    ("Une salle a 18 rangées de 24 chaises. Combien de chaises en tout ?", "$432$", "$42$", "$342$", "$6$"),
    ("Il fait 8 °C à midi et la température baisse de 11 degrés. Il fait alors :", "$-3$ °C", "$3$ °C", "$19$ °C", "$-19$ °C"),
])

# ============================================================ NOMBRES ET CALCULS — RELATIFS
def m_opp(r):
    x = Fr(r.randrange(1, 200), r.choice([1, 10])) * r.choice([1, -1]); k = r.randrange(2)
    if k == 0: return (f"Quel est l'opposé de ${f(x)}$ ?", F(-x), [F(x), F(1 / x) if x else F(0), F(abs(x) + 1)])
    return (f"Quelle est la valeur absolue de ${f(x)}$ (sa distance à zéro) ?", F(abs(x)), [F(-abs(x)), F(abs(x) * 2), F(0)])
gen("num", "L'opposé de a est le nombre -a (même distance à zéro, signe contraire) ; la valeur absolue est la distance à zéro, toujours positive.", m_opp, 520)
fixed("num", "Positif : supérieur ou égal à 0 ; strictement positif : supérieur à 0 ; 0 est à la fois positif et négatif.", [
    ("Le nombre $0$ est :", "à la fois positif et négatif", "strictement positif", "strictement négatif", "ni positif ni négatif"),
    ("Le nombre $-0{,}5$ est :", "strictement négatif", "strictement positif", "positif", "nul"),
    ("Lequel de ces nombres est strictement positif ?", "$0{,}01$", "$0$", "$-3$", "$-0{,}01$"),
    ("Lequel de ces nombres est négatif ?", "$-2{,}7$", "$2{,}7$", "$0{,}3$", "$15$"),
    ("Une altitude de $-400$ m signifie :", "400 m sous le niveau de la mer", "400 m au-dessus de la mer", "4 000 m de profondeur", "une erreur"),
    ("Une température de $-12$ °C est :", "12 degrés en dessous de zéro", "12 degrés au-dessus de zéro", "très chaude", "nulle"),
    ("Un compte bancaire à $-50$ € signifie :", "qu'on doit 50 €", "qu'on a 50 €", "qu'on a gagné 50 €", "qu'il est fermé"),
    ("Les nombres relatifs sont formés :", "des nombres positifs et des nombres négatifs", "des nombres entiers seulement", "des fractions seulement", "des nombres négatifs seulement"),
])
def m_paren(r):
    a, b = r.randrange(1, 20), r.randrange(1, 20); k = r.randrange(3)
    if k == 0: return (f"Quelle écriture simplifiée correspond à ${a} + (-{b})$ ?", M(f"{a} - {b}"), [M(f"{a} + {b}"), M(f"-{a} - {b}"), M(f"-{a} + {b}")])
    if k == 1: return (f"Quelle écriture simplifiée correspond à ${a} - (-{b})$ ?", M(f"{a} + {b}"), [M(f"{a} - {b}"), M(f"-{a} - {b}"), M(f"-{a} + {b}")])
    return (f"Quelle écriture simplifiée correspond à $-{a} + (+{b})$ ?", M(f"-{a} + {b}"), [M(f"-{a} - {b}"), M(f"{a} + {b}"), M(f"{a} - {b}")])
gen("num", "Ajouter un négatif, c'est soustraire sa distance à zéro ; soustraire un négatif, c'est ajouter : + (-b) = - b et - (-b) = + b.", m_paren, 521)
def m_chain(r):
    xs = [r.randrange(-15, 16) for _ in range(r.randrange(3, 5))]; ops = [r.choice(["+", "-"]) for _ in xs[1:]]
    e = f(xs[0]); v = xs[0]
    for o, x in zip(ops, xs[1:]):
        e += f" {o} ({'+' if x >= 0 else ''}{f(x)})"; v = v + x if o == "+" else v - x
    return (f"Calcule ${e}$.", F(v), [F(-v) if v else F(1), F(v + 2), F(v - 4), F(sum(abs(x) for x in xs))])
gen("num", "Transforme chaque soustraction en addition de l'opposé, puis regroupe les positifs d'un côté et les négatifs de l'autre.", m_chain, 522)
def m_trou(r):
    a = r.randrange(-20, 30); b = r.randrange(-20, 30)
    return (f"Complète : ${f(a)} + \\ldots = {f(a + b)}$", F(b), [F(-b) if b else F(1), F(a + b + a), F(a - b) if a - b != b else F(b + 3)])
gen("num", "Addition à trou : le nombre manquant s'obtient par une soustraction (résultat - terme connu).", m_trou, 523)
def m_muldec(r):
    a = Fr(r.randrange(2, 99), r.choice([10, 100])); b = Fr(r.randrange(2, 10), r.choice([1, 10]))
    return (f"Calcule ${f(a)} \\times {f(b)}$.", F(a * b), [F(a * b * 10), F(a * b / 10), F(a + b)])
gen("num", "Multiplie sans les virgules, puis place la virgule : le produit a autant de décimales que les deux facteurs réunis.", m_muldec, 524)

# ============================================================ NOMBRES ET CALCULS — RATIONNELS
def m_fdec(r):
    p = r.choice([(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (3, 5), (1, 10), (7, 10), (1, 8), (3, 2), (5, 4), (9, 10)])
    x = Fr(*p)
    return (f"Quelle est l'écriture décimale de {fr(*p)} ?", F(x), [M(f"{p[0]}{{,}}{p[1]}"), F(x * 10), F(Fr(p[1], p[0])) if p[0] != p[1] else F(2)])
gen("num", "Fraction = quotient : 3/4 = 3 ÷ 4 = 0,75. À connaître : 1/2 = 0,5 ; 1/4 = 0,25 ; 3/4 = 0,75 ; 1/5 = 0,2 ; 1/10 = 0,1.", m_fdec, 530)
def m_quot(r):
    a, b = r.randrange(2, 12), r.randrange(2, 12)
    if math.gcd(a, b) != 1 or b == 1: a, b = 3, 7
    return (f"Quel nombre complète ${b} \\times \\ldots = {a}$ ?", fr(a, b), [fr(b, a), F(a - b) if a != b else F(1), F(a * b)])
gen("num", "Le nombre a/b est le nombre qui, multiplié par b, donne a : b × (a/b) = a.", m_quot, 531)
def m_entfrac(r):
    d = r.randrange(2, 10); e = r.randrange(1, 6); n = r.randrange(1, d); N = e * d + n
    return (f"Quelle écriture est égale à {fr(N, d)} ?", M(f"{e} + \\dfrac{{{n}}}{{{d}}}"), [M(f"{e + 1} + \\dfrac{{{n}}}{{{d}}}"), M(f"{n} + \\dfrac{{{e}}}{{{d}}}"), M(f"{e} + \\dfrac{{{d - n}}}{{{d}}}") if d - n != n else M(f"{e - 1} + \\dfrac{{{n}}}{{{d}}}")])
gen("num", "Cherche combien de fois le dénominateur tient dans le numérateur : c'est la partie entière, le reste forme la fraction inférieure à 1.", m_entfrac, 532)
def m_pc1(r):
    n = r.randrange(2, 99) * 100; p = r.choice([1, 10, 50, 1, 10])
    return (f"Combien vaut {p} % de {f(n)} ?", F(Fr(n * p, 100)), [F(Fr(n * p, 10)), F(Fr(n * p, 1000)), F(n - p)])
gen("num", "1 % d'un nombre = ce nombre ÷ 100 ; 10 % = ÷ 10 ; 50 % = la moitié.", m_pc1, 533)
def m_formes(r):
    p = r.choice([(1, 2), (1, 4), (3, 4), (1, 5), (2, 5), (1, 10), (3, 10), (7, 10)])
    x = Fr(*p); pc = int(x * 100)
    k = r.randrange(3)
    if k == 0: return (f"Quel nombre est égal à {fr(*p)} ?", M(f"{pc}\\,\\%"), [M(f"{p[0]}{p[1]}\\,\\%"), M(f"{pc // 10 if pc >= 10 else pc * 10}\\,\\%"), M(f"{100 - pc}\\,\\%")])
    if k == 1: return (f"Quelle fraction est égale à ${pc}\\,\\%$ ?", fr(*p), [fr(p[1], p[0]), fr(pc, 10), fr(p[0], p[1] * 10)])
    return (f"Quelle écriture décimale est égale à ${pc}\\,\\%$ ?", F(x), [F(pc), F(x / 10), F(x * 10)])
gen("num", "Un même nombre a plusieurs écritures : 1/4 = 0,25 = 25 % ; un pourcentage, c'est une fraction de dénominateur 100.", m_formes, 534)

# ============================================================ NOMBRES ET CALCULS — PUISSANCES
def m_notpui(r):
    a = r.randrange(2, 13); k = r.choice([2, 3])
    prod = " \\times ".join([str(a)] * k)
    return (f"Que signifie ${a}^{k}$ ?", M(prod), [M(f"{a} \\times {k}"), M(f"{k} \\times {k}" if k != a else f"{a} + {a}"), M(" + ".join([str(a)] * k))])
gen("num", "a² = a × a (a au carré) ; a³ = a × a × a (a au cube). Ce n'est pas a × 2 ni a × 3.", m_notpui, 540)
def m_carres(r):
    a = r.randrange(0, 13); k = r.randrange(2)
    if k == 0: return (f"Combien vaut ${a}^2$ ?", F(a * a), [F(2 * a) if 2 * a != a * a else F(a + 1), F(a * a + a), F((a + 1) ** 2)])
    s = a * a; return (f"De quel entier ${s}$ est-il le carré ?", F(a), [F(a + 1), F(s // 2) if s // 2 != a else F(a + 2), F(a - 1) if a > 0 else F(2)])
gen("num", "Carrés à connaître : 0, 1, 4, 9, 16, 25, 36, 49, 64, 81, 100, 121, 144.", m_carres, 541)
fixed("num", "10³ = 10 × 10 × 10 = 1 000. Les unités d'aire s'écrivent avec un carré (cm²), les unités de volume avec un cube (cm³).", [
    ("Combien vaut $10^3$ ?", "$1\\,000$", "$30$", "$100$", "$10\\,000$"),
    ("Combien vaut $10^2$ ?", "$100$", "$20$", "$1\\,000$", "$12$"),
    ("Une aire s'exprime en :", "$\\text{cm}^2$", "$\\text{cm}$", "$\\text{cm}^3$", "$\\text{L}$"),
    ("Un volume s'exprime en :", "$\\text{cm}^3$", "$\\text{cm}^2$", "$\\text{cm}$", "$\\text{kg}$"),
    ("Le volume d'un cube d'arête 10 cm est :", "$1\\,000\\text{ cm}^3$", "$100\\text{ cm}^3$", "$30\\text{ cm}^3$", "$600\\text{ cm}^3$"),
    ("$1\\text{ m}^2$ est l'aire d'un carré de côté :", "$1\\text{ m}$", "$2\\text{ m}$", "$10\\text{ m}$", "$0{,}5\\text{ m}$"),
    ("Combien de cubes de 1 cm d'arête remplissent un cube de 10 cm d'arête ?", "$1\\,000$", "$100$", "$10$", "$300$"),
    ("Combien vaut $1^3$ ?", "$1$", "$3$", "$0$", "$13$"),
])
def m_ecrpui(r):
    a = r.randrange(2, 11); k = r.choice([2, 3]); n = a ** k
    if n in (64, 1) and k == 3: k = 2; n = a * a
    return (f"Quelle écriture est égale à ${n}$ ?", M(f"{a}^{k}"), [M(f"{n // 2}^2") if n % 2 == 0 else M(f"{n}^1 \\times 2"), M(f"{a + 1}^{k}"), M(f"{k}^{a}") if k ** a != n else M(f"{a}^{5 - k}")])
gen("num", "Écrire un nombre comme un carré ou un cube : cherche quel nombre, multiplié 2 ou 3 fois par lui-même, le donne.", m_ecrpui, 542)
def m_exppui(r):
    a, b, c = r.randrange(2, 7), r.randrange(2, 5), r.randrange(1, 10); k = r.randrange(3)
    if k == 0: return (f"Calcule ${a}^2 + {c}$.", F(a * a + c), [F(2 * a + c), F((a + c) ** 2), F(a * a * c)])
    if k == 1: return (f"Calcule ${c} \\times {b}^2$.", F(c * b * b), [F((c * b) ** 2), F(c * 2 * b), F(c + b * b)])
    return (f"Calcule ${a}^2 - {b}^3$.", F(a * a - b ** 3), [F(2 * a - 3 * b), F(a * a + b ** 3), F((a - b) ** 2)])
gen("num", "Calcule d'abord les puissances, puis les multiplications, puis les additions et soustractions.", m_exppui, 543)
def m_litpui(r):
    x = r.randrange(1, 8); a = r.randrange(1, 10); k = r.randrange(3)
    if k == 0: return (f"Calcule $x^2 + {a}$ pour $x = {x}$.", F(x * x + a), [F(2 * x + a), F((x + a) ** 2), F(x * a + a)])
    if k == 1: return (f"Calcule ${a}x^2$ pour $x = {x}$.", F(a * x * x), [F((a * x) ** 2), F(2 * a * x), F(a + x * x)])
    return (f"Calcule $x^3$ pour $x = {x}$.", F(x ** 3), [F(3 * x), F(x * x), F(x + 3)])
gen("num", "Remplace la lettre par sa valeur, puis calcule la puissance avant le reste : pour x = 3, x² = 3 × 3 = 9.", m_litpui, 544)

# ============================================================ NOMBRES ET CALCULS — CALCUL LITTÉRAL
def m_motifs(r):
    a = r.randrange(2, 7); b = r.randrange(1, 6); n = r.randrange(6, 15)
    seq = ", ".join(str(a * i + b) for i in range(1, 5))
    return (f"Une suite de motifs compte {seq}… éléments aux étapes 1, 2, 3, 4. Combien d'éléments à l'étape {n} ?", F(a * n + b), [F(a * n), F(a * (n - 1) + b), F(a + b * n)])
gen("num", "Repère ce qu'on ajoute à chaque étape : avec +a à chaque étape, le nombre d'éléments à l'étape n vaut a × n + (ce qu'il reste).", m_motifs, 550)
fixed("num", "Une formule traduit une phrase : le double de n → 2n ; le triple → 3n ; le carré → n² ; le successeur → n + 1 ; le prédécesseur → n - 1.", [
    ("Le double du nombre $n$ s'écrit :", "$2n$", "$n^2$", "$n + 2$", "$n \\div 2$"),
    ("Le carré du nombre $n$ s'écrit :", "$n^2$", "$2n$", "$n + n$", "$4n$"),
    ("Le successeur de l'entier $n$ s'écrit :", "$n + 1$", "$n - 1$", "$2n$", "$n^1$"),
    ("Le prédécesseur de l'entier $n$ s'écrit :", "$n - 1$", "$n + 1$", "$1 - n$", "$\\dfrac{n}{2}$"),
    ("Le périmètre d'un carré de côté $c$ est :", "$4c$", "$c^2$", "$c + 4$", "$2c$"),
    ("L'aire d'un rectangle de longueur $L$ et de largeur $\\ell$ est :", "$L \\times \\ell$", "$2L + 2\\ell$", "$L + \\ell$", "$\\dfrac{L}{\\ell}$"),
    ("Le triple de $n$, augmenté de 5, s'écrit :", "$3n + 5$", "$3(n + 5)$", "$n^3 + 5$", "$5n + 3$"),
    ("Le périmètre d'un rectangle de longueur $L$ et de largeur $\\ell$ est :", "$2L + 2\\ell$", "$L \\times \\ell$", "$L + \\ell$", "$4L\\ell$"),
])
def m_subst(r):
    x = r.randrange(2, 10); a, b = r.randrange(2, 9), r.randrange(1, 15); k = r.randrange(3)
    if k == 0: return (f"Calcule ${a}x + {b}$ pour $x = {x}$.", F(a * x + b), [F(a + x + b), F(a * (x + b)), F(int(f"{a}{x}") + b)])
    if k == 1: return (f"Calcule ${a}(x - 1)$ pour $x = {x}$.", F(a * (x - 1)), [F(a * x - 1), F(a + x - 1), F(a * x)])
    return (f"Calcule $x^2 + {a}x$ pour $x = {x}$.", F(x * x + a * x), [F(2 * x + a * x), F(x * x + a + x), F((x + a) * 2)])
gen("num", "Remplace chaque lettre par sa valeur ; 3x signifie 3 × x (et pas 3 suivi de x).", m_subst, 551)
def m_tester(r):
    a, b, c = r.randrange(2, 6), r.randrange(1, 10), r.randrange(1, 10); x = r.randrange(1, 8)
    lhs = a * x + b; rhs_ok = c * x + (lhs - c * x)
    d = lhs - c * x
    if r.random() < 0.5:
        sd = f"+ {d}" if d >= 0 else f"- {-d}"
        return (f"Pour $x = {x}$, l'égalité ${a}x + {b} = {c}x {sd}$ est-elle vraie ?", "Oui, les deux membres valent " + F(lhs), ["Non, " + F(lhs) + " d'un côté et " + F(lhs + 1) + " de l'autre", "On ne peut pas savoir", "Oui, car $" + f"{a} = {c}" + "$"])
    d2 = d + r.randrange(1, 4)
    sd2 = f"+ {d2}" if d2 >= 0 else f"- {-d2}"
    return (f"Pour $x = {x}$, l'égalité ${a}x + {b} = {c}x {sd2}$ est-elle vraie ?", "Non : " + F(lhs) + " d'un côté et " + F(c * x + d2) + " de l'autre", ["Oui, les deux membres valent " + F(lhs), "Oui, toujours", "On ne peut pas savoir"])
gen("num", "Pour tester une égalité, calcule séparément chaque membre avec la valeur donnée, puis compare les deux résultats.", m_tester, 552)
fixed("num", "Le dernier calcul à effectuer donne la nature de l'expression : 3(x + 2) est un produit, 3x + 2 est une somme.", [
    ("L'expression $3(x + 2)$ est :", "un produit", "une somme", "une différence", "un quotient"),
    ("L'expression $3x + 2$ est :", "une somme", "un produit", "un quotient", "une puissance"),
    ("L'expression $5x - 7$ est :", "une différence", "un produit", "une somme de produits uniquement", "un quotient"),
    ("L'expression $(x + 1)(x - 1)$ est :", "un produit", "une somme", "une différence", "un carré"),
    ("L'expression $2x^2$ est :", "un produit", "une somme", "une différence", "un quotient"),
    ("L'expression $x + x^2$ est :", "une somme", "un produit", "un carré", "une différence"),
    ("L'expression $4(2x - 1)$ est :", "un produit", "une différence", "une somme", "un quotient"),
    ("L'expression $7 - 2x$ est :", "une différence", "un produit", "une somme", "un quotient"),
])
def m_dev(r):
    k = r.randrange(2, 10); a = r.randrange(1, 9); b = r.randrange(1, 12); s = r.choice(["+", "-"])
    return (f"Développe ${k}({a if a > 1 else ''}x {s} {b})$.", M(f"{k * a}x {s} {k * b}"), [M(f"{k * a}x {s} {b}"), M(f"{a}x {s} {k * b}"), M(f"{k + a}x {s} {k + b}"), M(f"{k * a}x {'-' if s == '+' else '+'} {k * b}")])
gen("num", "Développer : k(a + b) = ka + kb. Le facteur k multiplie chaque terme de la parenthèse.", m_dev, 553)
def m_factl(r):
    k = r.randrange(2, 10); a = r.randrange(1, 7); b = r.randrange(1, 9); s = r.choice(["+", "-"])
    return (f"Factorise ${k * a}x {s} {k * b}$.", M(f"{k}({a if a > 1 else ''}x {s} {b})"), [M(f"{k}({k * a}x {s} {b})"), M(f"{k * a}(x {s} {b})"), M(f"{k}({a if a > 1 else ''}x {s} {k * b})")])
gen("num", "Factoriser : ka + kb = k(a + b). Cherche le facteur commun aux deux termes.", m_factl, 554)
def m_red(r):
    a = Fr(r.randrange(1, 30), r.choice([1, 1, 10])); b = Fr(r.randrange(1, 30), r.choice([1, 10])); s = r.choice(["+", "-"])
    v = a + b if s == "+" else a - b
    return (f"Réduis ${f(a)}x {s} {f(b)}x$.", M(f"{f(v)}x"), [M(f"{f(a * b)}x"), M(f"{f(v)}x^2"), M(f"{f(a + b if s == '-' else abs(a - b))}x")])
gen("num", "Réduire ax + bx : on additionne (ou soustrait) les coefficients et on garde x : 3x + 5x = 8x.", m_red, 555)
fixed("num", "Un seul contre-exemple suffit pour prouver qu'une affirmation est fausse.", [
    ("Pour prouver que « le double d'un nombre est toujours plus grand que ce nombre » est faux, on peut prendre :", "$0$", "$5$", "$10$", "$1$"),
    ("Pour prouver que « le carré d'un nombre est toujours plus grand que ce nombre » est faux, on peut prendre :", "$0{,}5$", "$3$", "$10$", "$2$"),
    ("Pour prouver que « tout nombre impair est premier » est faux, on peut prendre :", "$9$", "$7$", "$3$", "$5$"),
    ("Pour prouver que « $2n + 1$ est toujours premier » est faux, on peut prendre :", "$n = 4$", "$n = 1$", "$n = 2$", "$n = 3$"),
    ("Pour prouver que « la somme de deux nombres est toujours supérieure à chacun » est faux, on peut prendre :", "$3$ et $-2$", "$3$ et $2$", "$1$ et $1$", "$10$ et $5$"),
    ("Pour prouver une affirmation vraie pour tous les nombres, il faut :", "une démonstration", "un seul exemple", "trois exemples", "un contre-exemple"),
    ("Pour prouver que « tous les multiples de 3 sont impairs » est faux, on peut prendre :", "$6$", "$9$", "$15$", "$3$"),
    ("Pour prouver que « diviser un nombre le rend toujours plus petit » est faux, on peut diviser par :", "$0{,}5$", "$2$", "$10$", "$4$"),
])
fixed("num", "Pour démontrer une propriété générale, on écrit les nombres avec des lettres : deux entiers consécutifs s'écrivent n et n + 1, un nombre pair 2n.", [
    ("La somme de deux entiers consécutifs $n$ et $n + 1$ s'écrit :", "$2n + 1$", "$2n$", "$n^2 + 1$", "$2n + 2$"),
    ("Comme $n + (n + 1) = 2n + 1$, la somme de deux entiers consécutifs est toujours :", "impaire", "paire", "un multiple de 3", "un carré"),
    ("La somme de trois entiers consécutifs $n - 1$, $n$ et $n + 1$ vaut :", "$3n$", "$3n + 3$", "$n^3$", "$3n - 1$"),
    ("Comme $(n - 1) + n + (n + 1) = 3n$, cette somme est toujours :", "un multiple de 3", "un nombre pair", "un nombre premier", "un carré"),
    ("Un nombre pair s'écrit :", "$2n$", "$n + 2$", "$2n + 1$", "$n^2$"),
    ("Un nombre impair s'écrit :", "$2n + 1$", "$2n$", "$n + 1$", "$3n$"),
    ("Pour tout nombre $x$, $2(x + 3) - 2x$ vaut :", "$6$", "$3$", "$2x + 6$", "$0$"),
    ("Pour tout nombre $x$, $5x - (2x + x)$ vaut :", "$2x$", "$3x$", "$x$", "$0$"),
])
def m_eq(r):
    k = r.randrange(3)
    if k == 0: a = r.randrange(2, 10); x = r.randrange(2, 15); return (f"Résous l'équation ${a}x = {a * x}$.", M(f"x = {x}"), [M(f"x = {a * x - a}"), M(f"x = {a * x * a}"), M(f"x = {a * x + a}")])
    if k == 1: b = r.randrange(1, 30); x = r.randrange(-10, 30); return (f"Résous l'équation $x + {b} = {x + b}$.", M(f"x = {x}"), [M(f"x = {x + 2 * b}"), M(f"x = {-x}") if x else M("x = 1"), M(f"x = {b}") if b != x else M(f"x = {b + 1}")])
    a = Fr(r.randrange(2, 9), 1); x = Fr(r.randrange(1, 9), r.choice([1, 2, 10])); return (f"Résous l'équation ${f(a)}x = {f(a * x)}$.", M(f"x = {f(x)}"), [M(f"x = {f(a * x - a)}"), M(f"x = {f(a * x * a)}"), M(f"x = {f(x * 10)}")])
gen("num", "Utilise l'opération inverse : si 4x = 28, alors x = 28 ÷ 4 ; si x + 7 = 12, alors x = 12 - 7.", m_eq, 556)
def m_model(r):
    a = r.randrange(2, 10); c = a * r.randrange(2, 12); b = r.randrange(2, 20); k = r.randrange(2)
    if k == 0: return (f"« Quel nombre, multiplié par {a}, donne {c} ? » se traduit par l'équation :", M(f"{a}x = {c}"), [M(f"x + {a} = {c}"), M(f"{c}x = {a}"), M(f"x = {a} \\times {c}")])
    return (f"« Quel nombre, augmenté de {b}, donne {c} ? » se traduit par l'équation :", M(f"x + {b} = {c}"), [M(f"{b}x = {c}"), M(f"x - {b} = {c}"), M(f"x = {b} + {c}")])
gen("num", "La lettre x désigne le nombre inconnu : « un nombre multiplié par 4 donne 28 » s'écrit 4x = 28.", m_model, 557)

# ============================================================ ESPACE ET GÉOMÉTRIE
fixed("geo", "Pour compter les cubes d'un empilement, compte étage par étage ; une vue de dessus montre une seule couche (les cubes du haut).", [
    ("Un empilement en pavé fait 3 cubes de long, 2 de large et 2 de haut. Il compte :", "$12$ cubes", "$7$ cubes", "$10$ cubes", "$6$ cubes"),
    ("Un empilement en pavé fait 4 cubes de long, 3 de large et 1 de haut. Il compte :", "$12$ cubes", "$8$ cubes", "$7$ cubes", "$16$ cubes"),
    ("Un escalier de 3 marches est fait de colonnes de 1, 2 et 3 cubes. Il compte :", "$6$ cubes", "$3$ cubes", "$9$ cubes", "$5$ cubes"),
    ("La vue de dessus d'un cube posé sur une table est :", "un carré", "un rectangle non carré", "un triangle", "un cercle"),
    ("La vue de dessus d'un cylindre posé debout est :", "un disque", "un rectangle", "un carré", "un triangle"),
    ("La vue de face d'un cylindre posé debout est :", "un rectangle", "un disque", "un triangle", "un losange"),
    ("Un cube de 3 cubes d'arête est formé de :", "$27$ petits cubes", "$9$ petits cubes", "$12$ petits cubes", "$18$ petits cubes"),
    ("Une pyramide à base carrée vue de dessus montre :", "un carré avec ses diagonales", "un triangle", "un disque", "un rectangle vide"),
])
fixed("geo", "Pavé et cube : 6 faces, 12 arêtes, 8 sommets. En perspective cavalière, les arêtes cachées sont en pointillés et les arêtes parallèles restent parallèles.", [
    ("Combien de faces a un pavé droit ?", "$6$", "$8$", "$12$", "$4$"),
    ("Combien d'arêtes a un cube ?", "$12$", "$8$", "$6$", "$10$"),
    ("Combien de sommets a un pavé droit ?", "$8$", "$6$", "$12$", "$4$"),
    ("En perspective cavalière, une arête cachée est dessinée :", "en pointillés", "en trait épais", "en rouge", "on ne la dessine jamais"),
    ("En perspective cavalière, deux arêtes parallèles dans la réalité sont :", "parallèles sur le dessin", "perpendiculaires sur le dessin", "confondues", "toujours de même longueur"),
    ("Un prisme droit à base triangulaire a :", "$5$ faces", "$6$ faces", "$4$ faces", "$3$ faces"),
    ("Les faces latérales d'un prisme droit sont des :", "rectangles", "triangles", "disques", "losanges"),
    ("Un cylindre de révolution a :", "deux bases qui sont des disques", "une seule base", "six faces", "des bases carrées"),
])
fixed("geo", "Un patron est une figure plane qui, pliée, forme le solide. Patron de cube : 6 carrés ; de cylindre : 2 disques et 1 rectangle.", [
    ("Combien de carrés compte le patron d'un cube ?", "$6$", "$4$", "$8$", "$12$"),
    ("Le patron d'un cylindre est formé de :", "deux disques et un rectangle", "un disque et un triangle", "trois rectangles", "deux carrés et un disque"),
    ("Le patron d'un pavé droit (non cube) est formé de :", "6 rectangles, égaux deux à deux", "6 carrés", "4 rectangles et 2 triangles", "8 rectangles"),
    ("Le patron d'un prisme droit à base triangulaire est formé de :", "2 triangles et 3 rectangles", "3 triangles et 2 rectangles", "6 rectangles", "1 triangle et 4 rectangles"),
    ("Dans le patron d'un cylindre, la longueur du rectangle est égale :", "au périmètre du disque de base", "au rayon", "au diamètre", "à la hauteur"),
    ("Une croix de 6 carrés (4 en ligne et un de chaque côté du 2e) est :", "un patron de cube", "un patron de pavé non cube", "un patron de cylindre", "pas un patron"),
    ("Six carrés alignés forment :", "pas un patron de cube", "un patron de cube", "un patron de pyramide", "un patron de prisme"),
    ("Une fois plié, un patron de cube donne combien de faces opposées deux à deux ?", "$3$ paires", "$2$ paires", "$6$ paires", "$4$ paires"),
])
def m_vol(r):
    k = r.randrange(3)
    if k == 0: a = r.randrange(2, 12); return (f"Quel est le volume d'un cube d'arête {a} cm ?", M(f"{a ** 3}\\text{{ cm}}^3"), [M(f"{a * a}\\text{{ cm}}^3"), M(f"{a * 3}\\text{{ cm}}^3"), M(f"{6 * a * a}\\text{{ cm}}^3")])
    if k == 1: L, l, h = r.randrange(2, 15), r.randrange(2, 10), r.randrange(2, 10); return (f"Quel est le volume d'un pavé de {L} cm × {l} cm × {h} cm ?", M(f"{L * l * h}\\text{{ cm}}^3"), [M(f"{L + l + h}\\text{{ cm}}^3"), M(f"{2 * (L * l + l * h + L * h)}\\text{{ cm}}^3"), M(f"{L * l}\\text{{ cm}}^3")])
    B, h = r.randrange(5, 40), r.randrange(2, 12); return (f"Un prisme droit a une base d'aire {B} cm² et une hauteur de {h} cm. Son volume est :", M(f"{B * h}\\text{{ cm}}^3"), [M(f"{B + h}\\text{{ cm}}^3"), M(f"{B * h // 2}\\text{{ cm}}^3") if B * h % 2 == 0 else M(f"{B * h + h}\\text{{ cm}}^3"), M(f"{B * h * 2}\\text{{ cm}}^3")])
gen("geo", "Volume d'un pavé = longueur × largeur × hauteur ; d'un cube = a³ ; d'un prisme droit = aire de la base × hauteur.", m_vol, 560)
def m_unitv(r):
    pairs = [("1 \\text{ L}", "1 \\text{ dm}^3"), ("1 \\text{ mL}", "1 \\text{ cm}^3"), ("1 \\text{ m}^3", "1\\,000 \\text{ L}"), ("1 \\text{ dm}^3", "1\\,000 \\text{ cm}^3")]
    k = r.randrange(5)
    if k < 4: a, b = pairs[k]; w = [p[1] for p in pairs if p[1] != b]; return (f"Complète : ${a} = \\ldots$", M(b), [M(x) for x in w])
    v = r.randrange(2, 50) * 100; return (f"Combien de litres contiennent ${v}\\text{{ cm}}^3$ ?", M(f"{f(Fr(v, 1000))}\\text{{ L}}"), [M(f"{v // 10}\\text{{ L}}"), M(f"{v}\\text{{ L}}"), M(f"{f(Fr(v, 100))}\\text{{ L}}")])
for i in range(1):
    pass
def m_unitv2(r):
    k = r.randrange(4); v = r.randrange(2, 90)
    if k == 0: return (f"Convertis ${v}\\text{{ L}}$ en $\\text{{cm}}^3$.", M(f"{v * 1000}\\text{{ cm}}^3"), [M(f"{v * 100}\\text{{ cm}}^3"), M(f"{v * 10}\\text{{ cm}}^3"), M(f"{v}\\text{{ cm}}^3")])
    if k == 1: return (f"Convertis ${v}\\text{{ dm}}^3$ en litres.", M(f"{v}\\text{{ L}}"), [M(f"{v * 10}\\text{{ L}}"), M(f"{v * 1000}\\text{{ L}}"), M(f"{f(Fr(v, 10))}\\text{{ L}}")])
    if k == 2: return (f"Convertis ${v * 100}\\text{{ cm}}^3$ en litres.", M(f"{f(Fr(v, 10))}\\text{{ L}}"), [M(f"{v}\\text{{ L}}"), M(f"{v * 10}\\text{{ L}}"), M(f"{f(Fr(v, 100))}\\text{{ L}}")])
    return (f"Convertis ${f(Fr(v, 10))}\\text{{ m}}^3$ en litres.", M(f"{v * 100}\\text{{ L}}"), [M(f"{v * 10}\\text{{ L}}"), M(f"{v}\\text{{ L}}"), M(f"{v * 1000}\\text{{ L}}")])
gen("geo", "1 L = 1 dm³ = 1 000 cm³ ; 1 mL = 1 cm³ ; 1 m³ = 1 000 L. En volume, on passe d'une unité à la suivante en multipliant par 1 000.", m_unitv2, 561)
def m_disque(r):
    k = r.randrange(2); R = r.randrange(1, 11); h = r.randrange(2, 12)
    if k == 0: return (f"Quelle est l'aire d'un disque de rayon {R} cm ?", M(f"{R * R}\\pi\\text{{ cm}}^2"), [M(f"{2 * R}\\pi\\text{{ cm}}^2"), M(f"{R * R * 4}\\pi\\text{{ cm}}^2") if R > 1 else M("4\\pi\\text{ cm}^2"), M(f"{R}\\pi\\text{{ cm}}^2") if R > 1 else M("2\\text{ cm}^2")])
    return (f"Quel est le volume d'un cylindre de rayon {R} cm et de hauteur {h} cm ?", M(f"{R * R * h}\\pi\\text{{ cm}}^3"), [M(f"{2 * R * h}\\pi\\text{{ cm}}^3"), M(f"{R * h}\\pi\\text{{ cm}}^3") if R > 1 else M(f"{h + 1}\\pi\\text{{ cm}}^3"), M(f"{R * R + h}\\pi\\text{{ cm}}^3")])
gen("geo", "Aire d'un disque = π × r × r ; volume d'un cylindre = aire du disque de base × hauteur = π × r² × h.", m_disque, 562)
fixed("geo", "La symétrie axiale (par rapport à une droite) conserve les longueurs, les angles et les aires ; l'axe est la médiatrice du segment qui joint un point à son symétrique.", [
    ("Par une symétrie axiale, un segment de 5 cm a pour image un segment de :", "$5$ cm", "$10$ cm", "$2{,}5$ cm", "longueur variable"),
    ("Si M' est le symétrique de M par rapport à la droite (d), alors (d) est :", "la médiatrice de [MM']", "parallèle à (MM')", "la droite (MM')", "la bissectrice de [MM']"),
    ("Le symétrique d'un point situé sur l'axe est :", "le point lui-même", "un point de l'autre côté", "le point le plus éloigné", "il n'existe pas"),
    ("Par symétrie axiale, un angle de 40° a pour image un angle de :", "$40°$", "$80°$", "$140°$", "$20°$"),
    ("Sur un quadrillage, le symétrique du point (2 ; 3) par rapport à l'axe des ordonnées est :", "$(-2\\,;\\,3)$", "$(2\\,;\\,-3)$", "$(-2\\,;\\,-3)$", "$(3\\,;\\,2)$"),
    ("Sur un quadrillage, le symétrique du point (4 ; 1) par rapport à l'axe des abscisses est :", "$(4\\,;\\,-1)$", "$(-4\\,;\\,1)$", "$(1\\,;\\,4)$", "$(-4\\,;\\,-1)$"),
    ("Pour construire le symétrique d'un point sur feuille blanche, on utilise :", "l'équerre et le compas (ou la règle graduée)", "seulement le rapporteur", "seulement la calculatrice", "un compas seul sans axe"),
    ("Par symétrie axiale, l'image d'un cercle est :", "un cercle de même rayon", "un cercle de rayon double", "une droite", "un carré"),
])
fixed("geo", "Le demi-tour (symétrie centrale) de centre O : O est le milieu de [MM']. Il conserve longueurs, angles et aires ; l'image d'une droite est une droite parallèle.", [
    ("Le demi-tour de centre O correspond à une rotation de :", "$180°$", "$90°$", "$360°$", "$45°$"),
    ("Par le demi-tour de centre O, l'image d'une droite est :", "une droite parallèle", "une droite perpendiculaire", "un cercle", "un point"),
    ("Par le demi-tour de centre O, l'image du point O est :", "O lui-même", "un point à 180° de O", "il n'en a pas", "un point au hasard"),
    ("Par un demi-tour, l'image d'un segment de 6 cm mesure :", "$6$ cm", "$12$ cm", "$3$ cm", "$0$ cm"),
    ("Par un demi-tour, l'aire d'une figure est :", "conservée", "doublée", "divisée par deux", "nulle"),
    ("Un demi-tour, c'est aussi :", "une symétrie centrale", "une symétrie axiale", "un agrandissement", "une translation"),
    ("Dans un repère, le symétrique de (3 ; 2) par le demi-tour de centre l'origine est :", "$(-3\\,;\\,-2)$", "$(-3\\,;\\,2)$", "$(3\\,;\\,-2)$", "$(2\\,;\\,3)$"),
    ("Par un demi-tour, un angle de 70° a pour image un angle de :", "$70°$", "$110°$", "$140°$", "$250°$"),
])
fixed("geo", "Une figure a un axe de symétrie si on peut la plier le long de cet axe et que les deux parties se superposent. Un centre de symétrie : la figure est invariante par un demi-tour.", [
    ("Combien d'axes de symétrie a un carré ?", "$4$", "$2$", "$1$", "$0$"),
    ("Combien d'axes de symétrie a un rectangle (non carré) ?", "$2$", "$4$", "$1$", "$0$"),
    ("Combien d'axes de symétrie a un triangle équilatéral ?", "$3$", "$1$", "$0$", "$6$"),
    ("Combien d'axes de symétrie a un triangle isocèle (non équilatéral) ?", "$1$", "$2$", "$3$", "$0$"),
    ("Combien d'axes de symétrie a un cercle ?", "une infinité", "$1$", "$2$", "$4$"),
    ("Laquelle de ces figures a un centre de symétrie ?", "un parallélogramme", "un triangle équilatéral", "un trapèze quelconque", "un triangle isocèle"),
    ("Une rosace régulière à 6 pétales possède :", "6 axes de symétrie", "1 axe de symétrie", "aucun axe", "2 axes de symétrie"),
    ("Dans une frise, un même motif est répété par :", "glissement (translation) et parfois symétrie", "agrandissement", "réduction", "rotation de 37°"),
])
fixed("geo", "Angles : nul 0°, aigu entre 0° et 90°, droit 90°, obtus entre 90° et 180°, plat 180°, plein 360°.", [
    ("Un angle de 90° est un angle :", "droit", "plat", "aigu", "obtus"),
    ("Un angle de 180° est un angle :", "plat", "droit", "plein", "nul"),
    ("Un angle de 360° est un angle :", "plein", "plat", "nul", "obtus"),
    ("Un angle de 35° est un angle :", "aigu", "obtus", "droit", "plat"),
    ("Un angle de 125° est un angle :", "obtus", "aigu", "plat", "droit"),
    ("Un angle de 0° est un angle :", "nul", "plat", "plein", "aigu"),
    ("Les angles de l'équerre à 45° mesurent :", "$45°$, $45°$ et $90°$", "$30°$, $60°$ et $90°$", "$60°$, $60°$ et $60°$", "$45°$, $90°$ et $90°$"),
    ("Les angles de l'équerre à 30° mesurent :", "$30°$, $60°$ et $90°$", "$45°$, $45°$ et $90°$", "$30°$, $30°$ et $120°$", "$60°$, $60°$ et $60°$"),
])
def m_angpaires(r):
    a = r.randrange(15, 170); k = r.randrange(3)
    if k == 0: return (f"Deux angles opposés par le sommet : l'un mesure {a}°. L'autre mesure :", M(f"{a}°"), [M(f"{180 - a}°"), M(f"{360 - a}°"), M(f"{abs(90 - a)}°") if a != 45 else M("90°")])
    if k == 1: return (f"Deux angles supplémentaires : l'un mesure {a}°. L'autre mesure :", M(f"{180 - a}°"), [M(f"{a}°") if a != 90 else M("0°"), M(f"{360 - a}°"), M(f"{abs(90 - a)}°") if abs(90 - a) != 180 - a else M("45°")])
    b = r.randrange(10, 80); return (f"Deux angles adjacents mesurent {b}° et {a % 90 + 5}°. L'angle qu'ils forment ensemble mesure :", M(f"{b + a % 90 + 5}°"), [M(f"{abs(b - a % 90 - 5)}°") if b != a % 90 + 5 else M("1°"), M(f"{180 - b - a % 90 - 5}°"), M(f"{(b + a % 90 + 5) * 2}°")])
gen("geo", "Opposés par le sommet : même mesure. Supplémentaires : somme de 180°. Adjacents : même sommet, un côté commun, les mesures s'ajoutent.", m_angpaires, 563)
fixed("geo", "La bissectrice d'un angle est la demi-droite qui le partage en deux angles de même mesure.", [
    ("La bissectrice d'un angle de 80° le partage en deux angles de :", "$40°$", "$80°$", "$160°$", "$20°$"),
    ("La bissectrice d'un angle droit forme avec ses côtés des angles de :", "$45°$", "$90°$", "$30°$", "$60°$"),
    ("La bissectrice d'un angle plat forme avec ses côtés des angles de :", "$90°$", "$180°$", "$45°$", "$60°$"),
    ("Si la bissectrice partage un angle en deux angles de 35°, l'angle mesure :", "$70°$", "$35°$", "$17{,}5°$", "$145°$"),
    ("La bissectrice d'un angle est :", "une demi-droite issue du sommet", "un segment quelconque", "une droite perpendiculaire à un côté", "un cercle"),
    ("Dans un triangle équilatéral, la bissectrice d'un angle partage cet angle en deux angles de :", "$30°$", "$60°$", "$45°$", "$90°$"),
    ("Tout point de la bissectrice d'un angle est :", "à égale distance des deux côtés de l'angle", "sur un côté", "au sommet", "à 1 cm du sommet"),
    ("Pour tracer la bissectrice d'un angle de 120°, on mesure deux angles de :", "$60°$", "$120°$", "$240°$", "$30°$"),
])
fixed("geo", "Codages : deux traits identiques = même longueur ; un petit carré = angle droit. Isocèle : 2 côtés égaux ; équilatéral : 3 ; rectangle : un angle droit.", [
    ("Un triangle avec deux côtés codés de la même façon est :", "isocèle", "équilatéral", "rectangle", "quelconque"),
    ("Un triangle avec trois côtés codés de la même façon est :", "équilatéral", "isocèle rectangle", "rectangle", "quelconque"),
    ("Un triangle avec un petit carré à un sommet est :", "rectangle", "isocèle", "équilatéral", "obtus"),
    ("Un triangle avec un angle droit et deux côtés égaux codés est :", "isocèle rectangle", "équilatéral", "quelconque", "isocèle obtus"),
    ("Les angles d'un triangle équilatéral mesurent :", "$60°$ chacun", "$90°$, $45°$, $45°$", "$30°$, $60°$, $90°$", "$120°$ chacun"),
    ("Dans un triangle isocèle, les angles à la base sont :", "égaux", "droits", "supplémentaires", "toujours de 60°"),
    ("Un triangle isocèle rectangle a des angles de :", "$90°$, $45°$, $45°$", "$90°$, $60°$, $30°$", "$60°$, $60°$, $60°$", "$90°$, $90°$, $0°$"),
    ("Le sommet principal d'un triangle isocèle est :", "le sommet commun aux deux côtés égaux", "le sommet de l'angle droit", "n'importe quel sommet", "le milieu de la base"),
])
fixed("geo", "La médiatrice d'un segment est la droite perpendiculaire au segment en son milieu ; tout point de la médiatrice est à égale distance des extrémités. Les trois médiatrices d'un triangle se coupent au centre du cercle circonscrit.", [
    ("La médiatrice d'un segment est :", "la droite perpendiculaire au segment en son milieu", "une droite parallèle au segment", "la droite qui passe par une extrémité", "un cercle"),
    ("Un point de la médiatrice de [AB] est :", "à égale distance de A et de B", "plus près de A", "sur le segment uniquement", "à 1 cm de A"),
    ("Les trois médiatrices d'un triangle se coupent :", "au centre du cercle circonscrit", "au milieu d'un côté", "à un sommet", "jamais"),
    ("Le cercle circonscrit à un triangle passe :", "par les trois sommets", "par les milieux des côtés", "par un seul sommet", "par le centre de gravité seulement"),
    ("Dans un triangle rectangle, le centre du cercle circonscrit est :", "le milieu de l'hypoténuse", "le sommet de l'angle droit", "à l'extérieur du triangle", "au milieu d'un petit côté"),
    ("Dans un triangle rectangle, le rayon du cercle circonscrit vaut :", "la moitié de l'hypoténuse", "l'hypoténuse", "le plus petit côté", "le double de l'hypoténuse"),
    ("Dans un triangle isocèle en A, la médiatrice de la base [BC] passe par :", "le sommet A", "le milieu de [AB]", "le point B", "aucun sommet"),
    ("Pour tracer la médiatrice d'un segment au compas, on trace :", "deux arcs de même rayon centrés aux extrémités", "un seul cercle centré au milieu", "un arc centré au milieu", "un angle de 45°"),
])
fixed("geo", "Une hauteur est la droite qui passe par un sommet et qui est perpendiculaire au côté opposé ; les trois hauteurs d'un triangle sont concourantes.", [
    ("Une hauteur d'un triangle passe par un sommet et est :", "perpendiculaire au côté opposé", "parallèle au côté opposé", "le milieu du côté opposé", "une bissectrice"),
    ("Combien de hauteurs a un triangle ?", "$3$", "$1$", "$2$", "$6$"),
    ("Les trois hauteurs d'un triangle sont :", "concourantes (elles se coupent en un même point)", "parallèles", "de même longueur", "confondues"),
    ("Dans un triangle rectangle, deux des hauteurs sont :", "les côtés de l'angle droit", "l'hypoténuse", "les médiatrices", "les médianes"),
    ("Pour tracer une hauteur, on utilise surtout :", "l'équerre", "le compas", "le rapporteur", "la calculatrice"),
    ("La hauteur issue de A dans le triangle ABC est perpendiculaire à :", "$(BC)$", "$(AB)$", "$(AC)$", "la médiane"),
    ("Dans un triangle obtus, le point de concours des hauteurs est :", "à l'extérieur du triangle", "au milieu d'un côté", "toujours à l'intérieur", "sur un sommet"),
    ("Aire d'un triangle de base 8 cm et de hauteur 5 cm :", "$20\\text{ cm}^2$", "$40\\text{ cm}^2$", "$13\\text{ cm}^2$", "$26\\text{ cm}^2$"),
])
fixed("geo", "Une médiane joint un sommet au milieu du côté opposé ; elle partage le triangle en deux triangles de même aire.", [
    ("Une médiane d'un triangle joint un sommet :", "au milieu du côté opposé", "perpendiculairement au côté opposé", "au centre du cercle circonscrit", "au sommet suivant"),
    ("Une médiane partage un triangle en deux triangles :", "de même aire", "de même périmètre", "isocèles", "rectangles"),
    ("Si un triangle a une aire de 30 cm², chacun des deux triangles formés par une médiane a une aire de :", "$15\\text{ cm}^2$", "$30\\text{ cm}^2$", "$10\\text{ cm}^2$", "$60\\text{ cm}^2$"),
    ("Combien de médianes a un triangle ?", "$3$", "$1$", "$2$", "$4$"),
    ("Pour tracer une médiane, il faut d'abord placer :", "le milieu d'un côté", "un angle droit", "le centre du cercle circonscrit", "une bissectrice"),
    ("Pourquoi une médiane partage-t-elle le triangle en deux aires égales ?", "les deux triangles ont des bases égales et la même hauteur", "ils sont toujours superposables", "ils ont le même périmètre", "par hasard"),
    ("Dans un triangle isocèle en A, la médiane issue de A est aussi :", "la hauteur et la médiatrice de la base", "un côté", "parallèle à la base", "plus longue que les côtés"),
    ("Dans un triangle équilatéral, médianes, hauteurs et médiatrices sont :", "confondues deux à deux (les mêmes droites)", "toutes différentes", "parallèles", "inexistantes"),
])
fixed("geo", "Pour construire un triangle, il faut trois données : trois longueurs, deux longueurs et l'angle entre elles, ou une longueur et les deux angles qui l'encadrent.", [
    ("Peut-on construire un triangle de côtés 3 cm, 4 cm et 9 cm ?", "Non, car $3 + 4 < 9$", "Oui", "Oui, il est rectangle", "Non, car $9$ est impair"),
    ("Peut-on construire un triangle de côtés 5 cm, 6 cm et 10 cm ?", "Oui, car $5 + 6 > 10$", "Non, car $10 > 6$", "Non, car $5 + 6 \\neq 10$", "Oui, il est équilatéral"),
    ("Si $AB + BC = AC$, les points A, B et C sont :", "alignés, B est sur le segment [AC]", "les sommets d'un vrai triangle", "les sommets d'un triangle rectangle", "confondus"),
    ("Pour construire un triangle connaissant ses trois côtés, on utilise :", "la règle et le compas", "seulement le rapporteur", "seulement l'équerre", "la calculatrice"),
    ("Pour construire un triangle avec deux côtés et l'angle compris, on utilise :", "la règle et le rapporteur", "seulement le compas", "seulement l'équerre", "un patron"),
    ("Peut-on construire un triangle avec des angles de 100° et 90° ?", "Non, leur somme dépasse 180°", "Oui", "Oui, il est rectangle", "Oui, il est obtus"),
    ("Un triangle avec un côté de 5 cm et deux angles de 60° adjacents à ce côté est :", "équilatéral", "rectangle", "impossible", "isocèle obtus"),
    ("Combien de données faut-il au minimum pour construire un triangle ?", "$3$", "$2$", "$1$", "$6$"),
])
fixed("geo", "Un parallélogramme est un quadrilatère dont les côtés opposés sont parallèles. Ses diagonales se coupent en leur milieu ; ses côtés opposés ont la même longueur.", [
    ("Un parallélogramme est un quadrilatère dont :", "les côtés opposés sont parallèles", "tous les côtés sont égaux", "les diagonales sont perpendiculaires", "un angle est droit"),
    ("Les diagonales d'un parallélogramme :", "se coupent en leur milieu", "sont toujours perpendiculaires", "ont toujours la même longueur", "sont parallèles"),
    ("Un quadrilatère dont les diagonales se coupent en leur milieu est :", "un parallélogramme", "un trapèze quelconque", "un cerf-volant", "un triangle"),
    ("Un quadrilatère non croisé dont les côtés opposés ont deux à deux la même longueur est :", "un parallélogramme", "un trapèze", "toujours un carré", "un losange obligatoirement"),
    ("ABCD est un parallélogramme de centre O. Si AC = 10 cm, alors AO =", "$5$ cm", "$10$ cm", "$20$ cm", "on ne peut pas savoir"),
    ("ABCD est un parallélogramme. Si AB = 7 cm, alors CD =", "$7$ cm", "$14$ cm", "$3{,}5$ cm", "on ne peut pas savoir"),
    ("Le centre de symétrie d'un parallélogramme est :", "le point d'intersection de ses diagonales", "un sommet", "le milieu d'un côté", "il n'en a pas"),
    ("Pour construire un parallélogramme connaissant trois sommets A, B, C, on peut :", "tracer les parallèles à (AB) par C et à (BC) par A", "tracer un cercle de centre A", "prolonger (AB) seulement", "mesurer un angle de 60°"),
])
fixed("geo", "Rectangle : parallélogramme avec un angle droit (diagonales de même longueur). Losange : 4 côtés égaux (diagonales perpendiculaires). Carré : les deux à la fois.", [
    ("Un parallélogramme dont les diagonales ont la même longueur est :", "un rectangle", "un losange", "un trapèze", "un cerf-volant"),
    ("Un parallélogramme dont les diagonales sont perpendiculaires est :", "un losange", "un rectangle", "un trapèze", "toujours un carré"),
    ("Un parallélogramme qui a un angle droit est :", "un rectangle", "un losange", "un trapèze isocèle", "un triangle"),
    ("Un parallélogramme qui a deux côtés consécutifs égaux est :", "un losange", "un rectangle", "un trapèze", "un pentagone"),
    ("Un quadrilatère à la fois rectangle et losange est :", "un carré", "un trapèze", "un parallélogramme quelconque", "impossible"),
    ("Les diagonales d'un carré sont :", "de même longueur, perpendiculaires et de même milieu", "seulement perpendiculaires", "seulement de même longueur", "parallèles"),
    ("Un losange a :", "quatre côtés de même longueur", "quatre angles droits", "des diagonales de même longueur", "seulement deux côtés égaux"),
    ("Un rectangle a :", "quatre angles droits", "quatre côtés égaux", "des diagonales perpendiculaires", "un seul angle droit"),
])
fixed("geo", "Polygones : triangle 3 côtés, quadrilatère 4, pentagone 5, hexagone 6. Trapèze : quadrilatère avec deux côtés parallèles.", [
    ("Un pentagone a :", "$5$ côtés", "$6$ côtés", "$4$ côtés", "$8$ côtés"),
    ("Un hexagone a :", "$6$ côtés", "$5$ côtés", "$8$ côtés", "$7$ côtés"),
    ("Un trapèze est un quadrilatère qui a :", "deux côtés parallèles", "quatre côtés égaux", "quatre angles droits", "aucun côté parallèle"),
    ("Un quadrilatère est un polygone à :", "$4$ côtés", "$3$ côtés", "$5$ côtés", "$6$ côtés"),
    ("Un octogone a :", "$8$ côtés", "$6$ côtés", "$10$ côtés", "$12$ côtés"),
    ("Un rectangle est aussi un :", "parallélogramme", "losange", "pentagone", "triangle"),
    ("Un carré est aussi un :", "losange et un rectangle", "trapèze isocèle seulement", "pentagone", "hexagone"),
    ("Un hexagone régulier peut être découpé en :", "6 triangles équilatéraux", "4 carrés", "3 rectangles", "5 losanges"),
])
def m_convla(r):
    k = r.randrange(4); v = r.randrange(2, 95)
    if k == 0: return (f"Convertis ${v}\\text{{ m}}^2$ en $\\text{{dm}}^2$.", M(f"{v * 100}\\text{{ dm}}^2"), [M(f"{v * 10}\\text{{ dm}}^2"), M(f"{v * 1000}\\text{{ dm}}^2"), M(f"{f(Fr(v, 100))}\\text{{ dm}}^2")])
    if k == 1: return (f"Convertis ${v * 100}\\text{{ cm}}^2$ en $\\text{{dm}}^2$.", M(f"{v}\\text{{ dm}}^2"), [M(f"{v * 10}\\text{{ dm}}^2"), M(f"{v * 1000}\\text{{ dm}}^2"), M(f"{f(Fr(v, 10))}\\text{{ dm}}^2")])
    if k == 2: return (f"Convertis ${f(Fr(v, 10))}\\text{{ km}}$ en mètres.", M(f"{v * 100}\\text{{ m}}"), [M(f"{v * 10}\\text{{ m}}"), M(f"{v}\\text{{ m}}"), M(f"{v * 1000}\\text{{ m}}")])
    return (f"Convertis ${v}\\text{{ mm}}$ en $\\text{{cm}}$.", M(f"{f(Fr(v, 10))}\\text{{ cm}}"), [M(f"{v * 10}\\text{{ cm}}"), M(f"{f(Fr(v, 100))}\\text{{ cm}}"), M(f"{v}\\text{{ cm}}")])
gen("geo", "Longueurs : on change d'unité en multipliant ou divisant par 10. Aires : par 100 (1 m² = 100 dm² = 10 000 cm²).", m_convla, 564)
def m_airecomp(r):
    L, l = r.randrange(4, 12), r.randrange(3, 9); b = r.randrange(2, L); h = r.randrange(2, 8); k = r.randrange(2)
    if k == 0: return (f"Une figure est formée d'un rectangle de {L} cm × {l} cm et d'un triangle posé sur la longueur, de hauteur {h} cm. Son aire est :", M(f"{f(L * l + Fr(L * h, 2))}\\text{{ cm}}^2"), [M(f"{L * l + L * h}\\text{{ cm}}^2"), M(f"{L * l}\\text{{ cm}}^2"), M(f"{2 * (L + l) + h}\\text{{ cm}}^2")])
    return (f"On retire un carré de {b} cm de côté d'un rectangle de {L} cm × {l + b} cm. L'aire restante est :", M(f"{L * (l + b) - b * b}\\text{{ cm}}^2"), [M(f"{L * (l + b) - 4 * b}\\text{{ cm}}^2"), M(f"{L * (l + b)}\\text{{ cm}}^2"), M(f"{L * (l + b) + b * b}\\text{{ cm}}^2")])
gen("geo", "Aire d'une figure complexe : découpe-la en figures simples (rectangles, triangles), puis additionne ou soustrais leurs aires.", m_airecomp, 565)

# ============================================================ DONNÉES ET PROBABILITÉS
def m_effectif(r):
    vals = [r.randrange(1, 6) for _ in range(r.randrange(10, 16))]; v = r.choice(vals)
    return (f"Notes d'un QCM : {', '.join(map(str, vals))}. Quel est l'effectif de la note {v} ?", F(vals.count(v)), [F(len(vals)), F(vals.count(v) + 1), F(v)])
gen("ogd", "L'effectif d'une valeur est le nombre de fois où elle apparaît ; l'effectif total est le nombre de données.", m_effectif, 570)
fixed("ogd", "Choisir un graphique : diagramme circulaire pour des parts d'un tout ; diagramme en barres pour comparer des effectifs ; graphique cartésien (courbe) pour une évolution dans le temps.", [
    ("Pour montrer la répartition des élèves par moyen de transport (parts d'un tout), on choisit :", "un diagramme circulaire", "un graphique cartésien", "un tableau de proportionnalité", "un patron"),
    ("Pour montrer l'évolution de la température heure par heure, on choisit :", "un graphique cartésien (courbe)", "un diagramme circulaire", "un histogramme de parts", "une rosace"),
    ("Pour comparer les effectifs de plusieurs classes, on choisit :", "un diagramme en barres", "un graphique cartésien", "une frise", "un patron"),
    ("Dans un diagramme circulaire, un quart du disque correspond à un angle de :", "$90°$", "$45°$", "$25°$", "$180°$"),
    ("Dans un diagramme circulaire, la moitié des effectifs correspond à un angle de :", "$180°$", "$90°$", "$50°$", "$360°$"),
    ("Dans un diagramme circulaire, 10 % des effectifs correspondent à un angle de :", "$36°$", "$10°$", "$90°$", "$3{,}6°$"),
    ("Le logiciel qui permet de faire des tableaux et des graphiques s'appelle :", "un tableur", "un traitement de texte", "un navigateur", "un éditeur de photos"),
    ("Pour des données regroupées en classes (tailles de 140 à 150 cm…), on utilise :", "un histogramme", "un diagramme circulaire uniquement", "une frise", "une rosace"),
])
fixed("ogd", "Vocabulaire : une expérience aléatoire a plusieurs issues possibles ; un événement est réalisé par une ou plusieurs issues.", [
    ("Lancer un dé est :", "une expérience aléatoire", "une issue", "un événement certain", "une fréquence"),
    ("En lançant un dé, « obtenir 4 » est :", "une issue", "une expérience", "un événement impossible", "une fréquence"),
    ("« Obtenir un nombre pair » avec un dé est un événement réalisé par :", "3 issues : 2, 4 et 6", "1 issue", "6 issues", "2 issues"),
    ("Combien d'issues a le lancer d'une pièce ?", "$2$", "$1$", "$3$", "$6$"),
    ("« Obtenir 7 » avec un dé à six faces est un événement :", "impossible", "certain", "probable", "équiprobable"),
    ("« Obtenir un nombre inférieur à 10 » avec un dé à six faces est un événement :", "certain", "impossible", "peu probable", "rare"),
    ("Une expérience est aléatoire quand :", "on ne peut pas prévoir le résultat à l'avance", "le résultat est toujours le même", "on fait un calcul", "on connaît le résultat"),
    ("Tirer une carte au hasard dans un jeu de 32 cartes a combien d'issues ?", "$32$", "$4$", "$8$", "$52$"),
])
fixed("ogd", "« Une chance sur quatre » se traduit par une probabilité de 1/4 = 0,25 = 25 %.", [
    ("« Une chance sur quatre » correspond à la probabilité :", "$\\dfrac{1}{4}$", "$\\dfrac{4}{1}$", "$0{,}4$", "$4\\,\\%$"),
    ("« Une chance sur deux » correspond à :", "$50\\,\\%$", "$2\\,\\%$", "$20\\,\\%$", "$0{,}2$"),
    ("La probabilité d'obtenir pile avec une pièce équilibrée est :", "$0{,}5$", "$1$", "$0{,}2$", "$2$"),
    ("La probabilité d'obtenir 6 avec un dé équilibré est :", "$\\dfrac{1}{6}$", "$\\dfrac{6}{1}$", "$0{,}6$", "$6\\,\\%$"),
    ("Une probabilité de $0{,}1$ correspond à :", "une chance sur dix", "une chance sur un", "dix chances sur une", "aucune chance"),
    ("La probabilité d'un événement certain est :", "$1$", "$0$", "$100$", "$0{,}5$"),
    ("Ne pas trouver la bonne combinaison au loto a une probabilité :", "très proche de 1", "très proche de 0", "égale à 0,5", "égale à 0"),
    ("Obtenir dix fois de suite 1 avec un dé a une probabilité :", "très proche de 0 (mais pas nulle)", "égale à 1", "égale à 0,5", "égale à 1/6"),
])

# ============================================================ PROPORTIONNALITÉ, FONCTIONS
fixed("pfo", "Une situation est de proportionnalité si on passe d'une grandeur à l'autre en multipliant toujours par le même nombre (double de l'une → double de l'autre).", [
    ("Laquelle de ces situations est de proportionnalité ?", "le prix payé et la masse de pommes achetées", "la taille et l'âge d'un enfant", "la note et le temps de révision", "la pointure et la taille"),
    ("Laquelle n'est PAS une situation de proportionnalité ?", "l'âge d'une personne et sa masse", "le nombre de baguettes et le prix payé", "la distance et la durée à vitesse constante", "le périmètre d'un carré et son côté"),
    ("Le périmètre d'un carré est-il proportionnel à son côté ?", "Oui, il vaut 4 fois le côté", "Non", "Seulement pour les grands carrés", "On ne peut pas savoir"),
    ("L'aire d'un carré est-elle proportionnelle à son côté ?", "Non", "Oui, coefficient 4", "Oui, coefficient 2", "Oui, coefficient 1"),
    ("Un abonnement coûte 10 € plus 2 € par séance. Le prix est-il proportionnel au nombre de séances ?", "Non, à cause des 10 € fixes", "Oui, coefficient 2", "Oui, coefficient 12", "Oui, coefficient 10"),
    ("Si 3 cahiers coûtent 6 € et que c'est proportionnel, 6 cahiers coûtent :", "$12$ €", "$9$ €", "$6$ €", "$18$ €"),
    ("Une recette pour 4 personnes demande 200 g de farine. Pour 6 personnes, il faut :", "$300$ g", "$400$ g", "$250$ g", "$600$ g"),
    ("Un candidat obtient 450 voix sur 1 500 votants. Son pourcentage de voix est :", "$30\\,\\%$", "$45\\,\\%$", "$15\\,\\%$", "$3\\,\\%$"),
])
fixed("pfo", "Sur un graphique, une situation de proportionnalité est représentée par des points alignés avec l'origine du repère.", [
    ("Une situation de proportionnalité est représentée par :", "des points alignés avec l'origine", "des points alignés ne passant pas par l'origine", "une courbe en U", "des points au hasard"),
    ("Des points alignés qui ne passent pas par l'origine représentent :", "une situation qui n'est pas de proportionnalité", "une situation de proportionnalité", "une erreur de tracé", "une probabilité"),
    ("Le point (0 ; 0) appartient toujours au graphique d'une situation de proportionnalité :", "oui", "non", "seulement si le coefficient vaut 1", "seulement pour les prix"),
    ("Le point (2 ; 6) est sur le graphique d'une situation de proportionnalité. Le coefficient est :", "$3$", "$4$", "$2$", "$12$"),
    ("Avec un coefficient 3, quel point est sur la droite ?", "$(5\\,;\\,15)$", "$(5\\,;\\,8)$", "$(3\\,;\\,6)$", "$(15\\,;\\,5)$"),
    ("Un nuage de points qui ressemble à une courbe passant par l'origine mais qui n'est pas droite traduit :", "une situation qui n'est pas de proportionnalité", "une proportionnalité", "un coefficient 1", "un pourcentage"),
    ("Pour représenter un tableau de proportionnalité, on place les points dans :", "un repère orthogonal", "un diagramme circulaire", "un patron", "une frise"),
    ("Si les points (1 ; 4), (2 ; 8) et (3 ; 12) sont placés, ils sont :", "alignés avec l'origine", "alignés sans l'origine", "sur un cercle", "au hasard"),
])
def m_echelle(r):
    e = r.choice([100, 200, 500, 1000, 2500, 5000, 10000, 25000]); c = r.randrange(2, 15)
    real = c * e  # en cm
    def dist(cm):
        if cm >= 100000: return f"{f(Fr(cm, 100000))}\\text{{ km}}"
        return f"{f(Fr(cm, 100))}\\text{{ m}}"
    return (f"Sur un plan à l'échelle $\\dfrac{{1}}{{{e}}}$, une distance mesure {c} cm. La distance réelle est :", M(dist(real)), [M(dist(real * 10)), M(dist(real // 10)), M(dist(real * 100))])
gen("pfo", "Échelle 1/1 000 : 1 cm sur le plan représente 1 000 cm en réalité, soit 10 m.", m_echelle, 580)
def m_ratio(r):
    a, b = r.randrange(1, 5), r.randrange(1, 6)
    if a == b: b += 1
    k = r.randrange(2, 20); tot = (a + b) * k
    return (f"On partage {tot} € entre Léa et Tom dans le ratio {a} : {b}. Léa reçoit :", M(f"{a * k}\\text{{ €}}"), [M(f"{b * k}\\text{{ €}}"), M(f"{tot // 2}\\text{{ €}}") if tot % 2 == 0 and tot // 2 != a * k else M(f"{a * k + 1}\\text{{ €}}"), M(f"{tot // a if tot % a == 0 and tot // a != a * k else tot - a}\\text{{ €}}")])
gen("pfo", "Partage dans le ratio a : b : on fait a + b parts égales, puis une personne en prend a, l'autre b.", m_ratio, 581)
def m_pcvoix(r):
    t = r.choice([200, 400, 500, 800, 1000, 1200, 2000, 2500]); p = r.choice([5, 10, 15, 20, 25, 30, 40, 60, 75])
    return (f"Sur {t} élèves, {p} % mangent à la cantine. Combien sont-ils ?", F(t * p // 100), [F(t * p // 10), F(t - p), F(t * p // 1000) if t * p // 1000 else F(p)])
gen("pfo", "Calculer p % d'une quantité : quantité × p ÷ 100.", m_pcvoix, 582)
fixed("pfo", "Une grandeur dépend d'une autre quand sa valeur change avec elle : « le prix en fonction de la masse », « la distance en fonction du temps ».", [
    ("Dans « le prix à payer en fonction du nombre de places », la grandeur qui dépend de l'autre est :", "le prix à payer", "le nombre de places", "aucune des deux", "les deux en même temps"),
    ("Dans « la distance parcourue en fonction du temps », on choisit librement :", "le temps", "la distance", "la vitesse", "aucune grandeur"),
    ("Sur un graphique « hauteur en fonction de l'âge », l'âge se lit sur :", "l'axe horizontal", "l'axe vertical", "les deux axes", "aucun axe"),
    ("Sur un graphique « température en fonction de l'heure », la température se lit sur :", "l'axe vertical", "l'axe horizontal", "la légende uniquement", "le titre"),
    ("Le point (14 ; 25) sur le graphique « température en fonction de l'heure » signifie :", "à 14 h, il fait 25 °C", "à 25 h, il fait 14 °C", "il fait 14 °C pendant 25 h", "la température monte de 14 à 25"),
    ("Le périmètre d'un carré en fonction de son côté $c$ s'écrit :", "$4c$", "$c^2$", "$c + 4$", "$2c$"),
    ("Le prix de $n$ croissants à 1,20 € pièce s'écrit :", "$1{,}2n$", "$n + 1{,}2$", "$\\dfrac{n}{1{,}2}$", "$12n$"),
    ("Un taxi coûte 4 € de prise en charge plus 2 € par km. Le prix pour $d$ km est :", "$4 + 2d$", "$6d$", "$2 + 4d$", "$4d$"),
])
def m_tabval(r):
    a, b = r.randrange(2, 7), r.randrange(0, 10); x = r.randrange(0, 10)
    return (f"On utilise la formule $y = {a}x + {b}$ pour compléter un tableau de valeurs. Pour $x = {x}$, on trouve :", M(f"y = {a * x + b}"), [M(f"y = {a + x + b}"), M(f"y = {a * (x + b)}"), M(f"y = {a * x}") if b else M(f"y = {a * x + 1}")])
gen("pfo", "Pour remplir un tableau de valeurs à partir d'une formule, remplace x par chaque valeur de la première ligne.", m_tabval, 583)
def m_lirtab(r):
    xs = [1, 2, 3, 4, 5]; a, b = r.randrange(2, 9), r.randrange(0, 15); ys = [a * x + b for x in xs]; i = r.randrange(5)
    k = r.randrange(2)
    tab = "; ".join(f"{x} → {y}" for x, y in zip(xs, ys))
    if k == 0: return (f"Tableau de valeurs (heures → litres d'eau dans une cuve) : {tab}. Combien de litres après {xs[i]} h ?", F(ys[i]), [F(ys[i] + a), F(ys[i] - a), F(xs[i] * a)])
    return (f"Tableau de valeurs (heures → litres) : {tab}. Au bout de combien d'heures y a-t-il {ys[i]} L ?", M(f"{xs[i]}\\text{{ h}}"), [M(f"{xs[i] + 1}\\text{{ h}}"), M(f"{ys[i]}\\text{{ h}}"), M(f"{xs[i] - 1 if xs[i] > 1 else 6}\\text{{ h}}")])
gen("pfo", "Dans un tableau de valeurs, chaque valeur de la première ligne est associée à la valeur placée juste en dessous (ou à côté).", m_lirtab, 584)

# ============================================================ LA PENSÉE INFORMATIQUE
fixed("inf", "Un programme exécute ses instructions dans l'ordre, l'une après l'autre ; changer l'ordre peut changer le résultat.", [
    ("Programme : « mettre x à 3 », « ajouter 2 à x », « multiplier x par 4 ». À la fin, x vaut :", "$20$", "$14$", "$11$", "$24$"),
    ("Programme : « mettre x à 3 », « multiplier x par 4 », « ajouter 2 à x ». À la fin, x vaut :", "$14$", "$20$", "$9$", "$12$"),
    ("Programme : « mettre a à 5 », « mettre a à a - 7 ». À la fin, a vaut :", "$-2$", "$2$", "$12$", "$-7$"),
    ("Pour faire un thé, quel ordre d'instructions est correct ?", "chauffer l'eau, mettre le sachet, attendre, retirer le sachet", "retirer le sachet, chauffer l'eau, attendre", "attendre, chauffer l'eau, retirer le sachet", "mettre le sachet, retirer le sachet, chauffer l'eau"),
    ("Programme : « mettre n à 10 », « mettre n à n ÷ 2 », « ajouter 1 à n ». À la fin, n vaut :", "$6$", "$5{,}5$", "$5$", "$11$"),
    ("Dans un programme par blocs, les instructions s'exécutent :", "de haut en bas, dans l'ordre", "toutes en même temps", "de bas en haut", "au hasard"),
    ("Programme : « mettre x à 2 », « mettre y à x + 3 », « mettre x à 10 ». À la fin, y vaut :", "$5$", "$13$", "$10$", "$2$"),
    ("Programme : « mettre x à 7 », « mettre x à x × x ». À la fin, x vaut :", "$49$", "$14$", "$7$", "$77$"),
])
fixed("inf", "L'entrée est la donnée fournie au programme (souvent demandée à l'utilisateur) ; la sortie est le résultat qu'il affiche ou renvoie.", [
    ("Dans « demander un nombre, le multiplier par 3, dire le résultat », l'entrée est :", "le nombre demandé", "le résultat dit", "le nombre 3", "la multiplication"),
    ("Dans « demander un nombre, le multiplier par 3, dire le résultat », la sortie est :", "le résultat dit", "le nombre demandé", "le nombre 3", "le bloc « demander »"),
    ("Le bloc « demander … et attendre » sert à :", "lire une entrée", "afficher une sortie", "répéter des instructions", "arrêter le programme"),
    ("Le bloc « dire … » sert à :", "afficher une sortie", "lire une entrée", "créer une variable", "faire une boucle"),
    ("Si on entre 5 dans « demander un nombre, ajouter 4, dire le résultat », la sortie est :", "$9$", "$5$", "$4$", "$20$"),
    ("Si la sortie de « demander un nombre, le doubler, dire le résultat » est 18, l'entrée était :", "$9$", "$36$", "$18$", "$16$"),
    ("Un programme qui calcule l'aire d'un rectangle a pour entrées :", "la longueur et la largeur", "l'aire", "le périmètre", "aucune"),
    ("Un programme qui convertit des heures en minutes a pour sortie :", "le nombre de minutes", "le nombre d'heures", "le nombre 60", "aucune"),
])
def m_blocexpr(r):
    a, b = r.randrange(2, 9), r.randrange(1, 10); k = r.randrange(3)
    if k == 0: return (f"Quelle formule calcule le bloc « ( ( x ) × ({a}) ) + ({b}) » ?", M(f"{a}x + {b}"), [M(f"{a}(x + {b})"), M(f"x + {a} \\times {b}"), M(f"{a} + {b}x")])
    if k == 1: return (f"Quelle formule calcule le bloc « ( x ) × ( ( x ) + ({a}) ) » ?", M(f"x(x + {a})"), [M(f"x \\times x + {a}"), M(f"{a}x + x"), M(f"x + {a}x")])
    return (f"Quel bloc calcule ${a}(x - {b})$ ?", f"« ({a}) × ( ( x ) - ({b}) ) »", [f"« ( ({a}) × ( x ) ) - ({b}) »", f"« ({a}) - ( ( x ) × ({b}) ) »", f"« ( ( x ) - ({a}) ) × ({b}) »"])
gen("inf", "En programmation par blocs, un bloc emboîté dans un autre est calculé en premier, comme une parenthèse.", m_blocexpr, 590)
def m_prevoir(r):
    x = r.randrange(2, 10); a, b = r.randrange(2, 6), r.randrange(1, 9)
    return (f"Programme : « mettre x à {x} », « dire ( ( x ) × ({a}) ) - ({b}) ». Le lutin dit :", F(a * x - b), [F(a * (x - b)), F(x * a), F(x - b + a)])
gen("inf", "Pour prévoir ce que dit un programme, remplace la variable par sa valeur et calcule l'expression comme en mathématiques.", m_prevoir, 591)
fixed("inf", "Pour modifier un programme, on change un paramètre (une valeur dans un bloc) : par exemple la longueur avancée ou l'angle tourné.", [
    ("Un programme trace un carré avec « avancer de 50 ». Pour un carré deux fois plus grand, on écrit :", "avancer de 100", "avancer de 25", "tourner de 180", "répéter 8 fois"),
    ("Un programme qui trace un carré tourne de :", "$90°$ à chaque coin", "$60°$", "$120°$", "$45°$"),
    ("Pour tracer un triangle équilatéral, le lutin doit tourner à chaque coin de :", "$120°$", "$60°$", "$90°$", "$180°$"),
    ("Pour tracer un hexagone régulier, le lutin tourne à chaque coin de :", "$60°$", "$120°$", "$90°$", "$45°$"),
    ("Le programme « dire x × 2 » donne le double. Pour obtenir le triple, on change :", "2 en 3", "x en 3", "dire en demander", "rien"),
    ("Pour qu'un programme de prix affiche 15 € au lieu de 12 € par article, on modifie :", "le paramètre 12 en 15", "l'entrée", "la sortie", "l'ordre des blocs"),
    ("Un programme avance de 10 pas à chaque tour, 5 fois. Pour avancer de 100 pas en tout, on peut :", "répéter 10 fois", "répéter 2 fois", "avancer de 5", "tourner de 100"),
    ("Pour tracer un pentagone régulier, le lutin tourne à chaque coin de :", "$72°$", "$60°$", "$108°$", "$90°$"),
])
def m_boucle(r):
    n = r.randrange(2, 12); d = r.choice([10, 20, 25, 30, 50]); k = r.randrange(2)
    if k == 0: return (f"« Répéter {n} fois : avancer de {d} pas ». Au total, le lutin avance de :", M(f"{n * d}\\text{{ pas}}"), [M(f"{n + d}\\text{{ pas}}"), M(f"{d}\\text{{ pas}}"), M(f"{(n + 1) * d}\\text{{ pas}}")])
    s = r.randrange(0, 10); return (f"« Mettre s à {s} », puis « répéter {n} fois : ajouter {d} à s ». À la fin, s vaut :", F(s + n * d), [F(n * d), F(s + d), F(s * n * d) if s else F(n * d + d)])
gen("inf", "Une boucle « répéter n fois » exécute n fois les instructions qu'elle contient.", m_boucle, 592)
def m_cond(r):
    x = r.randrange(0, 30); s = r.randrange(5, 25); a, b = r.choice([("gagné", "perdu"), ("pair", "impair")])
    if a == "pair":
        return (f"« Si (x modulo 2) = 0 alors dire pair, sinon dire impair ». Pour x = {x}, le lutin dit :", "pair" if x % 2 == 0 else "impair", ["impair" if x % 2 == 0 else "pair", str(x), "rien"])
    return (f"« Si x > {s} alors dire gagné, sinon dire perdu ». Pour x = {x}, le lutin dit :", "gagné" if x > s else "perdu", ["perdu" if x > s else "gagné", "rien", str(x)])
gen("inf", "Une instruction conditionnelle « si… alors… sinon… » teste une condition : si elle est vraie, on fait le premier bloc, sinon le second.", m_cond, 593)
