import json, subprocess, sys, re
key, var, mini, before, items = sys.argv[1:6]
R = "/home/claude/ruee-vers-l-or"
d = json.loads(subprocess.run(["node", "-e", f'global.window={{}};eval(require("fs").readFileSync("{R}/data.js","utf8"));const L=window.RUEE_DATA.LEVELS["{key}"];process.stdout.write(JSON.stringify({{qs:L.qs,themes:L.themes,label:L.label,sub:L.sub,img:L.img}}))'], capture_output=True, text=True, check=True).stdout)
mp = {}
for n, th, a, hi in d["qs"]:
    assert mp.get(hi, th) == th, (hi, mp.get(hi), th); mp[hi] = th
src = open(items).read()
cols = dict(re.findall(r'"(\w+)": \("[^"]*", "([0-9A-F]{6})"\)', src))
themes = [[t["id"], t["label"], t["label"], cols[t["id"]]] for t in d["themes"]]
C = {"key": key, "var": var, "subject": "maths", "label": d["label"], "sub": d["sub"], "img": d["img"], "themes": themes,
     "sources": [{"level": key, "map": {str(k): v for k, v in mp.items()}}], "minis": [mini], "remove": [], "before": before or None}
json.dump(C, open(f"/home/claude/m2k/cfg_{key}.json", "w"), ensure_ascii=False, indent=1)
print(key, len(d["qs"]), "anciennes ;", [t[0] for t in themes])
