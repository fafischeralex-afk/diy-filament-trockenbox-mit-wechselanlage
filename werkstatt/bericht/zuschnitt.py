#!/usr/bin/env python3
"""Writes the cutting list with the drilling plan: zuschnittliste.md, the drawings in bilder/ and an HTML page for the PDF. All numbers come from modell/masse.py."""
import re, sys, markdown
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; PICS = ROOT / 'bilder'
sys.path.insert(0, str(HERE.parent / 'modell'))
from masse import *
INK, SOFT, HOT, WOOD = '#1d1f21', '#8a8f94', '#a8431a', '#ece9e2'
f = lambda v: f'{v:g}'.replace('.', ',')
class Drawing:
    """one board, seen flat: x to the right, z up, sizes in mm"""
    def __init__(s, w, h, k=.5, left=70, right=70, top=34, bottom=50): s.w, s.h, s.k, s.l, s.t, s.o = w, h, k, left, top, []; s.W, s.H = w * k + left + right, h * k + top + bottom
    def x(s, v): return s.l + v * s.k
    def y(s, v): return s.t + (s.h - v) * s.k
    def rect(s, a, b, w, h, fill=WOOD, dash=''): s.o.append(f'<rect x="{s.x(a):.1f}" y="{s.y(b + h):.1f}" width="{w * s.k:.1f}" height="{h * s.k:.1f}" fill="{fill}" stroke="{INK}" stroke-width="1.4"{dash}/>')
    def text(s, px, py, t, size=11, anchor='middle', color=INK, weight=500, turn=0): s.o.append(f'<text x="{px:.1f}" y="{py:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}"' + (f' transform="rotate({turn} {px:.1f} {py:.1f})"' if turn else '') + f'>{t}</text>')
    def hole(s, a, b, d, label='', dx=0, dy=0, color=INK):
        s.o.append(f'<circle cx="{s.x(a):.1f}" cy="{s.y(b):.1f}" r="{max(d * s.k / 2, 1.8):.1f}" fill="#fff" stroke="{color}" stroke-width="1.3"/><path d="M{s.x(a) - 3:.1f} {s.y(b):.1f}h6M{s.x(a):.1f} {s.y(b) - 3:.1f}v6" stroke="{color}" stroke-width=".6"/>')
        if label: s.text(s.x(a) + dx, s.y(b) + dy + 4, label, 11, 'middle', color, 700)
    def across(s, a, b, at, t=None, px=True):
        """horizontal size from a to b, drawn at the picture height at"""
        x0, x1 = s.x(a), s.x(b); s.o.append(f'<path d="M{x0:.1f} {at}H{x1:.1f}M{x0:.1f} {at - 4}v8M{x1:.1f} {at - 4}v8" stroke="{SOFT}" fill="none"/>'); s.text((x0 + x1) / 2, at - 4, t or f(b - a))
    def up(s, a, b, at, t=None, turn=-90):
        y0, y1 = s.y(a), s.y(b); s.o.append(f'<path d="M{at} {y0:.1f}V{y1:.1f}M{at - 4} {y0:.1f}h8M{at - 4} {y1:.1f}h8" stroke="{SOFT}" fill="none"/>'); s.text(at - 4, (y0 + y1) / 2, t or f(b - a), turn=turn)
    def save(s, name, title):
        (PICS / name).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.W:.0f} {s.H:.0f}" width="{s.W:.0f}" height="{s.H:.0f}" font-family="Inter, \'Liberation Sans\', Arial, sans-serif" role="img" aria-label="{title}"><title>{title}</title><rect width="100%" height="100%" fill="#fff"/>{"".join(s.o)}</svg>\n', encoding='utf8')

# ---------- side board, seen from its outer face with the front edge on the left ----------
S = lambda y: y - Y_SIDE
P = [(S(y), z) for y, z in pipes()]
d = Drawing(SIDE_D, SIDE_H, .62, 62, 62, 40, 46)
d.rect(0, 0, SIDE_D, SIDE_H)
names = 'ABCDEF'; rows = []
for i, (a, b) in enumerate(P): d.hole(a, b, TUBE_HOLE, names[i], 15, -9, HOT); rows.append((names[i], f(TUBE_HOLE), a, b, 'beide Seiten', 'Tragrohr'))
for i, y in enumerate(SCREWS_FLOOR): d.hole(S(y), FLOOR_Z + T / 2, 7, f'S{i + 1}', 0, 15); rows.append((f'S{i + 1}', '7', S(y), FLOOR_Z + T / 2, 'beide Seiten', 'Schraube in den Boden'))
for i, z in enumerate(SCREWS_RAIL): d.hole(T / 2, z, 7, f'S{i + 5}', 18, 0); rows.append((f'S{i + 5}', '7', T / 2, z, 'beide Seiten', 'Schraube in die Querleiste'))
for i, z in enumerate(VENTS_Z): d.hole(S(VENTS_Y), z, 35, f'L{i + 1}', 24, -10, '#2b6ad6'); rows.append((f'L{i + 1}', '35', S(VENTS_Y), z, 'nur links', 'Luft für den Trockner'))
for i, z in enumerate(AIR_Z): d.hole(S(AIR_Y), z, 35, f'H{i + 1}', 24, -10, '#1f8a55'); rows.append((f'H{i + 1}', '35', S(AIR_Y), z, 'nur rechts', 'Schlauch zum Trockengerät'))
d.across(0, SIDE_D, 20); d.up(0, SIDE_H, d.W - 22); d.text(22, d.y(SIDE_H / 2), 'Vorderkante', 11, color=SOFT, turn=-90); d.text(d.x(SIDE_D / 2), d.H - 14, 'Unterkante (Fußboden)', 11, color=SOFT)
d.save('bohrplan_seite.svg', 'Bohrplan der beiden Seiten')
# ---------- door, left one seen from the inside is mirrored, so it is drawn from the front ----------
d = Drawing(DOOR_W, DOOR_H, .55, 74, 80, 58, 60)
d.rect(0, 0, DOOR_W, DOOR_H); d.rect(BORDER, SILL, WIN_W, WIN_H, '#fff')
for z in HINGE_Z: d.hole(CUP_X, z, CUP_D, '', color='#2b6ad6')
for z in (HANDLE_Z - HANDLE_L // 2, HANDLE_Z + HANDLE_L // 2): d.hole(DOOR_W - HANDLE_X, z, 4.5, color=HOT); d.o.append(f'<circle cx="{d.x(DOOR_W - HANDLE_X):.1f}" cy="{d.y(z):.1f}" r="4.5" fill="none" stroke="{HOT}" stroke-width="1.6"/>'); d.text(d.x(DOOR_W - HANDLE_X), d.y(z) + 17, z, 11, color=HOT)
d.across(0, DOOR_W, 22); d.across(0, BORDER, 48); d.across(BORDER, BORDER + WIN_W, 48); d.across(DOOR_W - BORDER, DOOR_W, 48)
r = d.W - 48; d.up(0, SILL, r); d.up(SILL, SILL + WIN_H, r); d.up(SILL + WIN_H, DOOR_H, r); d.up(0, DOOR_H, d.W - 18)
[d.up(a, b, 52) for a, b in zip([0, *HINGE_Z], [*HINGE_Z, DOOR_H])]
d.text(24, d.y(DOOR_H / 2), 'Scharnierseite', 11, color=SOFT, turn=-90); d.across(0, CUP_X, d.H - 40, ' '); d.text(d.x(CUP_X) + 6, d.H - 38, f'{f(CUP_X)} bis Mitte Topf', 11, 'start'); d.across(DOOR_W - HANDLE_X, DOOR_W, d.H - 40, ' '); d.text(d.x(DOOR_W) + 6, d.H - 38, f(HANDLE_X), 11, 'start')
d.text(d.x(BORDER + WIN_W / 2), d.y(SILL + WIN_H / 2) + 4, 'Fenster', 12, color=SOFT)
d.save('bohrplan_tuer.svg', 'Bohrplan der linken Tür von vorn')
# ---------- worktop from above ----------
d = Drawing(TOP_W, TOP_D, .42, 40, 56, 40, 44)
d.rect(0, 0, TOP_W, TOP_D); a, b = TOP_W / 2 + OUTLET[0], OUTLET[1] - Y_TOP
d.hole(a, b, 35, color=HOT); d.across(0, TOP_W, 20); d.up(0, TOP_D, d.W - 14); d.across(a, TOP_W, d.y(b) - 34); d.up(0, b, d.x(a) - 26); d.text(d.x(TOP_W / 2), d.H - 16, 'Vorderkante', 11, color=SOFT)
d.text(d.x(TOP_W / 2) - 20, d.y(TOP_D / 2) + 4, 'hier steht der Drucker', 12, color=SOFT)
d.save('bohrplan_arbeitsplatte.svg', 'Bohrung in der Arbeitsplatte')

area = sum(n * a * b for _, n, a, b, t, _, _ in BOARDS if t == T) / 1e6
edge = sum(n * e[1] for _, n, _, _, _, e, _ in BOARDS if _ is not None and e[1]) / 1000
band = sum(n * e[1] for _, n, _, _, t, e, _ in BOARDS if t == T) / 1000
cut = '\n'.join(f'| {name} | {n} | {a} × {b} | {t} | {e[0]} | {note} |' for name, n, a, b, t, e, note in BOARDS)
drill = '\n'.join(f'| {n} | {dd} | {f(a)} | {f(b)} | {side} | {what} |' for n, dd, a, b, side, what in rows)
hx = [f(DOOR_Z + z) for z in HINGE_Z]
md = f'''# Zuschnittliste und Bohrplan

Alles in Millimetern. Fertig ist der Schrank {TOP_W} breit, {TOP_D} tief und {H} hoch, der Drucker steht obendrauf. Das ist ein Entwurf, gebaut hat ihn noch niemand: Lass bitte jemanden vom Fach draufschauen, bevor du ihn benutzt.

## Vor dem Bestellen

- **Drucker messen:** Bett ganz nach hinten und ganz nach vorn schieben. Von der hintersten bis zur vordersten Stelle, mit Kabeln, müssen es unter {TOP_D} sein.
- **Plattendicke:** Die Maße gelten nur für {T} mm. Bei 18 mm sag mir Bescheid, dann rechne ich um.
- **Standort:** links 100 Luft lassen, dort atmet der Trockner. Rechts etwa 600 für das Trockengerät. Die Rohre schiebst du von der Seite ein, dafür brauchst du einmal gut 1 m Platz.

## Für die Säge im Baumarkt

Beschichtete Spanplatte {T} mm, zum Beispiel schwarz, zusammen {f(round(area, 2))} m². Dazu ein Stück Küchenarbeitsplatte.

| Teil | Stück | Maß | Dicke | Kante aufbügeln | Hinweis |
|---|---|---|---|---|---|
{cut}

Dünne Kante (unter 0,5 mm) musst du nicht abziehen. Du brauchst etwa {round(band + 1.3)} m in 22 mm Breite für die Spanplatten, die Kante der Arbeitsplatte gibt es passend dazu.

## Selbst zusägen

| Teil | Stück | Maß | Material |
|---|---|---|---|
| Querleiste oben | 1 | {BAY} × {RAIL_H} | aus dem Streifen, Kante unten |
| Sockelleiste | 1 | {PLINTH_W} × {PLINTH_H} | aus dem Streifen, 2 kürzer, damit sie sich abnehmen lässt |
| Tragrohr | 6 | {W} lang | Stahlrohr 21,3 × 2,65 (halbes Zoll), als 1-m-Stücke kaufen |
| Scheibe | 2 | {PANE_W} × {PANE_H} | Polycarbonat klar, 4 dick |
| Schlagleiste | 1 | {STRIP_L} lang | Aluminium 40 × 2 |

Die Klemmleisten für die Scheiben kommen aus dem 3D-Drucker, die Dateien liegen in `3d_modell/druckteile`.

## Seiten bohren

![Bohrplan der Seiten](bilder/bohrplan_seite.svg)

Gezeichnet ist die linke Seite von innen, das ist zugleich die rechte von außen. Beide Seiten mit den Innenflächen aufeinanderlegen, Vorder- und Unterkanten bündig, festklemmen und zusammen durchbohren, dann fluchten die Rohre. Ein Restbrett darunter verhindert Ausrisse. L1 und L2 kommen nur in die linke Seite, und erst dann, wenn du den Trockner einbaust: Vorher wären es zwei offene Löcher. H1 und H2 kommen nur in die rechte Seite, wenn das Trockengerät da ist. Miss vorher den Außendurchmesser deiner Rohre: Sie müssen sich durch {TUBE_HOLE} schieben lassen.

| Loch | Durchmesser | von der Vorderkante | von unten | wo | wofür |
|---|---|---|---|---|---|
{drill}

## Türen

![Bohrplan der linken Tür](bilder/bohrplan_tuer.svg)

Gezeichnet ist die linke Tür von vorn, die rechte ist gespiegelt.

- **Fenster:** {WIN_W} × {WIN_H} aussägen. Die Scheibe liegt innen {LAP} auf dem Rand, die Klemmleisten schraubst du daneben fest. Fräsen musst du nichts.
- **Scharniere (blau):** innen {CUP_D} Durchmesser und {f(CUP_DEEP)} tief, nicht durchbohren.
- **Scharnierplatten an den Seiten:** {PLATE_Y} hinter der Vorderkante, Mitte auf {hx[0]}, {hx[1]} und {hx[2]} über dem Fußboden, je zwei Schrauben mit 32 Abstand. Üblich sind 37, hier hält die Dichtung die Tür aber {SEAL} mm ab. Bau das zuerst an zwei Reststücken nach und vergleiche es mit dem Blatt, das den Scharnieren beiliegt.
- **Griff:** zwei Löcher 4,5 mit {HANDLE_L} Abstand, {HANDLE_X} vom freien Rand, {HANDLE_Z - HANDLE_L // 2} und {HANDLE_Z + HANDLE_L // 2} über der Türunterkante.
- **Schlagleiste:** innen an der rechten Tür, {FLOOR_TOP + 3 - DOOR_Z} über der Türunterkante. {STRIP_ON} liegen auf der Tür, der Rest steht zur linken über. Fünf Schrauben 3 × 16.
- **Magnetschnäpper:** je Tür einer auf dem Boden und einer unter der Querleiste, {CATCH_X} neben der Mitte vom Schrank.

## Arbeitsplatte und Boden

![Bohrung in der Arbeitsplatte](bilder/bohrplan_arbeitsplatte.svg)

- **Arbeitsplatte:** ein Loch mit 35 für Schlauch und USB-Kabel, {f(TOP_W / 2 - OUTLET[0])} von rechts und {f(OUTLET[1] - Y_TOP)} von vorn. **Erst bohren, wenn der Wechsler eingebaut wird und der Drucker oben steht.** Sitzt der Anschluss für das Filament links, bohrst du es spiegelverkehrt links.
- **Boden:** ein Loch mit {TUBE_HOLE} für das 24-Volt-Kabel, {f(GLAND[0] + BAY / 2)} von links und {f(GLAND[1] - Y_SIDE)} von vorn.

## Zusammenschrauben

Spanplatte reißt ohne Vorbohren. Die Schrauben sind im 3D-Modell in voller Länge geprüft, sie treffen weder Rohre noch Kabel.

| Verbindung | Schrauben | Vorbohren | Lage |
|---|---|---|---|
| Seiten an Boden und Querleiste | 10 Konfirmat 7 × 50 | 7 durch die Seite und außen ansenken, 5 in die Kante, 35 tief | S1 bis S{len(SCREWS_FLOOR) + 1} |
| Rückwand an die Seiten | {2 * len(BACK_SIDE)} Stück 4 × 50 | 4,5 durch die Rückwand, 3 in die Kante | {f(T / 2)} vom Seitenrand, {', '.join(map(str, BACK_SIDE[:-1]))} und {BACK_SIDE[-1]} über der Unterkante |
| Rückwand an den Boden | {len(BACK_FLOOR)} Stück 4 × 50 | wie oben | {f(T / 2)} über der Unterkante: Mitte, {BACK_FLOOR[3]} und {BACK_FLOOR[4]} nach links und rechts |
| Querleiste an die Arbeitsplatte | {len(SCREWS_RAIL_TOP)} Stück 4 × 70 von unten | 4,5 durch die Leiste | {SCREWS_RAIL_TOP[1]} links und rechts der Mitte |
| Möbelwinkel unter der Arbeitsplatte | 6 Winkel 30 × 30 | 2 | je Seite {TOP_BRACKETS_Y[0] - Y_SIDE} und {TOP_BRACKETS_Y[1] - Y_SIDE} hinter der Vorderkante, hinten {TOP_BRACKETS_X[1]} links und rechts der Mitte |
| Wandwinkel auf der Arbeitsplatte | 2 Winkel 60 × 60 × 60, 3 dick, mit 8 Stück 5 × 30 | 3 | {WALL_X[1]} links und rechts der Mitte, Dübel passend zur Wand |

- **Gleiter** ganz nach vorn setzen, höchstens 10 hinter die Vorderkante, sonst kippt der Schrank leichter.
- **Sockelleiste:** {PLINTH_Y - Y_SIDE} hinter der Vorderkante der Seiten. Sie hält mit zwei Magnetschnäppern unter dem Boden, {PLINTH_CATCH_X} links und rechts der Mitte, dahinter liegt das Netzteil.
- **Große Bohrer:** nur zwei, Forstner {TUBE_HOLE} und Forstner 35.
'''
(ROOT / 'zuschnittliste.md').write_text(md)
html = markdown.markdown(md, extensions=['tables', 'sane_lists'])
css = (HERE / 'seite.css').read_text() + '''
body{font-size:9.3pt} table{font-size:8.2pt;line-height:1.3} h2{margin-top:6.5mm} table:not(.facts) td:nth-child(1){width:auto;font-weight:600} table:not(.facts) td:nth-child(2){width:auto} td{white-space:nowrap} td:last-child{white-space:normal} table:last-of-type td{white-space:normal} table:last-of-type td:nth-child(1){width:23%} table:last-of-type td:nth-child(2){width:19%} table:last-of-type td:nth-child(3){width:23%}
table{font-size:9.4pt} img{width:auto;margin:3mm auto;border-radius:0} img[src*=seite]{height:104mm} img[src*=tuer]{height:100mm} table:last-of-type{table-layout:fixed} table:last-of-type :is(td,th):nth-child(n){white-space:normal!important} table:last-of-type :is(td,th):nth-child(1){width:22%!important} table:last-of-type :is(td,th):nth-child(2){width:21%!important} table:last-of-type :is(td,th):nth-child(3){width:23%!important} img[src*=arbeitsplatte]{height:62mm} h2+table td:nth-child(2){white-space:normal}
'''
html = html.replace('<h2>Seiten bohren</h2>', '<h2 style="break-before:page;margin-top:0">Seiten bohren</h2>').replace('<h2>Türen</h2>', '<h2 style="break-before:page;margin-top:0">Türen</h2>')
(HERE / 'zuschnitt.html').write_text(f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Filamentschrank – Zuschnittliste und Bohrplan</title><base href="file://{ROOT}/"><style>{css}</style></head><body>{html}</body></html>')
print(f'{area:.2f} m2, edging {band:.1f} m')
