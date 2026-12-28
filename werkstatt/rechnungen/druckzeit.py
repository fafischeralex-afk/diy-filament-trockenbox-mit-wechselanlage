#!/usr/bin/env python3
"""Print time of the rewinders, estimated by PrusaSlicer. Export the parts of ONE rewinder as STL first, lying the way they print:
druckzeit.py SHAFTS.stl FRAME.stl
The model draws shafts and bearings as one solid part with the drums, so the real parts need a little less."""
import re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
COUNT = 12
BASE = {'nozzle-diameter': '0.4', 'filament-diameter': '1.75', 'filament-density': '1.07', 'bed-shape': '0x0,245x0,245x245,0x245', 'gcode-flavor': 'klipper', 'extrusion-width': '0.45', 'first-layer-height': '0.25',
        'fill-pattern': 'grid', 'travel-speed': '150', 'bridge-speed': '40', 'retract-length': '4', 'max-volumetric-speed': '11', 'machine-limits-usage': 'time_estimate_only', 'machine-max-acceleration-extruding': '1500',
        'machine-max-acceleration-travel': '2000', 'machine-max-acceleration-x': '3000', 'machine-max-acceleration-y': '3000', 'machine-max-jerk-x': '8', 'machine-max-jerk-y': '8'}
#        layer, outer walls and tops mm/s, inside mm/s, walls, infill %
CASES = [(.2, 40, 60, 4, 40), (.2, 60, 80, 4, 40), (.3, 60, 80, 4, 40), (.3, 80, 120, 4, 40), (.3, 60, 80, 3, 20), (.3, 80, 120, 3, 20)]
hours = lambda t: sum(int(n) * {'d': 24, 'h': 1, 'm': 1 / 60, 's': 1 / 3600}[u] for n, u in re.findall(r'(\d+)([dhms])', t))
def one(job):
    (layer, outer, inner, walls, fill), stl = job
    s = dict(BASE, **{'layer-height': layer, 'external-perimeter-speed': outer, 'small-perimeter-speed': outer, 'top-solid-infill-speed': outer, 'gap-fill-speed': outer, 'perimeter-speed': inner, 'solid-infill-speed': inner, 'infill-speed': inner, 'perimeters': walls, 'fill-density': f'{fill}%'})
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / 'x.gcode'
        subprocess.run(['prusa-slicer', *(x for k, v in s.items() for x in ('--' + k, str(v))), '-g', stl, '-o', str(out)], check=True, capture_output=True)
        t = out.read_text()
    return hours(re.search(r'estimated printing time \(normal mode\) = (.*)', t)[1]), float(re.search(r'filament used \[g\] = ([\d.]+)', t)[1])
files = sys.argv[1:] or sys.exit(__doc__)
with ThreadPoolExecutor(4) as pool: res = list(pool.map(one, [(c, f) for c in CASES for f in files]))
for i, (layer, outer, inner, walls, fill) in enumerate(CASES):
    r = res[i * len(files):(i + 1) * len(files)]; h, g = sum(x[0] for x in r), sum(x[1] for x in r)
    print(f'{layer} mm layers, {outer}/{inner} mm/s, {walls} walls, {fill} %: one {h:.1f} h and {g:.0f} g, {COUNT} take {COUNT * h:.0f} h and {COUNT * g / 1000:.1f} kg')
