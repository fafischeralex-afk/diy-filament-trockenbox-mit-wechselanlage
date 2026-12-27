#!/usr/bin/env python3
# Kette fuer eine mehrfarbige 3MF: Farben aus der Datei lesen -> slicen -> Druckauftrag. Aufruf: drucke_datei.py DATEI.3mf BASIS.ini AUS.gcode
import sys, zipfile, re, subprocess, json
src, base, out = sys.argv[1:4]
z = zipfile.ZipFile(src); names = z.namelist(); cols = []
if 'Metadata/Slic3r_PE.config' in names:                                    # PrusaSlicer / SuperSlicer
    t = z.read('Metadata/Slic3r_PE.config').decode()
    for k in ('filament_colour', 'extruder_colour'):
        m = re.search(r'^; %s = (.*)$' % k, t, re.M)
        if m and '#' in m.group(1): cols = [c.strip() for c in m.group(1).split(';')]; break
elif 'Metadata/project_settings.config' in names:                           # Bambu Studio / OrcaSlicer
    cols = json.loads(z.read('Metadata/project_settings.config')).get('filament_colour', [])
if not cols: sys.exit('Die Datei nennt keine Farben')
print('Farben aus der Datei:', ' '.join(cols))
ini = [l for l in open(base).read().splitlines() if not re.match(r'(filament|extruder)_colour', l)]
c = ';'.join(cols); ini += ['filament_colour = ' + c, 'extruder_colour = ' + c]
open(out + '.ini', 'w').write('\n'.join(ini) + '\n')
r = subprocess.run(['prusa-slicer', '--load', out + '.ini', '-g', src, '-o', out], capture_output=True, text=True)
print('Slicer:', r.returncode, (r.stdout + r.stderr).strip().splitlines()[-1][:200])
g = open(out).read(); t = re.findall(r'^T(\d+)', g, re.M)
print('Werkzeugwechsel:', len(t), 'mit den Werkzeugen', sorted(set(t)))
