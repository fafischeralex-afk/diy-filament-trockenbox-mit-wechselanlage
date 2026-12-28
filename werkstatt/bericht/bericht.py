#!/usr/bin/env python3
"""Writes the interim report: Markdown with the cost tables put in, and an HTML page for the PDF."""
import json, re, sys, markdown
from pathlib import Path
HERE=Path(__file__).resolve().parent; ROOT=HERE.parents[1]
K=json.loads((HERE.parent/'modell'/'tabs'/'kosten.json').read_text())
kosten=(HERE.parent/'rechnungen'/'kosten.md').read_text().strip()
md=f'''# Filamentschrank mit Farbwechsler

**Zwischenstand vom 28. Dezember 2026.** Schrank aus Baumarkt-Zuschnitten, Drucker obendrauf, 24 Spuren. Gebaut ist noch nichts. Alle Sägemaße und Bohrungen stehen in der **Zuschnittliste** (`zuschnittliste.pdf`), die Schritt-für-Schritt-Anleitung im Ordner `bauanleitung`.

![Der Schrank abends mit Licht, der Drucker steht darauf](bilder/schrank_abends.jpg)

24 Rollen sind fertig eingefädelt, der Wechsler holt sich die Farbe selbst. Zum Drucker gehen nur ein kurzer Schlauch und ein USB-Kabel, beide durch ein Loch in der Arbeitsplatte.

| | |
|---|---|
| Maße | 100 cm breit, 60 cm tief, 105 cm hoch, der Drucker kommt obendrauf |
| Plätze | 34 Rollen: 24 geladen, 5 im Trockner, 5 im Lager |
| Rollengröße | geladen 110 bis 205 mm Durchmesser und bis 73 mm breit |
| Gewicht | voll etwa 125 kg, dazu der Drucker |
| Kosten | etwa {K['sum']} in drei Etappen, dazu das Trocknen der Schrankluft (noch offen) |
| 3D-Modell | `3d_modell/filamentschrank.step`, öffnet zum Beispiel in Fusion oder FreeCAD |

## So funktioniert es

![Der offene Schrank mit Nummern](bilder/schrank_nummern.jpg)

1. **Obere Reihe:** Spuren 1 bis 12, jede Rolle hat ihre eigene. Unter jeder sitzt ein Aufwickler (orange) ohne Motor. Schiebt der Wechsler Filament zurück, dreht es über ein Freilauflager die Walzen, und die Rolle wickelt sich wieder auf.
2. **Farbwechsler:** Ein Schlitten fährt zur gewünschten Farbe und schiebt ihr Filament vor oder zurück. Ein Antrieb reicht für alle Farben.
3. **Anzeige** mit den geladenen Farben.
4. **Ausgang nach oben:** ein Schlauch zum Drucker, dazu das USB-Kabel der Steuerung.
5. **Trockner:** gedämmter Kasten für 5 Rollen. Nur hier wird geheizt, nicht im ganzen Schrank.
6. **Lager unten:** 5 Rollen, ohne Trockner 10.
7. **Mittlere Reihe:** Spuren 13 bis 24, genauso eingefädelt.
8. **Licht** an beiden Seiten und oben.
9. **Wandwinkel** gegen Kippen.

Das Netzteil sitzt außen unter dem Boden, in den Schrank gehen nur 24 Volt.

Die Technik ist nicht neu erfunden. Es gibt Baupläne, die du privat nachbauen darfst: Wechsler nach [TradRack](https://github.com/Annex-Engineering/TradRack), Aufwickler nach [Filamentalist](https://github.com/Enraged-Rabbit-Community/ERCF_v2/tree/master/Recommended_Options/Filamentalist_Rewinder), Steuerung mit [Happy Hare](https://github.com/moggieuk/Happy-Hare).

## Trockene Luft

Silikagel ist gestrichen, es soll nichts in den Schrank, was Wasser sammelt oder auslaufen kann. Der Ersatz steht noch nicht fest. Diese Wege habe ich verglichen:

- **Trockner kurz vor dem Drucker:** reicht nicht. Das Wasser steckt im Filament und braucht gerechnet etwa 1,5 bis 15 Stunden nach draußen. Bei normalem Tempo müssten grob 10 bis 100 m Filament im Trockner liegen, ein Meter holt nur 10 bis 30 % heraus.
- **Membran, die Feuchte elektrisch nach außen bringt:** ohne Wasser und ohne Kugeln, aber schwach. Das passende Modell [Rosahl M-3J1R](https://www.chip45.com/prod/rosahl-m-3j1r-mikro-entfeuchtungsmembran?lang=de) kostet 164,95 € und schafft laut Anbieter 500 Liter bis 50 % Luftfeuchte oder 250 Liter bis 35 %. Der Schrank hat rund 480 Liter.
- **Gerät, das sich selbst trocknet:** Der [SUNLU FilaDC i10](https://de.store.sunlu.com/en/products/filament-entfeuchtungsschrank-filadc-i10) bindet Feuchte in einem fest eingebauten Molekularsieb, heizt es regelmäßig aus und bläst den Dampf ins Zimmer. Er hat keinen Wassertank. Gebaut ist er für 10 Rollen und etwa 50 Liter. Ob er über zwei Schläuche auch den Schrank trocken hält, müsste ein Versuch zeigen.

## Drucker

- **Vyper mit unbekannter Platine:** Du musst sie nicht kennen. Es gibt zwei Ausführungen, und die [offizielle Klipper-Vorlage](https://github.com/Klipper3d/klipper/blob/master/config/printer-anycubic-vyper-2021.cfg) nimmt für beide denselben Weg: Datei auf die SD-Karte und den Drucker einschalten. Getestet ist sie nur mit v0.0.6, für v0.0.5 schreibt der Autor „sollte gehen“. Meldet sich der Drucker nicht, spielst du die Anycubic-Firmware genauso zurück.
- **Display am Vyper:** wird unter Klipper nicht unterstützt. Bedient wird er dann über Handy oder PC.
- **Anderer Drucker mit Klipper:** Der Wechsler hat seine eigene Steuerung. Du steckst Schlauch und USB-Kabel um und legst ein neues Profil an.
- **Drucker ohne Klipper (zum Beispiel Bambu):** Automatisch wechseln geht dann nicht. Lagern, trocknen und eine einzelne Farbe zuführen geht.
- **Nicht automatisch:** TPU (zu weich), Rollen unter 110 oder über 205 mm Durchmesser und Rollen mit 2 bis 3 kg.

## Mehrfarbige Dateien

Du gibst mir hier eine 3MF-Datei mit Farben. Ich lese die Farben aus, slice die Datei und ordne jede Farbe einer geladenen Rolle zu. Du bestätigst die Zuordnung, dann wird gedruckt.

- Diese Kette läuft am Computer schon, mit der echten Wechsler-Software und simulierter Mechanik mit 24 Spuren: 6 Farben, 81 Wechsel, und ein bemaltes Modell mit 356 Wechseln, beide ohne Fehler und mit den richtigen Rollen.
- Fehlt eine Farbe, nimmt der Wechsler die ähnlichste Rolle aus dem gleichen Material und warnt nur. Deshalb bestätigst du die Zuordnung vor jedem Druck.
- STL-Dateien enthalten keine Farben. Dateien, die in Bambu Studio oder OrcaSlicer bemalt wurden, habe ich noch nicht getestet.
- Damit ich Drucke selbst starten kann, muss Claude später auf dem Rechner laufen, der den Drucker erreicht.

## Kosten

Preise vom 28. Dezember 2026 aus Suchergebnissen. Wo „ca.“ steht, habe ich geschätzt. Du kannst nach jeder Etappe aufhören.

{kosten}

**Etappe 1 bis 3 zusammen: etwa {K['sum']}.** Nicht eingerechnet sind das Trocknen der Schrankluft, Werkzeug und der Rechner für Klipper (Raspberry Pi oder Mini-PC). Zum Vergleich: Ein fertiges Gerät für 4 Rollen kostet [259 €](https://eu.anycubic.com/products/ace-pro), sechs davon für 24 Rollen also rund 1550 €, ohne Schrank und Lager.

## Was geprüft ist

Alles gerechnet oder simuliert, nichts davon an echten Teilen:

- **3D-Modell:** 283 Teile ohne Überschneidung. Türen und Schlitten stoßen in den geprüften Stellungen nirgends an.
- **Rollen herausnehmen:** Bei 200 mm Durchmesser bleiben mindestens 11 mm Luft, bei 205 mm noch 6 mm.
- **Tragrohr,** voll beladen und eine Rolle hart abgesetzt: 1,5- bis 1,8-fache Reserve, je nach Stahlsorte.
- **Arbeitsplatte,** wenn sich jemand mit 80 kg fest auf die Vorderkante setzt: 2-fache Reserve.
- **Kippen:** Mit offenen Türen steht der leere Schrank bis etwa 32 kg an der Türkante, der volle bis etwa 48 kg. Mit zwei Wandwinkeln bleibt auch bei 40 kg am leeren Schrank genug Reserve. Dübel, Wand und die kleinen Möbelwinkel unter der Platte sind dabei nicht mitgerechnet.
- **Fenster,** wenn sich jemand mit 50 kg dagegen lehnt: biegt sich etwa 2 cm und bleibt rechnerisch im Rahmen.
- **Zeit je Farbwechsel:** etwa 80 Sekunden, mit 1,5 m Weg gerechnet (kurzer Schlauch und der eigene Schlauch des Vyper). 300 Wechsel dauern also zusätzlich knapp 7 Stunden.

## Was noch offen ist

- **Größtes Risiko sind saubere Filamentspitzen.** Beim Zurückziehen kann das Filament Fäden ziehen oder dick werden und dann im Schlauch klemmen. Der Vyper hat einen langen Schlauch bis zur Düse, das macht es schwerer. Notfalls hilft ein [Umbau auf Direktantrieb](https://www.printables.com/model/1170997-anycubic-vyper-direct-drive-extruder-mod-re-vyperd).
- **Platz für den Drucker:** Der Vyper ist [457 mm tief](https://uk.anycubic.com/products/anycubic-vyper), sein Bett fährt aber vor und zurück. Miss das, bevor du Bretter bestellst: Es müssen unter 600 mm sein.
- **Zuverlässigkeit:** Klappt jeder Wechsel zu 99,5 %, läuft nur etwa jeder fünfte Druck mit 300 Wechseln ohne Halt durch. Bei 99,9 % sind es drei von vier.
- **Druckzeit:** Allein die 24 Aufwickler brauchen grob 120 bis 300 Stunden, je nach Schichthöhe, Tempo und Wandstärke.
- **Abfall:** je Wechsel geschätzt 0,3 bis 1 g Filament.
- **Trockene Luft:** Womit der Schrank trocken bleibt, ist noch offen. Wie dicht der Schrank wird, zeigt erst eine Woche Messen mit dem Hygrometer. Ob der Drucker den Schrank zum Wackeln bringt, zeigt auch erst der Bau.

## Gefahren

Diese Punkte habe ich gefunden und im Entwurf berücksichtigt. Ob es reicht, zeigt erst der Bau.

- **Feuer:** Spanplatte brennt, Stahl hätte das nicht getan. Zwei unabhängige Abschalter und ein Blech sollen den Trockner vor Überhitzung schützen. Auch ein Drucker kann brennen: nicht unbeaufsichtigt drucken und einen Rauchmelder darüber hängen. Vor dem ersten Einsatz den Abschalter mit ausgestecktem Lüfter testen, das erste Trocknen beaufsichtigen.
- **Kippen:** Zuerst an die Wand schrauben, dann von unten nach oben beladen. Nicht an die Türen hängen.
- **Strom:** Das geschlossene Netzteil bleibt außen. Sicherungen sollen die 24-Volt-Kreise schützen.
- **Bewegung:** Der Schlitten soll stehen bleiben, sobald eine Tür aufgeht.
- **Bau:** Beim Sägen und Bohren von Spanplatte Staubmaske und Absaugung, dazu Schutzbrille.

Bevor du den Schrank benutzt, sollte jemand vom Fach den Entwurf ansehen, vor allem Strom, Heizung und Wandbefestigung. Meine Prüfung kann Dinge übersehen.

## So würde ich vorgehen

1. **Drucker messen,** dann Bretter bestellen und den Schrank bauen (Etappe 1). Lagern kannst du darin sofort.
2. **Test am Vyper, 0 €:** je Material 50-mal eine Spitze formen, 40 cm zurückziehen, neu laden. Jede Spitze muss unter 1,85 mm dick bleiben.
3. **Eine einzelne Spur bauen, etwa 50 €:** Aufwickler und Antrieb, 500 Wechsel am Stück. Erst wenn das klappt, alle 24.
4. **Trockner** zum Schluss.

Als Nächstes kommen nach der Testspur die Druckdateien der Aufwickler, dann Schaltplan und Programm für den Trockner und das Senden an den Drucker.
'''
(ROOT/'zwischenstand.md').write_text(md)
html=markdown.markdown(md,extensions=['tables','sane_lists'])
html=html.replace('<table>\n<thead>\n<tr>\n<th></th>\n<th></th>\n</tr>\n</thead>','<table class="facts">',1)
html=re.sub(r'<a href="http','<a target="_blank" href="http',html)
html=re.sub(r'(>[^<]*)',lambda m:re.sub(r'(\d) (mm|cm|m|kg|€|g|%|V|W|Stunden|Sekunden|Rollen|Wechsel|Spuren)\b|(\d) (€|%)',lambda q:(q[1] or q[3])+'\u00a0'+(q[2] or q[4]),m[1]),html)
css=(HERE/'seite.css').read_text()
(HERE/'bericht.html').write_text(f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Filamentschrank mit Farbwechsler – Zwischenstand</title><base href="file://{ROOT}/"><style>{css}</style></head><body>{html}</body></html>')
print(len(md.split()),'words')
