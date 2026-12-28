#!/usr/bin/env python3
"""Writes the files of the online model into 3d_modell/online_modell and lists what changed since the last online save.

  erzeugen.py             parts, assemblies and tabs
  erzeugen.py --tests     also the stress tests; this drops their saved results, so solve them again afterwards
  erzeugen.py --bauen     also build once with the command line tool of Claude's 3D Builds, path in the variable CAD
                          and `$CAD 3d_modell/online_modell --test all` solves the stress tests in place
  erzeugen.py --online    only remember the present files as the ones saved online
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
MODEL = HERE.parents[1] / '3d_modell' / 'online_modell'
STATE = HERE / '.online.json'

def present(): return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(MODEL.iterdir()) if p.is_file()}
def run(script, *args): subprocess.run([sys.executable, str(HERE / script), *map(str, args)], check=True)

if '--online' in sys.argv:
    STATE.write_text(json.dumps(present())); print('remembered', len(present()), 'files'); sys.exit()
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    run('gen.py', t)
    run('tabs/tryit.py', t / 'try_it.tab.txt'); run('tabs/weg.py', t / 'filamentweg.tab.txt'); run('tabs/etappen.py', t / 'etappen.tab.txt')
    shutil.copyfile(HERE / 'tabs' / 'views.json', t / 'saved-views.json')
    if '--tests' in sys.argv: run('tabs/tests.py', t)
    new = {p.name for p in t.iterdir()}
    for p in MODEL.iterdir():
        if p.name.endswith(('.part.txt', '.asm.txt')) and p.name not in new: p.unlink(); print('removed', p.name)
    for n in sorted(new):
        if not (MODEL / n).exists() or (MODEL / n).read_bytes() != (t / n).read_bytes(): shutil.copyfile(t / n, MODEL / n); print('written', n)
if '--bauen' in sys.argv:
    if not os.environ.get('CAD'): sys.exit('Set the variable CAD to the 3D Builds command line tool')
    r = subprocess.run([os.environ['CAD'], str(MODEL), '--manifest', 'new', '--picture', str(HERE / 'look.png')], capture_output=True, text=True)
    for l in (r.stdout + r.stderr).splitlines():
        if l.startswith(('ERROR', 'OVERLAP')) or ' bodies' in l: print(l[:300])
old, cur = json.loads(STATE.read_text()) if STATE.exists() else {}, present()
print('to send:', ' '.join(f for f in cur if old.get(f) != cur[f]) or 'nothing'); print('to remove online:', ' '.join(f for f in old if f not in cur) or 'nothing')
