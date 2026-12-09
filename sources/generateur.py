"""Générateur commun des banques de La Ruée vers l'Or.
Usage : python3 generateur.py items.py nom   -> build/nom.tex, questions.json, hints.json, corrige.txt
items.py définit THEMES = {id: (intitulé, couleur hex)} dans l'ordre du BO, puis les appels lot(...).
48 types de questions au total (8 questions chacun), répartis librement entre les thèmes (au moins 1 par thème).
Séries A, B, C, D = questions 1-96, 97-192, 193-288, 289-384 (n + 96k = même type de question, autre contenu).
La première réponse de chaque liste est la bonne."""
import json, os, random, re, sys
OUT = "build"
os.makedirs(OUT, exist_ok=True)
HALF = 96
TYPES = []
def qtype(theme, hint, params):
    def deco(fn):
        assert len(params) == 8 and len(set(map(repr, params))) == 8, (fn.__name__, params)
        TYPES.append((theme, fn, params, hint))
        return fn
    return deco
def m(s):
    return f"${s}$"
def es(s):
    """*texte espagnol* -> italique."""
    return re.sub(r"\*(.+?)\*", r"\\emph{\1}", s)
def lot(theme, hint, items):
    for it in items:
        assert len(it) == 5 and len(set(it[1:])) == 4, it
    @qtype(theme, hint, items)
    def _(p):
        return (es(p[0]), es(p[1]), [es(x) for x in p[2:]])


NAME = sys.argv[2]
exec(open(sys.argv[1], encoding="utf-8").read())
# mode complément (RUEE_MINI=<nombre de questions par série déjà dans la banque>) : un nombre libre de types,
# numérotés à la suite de la banque existante (affichage « Question <ancien + k> »)
MINI = os.environ.get("RUEE_MINI")
NUMOFF = int(MINI) if MINI else 0
if MINI:
    HALF = 2 * len(TYPES)

# ============================================================ BUILD
ORDER = list(THEMES)
PER = 8
Q, HINT = {}, {}
FALLBACK = []
assert MINI or len(TYPES) == 48, f"{len(TYPES)} types au lieu de 48"
assert all(t[0] in THEMES for t in TYPES), "thème inconnu"
for th in ORDER:
    assert any(t[0] == th for t in TYPES), f"thème sans question : {th}"
g = -1
for th in ORDER:
  for (_, fn, params, hint) in [t for t in TYPES if t[0] == th]:
    g += 1
    if True:
        for j in range(2):
            nA = g * 2 + j + 1
            for si, L_ in enumerate("ABCD"):
                n = nA + si * HALF
                st, ans, dis = fn(params[2 * si + j])
                opts = [ans]
                for d in dis:
                    if d not in opts:
                        opts.append(d)
                    if len(opts) == 4:
                        break
                if len(opts) < 4:
                    mm = re.fullmatch(r"\$(-?\d+)\$", ans)
                    if mm:
                        for dlt in (1, -1, 2, -2, 3):
                            c = m(str(int(mm.group(1)) + dlt))
                            if c not in opts:
                                opts.append(c); FALLBACK.append(n)
                            if len(opts) == 4:
                                break
                assert len(opts) == 4, (n, ans, dis)
                Q[n] = (th, L_, st, opts)
                HINT[n] = TYPES.index((th, fn, params, hint))
for n in range(1, HALF + 1):
    assert len({(Q[n + si * HALF][2], tuple(sorted(Q[n + si * HALF][3]))) for si in range(4)}) == 4, n

KEY = []
tex = [r"""\documentclass{article}
\usepackage[paperwidth=16cm,paperheight=14cm,margin=0cm]{geometry}
\usepackage[utf8]{inputenc}\usepackage[T1]{fontenc}
\usepackage{mathpazo}\usepackage{amsmath,amssymb}
\usepackage[most]{tcolorbox}
\pagestyle{empty}\setlength{\parindent}{0pt}
\usepackage[safe]{tipa}
\DeclareUnicodeCharacter{026A}{\textsci}\DeclareUnicodeCharacter{0259}{\textschwa}\DeclareUnicodeCharacter{03B8}{\texttheta}
\DeclareUnicodeCharacter{00F0}{\textipa{D}}\DeclareUnicodeCharacter{0283}{\textesh}\DeclareUnicodeCharacter{0292}{\textyogh}
\DeclareUnicodeCharacter{00E6}{\ae}\DeclareUnicodeCharacter{028C}{\textturnv}\DeclareUnicodeCharacter{02D0}{\textlengthmark}
\DeclareUnicodeCharacter{0254}{\textopeno}\DeclareUnicodeCharacter{028A}{\textupsilon}\DeclareUnicodeCharacter{025C}{\textrevepsilon}
\DeclareUnicodeCharacter{014B}{\textipa{N}}\DeclareUnicodeCharacter{0251}{\textscripta}\DeclareUnicodeCharacter{02C8}{\textprimstress}\DeclareUnicodeCharacter{0252}{\textturnscripta}\DeclareUnicodeCharacter{025B}{\textepsilon}\DeclareUnicodeCharacter{2197}{\ensuremath{\nearrow}}\DeclareUnicodeCharacter{2198}{\ensuremath{\searrow}}
\DeclareUnicodeCharacter{27F9}{\ensuremath{\Longrightarrow}}\DeclareUnicodeCharacter{21D2}{\ensuremath{\Rightarrow}}
\DeclareUnicodeCharacter{2260}{\ensuremath{\neq}}\DeclareUnicodeCharacter{2264}{\ensuremath{\leqslant}}
\DeclareUnicodeCharacter{2265}{\ensuremath{\geqslant}}\DeclareUnicodeCharacter{03C0}{\ensuremath{\pi}}
\DeclareUnicodeCharacter{2212}{\ensuremath{-}}\DeclareUnicodeCharacter{2208}{\ensuremath{\in}}
\DeclareUnicodeCharacter{2229}{\ensuremath{\cap}}\DeclareUnicodeCharacter{222A}{\ensuremath{\cup}}
\DeclareUnicodeCharacter{221A}{\ensuremath{\surd}}\DeclareUnicodeCharacter{27C2}{\ensuremath{\perp}}
\DeclareUnicodeCharacter{2192}{\ensuremath{\rightarrow}}\DeclareUnicodeCharacter{221E}{\ensuremath{\infty}}
\DeclareUnicodeCharacter{00D7}{\ensuremath{\times}}\DeclareUnicodeCharacter{2248}{\ensuremath{\approx}}
"""]
for th, (lab, col) in THEMES.items():
    tex.append(rf"\definecolor{{c{th}}}{{HTML}}{{{col}}}")
tex.append(r"\begin{document}")
for n in sorted(Q):
    th, serie, st, opts = Q[n]
    st = st.replace(" ?", "~?").replace(" :", "~:").replace("« ", "«~").replace(" »", "~»").replace("%", r"\%").replace(r"\\%", r"\%")
    st = st.replace(r"\,\%", r"\,\%")
    rng = random.Random(n * 17 + 4)
    perm = [0, 1, 2, 3]
    rng.shuffle(perm)
    shown = [opts[i] for i in perm]
    good = "abcd"[perm.index(0)]
    KEY.append([n, th, good, opts[0], HINT[n]])
    lab = THEMES[th][0]
    num = n + NUMOFF if n <= HALF else f"{(n - 1) % HALF + 1 + NUMOFF} {'ABCD'[(n - 1) // HALF]}"
    shown = [o.replace("%", r"\%").replace(r"\\%", r"\%") for o in shown]
    ob = lambda i: (rf"\begin{{tcolorbox}}[enhanced,nobeforeafter,width=7.1cm,height=2.1cm,valign=center,colback=c{th}!6,colframe=c{th},arc=2.5mm,boxrule=0.9pt,left=3mm]"
                    rf"{{\Large\bfseries\color{{c{th}}}{'abcd'[i]})}}\quad\begin{{minipage}}[c]{{5.3cm}}\raggedright{'\\Large' if len(shown[i]) < 26 else '\\large'} {shown[i]}\end{{minipage}}\end{{tcolorbox}}")
    tex.append(rf"""\begin{{tcolorbox}}[enhanced,width=16cm,height=14cm,colback=white,colframe=c{th},boxrule=2pt,arc=0mm,
left=6mm,right=6mm,top=0mm,bottom=4mm,sharp corners,
overlay={{\fill[c{th}] (frame.north west) rectangle ([yshift=-1.25cm]frame.north east);
\node[anchor=west,text=white,font=\sffamily\bfseries\LARGE] at ([xshift=5mm,yshift=-0.62cm]frame.north west) {{Question {num}}};
\node[anchor=east,text=white,font=\sffamily\itshape\large] at ([xshift=-5mm,yshift=-0.62cm]frame.north east) {{{lab}}};}}]
\vspace*{{1.75cm}}
\begin{{minipage}}[t][6.9cm][c]{{\linewidth}}{'\\LARGE' if len(st) < 150 else '\\Large'}\centering
\begin{{minipage}}{{0.95\linewidth}}\raggedright\linespread{{1.25}}\selectfont {st}\end{{minipage}}
\end{{minipage}}

\vfill
{ob(0)}\hfill{ob(1)}\par\vspace{{2.5mm}}
{ob(2)}\hfill{ob(3)}
\end{{tcolorbox}}
\newpage""")
tex.append(r"\end{document}")
open(f"{OUT}/{NAME}.tex", "w", encoding="utf-8").write("\n".join(tex).replace("\\leqslant", "\\leqslant ").replace("\\geqslant", "\\geqslant "))
json.dump([[n, th, g, h] for n, th, g, _, h in KEY], open(f"{OUT}/questions.json", "w"))
json.dump([t[3].replace("*", "") for t in TYPES], open(f"{OUT}/hints.json", "w"), ensure_ascii=False, indent=0)
with open(f"{OUT}/corrige.txt", "w", encoding="utf-8") as f:
    for n, th, g, a, h in KEY:
        f.write(f"Q{n + NUMOFF if n <= HALF else str((n - 1) % HALF + 1 + NUMOFF) + ' ' + 'ABCD'[(n - 1) // HALF]} ({THEMES[th][0]}) : {g}) {a}\n")
print(len(KEY), NAME, "questions ; fallback:", FALLBACK)
