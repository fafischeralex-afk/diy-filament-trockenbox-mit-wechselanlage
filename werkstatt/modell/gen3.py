# ---------- tubes from the rewinders to the changer, one per lane ----------
BEND = 45                                     # tube bend radius
YP = {'geladen': (345, 365), 'mitte': (385, 405)}      # neighbours run in two layers behind the spools, the middle row in two more behind them, so that no tube touches another
ZB = ZL - BEND - 37                           # end of the slanted part between spool and lane
def hose(i):
    row = 'geladen' if i < N else 'mitte'
    xs, xl, yp, zs = slot_x(row, i % N), XL0 + LP * i, YP[row][i % 2], ROWS[row][1] + RW_OUT
    return [[xs, Y0 + RW_BACK + .1, zs], [xs, yp, zs], [xs, yp, zs + BEND + 37], [xl, yp, ZB], [xl, yp, ZL], [xl, YC + 44.1, ZL]]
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
  param xs = 0 mm in -480..480 mm "Rolle, seitlich"
  param xl = 100 mm in -450..450 mm "Spur, seitlich"
  param yp = 345 mm in 330..420 mm "Tiefe hinter den Rollen"
  param zs = {ROWS['geladen'][1] + RW_OUT:g} mm in 300..900 mm "Rolle, Höhe"
  sketch start_plan on xz(-{Y0 + RW_BACK + .1:g} mm) {{ ring = circle(d: 4 mm, center: [xs, zs]) - circle(d: 2.5 mm, center: [xs, zs]) }}
  tube = sweep(start_plan, along: [[xs, {Y0 + RW_BACK + .1:g} mm, zs], [xs, yp, zs], [xs, yp, zs + {BEND + 37} mm], [xl, yp, {ZB} mm], [xl, yp, {ZL} mm], [xl, {YC + 44.1:g} mm, {ZL} mm]], bend: {BEND} mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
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
  param high = 282 mm in 270..300 mm "Höhe"
  param wall = 20 mm in 20..40 mm "Dämmung"
  let floor = 20 mm
  sketch box_plan on xy {{ box = rect(wide, deep, center: [wide / 2, deep / 2]) }}
  box = extrude(box_plan, high)
  sketch room_plan on box.front {{ room = rect(wide - 2 * wall, high - floor - wall, center: [wide / 2, (high + floor - wall) / 2]) }}
  room = cut(room_plan, depth: deep - wall)
  // Schwelle vorn, an der der Deckel unten dichtet
  sketch lip_plan on xz {{ lip = rect(wide - 2 * wall, 10 mm, center: [wide / 2, floor + 5 mm]) }}
  lip = extrude(lip_plan, 12 mm, down: true)
  // Die unteren Tragrohre laufen einfach durch den Kasten
  tube_holes = hole(box.left, at: [[{-(Y0 - HALF - DRYER[1])} mm, {ROWS['lager'][1] - DRYER[2]} mm], [{-(Y0 + HALF - DRYER[1])} mm, {ROWS['lager'][1] - DRYER[2]} mm]], d: 22.3 mm)
  // Unten Zuluft, oben Abluft, beide zum Raum
  vents = hole(box.left, at: [{', '.join(f'[{DRYER[1] - VENTS_Y} mm, {z - DRYER[2]} mm]' for z in VENTS_Z)}], d: 35 mm, depth: 30 mm)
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
  param high = 256 mm in 240..280 mm "Höhe"
  sketch lid_plan on xz { lid = rect(wide, high, center: [wide / 2, high / 2]) }
  lid = extrude(lid_plan, 20 mm)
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
  sketch ring_plan on xy(0.06 mm) { ring = circle(d: 34.6 mm) - circle(d: 30.6 mm) }
  tube = extrude(ring_plan, 60 mm, down: true)
  sketch flange_plan on xy(0.06 mm) { flange = circle(d: 48 mm) - circle(d: 30.6 mm) }
  flange = extrude(flange_plan, 3 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
# ---------- power ----------
PSU, FUSE_Y = (-400, GLAND[1] + 43), 204          # supply under the floor board: left end, back edge
w('netzteil.part', '''
partdown 3
part "Netzteil" {
  // Geschlossenes, geprüftes Netzteil: im Selbstbau gibt es nur 24 Volt
  material "ABS"
  color "#1d1f21"
  mass 0.9 kg
  bought
  designation "Tischnetzteil 24 V, 9,2 A, 221 W, geschlossen, geprüft, z. B. Mean Well GST220A24"
  sketch body_plan on xy { body = rect(210 mm, 85 mm, center: [105 mm, 42.5 mm], corner: 8 mm) }
  body = extrude(body_plan, 46 mm)
  soft = fillet(edges(body.top, body.sides), 4 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('netzteilbuegel.part', '''
partdown 3
part "Netzteilbügel" {
  // Hält das Netzteil unter dem Boden, außerhalb des trockenen Schranks
  material "Mild steel" (density: 7850 kg/m3, modulus: 200 GPa, yield: 235 MPa)
  color "#2b2e31"
  made by cut then drill then bend
  sketch side_plan on yz(-10 mm) { strap = polygon([[-20 mm, 0.06 mm], [-0.3 mm, 0.06 mm], [-0.3 mm, 46.3 mm], [85.3 mm, 46.3 mm], [85.3 mm, 0.06 mm], [105 mm, 0.06 mm], [105 mm, 1.5 mm], [86.8 mm, 1.5 mm], [86.8 mm, 47.8 mm], [-1.8 mm, 47.8 mm], [-1.8 mm, 1.5 mm], [-20 mm, 1.5 mm]]) }
  strap = extrude(side_plan, 20 mm)
  sketch screw_plan on xy { screws = circle(d: 4.5 mm, center: [0, -11 mm]) + circle(d: 4.5 mm, center: [0, 96 mm]) }
  screws = cut(screw_plan, depth: 4 mm, both: true)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('kabeltuelle.part', '''
partdown 3
part "Kabeltülle" {
  // Führt das 24-V-Kabel dicht durch den Boden; am Hals oben hält ein Kabelbinder das Kabel fest, damit niemand es herausreißt
  // rough: als ein Teil gezeichnet, gedruckt werden zwei Hälften
  material "PETG"
  color "#1d1f21"
  made by print(walls: 4, infill: 40)
  sketch half on xz { half = polygon([[4 mm, 0], [10.8 mm, 0], [10.8 mm, -19.06 mm], [16 mm, -19.06 mm], [16 mm, -23 mm], [8.5 mm, -23 mm], [8.5 mm, -36 mm], [4 mm, -36 mm]]) }
  bush = revolve(half, axis: y)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('kabel.part', f'''
partdown 3
part "24-V-Kabel" {{
  // Vom Netzteil durch den Boden hinten hoch zu den Sicherungen
  // rough: Verlauf vereinfacht
  material "PVC" (density: 1400 kg/m3)
  color "#17181a"
  bought
  designation "Kabel 2 × 2,5 mm²"
  sketch start_plan on yz({PSU[0] - .1:g} mm) {{ round = circle(d: 7 mm, center: [{GLAND[1]} mm, 37 mm]) }}
  cable = sweep(start_plan, along: [[{PSU[0] - .1:g} mm, {GLAND[1]} mm, 37 mm], [{GLAND[0]} mm, {GLAND[1]} mm, 37 mm], [{GLAND[0]} mm, {GLAND[1]} mm, {ZL} mm], [{GLAND[0]} mm, {FUSE_Y + 56.1} mm, {ZL} mm]], bend: 14 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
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
  body = extrude(body_plan, 84 mm)
  soft = fillet(edges(body.top, body.sides), 3 mm)
  sketch vents_plan on body.front { vents = repeat(slot(from: [20 mm, 0], to: [110 mm, 0], width: 4 mm), at: plot(k, from: 0, to: 6, count: 7, at: [0, 22 mm + 8 mm * k])) }
  vents = cut(vents_plan, depth: 2.5 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
cells = []
for i in range(LANES):
    n, dx, dy = (8, 14.5, 22) if FULL else (6, 19, 30); col, rowi = i % n, i // n
    cells.append(f'  sketch cell_plan_{i+1} on glass.end {{ cell_{i+1} = rect({dx - 3} mm, {dy - 6} mm, center: [{dx * (col - (n - 1) / 2):g} mm, {(38 if FULL else 31) - dy * rowi} mm], corner: 2 mm) }}\n  cell_{i+1} = extrude(cell_plan_{i+1}, 0.4 mm)\n  color cell_{i+1}.end "{SPOOL[lane_key(i)][1]}"')
cells = '\n'.join(cells)
w('anzeige.part', f'''
partdown 3
part "Anzeige" {{
  // Kleiner Bildschirm: zeigt, welche Farbe und welches Material auf welcher Spur liegt
  material "PETG"
  color "#2a2d30"
  made by print(walls: 3, infill: 20)
  sketch case_plan on xz {{ case = rect(130 mm, 84 mm, center: [0, 14 mm], corner: 5 mm) }}
  case = extrude(case_plan, 14 mm)
  sketch glass_plan on case.front {{ glass = rect(120 mm, 70 mm, center: [0, 16 mm], corner: 2 mm) }}
  glass = extrude(glass_plan, 0.6 mm)
  color glass.end "#0e1012"
{cells}
  // Fuß zum Verschrauben auf dem Querträger
  sketch foot_plan on xy {{ foot = rect(60 mm, 40 mm, center: [0, 12 mm], corner: 3 mm) }}
  foot = extrude(foot_plan, 5 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('lichtleiste.part', f'''
partdown 3
part "Lichtleiste" {{
  // LED-Band innen dicht hinter der Tür, von vorn kaum zu sehen
  material "Acrylic"
  color "#fff1cf"
  bought
  designation "COB-LED-Band 24 V, 4000 K, {{length:mm}} mm"
  param length = 440 mm in 150..950 mm "Länge"
  sketch strip_plan on xy {{ strip = rect(3 mm, 10 mm, center: [1.5 mm, 5 mm]) }}
  strip = extrude(strip_plan, length)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('durchfuehrung.part', '''
partdown 3
part "Durchführung" {
  // Hier gehen Filamentschlauch und USB-Kabel durch die Arbeitsplatte zum Drucker; außen nur gesteckt, damit nichts abreißt
  material "PETG"
  color "#e8622a"
  made by print(walls: 3, infill: 20)
  sketch flange_plan on xy { flange = circle(d: 46 mm) }
  flange = extrude(flange_plan, 4 mm)
  sketch sleeve_plan on xy { sleeve = circle(d: 34.6 mm) }
  sleeve = extrude(sleeve_plan, 34 mm, down: true)
  tube_hole = hole(flange.top, at: [0, 6 mm], d: 4.2 mm)
  cable_hole = hole(flange.top, at: [0, -5 mm], d: 7 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
# ---------- drying unit beside the cabinet ----------
w('stutzen.part', f'''
partdown 3
part "Schlauchstutzen" {{
  // Vier gleiche: zwei außen am Schrank, zwei am Trockengerät; der Schlauch wird aufgesteckt und mit einem Kabelbinder gehalten
  material "PETG"
  color "#e8622a"
  made by print(walls: 3, infill: 20)
  sketch flange_plan on xy(0.06 mm) {{ flange = circle(d: 60 mm) - circle(d: {PORT_BORE} mm) }}
  flange = extrude(flange_plan, 4 mm)
  sketch neck_plan on xy(4.06 mm) {{ neck = circle(d: {PORT_D} mm) - circle(d: {PORT_BORE} mm) }}
  neck = extrude(neck_plan, {PORT_L} mm)
  screws = hole(flange.top, at: [[25 mm, 0], [0, 25 mm], [-25 mm, 0], [0, -25 mm]], d: 3.5 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('luftschlauch.part', f'''
partdown 3
part "Luftschlauch" {{
  // Kurz und gerade, damit er nicht knickt
  // rough: ohne Spirale gezeichnet
  material "PVC" (density: 1300 kg/m3)
  color "#9aa1a6"
  bought
  designation "Absaugschlauch 32 mm innen, leicht"
  sketch ring_plan on xy(4.2 mm) {{ ring = circle(d: {HOSE_OD} mm) - circle(d: {HOSE_ID} mm) }}
  tube = extrude(ring_plan, {AIR_GAP - 8.4:g} mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('umluft.part', '''
partdown 3
part "Umluftlüfter" {
  // Drückt Schrankluft durch den oberen Schlauch in das Trockengerät, durch den unteren kommt sie zurück
  material "ABS"
  color "#1d1f21"
  bought
  designation "Lüfter 40 × 40 × 10 mm, 24 V, leise"
  sketch frame_plan on xy(0.06 mm) { ring = rect(40 mm, 40 mm, corner: 3 mm) - circle(d: 38 mm) }
  ring = extrude(frame_plan, 10 mm)
  sketch hub_plan on xy(2 mm) { hub = circle(d: 22 mm) + rect(39 mm, 3 mm) + rect(3 mm, 39 mm) }
  hub = extrude(hub_plan, 7 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
uw, ud, uh = UNIT
w('trockengeraet.part', f'''
partdown 3
part "Trockengerät" {{
  // Platzhalter mit den Außenmaßen des SUNLU FilaDC i10; bindet Feuchte in einem fest eingebauten Molekularsieb und bläst den Dampf ins Zimmer
  // rough: Aussehen, Gewicht und Lage der zwei Löcher sind angenommen, die Löcher erst nach einem Foto vom echten Gerät festlegen
  material "ABS"
  color "#d9dcdd"
  mass 9 kg
  bought
  designation "SUNLU FilaDC i10"
  sketch body_plan on xy(8 mm) {{ body = rect({uw} mm, {ud - 12} mm, center: [{uw / 2} mm, {12 + (ud - 12) / 2} mm], corner: 14 mm) }}
  body = extrude(body_plan, {uh - 8} mm)
  sketch feet_plan on xy {{ feet = circle(d: 26 mm, center: [40 mm, 50 mm]) + circle(d: 26 mm, center: [{uw - 40} mm, 50 mm]) + circle(d: 26 mm, center: [40 mm, {ud - 40} mm]) + circle(d: 26 mm, center: [{uw - 40} mm, {ud - 40} mm]) }}
  feet = extrude(feet_plan, 9 mm)
  // Glastür vorn
  sketch door_plan on xz(-13 mm) {{ door = rect({uw - 26} mm, {uh - 96} mm, center: [{uw / 2} mm, {(uh - 96) / 2 + 22} mm], corner: 10 mm) }}
  door = extrude(door_plan, 13 mm)
  sketch panel_plan on xz(-13 mm) {{ panel = rect(120 mm, 34 mm, center: [{uw / 2} mm, {uh - 40} mm], corner: 5 mm) }}
  panel = extrude(panel_plan, 5 mm)
  color door "#23282c"
  color panel "#23282c"
  color feet "#23282c"
  air_holes = hole(body.left, at: [{', '.join(f'[{-(AIR_Y - UNIT_Y)} mm, {z} mm]' for z in AIR_Z)}], d: 35 mm, depth: 6 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
# ---------- main assembly ----------
def fr(name, x, y, z, zx='[0, 0, 1]', xx='[1, 0, 0]'): return f'  frame {name} = place(origin: [{x:g} mm, {y:g} mm, {z:g} mm], z: {zx}, x: {xx})'
def fix(n, a, b): return f'  joint {n} = fixed({a}, {b}, same_way: true)'
uses, joints = [], []
def put(name, file, *seats, kind='part', opts='', port='seat'):
    """one part or several copies, each on its frame; a seat is a frame name or a frame line"""
    n = len(seats); uses.append(f'  use {name} = {kind}("{file}"' + (f', copies: {n}' if n > 1 else '') + (f', {opts}' if opts else '') + ')')
    for i, s in enumerate(seats):
        if not isinstance(s, str): f = f'{name}_at_{i + 1}'; joints.append(fr(f, *s)); s = f
        joints.append(fix(f'{name}_joint_{i + 1}', s, f'{name}[{i}].{port}' if n > 1 else f'{name}.{port}'))
def group(text): uses.append(f'  // {text}')
CATCH_Y, TURNED = DOOR_BACK + PLATE_T + .16, ('[0, 0, -1]', '[-1, 0, 0]')      # front of the magnetic catches; standing instead of hanging
O = (0, 0, 0); FLIP = ('[0, 0, 1]', '[-1, 0, 0]')
group('Korpus aus Zuschnitten')
put('side_left', 'seite_links.part', (-W / 2, 0, 0)); put('side_right', 'seite_rechts.part', (BAY / 2, 0, 0))
put('floor', 'boden.part', O); put('back', 'rueckwand.part', O); put('rail', 'querleiste.part', O); put('plinth', 'sockel.part', O)
put('top_board', 'deckplatte.part', (0, 0, SIDE_H))
put('plinth_catches', 'magnetschnaepper.part', *[(s * PLINTH_CATCH_X, PLINTH_Y + T + PLATE_T + .16, FLOOR_Z) for s in (-1, 1)])
put('body_screws_left', 'konfirmat.part', *[f'side_left.screws[{i}]' for i in range(5)]); put('body_screws_right', 'konfirmat.part', *[f'side_right.screws[{i}]' for i in range(5)])
put('back_screws', 'holzschraube.part', *[f'back.screws[{i}]' for i in range(len(BACK_SCREWS))]); put('rail_screws', 'holzschraube.part', 'rail.up[0]', 'rail.up[1]', opts='length: 70 mm')
put('top_brackets_left', 'moebelwinkel.part', *[(-BAY / 2 + .12, y, SIDE_H - .12) for y in TOP_BRACKETS_Y]); put('top_brackets_right', 'moebelwinkel.part', *[(BAY / 2 - .12, y, SIDE_H - .12, *FLIP) for y in TOP_BRACKETS_Y])
put('top_brackets_back', 'moebelwinkel.part', *[(x, Y_BACK - .12, SIDE_H - .12, '[0, 0, 1]', '[0, -1, 0]') for x in TOP_BRACKETS_X])
put('wall_brackets', 'winkel.part', *[(x, Y_TOP + TOP_D, H + .06) for x in WALL_X])
group('Türen')
for side, sg, mir in (('left', -1, ''), ('right', 1, 'mirror: yz')):
    uses.append(f'  use door_{side} = part("tuer.part"' + (f', {mir})' if mir else ')'))
    joints += [fr(f'hinge_{side}', sg * (W / 2 - 1 - 2), DOOR_BACK - 16, DOOR_Z, '[0, 0, -1]', f'[{-sg}, 0, 0]'),
               f'  joint door_{side[0]} = revolute(hinge_{side}, door_{side}.hinge, same_way: true, limit: {"0..110" if sg < 0 else "-110..0"} deg, at: {-sg * 105} deg)']
    put(f'pane_{side}', 'scheibe.part', f'door_{side}.inside', opts=mir, port='inside'); put(f'clamp_{side}', 'klemmrahmen.part', f'door_{side}.inside', opts=mir, port='inside')
    put(f'handle_{side}', 'griff.part', f'door_{side}.grip', opts=mir)
    put(f'catch_plates_{side}', 'magnetplatte.part', f'door_{side}.plate_low', f'door_{side}.plate_high', opts=mir)
    put(f'catches_{side}', 'magnetschnaepper.part', (sg * CATCH_X, CATCH_Y, CATCH_Z[0], *TURNED), (sg * CATCH_X, CATCH_Y, CATCH_Z[1]))
    put(f'hinge_cups_{side}', 'scharniertopf.part', *[f'door_{side}.cup[{i}]' for i in range(len(HINGE_Z))])
    put(f'hinge_arms_{side}', 'scharnierarm.part', *[(sg * BAY / 2, Y_SIDE, DOOR_Z + z, '[0, 0, 1]', f'[{-sg}, 0, 0]') for z in HINGE_Z], opts=mir)
put('strip', 'schlagleiste.part', 'door_right.inside', opts='mirror: yz', port='inside')
put('seal', 'dichtung.part', O)
group('Licht')
Z_ARM = DOOR_Z + HINGE_Z[1]                   # the side strips are interrupted by the middle hinges
for name, z0, z1 in (('side_lights', 188, Z_ARM - 36), ('side_lights_top', Z_ARM + 36, DOOR_Z + HINGE_Z[2] - 36)):
    put(name, 'lichtleiste.part', (-BAY / 2 + .06, Y_SIDE + 3, z0), (BAY / 2 - 3.06, Y_SIDE + 3, z0), opts=f'length: {z1 - z0} mm')
put('top_light', 'lichtleiste.part', (-420, Y_SIDE + T + 3, SIDE_H - .06, '[1, 0, 0]', '[0, 0, -1]'), opts='length: 840 mm')
group('Tragrohre und Rollen')
put('tubes', 'rohr.part', *[(-W / 2, y, z) for y, z in pipes()])
put('tube_caps_left', 'rohrkappe.part', *[f'side_left.tubes[{i}]' for i in range(6)]); put('tube_caps_right', 'rohrkappe.part', *[f'side_right.tubes[{i}]' for i in range(6)])
for r, (y, z) in ROWS.items(): put(f'row_{r}', f'reihe_{r}.asm', (0, y, z), kind='assembly', port='world')
group('Wechsler, Schläuche und Steuerung')
put('changer', 'wechsler.asm', (XL0, YC, ZL), kind='assembly', port='world')
for i, p in enumerate(HOSES): uses.append(f'  use hose_{i+1} = part("schlauch.part", xs: {p[0][0]:.1f} mm, xl: {p[4][0]} mm, yp: {p[1][1]} mm, zs: {p[0][2]:g} mm)'); joints.append(fix(f'hose_joint_{i+1}', 'world', f'hose_{i+1}.seat'))
put('outlet', 'durchfuehrung.part', 'top_board.outlet')
put('controller', 'steuerung.part', (-BAY / 2 + 4, 168, ZL - 14.94)); put('display', 'anzeige.part', (-250, 146, ZL - 14.94)); put('fuses', 'sicherungen.part', (-BAY / 2, FUSE_Y, ZL - 50))
put('cable', 'kabel.part', 'world'); put('gland', 'kabeltuelle.part', 'floor.power')
DOWN = ('[0, 0, -1]', '[1, 0, 0]')
put('supply', 'netzteil.part', (*PSU, FLOOR_Z - .06, *DOWN)); put('supply_straps', 'netzteilbuegel.part', *[(PSU[0] + a, PSU[1], FLOOR_Z, *DOWN) for a in (60, 170)])
group('Trockner unten links')
dx, dy, dz = DRYER
put('dryer', 'trockner.part', DRYER); put('dryer_lid', 'trocknerdeckel.part', (dx + 3, dy, dz + 20))
put('shield', 'hitzeschild.part', (dx + 215, dy + 212, dz + 30)); put('heater', 'heizer.part', (dx + 152, dy + 220, dz + 31.06)); put('vents', 'abluft.part', 'side_left.vents[0]', 'side_left.vents[1]')
zl = ROWS['lager'][1]
for i, k in enumerate(["natur", "tuerkis", "schwarz", "bernstein", "weiss"]): put(f'drying_{i+1}', f'rolle_{k}.part', (dx + 20 + 78 * (i + .5), Y0, zl + rise(100, R_TUBE), '[1, 0, 0]', '[0, 0, 1]'), port='axle')
group('Trockengerät rechts daneben')
ux = W / 2 + AIR_GAP; TO_R, TO_L = ('[1, 0, 0]', '[0, 1, 0]'), ('[-1, 0, 0]', '[0, 1, 0]')
put('air_unit', 'trockengeraet.part', (ux, UNIT_Y, 0)); put('air_ports', 'stutzen.part', 'side_right.air[0]', 'side_right.air[1]', *[(ux, AIR_Y, z, *TO_L) for z in AIR_Z])
put('air_hoses', 'luftschlauch.part', *[(W / 2, AIR_Y, z, *TO_R) for z in AIR_Z]); put('air_fan', 'umluft.part', (BAY / 2, AIR_Y, AIR_Z[1], *TO_L))
M_ = ['partdown 3', 'assembly "Filamentschrank mit Farbwechsler" {'] + uses + [''] + joints + ['  pose geschlossen = [door_l: 0 deg, door_r: 0 deg]', '}']
w('main.asm', '\n'.join(M_))
