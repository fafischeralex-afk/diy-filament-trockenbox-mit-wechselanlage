# ---------- tubes from the rewinders to the changer, one per lane ----------
BEND = 40                                     # tube bend radius
YP = {6: 326, 5: 345}                         # depth of the two layers of tubes behind the spools
def hose(i):
    c, r = i // 2, 5 + i % 2; xs, xl = slot_x(r, c), XL0 + LP * i
    za, zb = (1440, 1768) if r == 5 else (1668, 1768)
    return [[xs, Y0 + RW_BACK + .1, ROWS[r] + RW_OUT], [xs, YP[r], ROWS[r] + RW_OUT], [xs, YP[r], za], [xl, YP[r], zb], [xl, YP[r], ZL], [xl, YC + 44.1, ZL]]
def hose_length(p):
    L = sum(math.dist(a, b) for a, b in zip(p, p[1:]))
    for a, b, c in zip(p, p[1:], p[2:]):
        u = [(y - x) / math.dist(a, b) for x, y in zip(a, b)]; v = [(y - x) / math.dist(b, c) for x, y in zip(b, c)]
        ang = math.acos(max(-1, min(1, sum(x * y for x, y in zip(u, v))))); L -= 2 * BEND * math.tan(ang / 2) - BEND * ang
    return L
HOSES = [hose(i) for i in range(LANES)]; HOSE_M = sum(hose_length(p) for p in HOSES) / 1000
print(f'tubes inside: {HOSE_M:.1f} m, {min(map(hose_length, HOSES)):.0f}..{max(map(hose_length, HOSES)):.0f} mm')
w('schlauch.part', f'''
partdown 3
part "Zuführschlauch" {{
  // PTFE-Schlauch von einem Aufwickler zu seiner Spur im Wechsler
  // rough: Verlauf vereinfacht, der echte Schlauch legt sich in weichen Bögen
  // why: 2,5 mm innen statt 2 mm, damit das Filament in den Bögen wenig reibt
  material "PTFE" (density: 2200 kg/m3, modulus: 0.5 GPa, yield: 20 MPa)
  color "#eceff0"
  bought
  designation "PTFE-Schlauch 2,5 × 4 mm"
  param xs = 0 mm in -450..450 mm "Rolle, seitlich"
  param zs = 1600 mm in 1000..1800 mm "Rolle, Höhe"
  param xl = 100 mm in -450..450 mm "Spur, seitlich"
  param yp = 326 mm in 300..380 mm "Tiefe hinter den Rollen"
  param za = 1668 mm in 1200..1800 mm "Beginn der Schräge"
  sketch start_plan on xz(-{Y0 + RW_BACK + .1:g} mm) {{ ring = circle(d: 4 mm, center: [xs, zs]) - circle(d: 2.5 mm, center: [xs, zs]) }}
  tube = sweep(start_plan, along: [[xs, {Y0 + RW_BACK + .1:g} mm, zs], [xs, yp, zs], [xs, yp, za], [xl, yp, 1768 mm], [xl, yp, {ZL} mm], [xl, {YC + 44.1:g} mm, {ZL} mm]], bend: {BEND} mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
# ---------- windows: edge profile, door magnets ----------
w('kantenprofil.part', '''
partdown 3
part "Kantenprofil" {
  // Gummiprofil auf der gesägten Blechkante: deckt den Grat ab und dichtet die Scheibe
  use door = part("tuer.part")
  material "Rubber" (density: 1200 kg/m3)
  color "#141517"
  bought
  designation "Kantenschutzprofil für 1 bis 2 mm Blech, schwarz, mit Klemmeinlage"
  let mid = door.sill + door.win_h / 2
  sketch web_plan on xz(17.06 mm) { web = rect(door.win_w - 0.12 mm, door.win_h - 0.12 mm, center: [door.w / 2, mid], corner: 4 mm) - rect(door.win_w - 3.2 mm, door.win_h - 3.2 mm, center: [door.w / 2, mid], corner: 3 mm) }
  web = extrude(web_plan, 4.94 mm)
  sketch front_plan on xz(20.06 mm) { lip = rect(door.win_w + 11 mm, door.win_h + 11 mm, center: [door.w / 2, mid], corner: 9 mm) - rect(door.win_w - 3.2 mm, door.win_h - 3.2 mm, center: [door.w / 2, mid], corner: 3 mm) }
  front_lip = extrude(front_plan, 1.94 mm)
  sketch back_plan on xz(17.06 mm) { lip = rect(door.win_w + 11 mm, door.win_h + 11 mm, center: [door.w / 2, mid], corner: 9 mm) - rect(door.win_w - 3.2 mm, door.win_h - 3.2 mm, center: [door.w / 2, mid], corner: 3 mm) }
  back_lip = extrude(back_plan, 1.88 mm)
  frame inside = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('tuermagnet.part', '''
partdown 3
part "Türmagnet" {
  // Hält die Tür zu, damit sie nicht von selbst aufgeht; sitzt innen im Türblech auf einem gedruckten Sockel
  material "Neodymium magnet" (density: 7500 kg/m3)
  color "#c9ced2"
  bought
  designation "Neodym-Magnet 16 × 5 mm mit Senkbohrung"
  sketch round_plan on xy(0.06 mm) { round = circle(d: 16 mm) }
  magnet = extrude(round_plan, 18.4 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('wangenschraube.part', '''
partdown 3
part "Wangenschraube" {
  // Durch Schrankblech und Seitenwange, innen mit Mutter
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#1a1b1d"
  bought
  designation "Linsenkopfschraube M5 × 25 schwarz, Scheibe, Mutter"
  sketch half on xz { half = polygon([[0, -24.3 mm], [4.6 mm, -24.3 mm], [4.6 mm, -20.1 mm], [2.5 mm, -20.1 mm], [2.5 mm, 0.06 mm], [4.75 mm, 0.06 mm], [4.2 mm, 1.8 mm], [2 mm, 2.7 mm], [0, 2.7 mm]]) }
  bolt = revolve(half, axis: y)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
# ---------- dryer ----------
w('trockner.part', f'''
partdown 3
part "Trockner" {{
  // Gedämmter Kasten: nur hier wird geheizt, der Schrank selbst bleibt kühl
  material "PIR board" (density: 32 kg/m3, modulus: 6 MPa, yield: 0.12 MPa)
  color "#c9ced2"
  made by cut then glue
  param wide = 430 mm in 300..440 mm "Breite"
  param deep = 334 mm in 280..345 mm "Tiefe"
  param high = 290 mm in 280..300 mm "Höhe"
  param wall = 25 mm in 20..40 mm "Dämmung"
  let floor = 35 mm
  sketch box_plan on xy {{ box = rect(wide, deep, center: [wide / 2, deep / 2]) }}
  box = extrude(box_plan, high)
  sketch room_plan on box.front {{ room = rect(wide - 2 * wall, high - floor - wall, center: [wide / 2, (high + floor - wall) / 2]) }}
  room = cut(room_plan, depth: deep - wall)
  // Die unteren Tragrohre laufen einfach durch den Kasten
  tube_holes = hole(box.left, at: [[{-(Y0 - HALF - 44)} mm, {ROWS[0] - 78} mm], [{-(Y0 + HALF - 44)} mm, {ROWS[0] - 78} mm]], d: 22.3 mm)
  // Unten Zuluft, oben Abluft, beide zum Raum
  vents = hole(box.left, at: [[-276 mm, 82 mm], [-276 mm, 222 mm]], d: 32.4 mm, depth: 30 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('trocknerdeckel.part', '''
partdown 3
part "Trocknerdeckel" {
  // Hält mit Magneten und Dichtung; oben nach vorn kippen und herausnehmen
  material "PIR board" (density: 32 kg/m3, modulus: 6 MPa, yield: 0.12 MPa)
  color "#2b2e31"
  made by cut then glue
  param wide = 424 mm in 300..434 mm "Breite"
  param high = 266 mm in 240..280 mm "Höhe"
  sketch lid_plan on xz { lid = rect(wide, high, center: [wide / 2, high / 2]) }
  lid = extrude(lid_plan, 22 mm)
  sketch grip_plan on lid.front { grip = slot(from: [wide / 2 - 55 mm, high - 34 mm], to: [wide / 2 + 55 mm, high - 34 mm], width: 20 mm) }
  grip = cut(grip_plan, depth: 12 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('hitzeschild.part', '''
partdown 3
part "Hitzeschild" {
  // Abgekantetes Blech unter und hinter dem Heizer, 10 mm Luft zur Dämmung
  // why: PIR-Dämmung verträgt nur etwa 90 Grad dauerhaft
  material "Galvanised steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#d5d9dc"
  made by cut then drill then bend
  param wide = 350 mm in 200..370 mm "Breite"
  param deep = 87 mm in 80..95 mm "Tiefe"
  param high = 207 mm in 150..215 mm "Höhe"
  sketch side_plan on yz(-wide / 2) { shield = polygon([[0, 0], [deep, 0], [deep, high], [deep - 1 mm, high], [deep - 1 mm, 1 mm], [0, 1 mm]]) }
  shield = extrude(side_plan, wide)
  // Abstandshülsen
  sketch feet_plan on xy(-9.94 mm) { feet = circle(d: 12 mm, center: [-wide / 2 + 20 mm, 14 mm]) + circle(d: 12 mm, center: [wide / 2 - 20 mm, 14 mm]) + circle(d: 12 mm, center: [-wide / 2 + 20 mm, deep - 14 mm]) + circle(d: 12 mm, center: [wide / 2 - 20 mm, deep - 14 mm]) }
  feet = extrude(feet_plan, 9.94 mm)
  sketch back_plan on xz(-deep - 9.94 mm) { spacers = circle(d: 12 mm, center: [-wide / 2 + 20 mm, 40 mm]) + circle(d: 12 mm, center: [wide / 2 - 20 mm, 40 mm]) + circle(d: 12 mm, center: [-wide / 2 + 20 mm, high - 20 mm]) + circle(d: 12 mm, center: [wide / 2 - 20 mm, high - 20 mm]) }
  spacers = extrude(back_plan, 9.94 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('heizer.part', '''
partdown 3
part "Heizer" {
  // Blechkasten mit zwei Lüftern unten, 24-V-Keramikheizer in der Mitte und Gitter oben: Luft strömt von unten nach oben
  // Zwei voneinander unabhängige Abschalter sitzen in der Heizleitung: ein Bimetallschalter in der Luft und eine Schmelzsicherung am Gehäuse
  // rough: Platzhalter, genaue Bauteile folgen
  material "1018 steel"
  color "#8f979d"
  made by cut then bend then drill
  mass 0.6 kg
  param wide = 126 mm in 120..140 mm "Breite"
  param deep = 64 mm in 62..70 mm "Tiefe"
  param high = 100 mm in 90..120 mm "Höhe"
  let leg = 20 mm
  sketch legs_plan on xy { legs = circle(d: 8 mm, center: [7 mm, 7 mm]) + circle(d: 8 mm, center: [wide - 7 mm, 7 mm]) + circle(d: 8 mm, center: [7 mm, deep - 7 mm]) + circle(d: 8 mm, center: [wide - 7 mm, deep - 7 mm]) }
  legs = extrude(legs_plan, leg + 2 mm)
  sketch case_plan on xy(leg) { case = rect(wide, deep, center: [wide / 2, deep / 2], corner: 2 mm) - rect(wide - 2 mm, deep - 2 mm, center: [wide / 2, deep / 2], corner: 1 mm) }
  case = extrude(case_plan, high)
  // Zwei Lüfter 60 mm, damit nie nur einer allein kühlt
  sketch fan_plan on xy(leg + 1 mm) { fans = rect(wide - 1 mm, deep - 1 mm, center: [wide / 2, deep / 2]) - circle(d: 56 mm, center: [wide / 2 - 30.5 mm, deep / 2]) - circle(d: 56 mm, center: [wide / 2 + 30.5 mm, deep / 2]) }
  fans = extrude(fan_plan, 24 mm)
  sketch hub_plan on xy(leg + 6 mm) { hubs = circle(d: 24 mm, center: [wide / 2 - 30.5 mm, deep / 2]) + circle(d: 24 mm, center: [wide / 2 + 30.5 mm, deep / 2]) + rect(wide - 2 mm, 4 mm, center: [wide / 2, deep / 2]) }
  hubs = extrude(hub_plan, 14 mm)
  // Heizrippen
  sketch fin_plan on xy(leg + 45 mm) { fins = repeat(rect(1.2 mm, deep - 1 mm, center: [0, deep / 2]), at: plot(k, from: 0, to: 18, count: 19, at: [9 mm + 6 mm * k, 0])) }
  fins = extrude(fin_plan, 24 mm)
  sketch core_plan on xy(leg + 48 mm) { cores = rect(wide - 1 mm, 5 mm, center: [wide / 2, deep / 3]) + rect(wide - 1 mm, 5 mm, center: [wide / 2, deep * 2 / 3]) }
  cores = extrude(core_plan, 18 mm)
  // Gitter mit 5 mm Öffnung, damit kein Finger und kein Filament hineinkommt
  sketch grid_plan on xy(leg + high - 4 mm) { bars = repeat(rect(1.5 mm, deep - 1 mm, center: [0, deep / 2]), at: plot(k, from: 0, to: 18, count: 19, at: [4.5 mm + 6.5 mm * k, 0])) }
  bars = extrude(grid_plan, 2 mm)
  // Die zwei Abschalter
  sketch switch_plan on xz { switches = circle(d: 14 mm, center: [wide / 2 - 25 mm, leg + high - 14 mm]) + rect(18 mm, 9 mm, center: [wide / 2 + 25 mm, leg + 57 mm], corner: 2 mm) }
  switches = extrude(switch_plan, 6 mm)
  color switches "#c9463a"
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('abluft.part', '''
partdown 3
part "Lüftungsrohr" {
  // Verbindet den Trockner durch die Schrankwand mit dem Raum
  material "PETG"
  color "#2b2e31"
  made by print(walls: 3, infill: 20)
  sketch ring_plan on xy { ring = circle(d: 32 mm) - circle(d: 28 mm) }
  tube = extrude(ring_plan, 47 mm, down: true)
  sketch flange_plan on xy { flange = circle(d: 46 mm) - circle(d: 28 mm) }
  flange = extrude(flange_plan, 3 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
# ---------- dry air and electronics ----------
w('kassette.part', '''
partdown 3
part "Trockenmittel-Kassette" {
  // Rund 2 kg Silikagel halten den ganzen Schrank trocken; zum Regenerieren herausnehmen
  material "Perforated steel sheet" (density: 5500 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#d5d9dc"
  mass 2.6 kg
  made by bend
  param wide = 78 mm in 50..80 mm "Breite"
  param deep = 205 mm in 150..210 mm "Tiefe"
  param high = 185 mm in 100..190 mm "Höhe"
  sketch box_plan on xy { box = rect(wide, deep, center: [wide / 2, deep / 2], corner: 4 mm) }
  box = extrude(box_plan, high)
  hollow = shell(open: box.top, wall: 1 mm)
  mesh_front = hole(box.front, at: grid(center: [wide / 2, high / 2], count: [5, 12], step: [13 mm, 13 mm]), d: 7 mm)
  sketch fill_plan on xy(1 mm) { fill = rect(wide - 3 mm, deep - 3 mm, center: [wide / 2, deep / 2]) }
  fill = extrude(fill_plan, high - 20 mm)
  color fill.top "#e8a13a"
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('luefter.part', '''
partdown 3
part "Umluftlüfter" {
  // Zieht die Schrankluft durch das Trockenmittel und bläst sie nach oben
  material "ABS"
  color "#1d1f21"
  bought
  designation "Lüfter 80 × 80 × 25 mm, 24 V, leise"
  sketch frame_plan on xy { ring = rect(78 mm, 80 mm, center: [39 mm, 40 mm], corner: 5 mm) - circle(d: 74 mm, center: [39 mm, 40 mm]) }
  ring = extrude(frame_plan, 25 mm)
  sketch hub_plan on xy(4 mm) {
    hub = circle(d: 32 mm, center: [39 mm, 40 mm])
    arms = rect(76 mm, 4 mm, center: [39 mm, 40 mm]) + rect(4 mm, 76 mm, center: [39 mm, 40 mm])
  }
  hub = extrude(hub_plan, 16 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
# ---------- reserve places behind the storage rows ----------
HANG = 27 - R_TUBE                          # spool bore 54 mm hanging on a piece of tube
PEG_Z = [z + rise(100, R_TUBE) + HANG for z in ROWS[:5]]
RB = 1149; RX = [-333.5, -123.5, 92.5, 302.5]    # two columns behind the dryer, two behind the open half
for side, zs, text in (('links', PEG_Z[1:], 'Steht hinter dem Trockner an der Rückwand und trägt vier Reserverollen'), ('rechts', PEG_Z, 'Steht rechts an der Rückwand und trägt fünf Reserverollen')):
    w(f'reservebrett_{side}.part', f'''
partdown 3
part "Reservebrett {side}" {{
  // {text}; oben mit zwei Schrauben durch die Rückwand befestigt
  material "Birch plywood" (density: 680 kg/m3, modulus: 8 GPa, yield: 30 MPa)
  color "#2b2e31"
  made by saw then drill
  sketch board_plan on xz {{ board = rect(120 mm, {RB} mm, center: [0, {RB / 2:g} mm]) }}
  board = extrude(board_plan, 18 mm)
  pegs = hole(board.front, at: [{', '.join(f'[0, {z - 76:.1f} mm]' for z in zs)}], d: 21.5 mm)
  wall_bolts = hole(board.front, at: [[-40 mm, {RB - 20} mm], [40 mm, {RB - 20} mm]], d: 5.5 mm)
  frame peg_seats = axis(pegs, at: board.front)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('reservehalter.part', '''
partdown 3
part "Reservehalter" {
  // Reststücke vom Tragrohr, in das Brett gesteckt; ein Gummiring vorn hält die Rolle
  material "Steel tube S235" (density: 7850 kg/m3, modulus: 210 GPa, yield: 235 MPa)
  color "#c3c8cc"
  made by saw
  sketch ring_plan on xy(-18 mm) { ring = circle(d: 21.3 mm) - circle(d: 16.1 mm) }
  tube = extrude(ring_plan, 104 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('netzteil.part', '''
partdown 3
part "Netzteil" {
  // Geschlossenes, geprüftes Netzteil: im Selbstbau gibt es nur 24 Volt
  material "ABS"
  color "#1d1f21"
  mass 0.9 kg
  bought
  designation "Netzteil 24 V, 10 A, 240 W, geschlossen, geprüft"
  sketch body_plan on xy { body = rect(200 mm, 86 mm, center: [100 mm, 43 mm], corner: 8 mm) }
  body = extrude(body_plan, 46 mm)
  soft = fillet(edges(body.top, body.sides), 4 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('netzteilbuegel.part', '''
partdown 3
part "Netzteilbügel" {
  // Hält das Netzteil auf der Deckplatte, damit es nicht herunterfallen kann
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#2b2e31"
  made by cut then drill then bend
  sketch side_plan on yz(-10 mm) { strap = polygon([[-20 mm, 0.06 mm], [-0.3 mm, 0.06 mm], [-0.3 mm, 46.3 mm], [86.3 mm, 46.3 mm], [86.3 mm, 0.06 mm], [106 mm, 0.06 mm], [106 mm, 1.5 mm], [87.8 mm, 1.5 mm], [87.8 mm, 47.8 mm], [-1.8 mm, 47.8 mm], [-1.8 mm, 1.5 mm], [-20 mm, 1.5 mm]]) }
  strap = extrude(side_plan, 20 mm)
  sketch screw_plan on xy { screws = circle(d: 4.5 mm, center: [0, -11 mm]) + circle(d: 4.5 mm, center: [0, 97 mm]) }
  screws = cut(screw_plan, depth: 4 mm, both: true)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('kabelverschraubung.part', '''
partdown 3
part "Kabelverschraubung M20" {
  // Klemmt das 24-V-Kabel im Schrankdach fest, damit niemand es herausreißt
  material "Polyamide" (density: 1140 kg/m3)
  color "#1d1f21"
  bought
  designation "Kabelverschraubung M20 × 1,5 mit Mutter"
  sketch half on xz { half = polygon([[3.7 mm, -12 mm], [10 mm, -12 mm], [10 mm, -7 mm], [13 mm, -7 mm], [13 mm, -1.1 mm], [10 mm, -1.1 mm], [10 mm, 0.06 mm], [13 mm, 0.06 mm], [13 mm, 10 mm], [9 mm, 15 mm], [3.7 mm, 15 mm]]) }
  gland = revolve(half, axis: y)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('kabeldurchlass.part', '''
partdown 3
part "Kabeldurchlass 60 mm" {
  // Runde Kabeldurchführung aus dem Möbelbau, sitzt in der Eichenplatte
  material "ABS"
  color "#1d1f21"
  bought
  designation "Kabeldurchlass rund, 60 mm, schwarz"
  sketch half on xz { half = polygon([[7 mm, 0.06 mm], [28 mm, 0.06 mm], [28 mm, -14 mm], [29.6 mm, -14 mm], [29.6 mm, 0.06 mm], [35 mm, 0.06 mm], [34 mm, 3 mm], [7 mm, 3 mm]]) }
  ring = revolve(half, axis: y)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('kabel.part', '''
partdown 3
part "24-V-Kabel" {
  // Vom Netzteil von oben durch das Dach zu den Sicherungen; nirgends zwischen Schrank und Wand
  // rough: Verlauf vereinfacht
  material "PVC" (density: 1400 kg/m3)
  color "#17181a"
  bought
  designation "Kabel 2 × 2,5 mm²"
  sketch start_plan on yz(-224.9 mm) { round = circle(d: 7 mm, center: [268 mm, 1991 mm]) }
  cable = sweep(start_plan, along: [[-224.9 mm, 268 mm, 1991 mm], [-190 mm, 268 mm, 1991 mm], [-190 mm, 268 mm, 1922 mm], [-426 mm, 268 mm, 1922 mm], [-426 mm, 232 mm, 1922 mm], [-426 mm, 232 mm, 1872.1 mm]], bend: 14 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('sicherungen.part', '''
partdown 3
part "Sicherungskasten" {
  // Vier Flachsicherungen: Heizer, Wechsler, Licht und Lüfter, Reserve; jeder Zweig ist einzeln abgesichert
  material "ABS"
  color "#1d1f21"
  bought
  designation "Sicherungshalter 4-fach für Flachsicherungen"
  sketch body_plan on xy { body = rect(38 mm, 56 mm, center: [19.06 mm, 28 mm], corner: 3 mm) }
  body = extrude(body_plan, 82 mm)
  sketch fuse_plan on yz(38 mm) { fuses = repeat(rect(19 mm, 6 mm, center: [28 mm, 0]), at: plot(k, from: 0, to: 3, count: 4, at: [0, 17 mm + 16 mm * k])) }
  fuses = extrude(fuse_plan, 5 mm)
  color fuses "#d98a3a"
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('steuerung.part', '''
partdown 3
part "Steuerung" {
  // Gehäuse für Raspberry Pi, Motorboard (BTT SKR Pico) und Lichtsteuerung
  material "PETG"
  color "#2a2d30"
  made by print(walls: 3, infill: 20)
  sketch body_plan on xy { body = rect(130 mm, 60 mm, center: [65 mm, 0], corner: 5 mm) }
  body = extrude(body_plan, 92 mm)
  soft = fillet(edges(body.top, body.sides), 3 mm)
  sketch vents_plan on body.front { vents = repeat(slot(from: [20 mm, 0], to: [110 mm, 0], width: 4 mm), at: plot(k, from: 0, to: 6, count: 7, at: [0, 22 mm + 8 mm * k])) }
  vents = cut(vents_plan, depth: 2.5 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
cells = []
for i in range(LANES):
    cx, cy = 13 + 15 * (i // 2 % 8) , 0
    col, rowi = i % 8, i // 8
    cells.append(f'  sketch cell_plan_{i+1} on glass.end {{ cell_{i+1} = rect(12 mm, 14 mm, center: [{-49 + 14 * col} mm, {42 - 18 * rowi} mm], corner: 2 mm) }}\n  cell_{i+1} = extrude(cell_plan_{i+1}, 0.4 mm)\n  color cell_{i+1}.end "{SPOOL[lane_key(i)][1]}"')
cells = '\n'.join(cells)
w('anzeige.part', f'''
partdown 3
part "Anzeige" {{
  // Kleiner Bildschirm: zeigt, welche Farbe und welches Material auf welcher Spur liegt
  material "PETG"
  color "#2a2d30"
  made by print(walls: 3, infill: 20)
  sketch case_plan on xz {{ case = rect(130 mm, 84 mm, center: [0, 24 mm], corner: 5 mm) }}
  case = extrude(case_plan, 14 mm)
  sketch glass_plan on case.front {{ glass = rect(120 mm, 70 mm, center: [0, 26 mm], corner: 2 mm) }}
  glass = extrude(glass_plan, 0.6 mm)
  color glass.end "#0e1012"
{cells}
  // Fuß zum Verschrauben auf dem Querträger
  sketch foot_plan on xy {{ foot = rect(60 mm, 40 mm, center: [0, 12 mm], corner: 3 mm) }}
  foot = extrude(foot_plan, 5 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('lichtleiste.part', '''
partdown 3
part "Lichtleiste" {
  // LED-Band auf der umgebogenen Schrankkante, von vorn unsichtbar
  material "Acrylic"
  color "#fff1cf"
  bought
  designation "COB-LED-Band 24 V, 4000 K, {length:mm} mm"
  param length = 1790 mm in 300..1850 mm "Länge"
  sketch strip_plan on xy { strip = rect(3 mm, 10 mm, center: [1.5 mm, 5 mm]) }
  strip = extrude(strip_plan, length)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('durchfuehrung.part', '''
partdown 3
part "Durchführung" {
  // Hier verlassen Filamentschlauch und USB-Kabel den Schrank; außen nur gesteckt, damit nichts abreißt
  material "PETG"
  color "#e8622a"
  made by print(walls: 3, infill: 20)
  sketch flange_plan on xy { flange = circle(d: 46 mm) }
  flange = extrude(flange_plan, 4 mm)
  sketch sleeve_plan on xy { sleeve = circle(d: 27.4 mm) }
  sleeve = extrude(sleeve_plan, 14 mm, down: true)
  tube_hole = hole(flange.top, at: [0, 6 mm], d: 4.2 mm)
  cable_hole = hole(flange.top, at: [0, -5 mm], d: 7 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
# ---------- main assembly ----------
M = ['partdown 3', 'assembly "Filamentschrank mit Farbwechsler" {',
 '  // Hülle', '  use cabinet = part("schrank.part")', '  use door_left = part("tuer.part")', '  use door_right = part("tuer.part", mirror: yz)',
 '  use pane_left = part("scheibe.part")', '  use pane_right = part("scheibe.part", mirror: yz)',
 '  use edge_left = part("kantenprofil.part")', '  use edge_right = part("kantenprofil.part", mirror: yz)',
 '  use magnets_left = part("tuermagnet.part", copies: 2)', '  use magnets_right = part("tuermagnet.part", copies: 2, mirror: yz)',
 '  use clamp_left = part("klemmrahmen.part")', '  use clamp_right = part("klemmrahmen.part", mirror: yz)',
 '  use handle_left = part("griff.part")', '  use handle_right = part("griff.part", mirror: yz)', '  use top_board = part("deckplatte.part")', '  use wall_brackets = part("winkel.part", copies: 2)',
 '  use side_lights = part("lichtleiste.part", copies: 2)', '  use top_light = part("lichtleiste.part", length: 840 mm)',
 '  // Rollenwand', '  use boards = part("wange.part", copies: 2)', f'  use tubes = assembly("tragrohr.asm", copies: {2 * len(ROWS) - len(TIE)})', f'  use tie_tubes = part("zugrohr.part", copies: {len(TIE)})', '  use board_bolts_left = part("wangenschraube.part", copies: 4)', '  use board_bolts_right = part("wangenschraube.part", copies: 4)']
for r in range(7): M.append(f'  use row_{r} = assembly("reihe_{r}.asm")')
M += ['  use reserve_left = part("reservebrett_links.part", copies: 2)', '  use reserve_right = part("reservebrett_rechts.part", copies: 2)'] + [f'  use pegs_{c + 1} = part("reservehalter.part", copies: {4 if c < 2 else 5})' for c in range(4)]
RES = [["schwarz", "grau", "schwarz", "grau"], ["indigo", "schwarz", "koenigsblau", "schwarz"], ["schwarz", "weiss", "natur", "silber", "schwarz"], ["grau", "schwarz", "weiss", "schwarz", "holz"]]
for c in range(4):
    for r, k in enumerate(RES[c]): M.append(f'  use reserve_{c+1}{r+1} = part("rolle_{k}.part")')
M += ['  // Wechsler, Schläuche und Steuerung', '  use changer = assembly("wechsler.asm")']
for i, p in enumerate(HOSES): M.append(f'  use hose_{i+1} = part("schlauch.part", xs: {p[0][0]:.1f} mm, zs: {p[0][2]:g} mm, xl: {p[4][0]} mm, yp: {p[1][1]} mm, za: {p[2][2]} mm)')
M += ['  use outlet = part("durchfuehrung.part")', '  use controller = part("steuerung.part")', '  use display = part("anzeige.part")', '  use fuses = part("sicherungen.part")', '  use cable = part("kabel.part")',
 '  use gland = part("kabelverschraubung.part")', '  use grommet = part("kabeldurchlass.part")', '  use supply = part("netzteil.part")', '  use supply_straps = part("netzteilbuegel.part", copies: 2)',
 '  // Trockner unten links, daneben das Trockenmittel', '  use dryer = part("trockner.part")', '  use dryer_lid = part("trocknerdeckel.part")', '  use shield = part("hitzeschild.part")',
 '  use heater = part("heizer.part")', '  use vents = part("abluft.part", copies: 2)']
dk = ["natur", "tuerkis", "schwarz", "bernstein", "weiss"]
for i, k in enumerate(dk): M.append(f'  use drying_{i+1} = part("rolle_{k}.part")')
M += ['  use desiccant = part("kassette.part")', '  use fan = part("luefter.part")', '',
 '  joint door_l = revolute(cabinet.hinge_left, door_left.hinge, same_way: true, limit: 0..120 deg, at: 108 deg)',
 '  joint door_r = revolute(cabinet.hinge_right, door_right.hinge, same_way: true, limit: -120..0 deg, at: -108 deg)',
 '  joint pane_l = fixed(door_left.inside, pane_left.inside, same_way: true)', '  joint pane_r = fixed(door_right.inside, pane_right.inside, same_way: true)',
 '  joint clamp_l = fixed(door_left.inside, clamp_left.inside, same_way: true)', '  joint clamp_r = fixed(door_right.inside, clamp_right.inside, same_way: true)',
 '  joint edge_l = fixed(door_left.inside, edge_left.inside, same_way: true)', '  joint edge_r = fixed(door_right.inside, edge_right.inside, same_way: true)',
 '  joint magnet_l1 = fixed(door_left.magnet_low, magnets_left[0].seat, same_way: true)', '  joint magnet_l2 = fixed(door_left.magnet_high, magnets_left[1].seat, same_way: true)',
 '  joint magnet_r1 = fixed(door_right.magnet_low, magnets_right[0].seat, same_way: true)', '  joint magnet_r2 = fixed(door_right.magnet_high, magnets_right[1].seat, same_way: true)',
 '  joint handle_l = fixed(door_left.grip, handle_left.seat, same_way: true)', '  joint handle_r = fixed(door_right.grip, handle_right.seat, same_way: true)',
 f'  frame top_place = place(origin: [0, 0, {H} mm], z: [0, 0, 1], x: [1, 0, 0])', '  joint top_joint = fixed(top_place, top_board.seat, same_way: true)']
def fr(name, x, y, z, zx='[0, 0, 1]', xx='[1, 0, 0]'): return f'  frame {name} = place(origin: [{x:g} mm, {y:g} mm, {z:g} mm], z: {zx}, x: {xx})'
def fix(n, a, b): return f'  joint {n} = fixed({a}, {b}, same_way: true)'
M += [fr('bracket_a', -300, D + GAP, H + 18), fix('bracket_joint_a', 'bracket_a', 'wall_brackets[0].seat'), fr('bracket_b', 300, D + GAP, H + 18), fix('bracket_joint_b', 'bracket_b', 'wall_brackets[1].seat'),
 fr('light_a', -443, 25, 110), fix('light_joint_a', 'light_a', 'side_lights[0].seat'), fr('light_b', 440, 25, 110), fix('light_joint_b', 'light_b', 'side_lights[1].seat'),
 fr('light_c', -420, 25, 1928, '[1, 0, 0]', '[0, 0, -1]'), fix('light_joint_c', 'light_c', 'top_light.seat'),
 fr('board_a', -BAY / 2 - BOARD, 0, 0), fix('board_joint_a', 'board_a', 'boards[0].seat'), fr('board_b', BAY / 2, 0, 0), fix('board_joint_b', 'board_b', 'boards[1].seat'),
 fix('board_bolts_joint_a', 'cabinet.bolts_left', 'board_bolts_left.seat'), fix('board_bolts_joint_b', 'cabinet.bolts_right', 'board_bolts_right.seat')]
free = [i for i in range(2 * len(ROWS)) if i not in TIE]
def tube_y(i): return Y0 + (-HALF if i % 2 == 0 else HALF)
for n, i in enumerate(free): M += [fr(f'tube_place_{n+1}', -BAY / 2, tube_y(i), ROWS[i // 2]), fix(f'tube_joint_{n+1}', f'tube_place_{n+1}', f'tubes[{n}].world')]
for n, i in enumerate(sorted(TIE)): M += [fr(f'tie_place_{n+1}', -BAY / 2 + .1, tube_y(i), ROWS[i // 2], '[1, 0, 0]', '[0, 1, 0]'), fix(f'tie_joint_{n+1}', f'tie_place_{n+1}', f'tie_tubes[{n}].seat')]
for r, z in enumerate(ROWS): M += [fr(f'row_place_{r}', 0, Y0, z), fix(f'row_joint_{r}', f'row_place_{r}', f'row_{r}.world')]
for c in range(4):
    who = f"{'reserve_left' if c < 2 else 'reserve_right'}[{c % 2}]"
    M += [fr(f'reserve_{"abcd"[c]}', RX[c], 398.94, 76), fix(f'reserve_joint_{"abcd"[c]}', f'reserve_{"abcd"[c]}', who + '.seat'), fix(f'peg_joint_{"abcd"[c]}', who + '.peg_seats', f'pegs_{c+1}.seat')]
    for r in range(len(RES[c])): M += [fr(f'reserve_place_{c+1}{r+1}', RX[c], 337, (PEG_Z[1:] if c < 2 else PEG_Z)[r] - HANG + .06, '[0, 1, 0]', '[1, 0, 0]'), fix(f'reserve_joint_{c+1}{r+1}', f'reserve_place_{c+1}{r+1}', f'reserve_{c+1}{r+1}.axle')]
M += [fr('changer_place', XL0, YC, ZL), fix('changer_joint', 'changer_place', 'changer.world'),
 ] + [x for i in range(LANES) for x in (fix(f'hose_joint_{i+1}', 'world', f'hose_{i+1}.seat'),)]
M += [fix('outlet_joint', 'cabinet.outlet', 'outlet.seat'), fix('vent_joint', 'cabinet.vents', 'vents.seat'),
 fr('controller_place', -441, 168, ZL - 14.94), fix('controller_joint', 'controller_place', 'controller.seat'),
 fr('display_place', -238, 146, ZL - 14.94), fix('display_joint', 'display_place', 'display.seat'),
 fr('dryer_place', -440, 44, 78), fix('dryer_joint', 'dryer_place', 'dryer.seat'),
 fr('lid_place', -437, 44, 98), fix('lid_joint', 'lid_place', 'dryer_lid.seat'),
 fr('shield_place', -225, 256, 123), fix('shield_joint', 'shield_place', 'shield.seat'),
 fr('heater_place', -288, 264, 124.06), fix('heater_joint', 'heater_place', 'heater.seat')]
for i in range(5): M += [fr(f'drying_place_{i+1}', -440 + 25 + 76 * (i + .5), Y0, ROWS[0] + rise(100, R_TUBE), '[1, 0, 0]', '[0, 0, 1]'), fix(f'drying_joint_{i+1}', f'drying_place_{i+1}', f'drying_{i+1}.axle')]
M += [fr('desiccant_place', -6, 52, ROWS[0] + R_TUBE + .06), fix('desiccant_joint', 'desiccant_place', 'desiccant.seat'),
 fr('fan_place', -6, 114, ROWS[0] + R_TUBE + 185.06), fix('fan_joint', 'fan_place', 'fan.seat'),
 fr('supply_place', -425, 225, H + 18.06), fix('supply_joint', 'supply_place', 'supply.seat'),
 fr('strap_a', -385, 225, H + 18), fix('strap_joint_a', 'strap_a', 'supply_straps[0].seat'), fr('strap_b', -250, 225, H + 18), fix('strap_joint_b', 'strap_b', 'supply_straps[1].seat'),
 fr('gland_place', -190, 268, H), fix('gland_joint', 'gland_place', 'gland.seat'), fr('grommet_place', -190, 268, H + 18), fix('grommet_joint', 'grommet_place', 'grommet.seat'),
 fix('cable_joint', 'world', 'cable.seat'), fr('fuse_place', -BAY / 2, 204, 1790), fix('fuse_joint', 'fuse_place', 'fuses.seat'),
 '  pose geschlossen = [door_l: 0 deg, door_r: 0 deg]', '}']
w('main.asm', '\n'.join(M))
