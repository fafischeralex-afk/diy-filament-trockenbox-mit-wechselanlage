#!/usr/bin/env python3
"""Writes the stress tests into a project folder."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import masse as M
P = sys.argv[1]
def put(name, t): json.dump(t, open(f'{P}/{name}.test.txt', 'w'), ensure_ascii=False, indent=1)
mm = lambda v: f"{v:g} mm"
# 1) a spool is set down hard on ONE tube of the loaded row, in the middle, while the rest of the row is full: 11 spools with their rewinders, half of them on this tube
#    11 * (1.25 kg + 0.45 kg) * 9.81 / 2 = 92 N; the rewinder itself takes the sideways thrust of the spool
ROW = 92 / 3; L = M.W; tube = [z == M.ROWS['geladen'][1] for _, z in M.pipes()].index(True)
top = lambda x: [mm(x), 0, mm(M.R_TUBE)]
put('tragrohr', {"title": "Rolle hart abgesetzt", "format": "5.0", "body": f"tubes[{tube}]", "target": 1.5, "down": [0, 0, -1],
 "clamps": [{"name": "Rechte Seite", "faces": [top(L / 2)], "between": {"x": [mm(L - M.T), mm(L)]}}],
 "forces": [
  {"name": "Rolle fällt auf", "spot": top(L / 2), "force": [0, 0, "-300 N"], "supports": False},
  {"name": "Reihe links", "spot": top(M.T + M.BAY / 6), "force": [0, 0, f"-{ROW:.1f} N"], "supports": False},
  {"name": "Reihe Mitte", "spot": top(L / 2), "force": [0, 0, f"-{ROW:.1f} N"], "supports": False},
  {"name": "Reihe rechts", "spot": top(M.T + M.BAY * 5 / 6), "force": [0, 0, f"-{ROW:.1f} N"], "supports": False},
  {"name": "Linke Seite", "spot": [mm(M.T / 2), 0, mm(-M.R_TUBE)], "force": [0, 0, f"{(300 + 3 * ROW) / 2:.0f} N"], "supports": True}],
 "inputs": ["11 * (row_geladen.p01.mass + 0.45 kg) * gravity / 2", f"tubes[{tube}].length", f"abs(side_left.tubes[{tube}].d - tubes[{tube}].d) < 1 mm"][:2]})
# 2) somebody sits down on the front edge of the worktop, 80 kg, with twice the weight for the moment of sitting down hard
half = M.W / 2
put('arbeitsplatte', {"title": "Jemand setzt sich auf die Platte", "format": "5.0", "body": "top_board", "target": 1.5, "down": [0, 0, -1],
 "clamps": [{"name": "Linke Seite", "faces": [[0, "292 mm", 0]], "between": {"x": [mm(-half), mm(-half + M.T)]}}, {"name": "Rechte Seite", "faces": [[0, "292 mm", 0]], "between": {"x": [mm(half - M.T), mm(half)]}}],
 "forces": [{"name": "80 kg, hart hingesetzt", "spot": [0, "60 mm", mm(M.TOP_T)], "force": [0, 0, "-1600 N"], "supports": False}, {"name": "Drucker", "spot": [0, "330 mm", mm(M.TOP_T)], "force": [0, 0, "-100 N"], "supports": False}],
 "inputs": ["80 kg * gravity * 2", "top_board.t"]})
# 3) 40 kg hang on the outer edge of an open door while the cabinet is empty: both wall brackets together hold 55 N (rechnungen/kippen_und_strom.py); tested with 250 N on ONE bracket
put('winkel', {"title": "Schrank kippt", "format": "5.0", "body": "wall_brackets[0]", "target": 2, "down": [0, 0, -1],
 "clamps": [{"name": "Wandschraube links", "faces": [["-18 mm", "-1.5 mm", "30 mm"]]}, {"name": "Wandschraube rechts", "faces": [["18 mm", "-1.5 mm", "30 mm"]]}],
 "forces": [{"name": "Zug nach vorn", "faces": [[f"{x} mm", f"{-y} mm", "1.5 mm"] for y in (20, 45) for x in (-18, 18)], "force": [0, "-250 N", "0 N"]}],
 "inputs": ["wall_brackets[0].t"]})
