#!/usr/bin/env python3
"""Writes try_it.tab.txt: the sideboard in a workshop corner with a printer on top, printing a multi-colour vase."""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import masse as M
OUT = sys.argv[1]
mm = lambda *v: [f"{a:g} mm" if a else 0 for a in v]
TABLE = M.H                                    # the printer stands on the worktop
PX, PY = -40, 300
BED = TABLE + 106
# ---- colours of the print and the lanes that hold them (counted from 0)
BANDS = [("#d12f2f", 0), ("#f07a22", 1), ("#f7cf2e", 2), ("#6cbf43", 3), ("#1fb0c9", 5), ("#2b6ad6", 6), ("#7a3fbf", 7)]
LAYER = 17
prof = [44, 52, 57, 58, 54, 47, 41, 40]        # radius of the vase at each border between colours
props = {
 "bench": {"model": "workbench", "at": mm(1560, 580, 0)},
 "tools": {"model": "tool_wall", "at": mm(1810, 580, 1330)},
 "plant": {"model": "snake_plant", "at": mm(-900, 330, 0), "size": 1.35},
 "stool": {"model": "stool", "at": mm(820, -800, 0)},
 "boxes": {"model": "carton", "at": mm(1960, 300, 900)},
 "cup": {"model": "mug", "at": mm(1450, 140, 900), "color": "#d98a3a"},
 # a plain bed slinger, drawn from boxes
 "printer": {"at": mm(PX, PY, TABLE), "shapes": [
   {"box": mm(420, 380, 62), "round": "8 mm", "at": mm(0, 0, 37), "color": "#26292c", "finish": "matte"},
   {"box": mm(96, 6, 40), "round": "3 mm", "at": mm(120, -192, 40), "color": "#0f1214", "finish": "gloss"},
   {"box": mm(84, 2, 30), "at": mm(120, -196, 40), "color": "#5cc3e8", "finish": "glow"},
   {"box": mm(220, 220, 14), "at": mm(0, -10, 86), "color": "#8f979d", "finish": "metal"},
   {"box": mm(250, 250, 6), "round": "2 mm", "at": mm(0, -10, 103), "color": "#1b1d1f", "finish": "matte"},
   {"box": mm(40, 40, 450), "round": "3 mm", "at": mm(-190, 60, 293), "color": "#1d2023", "finish": "metal"},
   {"box": mm(40, 40, 450), "round": "3 mm", "at": mm(190, 60, 293), "color": "#1d2023", "finish": "metal"},
   {"box": mm(420, 40, 40), "round": "3 mm", "at": mm(0, 60, 538), "color": "#1d2023", "finish": "metal"},
   {"box": mm(52, 46, 56), "round": "5 mm", "at": mm(120, 40, 586), "color": "#e8622a", "finish": "matte"}]},
 "head": {"at": mm(PX, PY, BED), "shapes": [
   {"box": mm(400, 22, 26), "round": "3 mm", "at": mm(0, 34, 74), "color": "#2b2e31", "finish": "metal", "ghost": True},
   {"box": mm(62, 46, 74), "round": "8 mm", "at": mm(0, 0, 66), "color": "#2b2e31", "finish": "matte", "ghost": True},
   {"box": mm(40, 4, 40), "round": "4 mm", "at": mm(0, -24, 70), "color": "#e8622a", "finish": "matte", "ghost": True},
   {"lathe": [[0, 0], ["1.5 mm", 0], ["7 mm", "9 mm"], ["7 mm", "30 mm"], [0, "30 mm"]], "at": mm(0, 0, 1), "color": "#c9a24a", "finish": "metal", "ghost": True}]},
 "hose": {"shapes": [{"tube": [mm(M.OUTLET[0], M.OUTLET[1], TABLE + 4), mm(M.OUTLET[0] + 4, M.OUTLET[1], TABLE + 110), mm(M.OUTLET[0] + 6, M.OUTLET[1] + 40, TABLE + 330), mm(M.OUTLET[0] - 30, M.OUTLET[1] + 130, TABLE + 560), mm(PX + 250, PY + 20, TABLE + 690), mm(PX + 150, PY + 40, TABLE + 690), mm(PX + 120, PY + 40, TABLE + 614)], "d": "7 mm", "color": "#e9eef0", "finish": "gloss", "ghost": True}]},
 "feed": {"shapes": [{"tube": [mm(PX + 120, PY + 40, TABLE + 560), mm(PX + 118, PY + 10, TABLE + 540), mm(PX + 70, PY - 4, TABLE + 430), mm(PX + 10, PY - 4, TABLE + 330), mm(PX, PY, TABLE + 260)], "d": "5 mm", "color": "#e9eef0", "finish": "gloss", "ghost": True}]},
}
for i, (col, lane) in enumerate(BANDS):
    r0, r1 = prof[i], prof[i + 1]
    outline = [[f"{r0 - 3} mm", 0], [f"{r0} mm", 0], [f"{(r0 + r1) / 2 + .8:g} mm", f"{LAYER / 2} mm"], [f"{r1} mm", f"{LAYER} mm"], [f"{r1 - 3} mm", f"{LAYER} mm"]]
    if i == 0: outline = [[0, 0], [f"{r0} mm", 0], [f"{(r0 + r1) / 2 + .8:g} mm", f"{LAYER / 2} mm"], [f"{r1} mm", f"{LAYER} mm"], [f"{r1 - 3} mm", f"{LAYER} mm"], [f"{r0 - 3} mm", "3 mm"], [0, "3 mm"]]
    props[f"band{i+1}"] = {"at": mm(PX, PY - 10, BED + LAYER * i), "opacity": 0, "shapes": [{"lathe": outline, "color": col, "finish": "matte", "ghost": True}]}

steps = [{"t": "0.2 s", "for": "1.6 s", "camera": {"from": ["16 deg", "7 deg"], "at": mm(20, 150, 1050), "span": "2100 mm"}, "button": "Druck starten"}]
t = 1.6
for i, (col, lane) in enumerate(BANDS):
    steps += [{"t": f"{t:.2f} s", "for": "0.6 s", "drive": "changer.selector", "to": f"{17 * lane} mm", "hand": False},
              {"t": f"{t + .5:.2f} s", "for": "0.25 s", "change": "hose", "color": col}, {"t": f"{t + .6:.2f} s", "for": "0.25 s", "change": "feed", "color": col},
              {"t": f"{t + .8:.2f} s", "for": "0.5 s", "change": f"band{i+1}", "opacity": 1},
              {"t": f"{t + .8:.2f} s", "for": "0.5 s", "change": "head", "shift": mm(0, 0, LAYER * (i + 1) + 1)}]
    t += 1.45
steps += [{"t": f"{t:.2f} s", "for": "0.8 s", "change": "head", "shift": mm(0, 0, LAYER * 7 + 90)},
          {"t": f"{t + .3:.2f} s", "for": "1.4 s", "camera": {"from": ["20 deg", "10 deg"], "at": mm(PX, PY, BED + 70), "span": "620 mm"}}]
end1 = t + 2.4

SP = "row_lager.p04"                           # the spool that is taken out: stored, bottom right
sx, sz = M.BAY / 2 - 21 - M.STORE * 1.5, M.ROWS['lager'][1] + 102.43
grip_door = {"kind": "wrap", "at": mm(0, -29, 0), "from": [0, -1, 0], "thumb": [0, 0, 1]}
steps2 = [
 {"t": "0.3 s", "for": "1.5 s", "drive": "door_l", "to": "105 deg", "grip": "handle_left", "button": "Türen öffnen"},
 {"t": "1 s", "for": "1.7 s", "drive": "door_r", "to": "-105 deg", "hand": False},
 {"t": "2.8 s", "for": "1.6 s", "carry": SP, "to": mm(sx, -800, sz + 60), "lift": "11 mm", "hold": "0.5 s", "button": "Rolle holen"},
 {"t": "4.6 s", "for": "1.6 s", "carry": SP, "to": mm(820, -800, 486), "turn": [0, 0, 0], "lift": "60 mm"}]
# drying: the lid turns see-through, warm air circles over the spools and leaves on the left
def air(path, d, o, col="#ffa65c"): return {"tube": path, "d": f"{d} mm", "flow": "260 mm/s", "color": col, "opacity": o, "ghost": True}
warm = {"opacity": 0, "shapes": [
  air([mm(-262, 296, 242), mm(-268, 280, 308), mm(-300, 210, 328), mm(-330, 120, 326), mm(-350, 60, 280), mm(-352, 54, 180), mm(-330, 90, 122), mm(-285, 220, 124)], 26, .35),
  air([mm(-190, 296, 242), mm(-184, 280, 308), mm(-150, 210, 328), mm(-115, 120, 326), mm(-92, 60, 280), mm(-90, 54, 180), mm(-110, 90, 122), mm(-165, 220, 124)], 26, .35)]}
moist = {"opacity": 0, "shapes": [air([mm(-420, 320, 292), mm(-500, 320, 292), mm(-560, 320, 297), mm(-640, 310, 330), mm(-720, 300, 390)], 30, .4, "#dfe9ee")]}
steps3 = [
 {"t": "0.3 s", "for": "0.8 s", "change": "dryer_lid", "opacity": 0.12, "button": "Trocknen"},
 {"t": "0.6 s", "for": "1 s", "change": "heater", "color": "#ff7a2e", "glow": 1},
 {"t": "1 s", "for": "0.8 s", "change": "warm", "opacity": 1},
 {"t": "1.6 s", "for": "0.8 s", "change": "moist", "opacity": 1},
 {"t": "6.5 s", "for": "0.8 s", "change": "warm", "opacity": 0, "button": "Fertig"},
 {"t": "6.5 s", "for": "0.8 s", "change": "moist", "opacity": 0},
 {"t": "6.5 s", "for": "0.8 s", "change": "heater", "color": "#8f979d", "glow": 0},
 {"t": "7 s", "for": "0.8 s", "change": "dryer_lid", "opacity": 1}]
fixed_sizes = [f"top_board.t = {M.TOP_T} mm", f"door_left.w = {M.DOOR_W} mm", f"side_left.t = {M.T} mm"]
open_doors = {"door_l": {"start": "105 deg", "friction": "0.4 N·m"}, "door_r": {"start": "-105 deg", "friction": "0.4 N·m"}}
tab = {"title": "Try it", "about": "Türen öffnen, Rollen nehmen und mehrfarbig drucken", "show": "world", "format": "4.160", "physics": 8, "result": "illustrated",
 "floor": {"material": "smooth_concrete"},
 "place": {"sky": "evening", "walls": {"x": ["-1.5 m", "2.7 m"], "y": ["-3.2 m", "0.6 m"], "high": "2.6 m", "material": "painted_brick", "color": "#d9d5cb"}},
 "design": {"fixed": True, "finish": {"pane_left": "glass", "pane_right": "glass", "side_lights": "glow", "side_lights_top": "glow", "top_light": "glow"}, "hollow": ["dryer", "seal"], "loose": [SP]},
 "joints": {"door_l": {"start": "0 deg", "friction": "0.4 N·m"}, "door_r": {"start": "0 deg", "friction": "0.4 N·m"}, "changer.selector": {"sound": "motor"}},
 "grips": {"handle_left": grip_door, "handle_right": grip_door, SP: {"kind": "wrap", "at": mm(0, 90, 0), "from": [0, 1, 0], "thumb": [0, 0, 1]}},
 "props": props, "camera": {"from": ["16 deg", "9 deg"], "at": mm(250, 60, 860), "span": "2900 mm"},
 "scenes": [
  {"title": "Bunt drucken", "duration": f"{end1:.1f} s", "expect": ["joint of changer.selector over 100 mm"], "inputs": fixed_sizes, "steps": steps},
  {"title": "Rolle holen", "duration": "8 s", "expect": [f"{SP} on stool"], "inputs": fixed_sizes, "camera": {"from": ["14 deg", "14 deg"], "at": mm(230, -200, 520), "span": "2500 mm"}, "steps": steps2},
  {"title": "Trocknen", "duration": "8 s", "expect": [], "inputs": fixed_sizes, "joints": open_doors, "props": {"warm": warm, "moist": moist},
   "camera": {"from": ["-24 deg", "10 deg"], "at": mm(-230, 60, 330), "span": "1200 mm"}, "steps": steps3},
  {"title": "Abends", "duration": "6 s", "expect": [], "inputs": fixed_sizes,
   "lights": {"led": {"on": ["side_lights", "side_lights_top", "top_light"], "lm": 2600, "kelvin": 4000}, "lamp": {"on": "lamp", "lm": 260, "kelvin": 2700}},
   "props": {"lamp": {"model": "floor_lamp", "at": mm(-1130, -250, 0)}},
   "electronics": {"loop": {"rayTraced": "on > 0"}},
   "steps": [{"t": "1 s", "for": "0.1 s", "set": "on", "to": 1, "button": "Schranklicht an"}, {"t": "5.5 s", "for": "0.1 s", "set": "on", "to": 0, "button": "Tageslicht"}]}]}
json.dump(tab, open(OUT, "w"), ensure_ascii=False, indent=1)
print("ok", end1)
