const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const errs = [];
 const q = await b.newPage({ viewport: { width: 1280, height: 1000 } }); q.on('pageerror', e => errs.push(e.message));
 await q.goto('http://127.0.0.1:8775/index.html?vite=1'); await q.waitForTimeout(400); await q.screenshot({ path: '/tmp/m1.png' });
 // online expedition (whatever the network)
 await q.click('#mExp'); await q.waitForTimeout(2500); await q.screenshot({ path: '/tmp/e1.png', fullPage: true });
 // local expedition with bots and the creator
 await q.goto('http://127.0.0.1:8775/index.html?vite=1&local=1&exp'); await q.waitForTimeout(500);
 await q.click('#hadd'); await q.waitForTimeout(150); await q.click('#hadd'); await q.waitForTimeout(150);
 await q.click('#hplay'); await q.fill('#hname', 'Denis'); await q.click('#hok'); await q.waitForTimeout(400);
 await q.screenshot({ path: '/tmp/e2.png', fullPage: true });
 await q.click('#hgo'); await q.waitForSelector('#snext', { timeout: 10000 }); await q.click('#snext');
 await q.waitForFunction(() => { const im = document.querySelector('#qimg'); return im && im.naturalWidth > 1; }, null, { timeout: 15000 });
 console.log('local OK');
 // same screen toggle with the settings
 await q.goto('http://127.0.0.1:8775/index.html?vite=1&local=1&exp'); await q.waitForTimeout(400);
 await q.click('#mat button[data-v="geo"]'); await q.waitForTimeout(200);
 await q.click('#hshare'); await q.waitForSelector('#addp', { timeout: 8000 }); await q.click('#addp'); await q.waitForTimeout(200);
 await q.screenshot({ path: '/tmp/t1.png', fullPage: true });
 const geo = await q.$eval('#mat button[data-v="geo"]', b => b.getAttribute('aria-pressed'));
 await q.click('#go'); await q.waitForTimeout(1500);
 console.log('même écran, géo cochée:', geo, '| errs', errs); await b.close(); })();
