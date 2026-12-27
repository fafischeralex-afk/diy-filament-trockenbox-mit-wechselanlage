#!/usr/bin/env python3
"""Writes etappen.tab.txt: the three building stages with their rough cost."""
import json, sys
from pathlib import Path
K = json.load(open(Path(__file__).with_name('kosten.json')))
t = {"title": "Etappen", "about": "Was zuerst gebaut wird und was es ungefähr kostet", "show": "model", "format": "4.160",
 "headline": "In drei Etappen",
 "note": "Jede Etappe ist für sich nutzbar. Preise sind Richtwerte vom Dezember 2026, zum Teil geschätzt.",
 "look": [-0.45, -1, 0.18],
 "hide": ["door_left", "door_right", "pane_left", "pane_right", "clamp_left", "clamp_right", "edge_left", "edge_right", "magnets_left", "magnets_right", "handle_left", "handle_right"],
 "faint": ["cabinet"],
 "rows": [
  {"name": "1. Schrank und Lager", "parts": ["boards", "board_bolts_left", "board_bolts_right", "tubes", "tie_tubes", "row_0", "row_1", "row_2", "top_board", "side_lights", "top_light", "desiccant", "fan", "supply", "supply_straps", "fuses", "cable", "gland", "wall_brackets"], "color": "#8b939a", "value": K["e1"], "note": "Schrank mit Fenstern, Licht und trockener Luft. Danach lagern schon alle Rollen trocken."},
  {"name": "2. Farbwechsler und Aufwickler", "parts": ["changer", "outlet", "controller", "display"] + [f"hose_{i}" for i in range(1, 25)], "color": "blue", "value": K["e2"], "note": "Erst eine einzelne Spur bauen und testen, dann alle 24."},
  {"name": "3. Trockner", "parts": ["dryer", "dryer_lid", "shield", "heater", "vents", "drying_1", "drying_2", "drying_3", "drying_4", "drying_5"], "color": "orange", "value": K["e3"], "note": "Für fünf Rollen, die feucht geworden sind."},
  {"name": "Zusammen", "value": K["sum"], "note": "Die Spanne hängt vor allem am Preis für den gebrauchten Schrank. Ohne Eiche, mit Filamentresten und Motoren aus einem defekten Drucker geht es ab etwa " + K["low"] + "."}]}
json.dump(t, open(sys.argv[1], 'w'), ensure_ascii=False, indent=1); print('ok')
