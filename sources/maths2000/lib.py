# Bibliothèque commune des générateurs de questions de maths (compléments « 2000 questions »)
import random, math, re as _re
from fractions import Fraction as Fr
def _deg(x):
    return _re.sub(r"\$[^$]*\$", lambda m: m.group(0).replace("°", "^{\\circ}"), x)
def _one(x):
    return _re.sub(r"(?<![\d.,}])1([a-z])(?![a-z])", r"\1", x) if "$" in x else x
def Q(ph, a, b, c, d):
    return tuple(_one(_deg(x)) for x in (ph, a, b, c, d))
def f(x, nd=6):
    if isinstance(x, Fr): x = float(x)
    if abs(x - round(x)) < 1e-9: s = str(int(round(x)))
    else: s = (f"%.{nd}f" % x).rstrip("0").rstrip(".")
    neg = s.startswith("-"); s = s.lstrip("-")
    ip, _, dp = s.partition(".")
    if len(ip) >= 4:
        g = []
        while len(ip) > 3: g.insert(0, ip[-3:]); ip = ip[:-3]
        ip = "\\,".join([ip] + g)
    s = ip + ("{,}" + dp if dp else "")
    return ("-" if neg else "") + s
M = lambda s: f"${s}$"
F = lambda x, u="": M(f(x) + (r"\text{ " + u + "}" if u else ""))
def fr(a, b, sign=""):
    return M(sign + r"\dfrac{%s}{%s}" % (a, b))
def FR(q):
    q = Fr(q)
    if q.denominator == 1: return M(str(q.numerator))
    s = "-" if q < 0 else ""
    return M(s + r"\dfrac{%d}{%d}" % (abs(q.numerator), q.denominator))
NOMS = ["Léa", "Noa", "Maïa", "Teva", "Sione", "Hinano", "Kylian", "Jade", "Lucas", "Malia", "Wakaya", "Tom", "Inès", "Enzo", "Kenji", "Sarah", "Matéo", "Lina", "Yanis", "Manon", "Ethan", "Chloé", "Taïna", "Paul"]
LIEUX = ["Nouméa", "Lifou", "Maré", "Ouvéa", "Koné", "Bourail", "l'île des Pins", "La Foa", "Poindimié", "Thio", "Hienghène", "Païta", "Dumbéa", "Koumac"]
SEEN = set()
NLOTS = {}
def gen(theme, hint, make, seed, n=8, tries=3000):
    rng = random.Random(seed); out = []
    for _ in range(tries):
        if len(out) == n: break
        try:
            st, ans, cands = make(rng)
        except (ZeroDivisionError, ValueError):
            continue
        if st in SEEN: continue
        nz = lambda x: _one(_deg(x))
        ans = nz(ans); cands = [nz(c) for c in cands]
        opts = [ans]
        for c in cands:
            if c not in opts: opts.append(c)
            if len(opts) == 4: break
        if len(opts) < 4: continue
        SEEN.add(st); out.append(Q(st, *opts))
    assert len(out) == n, (hint[:60], len(out))
    lot(theme, hint, out)
    NLOTS[theme] = NLOTS.get(theme, 0) + 1
def many(theme, hint, make, k, seed):
    for i in range(k): gen(theme, hint, make, seed * 100 + i)
def pick(r, *L): return r.choice(L)
def near(r, x, k=3, spread=None, ints=True):
    """distracteurs numériques proches de x"""
    out = set(); sp = spread or max(1, abs(x) // 5 if ints else abs(x) / 5)
    while len(out) < k:
        d = r.choice([-1, 1]) * r.randint(1, 3) * sp
        y = x + d
        if y != x: out.add(y)
    return list(out)
