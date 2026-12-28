// Seite im Browser ansehen und durchklicken: node ansehen.mjs ZIELORDNER [Breite:Thema ...]
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const hier = path.dirname(new URL(import.meta.url).pathname), seite = path.resolve(hier, '../../bauanleitung'), drei = path.resolve(hier, '../bericht/node_modules/three');
const { chromium } = createRequire(path.resolve(hier, '../bericht/package.json'))('playwright');
const [ziel, ...faelle] = process.argv.slice(2), art = { '.js': 'text/javascript', '.json': 'application/json', '.html': 'text/html', '.css': 'text/css', '.webp': 'image/webp' };
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), f = path.join(seite, u === '/' ? 'index.html' : u); fs.readFile(f, (e, b) => { if (e) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', art[path.extname(f)] ?? 'application/octet-stream'); r.end(b); }); }).listen(0, '127.0.0.1');
await new Promise(r => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
for (const fall of faelle.length ? faelle : ['1280:light', '390:light', '1280:dark', '700:dark']) {
  const [w, thema] = fall.split(':'), p = await b.newPage({ viewport: { width: +w, height: +w < 500 ? 844 : 860 }, colorScheme: thema }), name = `${ziel}/seite_${w}_${thema}`;
  p.on('pageerror', e => console.log(fall, 'Fehler:', String(e.stack).slice(0, 400))); p.on('console', m => m.type() === 'error' && console.log(fall, m.text().slice(0, 240), m.location().url));
  await p.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**', r => r.fulfill({ path: path.join(drei, new URL(r.request().url()).pathname.replace('/npm/three@0.170.0/', '')), contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' } }));
  if (process.env.SCHRIFT) await p.route('https://fonts.*/**', async r => { try { const { execFileSync } = await import('node:child_process'); const u = r.request().url(); r.fulfill({ body: execFileSync('curl', ['-sSL', '-A', 'Mozilla/5.0 Chrome/130', u]), contentType: u.includes('/css2') ? 'text/css' : 'font/woff2', headers: { 'access-control-allow-origin': '*' } }); } catch { r.abort(); } });
  await p.goto(`http://127.0.0.1:${srv.address().port}/`, { waitUntil: 'load' }); await p.waitForTimeout(400);
  const m = await p.evaluate(() => ({ breit: document.documentElement.scrollWidth, fenster: innerWidth, hoch: document.documentElement.scrollHeight, zuBreit: [...document.querySelectorAll('main *')].filter(e => !e.closest('.rollt,pre,svg,.nur') && e.getBoundingClientRect().right > innerWidth + 1).slice(0, 5).map(e => e.tagName + '.' + e.className), klein: [...document.querySelectorAll('main *,nav *')].filter(e => e.childNodes.length && [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim()) && !e.closest('svg,.nur') && parseFloat(getComputedStyle(e).fontSize) < 13).slice(0, 5).map(e => e.className + parseFloat(getComputedStyle(e).fontSize)) }));
  console.log(fall, JSON.stringify(m));
  await p.locator('#ansehen').scrollIntoViewIfNeeded(); await p.waitForFunction(() => document.querySelector('#buehne').classList.contains('da'), null, { timeout: 40000 }).catch(() => console.log(fall, '3D kam nicht'));
  for (let y = 0; y < m.hoch; y += 700) { await p.evaluate(v => scrollTo({ top: v, behavior: 'instant' }), y); await p.waitForTimeout(40); }
  await p.evaluate(() => { for (const n of [1, 2, 3, 4, 5]) document.querySelector('#s' + n).click(); document.querySelector('#k1-0-0').click(); scrollTo({ top: 0, behavior: 'instant' }); }); await p.waitForTimeout(900);
  await p.screenshot({ path: name + '.png', fullPage: true });
  if (process.env.KLICK) {
    for (const [k, sel] of [['schnitt', '[data-a=schnitt]'], ['etappe1', '[data-e="1"]']]) { await p.locator(sel).click(); await p.waitForTimeout(1300); await p.locator('#buehne').screenshot({ path: `${name}_${k}.png` }); }
    await p.locator('#zug').fill('60'); await p.waitForTimeout(500); await p.locator('#buehne').screenshot({ path: name + '_zug.png' });
    await p.locator('#schritt-7 .bild').click(); await p.waitForTimeout(3500); await p.screenshot({ path: name + '_dialog.png' });
    await p.locator('[data-zusammen]').click(); await p.waitForTimeout(1500); await p.locator('[data-geh="1"]').click(); await p.waitForTimeout(900); await p.screenshot({ path: name + '_dialog2.png' }); await p.keyboard.press('Escape'); console.log(fall, 'Dialog zu:', await p.evaluate(() => !document.querySelector('#bau3d').open), await p.locator('.korb output').first().textContent());
  }
  await p.close();
}
await b.close(); srv.close();
