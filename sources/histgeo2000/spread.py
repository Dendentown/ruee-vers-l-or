if "_norm" not in globals():
    def _norm(e): return e.lower().strip()
if "IRRJOBS" not in globals(): IRRJOBS = []
if "GENLOTS" not in globals(): GENLOTS = []
# Exécuté à la fin de items.py (après anggen/angpools) :
# 1) ramène la banque à TARGET lots (= 8*TARGET questions) en retirant des lots générés dans les thèmes les plus fournis ;
# 2) répartit les 8 questions de chaque lot entre les séries A-D (2 par série) pour qu'un même contexte
#    (mot, verbe, phrase en italique, énoncé) ne revienne pas deux fois dans une même série.
import itertools as _it, math as _m, re as _re
import os as _os
# verbes irréguliers : générés ici, un verbe n'est retenu pour un type de question que s'il apparaît moins de 4 fois ailleurs
_use = {}
def _vk(it):
    return {_norm(seg) for seg in _re.findall(r"\*(.+?)\*", it[0] + " " + it[1])} | {_norm(seg.split(" – ")[0]) for seg in _re.findall(r"\*(.+?)\*", it[0]) if " – " in seg}
for _t in TYPES:
    for _qq in _t[2]:
        for _k in _vk(_qq): _use[_k] = _use.get(_k, 0) + 1
_order_k = {"pret": 0, "pp": 1, "sens": 2, "base": 3}
_jobs = [(th, txt, k) for th, txt, kinds in IRRJOBS for k in kinds]
_jobs.sort(key=lambda j: _order_k[j[2]])
def _allow(b, kind):
    if _use.get(b, 0) >= 4: return False
    _use[b] = _use.get(b, 0) + 1; return True
for th, txt, k in _jobs:
    _irregular_now(th, txt, (k,), _allow)
TARGET = int(_os.environ.get("RUEE_TARGET", 125))
_ids = {id(x) for x in GENLOTS}
print("lots avant ajustement :", len(TYPES), {th: sum(1 for t in TYPES if t[0] == th) for th in THEMES})
while len(TYPES) > TARGET:
    cnt = {}
    for t in TYPES: cnt[t[0]] = cnt.get(t[0], 0) + 1
    for th in sorted(cnt, key=lambda k: -cnt[k]):
        idx = [i for i, t in enumerate(TYPES) if t[0] == th and id(t[2]) in _ids]
        if idx: del TYPES[idx[-1]]; break
    else: raise SystemExit("rien à retirer")
assert len(TYPES) == TARGET, f"{len(TYPES)} lots au lieu de {TARGET} ({8*len(TYPES)} questions)"
def _keys(it):
    ks = set()
    if "QKEY" in globals() and it[0] in QKEY:
        return {"§k" + QKEY[it[0]]}
    for seg in _re.findall(r"\*(.+?)\*", it[0] + " " + it[1]):
        k = _norm(seg)
        if k: ks.add(k)
        if " – " in seg: ks.add(_norm(seg.split(" – ")[0]))
    ks.add("§" + _re.sub(r"\W+", " ", it[0].lower()).strip())
    return ks
_K = [[_keys(it) for it in t[2]] for t in TYPES]
_F = {}
for L in _K:
    for ks in L:
        for k in ks: _F[k] = _F.get(k, 0) + 1
_CAP = {k: _m.ceil(f / 4) for k, f in _F.items()}
_ASS = [a for a in _it.product(range(4), repeat=8) if all(a.count(s) == 2 for s in range(4))]
_cnt = [dict() for _ in range(4)]
_place = [None] * len(TYPES)
def _cost(L, a):
    c = 0
    for i, s in enumerate(a):
        for k in L[i]:
            n = _cnt[s].get(k, 0) + sum(1 for j in range(i) if a[j] == s and k in L[j])
            if n >= _CAP[k]: c += 1
    return c
def _apply(t, a, d):
    for i, s in enumerate(a):
        for k in _K[t][i]: _cnt[s][k] = _cnt[s].get(k, 0) + d
_FIXIDS = {id(x) for x in globals().get("FIXED", [])}
def _best(t):
    if id(TYPES[t][2]) in _FIXIDS: return (0, (0, 0, 1, 1, 2, 2, 3, 3))
    L = _K[t]; best = None
    # pré-calcul rapide : coût individuel item/série
    base = [[sum(1 for k in L[i] if _cnt[s].get(k, 0) >= _CAP[k]) for s in range(4)] for i in range(8)]
    shared = [[len(L[i] & L[j]) for j in range(8)] for i in range(8)]
    for a in _ASS:
        c = sum(base[i][a[i]] for i in range(8))
        for i in range(8):
            for j in range(i):
                if a[i] == a[j] and shared[i][j]: c += shared[i][j]
        if best is None or c < best[0]:
            best = (c, a)
            if c == 0: break
    return best
import random as _rnd
def _run(order):
    global _cnt
    _cnt = [dict() for _ in range(4)]
    for t in order:
        c, a = _best(t); _place[t] = a; _apply(t, a, 1)
    for sweep in range(6):
        for t in order:
            _apply(t, _place[t], -1); c, a = _best(t); _place[t] = a; _apply(t, a, 1)
    return sum(max(0, n - _CAP[k]) for s in range(4) for k, n in _cnt[s].items())
_order = sorted(range(len(TYPES)), key=lambda t: -sum(_F[k] for ks in _K[t] for k in ks))
_R = _rnd.Random(7); _bestrun = None
for _try in range(int(_os.environ.get("RUEE_TRIES", 40))):
    b = _run(_order)
    if _bestrun is None or b < _bestrun[0]: _bestrun = (b, list(_place), order := list(_order))
    if b == 0: break
    _R.shuffle(_order)
_place = list(_bestrun[1]); _run_order = _bestrun[2]
_cnt = [dict() for _ in range(4)]
for t, a in enumerate(_place): _apply(t, a, 1)
_bad = 0
for s in range(4):
    for k, n in _cnt[s].items():
        if n > _CAP[k]: _bad += n - _CAP[k]; print("  répété :", "ABCD"[s], repr(k), n, "fois (", _F[k], "au total)")
for t, a in enumerate(_place):
    items = TYPES[t][2]; new = [None] * 8; slot = [0] * 4
    for i, s in enumerate(a):
        new[2 * s + slot[s]] = items[i]; slot[s] += 1
    items[:] = new
print(f"répartition : {len(TYPES)} lots, contextes répétés dans une série : {_bad}")
