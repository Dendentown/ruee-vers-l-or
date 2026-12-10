# Générateurs de questions d'anglais à partir de tables (exécuté dans items.py après head.py)
import random as _r
def _rng(key): return _r.Random(sum(ord(c) * (i + 7) for i, c in enumerate(key)))
def _pairs(txt):
    out = []
    for line in txt.strip().split("\n"):
        line = line.strip()
        if line:
            a, b = line.split("=", 1); out.append((a.strip(), b.strip()))
    return out
def _chunks(lst, n=8):
    return [lst[i:i + n] for i in range(0, len(lst) - len(lst) % n, n)]
def _distr(rng, good, pool, k=3):
    c = [p for p in dict.fromkeys(pool) if p != good]
    rng.shuffle(c); return c[:k]
def vocab(theme, titre, txt, both=True):
    """txt : lignes 'mot anglais = sens français'. Crée des lots EN→FR et FR→EN, distracteurs pris dans la même liste."""
    P = _pairs(txt); rng = _rng(theme + titre)
    order = P[:]; rng.shuffle(order)
    for ch in _chunks(order):
        hint = f"Vocabulaire ({titre}) : " + " ; ".join(f"*{e}* = {f}" for e, f in ch) + "."
        qs = []
        for e, f in ch:
            d = _distr(rng, f, [x[1] for x in P])
            qs.append((f"*{e}* signifie :", f, *d))
        lot(theme, hint, [Q(*q) for q in qs])
        if both:
            qs = []
            for e, f in ch:
                d = _distr(rng, e, [x[0] for x in P])
                qs.append((f"« {f} » se dit :", f"*{e}*", *[f"*{x}*" for x in d]))
            lot(theme, hint, [Q(*q) for q in qs])
def irregular(theme, txt, kinds=("pret", "pp")):
    """lignes 'base prétérit participe = sens'."""
    V = []
    for a, f in _pairs(txt):
        b, p, pp = a.split(); V.append((b, p, pp, f))
    rng = _rng(theme + "irr" + "".join(kinds))
    for kind in kinds:
        order = V[:]; rng.shuffle(order)
        for ch in _chunks(order):
            hint = "Verbes irréguliers (base, prétérit, participe passé) : " + " ; ".join(f"{b}, {p}, {pp} ({f})" for b, p, pp, f in ch) + "."
            qs = []
            for b, p, pp, f in ch:
                reg = (b + "d") if b.endswith("e") else (b + "ed")
                if kind == "pret":
                    opts = [p] + [x for x in dict.fromkeys([reg, pp, b + "en", b, b + "s", p + "ed"]) if x != p][:3]
                    qs.append((f"Le prétérit de *{b}* ({f}) est :", f"*{opts[0]}*", *[f"*{x}*" for x in opts[1:]]))
                elif kind == "pp":
                    opts = [pp] + [x for x in dict.fromkeys([reg, p, b + "en", b + "ing", b, pp + "ed"]) if x != pp][:3]
                    qs.append((f"Le participe passé de *{b}* ({f}) est :", f"*{opts[0]}*", *[f"*{x}*" for x in opts[1:]]))
                else:
                    d = _distr(rng, f, [x[3] for x in V])
                    qs.append((f"*{b} – {p} – {pp}* signifie :", f, *d))
            lot(theme, hint, [Q(*q) for q in qs])
def sounds(theme, hint, question, txt, options):
    """lignes 'mot = bonne réponse' ; options = liste des 4 réponses possibles."""
    P = _pairs(txt); rng = _rng(theme + question)
    rng.shuffle(P)
    for ch in _chunks(P):
        qs = []
        for w, a in ch:
            others = [o for o in options if o != a]
            qs.append((question.format(w=w), a, *others[:3]))
        lot(theme, hint, [Q(*q) for q in qs])
def stress(theme, hint, txt):
    """lignes 'mot = SYL1-syl2-syl3 (syllabe accentuée en majuscules)'."""
    P = _pairs(txt); rng = _rng(theme + "stress"); rng.shuffle(P)
    for ch in _chunks(P):
        qs = []
        for w, s in ch:
            syl = s.split("-"); k = [i for i, x in enumerate(syl) if x.isupper()][0]
            names = ["la 1re syllabe", "la 2e syllabe", "la 3e syllabe", "la 4e syllabe", "la 5e syllabe", "la 6e syllabe", "la 7e syllabe"]
            good = f"{names[k]} ({syl[k].lower()})"
            others = [f"{names[i]} ({syl[i].lower()})" for i in range(len(syl)) if i != k]
            extra = ["la dernière syllabe" if k != len(syl) - 1 else "aucune syllabe", "toutes les syllabes également", "aucune syllabe"]
            opts = (others + [e for e in extra if e not in others])[:3]
            qs.append((f"Dans *{w}*, l'accent tombe sur :", good, *opts))
        lot(theme, hint, [Q(*q) for q in qs])
def mcq(theme, hint, txt):
    """lignes 'énoncé = bonne | faux1 | faux2 | faux3' (pour la grammaire générée en série)."""
    rows = []
    for line in txt.strip().split("\n"):
        if line.strip():
            q, a = line.rsplit(" = ", 1); parts = [x.strip() for x in a.split("|")]
            rows.append((q.strip(), *parts))
    for ch in _chunks(rows):
        lot(theme, hint, [Q(*r) for r in ch])
