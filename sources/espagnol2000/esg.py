# Générateur de questions d'espagnol : conjugaison, vocabulaire, nombres, heures, accents (s'appuie sur hgg.py : _place_fixed, QKEY, fiche, mcq, flush)
import json as _json, unicodedata as _ud
CONJ = _json.load(open("/home/claude/es2k/conj.json"))
PRON = ["yo", "tú", "él", "nosotros", "vosotros", "ellos"]
PRON_V = [["yo"], ["tú"], ["él", "ella", "usted", "mi hermano", "Lucía", "el profesor", "mi abuela"], ["nosotros", "nosotras", "mi familia y yo", "Pablo y yo"], ["vosotros", "vosotras"], ["ellos", "ellas", "ustedes", "mis amigos", "los alumnos", "mis padres"]]
PERS = ["1re pers. du singulier (yo)", "2e pers. du singulier (tú)", "3e pers. du singulier (él / ella / usted)", "1re pers. du pluriel (nosotros)", "2e pers. du pluriel (vosotros)", "3e pers. du pluriel (ellos / ustedes)"]
TENSES = {
 "pres": ("indicativo/presente", "présent de l'indicatif", ["Todos los días", "Normalmente", "Ahora", "Cada semana", "Siempre", "Hoy", "Los lunes", "A menudo"]),
 "indef": ("indicativo/pretérito-perfecto-simple", "passé simple (pretérito indefinido)", ["Ayer", "El año pasado", "En 2010", "La semana pasada", "Anoche", "Hace dos días", "El verano pasado", "Aquel día"]),
 "imp": ("indicativo/pretérito-imperfecto", "imparfait (pretérito imperfecto)", ["De niño", "Antes", "Cuando era pequeño", "En aquella época", "Antiguamente", "Todos los veranos de mi infancia", "Por aquel entonces"]),
 "pc": ("indicativo/pretérito-perfecto-compuesto", "passé composé (pretérito perfecto)", ["Esta mañana", "Hoy", "Este año", "Esta semana", "Este verano", "Hace un rato"]),
 "fut": ("indicativo/futuro", "futur de l'indicatif", ["Mañana", "El año que viene", "Dentro de diez años", "En el futuro", "La semana próxima", "Pasado mañana"]),
 "cond": ("condicional/presente", "conditionnel présent", ["Con más dinero", "En tu lugar", "Con más tiempo", "En ese caso", "Sin ese problema"]),
 "sprés": ("subjuntivo/presente", "subjonctif présent", ["Es importante que", "Ojalá", "Es posible que", "Es necesario que", "No creo que", "Dudo que", "Es mejor que"]),
 "simp": ("subjuntivo/pretérito-imperfecto-1", "subjonctif imparfait (forme en -ra)", ["Si", "Ojalá", "Era necesario que", "Fue importante que", "No creía que", "Era imposible que"]),
 "pqp": ("indicativo/pretérito-pluscuamperfecto", "plus-que-parfait", ["Cuando llegó la policía", "Aquel día", "Antes de las ocho", "Cuando sonó el teléfono"]),
 "condp": ("condicional/perfecto", "conditionnel passé", ["En tu lugar", "Con más tiempo", "Sin tu ayuda", "En ese caso"]),
 "simp2": ("subjuntivo/pretérito-imperfecto-2", "subjonctif imparfait (forme en -se)", ["Si", "Ojalá", "Era necesario que", "No creía que", "Era imposible que"]),
 "fprox": (None, "futur proche (ir a + infinitif)", ["Mañana", "Esta tarde", "Ahora mismo", "El sábado", "Dentro de poco"]),
}
def forms(v, t):
    if t == "fprox":
        return [x + " a " + v for x in CONJ["ir"]["indicativo/presente"]]
    return CONJ[v][TENSES[t][0]]
def conj(theme, hint, t, verbs, k=4, sent=True, tag=""):
    """une question par (verbe, personne) ; un fait = (verbe, temps) : ses k formes vont dans des séries différentes"""
    rng = _rng(theme + t + tag + "".join(verbs))
    lab = TENSES[t][1]; marks = TENSES[t][2]
    groups = []
    for v in verbs:
        F = forms(v, t)
        ps = rng.sample(range(6), k)
        grp = []
        for j, p in enumerate(ps):
            a = F[p]
            pool = list(dict.fromkeys(x for x in F if x != a))
            if len(pool) < 3:
                for t2 in ("pres", "indef", "imp", "fut"):
                    pool += [x for x in forms(v, t2) if x != a and x not in pool]
            w = rng.sample(pool[:5], 3)
            if sent and (j % 2 == 1):
                m = marks[(len(v) + p + j) % len(marks)]
                pr = PRON_V[p][(len(v) * 7 + j) % len(PRON_V[p])]
                if t in ("simp", "simp2") and m == "Si":
                    st = f"*Si {pr} ___ ({v}) ...* (subjonctif imparfait)"
                elif t in ("sprés", "simp", "simp2"):
                    st = f"*{m} {pr} ___ ({v}).* — {lab}"
                elif t == "pqp":
                    st = f"*{m}, {pr} ya ___ ({v}).* — {lab}"
                else:
                    st = f"*{m}, {pr} ___ ({v}).* — {lab}"
            else:
                st = f"Conjugue *{v}* au {lab}, {PERS[p]} :"
            QKEY[st] = tag + v + t
            grp.append(Q(st, "*" + a + "*", *["*" + x + "*" for x in w]))
        groups.append(grp)
    _place_fixed(theme, hint, groups)
_FR_ASK = ["Que signifie *{e}* ?", "Le mot *{e}* se traduit par :", "*{e}*, en français, c'est :", "Quelle est la traduction de *{e}* ?"]
_ES_ASK = ["Comment dit-on « {f} » en espagnol ?", "Quel mot espagnol signifie « {f} » ?", "« {f} » se dit en espagnol :", "Traduis « {f} » en espagnol :"]
VOCAB_SEEN = set()
def vocab(theme, hint, txt, skip=""):
    rows = []
    for l in txt.strip().split("\n"):
        if not l.strip(): continue
        e, f = [x.strip() for x in l.split(" = ")]
        if ("*" + e + "*") in skip or e in VOCAB_SEEN: continue
        VOCAB_SEEN.add(e); rows.append((e, f))
    import sys as _s; print('vocab', theme, len(rows), file=_s.stderr)
    rng = _rng(theme + hint)
    groups = []
    for i, (e, f) in enumerate(rows):
        fp = [x for _, x in rows if x != f]; ep = [x for x, y in rows if x != e and y != f]
        g = []
        s1 = _FR_ASK[i % 4].format(e=e); QKEY[s1] = e
        g.append(Q(s1, f, *rng.sample(list(dict.fromkeys(fp)), 3)))
        if sum(1 for _, y in rows if y == f) == 1:
            s2 = _ES_ASK[(i + 1) % 4].format(f=f); QKEY[s2] = e
            g.append(Q(s2, "*" + e + "*", *["*" + x + "*" for x in rng.sample(ep, 3)]))
        groups.append(g)
        ACC.append((e, f))
    _place_fixed(theme, hint, groups)
ACC = []
_V = "aeiouáéíóú"; _PL = {"a": "á", "e": "é", "i": "í", "o": "ó", "u": "ú"}; _UN = {v: k for k, v in _PL.items()}
def _variants(w):
    base = "".join(_UN.get(c, c) for c in w)
    idx = [i for i, c in enumerate(base) if c in "aeiou"]
    out = [base] if base != w else []
    for i in idx:
        x = base[:i] + _PL[base[i]] + base[i + 1:]
        if x != w: out.append(x)
    return list(dict.fromkeys(out))
def accents(theme, hint, n, tag=""):
    rng = _rng(theme + hint + tag)
    cand = []
    for e, f in ACC:
        w = e.split(" ", 1)[1] if e.split(" ")[0] in ("el", "la", "los", "las") and " " in e else e
        if " " not in w and len([c for c in w if c in _V]) >= 2 and len(w) >= 5 and w not in [x for x, _ in cand]: cand.append((w, f))
    rng.shuffle(cand)
    groups = []
    for e, f in cand[:n]:
        var = _variants(e)
        if len(var) < 3: continue
        st = f"Quelle est l'orthographe correcte du mot espagnol qui signifie « {f} » ?"
        QKEY[st] = e
        groups.append([Q(st, "*" + e + "*", *["*" + x + "*" for x in rng.sample(var, 3)])])
    _place_fixed(theme, hint, groups)
_U = "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce trece catorce quince dieciséis diecisiete dieciocho diecinueve veinte veintiuno veintidós veintitrés veinticuatro veinticinco veintiséis veintisiete veintiocho veintinueve".split()
_D = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}
_C = {1: "ciento", 2: "doscientos", 3: "trescientos", 4: "cuatrocientos", 5: "quinientos", 6: "seiscientos", 7: "setecientos", 8: "ochocientos", 9: "novecientos"}
def nw(n):
    if n < 30: return _U[n]
    if n < 100: return _D[n // 10] + ("" if n % 10 == 0 else " y " + _U[n % 10])
    if n == 100: return "cien"
    if n < 1000: return _C[n // 100] + ("" if n % 100 == 0 else " " + nw(n % 100))
    if n < 1000000:
        m, r = divmod(n, 1000)
        h = "mil" if m == 1 else nw(m).replace("veintiuno", "veintiún").replace("uno", "un") if m % 10 == 1 and m % 100 != 11 else ("mil" if m == 1 else nw(m))
        h = h if m == 1 else h + " mil"
        return h + ("" if r == 0 else " " + nw(r))
def numbers(theme, hint, nums, tag=""):
    rng = _rng(theme + hint + tag)
    groups = []
    for i, n in enumerate(nums):
        a = nw(n)
        near = [m for m in {n + 10, n - 10, n + 1, n - 1, n + 100, n - 100, int(str(n)[::-1]) if str(n)[::-1][0] != "0" else n + 2} if m > 0 and m != n and nw(m) != a]
        w = rng.sample(sorted(near), 3)
        if i % 2 == 0:
            st = f"Comment s'écrit le nombre {n:,} en lettres ?".replace(",", " ")
            QKEY[st] = str(n); groups.append([Q(st, "*" + a + "*", *["*" + nw(m) + "*" for m in w])])
        else:
            st = f"*{a}* correspond au nombre :"
            QKEY[st] = str(n); groups.append([Q(st, f"{n:,}".replace(",", " "), *[f"{m:,}".replace(",", " ") for m in w])])
    _place_fixed(theme, hint, groups)
_H = ["una", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce"]
def hora(h, m):
    art = "Es la" if h == 1 else "Son las"
    if m == 0: return f"{art} {_H[h-1]} en punto"
    if m <= 30:
        x = {15: "y cuarto", 30: "y media"}.get(m, "y " + nw(m))
        return f"{art} {_H[h-1]} {x}"
    h2 = h % 12 + 1; art = "Es la" if h2 == 1 else "Son las"
    x = "menos cuarto" if m == 45 else "menos " + nw(60 - m)
    return f"{art} {_H[h2-1]} {x}"
def horas(theme, hint, pairs, tag=""):
    rng = _rng(theme + hint + tag); groups = []
    for h, m in pairs:
        a = hora(h, m)
        alt = list(dict.fromkeys(x for x in [hora(h % 12 + 1, m), hora((h - 2) % 12 + 1, m), hora(h, (60 - m) % 60 if m else 30), hora(h, (m + 15) % 60), hora((h + 1) % 12 + 1, (m + 30) % 60)] if x != a))
        st = f"Il est {h} h {m:02d}. Comment le dit-on en espagnol ?"
        QKEY[st] = f"{h}:{m}"
        groups.append([Q(st, "*" + a + "*", *["*" + x + "*" for x in rng.sample(alt, 3)])])
    _place_fixed(theme, hint, groups)
SER = {}
def _place_fixed(theme, hint, groups):
    """comme hgg._place_fixed, mais évite les séries où la même clé (mot, verbe) est déjà placée"""
    rng = _rng(theme + hint + "p")
    rng.shuffle(groups)
    B = [[], [], [], []]
    for g in groups:
        used = SER.setdefault(QKEY.get(g[0][0], g[0][0]), set()) if g else set()
        order = sorted(range(4), key=lambda s: (s in used, len(B[s]), rng.random()))
        for q, s in zip(g, order): B[s].append(q); used.add(s)
    _emit(theme, hint, B)
    P = SPOOL.setdefault(theme, [[], [], [], []])
    for s in range(4): P[s].extend(B[s])
    HINTS.setdefault(theme, hint)
_GER = {"decir": "diciendo", "dormir": "durmiendo", "morir": "muriendo", "leer": "leyendo", "oír": "oyendo", "pedir": "pidiendo", "sentir": "sintiendo",
        "seguir": "siguiendo", "venir": "viniendo", "ir": "yendo", "caer": "cayendo", "traer": "trayendo", "construir": "construyendo", "destruir": "destruyendo",
        "huir": "huyendo", "mentir": "mintiendo", "preferir": "prefiriendo", "repetir": "repitiendo", "servir": "sirviendo", "vestir": "vistiendo",
        "poder": "pudiendo", "creer": "creyendo", "reír": "riendo", "corregir": "corrigiendo", "elegir": "eligiendo"}
def ger(v):
    if v in _GER: return _GER[v]
    return v[:-2] + ("ando" if v.endswith("ar") else "iendo")
def gerund(theme, hint, verbs, tag=""):
    rng = _rng(theme + hint + tag); groups = []
    E = CONJ["estar"]["indicativo/presente"]
    for i, v in enumerate(verbs):
        p = (i * 5 + len(v)) % 6; g = ger(v)
        a = E[p] + " " + g
        bad = [E[p] + " " + (v[:-2] + ("iendo" if v.endswith("ar") else "ando")), E[(p + 1) % 6] + " " + g, E[p] + " " + v,
               ("soy" if p == 0 else CONJ["ser"]["indicativo/presente"][p]) + " " + g]
        if v in _GER: bad[0] = E[p] + " " + v[:-2] + ("ando" if v.endswith("ar") else "iendo")
        pr = PRON_V[p][(len(v) + i) % len(PRON_V[p])]
        st = f"*En este momento, {pr} ___ ({v}).* (estar + gérondif)"
        QKEY[st] = "ger" + v
        bad = [b for b in dict.fromkeys(bad) if b != a]
        groups.append([Q(st, "*" + a + "*", *["*" + b + "*" for b in bad[:3]])])
    _place_fixed(theme, hint, groups)
_IMPT = {"decir": "di", "hacer": "haz", "ir": "ve", "poner": "pon", "salir": "sal", "ser": "sé", "tener": "ten", "venir": "ven"}
def imper(v):
    """impératif affirmatif : tú, usted, nosotros, vosotros, ustedes"""
    P = CONJ[v]["indicativo/presente"]; S = CONJ[v]["subjuntivo/presente"]
    tu = _IMPT.get(v, P[2]); vos = ("id" if v == "ir" else v[:-1] + "d")
    return [tu, S[2], "vamos" if v == "ir" else S[3], vos, S[5]]
_IMPP = ["tú", "usted", "nosotros", "vosotros", "ustedes"]
def imperative(theme, hint, verbs, neg=False, tag=""):
    rng = _rng(theme + hint + tag); groups = []
    for v in verbs:
        F = imper(v); S = CONJ[v]["subjuntivo/presente"]
        if neg: F = ["no " + S[1], "no " + S[2], "no " + S[3], "no " + S[4], "no " + S[5]]
        ps = rng.sample(range(5), 4); grp = []
        for p in ps:
            a = F[p]; pool = [x for x in dict.fromkeys(F) if x != a]
            if neg: pool.append("no " + imper(v)[0])
            w = rng.sample(pool, 3)
            st = f"Impératif {'négatif' if neg else 'affirmatif'} de *{v}*, {_IMPP[p]} :"
            QKEY[st] = tag + "imp" + v + str(neg)
            grp.append(Q(st, "*" + a + "*", *["*" + x + "*" for x in w]))
        groups.append(grp)
    _place_fixed(theme, hint, groups)
