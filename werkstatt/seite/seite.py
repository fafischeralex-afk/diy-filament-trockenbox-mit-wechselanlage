#!/usr/bin/env python3
"""Writes bauanleitung/index.html: sizes from modell/masse.py, prices from einkauf.py, words of the steps from anleitung.py, print times from 3d_modell/druckteile/zeiten.json."""
import json, re
from pathlib import Path
import einkauf as K, anleitung as A
from anleitung import *
ROOT = Path(__file__).resolve().parents[2]; SEITE = ROOT / 'bauanleitung'
DATEIEN = 'https://github.com/fafischeralex-afk/diy-filament-trockenbox-mit-wechselanlage/tree/claude/sideboard-12-spuren'
euro = lambda v: f'{v:,.2f} €'.replace(',', '#').replace('.', ',').replace('#', '.')
rund = lambda v: f'{round(v / 10) * 10:.0f} €'
FARBEN = ['#e03131', '#f08c2e', '#f4c81f', '#7cc243', '#1f9d6b', '#24b3c4', '#2f6fde', '#7a3fc0', '#e64a93', '#f2f2ee', '#6f777c', '#2b3034'] * 2
s1, s2, s3 = K.summe(K.E1), K.summe(K.E2), K.summe(K.E3)

# ---------- shopping list ----------
def liste(E, k):
    out = []
    for i, (shop, versand, wort, items) in enumerate(E):
        li = []
        for j, (name, url, preis, sicher, note) in enumerate(items):
            n = f'<a href="{url}" target="_blank" rel="noopener">{name}</a>' if url else name
            li.append(f'<li data-preis="{preis:g}"><label class="haken"><input type="checkbox" id="k{k}-{i}-{j}"><span class="nur">{re.sub("<.*?>", "", name)} ist da</span></label><div><b>{n}</b><span>{note}</span></div><output>{"" if sicher else "ca. "}{euro(preis)}</output></li>')
        out.append(f'<div class="laden" data-versand="{versand:g}"><h4>{shop}</h4><p class="klein">{wort}</p><ul class="liste">{"".join(li)}</ul></div>')
    return ''.join(out)

# ---------- plans ----------
def saegeplan():
    B, H, k, kerf = 2650, 1032, .33, 4; o = []; teile = {0: [], 1: []}
    x = 0
    for n, w, h in (('Seite', SIDE_D, SIDE_H), ('Seite', SIDE_D, SIDE_H), ('Tür', DOOR_W, DOOR_H), ('Tür', DOOR_W, DOOR_H), ('Boden', SIDE_D, BAY)): teile[0].append((n, x, w, h)); x += w + kerf
    assert x - kerf <= B; x2 = 0
    for n, w, h in (('Rückwand', BACK_H, W), ('Streifen', STRIP_W, BAY)): assert h <= H; teile[1].append((n, x2, w, h)); x2 += w + kerf
    for p, T0 in ((0, 30), (1, 30 + H * k + 62)):
        o.append(f'<text x="0" y="{T0 - 9:.0f}" class="wort">Platte {p + 1}, 2650 × 1032</text><rect x=".7" y="{T0}" width="{B * k:.1f}" height="{H * k:.1f}" class="rest"/>')
        for n, x, w, h in teile[p]:
            m = (x + w / 2) * k; o.append(f'<rect x="{x * k + .7:.1f}" y="{T0}" width="{w * k:.1f}" height="{h * k:.1f}" class="brett"/>')
            if w > 200: o.append(f'<text x="{m:.1f}" y="{T0 + h * k / 2 - 4:.1f}" class="name">{n}</text><text x="{m:.1f}" y="{T0 + h * k / 2 + 16:.1f}" class="mass">{h} × {w}</text>')
            else: o.append(f'<text x="{m + 5:.1f}" y="{T0 + h * k / 2:.1f}" class="name" transform="rotate(-90 {m + 5:.1f} {T0 + h * k / 2:.1f})">{n} {h} × {w}</text>')
    rest = B - x2; o.append(f'<text x="{(x2 + rest / 2) * k:.1f}" y="{30 + H * k + 62 + H * k / 2:.1f}" class="wort mitte">Rest, etwa {rest / 1000:.1f} m lang</text>'.replace('.', ',', 0).replace(f'{rest / 1000:.1f}', f(round(rest / 1000, 1))))
    hoch = 30 + 2 * H * k + 64
    return f'<svg viewBox="0 0 {B * k + 2:.0f} {hoch:.0f}" class="plan" style="min-width:560px" role="img" aria-label="Sägeplan für zwei Spanplatten">{"".join(o)}</svg>'
def pirplan():
    k, o = .42, []
    for n, x, y, w, h in (('Boden', 0, 0, 430, 334), ('Decke', 430, 0, 430, 334), ('Seite', 860, 0, 242, 334), ('Rückwand', 0, 334, 390, 242), ('Deckel', 390, 334, 424, 256), ('Seite', 814, 334, 334, 242)):
        o.append(f'<rect x="{x * k + 1:.1f}" y="{y * k + 1:.1f}" width="{w * k:.1f}" height="{h * k:.1f}" class="brett"/><text x="{(x + w / 2) * k:.1f}" y="{(y + h / 2) * k:.1f}" class="name">{n}</text><text x="{(x + w / 2) * k:.1f}" y="{(y + h / 2) * k + 18:.1f}" class="mass">{w} × {h}</text>')
    return f'<svg viewBox="0 0 {1200 * k + 2:.0f} {600 * k + 2:.0f}" class="plan" style="min-width:420px;max-width:620px" role="img" aria-label="Schnittplan der Dämmplatte"><rect x="1" y="1" width="{1200 * k:.0f}" height="{600 * k:.0f}" class="rest"/>{"".join(o)}</svg>'
def strom():
    def kasten(x, y, w, h, t, u='', c=''): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" class="teil {c}"/><text x="{x + w / 2}" y="{y + (h / 2 + 5 if not u else h / 2 - 4)}" class="name">{t}</text>' + (f'<text x="{x + w / 2}" y="{y + h / 2 + 15}" class="mass">{u}</text>' if u else '')
    o = ['<rect x="222" y="8" width="650" height="404" rx="12" class="innen"/><text x="238" y="34" class="wort">im Schrank, nur 24 Volt</text><text x="8" y="34" class="wort">außen, unter dem Boden</text>',
     '<path class="dick" d="M95 96V136M95 206V244M95 296V350H285V262"/><path class="dick" d="M345 210H410M470 96H410V330H470M410 182H470M410 250H470"/>',
     '<path class="duenn" d="M610 96H690M610 182H690"/><path class="mittel" d="M610 250H690"/><path class="daten" d="M755 192V228"/>',
     kasten(20, 52, 150, 44, 'Steckdose', '', 'aus'), kasten(20, 136, 150, 70, 'Netzteil', '24 V, 221 W', 'aus'), kasten(20, 244, 150, 52, 'Klemmen', '2 + 2 Adern', 'aus'),
     kasten(240, 158, 105, 104, 'Sicherungen', '6-fach'),
     kasten(470, 74, 140, 44, '3 A'), kasten(470, 160, 140, 44, '5 A'), kasten(470, 228, 140, 44, '7,5 A'), kasten(470, 308, 140, 44, 'Reserve', '', 'leer'),
     kasten(690, 70, 160, 52, 'Dimmer, LED-Band', 'davor der Umluftlüfter'), kasten(690, 164, 160, 36, 'Steuerung, Motoren', '', 'e2'), kasten(690, 228, 160, 44, 'Heizer, 2 Abschalter', '', 'e3'),
     '<text x="226" y="372" class="mass links">2 × 2,5 mm² durch die Tülle</text><text x="640" y="300" class="mass links">Heizung wird von der</text><text x="640" y="318" class="mass links">Steuerung geschaltet</text>']
    return f'<svg viewBox="0 0 880 420" class="plan" style="min-width:700px" role="img" aria-label="Verdrahtung vom Netzteil über die Sicherungen zu Licht, Wechsler und Heizung">{"".join(o)}</svg>'
svg = lambda n: re.sub(r' width="\d+" height="\d+" font', ' class="papier" font', (ROOT / 'bilder' / n).read_text(encoding='utf8'), count=1)

# ---------- tables ----------
schnitt = ''.join(f'<tr><th scope="row">{n}</th><td>{z}</td><td class="fest">{a} × {b}</td><td>{t}</td><td>{e[0]}</td></tr>' for n, z, a, b, t, e, _ in BOARDS)
Y = lambda y: f(y - Y_SIDE)
loecher = ''.join(f'<tr><th scope="row">{n}</th><td>{TUBE_HOLE}</td><td>{Y(y)}</td><td>{z}</td><td>Tragrohr</td></tr>' for n, (y, z) in zip('ABCDEF', pipes()))
loecher += ''.join(f'<tr><th scope="row">S{i + 1}</th><td>7</td><td>{Y(y)}</td><td>{f(FLOOR_Z + T / 2)}</td><td>Schraube in den Boden</td></tr>' for i, y in enumerate(SCREWS_FLOOR))
loecher += f'<tr><th scope="row">S5</th><td>7</td><td>{f(T / 2)}</td><td>{f(SCREWS_RAIL[0])}</td><td>Schraube in die Querleiste</td></tr>'
loecher += ''.join(f'<tr><th scope="row">L{i + 1}</th><td>35</td><td>{Y(VENTS_Y)}</td><td>{z}</td><td>nur links, erst in Etappe 3</td></tr>' for i, z in enumerate(VENTS_Z))
loecher += ''.join(f'<tr><th scope="row">H{i + 1}</th><td>35</td><td>{Y(AIR_Y)}</td><td>{z}</td><td>nur rechts, erst in Schritt 11</td></tr>' for i, z in enumerate(AIR_Z))
Z = json.loads((ROOT / '3d_modell' / 'druckteile' / 'zeiten.json').read_text())
DRUCK = [('probe_klemmleiste', 'Probe Klemmleiste', 'Stufe für Scheibe und Dichtband. Passt sie nicht, sag mir die Maße.', 1), ('bohrlehre_scharnierplatte', 'Bohrlehre Scharnierplatte', 'hakt an der Vorderkante ein, Löcher auf 34 mm mit 32 mm Abstand', 1),
 ('rohrkappe', 'Rohrkappen', 'Druck erst eine und prüf sie am Rohr', 0), ('klemmleiste_quer_a', 'Klemmleiste quer A', 'oben und unten am Fenster', 0), ('klemmleiste_quer_b', 'Klemmleiste quer B', 'das Gegenstück dazu', 0), ('klemmleiste_hoch', 'Klemmleiste hoch', 'drei je Fensterseite', 0),
 ('kabeltuelle_haelfte', 'Kabeltülle, halb', 'zwei Hälften um das 24-Volt-Kabel', 0), ('probe_schlauch', 'Probe Schlauch', 'drei Stufen: 31, 31,8 und 32,6 mm. Der Schlauch soll auf der mittleren stramm sitzen, sonst sag mir die Stufe.', 1), ('schlauchstutzen', 'Schlauchstutzen', 'zwei für den Schrank, zwei für das Trockengerät. Erst nach der Probe drucken.', 0)]
mx = max(v['stunden'] for v in Z.values()); zeit = lambda h: f'{round(h * 60)} min' if h < 1 else f'{f(round(h, 1))} h'
druck = lambda p: ''.join(f'<tr><th scope="row">{n}<span>{w}</span></th><td>{Z[k]["stueck"]}</td><td class="zeit"><i class="balken" style="width:{max(2, Z[k]["stunden"] / mx * 100):.0f}%"></i>{zeit(Z[k]["stunden"])}</td><td>{Z[k]["gramm"]} g</td></tr>' for k, n, w, probe in DRUCK if probe == p)
h_ges, g_ges = sum(v['stunden'] for v in Z.values()), sum(v['gramm'] for v in Z.values())

# ---------- steps ----------
nr = 0; bau = []; regal = []
for e, (titel, wort, steps) in enumerate(A.ETAPPEN):
    li = []
    for t, schrauben, punkte, acht in steps:
        nr += 1; regal.append(f'<a href="#schritt-{nr}" class="rolle" style="--f:{FARBEN[nr - 1]}" data-n="{nr}"><span class="nur">Schritt {nr}: {t}</span><i></i><b aria-hidden="true">{nr}</b></a>')
        li.append(f'''<li class="schritt" id="schritt-{nr}">
<button class="bild" type="button" data-dreh="{nr}" aria-label="Schritt {nr} in 3D drehen"><img src="bilder/schritt_{nr}.webp" width="960" height="720" loading="lazy" alt="Bild zu Schritt {nr}: {t}"></button>
<div class="worte"><h4><span>{nr}</span> {t}</h4>{f'<p class="schrauben">{schrauben}</p>' if schrauben else ''}
<ul>{''.join(f'<li>{p}</li>' for p in punkte)}</ul>{f'<p class="achtung"><b>Achtung.</b> {acht}</p>' if acht else ''}
<div class="fuss"><label class="haken text"><input type="checkbox" id="s{nr}" data-schritt="{nr}"> Schritt {nr} ist fertig</label><button type="button" class="leise" data-dreh="{nr}">In 3D drehen</button></div></div></li>''')
    bau.append(f'<section class="etappe" id="etappe-{e + 1}"><h3>{titel}</h3><p>{wort}</p><ol class="schritte" start="{nr - len(steps) + 1}">{"".join(li)}</ol></section>')
pts = json.loads((ROOT / 'werkstatt/bericht/offen.pts.json').read_text())
DRIN = [('Obere Reihe', 'Spuren 1 bis 12. Jede Rolle liegt auf ihrem Aufwickler und hat ihren eigenen Schlauch.'), ('Wechsler', 'Ein Schlitten fährt zur richtigen Spur, schiebt das Filament vor oder holt es zurück. Einer reicht für alle 24 Spuren.'), ('Anzeige', 'Zeigt, welche Farbe auf welcher Spur liegt. Ein altes Handy tut es auch.'), ('Auslass', 'Ein Schlauch führt durch die Platte zum Drucker, egal zu welchem.'), ('Trockner', 'Gedämmter Kasten für fünf Rollen. Nur er wird warm.'),
 ('Lager unten', 'Fünf Rollen, ohne Trockner zehn.'), ('Mittlere Reihe', 'Spuren 13 bis 24, genauso eingefädelt.'), ('Licht', 'LED-Band an drei Seiten, mit Dimmer.'), ('Wandwinkel', 'Halten den Schrank, damit er mit offenen Türen nicht kippt.'), ('Trockengerät', 'Hält die Luft im ganzen Schrank trocken, über zwei Schläuche in der rechten Seite.')]
drin = ''.join(f'<div><dt><span class="nr">{i + 1}</span>{a}</dt><dd>{b}</dd></div>' for i, (a, b) in enumerate(DRIN))
marken = ''.join(f'<span class="nr" style="left:{pts[str(i + 1)][0] / 15:.1f}%;top:{pts[str(i + 1)][1] / 11:.1f}%">{i + 1}</span>' for i in range(len(DRIN)))
html = (Path(__file__).parent / 'vorlage.html').read_text(encoding='utf8')
werte = dict(H=H / 10, TOPW=TOP_W // 10, TOPD=TOP_D // 10, S1=rund(s1), S2=rund(s2), S3=rund(s3), SG=rund(sum(round(v / 10) * 10 for v in (s1, s2, s3))), L1=liste(K.E1, 1), L2=liste(K.E2, 2), L3=liste(K.E3, 3), PREISE=K.STAND, SAEGE=saegeplan(), PIR=pirplan(), STROM=strom(), SEITE=svg('bohrplan_seite.svg'), TUER=svg('bohrplan_tuer.svg'), PLATTE=svg('bohrplan_arbeitsplatte.svg'),
 SCHNITT=schnitt, LOECHER=loecher, PROBEN=druck(1), DRUCK=druck(0), HGES=f'{h_ges:.0f}', GGES=f'{round(g_ges, -1):.0f}', BAU=''.join(bau), REGAL1=''.join(regal[:12]), REGAL2=''.join(regal[12:]), DRIN=drin, MARKEN=marken, DATEIEN=DATEIEN, STANGE=STRIP_L, PANE=f'{PANE_W} × {PANE_H}', ROHR=W, HZ=f'{hz[0]}, {hz[1]} und {hz[2]}',
 BACKS=f'{", ".join(map(str, BACK_SIDE[:-1]))} und {BACK_SIDE[-1]}', PLATE=PLATE_Y, E1SPAR=rund(s1 - 18 - 5 - 14 - 12 - 14 - 12))
werte['H'] = f(H / 10)
for k, v in werte.items(): html = html.replace('{{' + k + '}}', str(v))
assert '{{' not in html, re.findall(r'\{\{\w+', html)
N = '\u00a0'      # a number stays with its unit
def fest(t): return re.sub(r'(?<=\d) ×(?= ?\d)', N + '×', re.sub(r'(?<=\d) (?=(?:mm²|mm|cm|kg|g|€|V|A|W|°C|%|m|m²|h|min|Volt|Ampere)(?![\wäöü]))', N, re.sub(r'(?<=\d) × (?=\d)', f'{N}×{N}', t)))
html = ''.join(t if t.startswith(('<', '\n<')) or roh else fest(t) for t, roh in ((t, t.startswith('<')) for t in re.split(r'(<pre>.*?</pre>|<[^>]+>)', html, flags=re.S)))
(SEITE / 'index.html').write_text(html, encoding='utf8'); print('index.html', len(html) // 1000, 'kB', rund(s1), rund(s2), rund(s3), f'{h_ges:.1f} h {g_ges} g')
