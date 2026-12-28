# Filamentschrank mit Farbwechsler

**Zwischenstand vom 28. Dezember 2026.** Schrank aus Baumarkt-Zuschnitten, Drucker obendrauf, 24 Spuren. Gebaut ist noch nichts. Alle Sägemaße und Bohrungen stehen in der **Zuschnittliste** (`zuschnittliste.pdf`), die Schritt-für-Schritt-Anleitung im Ordner `bauanleitung`.

![Der Schrank abends mit Licht, der Drucker steht darauf](bilder/schrank_abends.jpg)

24 Rollen sind fertig eingefädelt, der Wechsler holt sich die Farbe selbst. Zum Drucker gehen nur ein kurzer Schlauch und ein USB-Kabel, beide durch ein Loch in der Arbeitsplatte.

| | |
|---|---|
| Maße | 100 cm breit, 60 cm tief, 105 cm hoch, der Drucker kommt obendrauf, rechts daneben 60 cm für das Trockengerät |
| Plätze | 34 Rollen: 24 geladen, 5 im Trockner, 5 im Lager |
| Rollengröße | geladen 110 bis 205 mm Durchmesser und bis 73 mm breit |
| Gewicht | voll etwa 125 kg, dazu Drucker und Trockengerät |
| Kosten | etwa 1340 € in drei Etappen, das Trockengerät ist dabei |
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
10. **Trockengerät:** hält die Luft im ganzen Schrank trocken, über zwei kurze Schläuche in der rechten Seite.

Netzteil und Trockengerät sitzen außen, in den Schrank gehen nur 24 Volt.

Die Technik ist nicht neu erfunden. Es gibt Baupläne, die du privat nachbauen darfst: Wechsler nach [TradRack](https://github.com/Annex-Engineering/TradRack), Aufwickler nach [Filamentalist](https://github.com/Enraged-Rabbit-Community/ERCF_v2/tree/master/Recommended_Options/Filamentalist_Rewinder), Steuerung mit [Happy Hare](https://github.com/moggieuk/Happy-Hare).

## Trockene Luft

Silikagel ist gestrichen, es soll nichts in den Schrank, was Wasser sammelt oder auslaufen kann. Dafür steht rechts neben dem Schrank ein Gerät, das sich selbst trocknet: der [SUNLU FilaDC i10](https://www.welectron.com/sunlu-filadc-i10-filament-dehumidifying-cabinet). Er bindet Feuchte in einem fest eingebauten Molekularsieb, heizt es regelmäßig aus und bläst den Dampf ins Zimmer. Einen Wassertank hat er nicht.

- **Anschluss:** zwei gerade Schläuche mit 32 mm, je 15 cm lang, und ein kleiner 24-V-Lüfter. Wasserdampf verteilt sich im Schrank gerechnet in ein bis zwei Stunden von selbst, deshalb reicht das.
- **Unsicher:** Gebaut ist er für 10 Rollen und etwa 50 Liter, der Schrank hat rund 450. Durch Undichtigkeiten kommen geschätzt 1 bis 8 g Wasser am Tag herein. Mehr steckt in den Platten: Sie wiegen etwa 45 kg, und jedes Prozent Feuchte, das sie abgeben, ist knapp ein halber Liter. Das kann Wochen dauern.
- **Deshalb zuerst ein Versuch:** Das Gerät bleibt ganz, die Schläuche stecken in einer Pappe vor der offenen Gerätetür. Erst wenn der Schrank unter 30 % kommt, wird es angebohrt.
- **Bestellen:** Die Lieferzeit liegt bei etwa drei Monaten.

Verworfen habe ich:

- **Trockner kurz vor dem Drucker:** reicht nicht. Das Wasser steckt im Filament und braucht gerechnet etwa 1,5 bis 15 Stunden nach draußen. Bei normalem Tempo müssten grob 10 bis 100 m Filament im Trockner liegen, ein Meter holt nur 10 bis 30 % heraus.
- **Membran, die Feuchte elektrisch nach außen bringt:** ohne Wasser und ohne Kugeln, aber schwach. Das passende Modell [Rosahl M-3J1R](https://www.chip45.com/prod/rosahl-m-3j1r-mikro-entfeuchtungsmembran?lang=de) kostet 164,95 € und schafft laut Anbieter 500 Liter bis 50 % Luftfeuchte oder 250 Liter bis 35 %. Der Schrank hat rund 450 Liter.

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

| Etappe 1: Schrank, Lager, Licht | € | Shop |
|---|---|---|
| [2 Spanplatten schwarz, 19 mm, 2650 × 1032 mm](https://www.hornbach.de/conf/spanplatte-schwarz-190pe-2650x1032x19-mm-zuschnitt-online-reservierbar/5691782/) | 131,00 | Baumarkt |
| [Küchenarbeitsplatte Eiche, 38 mm, 60 cm tief, 1 m](https://www.obi.de/p/2474989/kaindl-arbeitsplatte-chalet-eiche-60-cm-x-3-8-cm-meterware) | 44,99 | Baumarkt |
| Kante passend zur Arbeitsplatte, 2 × 60 cm | ca. 10,00 | Baumarkt |
| [2 Bügelgriffe schwarz, 160 mm Lochabstand](https://www.hornbach.de/p/moebelgriff-schrankgriff-buegelgriff-923-schwarz-160-mm/12805378/) | 6,98 | Baumarkt |
| [Spanplattenschrauben, Sortiment](https://www.hornbach.de/p/spanplattenschrauben-sortiment-jd79-galv-gelb-verzinkt-1145-tlg/3843321/) | 13,95 | Baumarkt |
| [Möbelwinkel 30 × 30 mm, 20 Stück](https://www.hornbach.de/p/stuhlwinkel-verzinkt-30x30x15-mm/6827593/) | 4,40 | Baumarkt |
| [2 Winkelverbinder 60 × 60 × 60 mm](https://www.obi.de/p/6426316/winkelverbinder-verzinkt-60-mm-x-60-mm-x-60-mm) | 2,98 | Baumarkt |
| Dübel und Schrauben für deine Wand | ca. 5,00 | Baumarkt |
| [2 × 4 Magnetschnäpper, 4 kg](https://www.obi.de/moebelausstattung/hettich-magnetschnaepper-4-kg-platte-starr-braun-4-stueck/p/3789906) | 8,58 | Baumarkt |
| [Kunststoffgleiter mit Nagel, 20 mm, 16 Stück](https://www.hornbach.at/p/tarrox-kunststoffgleiter-mit-nagel-o-20-mm-16-stueck/6163622/) | 3,30 | Baumarkt |
| [Vorlegeband 9 × 2 mm, 10 m, schwarz](http://bondic.bauhaus.info/fensterdichtungen/primo-vorlegeband/p/30456053) | 7,95 | Baumarkt |
| Bandstahl 20 × 1,5 mm, 1 m | ca. 4,00 | Baumarkt |
| [Kabelschuhe, Sortiment](https://www.hornbach.de/s/Kabelschuhe) | 14,49 | Baumarkt |
| Kabelbinder | ca. 3,00 | Baumarkt |
| [Rauchmelder mit 10-Jahres-Batterie](https://www.hornbach.de/p/rauchmelder-10-jahres-batterie-vds-geprueft-q-label-weiss/12054680/) | 12,49 | Baumarkt |
| [Topfscharniere 35 mm, gedämpft, 8 Stück](https://www.amazon.de/dp/B07RQNGGCY) | 19,84 | Amazon |
| [Konfirmatschrauben 7 × 50, 100 Stück](https://www.amazon.de/dp/B0CNXRQ52Y) | 3,59 | Amazon |
| [Kante schwarz zum Aufbügeln, 22 mm, 2 × 10 m](https://www.amazon.de/dp/B01M5IRG4D) | 27,36 | Amazon |
| P-Profil-Dichtung EPDM 9 × 5,5 mm, 6 m, schwarz | ca. 8,00 | Amazon |
| [Aluminium flach 40 × 2 mm, 1 m](https://www.amazon.de/dp/B07M78ZPY7) | 7,34 | Amazon |
| [LED-Band COB, 24 V, 4000 K, 5 m](https://www.amazon.de/dp/B09KS4XV35) | 19,99 | Amazon |
| Steckverbinder für LED-Band, 2-polig, mit Kabel | ca. 8,00 | Amazon |
| [Dimmer mit Schraubklemmen, 6 A](https://www.amazon.de/dp/B0DF6QQWR5) | 7,29 | Amazon |
| [Sicherungskasten, 6-fach, mit Minusschiene](https://www.amazon.de/dp/B08PXS9D25) | 12,89 | Amazon |
| Flachsicherungen 3, 5 und 7,5 A | ca. 5,00 | Amazon |
| [Kabel 2 × 2,5 mm², Kupfer, 10 m](https://www.amazon.de/dp/B01LFA7MHM) | 19,99 | Amazon |
| Kabel 2 × 0,75 mm², Kupfer, 10 m | ca. 8,00 | Amazon |
| Lüfter 40 × 40 × 10 mm, 24 V, leise | ca. 6,00 | Amazon |
| [Klemmen WAGO 221-413, 12 Stück](https://preisvergleich.heise.de/wago-compact-verbindungsklemme-3-leiter-221-413-a2517028.html?hloc=at) | 12,26 | Amazon |
| [Hygrometer, 4 Stück](https://www.amazon.de/dp/B0D56LD4L6) | 7,99 | Amazon |
| PETG schwarz, 1 kg | ca. 18,00 | Amazon |
| Kaltgerätekabel | ca. 5,00 | Amazon |
| [Netzteil Mean Well GST220A24-R7B, 24 V, 221 W](https://www.reichelt.com/de/en/shop/product/desktop_power_supply_220_w_24_v_9_2_a-171079) | 73,80 | Reichelt |
| Versand | ca. 5,95 | Reichelt |
| [6 Stahlrohre 21,3 × 2,65 mm, je 1 m](https://www.stahl-shop24.de/Stahl-Rundrohr-21-3x2-65mm-1000mm) | 17,28 | stahl-shop24 |
| Versand | ca. 15,00 | stahl-shop24 |
| [2 Scheiben Polycarbonat klar, 4 mm, 373 × 563 mm](https://www.ws-onlineshop.de/polycarbonatplatte-4mm-farblos-klar.html) | 20,48 | ws-onlineshop |
| Versand | ca. 8,00 | ws-onlineshop |
| [SUNLU FilaDC i10](https://www.welectron.com/sunlu-filadc-i10-filament-dehumidifying-cabinet) | 199,00 | Trockengerät |
| [Absaugschlauch 32 mm innen, leicht, 2 m](https://www.kaufland.de/product/459516568/) | 17,56 | Trockengerät |
| **Summe** | **ca. 830** | |

| Etappe 2: Farbwechsler und 24 Aufwickler | € | Shop |
|---|---|---|
| [Steuerplatine BTT SKR Pico](https://www.amazon.de/dp/B09LC34SCK) | 36,99 | Amazon |
| [Kugellager 608ZZ, 2 × 50 Stück](https://www.amazon.de/dp/B0D9JWYDJW) | 17,98 | Amazon |
| [Freilauflager HF081412, 3 × 10 Stück](https://www.amazon.de/dp/B0C3CN4QGX) | 27,99 | Amazon |
| [PTFE-Schlauch 2,5 × 4 mm, 2 × 10 m, mit Schneider](https://www.amazon.de/dp/B0FNVYXMJ9) | 20,96 | Amazon |
| [Steckanschlüsse PC4-M6, 3 × 20 Stück](https://www.amazon.de/dp/B0DYJVDNGG) | 29,97 | Amazon |
| [3 Schrittmotoren NEMA17](https://www.ebay.de/itm/334697346050) | ca. 20,00 | eBay und Fachhandel |
| [BMG-Zahnradsatz](https://www.roboter-bausatz.de/p/bmg-extruder-teile-kit-mit-zahnraeder-aus-gehaertetem-stahl) | 20,00 | eBay und Fachhandel |
| [Linearschiene MGN9 mit Wagen H, 450 mm](https://www.ebay.de/itm/134341758290) | ca. 16,00 | eBay und Fachhandel |
| [Aluprofil 20 × 20, Nut 6, 1 m](https://alu-verkauf.de/en/products/aluminium-profile-profil-8s106b2020) | ca. 8,00 | eBay und Fachhandel |
| [Zahnriemen GT2, 6 mm, 2 m, mit 2 Rädern](https://www.ebay.de/itm/291854013883) | ca. 8,00 | eBay und Fachhandel |
| [Kugellager 623ZZ, 100 Stück](https://www.ebay.de/p/24006832452) | 9,00 | eBay und Fachhandel |
| Servo FT1117M oder PS-1171MG | ca. 16,00 | eBay und Fachhandel |
| Wellen 8 mm, O-Ringe, Federn für 24 Aufwickler | ca. 60,00 | eBay und Fachhandel |
| Schrauben M3 und M5, Nutensteine, Gewindeeinsätze, Schalter | ca. 35,00 | eBay und Fachhandel |
| Filament für alle Druckteile, 5,5 kg ASA oder PETG | ca. 100,00 | eBay und Fachhandel |
| Versand | ca. 12,00 | eBay und Fachhandel |
| **Summe** | **ca. 440** | |

| Etappe 3: Trockner für 5 Rollen | € | Shop |
|---|---|---|
| [Dämmplatte PIR 20 mm, 1200 × 600 mm](https://www.obi.de/p/1861574/iko-fussbodendaemmplatte-enertherm-pir-alu-1-200-mm-x-600-mm-x-20-mm) | ca. 8,00 | Baumarkt und Reste |
| Blech verzinkt, 0,8 mm, 350 × 300 mm, und Alu-Klebeband | ca. 12,00 | Baumarkt und Reste |
| [Keramikheizer 24 V, 100 W](https://www.amazon.de/dp/B0BX2F4LGM) | 16,31 | Amazon und eBay |
| [Bimetallschalter KSD301, 70 °C, öffnend](https://www.amazon.de/dp/B09BD7WYJ9) | 5,25 | Amazon und eBay |
| [Thermosicherungen, 5 Stück](https://www.ebay.de/itm/306412962574) | ca. 6,00 | Amazon und eBay |
| 2 Lüfter 60 mm, 24 V | ca. 12,00 | Amazon und eBay |
| Temperaturfühler NTC 100k und Schalter für den Deckel | ca. 6,00 | Amazon und eBay |
| Versand | ca. 4,00 | Amazon und eBay |
| **Summe** | **ca. 70** | |

**Etappe 1 bis 3 zusammen: etwa 1340 €.** Nicht eingerechnet sind Werkzeug und der Rechner für Klipper (Raspberry Pi oder Mini-PC). Zum Vergleich: Ein fertiges Gerät für 4 Rollen kostet [259 €](https://eu.anycubic.com/products/ace-pro), sechs davon für 24 Rollen also rund 1550 €, ohne Schrank und Lager.

## Was geprüft ist

Alles gerechnet oder simuliert, nichts davon an echten Teilen:

- **3D-Modell:** 291 Teile ohne Überschneidung. Türen und Schlitten stoßen in den geprüften Stellungen nirgends an.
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
- **Trockene Luft:** Ob das Trockengerät für den großen Schrank reicht, zeigt erst der Versuch. Wo es seinen Dampf ausbläst und wo man es anbohren kann, steht in keiner Quelle, die ich lesen konnte. Ob der Drucker den Schrank zum Wackeln bringt, zeigt auch erst der Bau.

## Gefahren

Diese Punkte habe ich gefunden und im Entwurf berücksichtigt. Ob es reicht, zeigt erst der Bau.

- **Feuer:** Spanplatte brennt, Stahl hätte das nicht getan. Zwei unabhängige Abschalter und ein Blech sollen den Trockner vor Überhitzung schützen. Auch ein Drucker kann brennen: nicht unbeaufsichtigt drucken und einen Rauchmelder darüber hängen. Vor dem ersten Einsatz den Abschalter mit ausgestecktem Lüfter testen, das erste Trocknen beaufsichtigen.
- **Kippen:** Zuerst an die Wand schrauben, dann von unten nach oben beladen. Nicht an die Türen hängen.
- **Strom:** Das geschlossene Netzteil bleibt außen. Sicherungen sollen die 24-Volt-Kreise schützen.
- **Bewegung:** Der Schlitten soll stehen bleiben, sobald eine Tür aufgeht.
- **Trockengerät:** Darin sitzen 230 Volt und eine Heizung. Rundum 5 cm frei lassen, nicht zudecken, vor dem Bohren den Stecker ziehen.
- **Bau:** Beim Sägen und Bohren von Spanplatte Staubmaske und Absaugung, dazu Schutzbrille.

Bevor du den Schrank benutzt, sollte jemand vom Fach den Entwurf ansehen, vor allem Strom, Heizung und Wandbefestigung. Meine Prüfung kann Dinge übersehen.

## So würde ich vorgehen

1. **Drucker messen,** dann Bretter bestellen und den Schrank bauen (Etappe 1). Das Trockengerät gleich mitbestellen. Lagern kannst du darin sofort.
2. **Test am Vyper, 0 €:** je Material 50-mal eine Spitze formen, 40 cm zurückziehen, neu laden. Jede Spitze muss unter 1,85 mm dick bleiben.
3. **Eine einzelne Spur bauen, etwa 50 €:** Aufwickler und Antrieb, 500 Wechsel am Stück. Erst wenn das klappt, alle 24.
4. **Trockner** zum Schluss. Schaltplan und Programm dafür mache ich nach der Testspur, genauso die Druckdateien der Aufwickler.
