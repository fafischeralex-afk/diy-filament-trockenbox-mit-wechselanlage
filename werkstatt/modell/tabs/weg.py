#!/usr/bin/env python3
"""Writes filamentweg.tab.txt: how the filament runs from the spool to the printer."""
import json, sys
from pathlib import Path
OUT = sys.argv[1]
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from masse import *                                                       # same numbers as the model
X0, Z5, Y1, R2, ZA = XL0, Z_TOP + 41.1, 300, 40, Z_TOP + 123      # top row; the middle row lies lower and its tubes run 40 mm further back
def lane_path(n, s):
    """three formulas; n: lane counted from 0 as a formula, s: name of the 0..6 parameter"""
    c = lambda a: f"min(max({s} - {a}, 0), 1)"
    back = f"min(floor(({n}) / 12), 1)"
    xs, xl = f"({-ROOM / 2:g} mm + {PITCH} mm * (mod({n}, 12) + 0.5))", f"({X0} mm + {LP} mm * ({n}))"
    r1 = f"(45 mm + 20 mm * mod({n}, 2) + {back} * 40 mm)"; za, zs = f"({ZA} mm - {back} * {Z_TOP - Z_MID} mm)", f"({Z5} mm - {back} * {Z_TOP - Z_MID} mm)"
    x = f"{xs} + ({xl} - {xs}) * (1 - cos(180 deg * {c(3)})) / 2"
    y = f"166 mm + {Y1 - 166} mm * {c(0)} + {r1} * sin(90 deg * {c(1)}) - {R2} mm * (1 - cos(90 deg * {c(4)})) - ({Y1} mm + {r1} - {R2 + 130} mm) * {c(5)}"
    z = f"{zs} - 7 mm * (1 - {c(0)}) + {r1} * (1 - cos(90 deg * {c(1)})) + ({za} - {zs} - {r1}) * {c(2)} + ({ZL - R2} mm - {za}) * {c(3)} + {R2} mm * sin(90 deg * {c(4)})"
    return [x, y, z]
sel, rest = lane_path("lane - 1", "(6 * t)"), lane_path("round(23 * u)", "(6 * t)")
xc = f"({X0} mm + {LP} mm * (lane - 1))"
ox, oy = OUTLET; v = "max((t - 0.2) / 0.8, 0)"
out = [f"if(t < 0.2, {xc}, {xc} + ({ox} mm - {xc}) * sin(90 deg * min({v} / 0.6, 1)))",
       f"if(t < 0.2, 122 mm - 150 mm * t, 92 mm + {oy - 92} mm * min({v} / 0.6, 1))",
       f"if(t < 0.2, {ZL} mm + 100 mm * t * t, {ZL + 4} mm + {H + 90 - ZL} mm * (1 - cos(90 deg * max({v} - 0.3, 0) / 0.7)))"]
hide = [f"{p}_{side}" for side in ("left", "right") for p in ("door", "pane", "clamp", "handle", "hinge_cups", "catch_plates", "catches", "hinge_arms", "side", "body_screws", "top_brackets", "tube_caps")] \
     + ["strip", "seal", "plinth_catches", "floor", "back", "back_screws", "rail_screws", "rail", "plinth", "top_board", "top_brackets_back", "wall_brackets", "side_lights", "side_lights_top", "top_light", "tubes", "row_lager",
        "supply", "supply_straps", "gland", "cable", "fuses", "dryer", "dryer_lid", "shield", "heater", "vents", "controller", "display"] \
     + [f"drying_{i}" for i in range(1, 6)] + [f"hose_{i}" for i in range(1, 25)]
tab = {
 "title": "Filamentweg", "about": "So kommt das Filament von der Rolle zum Drucker", "show": "model", "format": "4.160",
 "headline": "So läuft das Filament",
 "note": "Schematisch gezeichnet, keine Simulation.",
 "look": [1, 0.75, 0.3],
 "hide": hide,
 "let": {"changer.selector": "(lane - 1) * 17 mm"},
 "rows": [
  {"name": "Spur", "slider": "lane", "range": [1, 24], "start": 9, "step": 1, "value": "{lane}"},
  {"name": "1. Rolle auf dem Aufwickler", "parts": ["row_geladen", "row_mitte"], "color": "#66707a", "value": "24 geladen", "note": "Beim Drucken dreht sich die Rolle frei. Schiebt der Wechsler Filament zurück, treibt es über ein kleines Rad mit Freilauf die hinteren Trommeln an, und die Rolle wickelt es wieder auf. Ohne Motor, ohne Kabel."},
  {"name": "2. Schlauch zum Wechsler", "color": "#a9b2b8", "value": "einer je Rolle", "note": "Hinter den Rollen hoch in die eigene Spur, oben 1 bis 12, darunter 13 bis 24. Keine Leitung kreuzt eine andere."},
  {"name": "3. Wechsler", "parts": ["changer"], "color": "blue", "value": "ein Antrieb für alle", "note": "Der Schlitten fährt zur Spur, senkt das Antriebsrad ab und schiebt nur dieses Filament."},
  {"name": "4. Zum Drucker", "parts": ["outlet"], "color": "green", "value": "ein Schlauch", "note": "Der Schlauch geht durch die Arbeitsplatte direkt zum Drucker darüber. Anderer Drucker heißt: Schlauch und Kabel umstecken, anderes Druckerprofil wählen. Ein längerer Schlauch geht auch, jeder Farbwechsel dauert dann nur etwas länger."}],
 "flows": [
  {"path": rest, "speed": "60 mm/s", "lines": 24, "color": "#a9b2b8"},
  {"path": sel, "speed": "160 mm/s", "lines": 1, "color": "#ff6a1a"},
  {"path": out, "speed": "160 mm/s", "lines": 1, "color": "#ff6a1a"}]}
for f in rest + sel + out: assert len(f) <= 1000, len(f)
json.dump(tab, open(OUT, "w"), ensure_ascii=False, indent=1)
print(max(len(f) for f in rest + sel))
