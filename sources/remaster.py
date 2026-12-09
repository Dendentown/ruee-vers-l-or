"""remaster.py KEY VAR MINI_BUILD MAPPING_JSON THEMES_JSON
Reclasse une banque existante dans les thèmes du BO et lui ajoute des questions complémentaires.
- MINI_BUILD : dossier build du complément (questions.json, hints.json, png/p-XXX.png), généré par
  generateur.py avec RUEE_MINI=<half actuel> (numérotation à la suite) ; peut être "-" s'il n'y a pas de complément.
- MAPPING_JSON : {"<indice d'astuce de l'ancienne banque>": "<id du thème BO>", ...} (toutes les astuces).
- THEMES_JSON : [["id", "Intitulé du BO"], ...].
L'ancienne question n de la série s (n = s*h + r + 1) devient s*h' + r + 1 avec h' = h + 2k (k types ajoutés) :
le numéro affiché sur l'image reste juste. Les images anciennes sont reprises telles quelles dans les packs."""
import json, base64, sys, re, os, subprocess, glob
KEY, VAR, MB, MAP, TH = sys.argv[1:6]
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dump = subprocess.run(["node", "-e", f'''global.window={{}};eval(require("fs").readFileSync("{R}/data.js","utf8"));
const L=window.RUEE_DATA.LEVELS[{json.dumps(KEY)}];process.stdout.write(JSON.stringify({{qs:L.qs,hints:L.hints,half:L.half,img:L.img}}));'''],
                      capture_output=True, text=True, check=True).stdout
old = json.loads(dump); h = old["half"]; img = old["img"]
mapping = {int(k): v for k, v in json.loads(MAP).items()}
themes = json.loads(TH); tids = {t for t, _ in themes}
assert set(mapping) == set(range(len(old["hints"]))), "chaque ancienne astuce doit avoir un thème"
assert set(mapping.values()) <= tids
# anciennes images
imgs = {}
for p in glob.glob(f"{R}/packs/{img}_*.js"):
    s = open(p).read(); imgs.update({int(k): v for k, v in json.loads(s[s.index("=", s.index("]")) + 1:].rstrip(";\n")).items()})
assert len(imgs) == len(old["qs"]), (len(imgs), len(old["qs"]))
mini_q, mini_h = [], []
if MB != "-":
    mini_q = json.load(open(MB + "/questions.json")); mini_h = json.load(open(MB + "/hints.json"))
k2 = len(mini_q) // 4  # questions par série dans le complément
H2 = h + k2
newq, newimg = [], {}
for n, th, a, hi in old["qs"]:
    s, r = (n - 1) // h, (n - 1) % h
    n2 = s * H2 + r + 1
    newq.append([n2, mapping[hi], a, hi]); newimg[n2] = imgs[n]
for n, th, a, hi in mini_q:
    assert th in tids, th
    s, r = (n - 1) // k2, (n - 1) % k2
    n2 = s * H2 + h + r + 1
    newq.append([n2, th, a, hi + len(old["hints"])])
    newimg[n2] = "data:image/png;base64," + base64.b64encode(open(f"{MB}/png/p-{n:03d}.png", "rb").read()).decode()
newq.sort()
hints = old["hints"] + mini_h
# packs : on remplace tous les packs de cette banque
for p in glob.glob(f"{R}/packs/{img}_*.js"):
    os.remove(p)
top = max(newimg)
for kk in range((top + 9) // 10):
    d = {str(n): newimg[n] for n in range(kk * 10 + 1, kk * 10 + 11) if n in newimg}
    if d:
        open(f"{R}/packs/{img}_{kk}.js", "w").write('(window.IMGPACK=window.IMGPACK||{})["%s_%d"]=%s;' % (img, kk, json.dumps(d, separators=(",", ":"))))
QS = f"  const QS_{VAR} = " + json.dumps(newq, separators=(",", ":"), ensure_ascii=False) + ";\n"
HI = f"  const HINTS_{VAR} = " + json.dumps(hints, ensure_ascii=False) + ";\n"
TL = "themes: [" + ", ".join('{ id: "%s", label: %s }' % (i, json.dumps(l, ensure_ascii=False)) for i, l in themes) + "] },"
for f in ["data.js", "tableau.html"]:
    s = open(f"{R}/{f}", encoding="utf-8").read()
    s, n1 = re.subn(r"  const QS_%s = .*\n" % VAR, lambda m: QS, s)
    s, n2 = re.subn(r"  const HINTS_%s = .*\n" % VAR, lambda m: HI, s)
    i = s.index(f'    {json.dumps(KEY) if not re.fullmatch(r"[a-z]\w*", KEY) else KEY}: {{')
    j = s.index("] },", i) + 4
    entry = s[i:j]
    entry = re.sub(r"half: \d+", f"half: {H2}", entry)
    entry = entry[:entry.index("themes: [")] + TL
    s = s[:i] + entry + s[j:]
    assert n1 == 1 and n2 == 1, (f, n1, n2)
    open(f"{R}/{f}", "w", encoding="utf-8").write(s)
print(KEY, ":", len(old["qs"]), "anciennes +", len(mini_q), "nouvelles =", len(newq), "questions ; half", h, "->", H2)
