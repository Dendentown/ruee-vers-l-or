const { chromium } = require('playwright'); const SB = process.argv[2], LV = process.argv[3];
(async () => { const b = await chromium.launch(); const errs = [];
 const p = await b.newPage({ viewport: { width: 1280, height: 1000 } }); p.on('pageerror', e => errs.push(e.message));
 await p.goto('http://127.0.0.1:8775/tableau.html'); await p.waitForTimeout(600);
 await p.click(`#mat button[data-v="${SB}"]`); await p.waitForTimeout(200); await p.click('#mat button[data-v="maths"]'); await p.waitForTimeout(200);
 const on = await p.$$eval(`#lv-${SB} button[aria-pressed=true]`, l => l.map(x => x.dataset.v));
 if (!on.includes(LV)) await p.click(`#lv-${SB} button[data-v="${LV}"]`); await p.waitForTimeout(200);
 for (const k of on) if (k !== LV) { await p.click(`#lv-${SB} button[data-v="${k}"]`); await p.waitForTimeout(200); }
 const lvs = await p.$$eval(`#lv-${SB} button`, l => l.map(x => x.textContent.trim()));
 await p.click('#go'); await p.waitForFunction(() => { const im = document.querySelector('.board img'); return im && /^data:image\/png/.test(im.src) && im.naturalWidth > 1; }, null, { timeout: 15000 });
 console.log('même écran OK :', await p.$eval('.sub', e => e.textContent), '| niveaux :', lvs.join(' | '), errs); await b.close(); })();
