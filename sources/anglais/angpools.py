# Réservoirs communs (phonologie, verbes irréguliers) ; chaque niveau en prend une tranche différente.
ED = {"/t/": "walked talked helped watched washed cooked kissed looked jumped laughed stopped danced finished missed worked asked liked hoped dropped touched passed crossed pushed fixed mixed relaxed shopped picked knocked brushed wished reached typed baked packed produced introduced escaped kicked locked".split(),
      "/d/": "played called opened cleaned lived loved listened stayed enjoyed cried tried studied arrived changed closed used moved smiled travelled answered rained snowed killed filled followed showed turned learned signed believed explained happened remembered saved carried worried planned owned joined sailed".split(),
      "/ɪd/": "wanted needed started visited waited decided painted invited added ended hated landed shouted counted created protected attended pretended included collected expected invented rested tasted wasted voted celebrated completed divided treated repeated accepted defended lifted printed hunted demanded recorded suggested admitted".split()}
SS = {"/s/": "cats books cups maps shops hats socks parks desks plates students lakes roofs months laughs likes eats helps walks writes sleeps makes jumps stops works gets hopes coats kites ducks chips boots streets nights weeks clocks trips notes".split(),
      "/z/": "dogs plays cars boys girls friends trees days apples songs bags pens beds birds rooms shoes keys toys lives goes sees runs comes reads swims calls opens sings lessons doors legs eggs cousins animals windows stairs holidays rivers".split(),
      "/ɪz/": "buses watches boxes glasses dishes oranges pages houses roses faces places prizes sandwiches beaches churches brushes wishes washes catches fixes misses kisses dances changes uses closes finishes matches classes horses bridges languages judges sizes noses quizzes villages crashes teaches buzzes".split()}
SILENT = """knife=k
knee=k
know=k
knock=k
knowledge=k
write=w
wrong=w
wrist=w
wrap=w
answer=w
sword=w
climb=b
lamb=b
thumb=b
comb=b
bomb=b
doubt=b
debt=b
tomb=b
walk=l
talk=l
half=l
calf=l
could=l
should=l
would=l
calm=l
salmon=l
listen=t
castle=t
whistle=t
fasten=t
Christmas=t
hour=h
honest=h
honour=h
heir=h
ghost=h
island=s
aisle=s
handsome=d
autumn=n
column=n
hymn=n
psychology=p
receipt=p
cupboard=p
guitar=u
guess=u
build=u
biscuit=u
foreign=g
sign=g
design=g
muscle=c
scissors=c
scene=c"""
STRESS = """teacher=TEA-cher
football=FOOT-ball
breakfast=BREAK-fast
mountain=MOUN-tain
window=WIN-dow
garden=GAR-den
hospital=HOS-pi-tal
picture=PIC-ture
doctor=DOC-tor
pencil=PEN-cil
basketball=BAS-ket-ball
chocolate=CHO-co-late
family=FA-mi-ly
history=HIS-to-ry
vegetable=VE-ge-ta-ble
camera=CA-me-ra
elephant=E-le-phant
beautiful=BEAU-ti-ful
difficult=DIF-fi-cult
popular=PO-pu-lar
Saturday=SA-tur-day
president=PRE-si-dent
character=CHA-rac-ter
possible=POS-si-ble
capital=CA-pi-tal
animal=A-ni-mal
interesting=IN-te-res-ting
comfortable=COM-for-ta-ble
banana=ba-NA-na
computer=com-PU-ter
tomato=to-MA-to
hotel=ho-TEL
museum=mu-SE-um
guitar=gui-TAR
begin=be-GIN
remember=re-MEM-ber
together=to-GE-ther
expensive=ex-PEN-sive
important=im-POR-tant
delicious=de-LI-cious
October=Oc-TO-ber
November=No-VEM-ber
September=Sep-TEM-ber
December=De-CEM-ber
adventure=ad-VEN-ture
umbrella=um-BREL-la
potato=po-TA-to
horizon=ho-RI-zon
giraffe=gi-RAFFE
piano=pi-A-no
enjoy=en-JOY
decide=de-CIDE
geography=ge-O-gra-phy
photographer=pho-TO-gra-pher
democracy=de-MO-cra-cy
environment=en-VI-ron-ment
entertain=en-ter-TAIN
Japanese=Ja-pa-NESE
kangaroo=kan-ga-ROO
afternoon=af-ter-NOON
introduce=in-tro-DUCE
information=in-for-MA-tion
celebration=ce-le-BRA-tion
economic=e-co-NO-mic
politician=po-li-TI-cian
reputation=re-pu-TA-tion
university=u-ni-VER-si-ty
mathematics=ma-the-MA-tics
photographic=pho-to-GRA-phic
independent=in-de-PEN-dent
recommend=re-com-MEND
understand=un-der-STAND
disappoint=dis-ap-POINT
volunteer=vo-lun-TEER
engineer=en-gi-NEER
electricity=e-lec-TRI-ci-ty
opportunity=op-por-TU-ni-ty
education=e-du-CA-tion
population=po-pu-LA-tion
scientific=scien-TI-fic
communication=com-mu-ni-CA-tion
personality=per-so-NA-li-ty
responsibility=res-pon-si-BI-li-ty
imagination=i-ma-gi-NA-tion
psychology=psy-CHO-lo-gy
technology=tech-NO-lo-gy
biology=bi-O-lo-gy
ability=a-BI-li-ty
activity=ac-TI-vi-ty
community=com-MU-ni-ty
majority=ma-JO-ri-ty
political=po-LI-ti-cal
historical=his-TO-ri-cal
original=o-RI-gi-nal
development=de-VE-lop-ment
experience=ex-PE-rience
advertisement=ad-VER-tise-ment
comfortable2=COM-for-ta-ble
television=TE-le-vi-sion
cinema=CI-ne-ma
festival=FES-ti-val
document=DO-cu-ment
industry=IN-dus-try
Canada=CA-na-da
Australia=Aus-TRA-lia
America=A-ME-ri-ca
Caribbean=Ca-rib-BE-an
Japan=Ja-PAN
Brazil=Bra-ZIL
Chinese=Chi-NESE
engineer2=en-gi-NEER"""
IRR = {
"6e": """go went gone = aller
have had had = avoir
do did done = faire
see saw seen = voir
eat ate eaten = manger
drink drank drunk = boire
come came come = venir
get got got = obtenir
give gave given = donner
take took taken = prendre
make made made = fabriquer
say said said = dire
write wrote written = écrire
read read read = lire
run ran run = courir
swim swam swum = nager
sing sang sung = chanter
buy bought bought = acheter
sleep slept slept = dormir
sit sat sat = s'asseoir
speak spoke spoken = parler
know knew known = savoir, connaître
find found found = trouver
think thought thought = penser""",
"5e": """begin began begun = commencer
bring brought brought = apporter
catch caught caught = attraper
choose chose chosen = choisir
draw drew drawn = dessiner
drive drove driven = conduire
fall fell fallen = tomber
feel felt felt = ressentir
fly flew flown = voler (dans les airs)
forget forgot forgotten = oublier
hear heard heard = entendre
keep kept kept = garder
leave left left = quitter, partir
lose lost lost = perdre
meet met met = rencontrer
pay paid paid = payer
put put put = mettre
ride rode ridden = monter (à vélo, à cheval)
ring rang rung = sonner
send sent sent = envoyer
sell sold sold = vendre
stand stood stood = être debout
teach taught taught = enseigner
wear wore worn = porter (un vêtement)""",
"4e": """become became become = devenir
break broke broken = casser
build built built = construire
cut cut cut = couper
fight fought fought = se battre
forgive forgave forgiven = pardonner
freeze froze frozen = geler
grow grew grown = grandir, pousser
hide hid hidden = cacher
hit hit hit = frapper
hold held held = tenir
hurt hurt hurt = blesser
lend lent lent = prêter
let let let = laisser
lie lay lain = être allongé
mean meant meant = signifier
rise rose risen = s'élever
shake shook shaken = secouer
shoot shot shot = tirer
shut shut shut = fermer
spend spent spent = dépenser
steal stole stolen = voler (dérober)
throw threw thrown = lancer
win won won = gagner""",
"3e": """bite bit bitten = mordre
blow blew blown = souffler
feed fed fed = nourrir
forbid forbade forbidden = interdire
hang hung hung = accrocher
lead led led = mener
light lit lit = allumer
overcome overcame overcome = surmonter
seek sought sought = chercher
shine shone shone = briller
sink sank sunk = couler, sombrer
slide slid slid = glisser
spread spread spread = répandre
stick stuck stuck = coller
sting stung stung = piquer
strike struck struck = frapper, faire grève
swear swore sworn = jurer
tear tore torn = déchirer
understand understood understood = comprendre
wake woke woken = se réveiller
withdraw withdrew withdrawn = retirer
bear bore borne = supporter
dig dug dug = creuser
flee fled fled = fuir""",
"2nde": """arise arose arisen = survenir
beat beat beaten = battre
bend bent bent = plier
bet bet bet = parier
bind bound bound = lier
breed bred bred = élever (des animaux)
cling clung clung = s'accrocher
creep crept crept = ramper
deal dealt dealt = traiter, distribuer
fling flung flung = jeter violemment
forecast forecast forecast = prévoir
grind ground ground = moudre
kneel knelt knelt = s'agenouiller
mislead misled misled = induire en erreur
quit quit quit = arrêter, quitter
shrink shrank shrunk = rétrécir
spin spun spun = tourner, filer
split split split = diviser
spit spat spat = cracher
stink stank stunk = puer
undertake undertook undertaken = entreprendre
weave wove woven = tisser
weep wept wept = pleurer
wind wound wound = enrouler""",
"1re": """foresee foresaw foreseen = prévoir
overthrow overthrew overthrown = renverser
forsake forsook forsaken = abandonner
uphold upheld upheld = maintenir, soutenir
wring wrung wrung = tordre
stride strode stridden = marcher à grands pas
strive strove striven = s'efforcer
swell swelled swollen = enfler
sow sowed sown = semer
sew sewed sewn = coudre
shed shed shed = verser (des larmes), perdre
slay slew slain = tuer (littéraire)
sling slung slung = lancer
slink slunk slunk = se faufiler
spring sprang sprung = bondir
stave stove stove = défoncer
string strung strung = enfiler
swing swung swung = se balancer
thrust thrust thrust = enfoncer, pousser
tread trod trodden = fouler
wed wed wed = épouser
withhold withheld withheld = retenir, refuser
withstand withstood withstood = résister à
bid bid bid = offrir (enchères)""",
}
TLE_IRR = """outdo outdid outdone = surpasser
outgrow outgrew outgrown = devenir trop grand pour
override overrode overridden = passer outre
oversee oversaw overseen = superviser
overtake overtook overtaken = dépasser, doubler
undergo underwent undergone = subir
underlie underlay underlain = sous-tendre
undo undid undone = défaire
upset upset upset = contrarier
withdraw withdrew withdrawn = retirer
mislay mislaid mislaid = égarer
misunderstand misunderstood misunderstood = mal comprendre
rebuild rebuilt rebuilt = reconstruire
retell retold retold = raconter à nouveau
rewrite rewrote rewritten = réécrire
broadcast broadcast broadcast = diffuser
cast cast cast = jeter, distribuer (des rôles)
forget forgot forgotten = oublier
seek sought sought = chercher
bear bore borne = supporter
strike struck struck = frapper, faire grève
lead led led = mener
spread spread spread = répandre
arise arose arisen = survenir"""
def slice_ed(i, n=8):
    out = []
    for k, ws in ED.items():
        out += [f"{w} = {k}" for w in ws[i * n:(i + 1) * n]]
    return "\n".join(out)
def slice_s(i, n=8):
    out = []
    for k, ws in SS.items():
        out += [f"{w} = {k}" for w in ws[i * n:(i + 1) * n]]
    return "\n".join(out)
def slice_lines(txt, i, n):
    L = [l for l in txt.strip().split("\n") if l.strip()]
    return "\n".join(L[i * n:(i + 1) * n])
def silent(theme, hint, txt):
    P = _pairs(txt); rng = _rng(theme + "silent"); rng.shuffle(P)
    for ch in _chunks(P):
        qs = []
        for w, l in ch:
            others = [c for c in dict.fromkeys(w.lower()) if c != l and c in "bcdfgjklmnpqstvxz"]
            rng.shuffle(others)
            opts = (others + ["aucune lettre", "toutes les lettres se prononcent"])[:3]
            qs.append((f"Dans *{w}*, la lettre muette est :", l, *opts))
        lot(theme, hint, [Q(*q) for q in qs])
def stress_clean(txt):
    return "\n".join(l.replace("2=", "=") for l in txt.strip().split("\n"))
def stress_slice(i, n=16):
    L = []
    seen = set()
    for l in STRESS.strip().split("\n"):
        w, s = l.split("=")
        w = w.rstrip("2")
        if w not in seen:
            seen.add(w); L.append(f"{w}={s}")
    _r.Random(42).shuffle(L)
    return "\n".join(L[i * n:(i + 1) * n])
def add_phono(theme, i, ed=True):
    if ed:
        sounds(theme, "Prononciation de -ed : /ɪd/ après t ou d (wanted, needed) ; /t/ après un son sourd p, k, f, s, ʃ, tʃ (walked, washed) ; /d/ après les autres sons (played, lived).",
               "Le -ed de *{w}* se prononce :", slice_ed(i), ["/t/", "/d/", "/ɪd/", "il est muet"])
        sounds(theme, "Prononciation du -s final : /ɪz/ après s, z, ʃ, tʃ, dʒ (buses, watches, oranges) ; /s/ après un son sourd p, t, k, f, θ (cats, books) ; /z/ après les autres sons (dogs, plays).",
               "Le -s de *{w}* se prononce :", slice_s(i), ["/s/", "/z/", "/ɪz/", "il est muet"])
    silent(theme, "Lettres muettes : k devant n (know), w devant r (write), b après m (climb), l dans -alk, -alf, -ould, t dans -sten, -stle, h dans hour, honest, s dans island.", slice_lines(SILENT, i, 8))
    stress(theme, "Accent de mot : en anglais, une syllabe est plus forte que les autres ; les mots en -tion, -ic, -ity, -ical sont accentués sur la syllabe juste avant le suffixe ; beaucoup de mots de deux syllabes (noms) sont accentués sur la 1re.", stress_slice(i))
def add_irr(theme, lvl, kinds=("pret", "pp", "sens")):
    irregular(theme, IRR[lvl] if lvl in IRR else TLE_IRR, kinds)
