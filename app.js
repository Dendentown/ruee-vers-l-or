/* La Ruée vers l'Or — partie en réseau.
   The teacher's page is the host: it holds the whole game and decides every score.
   Each phone connects to it through PeerJS (WebRTC), with a 5-letter game code. */
(function () {
  "use strict";
  // version DEV (dev/) : bonne réponse marquée, bots rapides, les trois objets dès le départ, parties gardées à part
  const DEV = /[?&]dev\b/.test(location.search) || (() => { try { return top !== self && /\/dev\//.test(top.location.pathname); } catch (e) { return false; } })();
  if (top === self && /[?&]dev\b/.test(location.search) && /^http/.test(location.protocol)) location.replace('dev/');
  const D = window.RUEE_DATA;
  const $ = s => document.querySelector(s);
  const app = $("#app");
  const esc = s => String(s == null ? "" : s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const NUG = '<svg class="nug" aria-hidden="true"><use href="#nugget"/></svg>';
  const nugs = k => Array.from({ length: Math.max(0, Math.min(k, 6)) }, () => NUG).join("");
  const pick = a => a[Math.floor(Math.random() * a.length)];
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const PCOL = ["#ff5a5a", "#4da3ff", "#4fd27b", "#c084ff", "#ff9f43", "#3fe0d6", "#ff7ad9", "#c9e265", "#ffd166", "#8fa8ff", "#f78c6b", "#7ee8c7"];
  const PREFIX = "ruee-or-dvm-";
  const QTIME = 40, ETIME = 30, DREAD = 0, DTIME = 40, RTIME = 40, FTIME = 50;
  const F_CHOOSE = 15000, F_LOAD = 20000; // filon: time to sign up, then the longest wait for everybody's question to load
  const KIND = { normal: "", filon: "Filon", raid: "Chapardage", duel: "Castagne", rescue: "Sauvetage" };
  const params = new URLSearchParams(location.search);
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem((DEV ? "dev-" : "") + k)); } catch (e) { return null; } },
    set(k, v) { try { localStorage.setItem((DEV ? "dev-" : "") + k, JSON.stringify(v)); } catch (e) {} },
    del(k) { try { localStorage.removeItem((DEV ? "dev-" : "") + k); } catch (e) {} },
  };
  /* ---------- connection: Firebase Realtime Database (Google's servers, usual secure web port) ----------
     The teacher's page and the phones never connect directly: they exchange messages through the base,
     which goes through school and university firewalls. */
  const FB_CONFIG = {
    apiKey: "AIzaSyDS1suX6wywyxf80TGWU3BsP6Cid3hS2Y4",
    authDomain: "ruee-vers-l-or.firebaseapp.com",
    databaseURL: "https://ruee-vers-l-or-default-rtdb.asia-southeast1.firebasedatabase.app",
    projectId: "ruee-vers-l-or",
    storageBucket: "ruee-vers-l-or.firebasestorage.app",
    messagingSenderId: "528254486654",
    appId: "1:528254486654:web:04b72ce470f67d9313b02f",
  };
  let fdb = null;
  function fbase() {
    if (fdb) return fdb;
    if (!window.firebase || !firebase.database) return null;
    try {
      if (!firebase.apps || !firebase.apps.length) firebase.initializeApp(FB_CONFIG);
      fdb = firebase.database();
    } catch (e) { console.error(e); return null; }
    return fdb;
  }
  const gref = code => fbase().ref("games/" + code);
  const TS = () => firebase.database.ServerValue.TIMESTAMP;
  // messages travel as JSON text: the base keeps them exactly as sent
  const enc = m => ({ j: JSON.stringify(m) });
  const dec = v => { try { return v && v.j ? JSON.parse(v.j) : null; } catch (e) { return null; } };
  const extraQS = () => "";

  // mixed subjects: level key "mix:5e,h3"; question n of level number i becomes (i + 1) * 10000 + n
  const LKEYS = Object.keys(D.LEVELS);
  const tagOf = k => (D.LEVELS[k].subject === "maths" ? "Maths" : D.SUBJECTS[D.LEVELS[k].subject]) + " " + D.LEVELS[k].label;
  const isMix = key => String(key).startsWith("mix:");
  const mixKeys = key => String(key).slice(4).split(",").filter(k => D.LEVELS[k]);
  const gidLevel = n => D.LEVELS[LKEYS[Math.floor(n / 10000) - 1]];
  const twinLocal = (h, n) => n > h ? n - h : n + h;
  // mixed subjects: the same share of questions for each subject, then shuffled
  function balancedDeck(pool, N) {
    const groups = {};
    pool.forEach(n => { const g = n >= 10000 ? Math.floor(n / 10000) : 0; (groups[g] = groups[g] || []).push(n); });
    const gs = Object.values(groups).map(g => shuffle(g));
    if (gs.length < 2) return shuffle(pool).slice(0, N);
    const out = [];
    for (let i = 0; out.length < N && gs.some(g => g.length); i++) { const g = gs[i % gs.length]; if (g.length) out.push(g.pop()); }
    return shuffle(out);
  }
  // a theme's id in a mixed game is "<level>_<theme>": the same name for both, to keep ticks when the choice changes
  const thKey = (key, id) => isMix(key) ? id : key + "_" + id;
  // each subject has its colour; its box gathers its levels and their themes
  const SCOL = { maths: "#E3B23C", hg: "#D2654B", hist: "#D2654B", geo: "#3FB0A8", esp: "#A47BE0", ang: "#5A9BE6", pc: "#72C25E", svt: "#9AC23C", fr: "#E67FA3", philo: "#C29A6A" };
  const subCol = sb => SCOL[sb] || "#E3B23C";
  const subsOfKey = lv => [...new Set((isMix(lv) ? mixKeys(lv) : [lv]).filter(k => D.LEVELS[k]).map(k => D.LEVELS[k].subject))];
  function selHTML(lv, subs, ths) {
    const keys = isMix(lv) ? mixKeys(lv) : [lv];
    const tog = (id, vals, on, lab) => `<div class="seg" id="${id}" role="group">${vals.map(v => `<button type="button" data-v="${v}" aria-pressed="${on(v)}">${lab(v)}</button>`).join("")}</div>`;
    const mat = `<div class="seg" id="mat" role="group">${Object.keys(D.SUBJECTS).map(sb => `<button type="button" class="sbt" data-v="${sb}" aria-pressed="${subs.includes(sb)}" style="--sc:${subCol(sb)}">${D.SUBJECTS[sb]}</button>`).join("")}</div>`;
    const boxes = Object.keys(D.SUBJECTS).filter(sb => subs.includes(sb)).map(sb => {
      const lvs = LKEYS.filter(k => D.LEVELS[k].subject === sb);
      const th = lvs.filter(k => keys.includes(k)).map(k => `<div class="lvth"><div class="lvt">${esc(D.LEVELS[k].label)}</div><div class="checks">${D.LEVELS[k].themes.map(t => { const id = isMix(lv) ? k + "_" + t.id : t.id; return `<div class="throw"><label><input type="checkbox" data-th="${id}" ${ths[id] ? "checked" : ""}> ${esc(t.label)}</label><button type="button" class="thl" data-k="${k}" data-t="${t.id}" title="Voir les questions" aria-label="Voir les questions : ${esc(t.label)}">☰</button></div>`; }).join("")}</div></div>`).join("");
      return `<div class="sbox" style="--sc:${subCol(sb)}"><h3>${D.SUBJECTS[sb]}</h3><div class="sbl">Niveaux</div>${tog("lv-" + sb, lvs, k => keys.includes(k), k => D.LEVELS[k].label)}${th}</div>`;
    }).join("");
    return `<label class="f">Matières ${mat}</label>${boxes}`;
  }
  function level(key) {
    let L;
    if (isMix(key)) {
      const qs = [], themes = [];
      mixKeys(key).forEach(k => {
        const M = D.LEVELS[k], base = (LKEYS.indexOf(k) + 1) * 10000;
        M.themes.forEach(t => themes.push({ id: k + "_" + t.id, label: tagOf(k) + " · " + t.label }));
        M.qs.forEach(([n, th, a, h]) => qs.push([base + n, k + "_" + th, a, M.hints[h]]));
      });
      L = { subject: "mix", label: "Mélange", sub: mixKeys(key).length ? "Mélange · " + mixKeys(key).map(tagOf).join(" + ") : "Aucun niveau choisi", qs, half: null, img: "mix", themes };
    } else { L = D.LEVELS[key] || D.LEVELS["5e"]; key = D.LEVELS[key] ? key : "5e"; }
    const ANSWER = {}, THEME_OF = {}, HINT_OF = {};
    L.qs.forEach(([n, th, l, h]) => { ANSWER[n] = l; THEME_OF[n] = th; HINT_OF[n] = typeof h === "string" ? h : (L.hints || [])[h] || ""; });
    // 4 series A, B, C, D of the same exercises: question n, n + half, n + 2 half, n + 3 half
    const halfOf = n => n >= 10000 ? gidLevel(n).half : L.half;
    const loc = n => n >= 10000 ? n % 10000 : n, off = n => n - loc(n);
    const serieOf = n => Math.floor((loc(n) - 1) / halfOf(n));
    const base = n => off(n) + (loc(n) - 1) % halfOf(n) + 1;
    const variants = n => [0, 1, 2, 3].map(s => base(n) + s * halfOf(n)).filter(v => ANSWER[v] !== undefined);
    // the same exercise with other values: a variant not seen yet if possible (C and D are used for the events)
    const twin = (n, seen) => {
      const o = variants(n).filter(v => v !== n), fresh = o.filter(v => !(seen && seen.has(v)));
      return fresh.length ? pick(fresh) : o.length ? pick(o) : n;
    };
    return Object.assign({}, L, { key, ANSWER, THEME_OF, HINT_OF, base, variants, twin,
      isB: n => serieOf(n) === 1, inAB: n => serieOf(n) <= 1 });
  }

  /* ---------- inventory: lampe (hint), pioche (+50 %), tamis (2 wrong answers removed) ---------- */
  const ITEMS = { lampe: "Lampe", pioche: "Pioche", tamis: "Tamis" };
  const ITEM_HELP = { lampe: "donne une astuce", pioche: "+50 % de pépites si c'est juste", tamis: "retire deux mauvaises réponses" };
  const icon = t => `<svg class="ico" aria-hidden="true"><use href="#i-${t}"/></svg>`;
    function newItem() { return { t: pick(Object.keys(ITEMS)), u: 1 }; } // every item is used only once
  const boost = k => Math.ceil(k * 1.5);
  const itemName = it => ITEMS[it.t].toLowerCase();
  // articles: la lampe, la pioche, le tamis
  const art = (it, f, m) => (it.t === "tamis" ? m : f) + " ";
  const un = it => art(it, "une", "un") + itemName(it), le = it => art(it, "la", "le") + itemName(it);
  const son = it => art(it, "sa", "son") + itemName(it), ton = it => art(it, "ta", "ton") + itemName(it);
  const unN = it => art(it, "une", "un") + ITEMS[it.t].toLowerCase();
  const invHTML = inv => (inv || []).map(it => `<span class="inv" title="${ITEMS[it.t]} : ${ITEM_HELP[it.t]}">${icon(it.t)}</span>`).join("");

  const credit = `<div class="credit"><span class="cl">©</span> Copyleft Denis Vanmai, avec l'aide de mon ami Claude</div>`;
  // yellow back button on every screen except the menu
  let atMenu = false, mode = "";
  const BACK = `<button class="backbtn" id="backbtn" type="button"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M20 12H5M11 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Retour</span></button>`;
  let backArmed = 0;
  function goBack() {
    const b = $("#backbtn");
    const H = mode === "host" && Host._state(), V = mode === "student" && Student._v();
    const playing = (H && H.phase === "play") || (V && V.phase === "play");
    if (playing && Date.now() - backArmed > 4000) { // leaving a running game: ask for a second click
      backArmed = Date.now();
      if (b) { b.classList.add("armed"); b.querySelector("span").textContent = mode === "host" ? "Quitter la partie ? Cliquer encore" : "Quitter ? Cliquer encore"; }
      setTimeout(() => { const b2 = $("#backbtn"); if (b2) { b2.classList.remove("armed"); b2.querySelector("span").textContent = "Retour"; } }, 4000);
      return;
    }
    location.href = location.pathname; // the menu (the game of the teacher stays saved: « Reprendre cette partie »)
  }
  document.addEventListener("click", e => { if (e.target.closest && e.target.closest("#backbtn")) goBack(); });
  function header(sub, extra) {
    return `<header class="top"><div class="ttl">${atMenu ? "" : BACK}<div><h1>La Ruée vers l'Or</h1><div class="sub">${sub}</div></div></div>
      <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">${extra || ""}</div></header>`;
  }
  const SHARE_ICON = `<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2.5" y="4" width="19" height="16" rx="2.5"/><path d="M12 4v16"/><circle cx="7.2" cy="12" r="1.6"/><circle cx="16.8" cy="12" r="1.6"/></svg>`;
  const segs = (id, vals, cur, lab) => `<div class="seg" id="${id}" role="group">${vals.map(v => `<button type="button" data-v="${v}" aria-pressed="${String(v) === String(cur)}">${lab ? lab(v) : v}</button>`).join("")}</div>`;
  const bindSeg = (id, fn) => document.querySelectorAll(`#${id} button`).forEach(b => { b.onclick = () => fn(b.dataset.v); });
  function rulesHTML() {
    return `<div class="rules">
      <div class="rule"><span class="big">0</span><span>Mauvaise réponse ou temps écoulé : aucune pépite.</span></div>
      <div class="rule"><span class="big">1 ${NUG}</span><span>Bonne réponse à une question normale.</span></div>
      <div class="rule rescue"><span class="big">2 ${NUG}</span><span>Sauvetage : deux joueurs refont chacun une question ratée, jusqu'à 2 pépites chacun. Entraidez-vous ! Si les deux trouvent, chacun gagne un objet (si un seul trouve : une chance sur deux pour chacun).</span></div>
      <div class="rule duel"><span class="big">2 ${NUG}</span><span>Castagne : deux joueurs ont la même question. Celui qui répond juste le plus vite gagne 2 pépites et vole un objet à l'autre.</span></div>
      <div class="rule raid"><span class="big">3 ${NUG}</span><span>Chapardage : tu prends 3 pépites au joueur le plus riche, et l'un de ses objets.</span></div>
      <div class="rule"><span class="big">3 ${NUG}</span><span>Bonus d'arrivée : le premier à finir ses questions gagne 3 pépites, le deuxième 2 pépites, le troisième 1 pépite.</span></div>
      <div class="rule ch"><span class="big">4 ${NUG}</span><span>Filon : le joueur gagne 4 pépites s'il répond juste. Les autres peuvent tenter la même question : 1 pépite pour ceux qui trouvent, si le joueur du filon trouve aussi.</span></div>
      <div class="rule item"><span class="big"></span><span><strong>Objets</strong><br>${icon("lampe")} Lampe : donne une astuce pour la question.<br>${icon("pioche")} Pioche : augmente la récompense pour une question.<br>${icon("tamis")} Tamis : retire deux mauvaises réponses.</span></div>
    </div>`;
  }

  /* ---------- list of a theme's questions, series by series ---------- */
  function themeViewer(L, th, load) {
    const T = L.themes.find(t => t.id === th) || { label: th };
    const S = ["A", "B", "C", "D"], half = L.half;
    const by = S.map((_, s) => L.qs.filter(q => q[1] === th && Math.floor((q[0] - 1) / half) === s));
    const ov = document.createElement("div");
    ov.className = "tv"; ov.setAttribute("role", "dialog"); ov.setAttribute("aria-modal", "true");
    const h = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
    ov.innerHTML = `<div class="tvp"><div class="tvh"><div><div class="tvs">${h((D.SUBJECTS[L.subject] || "") + " · " + L.label)}</div><h2>${h(T.label)}</h2></div>
      <button type="button" class="tvx" aria-label="Fermer">×</button></div>
      <div class="tvbar"><div class="seg tvser">${S.map((x, s) => `<button type="button" data-s="${s}" aria-pressed="${s === 0}">Série ${x} <small>${by[s].length}</small></button>`).join("")}</div>
      <label class="tvrep"><input type="checkbox"> Réponses</label></div>
      <div class="tvg"></div></div>`;
    document.body.appendChild(ov);
    const grid = ov.querySelector(".tvg");
    let tok = 0;
    const show = s => {
      ov.querySelectorAll(".tvser button").forEach(b => b.setAttribute("aria-pressed", +b.dataset.s === s));
      const my = ++tok;
      grid.innerHTML = by[s].length ? by[s].map(q => `<figure><img alt="Question ${q[0] - s * half} ${S[s]}" width="1197" height="1048" data-n="${q[0]}"><figcaption>Réponse : <b>${q[2].toUpperCase()}</b></figcaption></figure>`).join("") : "<p>Aucune question dans cette série.</p>";
      grid.scrollTop = 0;
      // load the images in order, pack by pack
      let p = Promise.resolve();
      grid.querySelectorAll("img").forEach(im => {
        const n = +im.dataset.n, key = L.img + "_" + Math.floor((n - 1) / 10);
        p = p.then(() => my === tok && load(key).then(() => { im.src = window.IMGPACK[key][n]; }).catch(() => {}));
      });
    };
    const close = () => { tok++; ov.remove(); document.removeEventListener("keydown", kd); };
    const kd = e => { if (e.key === "Escape") close(); };
    document.addEventListener("keydown", kd);
    ov.onclick = e => { if (e.target === ov) close(); };
    ov.querySelector(".tvx").onclick = close;
    ov.querySelectorAll(".tvser button").forEach(b => { b.onclick = () => show(+b.dataset.s); });
    ov.querySelector(".tvrep input").onchange = e => ov.classList.toggle("rep", e.target.checked);
    show(0);
    ov.querySelector(".tvx").focus();
  }

  document.addEventListener("click", e => { const b = e.target.closest && e.target.closest(".thl"); if (!b || b.closest(".ro")) return; e.preventDefault(); themeViewer(D.LEVELS[b.dataset.k], b.dataset.t, loadPack); });

  /* ---------- question images (packs of 10, loaded on demand) ---------- */
  const packWait = {};
  function loadPack(key) {
    if ((window.IMGPACK || {})[key]) return Promise.resolve();
    if (!packWait[key]) packWait[key] = new Promise((ok, ko) => {
      const sc = document.createElement("script");
      sc.src = "packs/" + key + ".js"; sc.onload = ok;
      sc.onerror = () => { delete packWait[key]; ko(new Error("pack")); };
      document.head.appendChild(sc);
    });
    return packWait[key];
  }
  function setImg(im, img, n) {
    if (n >= 10000) { img = gidLevel(n).img; n = n % 10000; }
    const key = img + "_" + Math.floor((n - 1) / 10);
    return loadPack(key).then(() => {
      im.src = window.IMGPACK[key][n];
      return im.decode ? im.decode().catch(() => {}) : null;
    });
  }

  /* ---------- menu ---------- */
  function renderMenu() {
    atMenu = true;
    const h = header("Chercheurs d'or · partie en réseau");
    atMenu = false;
    app.innerHTML = h + `
      <div class="setup">
        <section class="panel"><h2>Le principe</h2>
          <p>Chaque chercheur d'or répond à ses questions sur son téléphone, à son rythme. Une bonne réponse rapporte des pépites. De temps en temps, les joueurs peuvent tomber sur des événements spéciaux.</p>
          ${rulesHTML()}
        </section>
        <section class="panel menu"><h2>Jouer</h2>
          <div class="mrow">
            <button class="primary mbig" id="mExp"><svg class="mi" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 20h18"/><path d="M5 20l7-14 7 14"/><path d="M9.5 20l2.5-5 2.5 5"/><path d="M12 6V3l4 1.5L12 6"/></svg>Expédition</button>
            <button class="primary mbig blue" id="mJoin"><svg class="mi" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 4c3 0 6 2 7 5"/><path d="M14 4c-3 0-6 2-7 5"/><path d="M14 4l-9 16"/></svg>Prospecteur</button>
          </div>
          <div class="mrow">
            <button class="ghost mtool" id="mOff"><svg class="mi" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M4 20h16"/></svg>Hors ligne</button>
            <button class="ghost mtool" id="mInst"><svg class="mi" viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="2"/><path d="M12 7v7M9 11l3 3 3-3"/></svg>Installer</button>
          </div>
          <div id="offst" aria-live="polite"></div>
          <div id="instst" aria-live="polite"></div>
        </section>
      </div>` + credit;
    $("#mExp").onclick = () => Host.init();
    $("#mJoin").onclick = () => Student.init("");
    $("#mOff").onclick = downloadOffline;
    setupInstall();
  }

  /* ---------- installable app: the browser's own install offer, or how to do it by hand ---------- */
  function setupInstall() {
    const btn = $("#mInst"), st = $("#instst");
    if (!btn) return;
    const say = t => { st.innerHTML = `<p style="margin-top:6px">${t}</p>`; };
    const done = () => { btn.disabled = true; btn.lastChild.textContent = "Installée"; };
    if (top === self && location.protocol !== "file:" && !matchMedia("(display-mode: standalone)").matches) { btn.onclick = () => { location.href = "app/"; }; return; } // l'application normale s'installe depuis app/, la version DEV depuis dev/
    if (matchMedia("(display-mode: standalone)").matches || navigator.standalone) return done();
    if (location.protocol === "file:") { btn.style.display = "none"; return; }
    addEventListener("appinstalled", () => { done(); say("C'est fait : le jeu se trouve maintenant avec tes autres applications."); });
    btn.onclick = async () => {
      const ev = window.__installEvt;
      if (ev) {
        ev.prompt();
        try { const r = await ev.userChoice; if (r && r.outcome === "accepted") say("Installation en cours…"); } catch (e) {}
        window.__installEvt = null;
        return;
      }
      const ua = navigator.userAgent, ios = /iPhone|iPad|iPod/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1);
      if (ios) say("Sur iPhone ou iPad, dans Safari : touche le bouton <strong>Partager</strong>, puis <strong>Sur l'écran d'accueil</strong>.");
      else if (/Android/.test(ua)) say("Ouvre le menu du navigateur, puis choisis <strong>Installer l'application</strong> ou <strong>Ajouter à l'écran d'accueil</strong>.");
      else if (/Firefox\//.test(ua)) say("Firefox sur ordinateur n'installe pas les applications web : ouvre ce site avec Chrome ou Edge, puis clique de nouveau sur ce bouton.");
      else if (/Safari\//.test(ua) && !/Chrome|Edg\//.test(ua)) say("Dans Safari sur Mac : menu <strong>Fichier</strong>, puis <strong>Ajouter au Dock</strong>.");
      else say("Clique sur l'icône d'installation à droite de la barre d'adresse, ou ouvre le menu du navigateur et choisis <strong>Installer La Ruée vers l'Or</strong>.");
    };
  }

  /* ---------- offline version: zip built in the browser from the site's own files ---------- */
  function loadScript(src) {
    return new Promise((ok, ko) => { const sc = document.createElement("script"); sc.src = src; sc.onload = ok; sc.onerror = ko; document.head.appendChild(sc); });
  }
  async function downloadOffline() {
    const btn = $("#mOff"), st = $("#offst");
    const show = (pct, txt) => { st.innerHTML = `<div class="bar" style="margin-top:4px"><i style="width:${pct}%"></i></div><p style="margin-top:6px">${txt}</p>`; };
    btn.disabled = true;
    try {
      if (!window.JSZip) await loadScript("lib/jszip.min.js");
      const files = [];
      Object.values(D.LEVELS).forEach(L => { for (let k = 0; k * 10 < L.qs.length; k++) files.push(`packs/${L.img}_${k}.js`); });
      const zip = new JSZip(), dir = zip.folder("La_Ruee_vers_l_Or_hors_ligne");
      const site = location.origin + location.pathname.replace(/[^/]*$/, "");
      const get = async f => { const r = await fetch(f, { cache: "no-cache" }); if (!r.ok) throw new Error(f); return r.text(); };
      show(0, "Préparation…");
      // the board game; its link to the network game points to this site
      let html = await get("tableau.html");
      html = html.replace(/href="index\.html"/g, `href="${site}"`);
      dir.file("jouer.html", html);
      let done = 0;
      for (let i = 0; i < files.length; i += 6) {
        await Promise.all(files.slice(i, i + 6).map(async f => { dir.file(f, await get(f)); done++; }));
        show(Math.round(done / files.length * 90), `Téléchargement des questions… ${done} / ${files.length}`);
      }
      dir.file("LISEZMOI.txt", "La Ruée vers l'Or - version hors ligne\r\n\r\n" +
        "1. Décompresser ce dossier (clic droit > Extraire tout).\r\n" +
        "2. Ouvrir jouer.html avec un navigateur (Chrome, Firefox, Edge, Safari).\r\n" +
        "3. Choisir la matière et le niveau et jouer au tableau, même sans internet.\r\n\r\n" +
        "La partie en réseau sur téléphones demande internet : " + site + "\r\n\r\n" +
        "Copyleft Denis Vanmai, avec l'aide de mon ami Claude\r\n");
      show(92, "Création du fichier zip…");
      const blob = await zip.generateAsync({ type: "blob", compression: "DEFLATE", compressionOptions: { level: 6 } }, m => show(92 + Math.round(m.percent * 0.08), "Création du fichier zip…"));
      const a = document.createElement("a");
      a.href = URL.createObjectURL(blob); a.download = "La_Ruee_vers_l_Or_hors_ligne.zip";
      document.body.appendChild(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 60000);
      show(100, `C'est prêt : le fichier <strong>La_Ruee_vers_l_Or_hors_ligne.zip</strong> (${Math.round(blob.size / 1e6)} Mo) est dans vos téléchargements.`);
    } catch (e) {
      st.innerHTML = '<div class="feedback ko">Le téléchargement a échoué. Vérifiez la connexion internet et réessayez.</div>';
    }
    btn.disabled = false;
  }

  /* =====================================================================
     HOST (teacher)
     ===================================================================== */
  const Host = (() => {
    const KEY = "ruee-host";
    let H = null, L = null, peer = null, conns = {}, tries = 0, statusText = "", showQR = false, renderT = null;
    const save = () => { if (H && !H.solo) store.set(KEY, H); };
    const players = () => Object.values(H.players);
    const sorted = () => players().sort((a, b) => b.score - a.score || a.join - b.join);
    const rankOf = p => 1 + players().filter(o => o.score > p.score).length;
    const newId = () => Math.random().toString(36).slice(2, 10);
    const joinURL = () => location.origin + location.pathname + "?p=" + H.code + extraQS();
    const nOf = p => p.deck.length || H.nQ;

    // the creator of the expedition can join it as a player (« Jouer »); without a server the expedition stays on this device
    let selfPlay = false, selfJoined = false, solo = false;
    const noServer = () => location.protocol === "file:" || params.get("local") === "1" || !fbase() || navigator.onLine === false;
    // each difficulty is a band of accuracy; the bots of a game are spread over the band, weakest first
    const BOT_LV = {
      1: { label: "Facile", lo: 0.30, hi: 0.48, desc: "Des prospecteurs débutants : ils se trompent souvent et réfléchissent longtemps." },
      2: { label: "Moyen", lo: 0.48, hi: 0.66, desc: "Des chercheurs réguliers : à peu près une bonne réponse sur deux, parfois plus." },
      3: { label: "Difficile", lo: 0.66, hi: 0.82, desc: "De vieux briscards : ils trouvent souvent, vite, et savent se servir de leurs objets." },
      4: { label: "Expert", lo: 0.82, hi: 0.95, desc: "Des légendes de l'Ouest : presque toujours juste, en quelques secondes." },
    };
    const BOT_NAMES = ["Doc Holliday", "Belle Starr", "Wyatt Earp", "Jesse James", "Wild Bill", "Annie Oakley"];
    const stars = p => { const n = Math.max(1, Math.min(5, 1 + Math.floor((p - 0.30) / 0.13))); return "★".repeat(n) + "☆".repeat(5 - n); };
    const BOTF = DEV || params.get("vite") === "1" ? 0.08 : 1; // test switch: fast bots
    function botSpecs() {
      const L0 = BOT_LV[H.botLvl] || BOT_LV[2], nb = H.nBots;
      return Array.from({ length: nb }, (_, i) => nb === 1 ? (L0.lo + L0.hi) / 2 : L0.lo + (L0.hi - L0.lo) * i / (nb - 1));
    }
    function rebuildBots() {
      players().filter(o => o.bot).forEach(o => { delete H.players[o.pid]; delete conns[o.pid]; });
      const human = (H.selfName || "").toLowerCase(), names = BOT_NAMES.filter(n => n.toLowerCase() !== human);
      botSpecs().forEach((acc, i) => {
        H.seq++;
        const pid = "b" + H.seq + newId();
        H.players[pid] = { pid, name: names[i], color: PCOL[i + 1], join: H.seq, score: 0, ok: 0, tot: 0, ch: 0, vols: 0, duels: 0, saves: 0,
          k: 0, deck: [], arrive: 0, solved: [], failed: [], cur: null, res: null, pending: null, online: true, inv: [], bot: { p: acc, th: {} } };
        botConn(pid);
      });
    }
    function botConn(pid) { conns[pid] = { cid: null, open: true, _pid: pid, send: m => botRecv(pid, m) }; }
    // the bots read the same "view" messages as a phone, and answer with the same messages
    const B = {};
    function botRecv(pid, m) {
      if (!m || m.t !== "view") return;
      const st = B[pid] = B[pid] || { v: null, t: {}, done: {} };
      st.v = m;
      clearTimeout(st.t.think); st.t.think = setTimeout(() => botThink(pid), 50);
    }
    function botSend(pid, m) { setTimeout(() => { const c = conns[pid]; if (c && H && H.players[pid]) { try { onMsg(c, m); } catch (e) { console.error(e); } } }, 0); }
    function botAcc(P, q, kind) {
      let a = P.bot.p + (P.bot.th[L.THEME_OF[q]] || 0);
      if (kind === "rescue") a -= 0.10; // a question it missed before
      return Math.max(0.05, Math.min(0.98, a));
    }
    const thinkMs = (a, limit) => Math.max(2500, Math.min((limit - 1.5) * 1000, (4 + (1 - a) * 18) * (0.6 + Math.random() * 0.8) * 1000)) * BOTF;
    function botChoice(q, a, used) {
      if (used && used.t === "lampe") a += (1 - a) * 0.35;
      if (used && used.t === "tamis") a += (1 - a) * 0.5;
      const right = L.ANSWER[q], removed = (used && used.removed) || [];
      const wrong = ["a", "b", "c", "d"].filter(l => l !== right && !removed.includes(l));
      return Math.random() < a || !wrong.length ? right : pick(wrong);
    }
    function botThink(pid) {
      const st = B[pid], v = st && st.v, P = H && H.players[pid];
      if (!v || !P || !P.bot || H.phase !== "play" || v.phase !== "play") return;
      const once = (key, ms, fn) => { if (st.done[key]) return; st.done[key] = true; setTimeout(() => { if (H && H.phase === "play" && H.players[pid]) fn(); }, ms); };
      // filons of the others: sign up, load, answer
      (v.filons || []).forEach(f => {
        if (f.stage === "choose" && f.joined == null) once("fj" + f.id, (1500 + Math.random() * 5000) * BOTF, () => botSend(pid, { t: "fjoin", id: f.id, yes: Math.random() < 0.4 + P.bot.p / 2 }));
        if (f.joined === true && f.stage !== "choose" && !f.loaded) once("fl" + f.id, 400 * BOTF, () => botSend(pid, { t: "floaded", id: f.id }));
        if (f.joined === true && f.stage === "play" && f.loaded && !f.tried) {
          const hf = (H.filons || {})[f.id];
          if (hf) once("ft" + f.id, thinkMs(botAcc(P, hf.q), FTIME) * 0.7, () => botSend(pid, { t: "ftry", id: f.id, l: botChoice(hf.q, botAcc(P, hf.q), null) }));
        }
      });
      const q = v.q;
      if (q) {
        const cur = P.cur;
        if (!cur || cur.id !== q.id) return;
        if (q.kind === "filon" && q.fstage !== "play") { if (q.fstage === "load") once("own" + q.id, 400 * BOTF, () => botSend(pid, { t: "floaded", id: q.fid })); return; }
        const a = botAcc(P, cur.q, q.kind);
        const ms = thinkMs(a, q.time);
        // objects: more often on events; the pioche when it feels sure, else the tamis or the lampe
        const inv = P.inv || [];
        if (!q.used && inv.length && Math.random() < (q.kind === "normal" ? 0.3 : 0.6)) {
          const has = k => inv.findIndex(it => it.t === k);
          const i = a >= 0.7 && has("pioche") >= 0 ? has("pioche") : has("tamis") >= 0 ? has("tamis") : has("lampe") >= 0 ? has("lampe") : -1;
          if (i >= 0) once("use" + q.id, ms * 0.4, () => botSend(pid, { t: "use", id: q.id, i }));
        }
        // a weak bot sometimes lets the time run out
        const late = a < 0.5 && Math.random() < 0.06;
        // castagne: a reaction time after the answers appear, shorter for a strong bot
        const react = q.kind === "duel" ? Math.min((q.time - 2) * 1000, (1500 + (1 - a) * 14000) * (0.7 + Math.random() * 0.6)) : 0;
        const at = late ? q.time * 1000 * BOTF : q.kind === "duel" ? (DREAD * 1000 + react) * BOTF : ms;
        once("ans" + q.id, at, () => {
          const c2 = H.players[pid].cur;
          if (!c2 || c2.id !== q.id) return;
          botSend(pid, { t: "ans", id: q.id, l: late ? null : botChoice(c2.q, a, c2.used), ms: q.kind === "duel" && !late ? Math.round(react) : null });
        });
        return;
      }
      if (v.done) return;
      // a result on screen, or the very start: next question after a short pause
      const key = "nx" + (v.res ? v.res.qid : "start");
      once(key, (v.res ? 1500 + Math.random() * 2500 : 500 + Math.random() * 1500) * BOTF, () => botSend(pid, { t: "next" }));
    }
    // the player of this device talks to the game directly
    function connectLocal() {
      const c = { cid: "local", open: true, _pid: null, send: m => setTimeout(() => Student.recvLocal(m), 0) };
      fconns.local = c;
      Student.joinLocal(H.selfName, m => setTimeout(() => { if (H) { try { onMsg(c, m); } catch (e) { console.error(e); } } }, 0));
    }
    function init() {
      mode = "host"; selfPlay = false; solo = noServer();
      try { history.replaceState(null, "", location.pathname + "?exp" + extraQS()); } catch (e) {}
      const old = store.get(KEY);
      if (!solo && old && old.phase !== "end" && old.code && Object.keys(old.players || {}).length) {
        app.innerHTML = header("Expédition") + `<section class="panel joinbox"><h2>Partie en cours</h2>
          <p>Une partie (code <strong>${esc(old.code)}</strong>, ${Object.keys(old.players).length} joueur${Object.keys(old.players).length > 1 ? "s" : ""}) n'est pas terminée.</p>
          <button class="primary" id="resume">Reprendre cette partie</button>
          <button class="ghost" id="fresh">Nouvelle partie</button></section>` + credit;
        $("#resume").onclick = () => { H = old; L = level(H.level); selfPlay = !!H.selfPlay; players().forEach(p => { p.online = !!p.bot; if (p.bot) botConn(p.pid); }); connect(); };
        $("#fresh").onclick = () => { store.del(KEY); newGame(); };
        return;
      }
      newGame();
    }
    function newCode() { const A = "23456789ABCDEFGHJKMNPQRSTUVWXYZ"; return Array.from({ length: 5 }, () => A[Math.floor(Math.random() * A.length)]).join(""); }
    function newGame() {
      detach(true);
      conns = {};
      const ex = store.get("ruee-exp"); store.del("ruee-exp");
      if (ex && ex.level && (D.LEVELS[ex.level] || isMix(ex.level))) H = Object.assign({}, H || {}, { level: ex.level, nQ: ex.nQ, subs: ex.subs, lastLv: ex.lastLv, exThemes: ex.themes });
      H = { code: newCode(), level: (H && H.level) || "5e", nQ: (H && H.nQ) || 20, series: (H && H.series) || "A", themes: null, subs: H && H.subs, lastLv: H && H.lastLv, phase: "lobby", players: {}, links: {}, feed: [], seq: 0, cids: {},
        selfPlay: false, selfName: null, solo, nBots: 0, botLvl: (H && H.botLvl) || 2 };
      selfJoined = false;
      L = level(H.level);
      H.themes = Object.fromEntries(L.themes.map(t => [t.id, ex && ex.themes && ex.themes[t.id] !== undefined ? !!ex.themes[t.id] : true]));
      save();
      Object.keys(B).forEach(k => delete B[k]);
      if (H.solo) { render(); return; }
      if (!fbase()) { connect(); return; }
      // old games (more than a day) are removed from the base
      fbase().ref("games").orderByChild("createdAt").endAt(Date.now() - 864e5).once("value")
        .then(snap => snap.forEach(c => { c.ref.remove(); })).catch(() => {});
      // a new game takes a code that nobody uses
      const pickFree = n => gref(H.code).child("host").once("value").then(snap => {
        if (snap.exists() && n < 5) { H.code = newCode(); save(); return pickFree(n + 1); }
      });
      statusText = "Connexion au serveur…"; render();
      clearTimeout(blockT);
      blockT = setTimeout(() => { if (!fbOnline) setStatus(HBLOCKED); }, 15000);
      fbase().ref(".info/connected").on("value", snap => { if (snap.val()) clearTimeout(blockT); });
      pickFree(0).then(() => gref(H.code).child("createdAt").set(TS())).then(connect)
        .catch(() => { statusText = "Connexion impossible : le réseau bloque peut-être le jeu (essayez la 4G). Nouvelle tentative…"; render(); setTimeout(connect, 4000); });
    }

    function setStatus(t) { statusText = t; const el = $("#hstatus"); if (el) { el.textContent = t; el.hidden = !t; } }
    let gameRef = null, fconns = {}, watching = false, fbOnline = false, blockT = null;
    const HBLOCKED = "Connexion impossible au serveur du jeu : le réseau bloque peut-être le jeu (essayez la 4G). Le jeu au tableau fonctionne, lui.";
    function detach(removeData) {
      const g = gameRef; gameRef = null; fconns = {};
      if (!g) return;
      try { g.child("up").off(); g.child("peers").off(); g.child("host").onDisconnect().cancel && g.child("host").onDisconnect().cancel(); } catch (e) {}
      (removeData ? g.remove() : g.child("host").remove()).catch(() => {});
    }
    function announceHost() {
      if (!gameRef) return;
      gameRef.child("host").set({ on: true, at: TS() }).catch(() => {});
      gameRef.child("host").onDisconnect().remove();
    }
    function connect() {
      if (!fbase()) { statusText = "La connexion n'a pas pu se charger : vérifiez internet puis rechargez la page."; render(); return; }
      if (gameRef) { try { gameRef.child("up").off(); gameRef.child("peers").off(); } catch (e) {} }
      fconns = {};
      const g = gameRef = gref(H.code);
      const live = () => gameRef === g;
      if (!watching) {
        watching = true;
        fbase().ref(".info/connected").on("value", snap => {
          fbOnline = !!snap.val();
          if (fbOnline) { clearTimeout(blockT); if (gameRef) announceHost(); setStatus(""); }
          else if (gameRef) setStatus("Connexion au serveur perdue, reconnexion…");
        });
      }
      announceHost();
      // messages from the phones
      g.child("up").on("child_added", snap => {
        if (!live()) return;
        const v = snap.val(); snap.ref.remove();
        const m = dec(v), c = v && connFor(v.c);
        if (m && c) { try { onMsg(c, m); } catch (e) { console.error(e); } }
      });
      // phones present / gone
      g.child("peers").on("child_added", snap => { if (live()) connFor(snap.key); });
      g.child("peers").on("child_removed", snap => {
        if (!live()) return;
        const c = fconns[snap.key]; if (!c) return;
        delete fconns[snap.key]; c.open = false;
        const pid = c._pid;
        if (pid && conns[pid] === c) { delete conns[pid]; const p = H.players[pid]; if (p) { p.online = false; save(); render(); } }
      });
      setStatus(fbOnline ? "" : "Connexion au serveur…"); render();
      clearTimeout(blockT);
      if (!fbOnline) blockT = setTimeout(() => { if (!fbOnline) setStatus(HBLOCKED); }, 15000);
      // the creator joins his own game as a player, quietly, like any phone
      if (H.selfPlay && !selfJoined) { selfJoined = true; Student.joinQuiet(H.code, H.selfName || store.get("ruee-name") || "Chercheur"); }
    }
    // one "connection" per phone (cid); a phone already known gets its player back at once
    function connFor(cid) {
      if (!cid || !gameRef) return null;
      let c = fconns[cid];
      if (c) return c;
      const g = gameRef;
      c = fconns[cid] = { cid, open: true, _pid: null, send: m => { g.child("down/" + cid).push(enc(m)); }, close() { this.open = false; } };
      const pid = (H.cids || {})[cid];
      if (pid && H.players[pid]) { c._pid = pid; conns[pid] = c; H.players[pid].online = true; save(); push(pid); render(); }
      return c;
    }
    function send(pid, m) { const c = conns[pid]; if (c && c.open) { try { c.send(m); } catch (e) {} } }
    function toast(pid, text) { send(pid, { t: "toast", text }); }

    function viewOf(p) {
      const v = { t: "view", phase: H.phase, code: H.code, img: L.img, sub: L.sub,
        me: { pid: p.pid, name: p.name, color: p.color, score: p.score, arrive: p.arrive || 0, rank: rankOf(p), n: players().length, k: p.k, N: nOf(p) },
        q: null, res: p.res, done: false, started: p.k > 0 || !!p.cur || !!p.res };
      if (H.phase === "lobby") v.setup = { level: H.level, subs: H.subs || subsOfKey(H.level), themes: H.themes, nQ: H.nQ };
      v.me.inv = p.inv || [];
      if (p.cur) v.q = { id: p.cur.id, n: p.cur.q, kind: p.cur.kind, time: p.cur.time, partner: p.cur.partner || null, th: p.cur.thLabel || null, victim: p.cur.victimName || null, num: p.cur.num || null, stake: p.cur.stake, used: p.cur.used || null };
      v.done = H.phase === "play" && !p.cur && !p.pending && p.k >= nOf(p);
      // filons of the other players: sign up, wait for everybody to load, then answer together
      v.filons = H.phase !== "play" ? [] : Object.values(H.filons || {}).filter(f => f.open && f.a !== p.pid && H.players[f.a])
        .map(f => ({ id: f.id, from: H.players[f.a].name, stage: f.stage, left: Math.max(0, f.until - Date.now()),
          joined: f.joins[p.pid], loaded: !!f.loaded[p.pid], tried: f.tries[p.pid] !== undefined,
          n: f.stage !== "choose" && f.joins[p.pid] === true ? f.q : null, ...filonCounts(f) }));
      if (p.cur && p.cur.kind === "filon" && H.filons && H.filons[p.cur.filon]) {
        const f = H.filons[p.cur.filon];
        Object.assign(v.q, { fid: f.id, fstage: f.stage, fleft: Math.max(0, f.until - Date.now()), ...filonCounts(f) });
      }
      if (H.phase === "end") v.ranking = sorted().map(o => ({ name: o.name, color: o.color, score: o.score, rank: rankOf(o) }));
      return v;
    }
    function push(pid) { const p = H.players[pid]; if (p) send(pid, viewOf(p)); }
    function pushAll() { players().forEach(p => push(p.pid)); }
    function feed(text, kind) { H.feed.unshift({ text, kind: kind || "" }); H.feed.length = Math.min(H.feed.length, 40); }

    function onMsg(c, m) {
      if (!m || typeof m !== "object") return;
      if (m.t === "hello") {
        let p = m.pid && H.players[m.pid];
        if (!p) {
          if (H.phase === "end") { c.send({ t: "view", phase: "end", sub: L.sub, me: null, ranking: sorted().map(o => ({ name: o.name, color: o.color, score: o.score, rank: rankOf(o) })) }); return; }
          let name = String(m.name || "").replace(/\s+/g, " ").trim().slice(0, 18) || "Chercheur";
          const taken = new Set(players().map(o => o.name.toLowerCase()));
          const base = name; let i = 2;
          while (taken.has(name.toLowerCase())) name = base + " " + i++;
          H.seq++;
          const pid = "p" + H.seq + newId();
          p = H.players[pid] = { pid, name, color: H.solo ? PCOL[0] : PCOL[(H.seq - 1) % PCOL.length], join: H.seq, score: 0, ok: 0, tot: 0, ch: 0, vols: 0, duels: 0, saves: 0,
            k: 0, deck: H.phase === "play" ? makeDeck() : [], arrive: 0, solved: [], failed: [], cur: null, res: null, pending: null, online: true, inv: H.phase === "play" ? [newItem()] : [] };
          if (H.phase === "play") feed(`${name} rejoint la partie.`);
        }
        if (conns[p.pid] && conns[p.pid] !== c) { try { conns[p.pid].close(); } catch (e) {} }
        c._pid = p.pid; conns[p.pid] = c; p.online = true;
        if (c.cid) (H.cids = H.cids || {})[c.cid] = p.pid;
        save(); push(p.pid); render();
        return;
      }
      const p = c._pid && H.players[c._pid];
      if (!p) return;
      if (m.t === "use") { // one item per question, checked here
        const c = p.cur, it = (p.inv || [])[m.i];
        if (c && c.id === m.id && !c.used && it) {
          c.used = { t: it.t };
          if (it.t === "lampe") c.used.hint = L.HINT_OF[c.q] || "";
          if (it.t === "tamis") c.used.removed = shuffle(["a", "b", "c", "d"].filter(x => x !== L.ANSWER[c.q])).slice(0, 2);
          it.u--; if (!it.u) p.inv.splice(m.i, 1);
          save(); render();
        }
        push(p.pid); return;
      }
      if (m.t === "fjoin") {
        const f = (H.filons || {})[m.id];
        if (f && f.open && f.stage === "choose" && f.a !== p.pid && f.joins[p.pid] === undefined) {
          f.joins[p.pid] = !!m.yes; save(); filonTick();
        }
        pushAll(); render(); return;
      }
      if (m.t === "floaded") {
        const f = (H.filons || {})[m.id];
        if (f && f.open && (f.a === p.pid || f.joins[p.pid] === true) && !f.loaded[p.pid]) { f.loaded[p.pid] = true; save(); filonTick(); pushAll(); }
        return;
      }
      if (m.t === "ftry") {
        const f = (H.filons || {})[m.id];
        if (f && f.open && f.stage === "play" && f.joins[p.pid] === true && f.loaded[p.pid] && f.a !== p.pid && f.tries[p.pid] === undefined) {
          f.tries[p.pid] = ["a", "b", "c", "d"].includes(m.l) ? m.l : null;
          save();
        }
        push(p.pid); render();
      }
      else if (m.t === "next") nextFor(p);
      else if (m.t === "ans") answerFor(p, m.id, m.l, m.ms);
    }

    /* ----- questions ----- */
    function pool() {
      const inS = n => L.inAB(n) && (H.series === "AB" || (H.series === "B" ? L.isB(n) : !L.isB(n))); // normal questions: series A and B
      return L.qs.filter(([n, th]) => H.themes[th] && inS(n)).map(x => x[0]);
    }
    function makeDeck() { return balancedDeck(pool(), H.nQ); }
    const solvedIn = (o, th) => [...new Set(o.solved)].filter(n => L.THEME_OF[n] === th);
    // missed questions whose exercise was never solved since, in any series
    const missedOf = o => { const sv = new Set(o.solved.map(L.base)); return [...new Set(o.failed)].filter(n => !sv.has(L.base(n))); };
    const seenOf = o => new Set([...o.deck, ...o.solved, ...o.failed, ...(o.cur ? [o.cur.q] : []), ...(o.pending ? [o.pending.q] : [])]);
    // a partner must still have questions to ask for, so that the pending one is served
    // a partner must not have been picked for one of his last 2 questions (no flood of extra questions)
    // a player who has finished can still be called for every castagne or sauvetage (one waits while another is played)
    const canPartner = (o, p) => o !== p && !o.pending && o.online && (o.k >= nOf(o) || o.partnerAt == null || o.k - o.partnerAt >= 2);
    // a finished player gets the event at once; the others at their next question
    function servePending(o) {
      if (o.k >= nOf(o) && !o.cur && !o.res) nextFor(o);
    }
    const whenTxt = o => o.k >= nOf(o) ? "Il arrive tout de suite !" : "Il arrive à ta prochaine question.";
    function filonChance(p) {
      const n = players().length;
      if (n === 1) return 1 / 8;
      const above = players().filter(o => o.score > p.score).length;
      return 0.25 * above / (n - 1);
    }
    function leaderFor(p) {
      const order = sorted();
      if (order.length < 2) return null;
      const first = order[0];
      if (first.score - order[1].score < 2 || first === p) return null;
      return first;
    }
    function makeDuel(p, cur) {
      // a random question of the game's themes, the same for both, with values neither has seen
      const opts = players().filter(o => canPartner(o, p)), all = pool();
      if (!opts.length || !all.length) return false;
      const o = pick(opts);
      const dq = L.twin(pick(all), new Set([...seenOf(p), ...seenOf(o)])), th = L.THEME_OF[dq];
      const lid = newId(), thLabel = (L.themes.find(t => t.id === th) || {}).label || "";
      H.links[lid] = { id: lid, type: "duel", a: p.pid, b: o.pid, ra: null, rb: null, done: false };
      Object.assign(cur, { q: dq, kind: "duel", time: DTIME, stake: 2, link: lid, partner: o.name, thLabel });
      o.partnerAt = o.k; o.partnerTs = Date.now();
      o.pending = { q: dq, kind: "duel", time: DTIME, stake: 2, link: lid, partner: p.name, thLabel, extra: true };
      feed(`Castagne : ${p.name} défie ${o.name} (${thLabel}).`, "duel");
      toast(o.pid, `${p.name} te défie en castagne ! ${whenTxt(o).replace("Il", "Elle")}`);
      setTimeout(() => servePending(o), 0);
      return true;
    }
    function makeRescue(p, cur) {
      const mine = missedOf(p);
      if (!mine.length) return false;
      const partners = players().filter(o => canPartner(o, p) && missedOf(o).length);
      if (!partners.length) return false;
      const o = pick(partners), lid = newId();
      H.links[lid] = { id: lid, type: "rescue", a: p.pid, b: o.pid, ra: null, rb: null, done: false };
      Object.assign(cur, { q: L.twin(pick(mine), seenOf(p)), kind: "rescue", time: RTIME, stake: 2, link: lid, partner: o.name });
      o.partnerAt = o.k; o.partnerTs = Date.now();
      o.pending = { q: L.twin(pick(missedOf(o)), seenOf(o)), kind: "rescue", time: RTIME, stake: 2, link: lid, partner: p.name, extra: true };
      feed(`Sauvetage : ${p.name} et ${o.name} font équipe.`, "rescue");
      toast(o.pid, `Sauvetage avec ${p.name} ! ${whenTxt(o)}`);
      setTimeout(() => servePending(o), 0);
      return true;
    }
    function makeFilon(p, cur) {
      const missed = missedOf(p);
      let q;
      if (missed.length) q = L.twin(pick(missed), seenOf(p));
      else { const used = new Set(p.deck); const pl = pool().filter(n => !used.has(n)); q = pl.length ? pick(pl) : cur.q; }
      const fid = newId();
      H.filons = H.filons || {};
      H.filons[fid] = { id: fid, a: p.pid, q, tries: {}, open: true, stage: "choose", joins: {}, loaded: {}, until: Date.now() + F_CHOOSE };
      Object.assign(cur, { q, kind: "filon", time: FTIME, stake: 4, filon: fid });
    }

    function nextFor(p) {
      if (H.phase !== "play" || p.cur) { push(p.pid); return; }
      p.res = null;
      if (p.pending) {
        p.cur = Object.assign(p.pending, { id: newId() }); p.pending = null;
        save(); push(p.pid); render(); return;
      }
      if (p.k >= nOf(p)) {
        // arrival bonus: 3 nuggets for the first to finish their questions, 2 for the second, 1 for the third
        if (!p.arrive) {
          p.arrive = H.arrivals = (H.arrivals || 0) + 1;
          const b = [3, 2, 1][p.arrive - 1] || 0;
          if (b) {
            p.score += b;
            feed(`${p.name} finit ${p.arrive === 1 ? "1er" : p.arrive + "e"} : +${b} pépite${b > 1 ? "s" : ""} de bonus d'arrivée.`, "filon");
            save(); pushAll(); render(); checkAllDone(); return;
          }
        }
        push(p.pid); render(); checkAllDone(); return;
      }
      const k = p.k++;
      const cur = { id: newId(), q: p.deck[k], kind: "normal", time: QTIME, stake: 1, num: k + 1 };
      const n = players().length, f = Math.min(1, 4 / n); // big classes: thefts and filons stay as frequent as with 4 players
      let done = false;
      if (n > 1 && k >= 2) {
        const u = Math.random(), pr = f / 5;
        // same rates as the board game: chapardage 1/5, castagne 1/3, sauvetage 1/3
        const want = u < pr ? "raid" : u < pr + 1 / 3 ? "duel" : u < pr + 2 / 3 ? "rescue" : null;
        // the drawn event first; if it cannot happen (no leader, no partner yet…), one of the others
        const tryEv = ev => {
          if (ev === "raid") {
            const v = leaderFor(p);
            if (v) { Object.assign(cur, { kind: "raid", time: ETIME, victim: v.pid, victimName: v.name, stake: Math.min(3, v.score) }); return true; }
            return false;
          }
          if (k < 3) return false;
          return ev === "duel" ? makeDuel(p, cur) : makeRescue(p, cur);
        };
        if (want) for (const ev of [want, ...shuffle(["raid", "duel", "rescue"].filter(x => x !== want))]) if ((done = tryEv(ev))) break;
      }
      if (!done && k >= 2 && (window.__forceFilon || Math.random() < filonChance(p) * (n > 1 ? f : 1))) { window.__forceFilon = false; makeFilon(p, cur); }
      if (cur.kind === "raid") feed(`${p.name} tente un chapardage sur ${cur.victimName}…`, "raid");
      if (cur.kind === "filon") feed(`${p.name} a trouvé un filon !`, "filon");
      p.cur = cur;
      save(); if (cur.kind === "filon") pushAll(); else push(p.pid); render();
    }

    function answerFor(p, id, l, ms) {
      const c = p.cur;
      if (!c || c.id !== id) { push(p.pid); return; }
      if (c.kind === "filon" && H.filons && H.filons[c.filon] && H.filons[c.filon].stage !== "play") { push(p.pid); return; }
      p.cur = null;
      l = ["a", "b", "c", "d"].includes(l) ? l : null;
      const right = L.ANSWER[c.q], ok = l === right;
      p.tot++;
      if (ok) { p.ok++; p.solved.push(c.q); } else p.failed.push(c.q);
      const R = right.toUpperCase();
      const pick50 = !!(c.used && c.used.t === "pioche");
      let text, wait = false, good = ok, changed = false;
      if (c.kind === "filon") {
        const winners = closeFilon(c.filon, ok);
        changed = true;
        if (ok) {
          const g = pick50 ? boost(4) : 4;
          p.score += g; p.ch++;
          feed(`Filon exploité par ${p.name} : +${g} pépites${winners.length ? `, et +1 pour ${winners.join(", ")}` : ""} !`, "filon");
          text = `Filon exploité ! +${g} pépites${pick50 ? " (pioche)" : ""}.` + (winners.length ? ` ${winners.length} chercheur${winners.length > 1 ? "s ont" : " a"} aussi trouvé : +1 pépite chacun.` : "");
        } else {
          feed(`${p.name} a raté son filon.`, "filon");
          text = (l ? "Raté ! " : "Temps écoulé ! ") + `Le filon t'échappe. La bonne réponse était ${R}.`;
        }
      } else if (c.kind === "raid") {
        const v = H.players[c.victim];
        if (ok && v) {
          let k = Math.min(3, v.score); if (pick50) k = Math.min(v.score, boost(k));
          v.score -= k; p.score += k; p.vols++; changed = true;
          const st = stealItem(v, p);
          toast(v.pid, `${p.name} t'a chapardé ${k} pépite${k > 1 ? "s" : ""}${st ? ` et ${ton(st)}` : ""} !`);
          feed(`${p.name} chaparde ${k} pépite${k > 1 ? "s" : ""}${st ? ` et ${unN(st)}` : ""} à ${v.name}.`, "raid");
          text = `Coup réussi ! Tu chapardes ${k} pépite${k > 1 ? "s" : ""} à ${v.name}${st ? `, et aussi ${son(st)}` : ""}.`;
        } else if (v && p.score > 0) {
          p.score -= 1; v.score += 1; changed = true;
          toast(v.pid, `${p.name} a raté son chapardage : il te paie 1 pépite d'amende.`);
          feed(`Le shérif veille : ${p.name} paie 1 pépite d'amende à ${v.name}.`, "raid");
          text = `Pris la main dans le sac ! La bonne réponse était ${R}. Tu paies 1 pépite d'amende à ${v.name}.`;
        } else text = `Pris la main dans le sac ! La bonne réponse était ${R}. Tu n'as pas de pépite pour payer l'amende.`;
      } else if (c.kind === "duel" || c.kind === "rescue") {
        const lk = H.links[c.link];
        if (lk && !lk.done) {
          // castagne: the answer time counts from the moment the answer buttons appear
          const t = c.kind === "duel" && l && Number.isFinite(+ms) ? Math.max(0, Math.min(DTIME * 1000, +ms)) : DTIME * 1000;
          if (lk.a === p.pid) lk.ra = { ok, pioche: pick50, ms: t }; else lk.rb = { ok, pioche: pick50, ms: t };
          text = (ok ? (c.kind === "duel" ? `Bonne réponse en ${secs(t)} ! ` : "Bonne réponse ! ") : l ? `Raté ! La bonne réponse était ${R}. ` : `Temps écoulé ! La bonne réponse était ${R}. `) +
            `Le résultat ${c.kind === "duel" ? "de la castagne" : "du sauvetage"} arrive quand ${c.partner} aura répondu.`;
          wait = true;
        } else text = ok ? "Bonne réponse !" : `La bonne réponse était ${R}.`;
      } else {
        const g = pick50 ? boost(1) : 1;
        if (ok) { p.score += g; changed = true; }
        text = ok ? `Bien joué ! +${g} pépite${g > 1 ? "s" : ""}${pick50 ? " (pioche)" : ""}.` : l ? `Raté ! La bonne réponse était ${R}.` : `Temps écoulé ! La bonne réponse était ${R}.`;
      }
      p.res = { qid: c.id, n: c.q, kind: c.kind, choice: l, right, ok: good, text, wait, link: c.link || null };
      const lk = c.link && H.links[c.link];
      if (lk && !lk.done && lk.ra && lk.rb) resolveLink(lk);
      save();
      if (changed || (lk && lk.done)) pushAll(); else push(p.pid);
      render(); checkAllDone();
    }

    // filon stages: "choose" (15 s to sign up) -> "load" (everybody loads the question, hidden) -> "play" (shown to all at once)
    const filonNeed = f => [f.a, ...Object.keys(f.joins).filter(pid => f.joins[pid] === true && H.players[pid] && H.players[pid].online)];
    function filonCounts(f) {
      const need = f.stage === "choose" ? [] : filonNeed(f);
      return { nPart: Object.values(f.joins).filter(x => x === true).length, nNeed: need.length, nReady: need.filter(pid => f.loaded[pid]).length };
    }
    function filonTick() {
      if (!H || H.phase !== "play") return;
      let changed = false;
      Object.values(H.filons || {}).forEach(f => {
        if (!f.open) return;
        if (f.stage === "choose") {
          const others = players().filter(o => o.pid !== f.a && o.online);
          if (Date.now() >= f.until || others.every(o => f.joins[o.pid] !== undefined)) {
            f.stage = "load"; f.until = Date.now() + F_LOAD; changed = true;
            const names = Object.keys(f.joins).filter(pid => f.joins[pid] === true).map(pid => H.players[pid] && H.players[pid].name).filter(Boolean);
            const A = H.players[f.a];
            if (A) feed(names.length ? `Filon de ${A.name} : ${names.join(", ")} ${names.length > 1 ? "participent" : "participe"}.` : `Filon de ${A.name} : personne ne participe.`, "filon");
          }
        }
        if (f.stage === "load") {
          const need = filonNeed(f);
          if (need.every(pid => f.loaded[pid]) || Date.now() >= f.until) {
            f.stage = "play"; changed = true;
            need.forEach(pid => { if (!f.loaded[pid] && pid !== f.a) { f.joins[pid] = false; toast(pid, "La question du filon n'a pas pu se charger à temps : tu ne participes pas à ce filon."); } });
          }
        }
      });
      if (changed) { save(); pushAll(); render(); }
    }
    setInterval(filonTick, 500);

    // close a filon: the others who found the answer get 1 nugget, only if the owner found it too
    function closeFilon(fid, ownerOk) {
      const f = (H.filons || {})[fid], winners = [];
      if (!f || !f.open) return winners;
      f.open = false;
      const A = H.players[f.a], right = L.ANSWER[f.q], R = right.toUpperCase(), who = A ? A.name : "le joueur du filon";
      Object.entries(f.tries).forEach(([pid, l]) => {
        const o = H.players[pid]; if (!o) return;
        const okO = l === right;
        if (okO && ownerOk) { o.score += 1; o.fa = (o.fa || 0) + 1; winners.push(o.name); toast(pid, `Filon de ${who} : vous avez trouvé tous les deux, +1 pépite !`); }
        else if (okO) toast(pid, `Filon de ${who} : tu avais trouvé (${R}), mais ${who} s'est trompé. Pas de pépite.`);
        else toast(pid, `Filon de ${who} : raté, la bonne réponse était ${R}. Pas de pépite.`);
      });
      return winners;
    }

    const secs = ms => (ms / 1000).toFixed(1).replace(".", ",") + " s";
    function resolveLink(lk) {
      lk.done = true;
      const A = H.players[lk.a], B = H.players[lk.b];
      if (!A || !B) return;
      const a = !!(lk.ra && lk.ra.ok), b = !!(lk.rb && lk.rb.ok);
      let ga, gb, ta, tb;
      if (lk.type === "duel") {
        // the fastest right answer wins; both wrong: both lose
        const ma = lk.ra.ms, mb = lk.rb.ms;
        if (a && b) { if (ma < mb) { ga = 2; gb = 0; } else if (mb < ma) { ga = 0; gb = 2; } else ga = gb = 1; }
        else if (a) { ga = 2; gb = 0; } else if (b) { ga = 0; gb = 2; } else ga = gb = 0;
        if (ga > gb) A.duels++; if (gb > ga) B.duels++;
        const msg = (g, og, other, me, ot) => g > og ? `Castagne gagnée contre ${other} : +${g} pépites !${a && b ? ` Tu as été le plus rapide (${secs(me)} contre ${secs(ot)}).` : ""}`
          : g === og ? (g ? `Castagne contre ${other} : exactement le même temps, +1 pépite chacun.` : `Castagne contre ${other} : vous avez faux tous les deux, vous perdez tous les deux.`)
          : a && b ? `Castagne perdue : ${other} a répondu juste plus vite que toi (${secs(ot)} contre ${secs(me)}).` : `Castagne perdue contre ${other}.`;
        ta = msg(ga, gb, B.name, ma, mb); tb = msg(gb, ga, A.name, mb, ma);
        feed(ga > gb ? `${A.name} gagne la castagne contre ${B.name}.` : gb > ga ? `${B.name} gagne la castagne contre ${A.name}.` : ga ? `Castagne ${A.name} – ${B.name} : même temps, +1 chacun.` : `Castagne ${A.name} – ${B.name} : les deux ont faux.`, "duel");
      } else {
        const nOk = (a ? 1 : 0) + (b ? 1 : 0);
        ga = gb = nOk;
        if (nOk) { A.saves++; B.saves++; }
        const t = nOk === 2 ? "deux bonnes réponses, +2 pépites chacun !" : nOk === 1 ? "une bonne réponse, +1 pépite chacun." : "aucune bonne réponse, pas de pépite.";
        ta = `Sauvetage avec ${B.name} : ${t}`; tb = `Sauvetage avec ${A.name} : ${t}`;
        feed(`Sauvetage ${A.name} – ${B.name} : ${t}`, "rescue");
      }
      // pickaxe: +50 % on one's own gain; items: found in a successful rescue, stolen by the winner of a castagne
      const pa = lk.ra && lk.ra.pioche && ga ? boost(ga) - ga : 0, pb = lk.rb && lk.rb.pioche && gb ? boost(gb) - gb : 0;
      ga += pa; gb += pb;
      if (pa) ta += ` Pioche : +${pa} de plus.`;
      if (pb) tb += ` Pioche : +${pb} de plus.`;
      if (lk.type === "rescue") {
        [[A, ga, "a"], [B, gb, "b"]].forEach(([P, g, side]) => {
          if (g > 0 && ((a && b) || Math.random() < 0.5)) { // both right: an item each for sure
            const it = giveItem(P), t = ` Tu trouves ${un(it)} !`;
            if (side === "a") ta += t; else tb += t;
            feed(`${P.name} trouve ${unN(it)}.`, "rescue");
          }
        });
      } else if (ga !== gb) {
        const [W, Lo, sw] = ga > gb ? [A, B, "a"] : [B, A, "b"], st = stealItem(Lo, W);
        if (st) {
          if (sw === "a") { ta += ` Tu lui voles ${son(st)} !`; tb += ` Il te vole ${ton(st)} !`; }
          else { tb += ` Tu lui voles ${son(st)} !`; ta += ` Il te vole ${ton(st)} !`; }
          feed(`${W.name} vole ${unN(st)} à ${Lo.name}.`, "duel");
        }
      }
      A.score += ga; B.score += gb;
      [[A, ta], [B, tb]].forEach(([P, t]) => {
        if (P.res && P.res.link === lk.id) {
          P.res.wait = false;
          P.res.text = P.res.text.replace(/Le résultat .*$/, "") + t;
        } else toast(P.pid, t);
      });
    }

    function giveItem(P) { const it = newItem(); (P.inv = P.inv || []).push(it); return it; }
    function stealItem(from, to) {
      if (!from.inv || !from.inv.length) return null;
      const it = from.inv.splice(Math.floor(Math.random() * from.inv.length), 1)[0];
      (to.inv = to.inv || []).push(it); return it;
    }
    function allDone() { return players().length > 0 && players().every(p => !p.cur && !p.pending && p.k >= nOf(p)); }
    function checkAllDone() {
      if (H.phase === "play" && allDone() && !H.allDoneSaid) { H.allDoneSaid = true; feed("Tous les chercheurs ont fini leurs questions !"); setTimeout(() => { if (H.phase === "play" && allDone()) endGame(); }, 1500); }
    }
    function startGame() {
      H.series = "AB";
      const err = $("#herr");
      if (!pool().length) { if (err) err.textContent = "Coche au moins un niveau et un thème."; return; }
      if (!players().length) { if (err) err.textContent = "Attends qu'au moins un prospecteur ait rejoint l'expédition."; return; }
      if (H.solo && !players().some(p => !p.bot)) { if (err) err.textContent = "Clique sur « Jouer » pour rejoindre l'expédition."; return; }
      H.phase = "play";
      players().forEach(p => Object.assign(p, { deck: makeDeck(), k: 0, score: 0, ok: 0, tot: 0, ch: 0, fa: 0, vols: 0, duels: 0, saves: 0, arrive: 0, solved: [], failed: [], cur: null, res: null, pending: null, partnerAt: null, inv: [newItem()] })); // everybody starts with one item
      H.links = {}; H.filons = {}; H.feed = []; H.allDoneSaid = false; H.arrivals = 0;
      Object.keys(B).forEach(k => delete B[k]);
      players().forEach(p => { if (p.bot) p.bot.th = Object.fromEntries(L.themes.map(t => [t.id, (Math.random() * 2 - 1) * 0.08])); }); // every bot has stronger and weaker themes
      if (DEV || params.get("objets") === "1") players().forEach(p => { p.inv = [{ t: "lampe", u: 1 }, { t: "pioche", u: 1 }, { t: "tamis", u: 1 }]; }); // test switch
      feed("La partie commence !");
      save(); pushAll(); render();
    }
    function endGame() {
      Object.values(H.links).forEach(lk => { if (!lk.done) { lk.ra = lk.ra || { ok: false }; lk.rb = lk.rb || { ok: false }; resolveLink(lk); } });
      Object.keys(H.filons || {}).forEach(fid => closeFilon(fid, false));
      players().forEach(p => { p.cur = null; p.pending = null; });
      H.phase = "end";
      save(); pushAll(); render();
    }

    /* ----- views ----- */
    function render() {
      clearTimeout(renderT);
      renderT = setTimeout(draw, 60); // many messages can arrive together: draw once
    }
    function statusHTML() { return `<div class="status" id="hstatus" ${statusText ? "" : "hidden"}>${esc(statusText)}</div>`; }
    function qrHTML() {
      try { const q = qrcode(0, "M"); q.addData(joinURL()); q.make(); return q.createSvgTag({ cellSize: 6, margin: 2, scalable: true, alt: "QR code pour rejoindre la partie" }); }
      catch (e) { return ""; }
    }
    function draw() {
      if (!H) return;
      if (H.selfPlay && H.phase !== "lobby") return; // the creator now sees his player's screen
      if (H.phase === "lobby") drawLobby();
      else if (H.phase === "play") drawLive();
      else drawEnd();
    }
    // the creator joins as a player
    let askName = false;
    function playSelf(n) {
      n = String(n || "").replace(/\s+/g, " ").trim().slice(0, 18);
      if (!n) return false;
      store.set("ruee-name", n); askName = false;
      H.selfPlay = selfPlay = true; H.selfName = n; save();
      if (H.solo) connectLocal();
      else if (gameRef && !selfJoined) { selfJoined = true; Student.joinQuiet(H.code, n); }
      render(); return true;
    }
    // same screen: the expedition goes on in the same-screen game, with the same settings
    function toShared() {
      store.set("ruee-exp", { level: H.level, subs: H.subs || subsOfKey(H.level), themes: H.themes, nQ: H.nQ, lastLv: H.lastLv });
      detach(true); store.del(KEY); H = null;
      location.href = "tableau.html?exp" + extraQS().replace(/^&/, "&");
    }
    function drawLobby() {
      const ps = players(), me = H.selfPlay ? ps.find(p => !p.bot && p.name === H.selfName) : null;
      const chip = p => `<span class="chip ${p.online ? "" : "off"}" style="--pc:${p.color}">${esc(p.name)}${p === me ? " (toi)" : ""}${p.bot ? ` <span class="stars">${stars(p.bot.p)}</span><button type="button" class="chipx" data-rm="${p.pid}" aria-label="Retirer ${esc(p.name)}">×</button>` : ""}</span>`;
      app.innerHTML = header(`Expédition · ${esc(L.sub)}`, H.solo ? "" : statusHTML()) + `
        <div class="lobby">
          <section class="panel joinpanel">
            <div class="exphead"><h2>Expédition</h2>
              <button type="button" class="sharebtn" id="hshare" aria-pressed="false" aria-label="Même écran" title="Même écran">${SHARE_ICON}</button></div>
            ${H.solo ? "" : `<div class="qr">${qrHTML()}</div>
            <div class="codebig" aria-label="Code de la partie">${esc(H.code)}</div>
            <div class="url">${esc(location.origin + location.pathname)}</div>`}
            <div class="plist">${ps.map(chip).join("")}</div>
            <div class="prow">
              <button type="button" class="addbtn" id="hadd" aria-label="Ajouter un bot" title="Ajouter un bot" ${H.nBots >= BOT_NAMES.length ? "disabled" : ""}>+</button>
              ${H.selfPlay ? "" : askName ? `<input id="hname" maxlength="18" autocomplete="nickname" placeholder="Ton pseudonyme" value="${esc(store.get("ruee-name") || "")}"><button type="button" class="primary" id="hok">OK</button>`
                : `<button type="button" class="primary blue" id="hplay">Jouer</button>`}
            </div>
            ${H.nBots ? `<label class="f">Bots ${segs("bl", [1, 2, 3, 4], H.botLvl, v => BOT_LV[v].label)}</label>` : ""}
          </section>
          <section class="panel setup1">
            <h2>Préparer l'expédition</h2>
            <label class="f">Questions par joueur ${segs("nq", [10, 20, 40], H.nQ)}</label>
            ${selHTML(H.level, H.subs || subsOfKey(H.level), H.themes)}
            <button class="primary" id="hgo">Lancer l'expédition</button>
            <div class="err" id="herr"></div>
          </section>
        </div>` + credit;
      $("#hshare").onclick = toShared;
      $("#hadd").onclick = () => { if (H.nBots < BOT_NAMES.length) { H.nBots++; rebuildBots(); save(); draw(); } };
      app.querySelectorAll("[data-rm]").forEach(b => { b.onclick = () => { H.nBots = Math.max(0, H.nBots - 1); rebuildBots(); save(); draw(); }; });
      if ($("#hplay")) $("#hplay").onclick = () => { askName = true; draw(); const i = $("#hname"); if (i) { i.focus(); i.select(); } };
      if ($("#hok")) {
        const ok = () => { if (!playSelf($("#hname").value)) $("#hname").focus(); };
        $("#hok").onclick = ok; $("#hname").onkeydown = e => { if (e.key === "Enter") ok(); };
      }
      // ticked themes stay ticked when the choice of levels changes, new themes start ticked
      const setLv = v => {
        if (v === H.level) return;
        const old = {}; Object.entries(H.themes || {}).forEach(([id, on]) => { old[thKey(H.level, id)] = on; });
        H.level = v; L = level(v);
        H.themes = Object.fromEntries(L.themes.map(t => { const o = old[thKey(v, t.id)]; return [t.id, o === undefined ? true : o]; }));
        save(); pushAll(); draw();
      };
      // subjects and levels: each button is ticked or unticked; several levels make one mixed game
      const selKeys = isMix(H.level) ? mixKeys(H.level) : [H.level];
      const subs = H.subs || subsOfKey(H.level);
      // a subject stays ticked without any level: it simply gives no question
      const applySel = (keys, sbs) => {
        H.subs = Object.keys(D.SUBJECTS).filter(x => sbs.includes(x));
        keys = LKEYS.filter(k => keys.includes(k));
        const v = keys.length === 1 ? keys[0] : "mix:" + keys.join(",");
        if (v === H.level) { save(); pushAll(); draw(); } else setLv(v);
      };
      document.querySelectorAll("#mat button").forEach(b => { b.onclick = () => {
        const sb = b.dataset.v;
        if (subs.includes(sb)) applySel(selKeys.filter(k => D.LEVELS[k].subject !== sb), subs.filter(x => x !== sb));
        else applySel([...selKeys, (H.lastLv || {})[sb] || LKEYS.find(k => D.LEVELS[k].subject === sb)], [...subs, sb]);
      }; });
      Object.keys(D.SUBJECTS).forEach(sb => document.querySelectorAll(`#lv-${sb} button`).forEach(b => { b.onclick = () => {
        const k = b.dataset.v;
        H.lastLv = Object.assign({}, H.lastLv, { [sb]: k });
        applySel(selKeys.includes(k) ? selKeys.filter(x => x !== k) : [...selKeys, k], subs);
      }; }));
      bindSeg("nq", v => { H.nQ = +v; save(); pushAll(); draw(); });
      bindSeg("bl", v => { H.botLvl = +v; rebuildBots(); save(); draw(); });
      app.querySelectorAll("[data-th]").forEach(cb => { cb.onchange = () => { H.themes[cb.dataset.th] = cb.checked; save(); pushAll(); }; });
      $("#hgo").onclick = startGame;
    }
    function tagOf(p) {
      if (p.cur && p.cur.kind !== "normal") return `<span class="tag ${p.cur.kind === "filon" ? "filon" : p.cur.kind}">${KIND[p.cur.kind]}</span>`;
      if (!p.online) return `<span class="tag off">Hors ligne</span>`;
      if (!p.cur && !p.pending && p.k >= nOf(p)) return `<span class="tag done">Fini</span>`;
      return "";
    }
    function drawLive() {
      const ps = sorted();
      const box = $("#lbwrap");
      const rows = ps.map(p => `<li class="lbrow" style="--pc:${p.color}">
          <span class="pos">${rankOf(p)}</span>
          <span style="min-width:0"><span class="nm">${esc(p.name)}</span>${tagOf(p)} <span class="invs">${invHTML(p.inv)}</span>
            <span class="prog" aria-label="${Math.min(p.k, nOf(p))} questions sur ${nOf(p)}"><i style="width:${Math.min(100, p.k / nOf(p) * 100)}%"></i></span></span>
          <span class="pts">${p.score} ${NUG}</span></li>`).join("");
      const feedHTML = H.feed.map(f => `<li class="${f.kind}">${esc(f.text)}</li>`).join("");
      if (box && $("#feed")) { // update in place: the projector page does not flicker
        box.innerHTML = rows; $("#feed").innerHTML = feedHTML; setStatus(statusText);
        $("#pcount").textContent = ps.length; return;
      }
      app.innerHTML = header(`Professeur · ${esc(L.sub)}`, `${statusHTML()}<button class="iconbtn" id="hqr">Code : <strong>${esc(H.code)}</strong></button><button class="iconbtn" id="hend">Terminer la partie</button>`) + `
        <div class="live">
          <section class="panel"><h2>Classement <span class="muted" style="font-family:var(--f-body);font-size:16px">· <span id="pcount">${ps.length}</span> chercheurs</span></h2><ol class="lb" id="lbwrap">${rows}</ol></section>
          <section class="panel"><h2>Événements</h2><ul class="feed" id="feed">${feedHTML}</ul></section>
        </div>` + credit;
      $("#hend").onclick = () => { if (confirmEnd()) endGame(); };
      $("#hqr").onclick = () => {
        const ov = document.createElement("div"); ov.className = "overlay";
        ov.innerHTML = `<div class="box"><div class="codebig">${esc(H.code)}</div><div class="qr">${qrHTML()}</div><div class="url">${esc(location.origin + location.pathname)}</div><button class="primary" id="qrclose">Fermer</button></div>`;
        document.body.appendChild(ov); ov.onclick = e => { if (e.target === ov || e.target.id === "qrclose") ov.remove(); };
      };
    }
    let endArmed = 0;
    function confirmEnd() {
      const b = $("#hend");
      if (Date.now() - endArmed < 4000) return true;
      endArmed = Date.now(); if (b) b.textContent = "Confirmer : terminer ?";
      setTimeout(() => { const b2 = $("#hend"); if (b2) b2.textContent = "Terminer la partie"; }, 4000);
      return false;
    }
    function drawEnd() {
      const ps = sorted();
      app.innerHTML = header(`Professeur · ${esc(L.sub)}`) + `
        <section class="panel"><h2>Classement final</h2>
          <div class="podium">${ps.map(p => { const r = rankOf(p); return `<div class="rank ${r === 1 ? "first" : ""}" style="--pc:${p.color}">
            <span class="pos">${r}</span>
            <span style="min-width:0"><div class="nm">${esc(p.name)}</div>
              <div class="det">${p.ok} / ${p.tot} bonnes réponses · ${p.ch} filon${p.ch > 1 ? "s" : ""} exploité${p.ch > 1 ? "s" : ""} · ${p.fa || 0} filon${(p.fa || 0) > 1 ? "s" : ""} partagé${(p.fa || 0) > 1 ? "s" : ""} · ${p.vols} chapardage${p.vols > 1 ? "s" : ""} réussi${p.vols > 1 ? "s" : ""} · ${p.duels} castagne${p.duels > 1 ? "s" : ""} gagnée${p.duels > 1 ? "s" : ""} · ${p.saves} sauvetage${p.saves > 1 ? "s" : ""} réussi${p.saves > 1 ? "s" : ""}</div></span>
            <span class="pts">${p.score} ${NUG}</span></div>`; }).join("")}</div>
          <button class="primary" id="hnew" style="align-self:flex-start">Nouvelle partie</button>
        </section>` + credit;
      $("#hnew").onclick = () => { store.del(KEY); newGame(); };
    }
    return { init, _state: () => H };
  })();

  /* =====================================================================
     STUDENT (phone)
     ===================================================================== */
  const Student = (() => {
    let peer = null, conn = null, code = "", name = "", V = null, shown = null, timer = null, drawT = [], retry = null, banner = "", joining = false;
    const pidKey = () => "ruee-pid-" + code;

    let quiet = false; // the creator's own player: no join screen, no lobby screen (the creator sees the settings)
    let local = null; // solo game: messages go straight to the game on this device
    function joinLocal(n, toHost) {
      quiet = true; local = toHost; code = "SOLO"; name = n;
      send({ t: "hello", name });
    }
    function recvLocal(m) { try { onMsg(m); } catch (e) { console.error(e); } }
    function joinQuiet(c, n) {
      quiet = true; code = c; name = n;
      open();
    }
    function init(c) {
      mode = "student";
      code = String(c || "").toUpperCase().replace(/[^0-9A-Z]/g, "");
      name = store.get("ruee-name") || "";
      if (code && store.get(pidKey())) { join(); return; }
      renderJoin("");
    }
    function renderJoin(err) {
      joining = false;
      if (quiet) { if (err) console.warn(err); return; }
      app.innerHTML = header("Rejoindre une partie") + `
        <section class="panel joinbox">
          <label class="f">Code de la partie <input id="jc" maxlength="5" autocomplete="off" autocapitalize="characters" spellcheck="false" value="${esc(code)}"></label>
          <label class="f">Ton nom <input id="jn" maxlength="18" autocomplete="nickname" value="${esc(name)}"></label>
          <button class="primary" id="jgo">Rejoindre la partie</button>
          <div class="err" id="jerr" aria-live="polite">${esc(err)}</div>
        </section>` + credit;
      const go = () => {
        code = $("#jc").value.toUpperCase().replace(/[^0-9A-Z]/g, ""); name = $("#jn").value.trim();
        if (code.length !== 5) { $("#jerr").textContent = "Le code a 5 caractères."; return; }
        if (!name) { $("#jerr").textContent = "Écris ton nom."; return; }
        store.set("ruee-name", name); join();
      };
      $("#jgo").onclick = go;
      app.querySelectorAll(".joinbox input").forEach(i => { i.onkeydown = e => { if (e.key === "Enter") go(); }; });
      (code ? $("#jn") : $("#jc")).focus();
    }
    function join() {
      joining = true;
      try { history.replaceState(null, "", location.pathname + "?p=" + code + extraQS()); } catch (e) {}
      app.innerHTML = header("Rejoindre une partie") + `<section class="panel joinbox"><p>Connexion à la partie <strong>${esc(code)}</strong>…</p></section>` + credit;
      open();
    }
    let gameRef = null, cid = null, joinTimer = null, watching = false, hostChecked = false;
    function getCid() {
      try {
        let c = sessionStorage.getItem("ruee-cid");
        if (!c) { c = "c" + Math.random().toString(36).slice(2, 12); sessionStorage.setItem("ruee-cid", c); }
        return c;
      } catch (e) { return cid || "c" + Math.random().toString(36).slice(2, 12); }
    }
    const BLOCKED = "Connexion impossible : le réseau bloque peut-être le jeu. Essaie avec la 4G ou un autre wifi.";
    function open() {
      if (!fbase()) { renderJoin("La connexion n'a pas pu se charger. Vérifie internet puis recharge la page."); return; }
      cid = getCid(); hostChecked = false;
      const g = gameRef = gref(code);
      clearTimeout(joinTimer);
      joinTimer = setTimeout(() => { if (gameRef === g && !V) { gameRef = null; renderJoin(BLOCKED); } }, 15000);
      if (!watching) {
        watching = true;
        fbase().ref(".info/connected").on("value", snap => {
          if (snap.val()) { if (hostChecked) announce(); if (V) setBanner(""); }
          else if (V) setBanner("Connexion perdue… reconnexion en cours.");
        });
      }
      g.child("host").once("value").then(snap => {
        if (gameRef !== g) return;
        if (!snap.exists() && !V) {
          clearTimeout(joinTimer); gameRef = null; store.del(pidKey());
          renderJoin("Partie introuvable : vérifie le code. Le professeur doit avoir ouvert la partie.");
          return;
        }
        hostChecked = true;
        g.child("down/" + cid).on("child_added", d => {
          if (gameRef !== g) return;
          const v = d.val(); d.ref.remove();
          const m = dec(v);
          if (m) { try { onMsg(m); } catch (e) { console.error(e); } }
        });
        g.child("host").on("value", h => { if (gameRef === g && V) setBanner(h.exists() ? "" : "Le professeur s'est déconnecté… La partie reprendra dès son retour."); });
        announce();
      }).catch(() => { if (gameRef === g) { clearTimeout(joinTimer); gameRef = null; renderJoin(BLOCKED); } });
    }
    // tells the teacher's page that this phone is here (again)
    function announce() {
      if (!gameRef) return;
      const me = gameRef.child("peers/" + cid);
      me.set(true).catch(() => {});
      me.onDisconnect().remove();
      send({ t: "hello", pid: store.get(pidKey()), name });
    }
    function setBanner(t) { banner = t; const el = $("#sbanner"); if (el) { el.textContent = t; el.hidden = !t; } }
    function send(m) { if (local) { local(m); return true; } if (!gameRef) return false; gameRef.child("up").push(Object.assign({ c: cid }, enc(m))).catch(() => {}); return true; }
    function toast(text) {
      const t = document.createElement("div"); t.className = "toast"; t.setAttribute("role", "status"); t.textContent = text;
      document.querySelectorAll(".toast").forEach((o, i) => { o.style.top = (10 + (i + 1) * 64) + "px"; });
      document.body.appendChild(t);
      setTimeout(() => t.remove(), 5000);
    }
    function onMsg(m) {
      if (m.t === "view") {
        clearTimeout(joinTimer);
        setBanner("");
        if (m.me) store.set(pidKey(), m.me.pid);
        V = m; joining = false; render(); renderFilonOffer(); updateFilonOwner();
      } else if (m.t === "toast") toast(m.text);
    }

    /* ----- other players' filons: sign up in a bar, then wait and answer in an overlay ----- */
    let ftry = null; const fskip = {};
    let fdead = {}; // filon id -> local time when its current stage ends
    function busy() { return shown && !shown.answered && shown.q && (shown.q.kind === "duel" || shown.q.kind === "filon"); }
    const secsTo = id => Math.max(0, Math.ceil(((fdead[id] || 0) - Date.now()) / 1000));
    setInterval(() => { document.querySelectorAll("[data-fleft]").forEach(el => { el.textContent = secsTo(el.dataset.fleft); }); }, 250);
    function renderFilonOffer() {
      const offers = (V && V.phase === "play" && V.filons) || [];
      offers.forEach(f => { fdead[f.id] = Date.now() + f.left; });
      if (V && V.q && V.q.fid) fdead[V.q.fid] = Date.now() + V.q.fleft;
      // the filon I take part in
      if (ftry) {
        const f = offers.find(o => o.id === ftry.id);
        updateFilonOverlay(f);
      } else {
        const mine = offers.find(o => o.joined === true && !fskip[o.id]);
        if (mine) { openFilon(mine); return; } // e.g. after reloading the page
      }
      // sign-up bar
      let bar = $("#fbar");
      const f = offers.find(o => o.stage === "choose" && o.joined == null && !fskip[o.id]);
      const show = !!(f && !ftry && !busy());
      document.body.classList.toggle("hasfbar", show);
      if (!show) { if (bar) bar.remove(); return; }
      if (!bar) { bar = document.createElement("div"); bar.id = "fbar"; bar.className = "fbar"; document.body.appendChild(bar); }
      if (bar.dataset.id === f.id) return;
      bar.dataset.id = f.id;
      bar.innerHTML = `<div class="fmsg"><strong>Filon chez ${esc(f.from)} !</strong> Veux-tu participer ? Tu gagnes 1 pépite si vous trouvez tous les deux. Réponds dans <strong data-fleft="${f.id}">${secsTo(f.id)}</strong> s.</div>
        <div class="fbtns"><button class="primary" id="fgo">Je participe</button><button class="ghost" id="fno">Non merci</button></div>`;
      $("#fno").onclick = () => { fskip[f.id] = true; send({ t: "fjoin", id: f.id, yes: false }); renderFilonOffer(); };
      $("#fgo").onclick = () => { send({ t: "fjoin", id: f.id, yes: true }); openFilon(Object.assign({}, f, { joined: true })); };
    }
    function openFilon(f) {
      const bar = $("#fbar"); if (bar) bar.remove();
      document.body.classList.remove("hasfbar");
      ftry = { id: f.id, from: f.from, closed: false, loading: false, ready: false, shownQ: false, answered: false };
      pauseCountdown();
      const ov = document.createElement("div"); ov.className = "overlay fo"; ov.id = "fov";
      ov.innerHTML = `<div class="fobox">
          <div class="title filon" style="font-size:30px">Filon de ${esc(f.from)}</div>
          <div class="board" id="foboard"><span class="ribbon filon">Filon</span>
            <div class="fowait" id="fowait">La question s'affichera en même temps pour tout le monde.</div>
            <img id="foimg" alt="Question du filon : énoncé et réponses a, b, c, d" width="1200" height="1050" style="display:none"></div>
          <div class="answers" id="foans">${["a", "b", "c", "d"].map(l => `<button class="ans" data-l="${l}" disabled>${l.toUpperCase()}</button>`).join("")}</div>
          <div id="fostate" aria-live="polite"></div>
          <button class="ghost" id="foback" hidden>Reprendre ma question</button>
        </div>`;
      document.body.appendChild(ov);
      ov.querySelectorAll("#foans .ans").forEach(b => { b.onclick = () => {
        if (!ftry || ftry.answered) return;
        ftry.answered = true;
        ov.querySelectorAll("#foans .ans").forEach(x => { x.disabled = true; if (x === b) x.classList.add("picked"); });
        send({ t: "ftry", id: ftry.id, l: b.dataset.l });
        $("#fostate").innerHTML = `<div class="feedback ok">Réponse ${b.dataset.l.toUpperCase()} enregistrée ! Résultat quand ${esc(ftry.from)} aura répondu.</div>`;
        showBack();
      }; });
      $("#foback").onclick = () => { const id = ftry && ftry.id; ov.remove(); if (id) fskip[id] = true; ftry = null; resumeCountdown(); renderFilonOffer(); };
      updateFilonOverlay(f);
    }
    function showBack() { const b = $("#foback"); if (b) { b.hidden = false; b.className = "primary"; } }
    function updateFilonOverlay(f) {
      if (!ftry || !$("#fov")) return;
      const st = $("#fostate"), wait = $("#fowait"), im = $("#foimg");
      if (!f) { // the filon is over
        if (!ftry.closed) {
          ftry.closed = true;
          $("#foans").querySelectorAll(".ans").forEach(x => { x.disabled = true; });
          if (!ftry.answered) st.innerHTML = '<div class="feedback">Le filon est terminé.</div>';
          else st.insertAdjacentHTML("beforeend", '<div class="feedback" style="margin-top:8px">Le filon est terminé : ton résultat arrive en message.</div>');
          showBack();
        }
        return;
      }
      if (f.joined === false) { // could not load in time
        wait.textContent = "La question n'a pas pu se charger à temps."; st.innerHTML = ""; showBack(); return;
      }
      if (f.stage === "choose") {
        st.innerHTML = `<p class="muted" style="margin:0">Tu participes ! Ta question est en pause. Les inscriptions se terminent dans <strong data-fleft="${f.id}">${secsTo(f.id)}</strong> s.</p>`;
        return;
      }
      if (f.n && !ftry.loading) { // load the question now, hidden until everybody is ready
        ftry.loading = true;
        const go = () => setImg(im, V.img, f.n).then(() => {
          if (!(im.complete && im.naturalWidth > 1)) throw new Error("img");
          ftry.ready = true; send({ t: "floaded", id: f.id });
        }).catch(() => setTimeout(() => { if (ftry && ftry.id === f.id && $("#fov")) go(); }, 1500));
        go();
      }
      if (f.stage === "load") {
        st.innerHTML = `<p class="muted" style="margin:0">Chargement de la question… ${f.nReady} / ${f.nNeed} chercheurs prêts.</p>`;
        return;
      }
      if (f.stage === "play" && f.loaded && !ftry.shownQ) {
        ftry.shownQ = true;
        wait.style.display = "none"; im.style.display = "";
        if (!ftry.answered) {
          $("#foans").querySelectorAll(".ans").forEach(x => { x.disabled = false; });
          st.innerHTML = `<p class="muted" style="margin:0">À toi ! Réponds avant ${esc(ftry.from)}.</p>`;
        }
      }
    }

    /* ----- my own filon: wait while the others sign up and load ----- */
    function filonOwnerOverlay(q) {
      let ov = $("#fown");
      if (!ov) {
        ov = document.createElement("div"); ov.className = "overlay"; ov.id = "fown";
        ov.innerHTML = `<div class="box"><div class="title filon">Tu as trouvé un filon !</div>
          <p>Tu auras <strong>${q.time} secondes</strong>. Si tu réponds juste, tu gagnes <strong>4 pépites</strong>. Les autres chercheurs peuvent participer : ceux qui trouvent gagnent <strong>1 pépite</strong>, mais seulement si <strong>tu trouves aussi</strong> !</p>
          <p id="fownst" style="font-size:18px;color:var(--muted)"></p></div>`;
        document.body.appendChild(ov);
      }
      return ov;
    }
    function updateFilonOwner() {
      const q = V && V.q;
      if (!q || q.kind !== "filon" || !shown || shown.id !== q.id || shown.answered) { const o = $("#fown"); if (o) o.remove(); return; }
      if (q.fstage === "play") {
        const o = $("#fown"); if (o) o.remove();
        if (!shown.started) shown.ready.then(() => {
          if (shown && shown.id === q.id && !shown.answered && !shown.started) { shown.started = true; $("#qimg").style.visibility = ""; startQ(q); }
        });
        return;
      }
      filonOwnerOverlay(q);
      const st = $("#fownst");
      st.innerHTML = q.fstage === "choose"
        ? `Les autres chercheurs choisissent s'ils participent : <strong data-fleft="${q.fid}">${secsTo(q.fid)}</strong> s. Participants : <strong>${q.nPart}</strong>.`
        : `Chargement de la question chez tout le monde… ${q.nReady} / ${q.nNeed} prêts.`;
    }

    // items: one per question, the teacher's page checks it and sends back the effect
    function renderUse() {
      const bar = $("#usebar"), fx = $("#usefx");
      if (!bar || !fx || !shown || !V || !V.q || V.q.id !== shown.id) return;
      const u = V.q.used;
      if (u) {
        bar.innerHTML = "";
        fx.innerHTML = u.t === "lampe" ? `<div class="hint">${icon("lampe")} ${esc(u.hint || "")}</div>`
          : u.t === "pioche" ? `<div class="hint">${icon("pioche")} Pioche : +50 % de pépites si ta réponse est juste.</div>`
          : `<div class="hint">${icon("tamis")} Tamis : deux mauvaises réponses sont retirées.</div>`;
        (u.removed || []).forEach(l => { const b = app.querySelector(`#ans .ans[data-l="${l}"]`); if (b) { b.classList.add("gone"); b.disabled = true; } });
        return;
      }
      const inv = (V.me && V.me.inv) || [];
      if (shown.answered || !inv.length) { bar.innerHTML = ""; return; }
      bar.innerHTML = `<div class="usebar" aria-label="Objets">${inv.map((it, i) => `<button class="usebtn" data-i="${i}" title="${ITEM_HELP[it.t]}">${icon(it.t)} ${ITEMS[it.t]}</button>`).join("")}</div>`;
      bar.querySelectorAll(".usebtn").forEach(b => { b.onclick = () => {
        bar.querySelectorAll(".usebtn").forEach(x => { x.disabled = true; });
        send({ t: "use", id: shown.id, i: +b.dataset.i });
      }; });
    }
    function meBar() {
      const me = V.me;
      if (!me) return "";
      return `<div class="mebar" id="mebar" style="--pc:${me.color}"><span class="who"><span class="nm">${esc(me.name)}</span><span class="rk">${me.rank}<sup>${me.rank === 1 ? "er" : "e"}</sup> / ${me.n}</span></span>
        <span class="invs">${invHTML(me.inv)}</span><span class="sc">${me.score} ${NUG}</span></div>`;
    }
    const top = () => header(esc(V.sub || "")) + `<div class="banner" id="sbanner" ${banner ? "" : "hidden"}>${esc(banner)}</div>` + meBar();
    function stopTimers() { if (timer) { clearInterval(timer); timer = null; } cd = null; drawT.forEach(clearTimeout); drawT = []; }

    function render() {
      if (!V) return;
      if (quiet && V.phase === "lobby") return;
      if (V.phase === "lobby") {
        stopTimers(); shown = null;
        const su = V.setup;
        app.innerHTML = top() + `<div class="lobby slobby"><section class="panel"><h2>Bienvenue ${esc(V.me ? V.me.name : "")} !</h2>${rulesHTML()}</section>
          ${su ? `<section class="panel setup1 ro" aria-label="Préparation de l'expédition"><h2>Préparation de l'expédition</h2>
            <label class="f">Questions par joueur ${segs("nq", [10, 20, 40], su.nQ)}</label>
            ${selHTML(su.level, su.subs || [], su.themes || {})}</section>` : ""}</div>` + credit;
        app.querySelectorAll(".ro button, .ro input").forEach(el => { el.disabled = true; el.tabIndex = -1; });
        return;
      }
      if (V.phase === "end") {
        stopTimers(); shown = null;
        const r = V.ranking || [];
        app.innerHTML = header(esc(V.sub || "")) + meBar() + `<section class="panel"><h2>Fin de la partie !</h2>
          ${V.me ? `<p style="font-size:20px;color:var(--ore)">Tu termines <strong>${V.me.rank}<sup>${V.me.rank === 1 ? "er" : "e"}</sup></strong> sur ${V.me.n} avec <strong>${V.me.score}</strong> pépite${V.me.score > 1 ? "s" : ""}.</p>` : ""}
          <div class="podium">${r.slice(0, 10).map(o => `<div class="rank ${o.rank === 1 ? "first" : ""}" style="--pc:${o.color}"><span class="pos">${o.rank}</span><span class="nm">${esc(o.name)}</span><span class="pts">${o.score} ${NUG}</span></div>`).join("")}</div>
          ${local ? `<button class="primary blue" id="again" style="align-self:flex-start">Nouvelle expédition</button>` : ""}
        </section>` + credit;
        if (local) $("#again").onclick = () => { local = null; quiet = false; V = null; Host.init(); };
        return;
      }
      // play
      if (V.q) {
        if (shown && shown.id === V.q.id) {
          refreshBar(); renderUse();
          if (V.q.fid && V.q.fstage === "load" && shown.ready) shown.ready.then(() => send({ t: "floaded", id: V.q.fid }));
          if (shown.answered && shown.choice !== undefined) send({ t: "ans", id: shown.id, l: shown.choice }); // the answer was lost on the way
          return;
        }
        return showQuestion(V.q);
      }
      if (V.res) {
        if (shown && shown.id === V.res.qid) { refreshBar(); return showResult(V.res); }
        return showQuestion({ id: V.res.qid, n: V.res.n, kind: V.res.kind, num: null }, V.res);
      }
      stopTimers(); shown = null;
      if (V.done) {
        const ar = V.me.arrive, ab = [3, 2, 1][ar - 1];
        app.innerHTML = top() + `<section class="panel"><h2>Tu as fini tes questions !</h2>
          ${ab ? `<p><strong>Tu as fini ${ar === 1 ? "1er" : ar + "e"} : bonus d'arrivée de ${ab} pépite${ab > 1 ? "s" : ""} !</strong></p>` : ""}
          <p>Bravo ! Ton classement évolue encore pendant que les autres terminent : les filons des autres peuvent te rapporter des pépites, un camarade peut encore te chaparder, et on peut encore te lancer une castagne ou un sauvetage.</p></section>` + credit;
        return;
      }
      app.innerHTML = top() + `<section class="panel"><h2>${V.started ? "Prêt pour la suite ?" : "La partie commence !"}</h2>
        <p>Tu as ${V.me.N} questions. Réponds à ton rythme. Chaque question a un temps limité.</p>
        <button class="primary" id="snext">${V.started ? "Question suivante" : "Première question"}</button></section>` + credit;
      $("#snext").onclick = () => { $("#snext").disabled = true; send({ t: "next" }); };
    }
    function refreshBar() {
      const b = $("#mebar"); if (b && V.me) b.outerHTML = meBar();
      setBanner(banner);
    }

    function showQuestion(q, res) {
      stopTimers();
      shown = { id: q.id, answered: !!res, choice: res ? res.choice : undefined, q };
      const ribbon = q.kind === "filon" ? '<span class="ribbon filon">Filon</span>' : q.kind === "raid" ? '<span class="ribbon raid">Chapardage</span>'
        : q.kind === "duel" ? `<span class="ribbon duel">Castagne${q.th ? " · " + esc(q.th) : ""}</span>` : q.kind === "rescue" ? '<span class="ribbon rescue">Sauvetage</span>' : "";
      const what = q.num ? `Question ${q.num} sur ${V.me.N}` : q.kind === "duel" ? "Castagne" : q.kind === "rescue" ? "Sauvetage" : "Question";
      const stake = q.kind === "filon" ? `${nugs(4)} 4 pépites` : q.kind === "raid" ? `${nugs(3)} jusqu'à 3 pépites`
        : q.kind === "duel" ? `${nugs(2)} 2 pépites` : q.kind === "rescue" ? `${nugs(2)} jusqu'à 2 pépites chacun` : `${nugs(1)} 1 pépite`;
      const info = q.kind === "raid" && q.victim ? `<div class="feedback ko" style="font-size:15px">Tu chapardes ${esc(q.victim)}. Le shérif veille : si tu te trompes, tu lui paies 1 pépite d'amende.</div>`
        : q.kind === "duel" && q.partner ? `<div class="duelbox"><span class="who now" style="--pc:${V.me.color}">${esc(V.me.name)}</span><span class="vs">contre</span><span class="who" style="--pc:#ff8a3d">${esc(q.partner)}</span></div>`
        : q.kind === "rescue" && q.partner ? `<div class="feedback ok" style="font-size:15px">Sauvetage avec ${esc(q.partner)} : vous avez le droit de vous entraider !</div>`
        : q.kind === "filon" ? `<div class="feedback ok" style="font-size:15px">Les autres chercheurs peuvent tenter ta question : ils gagnent 1 pépite s'ils trouvent et si tu trouves aussi.</div>` : "";
      app.innerHTML = top() + `
        <div class="play">
          <div class="board player" style="--pc:${V.me.color}">${ribbon}
            <img id="qimg" alt="Question : énoncé, figure et réponses a, b, c, d" width="1200" height="1050">
          </div>
          <div class="side"><div class="panel">
            <div class="progress">${what}</div>
            <div class="stake">En jeu : <span class="nugs">${stake}</span></div>
            ${info}
            ${q.kind === "duel" && !res ? '<div class="draw" id="draw" aria-live="assertive"></div>' : ""}
            ${res ? "" : `<div class="timer" id="timer"><div class="row"><span>Temps restant</span><span class="secs" id="secs">${q.time} s</span></div><div class="bar"><i id="barfill"></i></div></div>`}
            <div id="usebar"></div><div id="usefx"></div>
            <div class="answers" id="ans" ${q.kind === "duel" && !res ? 'style="visibility:hidden"' : ""}>${["a", "b", "c", "d"].map(l => `<button class="ans" data-l="${l}" disabled>${l.toUpperCase()}</button>`).join("")}</div>
            <div id="fb" aria-live="polite"></div>
          </div></div>
        </div>` + credit;
      app.querySelectorAll(".ans").forEach(b => { b.onclick = () => answer(b.dataset.l); });
      if (DEV) { const L = q.n >= 10000 ? gidLevel(q.n) : Object.values(D.LEVELS).find(x => x.img === V.img), r = L && L.qs.find(x => x[0] === (q.n >= 10000 ? q.n % 10000 : q.n)), b = r && app.querySelector(`#ans .ans[data-l="${r[2]}"]`); if (b) b.style.outline = "4px dashed #ff5a48"; }
      renderUse();
      const im = $("#qimg");
      if (res) { setImg(im, V.img, q.n).catch(() => {}); showResult(res); return; }
      // the timer only starts once the question is fully displayed
      const secs = $("#secs"); if (secs) secs.textContent = "…";
      const ready = loadQuestion(im, q);
      if (q.kind === "filon" && q.fid) { // shown to everybody at the same time
        im.style.visibility = "hidden";
        shown.ready = ready;
        ready.then(() => send({ t: "floaded", id: q.fid }));
        return;
      }
      const begin = () => ready.then(() => { if (shown && shown.id === q.id && !shown.answered) startQ(q); });
      if (q.kind !== "normal") intro(q, begin, ready); else begin();
    }
    // resolves only when the question image is loaded and drawn; retries on a bad connection
    function loadQuestion(im, q) {
      return new Promise(resolve => {
        let tries = 0;
        const fb = () => $("#fb");
        const attempt = () => {
          if (!shown || shown.q !== q) return;
          setImg(im, V.img, q.n).then(() => {
            if (!(im.complete && im.naturalWidth > 1)) throw new Error("img");
            const f = fb(); if (f && f.dataset.loading) { f.innerHTML = ""; delete f.dataset.loading; }
            resolve();
          }).catch(() => {
            tries++;
            const f = fb();
            if (f) {
              f.dataset.loading = "1";
              f.innerHTML = `<div class="feedback">Chargement de la question… Le chrono démarrera quand elle sera affichée.</div>
                <button class="ghost" id="imgretry" style="margin-top:8px;width:100%">Réessayer</button>`;
              const b = $("#imgretry"); if (b) b.onclick = () => { b.disabled = true; attempt(); };
            }
            setTimeout(attempt, Math.min(8000, 1500 * tries));
          });
        };
        attempt();
      });
    }
    function intro(q, then, ready) {
      const ov = document.createElement("div"); ov.className = "overlay";
      const t = q.kind === "filon" ? ["filon", "Tu as trouvé un filon !", `Tu as <strong>${q.time} secondes</strong>. Si tu réussis, tu gagnes <strong>4 pépites</strong>. Les autres chercheurs peuvent tenter la même question : ceux qui trouvent gagnent <strong>1 pépite</strong>, mais seulement si <strong>tu trouves aussi</strong> !`]
        : q.kind === "raid" ? ["", "Chapardage !", `Réponds juste en ${q.time} secondes et tu prends jusqu'à <strong>3 pépites</strong> à <strong>${esc(q.victim || "")}</strong>, le plus riche. Mais attention, <strong>le shérif veille</strong> : si tu te trompes, tu lui paies 1 pépite d'amende !`]
        : q.kind === "duel" ? ["", "Castagne !", `Tu affrontes <strong>${esc(q.partner || "")}</strong> : vous avez exactement la même question, tirée au hasard. Au signal « Dégaine ! », tu as ${q.time} secondes pour répondre. Ton temps compte à partir de « Dégaine ! » : <strong>celui qui répond juste le plus vite gagne 2 pépites</strong>. Les deux faux : vous perdez tous les deux.`]
        : ["", "Sauvetage !", `Tu fais équipe avec <strong>${esc(q.partner || "")}</strong>. Chacun refait une question ratée, avec d'autres valeurs. Deux bonnes réponses : 2 pépites chacun. Une seule : 1 pépite chacun. <strong>Vous avez le droit de vous entraider !</strong>`];
      const col = q.kind === "duel" ? "#ff8a3d" : q.kind === "rescue" ? "var(--ok)" : q.kind === "raid" ? "var(--bad)" : "";
      ov.innerHTML = `<div class="box"><div class="title ${t[0]}" ${col ? `style="color:${col}"` : ""}>${t[1]}</div><p>${t[2]}</p><button class="primary" id="ready">C'est parti !</button></div>`;
      document.body.appendChild(ov);
      const b = ov.querySelector("#ready");
      b.onclick = () => { ov.remove(); then(); };
      // the start button waits until the question is displayed
      if (ready) {
        b.disabled = true; b.textContent = "Chargement de la question…";
        ready.then(() => { if (b.isConnected) { b.disabled = false; b.textContent = "C'est parti !"; b.focus(); } });
      } else b.focus();
    }
    function startQ(q) {
      const ansBox = $("#ans");
      if (!ansBox) return;
      const enable = () => { ansBox.style.visibility = "visible"; ansBox.querySelectorAll(".ans").forEach(b => { b.disabled = b.classList.contains("gone"); }); };
      if (q.kind !== "duel") {
        countdown(q.time, () => answer(null));
        if (ftry) pauseCountdown(); // the player is busy on someone else's filon
        enable(); return;
      }
      // castagne: "Dégaine !" during the first second of the 40 seconds to answer
      const box = $("#draw");
      enable(); if (shown) shown.t0 = performance.now(); countdown(q.time, () => answer(null));
      if (box) { box.textContent = "Dégaine !"; box.classList.add("go"); }
      drawT.push(setTimeout(() => { if (box && box.isConnected) box.textContent = ""; }, 1000));
    }
    let cd = null; // running countdown {D, end, onEnd} or paused {D, left, onEnd}
    function countdown(D, onEnd, leftMs) {
      if (timer) clearInterval(timer);
      const end = performance.now() + (leftMs != null ? leftMs : D * 1000);
      cd = { D, end, onEnd };
      const secsEl = $("#secs"), fill = $("#barfill"), box = $("#timer");
      if (!secsEl) return;
      timer = setInterval(() => {
        const left = Math.max(0, end - performance.now()), s = Math.ceil(left / 1000);
        secsEl.textContent = s + " s"; fill.style.width = (left / (D * 1000) * 100) + "%";
        box.classList.toggle("low", s <= 5);
        if (left <= 0) { clearInterval(timer); timer = null; cd = null; onEnd(); }
      }, 100);
    }
    function pauseCountdown() {
      if (!timer || !cd) return;
      clearInterval(timer); timer = null;
      cd = { D: cd.D, left: Math.max(0, cd.end - performance.now()), onEnd: cd.onEnd, paused: true };
      const secs = $("#secs"); if (secs) secs.textContent = "pause";
    }
    function resumeCountdown() { if (cd && cd.paused) countdown(cd.D, cd.onEnd, cd.left); }
    function answer(l) {
      if (!shown || shown.answered) return;
      stopTimers();
      shown.answered = true; shown.choice = l;
      const ub = $("#usebar"); if (ub) ub.innerHTML = "";
      app.querySelectorAll(".ans").forEach(b => { b.disabled = true; if (b.dataset.l === l) b.classList.add("picked"); });
      const d = $("#draw"); if (d) d.textContent = "";
      $("#fb").innerHTML = '<div class="feedback">Réponse envoyée…</div>';
      send({ t: "ans", id: shown.id, l, ms: shown.t0 ? Math.round(performance.now() - shown.t0) : null });
    }
    function showResult(res) {
      const ansBox = $("#ans"); if (!ansBox) return;
      ansBox.style.visibility = "visible";
      const t = $("#timer"); if (t) t.remove();
      const d = $("#draw"); if (d) d.remove();
      ansBox.querySelectorAll(".ans").forEach(b => {
        b.disabled = true; b.classList.remove("picked");
        if (b.dataset.l === res.right) b.classList.add("right"); else if (b.dataset.l === res.choice) b.classList.add("wrong");
      });
      const last = V.me.k >= V.me.N;
      $("#fb").innerHTML = `<div class="feedback ${res.wait ? "" : res.ok ? "ok" : "ko"}">${esc(res.text)}</div>
        <button class="primary" id="snext" style="margin-top:10px;width:100%">${last ? "Continuer" : "Question suivante"}</button>`;
      const nx = $("#snext");
      nx.onclick = () => { nx.disabled = true; send({ t: "next" }); };
    }
    return { init, joinQuiet, joinLocal, recvLocal, _v: () => V };
  })();

  /* ---------- boot ---------- */
  if (params.has("p")) Student.init(params.get("p"));
  else if (params.has("exp") || params.has("prof") || params.has("jeu")) Host.init();
  else renderMenu();
  window.__ruee = { Host, Student };
})();
