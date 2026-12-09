"""integrate2.py BUILD_DIR KEY VAR SUBJECT LABEL SUB AFTER_KEY THEMES_JSON [SUBJECT_NAME]
packs + data in data.js and tableau.html; adds the subject to SUBJECTS if needed."""
import json, base64, sys, re
B, KEY, VAR, SUBJ, LABEL, SUB, AFTER, TH = sys.argv[1:9]
SNAME = sys.argv[9] if len(sys.argv) > 9 else None
R = sys.argv[10] if len(sys.argv) > 10 else "/home/claude/ruee-vers-l-or"
qs = json.load(open(B + "/questions.json")); hints = json.load(open(B + "/hints.json"))
N = len(qs); assert N == 384 and len(hints) == 48
for k in range((N + 9) // 10):
    d = {str(n): "data:image/png;base64," + base64.b64encode(open(f"{B}/png/p-{n:03d}.png", "rb").read()).decode() for n in range(k * 10 + 1, min(k * 10 + 10, N) + 1)}
    open(f"{R}/packs/{KEY}_{k}.js", "w").write('(window.IMGPACK=window.IMGPACK||{})["%s_%d"]=%s;' % (KEY, k, json.dumps(d, separators=(",", ":"))))
QS = f"  const QS_{VAR} = " + json.dumps(qs, separators=(",", ":"), ensure_ascii=False) + ";\n"
HI = f"  const HINTS_{VAR} = " + json.dumps(hints, ensure_ascii=False) + ";\n"
themes = json.loads(TH)
LV = (f'    {KEY}: {{ hints: HINTS_{VAR}, subject: "{SUBJ}", label: "{LABEL}", sub: {json.dumps(SUB, ensure_ascii=False)}, qs: QS_{VAR}, half: 96, img: "{KEY}",\n'
      "      themes: [" + ", ".join('{ id: "%s", label: %s }' % (i, json.dumps(l, ensure_ascii=False)) for i, l in themes) + "] },\n")
for f in ["data.js", "tableau.html"]:
    s = open(f"{R}/{f}", encoding="utf-8").read()
    assert f"const QS_{VAR} =" not in s
    last = [m.end() for m in re.finditer(r"  const HINTS_\w+ = .*\n", s)][-1]
    s = s[:last] + QS + HI + s[last:]
    j = s.index(f"    {AFTER}: {{"); j = s.index("] },\n", j) + 5
    s = s[:j] + LV + s[j:]
    if SNAME and f'{SUBJ}: "' not in s[s.index("const SUBJECTS"):s.index("};", s.index("const SUBJECTS"))]:
        i = s.index("const SUBJECTS"); j = s.index(" };", i)
        s = s[:j] + f', {SUBJ}: "{SNAME}"' + s[j:]
    open(f"{R}/{f}", "w", encoding="utf-8").write(s)
print("ok", KEY)
