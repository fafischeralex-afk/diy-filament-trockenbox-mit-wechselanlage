import { SCHRITTE } from './schritte.js';
const $ = (s, w = document) => w.querySelector(s), $$ = (s, w = document) => [...w.querySelectorAll(s)];
const ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches;

// ---- Haken merken, wenn der Browser es erlaubt
const FACH = 'filamentschrank'; let gemerkt = {};
try { gemerkt = JSON.parse(localStorage.getItem(FACH)) ?? {}; } catch { /* ohne Speicher geht es auch */ }
const euro = v => v.toLocaleString('de-DE', { style: 'currency', currency: 'EUR' });
function rechne() {
  for (const korb of $$('.korb')) {
    let fehlt = 0;
    for (const laden of $$('.laden', korb)) { const offen = $$('li', laden).filter(li => !$('input', li).checked); if (offen.length) fehlt += +laden.dataset.versand; offen.forEach(li => fehlt += +li.dataset.preis); }
    $('[data-korb]', korb).textContent = fehlt ? 'noch ' + euro(fehlt) : 'alles da';
  }
  const fertig = $$('[data-schritt]').filter(x => x.checked).map(x => x.dataset.schritt);
  $$('.rolle').forEach(r => r.classList.toggle('voll', fertig.includes(r.dataset.n)));
  $('.stand').textContent = fertig.length ? `${fertig.length} von ${SCHRITTE.length} Schritten sind fertig.` : 'Noch ist kein Schritt fertig.';
}
for (const x of $$('input[type=checkbox]')) {
  x.checked = !!gemerkt[x.id]; const male = () => x.closest('.liste li')?.classList.toggle('hat', x.checked); male();
  x.addEventListener('change', () => { if (x.checked) gemerkt[x.id] = 1; else delete gemerkt[x.id]; try { localStorage.setItem(FACH, JSON.stringify(gemerkt)); } catch { /* nur für diesen Besuch */ } male(); rechne(); });
}
rechne();

// ---- Leiste zeigt, wo man gerade ist
const punkte = new Map($$('.leiste a').map(a => [a.hash.slice(1), a]));
const waechter = new IntersectionObserver(es => es.forEach(e => {
  if (!e.isIntersecting) return; punkte.forEach(a => a.removeAttribute('aria-current')); const a = punkte.get(e.target.id); if (!a) return;
  a.setAttribute('aria-current', 'true'); const l = a.parentElement; l.scrollTo({ left: a.offsetLeft - l.clientWidth / 2 + a.offsetWidth / 2, behavior: ruhig ? 'auto' : 'smooth' });
}), { rootMargin: '-30% 0px -65%' });
$$('main>section[id]').forEach(s => waechter.observe(s));

// ---- Befehle kopieren
for (const p of $$('pre')) {
  const b = document.createElement('button'); b.type = 'button'; b.textContent = 'Kopieren'; p.append(b);
  b.addEventListener('click', async () => { try { await navigator.clipboard.writeText($('code', p).textContent); b.textContent = 'Kopiert'; } catch { getSelection().selectAllChildren($('code', p)); b.textContent = 'Markiert'; } setTimeout(() => b.textContent = 'Kopieren', 1600); });
}

// ---- 3D: Programm und Modell kommen erst, wenn man sie braucht
let geladen; const lade = () => geladen ??= import('./ansicht.js').then(async m => ({ Ansicht: m.Ansicht, modell: await m.ladeModell('modell.json') })).catch(e => { geladen = null; throw e; });
const laufe = (von, bis, ms, mach) => new Promise(ok => { if (ruhig) { mach(bis); return ok(); } const t0 = performance.now(), takt = t => { const k = Math.min(1, Math.max(0, (t - t0) / ms)); mach(von + (bis - von) * (1 - (1 - k) ** 3)); k < 1 ? requestAnimationFrame(takt) : ok(); }; requestAnimationFrame(takt); });
const FEHLT = 'Das 3D-Modell ließ sich nicht laden. Lade die Seite neu, die Bilder gehen auch so.';

const buehne = $('#buehne'), zug = $('#zug'); let A = null, art = 'offen', etappe = 3;
const E2 = ['changer*', 'hose*', 'controller', 'display', 'outlet', 'row_geladen.r*', 'row_mitte.r*'], E3 = ['dryer*', 'shield', 'heater', 'vents*', 'drying*'], VORN = ['door_*', 'pane*', 'clamp*', 'handle*', 'strip', 'hinge_cups*', 'seal'];
const einstellung = () => ({ drucker: true, gebohrt: ['side_right_zu*', ...(etappe > 1 ? ['top_board_zu*'] : []), ...(etappe > 2 ? ['side_left_zu*'] : [])], aufRohren: etappe < 2, ohne: [...(etappe < 2 ? E2 : []), ...(etappe < 3 ? E3 : []), ...(art === 'schnitt' ? VORN : [])], glas: art === 'schnitt' ? ['top_board', 'side_left', 'body_screws_left*', 'tube_caps_left*', 'rail', 'hinge_arms_left*', 'side_lights*', 'top_light'] : [] });
const GESAMT = { von: [-.42, -1, .3], auf: [180, 120, 760], hoch: 2050 };
async function starte() {
  if (A || buehne.dataset.laeuft) return; buehne.dataset.laeuft = 1; $('.lade', buehne).textContent = '3D-Modell wird geladen';
  try { const { Ansicht, modell } = await lade(); A = new Ansicht($('canvas', buehne), modell); A.groesse(); A.zeige({ ...einstellung(), offen: .85 }); A.kamera(GESAMT); A.male(); buehne.classList.add('da'); $('.lade', buehne).textContent = ''; }
  catch (e) { console.error(e); $('.lade', buehne).textContent = FEHLT; }
  delete buehne.dataset.laeuft;
}
new IntersectionObserver((es, w) => { if (es.some(e => e.isIntersecting)) { w.disconnect(); starte(); } }, { rootMargin: '200px' }).observe(buehne);
const druecke = (knopf, feld) => $$(`[data-${feld}]`, knopf.parentElement).forEach(b => b.setAttribute('aria-pressed', b === knopf));
$$('.wahl [data-a]').forEach(b => b.addEventListener('click', async () => { druecke(b, 'a'); art = b.dataset.a; await starte(); if (!A) return; const ziel = art === 'zu' ? 0 : .85; A.zeige(einstellung()); laufe(A.stand.offen, ziel, 900, v => A.zeige({ offen: v })); }));
$$('.wahl [data-e]').forEach(b => b.addEventListener('click', async () => { druecke(b, 'e'); etappe = +b.dataset.e; await starte(); A?.zeige(einstellung()); }));
zug.addEventListener('input', async () => {
  await starte(); if (!A) return; const neu = zug.value / 100, z = A.steuer.target, k = (1 + .75 * neu) / (1 + .75 * A.stand.zug);   // weiter weg, damit alles im Bild bleibt
  A.kam.position.sub(z).multiplyScalar(k).add(z); A.steuer.update(); A.zeige({ zug: neu });
});

const kiste = $('#bau3d'); let B = null, nr = 1, zusammen = false;
function schritt(n) {
  nr = n; zusammen = false; const s = SCHRITTE[n - 1], li = $('#schritt-' + n); $('#bau3d-titel').textContent = `${n}. ${li.querySelector('h4').lastChild.textContent.trim()}`;
  $('.dworte', kiste).replaceChildren(...$$('.schrauben, .worte > ul, .achtung', li).map(x => x.cloneNode(true)));
  $('[data-geh="-1"]').disabled = n < 2; $('[data-geh="1"]').disabled = n === SCHRITTE.length; const k = $('[data-zusammen]'); k.hidden = !s.zug; k.textContent = 'Zusammensetzen';
  if (!B) return; B.stand = {}; B.zeige({ ...s }); B.kamera(s);
}
async function drehe(n) {
  if (!kiste.open) kiste.showModal(); schritt(n); if (B) { B.groesse(); return B.bitte(); }
  const l = $('.lade', kiste); l.textContent = '3D-Modell wird geladen';
  try { const { Ansicht, modell } = await lade(); if (!kiste.open) return; B = new Ansicht($('.platz canvas'), modell); B.groesse(); schritt(nr); l.textContent = ''; } catch (e) { console.error(e); l.textContent = FEHLT; }
}
$$('[data-dreh]').forEach(b => b.addEventListener('click', () => drehe(+b.dataset.dreh)));
$$('[data-geh]').forEach(b => b.addEventListener('click', () => schritt(nr + +b.dataset.geh)));
$('[data-zusammen]').addEventListener('click', e => { if (!B) return; zusammen = !zusammen; e.target.textContent = zusammen ? 'Auseinanderziehen' : 'Zusammensetzen'; laufe(B.stand.zug, zusammen ? 0 : 1, 1100, v => B.zeige({ zug: v })); });
$('[data-zu]').addEventListener('click', () => kiste.close()); kiste.addEventListener('click', e => { if (e.target === kiste) kiste.close(); });
kiste.addEventListener('close', () => $('#schritt-' + nr)?.scrollIntoView({ block: 'nearest' }));
