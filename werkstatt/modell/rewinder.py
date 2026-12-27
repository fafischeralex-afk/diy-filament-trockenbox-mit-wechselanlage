# ---------- rewinder, one per loaded spool (principle: Filamentalist by Enraged Rabbit, GPL v3; own shape for two pipes) ----------
RW_D, RW_I = (84, 26), (-66, 26)             # drive and idler axle: y, z from the middle of the pipe pair
RW_RD, RW_FD, RW_RI, RW_FI = 32.5, 36.6, 19.5, 22.5   # run and rim radius of the drive drums and the front rollers
RW_OUT = 41.1                                 # filament height above the pipes where it leaves to the back
RW_BACK = 136                                 # end of the tube fitting behind the middle of the pipe pair
def cradle(r):
    """middle of a spool with radius r on the rewinder: y, z from the middle of the pipe pair"""
    a, b = r + RW_RI, r + RW_RD; L = RW_D[0] - RW_I[0]; s = (a * a - b * b + L * L) / (2 * L)
    return RW_I[0] + s, RW_I[1] + math.sqrt(a * a - s * s) + .06
w('aufwickler_gestell.part', f'''
partdown 3
part "Aufwickler Gestell" {{
  // Klemmt auf den zwei Tragrohren und lässt sich seitlich auf jede Rollenbreite schieben
  // Prinzip Filamentalist (Enraged Rabbit, GPL v3), hier als eigene Form für unsere Rohre
  // rough: als ein Teil gezeichnet, gedruckt werden zwei Hälften und der Andruckarm
  material "ASA"
  color "#2f3337"
  made by print(walls: 4, infill: 40)
  // Zwei Wangen mit den Lagersitzen, unten offen für die Rohre
  sketch cheek_left on yz(-12.5 mm) {{ cheek = polygon([[-84 mm, 9 mm], [-58 mm, 9 mm], [-55 mm, -4 mm], [-29 mm, -4 mm], [-26 mm, 9 mm], [26 mm, 9 mm], [29 mm, -4 mm], [55 mm, -4 mm], [58 mm, 9 mm], [100 mm, 9 mm], [128 mm, 30 mm], [128 mm, 52 mm], [114 mm, 64 mm], [96 mm, 64 mm], [92 mm, 50 mm], [70 mm, 46 mm], [48 mm, 27 mm], [-44 mm, 27 mm], [-56 mm, 40 mm], [-76 mm, 40 mm], [-84 mm, 34 mm]]) - circle(d: 21.6 mm, center: [-{HALF} mm, 0]) - circle(d: 21.6 mm, center: [{HALF} mm, 0]) - circle(d: 22.3 mm, center: [{RW_I[0]} mm, {RW_I[1]} mm]) - circle(d: 22.3 mm, center: [{RW_D[0]} mm, {RW_D[1]} mm]) }}
  left = extrude(cheek_left, 6.5 mm)
  sketch cheek_right on yz(6 mm) {{ cheek = polygon([[-84 mm, 9 mm], [-58 mm, 9 mm], [-55 mm, -4 mm], [-29 mm, -4 mm], [-26 mm, 9 mm], [26 mm, 9 mm], [29 mm, -4 mm], [55 mm, -4 mm], [58 mm, 9 mm], [100 mm, 9 mm], [128 mm, 30 mm], [128 mm, 52 mm], [114 mm, 64 mm], [96 mm, 64 mm], [92 mm, 50 mm], [70 mm, 46 mm], [48 mm, 27 mm], [-44 mm, 27 mm], [-56 mm, 40 mm], [-76 mm, 40 mm], [-84 mm, 34 mm]]) - circle(d: 21.6 mm, center: [-{HALF} mm, 0]) - circle(d: 21.6 mm, center: [{HALF} mm, 0]) - circle(d: 22.3 mm, center: [{RW_I[0]} mm, {RW_I[1]} mm]) - circle(d: 22.3 mm, center: [{RW_D[0]} mm, {RW_D[1]} mm]) }}
  right = extrude(cheek_right, 6.5 mm)
  // Rinne: Filamentspitze von vorn hineinschieben, sie läuft nach hinten zum Umlenkrad
  sketch channel_plan on yz(-6.2 mm) {{ channel = polygon([[-84 mm, 11.5 mm], [47 mm, 11.5 mm], [61 mm, 17 mm], [67.5 mm, 28 mm], [67.5 mm, 35 mm], [65.5 mm, 35 mm], [58.5 mm, 21 mm], [44 mm, 14.5 mm], [-84 mm, 14.5 mm]]) }}
  channel = extrude(channel_plan, 12.4 mm)
  // Hinten der Auslass mit Steckanschluss für den Schlauch zum Wechsler
  sketch block_plan on yz(-6.2 mm) {{ outlet_block = rect(24 mm, 20 mm, center: [116 mm, 40 mm]) }}
  block = extrude(block_plan, 12.4 mm)
  sketch fitting_plan on xz(-128 mm) {{ fitting = circle(d: 10 mm, center: [0, {RW_OUT} mm]) }}
  fitting = extrude(fitting_plan, 8 mm, down: true)
  color fitting "#e8622a"
  path = hole(fitting.end, at: [0, {RW_OUT} mm], d: 2.6 mm, depth: 34 mm)
  // Andruckarm mit kleinem Kugellager, eine Feder drückt ihn auf das Filament
  sketch arm_plan on yz(-5 mm) {{ arm = polygon([[115 mm, 55 mm], [114 mm, 62 mm], [84 mm, 56 mm], [77 mm, 52 mm], [80 mm, 47 mm]]) + circle(d: 10 mm, center: [84 mm, 47.2 mm]) }}
  arm = extrude(arm_plan, 10 mm)
  sketch pivot_plan on yz(-12.5 mm) {{ pivot = circle(d: 5 mm, center: [110 mm, 58 mm]) }}
  pivot = extrude(pivot_plan, 25 mm)
  frame seat = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame drive = place(origin: [0, {RW_D[0]} mm, {RW_D[1]} mm], z: [1, 0, 0], x: [0, 1, 0])
  frame idler = place(origin: [0, {RW_I[0]} mm, {RW_I[1]} mm], z: [1, 0, 0], x: [0, 1, 0])
}}''')
def axle_set(run, rim, mid):
    """half section: distance from the axis, position along the axle; mirrored around the middle"""
    half = [[f'{rim} mm', 'far'], [f'{rim} mm', 'near'], [f'{run} mm', 'near'], [f'{run} mm', '13.5 mm'], ['6 mm', '13.5 mm'], ['6 mm', '12.4 mm'], ['11 mm', '12.4 mm'], ['11 mm', '6.1 mm']] + mid
    up = [[a, b] for a, b in half]; lo = [[a, '-' + b if b != '0' else '0'] for a, b in half]
    pts = [['0', '-far']] + lo + up[::-1] + [['0', 'far']]
    out = []
    for p in pts:
        if not out or out[-1] != p: out.append(p)
    return ', '.join(f'[{a}, {b}]' for a, b in out)
w('aufwickler_antrieb.part', f'''
partdown 3
part "Aufwickler Antrieb" {{
  // Hintere Welle: Schiebt der Wechsler Filament zurück, dreht es das Rad in der Mitte und damit die Trommeln und die Rolle
  // Beim Abziehen läuft das Rad auf seinem Freilauf, und die Rolle dreht sich frei
  // rough: Welle, Rad, Freilauf, zwei Kugellager und zwei Trommeln mit Gummiband als ein Teil gezeichnet
  material "ASA"
  color "#24272a"
  made by print(walls: 4, infill: 40)
  param w = 68 mm in 40..73 mm "Rollenbreite"
  let near = w / 2 + 0.6 mm
  let far = w / 2 + 1.8 mm
  sketch half on xz {{ half = polygon([{axle_set(RW_RD, RW_FD, [['6 mm', '6.1 mm'], ['6 mm', '5.7 mm'], ['15 mm', '5.7 mm'], ['15 mm', '3 mm'], ['14.2 mm', '0']])}]) }}
  shaft = revolve(half, axis: y)
  frame axle = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('aufwickler_laufwelle.part', f'''
partdown 3
part "Aufwickler Laufwelle" {{
  // Vordere Welle mit zwei Laufrollen; der dünne Bund führt den Rand der Filamentrolle
  // rough: Welle, zwei Kugellager und zwei Rollen als ein Teil gezeichnet
  material "ASA"
  color "#e8622a"
  made by print(walls: 4, infill: 40)
  param w = 68 mm in 40..73 mm "Rollenbreite"
  let near = w / 2 + 0.6 mm
  let far = w / 2 + 1.8 mm
  sketch half on xz {{ half = polygon([{axle_set(RW_RI, RW_FI, [['4 mm', '6.1 mm']])}]) }}
  shaft = revolve(half, axis: y)
  frame axle = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}}''')
w('aufwickler.asm', '''
partdown 3
assembly "Aufwickler" {
  // Einer je geladener Rolle, ohne Motor und ohne Kabel: Das zurückgeschobene Filament wickelt sich selbst auf
  param w = 68 mm in 40..73 mm "Rollenbreite"
  use body = part("aufwickler_gestell.part")
  use drive = part("aufwickler_antrieb.part", w: w)
  use idler = part("aufwickler_laufwelle.part", w: w)
  frame place_body = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  joint body_joint = fixed(place_body, body.seat, same_way: true)
  joint drive_joint = fixed(body.drive, drive.axle, same_way: true)
  joint idler_joint = fixed(body.idler, idler.axle, same_way: true)
}''')
