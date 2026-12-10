# Générateur de questions d'histoire-géographie à partir de fiches (une ligne = un fait, plusieurs attributs)
import random as _r, re as _re
def Q(ph, a, b, c, d): return (ph, a, b, c, d)
QKEY = {}        # énoncé -> clé de contexte (le fait)
GENLOTS = []
POOL = {}        # questions restantes par thème (moins de 8 dans une fiche)
HINTS = {}
def _rng(s): return _r.Random(sum(ord(c) * (i + 3) for i, c in enumerate(s)))
_MOIS = "janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre"
def _fx(s):
    s = _re.sub(r"(?<![\wéèàù])à les ", "aux ", s); s = _re.sub(r"(?<![\wéèàù])à le ", "au ", s)
    s = _re.sub(r"(?<![\wéèàù])de les ", "des ", s); s = _re.sub(r"(?<![\wéèàù])de le ", "du ", s)
    s = _re.sub(r"(?<![\wéèàù])De le ", "Du ", s); s = _re.sub(r"(?<![\wéèàù])De les ", "Des ", s)
    s = _re.sub(r"\ben (\d{1,2}(?:er)?(?:-\d{1,2})? (?:" + _MOIS + r"))", r"le \1", s)
    s = _re.sub(r"\ben (vers|avant|après|fin|début|milieu) ", lambda m: {"vers": "vers ", "avant": "avant ", "après": "après "}.get(m.group(1), "en " + m.group(1) + " "), s)
    s = _re.sub(r"\ben \(le\) (?=\d{1,2}(?:er)?(?:-\d{1,2})? [a-zéû])", "le ", s); s = s.replace("en (le) ", "en ")
    s = _re.sub(r"\ble \(en\) (?=\d{1,2}(?:er)?(?:-\d{1,2})? [a-zéû])", "le ", s); s = s.replace("le (en) ", "en ")
    s = _re.sub(r"\ben ([IVX]+e(?:-[IVX]+e)? siècles)", r"aux \1", s); s = _re.sub(r"\ben ([IVX]+e(?:-[IVX]+e)? siècle)", r"au \1", s)
    s = _re.sub(r"\ben printemps", "au printemps", s)
    return s
def fiche(theme, hint, cols, rows, rev=None, maxf=4):
    """cols : liste de gabarits de questions « {n} » -> attribut i ; rev : gabarit « {v} » qui demande le nom à partir de l'attribut 0.
    rows : texte, une ligne « nom | attr0 | attr1 | … » ; « - » = attribut absent."""
    R = []
    for line in rows.strip().split("\n"):
        if line.strip():
            p = [x.strip() for x in line.split("|")]
            R.append(p)
    rng = _rng(theme + hint)
    qs = []
    for p in R:
        nom, at = p[0], p[1:]
        forms = []
        for i, tpl in enumerate(cols):
            if i < len(at) and at[i] != "-":
                pool = list(dict.fromkeys(q[i + 1] for q in R if i + 1 < len(q) and q[i + 1] not in ("-", at[i])))
                if len(pool) >= 3: forms.append((_fx(tpl.format(n=nom)), at[i], rng.sample(pool, 3)))
        if rev and at and at[0] != "-" and sum(1 for q in R if len(q) > 1 and q[1] == at[0]) == 1:
            pool = list(dict.fromkeys(q[0] for q in R if q[0] != nom and (len(q) < 2 or q[1] != at[0])))
            if len(pool) >= 3: forms.append((_fx(rev.format(v=at[0])), nom, rng.sample(pool, 3)))
        rng.shuffle(forms)
        grp = []
        for st, a, w in forms[:maxf]:
            QKEY[st] = nom; grp.append(Q(st, a, *w))
        qs.append(grp)
    _place_fixed(theme, hint, qs)
FIXED = []
SPOOL = {}
def _emit(theme, hint, B):
    while all(len(b) >= 2 for b in B):
        items = []
        for b in B: items += [b.pop(0), b.pop(0)]
        lot(theme, hint, items); GENLOTS.append(TYPES[-1][2]); FIXED.append(TYPES[-1][2])
def _place_fixed(theme, hint, groups):
    """chaque fait (groupe de formes) est réparti sur des séries différentes ; puis lots de 2 questions par série"""
    rng = _rng(theme + hint + "p")
    rng.shuffle(groups)
    B = [[], [], [], []]
    for g in groups:
        order = sorted(range(4), key=lambda s: (len(B[s]), rng.random()))
        for q, s in zip(g, order): B[s].append(q)
    _emit(theme, hint, B)
    P = SPOOL.setdefault(theme, [[], [], [], []])
    for s in range(4): P[s].extend(B[s])
    HINTS.setdefault(theme, hint)
def flush(general):
    """regroupe les questions restantes de chaque thème en lots « révisions » (2 par série)"""
    for th, P in SPOOL.items():
        # rééquilibre : déplace des questions des séries trop pleines vers les moins pleines si leur fait n'y est pas
        _emit(th, general.get(th, HINTS[th]), P)
def mcq(theme, hint, txt, key=None):
    rows = [l for l in txt.strip().split("\n") if l.strip()]
    qs = []
    for l in rows:
        q, a = l.rsplit(" = ", 1); parts = [x.strip() for x in a.split("|")]
        QKEY[q.strip()] = key or q.strip(); qs.append([Q(q.strip(), *parts)])
    _place_fixed(theme, hint, qs)
