#!/usr/bin/env python3
"""Packs the exported shapes into one small file for the page: 16-bit positions, 8-bit normals, triangles sorted by colour.
modell.py IN.json OUT.json     IN is what the 3D Builds tool writes with --built, doors closed"""
import base64, json, re, sys
from pathlib import Path
import numpy as np
P = Path(__file__).resolve().parents[2] / '3d_modell' / 'online_modell'
def colours(f):
    own, core = {}, None
    for m in re.finditer(r'^\s*color\s+([\w\.\[\]\(\)]+)\s+"(#[0-9a-fA-F]{6})"', (P / (f + '.txt')).read_text(encoding='utf8'), re.M):
        own[re.split(r'[.\[]', m[1])[0]] = m[2]
        if m[1].startswith('spool.side'): core = m[2]
    return own, core
b64 = lambda a: base64.b64encode(a.tobytes()).decode()
arr = lambda s, t: np.frombuffer(base64.b64decode(s), t)
d = json.load(open(sys.argv[1])); known = {}; faces = {}; bodies = []
for b in d['bodies']:
    own, core = known.setdefault(b['file'], colours(b['file'])); cols = []
    for face, info in zip(d['shapes'][b['shape']]['faces'], b['faces']):
        c = b['color']
        for ft in info['features']:
            if ft in own and not core: c = own[ft]
        if core and not (face['kind'] == 'cylinder' and abs(face.get('radius', 0) - 94) < 8.1): c = core
        cols.append(c)
    faces.setdefault(b['shape'], []).append(cols)
    bodies.append([b['id'].split('#')[1], b['file'][:-5], b['shape'], [round(x, 5) for i, x in enumerate(b['matrix']) if i % 4 != 3], cols])
shapes, groups, index = [], {}, {}
for key, all_cols in faces.items():
    s = d['shapes'][key]; p = arr(s['positions'], '<f4').reshape(-1, 3); n = arr(s['normals'], '<f4').reshape(-1, 3); ix = arr(s['indices'], '<u4')
    parts = {}
    for i, face in enumerate(s['faces']): parts.setdefault(tuple(c[i] for c in all_cols), []).append(i)
    lo = p.min(0); step = max(float((p.max(0) - lo).max()) / 65000, 1e-6); order, runs, at = [], [], 0
    for fs in parts.values():
        tri = np.concatenate([ix[s['faces'][i]['first'] * 3:(s['faces'][i]['first'] + s['faces'][i]['count']) * 3] for i in fs]); order.append(tri); runs.append([at, len(tri)]); at += len(tri)
    index[key] = len(shapes); groups[key] = [fs[0] for fs in parts.values()]
    order = np.concatenate(order)
    shapes.append(dict(o=[round(float(x), 4) for x in lo], s=step, p=b64(np.round((p - lo) / step).astype('<u2')), n=b64(np.round(n * 127).astype('i1')), i=b64(order.astype('<u2' if len(p) < 65536 else '<u4')), g=runs))
out = dict(bodies=[dict(id=i, f=f, s=index[k], m=m, c=[cols[x] for x in groups[k]]) for i, f, k, m, cols in bodies], shapes=shapes)
Path(sys.argv[2]).write_text(json.dumps(out, separators=(',', ':')))
print(sys.argv[2], len(bodies), 'bodies', len(shapes), 'shapes', round(Path(sys.argv[2]).stat().st_size / 1e6, 2), 'MB')
