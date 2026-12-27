import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { FullScreenQuad } from 'three/addons/postprocessing/Pass.js';

const b64 = (s, T) => { const a = Uint8Array.from(atob(s), c => c.charCodeAt(0)); return new T(a.buffer); };
let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
const V = (x, y, z) => new THREE.Vector3(x, z, -y);            // model axes: x right, y back, z up

function woodTexture(base, dark, plies) {
  const c = document.createElement('canvas'); c.width = 2048; c.height = 512; const g = c.getContext('2d');
  g.fillStyle = base; g.fillRect(0, 0, 2048, 512);
  for (let i = 0; i < 1500; i++) {
    const y = rnd() * 512, x = rnd() * 2048 - 300, l = 200 + rnd() * 1300, a = .03 + rnd() * .1;
    g.strokeStyle = rnd() < .75 ? dark : '#ffffff'; g.globalAlpha = rnd() < .75 ? a : a * .5; g.lineWidth = .6 + rnd() * 2;
    g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + l * .3, y + rnd() * 6 - 3, x + l * .6, y + rnd() * 6 - 3, x + l, y + rnd() * 4 - 2); g.stroke();
  }
  if (plies) { g.globalAlpha = .13; g.fillStyle = dark; for (let k = 0; k < 6; k++) g.fillRect(0, k * 86, 2048, 1.5); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
}

export async function shoot(cfg) {
  const { width: W, height: H, samples: N } = cfg;
  const canvas = document.createElement('canvas'); document.body.append(canvas);
  const renderer = new THREE.WebGLRenderer({ canvas, preserveDrawingBuffer: true, antialias: false, powerPreference: 'high-performance' });
  renderer.setPixelRatio(1); renderer.setSize(W, H, false);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.shadowMap.autoUpdate = true;
  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(renderer); scene.environment = pm.fromScene(new RoomEnvironment(), .03).texture;
  scene.environmentIntensity = cfg.env;

  // ---- materials
  const oak = woodTexture('#b98a54', '#6e4a22'), birch = woodTexture('#cfae7c', '#9a7746');
  const mats = {};
  const material = (file, mat, col) => mats[file + mat + col] ??= (() => {
    const o = { color: col, roughness: .55, metalness: 0 };
    if (['deckplatte', 'griff'].includes(file)) Object.assign(o, { color: '#ffffff', map: oak, roughness: .5 });
    else if (file === 'wange') Object.assign(o, { color: '#ffffff', map: birch, roughness: .6 });
    else if (['schrank', 'tuer', 'klemmrahmen'].includes(file)) Object.assign(o, { color: '#1b1d1f', roughness: .5, metalness: .25 });
    else if (['rohr', 'zugrohr', 'schiene', 'wagen', 'splint', 'hitzeschild', 'kassette', 'riemenrad', 'heizer'].includes(file)) Object.assign(o, { roughness: .38, metalness: .8 });
    else if (file === 'trockner') Object.assign(o, { roughness: .45, metalness: .45 });
    else if (file.startsWith('rolle_')) Object.assign(o, { roughness: .38 });
    else if (file === 'lichtleiste') Object.assign(o, { color: '#fff4dc', emissive: '#ffe9c4', emissiveIntensity: cfg.led ? cfg.ledGlow : .25 });
    else if (file === 'anzeige' && col !== '#2a2d30') Object.assign(o, { emissive: col, emissiveIntensity: cfg.led ? .9 : .5, roughness: .2 });
    if (file === 'scheibe') return new THREE.MeshPhysicalMaterial({ color: '#e8f1f4', transparent: true, opacity: cfg.glass ?? .07, roughness: .04, metalness: 0, depthWrite: false, side: THREE.DoubleSide, envMapIntensity: .8 });
    if (file === 'schlauch') Object.assign(o, { roughness: .35, transparent: true, opacity: .75 });
    return new THREE.MeshStandardMaterial(o);
  })();

  // ---- the cabinet from the design
  const data = await (await fetch(cfg.model)).json(); const geoms = {};
  const root = new THREE.Group(); root.rotation.x = -Math.PI / 2; scene.add(root);
  for (const b of data.bodies) {
    const g = geoms[b.shape] ??= (() => {
      const s = data.shapes[b.shape], g = new THREE.BufferGeometry(), p = b64(s.p, Float32Array), n = b64(s.n, Float32Array);
      g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(n, 3));
      g.setIndex(new THREE.BufferAttribute(b64(s.i, Uint32Array), 1)); g.computeBoundingBox();
      const d = g.boundingBox.getSize(new THREE.Vector3()).toArray(), L = d.indexOf(Math.max(...d)), uv = new Float32Array(p.length / 3 * 2);   // grain along the longest side
      for (let i = 0; i < p.length / 3; i++) { const a = [Math.abs(n[3 * i]), Math.abs(n[3 * i + 1]), Math.abs(n[3 * i + 2])], k = a.indexOf(Math.max(...a)); const other = [0, 1, 2].filter(q => q !== L && q !== k)[0]; uv[2 * i] = p[3 * i + L] / 900; uv[2 * i + 1] = p[3 * i + other] / 260 + k * .31; }
      g.setAttribute('uv', new THREE.BufferAttribute(uv, 2)); return g;
    })();
    const groups = new Map(); for (const [f, c, col] of b.cols) (groups.get(col) ?? groups.set(col, []).get(col)).push([f, c]);
    const mesh = new THREE.Mesh(g.clone(), []); mesh.geometry.clearGroups(); mesh.material = [];
    for (const [col, list] of groups) { const mi = mesh.material.push(material(b.file, b.mat, col)) - 1; for (const [f, c] of list) mesh.geometry.addGroup(f * 3, c * 3, mi); }
    mesh.matrixAutoUpdate = false; mesh.matrix.fromArray(b.m); const clear = b.file === 'scheibe';
    mesh.castShadow = !clear && b.file !== 'lichtleiste'; mesh.receiveShadow = !clear; mesh.renderOrder = clear ? 5 : 0; if (cfg.hide?.includes(b.id)) mesh.visible = false; root.add(mesh);
  }

  // ---- the room
  const std = (color, roughness = .8, metalness = 0, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, metalness, ...extra });
  const add = (geo, mat, x, y, z, o = {}) => { const m = new THREE.Mesh(geo, mat); m.position.copy(V(x, y, z)); if (o.rx) m.rotation.x = o.rx; if (o.ry) m.rotation.y = o.ry; if (o.rz) m.rotation.z = o.rz; m.castShadow = o.cast ?? true; m.receiveShadow = true; scene.add(m); return m; };
  const box = (x0, x1, y0, y1, z0, z1, mat, r = 0) => add(r ? new RoundedBoxGeometry(x1 - x0, z1 - z0, y1 - y0, 4, r) : new THREE.BoxGeometry(x1 - x0, z1 - z0, y1 - y0), mat, (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2);
  const floorTex = woodTexture(cfg.floor ?? '#a58a6b', '#5b442b', true); floorTex.repeat.set(7, 7);
  const floor = add(new THREE.PlaneGeometry(9000, 9000), std('#ffffff', .62, 0, { map: floorTex }), 0, 0, 0, { rx: -Math.PI / 2, cast: false });
  add(new THREE.PlaneGeometry(9000, 4000), std(cfg.wall ?? '#cfcac1', .95), 0, 420, 2000, { cast: false });
  box(-4500, 4500, 406, 420, 0, 60, std('#e9e6df', .6));

  if (cfg.printer) {        // simple stand-in for any printer on a table, only for scale
    const dark = std('#202326', .5, .2), alu = std('#2b2f33', .45, .4), wood = std('#ffffff', .55, 0, { map: oak }), or = std('#e8622a', .45);
    const X = 600, T = 760; { const m = box(X, X + 860, -190, 395, T - 28, T, wood, 3); }
    for (const x of [X + 30, X + 800]) for (const y of [-165, 345]) box(x, x + 30, y, y + 30, 0, T - 28, dark);
    const px = X + 430, py = 110;
    box(px - 205, px + 205, py - 200, py + 200, T + 8, T + 78, dark, 12); box(px + 60, px + 165, py - 203, py - 198, T + 22, T + 64, std('#0c1a22', .2, 0, { emissive: '#2f94e0', emissiveIntensity: .55 }));
    for (const s of [-1, 1]) box(px + s * 190 - 18, px + s * 190 + 18, py + 20, py + 60, T + 70, T + 560, alu, 3);
    box(px - 208, px + 208, py + 20, py + 60, T + 540, T + 576, alu, 3); box(px - 195, px + 195, py + 0, py + 20, T + 205, T + 235, alu, 2);
    box(px - 125, px + 125, py - 135, py + 115, T + 104, T + 112, std('#17191b', .65, .1), 2); box(px - 118, px + 118, py - 120, py + 100, T + 90, T + 103, std('#8f979d', .4, .6));
    box(px - 28, px + 28, py - 52, py + 0, T + 185, T + 262, or, 6); add(new THREE.CylinderGeometry(9, 2.5, 16, 24), std('#c9a24a', .3, .9), px, py - 28, T + 178);
    const prof = [[0, 0], [26, 0], [40, 8], [47, 24], [45, 42], [34, 56], [29, 58]].map(p => new THREE.Vector2(...p)), sp = new THREE.SplineCurve(prof.slice(1)).getPoints(48); sp.unshift(prof[0]);
    const lg = new THREE.LatheGeometry(sp, 64).toNonIndexed(), pos = lg.attributes.position, col = new Float32Array(pos.count * 3), pal = ['#2b6ad6', '#3aa655', '#f7cf2e', '#f07a22', '#d12f2f', '#9c3fb5'].map(c => new THREE.Color(c));
    for (let i = 0; i < pos.count; i += 3) { const y = (pos.getY(i) + pos.getY(i + 1) + pos.getY(i + 2)) / 3, c = pal[Math.min(5, Math.floor(y / 58.01 * 6))]; for (let k = 0; k < 3; k++) c.toArray(col, (i + k) * 3); }
    lg.setAttribute('color', new THREE.BufferAttribute(col, 3)); add(lg, std('#ffffff', .4, 0, { vertexColors: true }), px, py - 28, T + 113);
    const path = new THREE.CatmullRomCurve3([[466, 100, 946], [500, 100, 948], [600, 80, 1010], [720, 40, 1240], [860, 40, 1430], [980, 60, 1390], [px, py - 24, T + 262]].map(p => V(...p)), false, 'centripetal');
    add(new THREE.TubeGeometry(path, 160, 3.2, 12), std('#f3f4f2', .35, 0, { emissive: '#777777', emissiveIntensity: .15 }), 0, 0, 0);
  }
  if (cfg.plant) {
    const px = -760, py = 150; add(new THREE.CylinderGeometry(105, 82, 210, 48), std('#d9d2c4', .8), px, py, 105); add(new THREE.CylinderGeometry(97, 97, 4, 48), std('#3a2c20', 1), px, py, 205);
    const leaf = new THREE.SphereGeometry(1, 20, 14), greens = ['#2f6b3a', '#3a7c45', '#285c33', '#4a8d52'];
    for (let i = 0; i < 46; i++) { const a = i * 2.39996, h = 235 + i * 11.5 + rnd() * 20, r = 40 + 105 * Math.sin(Math.PI * Math.min(1, (i + 8) / 58)); const m = add(leaf, std(greens[i % 4], .6), px + Math.cos(a) * r, py + Math.sin(a) * r * .8, h); m.scale.set(66, 9, 26); m.rotation.set(0, a, .55 + rnd() * .3); }
    add(new THREE.CylinderGeometry(7, 9, 560, 12), std('#5a4430', .9), px, py, 470);
  }

  // ---- lights, sampled anew for every frame
  const mk = (size, far) => { const l = new THREE.DirectionalLight('#fff', 1); l.castShadow = true; l.shadow.mapSize.set(2048, 2048); Object.assign(l.shadow.camera, { left: -size, right: size, top: size, bottom: -size, near: 100, far }); l.shadow.bias = -.0004; l.shadow.normalBias = 1.2; l.shadow.radius = 1.5; scene.add(l, l.target); return l; };
  const sky = mk(1700, 9000), key = mk(1700, 9000); const mid = V(200, 100, 600); sky.target.position.copy(mid); key.target.position.copy(mid);
  const led = []; if (cfg.led) for (let k = 0; k < 3; k++) { const l = new THREE.SpotLight('#ffdfb0', 1, 0, 1.35, 1, 2); l.castShadow = true; l.shadow.mapSize.set(1024, 1024); l.shadow.bias = -.001; l.shadow.normalBias = 1; l.shadow.camera.near = 8; l.shadow.camera.far = 2500; scene.add(l, l.target); led.push(l); }
  const lamp = new THREE.PointLight(cfg.lampColor ?? '#ffb469', cfg.lamp ?? 0, 0, 2); if (cfg.lamp) { lamp.position.copy(V(...(cfg.lampAt ?? [-1900, -700, 1700]))); lamp.castShadow = false; scene.add(lamp); }

  const cam = new THREE.PerspectiveCamera(cfg.fov, W / H, 50, 20000); cam.position.copy(V(...cfg.eye)); cam.lookAt(V(...cfg.look)); cam.updateMatrixWorld();
  if (cfg.shift) { }
  const rt = o => new THREE.WebGLRenderTarget(W, H, { type: THREE.FloatType, format: THREE.RGBAFormat, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, depthBuffer: !!o });
  const frame = rt(true); let acc = rt(), next = rt();
  const vs = 'varying vec2 u; void main(){ u=uv; gl_Position=vec4(position.xy,0.,1.); }';
  const mix = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { a: { value: null }, b: { value: null }, k: { value: 0 } }, vertexShader: vs, fragmentShader: 'varying vec2 u; uniform sampler2D a,b; uniform float k; void main(){ vec3 n=min(texture2D(b,u).rgb,vec3(12.)); gl_FragColor=vec4(mix(texture2D(a,u).rgb,n,k),1.); }' }));
  const out = new FullScreenQuad(new THREE.ShaderMaterial({ uniforms: { a: { value: null }, e: { value: cfg.exposure }, px: { value: new THREE.Vector2(1 / W, 1 / H) }, bloom: { value: cfg.bloom ?? 0 } }, vertexShader: vs,
    fragmentShader: `varying vec2 u; uniform sampler2D a; uniform float e,bloom; uniform vec2 px;
      vec3 aces(vec3 x){ mat3 m1=mat3(0.59719,0.07600,0.02840,0.35458,0.90834,0.13383,0.04823,0.01566,0.83777), m2=mat3(1.60475,-0.10208,-0.00327,-0.53108,1.10813,-0.07276,-0.07367,-0.00605,1.07602); vec3 v=m1*x; vec3 q=v*(v+0.0245786)-0.000090537, r=v*(0.983729*v+0.4329510)+0.238081; return clamp(m2*(q/r),0.,1.); }
      void main(){ vec3 c=texture2D(a,u).rgb; if(bloom>0.){ vec3 s=vec3(0.); float w=0.; for(int i=0;i<48;i++){ float t=float(i)*2.39996, r=sqrt(float(i)+.5)*9.; vec2 d=vec2(cos(t),sin(t))*r; float g=exp(-r*r/1800.); s+=max(min(texture2D(a,u+d*px).rgb,vec3(6.))-1.1,0.)*g; w+=g; } c+=bloom*s/w; }
        c=aces(c*e/0.6); vec3 lo=c*12.92, hi=1.055*pow(c,vec3(1./2.4))-.055; gl_FragColor=vec4(mix(hi,lo,step(c,vec3(.0031308))),1.); }` }));
  const halton = (i, b) => { let f = 1, r = 0; while (i > 0) { f /= b; r += f * (i % b); i = Math.floor(i / b); } return r; };
  for (let i = 0; i < N; i++) {
    const a = 2 * Math.PI * halton(i + 1, 2), u = halton(i + 1, 3), z = .12 + .88 * u, r = Math.sqrt(1 - z * z); let y = -Math.abs(Math.sin(a) * r);   // half dome on the room's side of the wall
    sky.position.copy(mid).add(V(Math.cos(a) * r, y, z).multiplyScalar(4500)); sky.intensity = cfg.sky * (.45 + .55 * z); sky.color.set(cfg.skyColor ?? '#eef3fa');
    const s = cfg.keySoft ?? 260; key.position.copy(V(...cfg.keyFrom)).add(new THREE.Vector3((halton(i + 1, 5) - .5) * s, (halton(i + 1, 7) - .5) * s, (halton(i + 1, 11) - .5) * s)); key.intensity = cfg.key; key.color.set(cfg.keyColor ?? '#fff1dd');
    led.forEach((l, k) => { const t = halton(i + 1 + k * 13, 5 + 2 * k); if (k < 2) { const x = k ? 436 : -436; l.position.copy(V(x, 24, 130 + 800 * t)); l.target.position.copy(V(x * -.35, 230, 130 + 800 * t)); } else { l.position.copy(V(-400 + 800 * t, 24, 970)); l.target.position.copy(V(-400 + 800 * t, 170, 420)); } l.intensity = cfg.led * (k < 2 ? 1 : 1.15); });
    cam.setViewOffset(W, H, halton(i + 1, 2) - .5, halton(i + 1, 3) - .5, W, H);
    renderer.setRenderTarget(frame); renderer.render(scene, cam);
    mix.material.uniforms.a.value = acc.texture; mix.material.uniforms.b.value = frame.texture; mix.material.uniforms.k.value = 1 / (i + 1);
    renderer.setRenderTarget(next); mix.render(renderer); [acc, next] = [next, acc];
  }
  cam.clearViewOffset(); cam.updateProjectionMatrix(); out.material.uniforms.a.value = acc.texture; renderer.setRenderTarget(null); out.render(renderer);
  const pts = Object.fromEntries(Object.entries(cfg.points ?? {}).map(([k, p]) => { const v = V(...p).project(cam); return [k, [(v.x + 1) / 2 * W, (1 - v.y) / 2 * H]]; }));
  return { png: canvas.toDataURL('image/png'), pts };
}
