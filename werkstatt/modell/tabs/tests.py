#!/usr/bin/env python3
"""Writes the stress tests into a project folder."""
import json, sys
P = sys.argv[1]
def put(name, t): json.dump(t, open(f'{P}/{name}.test.txt', 'w'), ensure_ascii=False, indent=1)
# 1) a spool is set down hard on ONE tube of a loaded row, in the middle, while the rest of the row is full: 11 spools with their rewinders, half of them on this tube
#    11 * (1.25 kg + 0.45 kg) * 9.81 / 2 = 92 N; the rewinder itself takes the sideways thrust of the spool
ROW = 92 / 3
put('tragrohr', {"title": "Rolle hart abgesetzt", "format": "5.0", "body": "tubes[2].tube", "target": 1.5, "down": [0, 0, -1],
 "clamps": [{"name": "Rechte Wange", "faces": [["453 mm", 0, "10.65 mm"]], "between": {"x": ["898 mm", "906 mm"]}}],
 "forces": [
  {"name": "Rolle fällt auf", "spot": ["453 mm", 0, "10.65 mm"], "force": [0, 0, "-300 N"], "supports": False},
  {"name": "Reihe links", "spot": ["154 mm", 0, "10.65 mm"], "force": [0, 0, f"-{ROW:.1f} N"], "supports": False},
  {"name": "Reihe Mitte", "spot": ["453 mm", 0, "10.65 mm"], "force": [0, 0, f"-{ROW:.1f} N"], "supports": False},
  {"name": "Reihe rechts", "spot": ["752 mm", 0, "10.65 mm"], "force": [0, 0, f"-{ROW:.1f} N"], "supports": False},
  {"name": "Linke Wange", "spot": ["4 mm", 0, "-10.65 mm"], "force": [0, 0, f"{(300 + 3 * ROW) / 2:.0f} N"], "supports": True}],
 "inputs": ["11 * (row_1.p01.mass + 0.45 kg) * gravity / 2", "tubes[2].tube.length", "abs(boards[0].tube_hole - tubes[2].tube.d) < 1 mm"]})
# 2) a child of 40 kg hangs on the outer edge of an open door, 0.5 m in front of the plinth, and the cabinet is empty: 400 N * 0.5 m / 1 m = 200 N;
#    tested with 400 N on ONE bracket, own weight of the cabinet ignored
G = 20
put('winkel', {"title": "Schrank kippt", "format": "5.0", "body": "wall_brackets[0]", "target": 2, "down": [0, 0, -1],
 "clamps": [{"name": "Wandschraube links", "faces": [["-18 mm", "-2 mm", "32 mm"]]}, {"name": "Wandschraube rechts", "faces": [["18 mm", "-2 mm", "32 mm"]]}],
 "forces": [{"name": "Zug nach vorn", "faces": [[f"{x} mm", f"{-y - G} mm", "2 mm"] for y in (32, 64) for x in (-18, 18)], "force": [0, "-400 N", "0 N"]}],
 "inputs": ["400 N * 0.5 m / cabinet.height", "wall_brackets[0].lever", "wall_brackets[0].gap"]})
# 3) somebody leans against a side board from inside: the welded tie tube holds the two boards together
put('zugrohr', {"title": "Seitenwange wird nach außen gedrückt", "format": "5.0", "body": "tie_tubes[0]", "target": 2, "down": [0, 0, -1],
 "clamps": [{"name": "Schrauben rechts", "faces": [["887.8 mm", f"{a} mm", f"{b} mm"] for a in (-20, 20) for b in (-20, 20)]}],
 "forces": [{"name": "Zug links", "faces": [["2 mm", f"{a} mm", f"{b} mm"] for a in (-20, 20) for b in (-20, 20)], "force": ["-400 N", 0, 0]}],
 "inputs": ["tie_tubes[0].length"]})
