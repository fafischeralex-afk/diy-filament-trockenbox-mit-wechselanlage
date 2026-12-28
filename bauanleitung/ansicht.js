// 3D-Ansicht für die Seite und für die Schrittbilder. Achsen im Modell: x rechts, y nach hinten, z nach oben, alles in mm.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';

const V = (x, y, z) => new THREE.Vector3(x, z, -y);
const bytes = (s, T) => { const a = Uint8Array.from(atob(s), c => c.charCodeAt(0)); return new T(a.buffer); };
const passt = (id, liste) => !!liste && liste.some(m => (m.endsWith('*') ? id.startsWith(m.slice(0, -1)) : id === m));

const BRETT = new Set(['seite_links', 'seite_rechts', 'boden', 'rueckwand', 'querleiste', 'sockel', 'tuer']);
const SCHRAUBE = new Set(['konfirmat', 'holzschraube']);
const METALL = new Set(['rohr', 'schiene', 'wagen', 'scharniertopf', 'scharnierarm', 'moebelwinkel', 'winkel', 'hitzeschild', 'riemenrad', 'heizer', 'eckwinkel', 'traeger', 'netzteilbuegel']);
const TUER = /^(door|pane|clamp|handle|hinge_cups)_(left|right)|^strip$/;

// So weit rücken die Teile beim Auseinanderziehen, die erste passende Zeile zählt
const WEG = [
  ['wall_brackets*', 0, 0, 620], ['printer', 0, 0, 700], ['outlet', 0, 0, 560], ['top_board', 0, 0, 420], ['top_brackets*', 0, 0, 230], ['rail_screws*', 0, 0, 120], ['rail', 0, -160, 90],
  ['body_screws_left*', -620, 0, 0], ['body_screws_right*', 620, 0, 0], ['tube_caps_left*', -760, 0, 0], ['tube_caps_right*', 760, 0, 0], ['vents*', -700, 0, 0], ['side_left', -430, 0, 0], ['side_right', 430, 0, 0],
  ['air_fan', 330, 0, 0], ['air_ports[0]', 560, 0, 0], ['air_ports[1]', 560, 0, 0], ['air_hoses*', 690, 0, 0], ['air_ports*', 830, 0, 0], ['air_unit', 960, 0, 0],
  ['back_screws*', 0, 700, 0], ['back', 0, 520, 0], ['handle*', 0, -1120, 0], ['door*', 0, -980, 0], ['hinge_cups*', 0, -860, 0], ['strip', 0, -840, 0], ['pane*', 0, -800, 0], ['clamp*', 0, -700, 0], ['seal', 0, -560, 0], ['hinge_arms_left*', -330, -120, 0], ['hinge_arms_right*', 330, -120, 0],
  ['side_lights*[0]', -300, -60, 0], ['side_lights*[1]', 300, -60, 0], ['top_light', 0, -120, 60],
  ['row_geladen.p*', 0, -330, 60], ['row_geladen.r*', 0, -180, 20], ['row_mitte.p*', 0, -330, 0], ['row_mitte.r*', 0, -180, -30], ['row_lager*', 0, -330, -40],
  ['changer*', 0, -60, 180], ['hose*', 0, -60, 90], ['controller', 0, -60, 260], ['display', 0, -260, 200], ['fuses', -60, 0, 160],
  ['dryer_lid', 0, -560, 0], ['drying*', 0, -420, 0], ['heater', 0, -160, 0], 
  ['plinth', 0, -330, -60], ['floor', 0, 0, -140], ['gland', 0, 0, -200], ['supply_straps*', 0, 0, -420], ['supply', 0, 0, -330]
];
const trifft = (id, muster) => muster.includes('*[') ? id.startsWith(muster.split('*')[0]) && id.endsWith(muster.split('*')[1]) : passt(id, [muster]);
const wegVon = (id, liste) => (liste.find(w => trifft(id, w[0])) ?? [0, 0, 0, 0]).slice(1);

export async function ladeModell(url) {
  const d = await (await fetch(url)).json();
  const formen = d.shapes.map(s => {
    const q = bytes(s.p, Uint16Array), n = q.length / 3, p = new Float32Array(q.length);
    for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) p[3 * i + k] = s.o[k] + q[3 * i + k] * s.s;
    const g = new THREE.BufferGeometry();
    g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(bytes(s.n, Int8Array), 3, true));
    g.setIndex(new THREE.BufferAttribute(bytes(s.i, n < 65536 ? Uint16Array : Uint32Array), 1));
    s.g.forEach(([a, c], i) => g.addGroup(a, c, i)); g.computeBoundingBox();
    return g;
  });
  return { teile: d.bodies.map(b => { const m = b.m; return { id: b.id, art: b.f, form: formen[b.s], farben: b.c, lage: new THREE.Matrix4().set(m[0], m[3], m[6], m[9], m[1], m[4], m[7], m[10], m[2], m[5], m[8], m[11], 0, 0, 0, 1) }; }) };
}

const misch = (a, b, t) => new THREE.Color(a).lerp(new THREE.Color(b), t);
const hell = c => { const k = new THREE.Color(c); return .3 * k.r + .6 * k.g + .1 * k.b; };

export class Ansicht {
  constructor(leinwand, modell, { festesBild = false } = {}) {
    this.leinwand = leinwand; this.fest = festesBild; this.stand = { offen: 0, zug: 0 };
    const r = this.renderer = new THREE.WebGLRenderer({ canvas: leinwand, antialias: true, alpha: true, preserveDrawingBuffer: festesBild });
    r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.setPixelRatio(festesBild ? 1 : Math.min(devicePixelRatio, 2));
    const s = this.szene = new THREE.Scene();
    s.add(new THREE.HemisphereLight('#ffffff', '#b9bdb8', 2.1));
    const l = this.licht = new THREE.DirectionalLight('#fff6ea', 2.3); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); l.shadow.bias = -.0005; l.shadow.normalBias = 1.5; l.shadow.radius = 4;
    Object.assign(l.shadow.camera, { left: -1500, right: 1500, top: 1500, bottom: -1500, near: 100, far: 7000 }); s.add(l, l.target);
    const l2 = new THREE.DirectionalLight('#dfe9ff', .8); l2.position.copy(V(2200, -1600, 700)); s.add(l2);
    this.boden = new THREE.Mesh(new THREE.CircleGeometry(2600, 64), new THREE.ShadowMaterial({ opacity: .16 })); this.boden.rotation.x = -Math.PI / 2; this.boden.receiveShadow = true; s.add(this.boden);
    this.kam = new THREE.PerspectiveCamera(26, 4 / 3, 60, 16000);
    this.wurzel = new THREE.Group(); this.wurzel.rotation.x = -Math.PI / 2; s.add(this.wurzel);
    this.kanten = new Map(); this.stoffe = new Map(); this.netze = modell.teile.map(t => this.netz(t)); this.stopfen(); this.drucker();
    if (!festesBild) {
      const c = this.steuer = new OrbitControls(this.kam, leinwand); c.enableDamping = true; c.dampingFactor = .12; c.minDistance = 300; c.maxDistance = 9000; c.addEventListener('change', () => this.bitte());
      new ResizeObserver(() => this.groesse()).observe(leinwand.parentElement);
    }
  }
  netz(t) {
    const m = new THREE.Mesh(t.form, []); m.matrixAutoUpdate = false; m.castShadow = m.receiveShadow = true; m.userData = t;
    if (!this.kanten.has(t.form)) this.kanten.set(t.form, new THREE.EdgesGeometry(t.form, 32));
    const k = new THREE.LineSegments(this.kanten.get(t.form), this.linie('#1c1f21', .55)); m.add(k); m.kante = k; this.wurzel.add(m); return m;
  }
  linie(f, o) { const k = 'l' + f + o; if (!this.stoffe.has(k)) this.stoffe.set(k, new THREE.LineBasicMaterial({ color: f, transparent: true, opacity: o })); return this.stoffe.get(k); }
  stoff(art, farbe, weise) {
    const k = art + farbe + weise; if (this.stoffe.has(k)) return this.stoffe.get(k);
    const o = { color: farbe, roughness: METALL.has(art) ? .42 : .6, metalness: METALL.has(art) ? .35 : 0, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 };
    if (art === 'deckplatte') o.color = '#c1935c';
    if (BRETT.has(art)) o.color = '#26282b';
    if (weise === 'neu') {
      if (SCHRAUBE.has(art)) Object.assign(o, { color: '#1f62c9', metalness: 0 });
      else if (BRETT.has(art)) o.color = '#d9924a';
      else if (art === 'rohrkappe') o.color = '#e2571e';
      else if (hell(farbe) < .035) o.color = '#4a5a66';
    } else if (weise === 'alt') Object.assign(o, { color: misch(o.color, '#eef1ef', .8), metalness: 0, roughness: .9 });
    else if (weise === 'glas') Object.assign(o, { color: misch(o.color, '#dfe6e4', .7), metalness: 0, transparent: true, opacity: .16, depthWrite: false });
    if (art === 'lichtleiste' && weise !== 'alt') Object.assign(o, { emissive: '#ffe2ae', emissiveIntensity: .7 });
    if (art === 'scheibe') Object.assign(o, { color: weise === 'neu' ? '#8fc6da' : '#cfe0e4', transparent: true, opacity: weise === 'neu' ? .5 : .2, roughness: .1, depthWrite: false });
    if (art === 'schlauch' && weise !== 'alt') Object.assign(o, { transparent: true, opacity: .85 });
    const s = new THREE.MeshStandardMaterial(o); this.stoffe.set(k, s); return s;
  }
  stopfen() {   // L1, L2, H1, H2 und das Loch in der Arbeitsplatte bohrt man erst später: bis dahin füllt ein Stück Brett sie aus, und der gezeichnete Lochrand ist weg
    for (const [brett, nr, art, farbe, x, y, z, dicke] of [['side_left', 1, 'seite_links', '#2b2d30', -476.5, 320, 152, 19], ['side_left', 2, 'seite_links', '#2b2d30', -476.5, 320, 292, 19], ['side_right', 1, 'seite_rechts', '#2b2d30', 476.5, 400, 150, 19], ['side_right', 2, 'seite_rechts', '#2b2d30', 476.5, 400, 420, 19], ['top_board', 1, 'deckplatte', '#b98a54', 370, 110, 1031, 38]]) {
      const quer = art !== 'deckplatte', eltern = this.netze.find(n => n.userData.id === brett), p = eltern.kante.geometry.attributes.position, v = new THREE.Vector3(), rand = [], rest = [];
      const imLoch = i => { v.fromBufferAttribute(p, i).applyMatrix4(eltern.userData.lage); return Math.hypot(v.y - y, quer ? v.z - z : v.x - x) < 19; };
      for (let i = 0; i < p.count; i += 2) (imLoch(i) && imLoch(i + 1) ? rand : rest).push(...p.array.slice(3 * i, 3 * i + 6));
      const linien = a => new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(a, 3));
      eltern.kante.geometry = linien(rest); const r = new THREE.LineSegments(linien(rand), eltern.kante.material); eltern.add(r);
      const g = new THREE.CylinderGeometry(18.6, 18.6, dicke + .4, 64); g.rotateX(Math.PI / 2); if (quer) g.rotateY(Math.PI / 2);
      const m = this.netz({ id: brett + '_zu_' + nr, art, form: g, farben: Array(3).fill(farbe), lage: new THREE.Matrix4().makeTranslation(x, y, z) }); m.kante.removeFromParent(); m.castShadow = false; m.stopfen = brett; m.rand = r; r.von = eltern; this.netze.push(m);
    }
  }
  drucker() {   // einfacher Platzhalter für irgendeinen Drucker, nur für die Größe
    const g = new THREE.Group(), T = 1050, x = -40, y = 300, B = (a, b, c, d, e, f, farbe) => { const m = new THREE.Mesh(new THREE.BoxGeometry(b - a, d - c, f - e), new THREE.MeshStandardMaterial({ color: farbe, roughness: .6 })); m.position.set((a + b) / 2, (c + d) / 2, (e + f) / 2); m.castShadow = m.receiveShadow = true; g.add(m); };
    B(x - 205, x + 205, y - 200, y + 200, T + 6, T + 78, '#3a4046'); for (const s of [-1, 1]) B(x + s * 190 - 18, x + s * 190 + 18, y + 20, y + 60, T + 70, T + 516, '#4a5157');
    B(x - 208, x + 208, y + 20, y + 60, T + 480, T + 516, '#4a5157'); B(x - 195, x + 195, y, y + 20, T + 205, T + 235, '#4a5157'); B(x - 125, x + 125, y - 135, y + 115, T + 90, T + 112, '#23272a'); B(x - 28, x + 28, y - 52, y, T + 170, T + 250, '#e2571e');
    g.matrixAutoUpdate = false; g.userData = { id: 'printer', art: 'drucker', lage: new THREE.Matrix4() }; this.wurzel.add(g); this.netze.push(g);
  }
  /* s: neu / alt / glas = Listen von Teilenamen (nur dann Schrittansicht), ohne = versteckte Teile, offen 0..1 = Türen, zug 0..1 = auseinandergezogen, weg = eigene Wege für den Schritt */
  zeige(s) {
    Object.assign(this.stand, s); const z = this.stand, schritt = !!z.neu, wege = z.weg ?? WEG, tuer = z.offen * 105 * Math.PI / 180;
    for (const m of this.netze) {
      const { art, farben, lage } = m.userData, id = m.stopfen ?? m.userData.id;   // ein Stopfen gehört zu seinem Brett
      const weise = !schritt ? (passt(id, z.glas) ? 'glas' : 'echt') : passt(id, z.neu) ? 'neu' : passt(id, z.glas) ? 'glas' : passt(id, z.alt) ? 'alt' : null;
      m.visible = weise !== null && !passt(id, z.ohne) && (schritt || id !== 'printer' || !!z.drucker) && !(m.stopfen && (weise === 'glas' || passt(m.userData.id, z.gebohrt))); if (m.rand) { m.rand.visible = !m.visible; m.rand.material = m.rand.von.kante.material; } if (!m.visible) continue;
      const M = new THREE.Matrix4();
      if (z.zug > 0 && (!schritt || weise === 'neu')) M.makeTranslation(...wegVon(id, wege).map(a => a * z.zug));
      if (tuer && TUER.test(id)) { const li = /left/.test(id), a = V3(li ? -483 : 483, 5, 0); M.multiply(new THREE.Matrix4().makeTranslation(a.x, a.y, 0)).multiply(new THREE.Matrix4().makeRotationZ(li ? -tuer : tuer)).multiply(new THREE.Matrix4().makeTranslation(-a.x, -a.y, 0)); }
      if (z.aufRohren && /^row_(geladen|mitte)\.p/.test(id)) {   // ohne Aufwickler liegt die Rolle direkt auf den Rohren
        const b = m.geometry.boundingBox, r = Math.max(b.max.x - b.min.x, b.max.y - b.min.y, b.max.z - b.min.z) / 2, g = r + 19.5, h = r + 32.5, q = (g * g - h * h + 22500) / 300;
        M.premultiply(new THREE.Matrix4().makeTranslation(0, 66 - q, Math.sqrt((r + 10.65) ** 2 - 1764) - 26 - Math.sqrt(g * g - q * q)));
      }
      m.matrix.copy(M.multiply(lage)); m.matrixWorldNeedsUpdate = true;
      if (art === 'drucker') { for (const c of m.children) { c.material.transparent = false; } continue; }
      m.material = farben.map(f => this.stoff(art, f, weise)); m.castShadow = weise !== 'glas' && art !== 'scheibe'; m.renderOrder = weise === 'glas' ? 3 : art === 'scheibe' ? 2 : 0;
      if (m.stopfen) continue;
      m.kante.material = weise === 'neu' ? this.linie('#1c1f21', .75) : weise === 'echt' ? this.linie(BRETT.has(art) ? '#6d747a' : '#1c1f21', .4) : this.linie('#7e8886', weise === 'glas' ? .45 : .55);
      m.kante.visible = art !== 'schlauch' && !(weise === 'echt' && art === 'dichtung');
    }
    this.boden.visible = !z.unten; this.bitte();
  }
  /* von = Richtung zur Kamera, auf = Blickpunkt, hoch = sichtbare Höhe in mm */
  kamera({ von, auf, hoch }) {
    const h = V(...von).normalize(), ziel = V(...auf), a = this.kam.aspect, sicht = hoch * Math.max(1, (4 / 3) / a);
    this.kam.position.copy(ziel).addScaledVector(h, sicht / 2 / Math.tan(this.kam.fov * Math.PI / 360)); this.kam.up.set(0, 1, 0); this.kam.lookAt(ziel);
    this.licht.position.copy(ziel).add(von[2] < 0 ? V(-900, -2200, -2200) : V(-1300, -2300, 2900)); this.licht.target.position.copy(ziel);
    if (this.steuer) { this.steuer.target.copy(ziel); this.steuer.update(); } this.letzte = { von, auf, hoch }; this.bitte();
  }
  groesse(b = this.leinwand.parentElement.clientWidth, h = this.leinwand.parentElement.clientHeight) {
    if (!b || !h) return; const alt = this.kam.aspect; this.renderer.setSize(b, h, this.fest); if (!this.fest) this.leinwand.style.cssText += ';width:100%;height:100%';
    this.kam.aspect = b / h; this.kam.updateProjectionMatrix(); if (this.letzte && Math.abs(alt - b / h) > .01) this.kamera(this.letzte); this.bitte();
  }
  bitte() { if (this.fest) return; if (this.wartet) return; this.wartet = requestAnimationFrame(() => { this.wartet = 0; const mehr = this.steuer?.update(); this.male(); if (mehr) this.bitte(); }); }
  male() { this.renderer.render(this.szene, this.kam); }
  ende() { cancelAnimationFrame(this.wartet); this.steuer?.dispose(); this.renderer.dispose(); }
}
const V3 = (x, y, z) => ({ x, y, z });
