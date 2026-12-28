// Bilder der Bauschritte aus demselben Modell wie auf der Seite: node bilder.mjs ZIELORDNER [NUMMERN, z. B. 1,5,7 oder gesamt]
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const hier = path.dirname(new URL(import.meta.url).pathname), seite = path.resolve(hier, '../../bauanleitung'), drei = path.resolve(hier, '../bericht/node_modules/three');
const { chromium } = createRequire(path.resolve(hier, '../bericht/package.json'))('playwright');
const [ziel, wahl = ''] = process.argv.slice(2), modell = process.env.MODELL, art = { '.js': 'text/javascript', '.json': 'application/json', '.html': 'text/html' };
const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]); if (u === '/') { r.setHeader('content-type', 'text/html'); return r.end('<!doctype html><script type="importmap">{"imports":{"three":"/three/build/three.module.js","three/addons/":"/three/examples/jsm/"}}</script><body></body>'); }
  const f = u.startsWith('/three/') ? path.join(drei, u.slice(7)) : u === '/modell.json' && modell ? modell : path.join(seite, u); fs.readFile(f, (e, b) => { if (e) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', art[path.extname(f)] ?? 'application/octet-stream'); r.end(b); }); }).listen(0, '127.0.0.1');
await new Promise(r => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage();
p.on('pageerror', e => console.log('Fehler:', String(e.stack).slice(0, 500))); p.on('console', m => m.type() === 'error' && console.log(m.text().slice(0, 300))); p.setDefaultTimeout(0);
await p.goto(`http://127.0.0.1:${srv.address().port}/`);
const namen = await p.evaluate(async () => { const { Ansicht, ladeModell } = await import('/ansicht.js'), { SCHRITTE } = await import('/schritte.js'); const c = document.createElement('canvas'); document.body.append(c);
  window.A = new Ansicht(c, await ladeModell('/modell.json'), { festesBild: true }); window.S = SCHRITTE; return SCHRITTE.length; });
const extra = JSON.parse(process.env.EXTRA ?? '{}'), jobs = Object.keys(extra).length ? Object.entries(extra) : Array.from({ length: namen }, (_, i) => [`schritt_${i + 1}`, null]).filter((_, i) => !wahl || wahl.split(',').includes(String(i + 1)));
for (const [name, z] of jobs) {
  const t = Date.now(), url = await p.evaluate(([name, z]) => { const s = z ?? window.S[+name.split('_')[1] - 1], [w, h] = z?.gross ?? [960, 720]; A.groesse(w * 2, h * 2); A.stand = { offen: 0, zug: 0 }; A.zeige({ ...s }); A.kamera(s); A.male();
    const k = document.createElement('canvas'); k.width = w; k.height = h; const g = k.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(A.leinwand, 0, 0, w, h); return k.toDataURL('image/webp', .86); }, [name, z]);
  fs.writeFileSync(path.join(ziel, name + '.webp'), Buffer.from(url.split(',')[1], 'base64')); console.log(name, ((Date.now() - t) / 1000).toFixed(1) + ' s', Math.round(fs.statSync(path.join(ziel, name + '.webp')).size / 1000) + ' kB');
}
await b.close(); srv.close();
