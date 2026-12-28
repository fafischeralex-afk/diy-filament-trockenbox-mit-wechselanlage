#!/usr/bin/env python3
"""Writes the Partdown files of the filament sideboard. All sizes in mm and the world axes stand in masse.py."""
import math, os, sys
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
def w(name, text):
    with open(os.path.join(OUT, name + '.txt'), 'w') as f: f.write(text.strip('\n') + '\n')

# ---------- shared sizes ----------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import masse as M
from masse import *

# ---------- colours ----------
RAINBOW = [("rot","Rot","#d12f2f"),("zinnober","Zinnober","#e5502a"),("orange","Orange","#f07a22"),("bernstein","Bernstein","#f5a623"),
 ("gelb","Gelb","#f7cf2e"),("limette","Limette","#b9d331"),("hellgruen","Hellgrün","#6cbf43"),("gruen","Grün","#3aa655"),
 ("smaragd","Smaragd","#1f9d74"),("tuerkis","Türkis","#17a39a"),("cyan","Cyan","#1fb0c9"),("himmelblau","Himmelblau","#2f94e0"),
 ("blau","Blau","#2b6ad6"),("koenigsblau","Königsblau","#3a4fc9"),("indigo","Indigo","#5540b8"),("violett","Violett","#7a3fbf"),
 ("lila","Lila","#9c3fb5"),("magenta","Magenta","#c23a9c"),("pink","Pink","#e0528f"),("rose","Rosé","#e8708a")]
NEUTRAL = [("weiss","Weiß","#f2f1ec"),("natur","Natur","#e3dccb"),("hellgrau","Hellgrau","#b9bdc0"),("silber","Silber","#8f979d"),
 ("grau","Grau","#63696e"),("schwarz","Schwarz","#2a2c2f"),("bronze","Bronze","#8a5a3a"),("holz","Holz","#a9794a")]
CORE = ["#1d1f21", "#34383c", "#b58f62", "#1d1f21", "#c9cfd3"]     # black, grey, cardboard, clear
WIDTH = [68, 66, 68, 62, 70, 64]
SPOOL = {}
for i, (key, name, col) in enumerate(RAINBOW + NEUTRAL):
    wd = WIDTH[i % len(WIDTH)]; core = CORE[i % len(CORE)]
    SPOOL[key] = (name, col, wd)
    w(f'rolle_{key}.part', f'''
partdown 3
part "Rolle {name}" {{
  // Handelsübliche 1-kg-Rolle, nur zur Darstellung
  material "ABS"
  mass 1.25 kg
  color "{col}"
  bought
  designation ""
  param d = 200 mm in 150..205 mm "Durchmesser"
  param w = {wd} mm in 40..73 mm "Breite"
  // Halber Schnitt: zwei Flansche, dazwischen das Filament
  sketch half on xz {{ half = polygon([[27 mm, -w / 2], [d / 2, -w / 2], [d / 2, -w / 2 + 3 mm], [d / 2 - 6 mm, -w / 2 + 3 mm], [d / 2 - 6 mm, w / 2 - 3 mm], [d / 2, w / 2 - 3 mm], [d / 2, w / 2], [27 mm, w / 2]]) }}
  spool = revolve(half, axis: y)
  color spool.side(half.edge[0]) "{core}"
  color spool.side(half.edge[1]) "{core}"
  color spool.side(half.edge[2]) "{core}"
  color spool.side(half.edge[4]) "{core}"
  color spool.side(half.edge[5]) "{core}"
  color spool.side(half.edge[6]) "{core}"
  color spool.side(half.edge[7]) "{core}"
  frame axle = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')

# ---------- body, cut to size in the shop ----------
CHIP = 'material "Particle board, coated" (density: 680 kg/m3, modulus: 2.5 GPa, yield: 11 MPa)\n  color "#202225"'
for side, face, sg in (('links', 'left', -1), ('rechts', 'right', 1)):
    vents = f"""
  // Der Trockner atmet nur mit dem Raum: unten Zuluft, oben Abluft, nichts davon geht in den trockenen Schrank
  vent_holes = hole(board.left, at: [{', '.join(f'[{-VENTS_Y} mm, {z} mm]' for z in VENTS_Z)}], d: 35 mm)
  frame vents = axis(vent_holes, at: board.left)""" if side == 'links' else f"""
  // Zwei Schläuche zum Trockengerät neben dem Schrank: unten kommt trockene Luft herein, oben geht Schrankluft hinaus
  air_holes = hole(board.right, at: [{', '.join(f'[{AIR_Y} mm, {z} mm]' for z in AIR_Z)}], d: 35 mm)
  frame air = axis(air_holes, at: board.right)"""
    at = lambda pts: ', '.join(f'[{sg * y:g} mm, {z:g} mm]' for y, z in pts)
    w(f'seite_{side}.part', f"""
partdown 3
part "Seite {side}" {{
  // Zuschnitt {SIDE_H} × {SIDE_D} mm, steht auf dem Boden und trägt die Rohre; beide Seiten aufeinanderlegen und gemeinsam bohren
  {CHIP}
  made by saw then drill
  param t = {T} mm in 16..22 mm "Dicke"
  sketch side_plan on yz {{ side = rect({SIDE_D} mm, {SIDE_H} mm, center: [{Y_SIDE + SIDE_D / 2:g} mm, {SIDE_H / 2:g} mm]) }}
  board = extrude(side_plan, t)
  // Drei Rohrpaare übereinander, Abstand im Paar {2 * HALF} mm: unten Lager und Trockner, in der Mitte die Spuren 13 bis 24, oben die Spuren 1 bis 12
  tube_holes = hole(board.{face}, at: [{at(pipes())}], d: {TUBE_HOLE} mm)
  // Konfirmatschrauben in Boden und Querleiste
  screw_holes = hole(board.{face}, at: [{at([(y, FLOOR_Z + T / 2) for y in SCREWS_FLOOR] + [(Y_SIDE + T / 2, z) for z in SCREWS_RAIL])}], d: 7 mm){vents}
  frame tubes = axis(tube_holes, at: board.{face})
  // Vorgebohrt für die Rückwand
  back_holes = hole(board.back, at: [{', '.join(f'[-t / 2, {FLOOR_Z + z} mm]' for z in BACK_SIDE)}], d: 3 mm, depth: 32 mm)
  frame screws = axis(screw_holes, at: board.{face})
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
def plate(name, title, note, x0, x1, y0, y1, z0, z1, extra=''):
    w(name + '.part', f"""
partdown 3
part "{title}" {{
  // {note}
  {CHIP}
  made by saw then drill
  sketch plan on xy({z0:g} mm) {{ plan = rect({x1 - x0:g} mm, {y1 - y0:g} mm, center: [{(x0 + x1) / 2:g} mm, {(y0 + y1) / 2:g} mm]) }}
  board = extrude(plan, {z1 - z0:g} mm){extra}
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
g = .06                                     # a hair of air between boards that touch
plate('boden', 'Boden', f'Zuschnitt {BAY} × {SIDE_D} mm, zwischen den Seiten', -BAY / 2 + g, BAY / 2 - g, Y_SIDE, Y_BACK - g, FLOOR_Z, FLOOR_TOP, f"""
  // Hier kommen nur 24 Volt herein, das Netzteil hängt unter dem Boden
  power_hole = hole(board.bottom, at: [{GLAND[0]} mm, {-GLAND[1]} mm], d: {TUBE_HOLE} mm)
  frame power = axis(power_hole, at: board.bottom)
  // Vorgebohrt für die Schrauben durch Seiten und Rückwand
  left_holes = hole(board.left, at: [{', '.join(f'[{-y} mm, {FLOOR_Z + T / 2} mm]' for y in SCREWS_FLOOR)}], d: 5 mm, depth: 32 mm)
  right_holes = hole(board.right, at: [{', '.join(f'[{y} mm, {FLOOR_Z + T / 2} mm]' for y in SCREWS_FLOOR)}], d: 5 mm, depth: 32 mm)
  back_holes = hole(board.back, at: [{', '.join(f'[{-x} mm, {FLOOR_Z + T / 2} mm]' for x in BACK_FLOOR)}], d: 3 mm, depth: 32 mm)""")
BACK_SCREWS = [(s * (W - T) / 2, FLOOR_Z + z) for s in (-1, 1) for z in BACK_SIDE] + [(x, FLOOR_Z + T / 2) for x in BACK_FLOOR]
plate('rueckwand', 'Rückwand', f'Zuschnitt {W} × {BACK_H} mm, hinten aufgeschraubt; steift den Schrank aus', -W / 2, W / 2, Y_BACK, Y_BACK + T, FLOOR_Z, SIDE_H - g, f"""
  screw_holes = hole(board.back, at: [{', '.join(f'[{-x:g} mm, {z:g} mm]' for x, z in BACK_SCREWS)}], d: 4.5 mm)
  frame screws = axis(screw_holes, at: board.back)""")
plate('querleiste', 'Querleiste oben', f'Zuschnitt {BAY} × {RAIL_H} mm, vorn unter der Arbeitsplatte: hier dichten die Türen oben, dahinter sitzt das Licht', -BAY / 2 + g, BAY / 2 - g, Y_SIDE, Y_SIDE + T, RAIL_Z, SIDE_H - g, f"""
  left_hole = hole(board.left, at: [{-(Y_SIDE + T / 2)} mm, {SCREWS_RAIL[0]} mm], d: 5 mm, depth: 32 mm)
  right_hole = hole(board.right, at: [{Y_SIDE + T / 2} mm, {SCREWS_RAIL[0]} mm], d: 5 mm, depth: 32 mm)
  up_holes = hole(board.bottom, at: [{', '.join(f'[{x} mm, {-(Y_SIDE + T / 2)} mm]' for x in SCREWS_RAIL_TOP)}], d: 4.5 mm)
  frame up = axis(up_holes, at: board.bottom)""")
plate('sockel', 'Sockelleiste', f'Zuschnitt {PLINTH_W} × {PLINTH_H} mm, mit zwei Magnetschnäppern gehalten; dahinter kommt man an das Netzteil', -PLINTH_W / 2, PLINTH_W / 2, PLINTH_Y, PLINTH_Y + T, 1, 1 + PLINTH_H)
w('deckplatte.part', f"""
partdown 3
part "Arbeitsplatte" {{
  // Küchenarbeitsplatte {TOP_W} × {TOP_D} × {TOP_T} mm: darauf steht der Drucker
  material "Worktop, coated particle board" (density: 680 kg/m3, modulus: 2.5 GPa, yield: 9 MPa)
  color "#b98a54"
  made by saw then drill
  param t = {TOP_T} mm in 28..40 mm "Dicke"
  sketch plan on xy {{ outline = rect({TOP_W} mm, {TOP_D} mm, center: [0, {Y_TOP + TOP_D / 2:g} mm]) }}
  board = extrude(plan, t)
  soft_edge = fillet(edges(board.top, board.front), 5 mm)
  // Durchlass für Filamentschlauch und USB-Kabel zum Drucker
  outlet_hole = hole(board.top, at: [{OUTLET[0]} mm, {OUTLET[1]} mm], d: 35 mm)
  frame outlet = axis(outlet_hole, at: board.top)
  rail_holes = hole(board.bottom, at: [{', '.join(f'[{x} mm, {-(Y_SIDE + T / 2)} mm]' for x in SCREWS_RAIL_TOP)}], d: 3 mm, depth: 22 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('konfirmat.part', """
partdown 3
part "Konfirmatschraube mit Kappe" {
  // Hält Boden und Querleiste zwischen den Seiten; vorbohren 5 mm in die Kante, 7 mm durch die Seite
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#1a1b1d"
  bought
  designation "Konfirmatschraube 7 × 50 mit schwarzer Abdeckkappe"
  // rough: das Gewinde ist nur so dick gezeichnet wie sein Kern
  sketch half on xz { half = polygon([[0, -50 mm], [2.4 mm, -50 mm], [2.4 mm, -18.9 mm], [3.4 mm, -18.9 mm], [3.4 mm, 0.06 mm], [6.5 mm, 0.06 mm], [6 mm, 1.6 mm], [0, 1.6 mm]]) }
  bolt = revolve(half, axis: y)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}""")
w('holzschraube.part', """
partdown 3
part "Holzschraube" {
  // 4 × 50 hält die Rückwand, 4 × 70 die Querleiste an der Arbeitsplatte; durch das erste Brett 4,5 mm, im zweiten 3 mm vorbohren
  // rough: das Gewinde ist nur so dick gezeichnet wie sein Kern
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#1a1b1d"
  bought
  designation "Spanplattenschraube 4 mm, schwarz, mit Flachkopf"
  param length = 50 mm in 30..80 mm "Länge"
  sketch half on xz { half = polygon([[0, -length], [1.4 mm, -length], [1.4 mm, 0.06 mm], [4 mm, 0.06 mm], [3.6 mm, 1.8 mm], [0, 1.8 mm]]) }
  bolt = revolve(half, axis: y)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}""")
w('moebelwinkel.part', """
partdown 3
part "Möbelwinkel" {
  // Hält die Arbeitsplatte von unten an Seiten und Rückwand
  material "Galvanised steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#c9ced2"
  bought
  designation "Winkelverbinder 30 × 30 × 15 mm"
  sketch side_plan on xz(-7.5 mm) { angle = polygon([[0, 0], [30 mm, 0], [30 mm, -2 mm], [2 mm, -2 mm], [2 mm, -30 mm], [0, -30 mm]]) }
  angle = extrude(side_plan, 15 mm, down: true)
  frame seat = place(origin: [-0.06 mm, 0, 0.06 mm], z: [0, 0, 1], x: [1, 0, 0])
}""".replace('xz(-7.5 mm)', 'xz(7.5 mm)'))
# ---------- doors ----------
w('tuer.part', f"""
partdown 3
part "Tür" {{
  // Zuschnitt {DOOR_H} × {DOOR_W} mm, Fenster ausgesägt; unten bleibt sie zu und verdeckt Trockner und Lager
  {CHIP}
  made by saw then drill
  param w = {DOOR_W} mm in 400..520 mm "Breite"
  param h = {DOOR_H} mm in 600..1100 mm "Höhe"
  param border = {BORDER} mm in 50..90 mm "Rahmen um das Fenster"
  param sill = {SILL} mm in 60..400 mm "Unterkante Fenster"
  let t = {T} mm
  let win_w = w - 2 * border
  let win_h = h - sill - {TOP_BORDER} mm
  sketch leaf_plan on xz {{ leaf = rect(w, h, center: [w / 2, h / 2]) }}
  leaf = extrude(leaf_plan, t)
  sketch window_plan on leaf.front {{ window = rect(win_w, win_h, center: [w / 2, sill + win_h / 2]) }}
  window = cut(window_plan)
  // Töpfe der Scharniere, 5 mm vom Rand
  cups = hole(leaf.back, at: [{', '.join(f'[{-CUP_X} mm, {z} mm]' for z in HINGE_Z)}], d: {CUP_D} mm, depth: {CUP_DEEP} mm)
  grip_holes = hole(leaf.front, at: [[w - {HANDLE_X} mm, {HANDLE_Z - HANDLE_L / 2:g} mm], [w - {HANDLE_X} mm, {HANDLE_Z + HANDLE_L / 2:g} mm]], d: 4.5 mm)
  // why: Topfscharniere schwenken um einen gedachten Punkt; hier als fester Drehpunkt angenähert
  frame hinge = place(origin: [2 mm, -16 mm, 0], z: [0, 0, -1], x: [1, 0, 0])
  frame inside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame cup = axis(cups, at: leaf.back)
  frame grip = place(origin: [w - {HANDLE_X} mm, -t, {HANDLE_Z} mm], z: [0, 0, 1], x: [1, 0, 0])
  frame plate_low = place(origin: [w - {CATCH_X - 2} mm, 0, {CATCH_Z[0] + CATCH_H / 2 - DOOR_Z:g} mm], z: [0, 0, 1], x: [1, 0, 0])
  frame plate_high = place(origin: [w - {CATCH_X - 2} mm, 0, {CATCH_Z[1] - CATCH_H / 2 - DOOR_Z:g} mm], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('scheibe.part', f"""
partdown 3
part "Scheibe" {{
  // Klare Scheibe, liegt innen auf dem Türrahmen und kann nicht nach außen fallen; dazwischen dünnes Dichtband
  use door = part("tuer.part")
  // why: Polycarbonat splittert nicht, falls jemand gegen die Tür fällt
  material "Polycarbonate" (density: 1200 kg/m3, modulus: 2.3 GPa, yield: 60 MPa)
  color "#dbe6ea"
  made by saw then drill
  param t = 4 mm in 3..6 mm "Dicke"
  let over = {LAP} mm
  sketch pane_plan on xz(-1 mm) {{ pane = rect(door.win_w + 2 * over, door.win_h + 2 * over, center: [door.w / 2, door.sill + door.win_h / 2]) }}
  pane = extrude(pane_plan, t, down: true)
  frame inside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('klemmrahmen.part', f"""
partdown 3
part "Klemmleisten" {{
  // Gestufte Leisten: außen auf der Tür verschraubt, innen drücken sie auf die Scheibe. So geht keine Schraube durch die Scheibe
  // rough: als ein Ring gezeichnet, gedruckt werden acht Stücke je Tür
  use door = part("tuer.part")
  material "PETG"
  color "#232527"
  made by print
  let wide = {CLAMP_W} mm
  let gap = {LAP + 1} mm
  sketch foot_plan on xz(-0.06 mm) {{ foot = rect(door.win_w + 2 * wide, door.win_h + 2 * wide, center: [door.w / 2, door.sill + door.win_h / 2]) - rect(door.win_w + 2 * gap, door.win_h + 2 * gap, center: [door.w / 2, door.sill + door.win_h / 2]) }}
  foot = extrude(foot_plan, {STEP + .04:g} mm, down: true)
  sketch ring_plan on xz({-STEP - .06:g} mm) {{ ring = rect(door.win_w + 2 * wide, door.win_h + 2 * wide, center: [door.w / 2, door.sill + door.win_h / 2]) - rect(door.win_w, door.win_h, center: [door.w / 2, door.sill + door.win_h / 2]) }}
  ring = extrude(ring_plan, {CLAMP_T - STEP} mm, down: true)
  frame inside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('griff.part', f"""
partdown 3
part "Türgriff" {{
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#17181a"
  bought
  designation "Bügelgriff schwarz, Lochabstand {HANDLE_L} mm, mit Schrauben M4 × 25"
  let half = {HANDLE_L / 2:g} mm
  sketch bar_plan on xz(24 mm) {{ bar = slot(from: [0, -half - 14 mm], to: [0, half + 14 mm], width: 10 mm) }}
  bar = extrude(bar_plan, 10 mm)
  sketch feet_plan on xz(0.06 mm) {{ feet = circle(d: 9 mm, center: [0, -half]) + circle(d: 9 mm, center: [0, half]) }}
  feet = extrude(feet_plan, 25 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('schlagleiste.part', f"""
partdown 3
part "Schlagleiste" {{
  // Aluminium 40 × 2, darunter 2 mm Dichtband. Sitzt innen an der rechten Tür und deckt den Spalt zur linken ab. Deshalb die linke Tür zuerst öffnen
  use door = part("tuer.part")
  material "6061-T6"
  color "#2b2e31"
  made by saw then drill
  sketch plan on xy({FLOOR_TOP + 3 - DOOR_Z} mm) {{ strip = rect(40 mm, 3.4 mm, center: [door.w - {STRIP_ON - 20} mm, 1.76 mm]) }}
  strip = extrude(plan, {STRIP_L} mm)
  frame inside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('dichtung.part', f"""
partdown 3
part "Türdichtung" {{
  // Hohles P-Profil rundum auf den Vorderkanten; Scharniere und Magnete drücken es auf etwa 3 mm
  material "EPDM foam" (density: 150 kg/m3)
  color "#141517"
  bought
  designation "P-Profil-Dichtung EPDM 9 × 5,5 mm, selbstklebend, für 2 bis 5 mm Spalt"
  sketch ring_plan on xz({-DOOR_BACK - .06:g} mm) {{ ring = rect({W - 12} mm, {RAIL_Z + 24 - (FLOOR_Z + 5)} mm, center: [0, {(RAIL_Z + 24 + FLOOR_Z + 5) / 2:g} mm], corner: 2 mm) - rect({W - 30} mm, {RAIL_Z + 24 - (FLOOR_Z + 5) - 18} mm, center: [0, {(RAIL_Z + 24 + FLOOR_Z + 5) / 2:g} mm]) }}
  ring = extrude(ring_plan, {SEAL - .12:g} mm, down: true)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('magnetschnaepper.part', f"""
partdown 3
part "Magnetschnäpper" {{
  // Vier ziehen die Türen an die Dichtung, zwei halten die Sockelleiste
  material "ABS" (density: 2500 kg/m3, modulus: 2 GPa, yield: 40 MPa)
  color "#4a3a2c"
  bought
  designation "Magnetschnäpper 4 kg, 45 × 14 × 15 mm, mit Gegenplatte"
  sketch plan on xy(-0.06 mm) {{ catch = rect({CATCH_W} mm, {CATCH_D} mm, center: [0, {CATCH_D / 2:g} mm]) }}
  catch = extrude(plan, {CATCH_H - .1:g} mm, down: true)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('magnetplatte.part', f"""
partdown 3
part "Gegenplatte" {{
  // Gehört zum Magnetschnäpper
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#c9ced2"
  bought
  designation ""
  sketch plan on xz(-0.06 mm) {{ plate = rect({CATCH_W} mm, {CATCH_H - 2} mm, center: [0, 0]) }}
  plate = extrude(plan, {PLATE_T} mm, down: true)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('scharniertopf.part', """
partdown 3
part "Scharnier, Topf" {
  material "Mild steel" (density: 3000 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#c9ced2"
  bought
  designation "Topfscharnier 35 mm, 110 Grad, Eckanschlag, mit Dämpfung und Kreuzplatte"
  sketch cup_plan on xy(-12.4 mm) { cup = circle(d: 34.9 mm) }
  cup = extrude(cup_plan, 12.3 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}""")
w('scharnierarm.part', f"""
partdown 3
part "Scharnier, Arm" {{
  // rough: gehört zum Topf, der Arm ist hier fest gezeichnet; Kreuzplatte {PLATE_Y} mm hinter der Vorderkante der Seite
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#c9ced2"
  bought
  designation ""
  sketch plate_plan on yz(0.06 mm) {{ plate = rect(24 mm, 52 mm, center: [{PLATE_Y} mm, 0], corner: 4 mm) }}
  plate = extrude(plate_plan, 3 mm)
  sketch arm_plan on yz(3.06 mm) {{ arm = rect(66 mm, 16 mm, center: [{PLATE_Y} mm, 0], corner: 3 mm) }}
  arm = extrude(arm_plan, 13 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('winkel.part', """
partdown 3
part "Wandwinkel" {
  // Hält den Schrank an der Wand, falls sich jemand an die offene Tür hängt; sitzt hinter dem Drucker auf der Arbeitsplatte
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#2b2e31"
  bought
  designation "Winkelverbinder 60 × 60 × 60 mm, 3 mm dick (oder selbst aus Flachstahl gekantet)"
  param t = 3 mm in 2..4 mm "Dicke"
  sketch side_plan on yz { angle = polygon([[0, 0], [0, 60 mm], [-t, 60 mm], [-t, t], [-60 mm, t], [-60 mm, 0]]) }
  angle = extrude(side_plan, 60 mm, both: true)
  inner_bend = fillet(edges(angle.side(side_plan.angle.edge[3]), angle.side(side_plan.angle.edge[2])), 2 mm)
  wall_holes = hole(angle.front, at: [[-18 mm, 30 mm], [18 mm, 30 mm]], d: 6.5 mm)
  board_holes = hole(angle.top, at: [[-18 mm, -20 mm], [18 mm, -20 mm], [-18 mm, -45 mm], [18 mm, -45 mm]], d: 5 mm, depth: 100 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}""")
# ---------- pipes ----------
w('rohr.part', f"""
partdown 3
part "Tragrohr" {{
  // Geht durch beide Seiten und lässt sich seitlich herausziehen, zum Beispiel um den Trockner später einzubauen
  material "Steel tube S235" (density: 7850 kg/m3, modulus: 210 GPa, yield: 235 MPa)
  color "#c3c8cc"
  made by saw
  param length = {W} mm in 500..1000 mm "Länge"
  // why: Halbzoll-Rohr mit 2,6 mm Wand gibt es überall als Meterstück, 20 × 2 mm wäre zu knapp
  param d = {T_D} mm in 20..25 mm "Durchmesser"
  param wall = {T_W} mm in 2..4 mm "Wandstärke"
  sketch ring_plan on yz {{ ring = circle(d: d) - circle(d: d - 2 * wall) }}
  tube = extrude(ring_plan, length)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}""")
w('rohrkappe.part', """
partdown 3
part "Rohrkappe" {
  // Verschließt das Rohr außen, dichtet das Loch ab und hält das Rohr fest; zwei Schrauben 3 × 16
  // why: Kerbe im Zapfen für die Schweißnaht, die innen im Rohr sitzt
  material "PETG"
  color "#1d1f21"
  made by print(walls: 3, infill: 30)
  sketch flange_plan on xy(0.06 mm) { flange = circle(d: 40 mm) }
  flange = extrude(flange_plan, 3 mm)
  sketch plug_plan on xy(-15 mm) { plug = circle(d: 15.7 mm) - circle(d: 11 mm) - rect(10 mm, 5 mm, center: [0, 7 mm]) }
  plug = extrude(plug_plan, 15.5 mm)
  soft = fillet(edges(flange.top, flange.sides), 1.2 mm)
  screws = hole(flange.top, at: [[-16 mm, 0], [16 mm, 0]], d: 3.4 mm, counterbore_d: 6 mm, counterbore_depth: 1.4 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}""")
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rewinder.py')).read())

# which colour sits where
SETS = {'lager': ["silber", "grau", "holz", "weiss", "schwarz"], 'geladen': ["rot", "orange", "gelb", "hellgruen", "smaragd", "cyan", "blau", "violett", "pink", "weiss", "grau", "schwarz"],
        'mitte': ["zinnober", "bernstein", "limette", "gruen", "tuerkis", "himmelblau", "koenigsblau", "indigo", "lila", "magenta", "rose", "natur"]}
def slot_x(row, i):
    if row != 'lager': return -ROOM / 2 + PITCH * (i + .5)
    return BAY / 2 - 21 - STORE * (len(SETS[row]) - i - .5)       # leaves room for the hinge
TITLE = {'lager': "Lager vorn, neben dem Trockner", 'geladen': "Obere Reihe, Spuren 1 bis 12", 'mitte': "Mittlere Reihe, Spuren 13 bis 24" if FULL else "Mittlere Reihe"}
for r in ROWS:
    keys = SETS[r]; loaded = r == 'geladen' or (FULL and r == 'mitte')
    cy, up = cradle(100) if loaded else (0, rise(100, R_TUBE))
    L = ['partdown 3', f'assembly "{TITLE[r]}" {{', f'  // {"Zwölf Rollen, jede auf ihrem Aufwickler und fest mit einer Spur des Wechslers verbunden" if loaded else "Die Rollen liegen frei auf zwei Rohren und lassen sich einzeln nach vorn herausnehmen"}']
    for i, k in enumerate(keys): L.append(f'  use p{i+1:02d} = part("rolle_{k}.part")')
    if loaded:
        for i, k in enumerate(keys): L.append(f'  use r{i+1:02d} = assembly("aufwickler.asm", w: {SPOOL[k][2]} mm)')
    for i, k in enumerate(keys):
        x = slot_x(r, i)
        L.append(f'  frame a{i+1:02d} = place(origin: [{x:.1f} mm, {cy:.2f} mm, {up:.2f} mm], z: [1, 0, 0], x: [0, 0, 1])')
        L.append(f'  joint j{i+1:02d} = fixed(a{i+1:02d}, p{i+1:02d}.axle, same_way: true)')
        if loaded:
            L.append(f'  frame b{i+1:02d} = place(origin: [{x:.1f} mm, 0, 0], z: [0, 0, 1], x: [1, 0, 0])')
            L.append(f'  joint k{i+1:02d} = fixed(b{i+1:02d}, r{i+1:02d}.world, same_way: true)')
    L.append('}'); w(f'reihe_{r}.asm', '\n'.join(L))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen2.py')).read())
