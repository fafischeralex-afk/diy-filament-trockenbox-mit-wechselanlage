#!/usr/bin/env python3
"""Spielt eine geslicte Mehrfarben-Datei auf einem simulierten TradRack ab: echter Happy-Hare-Code, simulierte Mechanik.

  git clone https://github.com/moggieuk/Happy-Hare && git -C Happy-Hare checkout 43e5901
  HAPPY_HARE=/pfad/zu/Happy-Hare python3 simulieren.py DATEI.gcode
  ... simulieren.py DATEI.gcode --strategie color                 nur exakt gleiche Farben, sonst Halt
  ... simulieren.py DATEI.gcode --schlauch 2000 --laden 100 --entladen 80 --beschleunigung 100      Wechselzeit mit langem Schlauch
"""
import argparse, os, sys, tempfile
a = argparse.ArgumentParser(); a.add_argument('datei'); a.add_argument('--faecher', type=int, default=12); a.add_argument('--strategie', default='closest_color')
a.add_argument('--schlauch', type=float, help='Weg vom Wechsler bis zum Extruder in mm')
a.add_argument('--laden', type=float, default=100); a.add_argument('--entladen', type=float, default=80); a.add_argument('--beschleunigung', type=float, default=100)
a = a.parse_args()
HH = os.environ.get('HAPPY_HARE') or sys.exit('Die Variable HAPPY_HARE muss auf eine Kopie von Happy Hare zeigen')
HH = os.path.abspath(HH); JOB = os.path.abspath(a.datei); sys.path[:0] = [HH, HH + '/installer/lib/kconfiglib']; os.chdir(HH)
from test.hh import profiles
import test.console as C
syms = {'PARAM_NUM_GATES': a.faecher, 'CHOICE_SPOOLMAN_SUPPORT_PULL': False, 'CHOICE_SPOOLMAN_SUPPORT_OFF': True}; extra = {}
if a.schlauch:
    L = a.schlauch
    syms.update({'MMU_HAS_FILAMENT_BUFFER': False, 'PARAM_GEAR_LOAD_SPEED': a.laden, 'PARAM_GEAR_UNLOAD_SPEED': a.entladen,
                 'PARAM_GEAR_LOAD_ACCEL': a.beschleunigung, 'PARAM_GEAR_UNLOAD_ACCEL': a.beschleunigung})
    extra['filament_layout'] = {'extruder_entry': L, 'extruder': L, 'toolhead': L + 40, 'filament_compression': L}
profiles.PROFILES['schrank'] = profiles.TRADRACK.derive('schrank', syms=syms, max_gates=a.faecher, description='TradRack %d' % a.faecher, **extra)
# lauter verschiedene Rollen, absichtlich NICHT in der Reihenfolge der Datei; manche Farben gibt es auch in einem anderen Material
rollen = [('111111','PETG'),('1F5FD0','PLA'),('FFFFFF','ASA'),('E02820','PLA'),('2F6FDE','PETG'),('30B840','PLA'),('0F0F0F','PLA'),('F28C28','PLA'),
          ('FAFAFA','PLA'),('E6261F','PETG'),('F5D030','PLA'),('34BB3F','TPU'),('8B5A2B','PLA'),('9B59B6','PLA'),('C0C0C0','PLA'),('FF69B4','PLA'),
          ('00CED1','PLA'),('FFFFFF','PETG'),('111111','ASA'),('556B2F','PLA'),('808000','PLA'),('FFD700','PETG'),('4682B4','PLA'),('B22222','ASA')][:a.faecher]
zeilen = ['MMU_GATE_MAP GATE=%d COLOR=%s MATERIAL=%s TEMP=210 AVAILABLE=2 QUIET=1' % (g, f, m) for g, (f, m) in enumerate(rollen)]
zeilen += ['MMU_TTG_MAP RESET=1 QUIET=1', '/print job ' + JOB, 'MMU_TTG_MAP', 'MMU_STATS']
start = C.Console.boot
def boot(self):                                     # Zuordnung der Farben wie in mmu_macro_vars.cfg einstellen
    start(self); v = self.hh.printer.lookup_object('gcode_macro _MMU_SOFTWARE_VARS'); v.variables = dict(v.variables, automap_strategy=a.strategie)
C.Console.boot = boot
with tempfile.TemporaryDirectory() as t:
    ablauf = t + '/ablauf.txt'; open(ablauf, 'w').write('\n'.join(zeilen) + '\n')
    sys.exit(C.main(['--profile', 'schrank', '--script', ablauf, '--no-moonraker', '--plain', '--no-serve', '--no-wall', '--no-timestamp', '--no-log']))
