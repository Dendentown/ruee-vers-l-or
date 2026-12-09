"""integrate.py BUILD_DIR KEY IMG VAR LABEL SUB AFTER_KEY THEMES_JSON : packs + data in data.js and tableau.html."""
import json, base64, sys, os
B, KEY, IMG, VAR, LABEL, SUB, AFTER, TH = sys.argv[1:9]
R = "/home/claude/ruee-vers-l-or"
qs = json.load(open(B + "/questions.json")); hints = json.load(open(B + "/hints.json"))
N = len(qs); assert N == 384 and len(hints) == 48
for k in range((N + 9) // 10):
    d = {str(n): "data:image/png;base64," + base64.b64encode(open(f"{B}/png/p-{n:03d}.png", "rb").read()).decode() for n in range(k * 10 + 1, min(k * 10 + 10, N) + 1)}
    open(f"{R}/packs/{IMG}_{k}.js", "w").write('(window.IMGPACK=window.IMGPACK||{})["%s_%d"]=%s;' % (IMG, k, json.dumps(d, separators=(",", ":"))))
QS = f"  const QS_{VAR} = " + json.dumps(qs, separators=(",", ":"), ensure_ascii=False) + ";\n"
HI = f"  const HINTS_{VAR} = " + json.dumps(hints, ensure_ascii=False) + ";\n"
themes = json.loads(TH)
LV = (f'    {KEY}: {{ hints: HINTS_{VAR}, subject: "esp", label: "{LABEL}", sub: "{SUB}", qs: QS_{VAR}, half: 96, img: "{IMG}",\n'
      "      themes: [" + ", ".join('{ id: "%s", label: %s }' % (i, json.dumps(l, ensure_ascii=False)) for i, l in themes) + "] },\n")
for f in ["data.js", "tableau.html"]:
    s = open(f"{R}/{f}", encoding="utf-8").read()
    assert f"const QS_{VAR} =" not in s
    i = s.index("  const HINTS_E5"); i = s.index("\n", i) + 1
    s = s[:i] + QS + HI + s[i:]
    j = s.index(f"    {AFTER}: {{"); j = s.index("] },\n", j) + 5
    s = s[:j] + LV + s[j:]
    open(f"{R}/{f}", "w", encoding="utf-8").write(s)
print("ok", KEY)
