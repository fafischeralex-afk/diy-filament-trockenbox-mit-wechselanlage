#!/usr/bin/env python3
"""Writes the interim report: Markdown with the cost tables put in, and an HTML page for the PDF."""
import re, sys, markdown
from pathlib import Path
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
kosten=(HERE.parent/'rechnungen'/'kosten.md').read_text().strip()
md=f'''# Filamentschrank mit Farbwechsler

**Zwischenstand vom 27. Dezember 2026.** Das ist ein Entwurf, gebaut ist noch nichts. Am Ende stehen vier Fragen an dich.

![Der Schrank abends mit Licht, rechts daneben ein Drucker](bilder/schrank_abends.jpg)

Ein schwarzer Stahlschrank, gut einen Meter hoch, mit klaren Türen, Licht und Eiche. Innen sind 24 Rollen fertig eingefädelt, der Wechsler holt sich die Farbe selbst. Zum Drucker gehen nur ein Schlauch und ein USB-Kabel.

| | |
|---|---|
| Maße | 100 cm hoch, 93 cm breit, 40 cm tief |
| Plätze | 34 Rollen: 24 geladen, 5 im Lager, 5 im Trockner |
| Rollengröße | geladen 110 bis 205 mm Durchmesser und bis 73 mm breit. Zwölf passen in eine Reihe, wenn sie im Schnitt höchstens 69 mm breit sind, sonst elf |
| Gewicht | voll etwa 106 kg |
| Kosten | etwa 820 bis 1300 €, in drei Etappen |
| 3D-Modell | `3d_modell/filamentschrank.step`, öffnet zum Beispiel in Fusion oder FreeCAD |

## So funktioniert es

![Der offene Schrank mit Nummern](bilder/schrank_nummern.jpg)

1. **Geladene Rollen:** zwei Reihen mit je 12 Rollen, jede hat ihre eigene Spur.
2. **Aufwickler (orange):** einer unter jeder Rolle, ohne Motor. Schiebt der Wechsler Filament zurück, dreht es über ein Freilauflager die Walzen, und die Rolle wickelt sich wieder auf.
3. **Farbwechsler:** Ein Schlitten fährt zur gewünschten Farbe und schiebt ihr Filament vor oder zurück. Ein Antrieb reicht für alle 24 Farben.
4. **Ausgang:** ein Schlauch zum Drucker, dazu das USB-Kabel der Steuerung. Für einen anderen Drucker nimmst du einen anderen oder längeren Schlauch.
5. **Trockner:** gedämmter Kasten für 5 Rollen. Nur hier wird geheizt, nicht im ganzen Schrank.
6. **Trockenmittel mit Lüfter:** hält die Luft im Schrank trocken.
7. **Lager** für 5 Rollen, die gerade nicht gebraucht werden.
8. **Netzteil außen:** In den Schrank gehen nur 24 Volt.
9. **Anzeige** mit den geladenen Farben.
10. **Wandwinkel:** Ohne sie kann der Schrank kippen.

Die Technik ist nicht neu erfunden. Es gibt Baupläne, die du privat nachbauen darfst: Wechsler nach [TradRack](https://github.com/Annex-Engineering/TradRack), Aufwickler nach [Filamentalist](https://github.com/Enraged-Rabbit-Community/ERCF_v2/tree/master/Recommended_Options/Filamentalist_Rewinder), Steuerung mit [Happy Hare](https://github.com/moggieuk/Happy-Hare).

## Mehrfarbige Dateien

Du gibst mir hier eine 3MF-Datei mit Farben. Ich lese die Farben aus, slice die Datei und ordne jede Farbe einer geladenen Rolle zu. Du bestätigst die Zuordnung, dann wird gedruckt.

- Diese Kette läuft am Computer schon, mit der echten Wechsler-Software und simulierter Mechanik: 6 Farben, 81 Wechsel, und ein bemaltes Modell mit 356 Wechseln, beide ohne Fehler und mit den richtigen Rollen.
- Fehlt eine Farbe, nimmt der Wechsler die ähnlichste Rolle aus dem gleichen Material und warnt nur. Deshalb bestätigst du die Zuordnung vor jedem Druck.
- STL-Dateien enthalten keine Farben. Dateien, die in Bambu Studio oder OrcaSlicer bemalt wurden, habe ich noch nicht getestet.
- Damit ich Drucke selbst starten kann, muss Claude später auf dem Rechner laufen, der den Drucker erreicht.

## Drucker

- **Vyper:** braucht die Software Klipper. Es gibt eine [offizielle Vorlage](https://github.com/Klipper3d/klipper/blob/master/config/printer-anycubic-vyper-2021.cfg), und der Umbau lässt sich zurücknehmen. Aber: Das Display am Drucker wird danach nicht unterstützt, und die Vorlage ist nur mit der Platine v0.0.6 getestet.
- **Andere Drucker mit Klipper:** Schlauch umstecken und ein eigenes Profil anlegen.
- **Drucker ohne Klipper (zum Beispiel Bambu):** nur lagern, trocknen und eine einzelne Farbe zuführen.
- **Nicht automatisch:** TPU (zu weich), Rollen unter 110 oder über 205 mm Durchmesser und Rollen mit 2 bis 3 kg.

## Kosten

Stand Dezember 2026, teils geschätzt. Du kannst nach jeder Etappe aufhören.

{kosten}

**Zusammen etwa 820 bis 1300 €.** Ab etwa 660 € geht es ohne Eiche, mit Filamentresten und mit Motoren aus einem defekten Drucker. Nicht eingerechnet sind Werkzeug und der Rechner für Klipper (Raspberry Pi oder Mini-PC). Nur 12 statt 24 Spuren sparen etwa 125 € und die halbe Druckzeit. Zum Vergleich: Ein fertiges Gerät für 4 Rollen kostet [259 €](https://eu.anycubic.com/products/ace-pro), sechs davon für 24 Rollen wären rund 1550 €.

## Was geprüft ist

Alles gerechnet oder simuliert, nichts davon an echten Teilen:

- **3D-Modell:** 231 Teile ohne Überschneidung. Türen und Schlitten stoßen in den geprüften Stellungen nirgends an.
- **Rollen herausnehmen:** Bei 200 mm Durchmesser bleiben mindestens 7 mm Luft, bei 205 mm noch 2 mm.
- **Tragrohr,** voll beladen und eine Rolle hart abgesetzt: 1,9-fache Reserve.
- **Wandwinkel,** wenn sich jemand mit 40 kg an die offene Tür hängt: 2,8-fache Reserve, ohne Dübel und Wand gerechnet.
- **Fenster,** wenn sich jemand mit 50 kg dagegen lehnt: biegt sich 1 bis 2 cm und bleibt im Rahmen.
- **Zeit je Farbwechsel:** etwa 80 Sekunden, wenn der Schrank 1 m vom Drucker steht, etwa 100 bei 2 m. 300 Wechsel dauern also zusätzlich 7 bis 8 Stunden.

## Was noch offen ist

- **Größtes Risiko sind saubere Filamentspitzen.** Beim Zurückziehen kann das Filament Fäden ziehen oder dick werden und dann im Schlauch klemmen. Der Vyper hat einen langen Schlauch bis zur Düse, das macht es schwerer. Notfalls hilft ein [Umbau auf Direktantrieb](https://www.printables.com/model/1170997-anycubic-vyper-direct-drive-extruder-mod-re-vyperd).
- **Zuverlässigkeit:** Klappt jeder Wechsel zu 99,5 %, läuft nur etwa jeder fünfte Druck mit 300 Wechseln ohne Halt durch. Bei 99,9 % sind es drei von vier.
- **Druckzeit:** Allein die 24 Aufwickler brauchen grob 120 bis 300 Stunden, je nach Schichthöhe, Tempo und Wandstärke.
- **Abfall:** je Wechsel geschätzt 0,3 bis 1 g Filament.
- **Trockene Luft:** Wie dicht der Schrank wird, zeigt erst eine Woche Messen mit dem Hygrometer, bevor du die Türen aussägst.

## Gefahren

Diese Punkte habe ich gefunden und im Entwurf berücksichtigt. Ob es reicht, zeigt erst der Bau.

- **Kippen:** Offene Türen ziehen den Schrank nach vorn. Zuerst an die Wand schrauben, dann von unten nach oben beladen.
- **Strom:** Das geschlossene Netzteil bleibt außen. Vier Sicherungen sollen die 24-Volt-Kreise schützen.
- **Hitze:** Zwei unabhängige Abschalter und ein Blech sollen den Trockner vor Überhitzung schützen. Vor dem ersten Einsatz den Abschalter mit ausgestecktem Lüfter testen, das erste Trocknen beaufsichtigen, Rauchmelder darüber.
- **Bewegung:** Der Schlitten soll stehen bleiben, sobald eine Tür aufgeht.
- **Bau:** Blechkanten sind scharf, also Handschuhe und Brille. Alten Lack nicht trocken schleifen (Blei) und keinen alten Feuerschutzschrank nehmen (Asbest).

Bevor du den Schrank benutzt, sollte jemand vom Fach den Entwurf ansehen, vor allem Strom, Heizung und Wandbefestigung. Meine Prüfung kann Dinge übersehen.

## So würde ich vorgehen

1. **Test am Vyper, 0 €:** je Material 50-mal eine Spitze formen, 40 cm zurückziehen, neu laden. Jede Spitze muss unter 1,85 mm dick bleiben.
2. **Eine einzelne Spur bauen, etwa 50 €:** Aufwickler und Antrieb, 500 Wechsel am Stück.
3. **Schrank kaufen und messen.** Erst danach zuschneiden und drucken, denn die Maße schwanken. Für Passteile brauche ich Fotos mit Lineal, und das erste Teil ist ein Probestück.
4. **Etappe 1, 2, 3.** Den Schrank kannst du schon nach Etappe 1 zum Lagern nutzen.

## Aussehen

- **A: Stahlschrank in Schwarz mit Fenstern, Licht und Eiche.** Meine Empfehlung, so ist er im Modell.
- **B: Wohnzimmerschrank mit Glastüren (Spanplatte).** Wohnlicher, aber undichter und trägt weniger.
- **C: Fertige Vitrine aus Glas und Stahl.** Am wenigsten Umbau, kostet mehr.

Innen bleibt es bei allen dreien gleich.

## Was du entscheiden musst

1. Gefällt dir Aussehen A?
2. Darf der Vyper auf Klipper umgestellt werden, und welche Platine steckt drin? Ohne Klipper kann er die Farben nicht automatisch wechseln.
3. Wie nah kann der Schrank am Drucker stehen, und darf er an die Wand geschraubt werden? Ideal ist 1 m, mehr als 2 m sollten es nicht sein.
4. Gleich alle 24 Spuren oder erst 12? Mein Vorschlag: eine Testspur, dann 12, dann der Rest.

Danach kommen die komplette Bauanleitung, die Zuschnittliste und die Einkaufsliste mit Links.
'''
(ROOT/'zwischenstand.md').write_text(md)
html=markdown.markdown(md,extensions=['tables','sane_lists'])
html=html.replace('<table>\n<thead>\n<tr>\n<th></th>\n<th></th>\n</tr>\n</thead>','<table class="facts">',1)
html=re.sub(r'<a href="http','<a target="_blank" href="http',html)
html=re.sub(r'(>[^<]*)',lambda m:re.sub(r'(\d) (mm|cm|m|kg|€|g|%|V|W|Stunden|Sekunden|Rollen|Wechsel|Spuren)\b|(\d) (€|%)',lambda q:(q[1] or q[3])+'\u00a0'+(q[2] or q[4]),m[1]),html)
css='''
@page{size:A4;margin:16mm 17mm 17mm}
*{box-sizing:border-box}
body{font:10.4pt/1.5 Inter,"Liberation Sans",sans-serif;color:#1d1f21;margin:0;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{font:650 25pt/1.12 "Inter Display",Inter,sans-serif;letter-spacing:-.02em;margin:0 0 3mm}
h2{font:650 14.5pt/1.2 "Inter Display",Inter,sans-serif;letter-spacing:-.01em;margin:8.5mm 0 2.4mm;break-after:avoid}
p{margin:0 0 2.6mm}
img{display:block;width:100%;border-radius:2.5mm;margin:3.5mm 0 4mm;break-inside:avoid}
a{color:#a8431a;text-decoration:underline;text-decoration-thickness:.4pt;text-underline-offset:1.5pt}
ul,ol{margin:0 0 3mm;padding-left:5.5mm} li{margin:0 0 1.15mm;break-inside:avoid}
ol{padding-left:7.5mm}
li::marker{color:#a8431a;font-weight:600}
table{width:100%;border-collapse:collapse;margin:0 0 5mm;font-size:8.7pt;line-height:1.4}
th{text-align:left;font-weight:650;border-bottom:1pt solid #1d1f21;padding:1.4mm 2mm 1.4mm 0;vertical-align:bottom}
td{border-bottom:.4pt solid #d5d2cb;padding:1.3mm 2mm 1.3mm 0;vertical-align:top;overflow-wrap:anywhere}
tr{break-inside:avoid} thead{display:table-header-group}
table:not(.facts) td:nth-child(1){width:43%} table:not(.facts) td:nth-child(2){width:15%;white-space:nowrap;font-variant-numeric:tabular-nums}
table.facts{font-size:10.2pt} table.facts td:first-child{width:36%;color:#5b5f63}
strong{font-weight:650}
'''
(HERE/'bericht.html').write_text(f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Filamentschrank mit Farbwechsler – Zwischenstand</title><base href="file://{ROOT}/"><style>{css}</style></head><body>{html}</body></html>')
print(len(md.split()),'words')
