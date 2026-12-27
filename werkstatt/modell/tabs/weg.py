#!/usr/bin/env python3
"""Writes filamentweg.tab.txt: how the filament runs from the spool to the printer."""
import json, re, sys
from pathlib import Path
OUT = sys.argv[1]
src = open(Path(__file__).resolve().parents[1] / 'gen.py').read()          # same numbers as the model
ROWS = eval(re.search(r'^ROWS = (\[.*?\])', src, re.M).group(1)); X0, YC, ZL = eval(re.search(r'^XL0, YC, ZL = (.*?)\s*#', src, re.M).group(1)); LP = 17
Z5, DZ, OUTZ, Y1, R2 = ROWS[1] + 41.1, ROWS[2] - ROWS[1], 41.1, 282, 40
def lane_path(n, s):
    """three formulas; n: lane counted from 0 as a formula, s: name of the 0..6 parameter"""
    c = lambda a: f"min(max({s} - {a}, 0), 1)"
    row = f"mod({n}, 2)"
    xs, xl = f"(-440 mm + 73.333 mm * (floor(({n}) / 2) + 0.5))", f"({X0} mm + {LP} mm * ({n}))"
    r1 = f"(63 mm - 19 mm * {row})"; za = f"({ZL - 400} mm + 228 mm * {row})"; zs = f"({Z5} mm + {DZ} mm * {row})"
    x = f"{xs} + ({xl} - {xs}) * (1 - cos(180 deg * {c(3)})) / 2"
    y = f"166 mm + {Y1 - 166} mm * {c(0)} + {r1} * sin(90 deg * {c(1)}) - {R2} mm * (1 - cos(90 deg * {c(4)})) - ({Y1} mm + {r1} - {R2 + 130} mm) * {c(5)}"
    z = f"{zs} - 7 mm * (1 - {c(0)}) + {r1} * (1 - cos(90 deg * {c(1)})) + ({za} - {zs} - {r1}) * {c(2)} + ({ZL - R2} mm - {za}) * {c(3)} + {R2} mm * sin(90 deg * {c(4)})"
    return [x, y, z]
sel, rest = lane_path("lane - 1", "(6 * t)"), lane_path("round(23 * u)", "(6 * t)")
xc = f"({X0} mm + {LP} mm * (lane - 1))"
out = [f"if(t < 0.2, {xc}, {xc} + (640 mm - {xc}) * ((t - 0.2) / 0.8))",
       "if(t < 0.2, 122 mm - 150 mm * t, 92 mm + 8 mm * (t - 0.2))",
       f"if(t < 0.2, {ZL} mm + 100 mm * t * t, {ZL + 4} mm + 24 mm * sin(90 deg * min((t - 0.2) / 0.5, 1)))"]
hide = ["cabinet","door_left","door_right","pane_left","pane_right","clamp_left","clamp_right","edge_left","edge_right","magnets_left","magnets_right","handle_left","handle_right","top_board","wall_brackets",
        "supply","supply_straps","gland","cable","fuses","side_lights","top_light","boards","board_bolts_left","board_bolts_right","tie_tubes","tubes",
        "dryer","dryer_lid","shield","heater","vents","desiccant","fan","row_0","controller","display"] \
     + [f"drying_{i}" for i in range(1,6)] + [f"hose_{i}" for i in range(1,25)]
tab = {
 "title": "Filamentweg", "about": "So kommt das Filament von der Rolle zum Drucker", "show": "model", "format": "4.160",
 "headline": "So läuft das Filament",
 "note": "Schematisch gezeichnet, keine Simulation.",
 "look": [1, 0.75, 0.3],
 "hide": hide,
 "let": {"changer.selector": "(lane - 1) * 17 mm"},
 "rows": [
  {"name": "Spur", "slider": "lane", "range": [1, 24], "start": 14, "step": 1, "value": "{lane}"},
  {"name": "1. Rolle auf dem Aufwickler", "parts": ["row_1", "row_2"], "color": "#66707a", "value": "24 geladen", "note": "Beim Drucken dreht sich die Rolle frei. Schiebt der Wechsler Filament zurück, treibt es über ein kleines Rad mit Freilauf die hinteren Trommeln an, und die Rolle wickelt es wieder auf. Ohne Motor, ohne Kabel."},
  {"name": "2. Schlauch zum Wechsler", "color": "#a9b2b8", "value": "einer je Rolle", "note": "Hinter den Rollen hoch in die eigene Spur. Keine Leitung kreuzt eine andere."},
  {"name": "3. Wechsler", "parts": ["changer"], "color": "blue", "value": "ein Antrieb für alle", "note": "Der Schlitten fährt zur Spur, senkt das Antriebsrad ab und schiebt nur dieses Filament."},
  {"name": "4. Zum Drucker", "parts": ["outlet"], "color": "green", "value": "ein Schlauch", "note": "Anderer Drucker heißt: Schlauch und Kabel umstecken, anderes Druckerprofil wählen. Ein längerer Schlauch geht auch, jeder Farbwechsel dauert dann nur etwas länger."}],
 "flows": [
  {"path": rest, "speed": "60 mm/s", "lines": 24, "color": "#a9b2b8"},
  {"path": sel, "speed": "160 mm/s", "lines": 1, "color": "#ff6a1a"},
  {"path": out, "speed": "160 mm/s", "lines": 1, "color": "#ff6a1a"}]}
for f in rest + sel + out: assert len(f) <= 1000, len(f)
json.dump(tab, open(OUT, "w"), ensure_ascii=False, indent=1)
print(max(len(f) for f in rest + sel))
