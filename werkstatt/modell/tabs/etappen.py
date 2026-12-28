#!/usr/bin/env python3
"""Writes etappen.tab.txt: the three building stages with their rough cost."""
import json, sys
from pathlib import Path
K = json.load(open(Path(__file__).with_name('kosten.json')))
t = {"title": "Etappen", "about": "Was zuerst gebaut wird und was es ungefähr kostet", "show": "model", "format": "4.160",
 "headline": "In drei Etappen",
 "note": "Jede Etappe ist für sich nutzbar. Preise sind Richtwerte vom Dezember 2026, zum Teil geschätzt.",
 "look": [-0.45, -1, 0.18],
 "hide": [f"{p}_{side}" for side in ("left", "right") for p in ("door", "pane", "clamp", "handle", "hinge_cups", "catch_plates")] + ["strip"],
 "faint": ["side_right", "back", "top_board"],
 "rows": [
  {"name": "1. Schrank und Lager", "parts": ["side_left", "side_right", "floor", "back", "rail", "plinth", "top_board", "body_screws_left", "body_screws_right", "back_screws", "rail_screws", "top_brackets_left", "top_brackets_right", "top_brackets_back", "wall_brackets", "hinge_arms_left", "hinge_arms_right", "seal", "tubes", "tube_caps_left", "tube_caps_right", "row_lager", "row_geladen", "row_mitte", "side_lights", "side_lights_top", "top_light", "supply", "supply_straps", "fuses", "cable", "gland"], "color": "#8b939a", "value": K["e1"], "note": "Dichter Schrank mit Fenstern und Licht, der Drucker kann schon darauf stehen. Womit die Luft darin trocken bleibt, steht noch nicht fest und ist nicht eingerechnet."},
  {"name": "2. Farbwechsler und Aufwickler", "parts": ["changer", "outlet", "controller", "display"] + [f"hose_{i}" for i in range(1, 25)], "color": "blue", "value": K["e2"], "note": "Erst eine einzelne Spur bauen und testen, dann alle 24."},
  {"name": "3. Trockner", "parts": ["dryer", "dryer_lid", "shield", "heater", "vents", "drying_1", "drying_2", "drying_3", "drying_4", "drying_5"], "color": "orange", "value": K["e3"], "note": "Für fünf Rollen, die feucht geworden sind. Zum Einbauen die zwei unteren Rohre kurz herausziehen."},
  {"name": "Etappe 1 bis 3 zusammen", "value": K["sum"], "note": "Mit Versand, ohne Werkzeug und ohne den Rechner für Klipper."}]}
json.dump(t, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1); print('ok')
