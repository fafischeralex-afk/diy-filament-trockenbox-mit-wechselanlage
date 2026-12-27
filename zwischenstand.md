# Filamentschrank mit Farbwechsler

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

| Etappe 1: Schrank, Lager, Licht, trockene Luft | € | Quelle |
|---|---|---|
| Stahlschrank ca. 100 × 93 × 40 cm, gebraucht oder neu | 50–155 | gebraucht: [Kleinanzeigen](https://www.kleinanzeigen.de/s-haus-garten/fl%C3%BCgelt%C3%BCrenschrank/k0c80), Untergrenze geschätzt; neu in Schwarz, aber nur 90 cm breit (dann 11 statt 12 Rollen je Reihe): [OTTO 155 €](https://www.otto.de/p/vidaxl-aktenschrank-industrial-aktenschrank-anthrazit-90x40x100-cm-stahl-CS010P01H/); neu mit 93,5 cm: [Contorion 332 €](https://www.contorion.de/p/c-p-fluegeltuerenschrank-serie-13-h1000xb935xt400mm-7035-7035-58373574), nicht eingerechnet |
| Lack mattschwarz (entfällt, wenn der Schrank schon schwarz ist) | 0–25 | Schätzung |
| Eiche-Leimholz 2000 × 400 × 18 mm für Platte und Griffe (weglassbar) | 55 | [Hornbach](https://www.hornbach.de/shop/Leimholzplatte-Eiche-B-C-2000x400x18-mm/8203385/artikel.html) |
| Polycarbonat klar 4 mm, zwei Scheiben je 403 × 610 mm | 30–66 | [eBay](https://www.ebay.de/b/Polycarbonat-4mm/bn_7005721106), [Bauhaus](https://www.bauhaus.at/kunststoffplatten/kunstglas/p/29619304) |
| Kantenprofil für die Fenster, 4 m | 11–20 | [Kaufland, 2,64 € je m](https://www.kaufland.de/product/533124439/) |
| Klemmleisten Alu 20 × 2 mm, drei Stück je 2 m | 14 | [Bauhaus](https://www.bauhaus.info/stangen/kantoflex-flachprofil/p/10507936) |
| Multiplex 18 mm für zwei Seitenwangen 217 × 909 mm | 18–25 | [Hornbach, 45 € je m²](https://www.hornbach.at/conf/multiplexplatte-platte-unbehandelt-holz-2500-x-1220-x-18-mm/10578443/) |
| 6 Stahlrohre 21,3 × 2,65 mm, je 1 m, mit Versand | 25–40 | [stahl-shop24, 2,88 € je m](https://www.stahl-shop24.de/Stahl-Rundrohr-21-3x2-65mm-1000mm) |
| Splinte, Schrauben, Wandwinkel, Endplatten, Magnete | 25–40 | Schätzung |
| LED-Band COB 24 V, 4000 K, 5 m | 29–40 | [ledgrosshandel](https://www.ledgrosshandel.de/cob-led-streifen-512-leds-4000k-24v.html), [styronics](https://styronics.at/5m-cob-led-streifen-24v-neutralweiss-4000k-4w-480-leds-m-ip20/) |
| Tischnetzteil 24 V, 221 W (Mean Well GST220A24) | 74–80 | [Reichelt](https://www.reichelt.com/de/en/shop/product/desktop_power_supply_220_w_24_v_9_2_a-171079) |
| Sicherungskasten, Kabel, Verschraubung | 15–25 | Schätzung |
| Silikagel, Lüfter, Türdichtung, Hygrometer | 30–50 | [eBay, 5 kg ca. 36 €](https://www.ebay.de/i/114002517879?chn=ps), Rest Schätzung |
| **Summe** | **ca. 380–640** | |

| Etappe 2: Farbwechsler und Aufwickler für 24 Rollen | € | Quelle |
|---|---|---|
| Kugellager 608, 100 Stück | 22–38 | [eBay](https://www.ebay.de/itm/197918487424) |
| Freilauflager HF081412, 30 Stück | 22–35 | [eBay, 10 Stück ca. 10 € mit Versand](https://www.ebay.de/itm/183717789040) |
| Welle 8 mm, O-Ringe, Federn, Schrauben für 24 Aufwickler | 45–65 | Schätzung |
| Kugellager 623ZZ, 100 Stück | 9 | [eBay](https://www.ebay.de/p/24006832452) |
| ca. 55 Steckanschlüsse für 4-mm-Schlauch | 40–65 | [eBay](https://www.ebay.de/itm/306366239017) |
| PTFE-Schlauch 2,5 × 4 mm, 20 m | 30–32 | [nozzlenerds, 10 m 15,99 €](https://www.nozzlenerds.de/ptfe-schlauch-mehr-als-nur-ein-roehrchen) |
| 2 Motoren NEMA17 | 18–40 | [eBay 3er-Pack](https://www.ebay.de/itm/205394219304), [5er-Pack 48 mm](https://www.ebay.de/itm/204638353437) |
| BMG-Zahnradsatz | 20 | [Roboter-Bausatz](https://www.roboter-bausatz.de/p/bmg-extruder-teile-kit-mit-zahnraeder-aus-gehaertetem-stahl) |
| Linearschiene MGN9, 500 mm | 20–24 | [eBay](https://www.ebay.de/itm/275657839796) |
| Aluprofil 2020, Riemen, Umlenkung, Servo | 22–30 | [Kaufland](https://www.kaufland.de/product/401042528/), [eBay](https://www.ebay.de/itm/335585728092), Rest Schätzung |
| Steuerplatine BTT SKR Pico | 28–37 | [TinyTronics](https://www.tinytronics.nl/en/development-boards/3d-printing/bigtreetech-skr-pico-v1.0-3d-printer-motherboard), [Amazon](https://www.amazon.de/-/en/BIGTREETECH-PICO-V1-0-Control-Board/dp/B09MYKL9MP) |
| Schalter, Gewindeeinsätze, Schleppkette, Kleinteile | 25–35 | Schätzung |
| kleine Anzeige (weglassbar, ein altes Handy geht auch) | 0–40 | Schätzung |
| Filament für alle Druckteile, ca. 5,5 kg | 80–110 | Schätzung |
| **Summe** | **ca. 380–580** | |

| Etappe 3: Trockner für 5 Rollen | € | Quelle |
|---|---|---|
| Dämmplatten PIR | 20–25 | [Hornbach](https://www.hornbach.at/p/bachl-mehrzweckdaemmplatte-pur-pir-beidseitig-aluminium-kaschiert-stumpfe-kante-wlg-024-1250-mm-x-625-mm-x-30-mm-pack-10-94-m/8847801/) |
| Heizelement 24 V, 100 W | 9–16 | [eBay](https://www.ebay.de/itm/256326531622), [Amazon](https://www.amazon.de/PTC-Heizelement-Thermostatische-Temperaturbest%C3%A4ndiger-PTC-Lufterhitzer-Elektronisches/dp/B0BX2F4LGM) |
| 2 Lüfter, Fühler, zwei Abschalter, Hitzeschild, Dichtung | 30–40 | Schätzung |
| **Summe** | **ca. 60–80** | |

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
