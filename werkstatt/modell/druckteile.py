#!/usr/bin/env python3
"""Print files of stage 1: draws every part, checks it, writes 3d_modell/druckteile/*.stl and slices each one for time and weight.

  druckteile.py            draw, check, export
  druckteile.py --zeit     also estimate time and weight with PrusaSlicer and write zeiten.json
All parts lie on the bed the way they print, without supports, and fit a bed of 220 x 220 mm."""
import json, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from build123d import *
from masse import *
OUT = Path(__file__).resolve().parents[2] / '3d_modell' / 'druckteile'
box = lambda x0, x1, y0, y1, z0, z1: Pos((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2) * Box(x1 - x0, y1 - y0, z1 - z0)
cyl = lambda x, y, z0, z1, d: Pos(x, y, (z0 + z1) / 2) * Cylinder(d / 2, z1 - z0)
def cone(x, y, z0, z1, d0, d1): return Pos(x, y, (z0 + z1) / 2) * Cone(d0 / 2, d1 / 2, z1 - z0)

# ---------- clamping strips, visible side on the bed: x along the strip, y from the window outwards ----------
TOP, GAP = CLAMP_T - STEP, .15
FOOT = LAP + 1                                  # the foot starts 1 mm beside the pane
def strip(length, screws, corner=False):
    s = box(0, length, 0, CLAMP_W, 0, TOP) + box(0, length, FOOT, CLAMP_W, 0, CLAMP_T)
    if corner: s += box(0, CLAMP_W - FOOT, 0, CLAMP_W, 0, CLAMP_T)                 # at the corner of the window the foot goes round
    for x in screws: s -= cyl(x, CLAMP_W - CLAMP_SCREW, -1, 9, 3.4) + cone(x, CLAMP_W - CLAMP_SCREW, -.01, 1.7, 6.8, 3.4)
    return s
ACROSS = (WIN_W + 2 * CLAMP_W) / 2 - GAP        # two of these above and two below the window
UP = WIN_H / 3 - 2 * GAP                        # three on each side
quer = strip(ACROSS, (15, ACROSS / 2, ACROSS - 15), corner=True)

# ---------- pipe cap ----------
kappe = fillet((Cylinder(20, 3)).edges().sort_by(Axis.Z)[0:1], 1.2); kappe = Pos(0, 0, 1.5) * kappe
kappe += cyl(0, 0, 3, 18, 15.7) - cyl(0, 0, 3, 19, 11) - box(-2.5, 2.5, 4, 9, 3, 19)      # slot for the weld seam inside the pipe
for x in (-16, 16): kappe -= cyl(x, 0, -1, 4, 3.4) + cyl(x, 0, -1, 1.4, 6.2)

# ---------- cable grommet, two halves, joint on the bed ----------
def grommet():
    b = cyl(0, 0, 0, 19, 21.6) + cyl(0, 0, 19, 23, 32) + cyl(0, 0, 23, 36, 17)
    b -= cyl(0, 0, 27, 31.5, 20) - cyl(0, 0, 27, 31.5, 15)                                 # groove for the cable tie
    b -= cyl(0, 0, -1, 40, 8); b &= box(-30, 30, .1, 30, -1, 40)
    return Pos(0, 0, -.1) * (Rot(90, 0, 0) * b)

# ---------- box for the drying agent and its lid ----------
KW, KD, KH, WALL = 80, 205, 182, 1.6
outer = Pos(KW / 2, KD / 2, 0) * extrude(RectangleRounded(KW, KD, 4), KH)
kassette = outer - Pos(KW / 2, KD / 2, WALL) * extrude(RectangleRounded(KW - 2 * WALL, KD - 2 * WALL, 2.4), KH)
slots = [box(-1, KW + 1, y - .8, y + .8, z - 22, z + 22) for z in (30, 80, 130) for y in [12.5 + 8 * i for i in range(23)]] + [box(x - .8, x + .8, -1, KD + 1, z - 22, z + 22) for z in (30, 80, 130) for x in [12.5 + 8 * i for i in range(8)]]
kassette -= Part() + slots
FX, FY = KW / 2, 102                                # middle of the fan
deckel = Pos(KW / 2, KD / 2, 0) * extrude(RectangleRounded(KW, KD, 4), 2.9) - cyl(FX, FY, -1, 5, 72)
for i in range(7): deckel += box(16 + 8 * i - .8, 16 + 8 * i + .8, FY - 37, FY + 37, 0, 2)
i0 = WALL + .35; room = lambda a, h: Pos(KW / 2, KD / 2, 0) * extrude(RectangleRounded(KW - 2 * a, KD - 2 * a, 2), h)
deckel += room(i0, 9) - room(i0 + 1.6, 10) + (Part() + [box(FX + a * 35.75 - 4, FX + a * 35.75 + 4, FY + b * 35.75 - 4, FY + b * 35.75 + 4, 0, 9) for a in (-1, 1) for b in (-1, 1)] & room(i0, 9)) - cyl(FX, FY, 2.9, 10, 72)
for a in (-1, 1):
    for b in (-1, 1): deckel -= cyl(FX + a * 35.75, FY + b * 35.75, -1, 10, 2.4)

# ---------- drilling aid for the hinge plates: hook it over the front edge of the side board ----------
lehre = box(-30, 30, 0, PLATE_Y + 12, 0, 4) + box(-30, 30, -4, 0, 0, 14)
for x in (-16, 16): lehre -= cyl(x, PLATE_Y, -1, 9, 3)
lehre -= Pos(0, PLATE_Y + 12, 2) * Rot(0, 0, 45) * Box(5, 5, 6)                              # notch: middle of the hinge

PARTS = {  # file: shape, pieces
 'probe_klemmleiste': (strip(40, (20,)), 1), 'bohrlehre_scharnierplatte': (lehre, 1), 'rohrkappe': (kappe, 12), 'klemmleiste_quer_a': (quer, 4), 'klemmleiste_quer_b': (mirror(quer, Plane.YZ), 4),
 'klemmleiste_hoch': (strip(UP, (25, UP - 25)), 12), 'kabeltuelle_haelfte': (grommet(), 2), 'kassette': (kassette, 1), 'kassettendeckel': (deckel, 1)}

BASE = {'nozzle-diameter': .4, 'filament-diameter': 1.75, 'filament-density': 1.27, 'bed-shape': '0x0,220x0,220x220,0x220', 'gcode-flavor': 'klipper', 'layer-height': .2, 'first-layer-height': .25, 'extrusion-width': .45,
        'external-perimeter-speed': 40, 'small-perimeter-speed': 40, 'top-solid-infill-speed': 40, 'gap-fill-speed': 40, 'perimeter-speed': 60, 'solid-infill-speed': 60, 'infill-speed': 60, 'travel-speed': 150, 'bridge-speed': 40,
        'retract-length': 4, 'max-volumetric-speed': 11, 'perimeters': 3, 'fill-density': '20%', 'fill-pattern': 'grid', 'machine-limits-usage': 'time_estimate_only', 'machine-max-acceleration-extruding': 1500,
        'machine-max-acceleration-travel': 2000, 'machine-max-acceleration-x': 3000, 'machine-max-acceleration-y': 3000, 'machine-max-jerk-x': 8, 'machine-max-jerk-y': 8}
hours = lambda t: sum(int(n) * {'d': 24, 'h': 1, 'm': 1 / 60, 's': 1 / 3600}[u] for n, u in re.findall(r'(\d+)([dhms])', t))
COARSE = {'kassette': {'layer-height': .28, 'first-layer-height': .28}}
def slice_(job):
    name, n = job; s = {**BASE, **COARSE.get(name, {})}
    with tempfile.TemporaryDirectory() as d:
        o = Path(d) / 'x.gcode'; r = subprocess.run(['prusa-slicer', *(x for k, v in s.items() for x in ('--' + k, str(v))), '-g', str(OUT / (name + '.stl')), '-o', str(o)], capture_output=True, text=True)
        if not o.exists(): sys.exit(name + ': ' + r.stdout + r.stderr)
        t = o.read_text()
    return name, dict(stueck=n, stunden=round(hours(re.search(r'estimated printing time \(normal mode\) = (.*)', t)[1]) * n, 2), gramm=round(float(re.search(r'filament used \[g\] = ([\d.]+)', t)[1]) * n))

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.stl'): f.unlink()
    for name, (s, n) in PARTS.items():
        s = Pos(0, 0, -s.bounding_box().min.Z) * s; b = s.bounding_box().size
        assert s.is_valid and len(s.solids()) == 1 and b.X < 220 and b.Y < 220, (name, s.is_valid, len(s.solids()), b)
        export_stl(s, str(OUT / (name + '.stl')), tolerance=.02, angular_tolerance=.2)
        import trimesh; m = trimesh.load(OUT / (name + '.stl')); assert m.is_watertight and abs(m.volume - s.volume) < .01 * s.volume, name
        print(f'{n:2d} x {name:28s} {b.X:6.1f} x {b.Y:6.1f} x {b.Z:5.1f} mm, {s.volume / 1000:6.1f} cm3, {len(m.faces)} triangles')
    if '--zeit' in sys.argv:
        with ThreadPoolExecutor(3) as p: res = dict(p.map(slice_, [(k, v[1]) for k, v in PARTS.items()]))
        (OUT / 'zeiten.json').write_text(json.dumps(res, indent=1)); print(json.dumps(res)); print(sum(r['stunden'] for r in res.values()), 'h', sum(r['gramm'] for r in res.values()), 'g')
