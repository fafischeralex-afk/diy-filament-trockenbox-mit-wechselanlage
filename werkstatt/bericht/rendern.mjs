// node rendern.mjs NAME [scale] [samples]
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const dir = path.dirname(new URL(import.meta.url).pathname), [name, scale = '1', samples = '32'] = process.argv.slice(2);
const shots = JSON.parse(fs.readFileSync(dir + '/shots.json')), cfg = { ...shots[name] }; cfg.width = Math.round(cfg.width * scale); cfg.height = Math.round(cfg.height * scale); cfg.samples = +samples;
const types = { '.js': 'text/javascript', '.json': 'application/json', '.html': 'text/html' };
const srv = http.createServer((q, r) => { const f = q.url === '/' ? null : path.join(dir, decodeURIComponent(q.url.split('?')[0])); if (!f) { r.setHeader('content-type', 'text/html'); return r.end('<!doctype html><script type="importmap">{"imports":{"three":"/node_modules/three/build/three.module.js","three/addons/":"/node_modules/three/examples/jsm/"}}</script><body></body>'); }
  fs.readFile(f, (e, b) => { if (e) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', types[path.extname(f)] ?? 'application/octet-stream'); r.end(b); }); }).listen(0, '127.0.0.1');
await new Promise(r => srv.on('listening', r));
const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const p = await b.newPage(); p.on('console', m => m.type() === 'error' && console.log('page:', m.text().slice(0, 300))); p.on('pageerror', e => console.log('error:', String(e.stack).slice(0, 600)));
await p.goto(`http://127.0.0.1:${srv.address().port}/`); const t = Date.now(); p.setDefaultTimeout(0);
const res = await p.evaluate(async c => { const m = await import('/szene.js'); return m.shoot(c); }, cfg);
fs.writeFileSync(`${dir}/${name}.png`, Buffer.from(res.png.split(',')[1], 'base64')); fs.writeFileSync(`${dir}/${name}.pts.json`, JSON.stringify(res.pts));
console.log(name, cfg.width + 'x' + cfg.height, samples, 'frames', ((Date.now() - t) / 1000).toFixed(1) + ' s'); await b.close(); srv.close();
