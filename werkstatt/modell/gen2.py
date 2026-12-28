# ---------- changer (sizes measured from the TradRack CAD, simplified shapes) ----------
SPAN = (PLACES - 1) * LP                       # rail, belt and beam are long enough for all places from the start
BEAM_X0 = -BAY / 2 - XL0                       # beam starts at the left board, in changer axes
w('traeger.part', f'''
partdown 3
part "Querträger" {{
  // Aluprofil 20 × 20 quer durch den Schrank: trägt Wechsler, Steuerung und Anzeige
  material "6061-T6"
  color "#2f3337"
  bought
  designation "Aluprofil 2020 Nut 6, schwarz, {{length:mm}} mm"
  param length = {BAY} mm in 500..1000 mm "Länge"
  sketch profile on yz {{
    body = rect(20 mm, 20 mm, corner: 1 mm)
    slot_top = rect(6 mm, 6 mm, center: [0, 8 mm]) + rect(6 mm, 6 mm, center: [0, -8 mm])
    slot_side = rect(6 mm, 6 mm, center: [8 mm, 0]) + rect(6 mm, 6 mm, center: [-8 mm, 0])
    core = circle(d: 4.2 mm)
    outline = body - slot_top - slot_side - core
  }}
  beam = extrude(profile, length)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('eckwinkel.part', '''
partdown 3
part "Eckwinkel" {
  // Hält den Querträger an der Seitenwange
  material "6061-T6"
  color "#2f3337"
  bought
  designation "Winkel für Profil 2020, 28 × 28 × 18 mm"
  sketch plan on xy(-9 mm) { angle = polygon([[0, 0], [28 mm, 0], [28 mm, 3 mm], [3 mm, 28 mm], [0, 28 mm]]) - polygon([[3 mm, 3 mm], [20 mm, 3 mm], [3 mm, 20 mm]]) }
  angle = extrude(plan, 18 mm)
  beam_screw = hole(angle.front, at: [22 mm, 0], d: 5.4 mm, depth: 3.2 mm)
  board_screw = hole(angle.left, at: [-18 mm, 0], d: 5.4 mm, depth: 3.2 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('schiene.part', f'''
partdown 3
part "Linearschiene" {{
  // MGN9, darauf läuft der Schlitten
  material "304 stainless"
  color "#c9ced2"
  bought
  designation "MGN9 Schiene {{length:mm}} mm mit Wagen MGN9C"
  param length = {SPAN + 33:g} mm in 200..700 mm "Länge"
  sketch profile on yz {{ rail = polygon([[-4.5 mm, 0], [4.5 mm, 0], [4.5 mm, 3 mm], [3.7 mm, 4 mm], [4.5 mm, 5 mm], [4.5 mm, 6.5 mm], [-4.5 mm, 6.5 mm], [-4.5 mm, 5 mm], [-3.7 mm, 4 mm], [-4.5 mm, 3 mm]]) }}
  rail = extrude(profile, length)
  screws = hole(rail.top, at: row(from: [12 mm, 0], to: [{12 + 20 * int((SPAN + 33 - 20) // 20)} mm, 0], count: {int((SPAN + 33 - 20) // 20) + 1}), d: 3.5 mm, counterbore_d: 6 mm, counterbore_depth: 3.5 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('spur.part', f'''
partdown 3
part "Spurmodul" {{
  // Eine Spur je geladener Farbe; alle gleich, einzeln tauschbar
  // rough: Außenmaße vom Original, Innenleben (Kugelsensor, Lager) nicht gezeichnet
  material "PETG"
  color "#e6e3dc"
  made by print(walls: 4, infill: 40)
  param pitch = {LP} mm "Spurabstand"
  let wide = pitch - 0.2 mm
  // Seitenansicht: vorn am Träger verschraubt, hinten kommt das Filament herein
  sketch side_plan on yz {{ side = polygon([[-11.5 mm, -35 mm], [2 mm, -35 mm], [40 mm, -9 mm], [40 mm, 7 mm], [35 mm, 7 mm], [35 mm, 2 mm], [-11.5 mm, 2 mm]]) }}
  body = extrude(side_plan, wide, both: true)
  // Mulde, in die das Antriebsrad des Schlittens greift
  sketch dip_plan on yz {{ dip = circle(d: 19 mm, center: [0, 10 mm]) }}
  dip = cut(dip_plan, depth: 9 mm, both: true)
  path = hole(body.front, at: [0, 0], d: 2.4 mm)
  bolt = hole(body.front, at: [0, -25 mm], d: 5.4 mm)
  // Steckanschluss für den Filamentschlauch
  sketch fitting_plan on body.back {{ fitting = circle(d: 11 mm) - circle(d: 4.2 mm) }}
  fitting = extrude(fitting_plan, 4 mm)
  color fitting.end "#e8622a"
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('schrittmotor.part', '''
partdown 3
part "Schrittmotor NEMA17" {
  material "Stepper motor" (density: 4000 kg/m3)
  color "#1d1f21"
  bought
  designation "Schrittmotor NEMA17, {length:mm} mm lang"
  param length = 40 mm in 20..60 mm "Länge"
  param shaft = 20 mm in 15..30 mm "Wellenlänge"
  sketch body_plan on xy(-length) { body = rect(42.3 mm, 42.3 mm, corner: 4 mm) }
  body = extrude(body_plan, length)
  color body.top "#b9bec2"
  sketch collar_plan on body.top { collar = circle(d: 22 mm) }
  collar = extrude(collar_plan, 2 mm)
  sketch shaft_plan on collar.top { shaft_ring = circle(d: 5 mm) }
  axle = extrude(shaft_plan, shaft - 2 mm)
  screws = hole(body.top, at: grid(center: [0, 0], count: [2, 2], step: [31 mm, 31 mm]), d: 3 mm, depth: 4 mm)
  frame face = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('schlitten.part', f'''
partdown 3
part "Wechselschlitten" {{
  // Fährt vor die gewählte Spur, senkt das Antriebsrad ein und schiebt das Filament zum Drucker
  // rough: Außenmaße vom Original, Form vereinfacht
  material "PETG"
  color "#e8622a"
  made by print(walls: 4, infill: 40)
  // Grundkörper über dem Schienenwagen
  sketch base_plan on xy(-5 mm) {{ base = rect(46 mm, 24 mm, center: [3 mm, -25 mm], corner: 3 mm) }}
  base = extrude(base_plan, 35.6 mm)
  // Getriebegehäuse über den Spuren
  sketch gear_plan on yz(-6 mm) {{ gearcase = path([-37 mm, 9 mm], line([14 mm, 9 mm]), arc([14 mm, 31 mm], through: [25 mm, 20 mm]), line([-37 mm, 31 mm])) }}
  gearcase = extrude(gear_plan, 21 mm)
  // Rechte Wange mit Servohalter
  sketch wing_plan on yz(16 mm) {{ wing = polygon([[-37 mm, -5 mm], [-14 mm, -5 mm], [-14 mm, 9 mm], [18 mm, 9 mm], [18 mm, 58 mm], [-24 mm, 58 mm], [-37 mm, 44 mm]], corner: 3 mm) }}
  wing = extrude(wing_plan, 10 mm)
  sketch wing_window_plan on wing.right {{ wing_window = rect(22 mm, 13 mm, center: [0, 24 mm], corner: 3 mm) }}
  wing_window = cut(wing_window_plan, depth: 6 mm)
  // Motorplatte
  sketch plate_plan on yz(-13 mm) {{ plate = rect(45 mm, 38 mm, center: [11 mm, 29 mm], corner: 4 mm) }}
  plate = extrude(plate_plan, 8 mm)
  shaft_hole = hole(plate.left, at: [-11.4 mm, 25.4 mm], d: 23 mm, depth: 4 mm)
  shaft_bore = hole(plate.left, at: [-11.4 mm, 25.4 mm], d: 7 mm, depth: 24 mm)
  // Nut für den Zahnriemen, eine Lage ist hier geklemmt
  sketch belt_plan on yz {{ low = rect(12 mm, 3.4 mm, center: [-30 mm, 14.3 mm]) + rect(12 mm, 3.4 mm, center: [-30 mm, 27 mm]) }}
  belt_slots = cut(belt_plan)
  // Ausgang zum Drucker
  path = hole(base.front, at: [0, 0], d: 4.2 mm, depth: 24 mm)
  sketch outlet_plan on base.front {{ outlet = circle(d: 11 mm) - circle(d: 4.2 mm) }}
  outlet = extrude(outlet_plan, 11 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame travel = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 1, 0])
  frame block = place(origin: [0, -21.5 mm, -15 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame motor_face = place(origin: [-13 mm, 11.4 mm, 25.4 mm], z: [1, 0, 0], x: [0, 1, 0])
  frame servo_seat = place(origin: [26 mm, -3 mm, 51 mm], z: [1, 0, 0], x: [0, 1, 0])
}}''')
w('servo.part', '''
partdown 3
part "Servo" {
  // Hebt und senkt das Antriebsrad
  material "Servo" (density: 1500 kg/m3)
  color "#24272a"
  bought
  designation "Standard-Servo klein, Metallgetriebe"
  sketch body_plan on yz { body = rect(23 mm, 12 mm, center: [0, 0], corner: 1 mm) }
  body = extrude(body_plan, 20 mm)
  sketch ear_plan on yz(13 mm) { ears = rect(33 mm, 12 mm) }
  ears = extrude(ear_plan, 2.5 mm)
  frame seat = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 1, 0])
}''')
w('wagen.part', '''
partdown 3
part "Schienenwagen" {
  material "304 stainless"
  color "#c9ced2"
  bought
  designation ""
  sketch profile on yz { block = rect(20 mm, 8 mm, center: [0, 6 mm]) - rect(10.4 mm, 6 mm, center: [0, 4 mm]) }
  block = extrude(profile, 29 mm, both: true)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('motorhalter.part', '''
partdown 3
part "Motorhalter" {
  // Linkes Ende: hält den Fahrmotor und spannt den Riemen
  // rough: Außenmaße vom Original
  material "PETG"
  color "#3b4046"
  made by print(walls: 4, infill: 40)
  sketch plate_plan on xz(38 mm) { plate = rect(48 mm, 47 mm, center: [-33 mm, 18 mm], corner: 5 mm) }
  plate = extrude(plate_plan, 7 mm)
  sketch arm_plan on yz(-57 mm) { arm = polygon([[-45 mm, -5 mm], [-34 mm, -15 mm], [-11.5 mm, -15 mm], [-11.5 mm, -8 mm], [-38 mm, 20 mm], [-45 mm, 20 mm]]) }
  arm = extrude(arm_plan, 33 mm)
  collar_hole = hole(plate.back, at: [30.5 mm, 20.65 mm], d: 23 mm)
  // Platz für das Riemenrad
  sketch pulley_plan on xz(38 mm) { pulley_room = circle(d: 24 mm, center: [-30.5 mm, 20.65 mm]) }
  pulley_room = cut(pulley_plan, depth: 30 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame motor_face = place(origin: [-30.5 mm, -45 mm, 20.65 mm], z: [0, 1, 0], x: [1, 0, 0])
}''')

w('umlenkhalter.part', f'''
partdown 3
part "Umlenkhalter" {{
  // Rechtes Ende: führt den Riemen zurück
  // rough: Außenmaße vom Original
  material "PETG"
  color "#3b4046"
  made by print(walls: 4, infill: 40)
  sketch block_plan on xy(-15 mm) {{ block = rect(20 mm, 34 mm, center: [0, -28.5 mm], corner: 2 mm) }}
  block = extrude(block_plan, 43 mm)
  // Schlitz für Umlenkrad und Riemen
  sketch slot_plan on xz(38.5 mm) {{ slot = rect(30 mm, 24 mm, center: [0, 19 mm]) }}
  slot = cut(slot_plan, depth: 17 mm)
  axle_hole = hole(block.front, at: [0, 20.65 mm], d: 5.2 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('riemenrad.part', '''
partdown 3
part "Riemenrad" {
  material "6061-T6"
  color "#c9ced2"
  bought
  designation "GT2-Riemenrad 20 Zähne, 9 mm, Bohrung 5 mm"
  sketch half on xz { half = polygon([[2.55 mm, 0], [8 mm, 0], [8 mm, 1.5 mm], [5.6 mm, 1.5 mm], [5.6 mm, 12.5 mm], [8 mm, 12.5 mm], [8 mm, 14 mm], [2.55 mm, 14 mm]]) }
  wheel = revolve(half, axis: y)
  frame axle = place(origin: [0, 0, 7 mm], z: [0, 0, 1], x: [1, 0, 0])
}''')
w('riemen.part', f'''
partdown 3
part "Zahnriemen" {{
  material "Rubber" (density: 1200 kg/m3)
  color "#17181a"
  bought
  designation "GT2-Riemen 9 mm breit, offen, etwa 1,1 m"
  param reach = {SPAN + 37 + 30.5:g} mm in 200..900 mm "Achsabstand"
  sketch loop_plan on xz(-4.5 mm) {{ loop = slot(from: [0, 0], to: [reach, 0], width: 14.1 mm) - slot(from: [0, 0], to: [reach, 0], width: 11.3 mm) }}
  loop = extrude(loop_plan, 9 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
def lane_key(i): return (SETS['geladen'] + SETS['mitte'])[i]
def lane_led(i): return SPOOL[lane_key(i)][1] if i < LANES else '#4a4f54'
nums = '\n'.join(f'    n{i+1} = text("{i+1}", height: 6 mm, font: bold, at: [{i * LP} mm, -33.5 mm], align: center)' for i in range(PLACES))
leds = '\n'.join(f'  sketch led_plan_{i+1} on plate.front {{ led_{i+1} = rect(6 mm, 5 mm, center: [{i * LP} mm, -20 mm], corner: 1 mm) }}\n  led_{i+1} = extrude(led_plan_{i+1}, 1.2 mm)\n  color led_{i+1}.end "{lane_led(i)}"' for i in range(PLACES))
w('nummernleiste.part', f'''
partdown 3
part "Spuranzeige" {{
  // Unter jeder Spur leuchtet die Farbe, die gerade geladen ist
  material "PETG"
  color "#2a2d30"
  made by print(walls: 3, infill: 20)
  sketch plate_plan on xz(31.5 mm) {{ plate = rect({SPAN + 18} mm, 20 mm, center: [{SPAN / 2:g} mm, -25 mm], corner: 2 mm) }}
  plate = extrude(plate_plan, 2 mm)
  // Spurnummern
  sketch number_plan on plate.front {{
{nums}
  }}
  numbers = extrude(number_plan, 0.6 mm)
  color numbers.end "#e6e3dc"
  // Ein Lichtpunkt je Spur
{leds}
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')

# changer assembly, axes: lane 1 at the origin
C = ['partdown 3', 'assembly "Farbwechsler" {',
 f'  // {LANES} Spuren, Platz für {PLACES}, ein Antrieb: Der Schlitten fährt zur Spur und schiebt deren Filament zum Drucker',
 '  use beam = part("traeger.part")', '  use rail = part("schiene.part")', '  use block = part("wagen.part")',
 '  use carriage = part("schlitten.part")', '  use drive_motor = part("schrittmotor.part", length: 48 mm)', '  use servo = part("servo.part")',
 '  use left_end = part("motorhalter.part")', '  use right_end = part("umlenkhalter.part")', '  use travel_motor = part("schrittmotor.part", length: 40 mm)',
 '  use pulleys = part("riemenrad.part", copies: 2)', '  use belt = part("riemen.part")', '  use lane_lights = part("nummernleiste.part")', '  use bracket_left = part("eckwinkel.part")', '  use bracket_right = part("eckwinkel.part", mirror: yz)',
 f'  use lanes = part("spur.part", copies: {LANES})',
 f'  frame beam_place = place(origin: [{-BAY / 2 - XL0:g} mm, -21.5 mm, -25 mm], z: [0, 0, 1], x: [1, 0, 0])',
 '  frame rail_place = place(origin: [-16.5 mm, -21.5 mm, -15 mm], z: [0, 0, 1], x: [1, 0, 0])',
 '  frame home = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])',
 '  frame travel_axis = place(origin: [0, 0, 0], z: [1, 0, 0], x: [0, 1, 0])',
 '  joint beam_joint = fixed(beam_place, beam.seat, same_way: true)', '  joint rail_joint = fixed(rail_place, rail.seat, same_way: true)',
 '  joint lights_joint = fixed(home, lane_lights.seat, same_way: true)', '  joint left_joint = fixed(home, left_end.seat, same_way: true)',
 f'  frame right_place = place(origin: [{SPAN + 37} mm, 0, 0], z: [0, 0, 1], x: [1, 0, 0])', '  joint right_joint = fixed(right_place, right_end.seat, same_way: true)',
 '  joint travel_motor_joint = fixed(left_end.motor_face, travel_motor.face, same_way: true)',
 '  frame pulley_left = place(origin: [-30.5 mm, -30 mm, 20.65 mm], z: [0, 1, 0], x: [1, 0, 0])',
 f'  frame pulley_right = place(origin: [{SPAN + 37} mm, -30 mm, 20.65 mm], z: [0, 1, 0], x: [1, 0, 0])',
 '  joint pulley_l = fixed(pulley_left, pulleys[0].axle, same_way: true)', '  joint pulley_r = fixed(pulley_right, pulleys[1].axle, same_way: true)',
 '  frame belt_place = place(origin: [-30.5 mm, -30 mm, 20.65 mm], z: [0, 0, 1], x: [1, 0, 0])', '  joint belt_joint = fixed(belt_place, belt.seat, same_way: true)',
 f'  frame bracket_l = place(origin: [{-BAY / 2 - XL0:g} mm, -11.5 mm, -25 mm], z: [0, 0, 1], x: [1, 0, 0])', '  joint bracket_l_joint = fixed(bracket_l, bracket_left.seat, same_way: true)',
 f'  frame bracket_r = place(origin: [{BAY / 2 - XL0:g} mm, -11.5 mm, -25 mm], z: [0, 0, 1], x: [-1, 0, 0])', '  joint bracket_r_joint = fixed(bracket_r, bracket_right.seat, same_way: true)',
 '  // Fahrweg über alle Spuren', f'  joint selector = prismatic(travel_axis, carriage.travel, same_way: true, limit: 0..{SPAN} mm, at: {LP * 6} mm)',
 '  joint block_joint = fixed(carriage.block, block.seat, same_way: true)', '  joint drive_joint = fixed(carriage.motor_face, drive_motor.face, same_way: true)',
 '  joint servo_joint = fixed(carriage.servo_seat, servo.seat, same_way: true)']
for i in range(LANES):
    C.append(f'  frame lane_{i+1} = place(origin: [{i * LP} mm, 0, 0], z: [0, 0, 1], x: [1, 0, 0])')
    C.append(f'  joint lane_joint_{i+1} = fixed(lane_{i+1}, lanes[{i}].seat, same_way: true)')
C.append('}'); w('wechsler.asm', '\n'.join(C))
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen3.py')).read())
