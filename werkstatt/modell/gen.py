#!/usr/bin/env python3
"""Writes the Partdown files of the filament cabinet. All sizes in mm, world axes: x right, y back, z up, cabinet front at y=0."""
import math, os, sys
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
def w(name, text):
    with open(os.path.join(OUT, name + '.txt'), 'w') as f: f.write(text.strip('\n') + '\n')

# ---------- shared sizes ----------
W, D, H = 930, 400, 1000
BOARD, BAY = 18, 890                       # side boards, clear width between them
ROOM = BAY - 10                             # room for spools between the split pins
N = 12; PITCH = ROOM / N
Y0 = 146; HALF = 42                        # spool centre depth, half the spacing of a pair of tubes
ROWS = [118, 372, 634]                    # tube axis heights: 0 is the half row beside and inside the dryer
LOADED = {1, 2}
T_D, T_W = 21.3, 2.6                      # half-inch steel pipe, sold everywhere
R_TUBE = T_D / 2
TIE = {3, 5}                              # tubes welded to end plates: rear tube of both loaded rows, they tie the side boards together
GAP = 20                                  # skirting board: space between cabinet and wall
LANES, LP = 24, 17
XL0, YC, ZL = -104, 178, 918              # changer origin: lane 1 axis
OUT_Z, BOLT_Z = ZL + 28, ZL + 45           # tube outlet, upper screws of the side boards
PSU_Y, PSU_Z, CAB_Z, CAB_Y = 90, 640, 890, 283   # power supply on the left outside, place of its cable gland
def rise(r_spool, r_sup): return math.sqrt((r_spool + r_sup) ** 2 - HALF ** 2) + .06      # a hair above contact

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

# ---------- cabinet ----------
w('schrank.part', f'''
partdown 3
part "Stahlschrank" {{
  // Gebrauchter Büroschrank mit Flügeltüren, mattschwarz lackiert
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#202225"
  bought
  designation "Aktenschrank Stahl, gebraucht, ca. {{width:mm}} × {{depth:mm}} × {{height:mm}} mm"
  param width = {W} mm in 800..1000 mm "Breite"
  param depth = {D} mm in 380..500 mm "Tiefe mit Türen"
  param height = {H} mm in 950..1100 mm "Höhe"
  param sheet = 1 mm in 0.7..1.5 mm "Blechdicke"
  let door = 20 mm
  let plinth = 75 mm
  let lip = 22 mm
  let middle = (height + plinth) / 2
  let tall = height - plinth

  // Blechkasten, vorne offen
  sketch footprint on xy(plinth) {{ outline = rect(width, depth - door, center: [0, (depth + door) / 2]) }}
  box = extrude(footprint, tall)
  hollow = shell(open: box.front, wall: sheet)

  // Umlaufende Kante vorn: steift die Front aus, trägt Dichtung und Licht
  sketch rim_plan on xz(-door) {{ rim = rect(width, tall, center: [0, middle]) - rect(width - 2 * lip, tall - 2 * lip, center: [0, middle]) }}
  rim = extrude(rim_plan, sheet, down: true)
  sketch fold_plan on xz(-door) {{ fold = rect(width - 2 * lip + 2 * sheet, tall - 2 * lip + 2 * sheet, center: [0, middle]) - rect(width - 2 * lip, tall - 2 * lip, center: [0, middle]) }}
  fold = extrude(fold_plan, 18 mm, down: true)

  // Zurückgesetzter Sockel
  sketch plinth_plan on xy {{ ring = rect(width - 20 mm, depth - 45 mm, center: [0, depth / 2 + 12 mm]) - rect(width - 23 mm, depth - 48 mm, center: [0, depth / 2 + 12 mm]) }}
  plinth_ring = extrude(plinth_plan, plinth + sheet)

  // Durchlass für Filamentschlauch und USB-Kabel zum Drucker
  outlet_hole = hole(box.right, at: [100 mm, {OUT_Z} mm], d: 28 mm, depth: 6 mm)
  // Der Trockner atmet nur mit dem Raum: unten Zuluft, oben Abluft, nichts davon geht in den trockenen Schrank
  vent_holes = hole(box.left, at: [[-320 mm, 150 mm], [-320 mm, 290 mm]], d: 32.4 mm, depth: 6 mm)
  // Löcher für die Wandwinkel oben
  bracket_bolts = hole(box.top, at: [[-318 mm, 368 mm], [-282 mm, 368 mm], [-318 mm, 336 mm], [-282 mm, 336 mm], [282 mm, 368 mm], [318 mm, 368 mm], [282 mm, 336 mm], [318 mm, 336 mm]], d: 6.5 mm, depth: 6 mm)
  // Das Netzteil hängt außen links, hier kommen nur 24 Volt herein
  // why: an der Seite, damit das Kabel nicht zwischen Rückwand und Zimmerwand gequetscht wird und die Platte oben frei bleibt; weiter vorn als die Abluft des Trockners
  power_hole = hole(box.left, at: [{-CAB_Y} mm, {CAB_Z} mm], d: 20.5 mm, depth: 6 mm)
  strap_screws = hole(box.left, at: [{', '.join(f'[{-(PSU_Y + a)} mm, {PSU_Z + b} mm]' for a in (-11, 96) for b in (40, 160))}], d: 4.5 mm, depth: 6 mm)
  // Je zwei Schrauben oben und unten halten die Seitenwangen am Schrank
  board_bolts_right = hole(box.right, at: [[70 mm, {BOLT_Z} mm], [230 mm, {BOLT_Z} mm], [70 mm, 100 mm], [230 mm, 100 mm]], d: 5.5 mm, depth: 6 mm)
  board_bolts_left = hole(box.left, at: [[-70 mm, {BOLT_Z} mm], [-230 mm, {BOLT_Z} mm], [-70 mm, 100 mm], [-230 mm, 100 mm]], d: 5.5 mm, depth: 6 mm)

  frame hinge_left = place(origin: [-width / 2 - 1 mm, door - 1 mm, plinth + 3 mm], z: [0, 0, -1], x: [1, 0, 0])
  frame hinge_right = place(origin: [width / 2 + 1 mm, door - 1 mm, plinth + 3 mm], z: [0, 0, -1], x: [-1, 0, 0])
  frame outlet = axis(outlet_hole, at: box.right)
  frame vents = axis(vent_holes, at: box.left)
  frame power = axis(power_hole, at: box.left)
  frame bolts_right = axis(board_bolts_right, at: box.right)
  frame bolts_left = axis(board_bolts_left, at: box.left)
}}''')

w('tuer.part', '''
partdown 3
part "Tür" {
  // Schranktür mit ausgeschnittenem Fenster; unten bleibt sie zu und verdeckt die Technik
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#202225"
  made by cut then drill
  param w = 463 mm in 380..500 mm "Breite"
  param h = 920 mm in 850..1020 mm "Höhe"
  param border = 42 mm in 35..70 mm "Rahmen um das Fenster"
  param sill = 286 mm in 40..500 mm "Unterkante Fenster"
  let t = 20 mm
  let top_border = 48 mm
  let win_w = w - 2 * border
  let win_h = h - sill - top_border

  // Blechwanne, zum Schrank hin offen
  sketch leaf_plan on xz { leaf = rect(w, h, center: [w / 2, h / 2]) }
  leaf = extrude(leaf_plan, t)
  hollow = shell(open: leaf.back, wall: 1 mm)
  // Fenster, mit Stichsäge oder Trennscheibe ausgeschnitten
  sketch window_plan on leaf.front { window = rect(win_w, win_h, center: [w / 2, sill + win_h / 2], corner: 4 mm) }
  window = cut(window_plan, depth: 5 mm)

  // Drehpunkt knapp vor der Schrankecke, damit die Tür beim Öffnen nicht anstößt
  frame hinge = place(origin: [-2 mm, -1 mm, 0], z: [0, 0, -1], x: [1, 0, 0])
  frame inside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame magnet_low = place(origin: [w - 14 mm, -t + 1 mm, 10.5 mm], z: [0, 1, 0], x: [1, 0, 0])
  frame magnet_high = place(origin: [w - 14 mm, -t + 1 mm, h - 10.5 mm], z: [0, 1, 0], x: [1, 0, 0])
  frame grip = place(origin: [w - border / 2, -t, 400 mm], z: [0, 0, 1], x: [1, 0, 0])
}''')

w('scheibe.part', '''
partdown 3
part "Scheibe" {
  // Klare Scheibe, liegt innen auf dem Kantenprofil des Fensters und kann nicht nach außen fallen
  use door = part("tuer.part")
  // why: Polycarbonat splittert nicht, falls jemand gegen die Tür fällt
  material "Polycarbonate" (density: 1200 kg/m3, modulus: 2.3 GPa, yield: 60 MPa)
  color "#dbe6ea"
  made by saw
  param t = 4 mm in 3..6 mm "Dicke"
  let over = 12 mm
  sketch pane_plan on xz(13 mm) { pane = rect(door.win_w + 2 * over, door.win_h + 2 * over, center: [door.w / 2, door.sill + door.win_h / 2]) }
  pane = extrude(pane_plan, t)
  frame inside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')

w('klemmrahmen.part', '''
partdown 3
part "Klemmrahmen" {
  // Hält die Scheibe von innen auf ganzer Länge gegen das Kantenprofil
  // rough: als ein Ring gezeichnet, gebaut werden vier Leisten
  use door = part("tuer.part")
  material "6061-T6"
  color "#2b2e31"
  made by saw then drill
  let wide = 20 mm
  sketch ring_plan on xz(10 mm) { ring = rect(door.win_w + 2 * wide, door.win_h + 2 * wide, center: [door.w / 2, door.sill + door.win_h / 2]) - rect(door.win_w, door.win_h, center: [door.w / 2, door.sill + door.win_h / 2]) }
  ring = extrude(ring_plan, 3 mm)
  frame inside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')

w('griff.part', '''
partdown 3
part "Griffleiste" {
  // Senkrechte Eichenleiste mit Griffmulde, verdeckt die alten Schlosslöcher
  material "Oak" (density: 710 kg/m3, modulus: 11 GPa, yield: 40 MPa)
  color "#b98a54"
  made by saw then router
  param length = 360 mm in 200..800 mm "Länge"
  sketch bar_plan on xy { bar = rect(26 mm, 28 mm, center: [0, -14 mm], corner: [3 mm, 3 mm, 9 mm, 9 mm]) }
  bar = extrude(bar_plan, length)
  soft_ends = fillet(edges(bar.top + bar.bottom, bar.front), 4 mm)
  // Mulde für die Finger auf beiden Seiten
  sketch groove_plan on yz { groove = slot(from: [-10 mm, 40 mm], to: [-10 mm, length - 40 mm], width: 9 mm) }
  grooves = cut(groove_plan)
  sketch core_plan on xz { core = rect(13 mm, length - 40 mm, center: [0, length / 2]) }
  core = extrude(core_plan, 16 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')

w('deckplatte.part', f'''
partdown 3
part "Deckplatte" {{
  // Eichenplatte: macht aus dem Büroschrank ein Möbel, trägt die Kippsicherung
  material "Oak" (density: 710 kg/m3, modulus: 11 GPa, yield: 40 MPa)
  color "#b98a54"
  made by saw then router
  // why: 18 mm dick und 400 mm tief, so gibt es Eiche-Leimholz fertig im Baumarkt
  param t = 18 mm in 16..30 mm "Dicke"
  sketch plan on xy {{ outline = rect({W + 16} mm, {D} mm, center: [0, {D / 2:g} mm], corner: [10 mm, 10 mm, 2 mm, 2 mm]) }}
  board = extrude(plan, t)
  // Für die Wandwinkel: M6 durch Platte und Schrankdach, innen mit großen Scheiben
  bracket_bolts = hole(board.top, at: [[-318 mm, 368 mm], [-282 mm, 368 mm], [-318 mm, 336 mm], [-282 mm, 336 mm], [282 mm, 368 mm], [318 mm, 368 mm], [282 mm, 336 mm], [318 mm, 336 mm]], d: 6.5 mm)
  soft_edge = fillet(edges(board.top + board.bottom, board.front), 4 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')

w('winkel.part', '''
partdown 3
part "Kippsicherung" {
  // Stahlwinkel an die Wand: ohne ihn darf der Schrank nicht beladen werden
  // Vier M6-Schrauben je Winkel gehen durch die Deckplatte und das Schrankdach
  // why: Die Wandschrauben sitzen dicht über der Biegung, damit der Winkel sich beim Kippen nicht aufbiegt
  // why: Der Schrank steht wegen der Fußleiste nicht an der Wand an, der Winkel überbrückt den Abstand; Löcher erst am Aufstellort anzeichnen
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#2b2e31"
  made by saw then drill then bend
  param t = 4 mm in 3..6 mm "Dicke"
  param lever = 32 mm in 25..60 mm "Höhe der Wandschrauben"
  param gap = 20 mm in 0..40 mm "Abstand zur Wand wegen Fußleiste"
  sketch side_plan on yz { angle = polygon([[0, 0], [0, 60 mm], [-t, 60 mm], [-t, t], [-80 mm - gap, t], [-80 mm - gap, 0]]) }
  angle = extrude(side_plan, 60 mm, both: true)
  inner_bend = fillet(edges(angle.side(side_plan.angle.edge[3]), angle.side(side_plan.angle.edge[2])), 3 mm)
  wall_holes = hole(angle.front, at: [[-18 mm, lever], [18 mm, lever]], d: 8.5 mm)
  board_holes = hole(angle.top, at: [[-18 mm, -32 mm - gap], [18 mm, -32 mm - gap], [-18 mm, -64 mm - gap], [18 mm, -64 mm - gap]], d: 6.5 mm, depth: 100 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')

# ---------- rack ----------
pts = ',\n    '.join(f'[{Y0 + (-HALF if i % 2 == 0 else HALF)} mm, {ROWS[i // 2]} mm]' for i in range(2 * len(ROWS)) if i not in TIE)
tie_pts = ', '.join(f'[{Y0 + HALF + a} mm, {ROWS[i // 2] + b} mm]' for i in sorted(TIE) for a in (-20, 20) for b in (-20, 20))
w('wange.part', f'''
partdown 3
part "Seitenwange" {{
  // Multiplexplatte links und rechts, nimmt alle Rohre auf; beide Platten gemeinsam bohren
  material "Birch plywood" (density: 680 kg/m3, modulus: 8 GPa, yield: 30 MPa)
  color "#c9a877"
  made by saw then drill
  param t = {BOARD} mm in 15..24 mm "Dicke"
  param tube_hole = 21.8 mm in 21.5..22.5 mm "Bohrung für die Rohre"
  sketch side_plan on yz {{ side = rect(217 mm, {H - 15 - 76} mm, center: [154.5 mm, {(H - 15 + 76) / 2:g} mm]) }}
  board = extrude(side_plan, t)
  // Je Reihe zwei Rohre im Abstand {2 * HALF} mm: jede Rolle von etwa 150 bis 205 mm liegt sicher darin
  tube_holes = hole(board.right, at: [
    {pts}], d: tube_hole)
  // Je vier Löcher für die angeschweißten Platten der zwei Zugrohre
  // why: ohne feste Verbindung könnten die Wangen auseinandergehen und eine ganze Reihe fallen lassen
  tie_screws = hole(board.right, at: [{tie_pts}], d: 5 mm)
  // Löcher für die Schrauben durch die Schrankwand
  wall_screws = hole(board.right, at: [[70 mm, {BOLT_Z} mm], [230 mm, {BOLT_Z} mm], [70 mm, 100 mm], [230 mm, 100 mm]], d: 5.5 mm)
  // Bohrung für den Winkel, der den Querträger des Wechslers hält
  beam_hole = hole(board.right, at: [{YC + 6.5:g} mm, {ZL - 25} mm], d: 5.5 mm)
  // Ausgang für den Schlauch zum Drucker, links und rechts gleich gebohrt
  outlet_hole = hole(board.right, at: [100 mm, {OUT_Z} mm], d: 28.5 mm)
  frame tube_seats = axis(tube_holes, at: board.right)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')

w('rohr.part', f'''
partdown 3
part "Tragrohr" {{
  // Liegt links und rechts in den Wangen; für große Rollen einen Splint ziehen, Rohr verschieben und herausnehmen
  material "Steel tube S235" (density: 7850 kg/m3, modulus: 210 GPa, yield: 235 MPa)
  color "#c3c8cc"
  made by saw
  param length = {BAY + 16} mm in 500..950 mm "Länge"
  // why: Halbzoll-Rohr mit 2,6 mm Wand gibt es überall als Meterstück, 20 × 2 mm wäre zu knapp
  param d = {T_D} mm in 20..25 mm "Durchmesser"
  param wall = {T_W} mm in 2..4 mm "Wandstärke"
  let in_board = 8 mm
  sketch ring_plan on yz {{ ring = circle(d: d) - circle(d: d - 2 * wall) }}
  tube = extrude(ring_plan, length)
  // why: Je ein Splint dicht an jeder Wange, sonst könnte das Rohr seitlich wandern und herausfallen
  sketch pin_plan on xz(15 mm) {{ holes = circle(d: 3.5 mm, center: [in_board + 1.95 mm, 0]) + circle(d: 3.5 mm, center: [length - in_board - 1.95 mm, 0]) }}
  pin_holes = cut(pin_plan, depth: 30 mm)
  frame seat = place(origin: [in_board, 0, 0], z: [1, 0, 0], x: [0, 1, 0])
  frame pin_left = place(origin: [in_board + 1.95 mm, 0, 0], z: [0, 1, 0], x: [1, 0, 0])
  frame pin_right = place(origin: [length - in_board - 1.95 mm, 0, 0], z: [0, 1, 0], x: [1, 0, 0])
}}''')

w('splint.part', '''
partdown 3
part "Splint" {
  // Hält das Rohr zwischen den Wangen; von Hand gesteckt und gezogen
  // rough: als glatter Stift gezeichnet
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#aab0b5"
  bought
  designation "Splint DIN 94, 3,2 × 32 mm, verzinkt"
  sketch round_plan on xy(-16 mm) { round = circle(d: 3.2 mm) }
  pin = extrude(round_plan, 32 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')

w('tragrohr.asm', '''
partdown 3
assembly "Tragrohr mit Splinten" {
  use tube = part("rohr.part")
  use pins = part("splint.part", copies: 2)
  frame place_tube = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 1, 0])
  joint tube_joint = fixed(place_tube, tube.seat, same_way: true)
  joint pin_joint_a = fixed(tube.pin_left, pins[0].seat, same_way: true)
  joint pin_joint_b = fixed(tube.pin_right, pins[1].seat, same_way: true)
}''')

w('zugrohr.part', f'''
partdown 3
part "Zugrohr" {{
  // Tragrohr mit angeschweißten Endplatten: hält die beiden Seitenwangen fest zusammen und trägt wie die anderen Rohre
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#c3c8cc"
  made by saw then drill then weld
  param length = {BAY - .2:g} mm in 500..950 mm "Länge über die Platten"
  let plate = 4 mm
  sketch ring_plan on yz(plate) {{ ring = circle(d: {T_D} mm) - circle(d: {T_D - 2 * T_W:g} mm) }}
  tube = extrude(ring_plan, length - 2 * plate)
  sketch left_plan on yz {{ left_plate = rect(60 mm, 60 mm, corner: 4 mm) }}
  left_plate = extrude(left_plan, plate)
  sketch right_plan on yz(length - plate) {{ right_plate = rect(60 mm, 60 mm, corner: 4 mm) }}
  right_plate = extrude(right_plan, plate)
  // why: Loch in jeder Platte, damit beim Schweißen heiße Luft entweichen kann
  vent_left = hole(left_plate.start, at: [0, 0], d: 8 mm, depth: 4.2 mm)
  vent_right = hole(right_plate.end, at: [0, 0], d: 8 mm, depth: 4.2 mm)
  screws_left = hole(left_plate.start, at: [[-20 mm, -20 mm], [20 mm, -20 mm], [-20 mm, 20 mm], [20 mm, 20 mm]], d: 5 mm, depth: 4.2 mm)
  screws_right = hole(right_plate.end, at: [[-20 mm, -20 mm], [20 mm, -20 mm], [-20 mm, 20 mm], [20 mm, 20 mm]], d: 5 mm, depth: 4.2 mm)
  frame seat = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 1, 0])
}}''')
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rewinder.py')).read())

# which colour sits where
def colours(row):
    if row == 0: return ["schwarz","silber","grau","bronze","weiss"]
    if row == 1: return [k for k, _, _ in RAINBOW[12:]] + ["weiss","hellgrau","schwarz","holz"]
    return [RAINBOW[c][0] for c in range(N)]                       # 24 loaded spools, 24 different colours
def slot_x(row, i): return ROOM / 2 - PITCH * (5 - i - .5) if row == 0 else -ROOM / 2 + PITCH * (i + .5)
TITLE = {0: "Reihe unten (Lager neben dem Trockner)"}
for r, z in enumerate(ROWS):
    keys = colours(r); loaded = r in LOADED
    cy, up = cradle(100) if loaded else (0, rise(100, R_TUBE))
    L = [f'partdown 3', f'assembly "{TITLE.get(r, f"Reihe {r} (" + ("geladen" if loaded else "Lager") + ")")}" {{',
         f'  // {"Zwölf Rollen, jede auf ihrem Aufwickler und fest mit einer Spur des Wechslers verbunden" if loaded else "Die Rollen liegen frei auf zwei Rohren und lassen sich einzeln nach vorn herausnehmen"}']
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
