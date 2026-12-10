"""hgmerge.py CONFIG.json
Fusionne des banques existantes (ex. Histoire 6e + Géographie 6e) et des compléments en une nouvelle banque
rangée selon les thèmes du BO, et refait le bandeau de chaque carte (numéro, série, thème, couleur).
CONFIG = {
  "key": "hg6", "var": "HG6", "subject": "hg", "label": "6ème", "sub": "Histoire-géographie 6ème", "img": "hg6",
  "themes": [["id", "intitulé du jeu", "intitulé du bandeau", "RRGGBB"], ...],      # ordre du BO
  "sources": [{"level": "h6", "map": {"<indice d'astuce>": "<id thème>", ...}}, ...],
  "minis": ["/chemin/build", ...],    # sorties de generateur.py (questions.json, hints.json, png/)
  "remove": ["h6", "g6"],             # niveaux remplacés (entrées, constantes et packs supprimés)
  "before": "es5"                     # la nouvelle entrée LEVELS est insérée avant ce niveau
}
Un « type » = une position r dans la série (les 4 séries A-D donnent 4 variantes du même type).
Nouveau numéro : s * H + t + 1 (H = nombre total de types, t = rang du type, groupé par thème dans l'ordre du BO)."""
import json, base64, sys, re, os, subprocess, glob, io, tempfile
import numpy as np
from PIL import Image

C = json.load(open(sys.argv[1]))
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.environ.get("HGM_SRC", R)
themes = C["themes"]; tids = [t[0] for t in themes]

def dump(key):
    out = subprocess.run(["node", "-e", f'''global.window={{}};eval(require("fs").readFileSync("{SRC}/data.js","utf8"));
const L=window.RUEE_DATA.LEVELS[{json.dumps(key)}];process.stdout.write(JSON.stringify({{qs:L.qs,hints:L.hints,half:L.half,img:L.img}}));'''],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)

def pack_imgs(img):
    d = {}
    for p in glob.glob(f"{SRC}/packs/{img}_*.js"):
        s = open(p).read(); d.update({int(k): v for k, v in json.loads(s[s.index("=", s.index("]")) + 1:].rstrip(";\n")).items()})
    return d

# ---- collect types: list of (theme, [4 x (answer, hint text, image-getter)])
types = {t: [] for t in tids}
for src in C.get("sources", []):
    old = dump(src["level"]); h = old["half"]; imgs = pack_imgs(old["img"])
    mp = {int(k): v for k, v in src["map"].items()}
    assert set(mp) == set(range(len(old["hints"]))), (src["level"], "astuces sans thème", set(range(len(old["hints"]))) - set(mp))
    by = {}
    for n, th, a, hi in old["qs"]:
        by.setdefault((n - 1) % h, {})[(n - 1) // h] = (a, old["hints"][hi], ("b64", imgs[n]), mp[hi])
    for r in range(h):
        v = by[r]; assert sorted(v) == [0, 1, 2, 3], (src["level"], r)
        ths = {v[s][3] for s in range(4)}
        assert len(ths) == 1, (src["level"], r, ths)
        types[ths.pop()].append([v[s][:3] for s in range(4)])
for mb in C.get("minis", []):
    q = json.load(open(mb + "/questions.json")); hs = json.load(open(mb + "/hints.json")); h = len(q) // 4
    by = {}
    for n, th, a, hi in q:
        assert th in tids, th
        by.setdefault((n - 1) % h, {})[(n - 1) // h] = (a, hs[hi], ("png", f"{mb}/png/p-{n:0{len(str(len(q)))}d}.png"), th)
    for r in range(h):
        v = by[r]; types[v[0][3]].append([v[s][:3] for s in range(4)])
order = [(t, ty) for t in tids for ty in types[t]]
for t in tids:
    assert types[t], f"thème sans question : {t}"
H = len(order)

# ---- headers rendered by LaTeX (same template as the cards)
col = {t[0]: t[3] for t in themes}; ban = {t[0]: t[2] for t in themes}
def texesc(s):
    return s.replace("&", "\\&").replace("%", "\\%").replace("#", "\\#")
tmp = tempfile.mkdtemp()
pages = []
for t, (th, ty) in enumerate(order):
    for s in range(4):
        num = f"{t + 1}" if s == 0 else f"{t + 1} {'ABCD'[s]}"
        lab = texesc(ban[th])
        node = (f"\\node[anchor=east,text=white,font=\\sffamily\\itshape\\large] at ([xshift=-5mm,yshift=-0.62cm]frame.north east) {{{lab}}};"
                if len(ban[th]) <= 46 else
                f"\\node[anchor=east,text=white,align=right,text width=10.2cm,font=\\sffamily\\itshape\\small] at ([xshift=-5mm,yshift=-0.62cm]frame.north east) {{{lab}}};"
                if len(ban[th]) <= 110 else
                f"\\node[anchor=east,text=white,align=right,text width=10.6cm,font=\\sffamily\\itshape\\footnotesize] at ([xshift=-5mm,yshift=-0.62cm]frame.north east) {{{lab}}};")
        pages.append(f"""\\begin{{tcolorbox}}[enhanced,width=16cm,height=14cm,colback=white,colframe=c{th},boxrule=2pt,arc=0mm,
left=6mm,right=6mm,top=0mm,bottom=4mm,sharp corners,
overlay={{\\fill[c{th}] (frame.north west) rectangle ([yshift=-1.25cm]frame.north east);
\\node[anchor=west,text=white,font=\\sffamily\\bfseries\\LARGE] at ([xshift=5mm,yshift=-0.62cm]frame.north west) {{Question {num}}};
{node}}}]
\\mbox{{}}
\\end{{tcolorbox}}
\\newpage""")
tex = ("\\documentclass{article}\n\\usepackage[paperwidth=16cm,paperheight=14cm,margin=0cm]{geometry}\n"
       "\\usepackage[utf8]{inputenc}\\usepackage[T1]{fontenc}\n\\usepackage{mathpazo}\\usepackage{amsmath,amssymb}\n"
       "\\usepackage[most]{tcolorbox}\n\\pagestyle{empty}\\setlength{\\parindent}{0pt}\\hyphenpenalty=10000\\exhyphenpenalty=10000\n"
       + "".join(f"\\definecolor{{c{t}}}{{HTML}}{{{c}}}\n" for t, c in col.items())
       + "\\begin{document}\n" + "\n".join(pages) + "\n\\end{document}\n")
open(f"{tmp}/h.tex", "w").write(tex)
subprocess.run(["pdflatex", "-interaction=nonstopmode", "h.tex"], cwd=tmp, capture_output=True)
subprocess.run(["pdftoppm", "-r", "190", "-png", "h.pdf", "p"], cwd=tmp, check=True)
hdr = sorted(glob.glob(f"{tmp}/p-*.png")); assert len(hdr) == 4 * H, (len(hdr), 4 * H)

TOP = 100  # banner (1.25 cm at 190 dpi ~ 94 px) + a few white rows
W = np.array([255, 255, 255], float)
def hexrgb(c):
    return np.array([int(c[i:i + 2], 16) for i in (0, 2, 4)], float)
def recard(im, newc, header):
    a = np.asarray(im.convert("RGB")).astype(float)
    row = a[3, 300:900].reshape(-1, 3)
    vals, cnt = np.unique(row.round(), axis=0, return_counts=True)
    oldc = vals[cnt.argmax()]
    d = oldc - W; dd = (d * d).sum()
    if dd > 100:
        al = ((a - W) * d).sum(-1) / dd
        res = np.linalg.norm(a - (W + al[..., None] * d), axis=-1)
        m = (res < 14) & (al > 0.02) & (al < 1.08)
        al = np.clip(al, 0, 1)
        a[m] = (W + al[..., None] * (newc - W))[m]
    out = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    hd = Image.open(header).convert("RGB")
    if hd.size != out.size:  # cartes anciennes rendues à une résolution légèrement différente
        assert abs(hd.size[0] - out.size[0]) < 20 and abs(hd.size[1] - out.size[1]) < 20, (hd.size, out.size)
        out = out.resize(hd.size, Image.LANCZOS)
    out.paste(hd.crop((0, 0, out.size[0], TOP)), (0, 0))
    buf = io.BytesIO(); out.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()

newq, newimg, hints = [], {}, []
k = 0
for t, (th, ty) in enumerate(order):
    for s in range(4):
        a, hint, (kind, src) = ty[s]
        n = s * H + t + 1
        im = Image.open(io.BytesIO(base64.b64decode(src.split(",", 1)[1]))) if kind == "b64" else Image.open(src)
        newimg[n] = recard(im, hexrgb(col[th]), hdr[k]); k += 1
        newq.append([n, th, a, len(hints)]); hints.append(re.sub(r"\\([#&%$_])", r"\1", hint))
newq.sort()
# dedupe hints
uniq, idx = [], {}
for q in newq:
    h = hints[q[3]]
    if h not in idx:
        idx[h] = len(uniq); uniq.append(h)
    q[3] = idx[h]

img = C["img"]
for p in glob.glob(f"{R}/packs/{img}_*.js"):
    os.remove(p)
for rm in C.get("remove", []):
    for p in glob.glob(f"{R}/packs/{dump(rm)['img']}_*.js"):
        os.remove(p)
for kk in range((4 * H + 9) // 10):
    d = {str(n): newimg[n] for n in range(kk * 10 + 1, kk * 10 + 11) if n in newimg}
    open(f"{R}/packs/{img}_{kk}.js", "w").write('(window.IMGPACK=window.IMGPACK||{})["%s_%d"]=%s;' % (img, kk, json.dumps(d, separators=(",", ":"))))

V = C["var"]
QS = f"  const QS_{V} = " + json.dumps(newq, separators=(",", ":"), ensure_ascii=False) + ";\n"
HI = f"  const HINTS_{V} = " + json.dumps(uniq, ensure_ascii=False) + ";\n"
keyjs = C["key"] if re.fullmatch(r"[a-z]\w*", C["key"]) else json.dumps(C["key"])
ENTRY = (f'    {keyjs}: {{ hints: HINTS_{V}, subject: "{C["subject"]}", label: {json.dumps(C["label"], ensure_ascii=False)}, '
         f'sub: {json.dumps(C["sub"], ensure_ascii=False)}, qs: QS_{V}, half: {H}, img: "{img}",\n      themes: ['
         + ", ".join('{ id: "%s", label: %s }' % (t[0], json.dumps(t[1], ensure_ascii=False)) for t in themes) + "] },\n")
def kpat(k):
    return re.escape(k if re.fullmatch(r"[a-z]\w*", k) else json.dumps(k))
for f in ["data.js", "tableau.html"]:
    s = open(f"{R}/{f}", encoding="utf-8").read()
    # remove previous version of this level and replaced levels
    for k2, v2 in [(C["key"], V)] + [(rm, None) for rm in C.get("remove", [])]:
        m = re.search(r"\n    %s: \{ hints: HINTS_(\w+),.*?\] \},\n" % kpat(k2), s, re.S)
        if m:
            var = m.group(1)
            s = s[:m.start() + 1] + s[m.end():]
            s = re.sub(r"  const (QS|HINTS)_%s = .*\n" % var, "", s)
    i = s.index("  const SUBJECTS")
    s = s[:i] + QS + HI + s[i:]
    b = C.get("before")
    if b:
        bk = b if re.fullmatch(r"[a-z]\w*", b) else json.dumps(b)
        j = s.index(f"\n    {bk}: {{") + 1
    else:
        j = s.index("\n  };", s.index("const LEVELS")) + 1
    s = s[:j] + ENTRY + s[j:]
    open(f"{R}/{f}", "w", encoding="utf-8").write(s)
print(C["key"], ":", 4 * H, "questions,", H, "types ;", {t: len(types[t]) for t in tids})
