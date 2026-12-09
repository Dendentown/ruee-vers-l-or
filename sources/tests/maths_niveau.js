const { chromium } = require('playwright'); const LV = process.argv[2];
(async () => { const b = await chromium.launch(); const errs = [];
 const p = await b.newPage({ viewport: { width: 1280, height: 1000 } }); p.on('pageerror', e => errs.push(e.message));
 await p.goto('http://127.0.0.1:8775/tableau.html'); await p.waitForTimeout(600);
 const on = await p.$$eval('#lv-maths button[aria-pressed=true]', l => l.map(x => x.dataset.v));
 if (!on.includes(LV)) { await p.click(`#lv-maths button[data-v="${LV}"]`); await p.waitForTimeout(200); }
 for (const k of on) if (k !== LV) { await p.click(`#lv-maths button[data-v="${k}"]`); await p.waitForTimeout(200); }
 const now = await p.$$eval('#lv-maths button[aria-pressed=true]', l => l.map(x => x.dataset.v));
 const th = await p.$$eval('.sbox .checks label', l => l.map(x => x.textContent.trim()));
 await p.click('#go'); await p.waitForFunction(() => { const im = document.querySelector('.board img'); return im && /^data:image\/png/.test(im.src) && im.naturalWidth > 1; }, null, { timeout: 15000 });
 console.log(LV, 'OK, niveaux cochés', now.join(','), '| thèmes :', th.join(' | '), errs); await b.close(); })();
