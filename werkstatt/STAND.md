# Arbeitsstand vom 28. Dezember 2026

Zum Weiterarbeiten, auch in einer neuen Claude-Sitzung. Der verständliche Überblick steht in [zwischenstand.md](../zwischenstand.md), die Sägemaße in [zuschnittliste.md](../zuschnittliste.md), die Schritt-für-Schritt-Anleitung als Webseite in [bauanleitung](../bauanleitung).

**Stand:** Alle 24 Rollen der zwei oberen Reihen hängen jetzt fest am Wechsler. Silikagel ist gestrichen, die Schrankluft trocknet ein SUNLU FilaDC i10 neben dem Schrank. Ob er dafür reicht, muss ein Versuch zeigen. Zuschnittliste, Bohrplan, Einkaufsliste und Bauanleitung sind fertig, dazu die Druckdateien für Etappe 1. Gebaut, gekauft oder an echten Teilen getestet ist nichts.

| Etappe | Anleitung | Es fehlt noch |
|---|---|---|
| 1 Schrank | vollständig | Passproben zuerst drucken, Lage der zwei Löcher am Trockengerät (nach Versuch und Foto) |
| 2 Farbwechsler | Einbau vollständig, für den Wechsler selbst gilt die Anleitung von TradRack | Druckdateien der Aufwickler (nach der Testspur), Einstellungen für Klipper und Happy Hare, Senden an den Drucker |
| 3 Trockner | Einbau vollständig | Schaltplan und Programm für die Heizung, Wert der Thermosicherung |

## Auftrag

- Trockenschrank mit automatischem Farbwechsler zum Selberbauen, optimiert auf Kosten und Funktion. Vorhandene Möbel dürfen umgebaut werden. Größe und Form sind egal, er soll aber gut aussehen (kein alter Kühlschrank).
- 20 bis 30 Rollen verschiedener Art reichen.
- Eine mehrfarbige Datei geht an Claude, und Claude soll sie so drucken können: slicen, Farben zuordnen, drucken.
- Nicht an einen Drucker gebunden. Jetzt ist es ein Anycubic Vyper, später vielleicht ein anderer. Dann soll ein kleiner Umbau oder ein längerer Schlauch reichen.
- Werkzeug: 3D-Drucker, Holz- und Metallwerkstatt, keine CNC-Fräse.
- **Entschieden am 28. Dezember:** Korpus aus Baumarkt-Zuschnitten, den Bau übernimmt der Auftraggeber und braucht dafür die Maße. Klipper auf dem Vyper ist in Ordnung, andere Drucker müssen aber auch gehen, und die Platine bleibt unbekannt. Der Drucker steht auf dem Schrank. Material und Bauanleitung kommen als Webseite mit drehbarem 3D-Modell.
- **Später am 28. Dezember geändert:** Alle Rollen sollen gleichzeitig nutzbar sein, ohne sie anzufassen, also 24 Spuren statt 12. Kein Silikagel und nichts, was auslaufen kann.
- Am Ende: komplettes 3D-Modell, Bauanleitung, Materialliste mit Shops und Links.

## Warum der Entwurf so aussieht

| Entscheidung | Grund |
|---|---|
| Schrank 100 × 60 × 105 cm aus 19-mm-Platten | so breit, dass 12 Rollen in eine Reihe passen; so tief, dass ein Drucker darauf steht; so hoch, dass zwei Reihen mit Aufwicklern und der Trockner übereinander passen. Der frühere Stahlschrank mit 24 Spuren steht noch im Git-Verlauf (`e71c5b9`) |
| Rohre stecken in Löchern durch beide Seiten | nichts zu schweißen, und zum Einbau des Trockners lassen sie sich herausziehen |
| Wechsler nach TradRack | ein Antrieb für alle Spuren. Jede weitere Spur kostet nur ein Druckteil, ein Lager, Schrauben und Steckanschlüsse |
| Aufwickler je Rolle statt eines gemeinsamen Speichers | einfach einzufädeln, kein Motor, passt sich der Rollenbreite an |
| Nur ein kleiner Kasten wird geheizt | den ganzen Schrank warm zu halten braucht viel mehr Leistung, und Spanplatte brennt |
| Netzteil außen unter dem Boden | in den Schrank gehen nur 24 V |
| Trockengerät neben dem Schrank, zwei kurze Schläuche | kein Silikagel, kein Wassertank, keine 230 V im Schrank. Nach dem Versuch mit Pappe kann es unverändert zurück |
| Klipper mit Happy Hare, eigene Steuerung im Wechsler | unterstützt TradRack, Farbzuordnung und Spoolman. Ein anderer Klipper-Drucker braucht nur Schlauch, USB und ein Profil |

## Maße und Grenzen

- Alle Maße stehen nur in `modell/masse.py`. Modell, Tests, Rechnungen und Zuschnittliste lesen sie dort.
- 291 Teile, voll etwa 125 kg ohne Drucker und Trockengerät.
- 34 Rollen: 24 geladen, 5 unten und 5 im Trockner.
- Geladene Rollen 110 bis 205 mm Durchmesser und bis 73 mm breit. Kleinere stoßen auf dem Aufwickler an die Rohre, im Lager gehen sie ab 90 mm.
- Größere Rollen und Rollen mit 2 bis 3 kg passen nicht. TPU nur lagern und trocknen.
- Strom etwa 156 W von 221 W, wenn alles gleichzeitig läuft (`rechnungen/kippen_und_strom.py`, die Werte der Verbraucher sind geschätzt).
- 24 Aufwickler drucken: grob 120 bis 300 Stunden und 3,2 bis 4,6 kg Filament (`rechnungen/druckzeit.py`).
- Der Vyper ist 457 mm tief, wie weit sein Bett vorn und hinten übersteht, ist nicht bekannt. Vor dem Bestellen messen, es müssen unter 600 mm sein.
- Passteile nur nach echten Maßen, zuerst ein Probestück drucken.

## Geprüft

Gerechnet oder simuliert, nichts davon an echten Teilen.

| Was | Ergebnis | Womit |
|---|---|---|
| Überschneidungen, Türen offen und zu | keine | 3D Builds, `--check 'no_collisions(sweep: [])'` |
| Türen und Schlitten | stoßen in den geprüften Stellungen nicht an, dazwischen nicht geprüft | 3D Builds, `--move` |
| Tragrohr, volle Reihe und eine Rolle mit 300 N abgesetzt | Reserve 1,8 (Ziel 1,5), bei weicherem Rohrstahl nur etwa 1,5 | 3D Builds, `--test tragrohr` |
| Arbeitsplatte, 80 kg setzen sich hart auf die Vorderkante (1600 N) | Reserve 2,06 (Ziel 1,5), biegt sich etwa 3 mm | 3D Builds, `--test arbeitsplatte` |
| Wandwinkel, 250 N auf einen Winkel | Reserve 2,2 (Ziel 2), ohne Dübel und Wand | 3D Builds, `--test winkel` |
| Kippen, Türen offen, Last an der Türkante | leer ab 32 kg, voll mit Drucker ab 48 kg. Bei 400 N am leeren Schrank ziehen etwa 41 N an beiden Winkeln zusammen. Die Möbelwinkel zwischen Platte und Korpus sind nicht gerechnet | `rechnungen/kippen_und_strom.py` |
| Rolle herausnehmen | mindestens 10,5 mm Luft bei 200 mm, 5,5 mm bei 205 mm (mittlere Reihe mit Aufwicklern) | `rechnungen/entnahme.py` |
| Aufwickler | Rollen von 110 bis 205 mm Durchmesser liegen frei von den Rohren. Eine volle Rolle kippt ab etwa 43 N Zug am Filament, normal sind 1 bis 3 N | `rechnungen/aufwickler.py` |
| Luftkreis | Dampf verteilt sich in 1 bis 2 h von selbst, 2 m³/h brauchen etwa 4 Pa. Undichtigkeiten bringen geschätzt 1 bis 8 g Wasser am Tag, die Platten je Prozent Feuchte etwa 450 g | `rechnungen/umluft.py` |
| Fenster, 500 N in der Mitte | biegt sich etwa 19 mm, Rand wandert etwa 0,5 mm bei 10 mm Auflage. Die Rechnung endet am Schrittlimit, also nur eine Schätzung | `rechnungen/fenster.py`, auch mit `4 2300 held` |
| STEP-Datei | öffnet in einem zweiten CAD-Kern, alle 291 Körper gültig | `rechnungen/step_pruefen.py` |
| Farbkette mit 24 Fächern | 81 und 356 Wechsel ohne Halt, richtige Rollen | [simulation](../mehrfarbig_drucken/simulation/ERGEBNISSE.md) |

| Druckteile | geschlossen, passen auf 220 × 220 mm, zusammen etwa 25 h und 405 g | `modell/druckteile.py`, PrusaSlicer |

**Nicht geprüft:** saubere Filamentspitzen am Vyper (größtes Risiko), echte Mechanik und Elektronik, Schrauben in der Spanplatte, Dübel, Schwingungen vom Drucker, Anpressdruck der Türdichtung, Luftfeuchte, Lautstärke, bemalte Dateien aus Bambu Studio und OrcaSlicer, OBJ mit Farben, das Senden an den Drucker.

## Vorgaben für Bauanleitung und Elektrik

- **Reihenfolge:** Drucker und Plattendicke messen, erst dann bestellen. Beide Seiten zusammen durchbohren.
- **Kippen:** zuerst an die Wand schrauben, dann von unten nach oben beladen. Die Winkel sitzen hinter dem Drucker auf der Arbeitsplatte.
- **Rohre:** außen gedruckte Kappen mit Schraube, sonst wandern sie.
- **Klipper auf dem Vyper:** Der Weg ist für beide Platinen gleich, deshalb muss man sie nicht kennen. Meldet sich der Drucker nicht, zuerst bei der Firmware „Disable SWD at startup“ versuchen, sonst die Anycubic-Firmware zurückspielen.
- **Heizung:** höchstens 100 W am Bett-Ausgang der SKR Pico. Bimetallschalter bei etwa 75 °C und eine Thermosicherung, beide unabhängig von der Steuerung. Ein Schalter am Deckel stoppt die Heizung. PIR-Platten halten dauerhaft nur etwa 90 °C aus, deshalb das Hitzeschild aus Blech.
- **Erstes Trocknen:** Abschalter mit ausgestecktem Lüfter testen, dabeibleiben, Rauchmelder darüber.
- **Bewegung:** Türkontakte stoppen den Schlitten.
- **Klemmendes Filament:** der Antrieb kann bis etwa 80 N ziehen und damit eine volle Rolle aus dem Aufwickler heben. Den Motorstrom begrenzen und das im Test mit der einzelnen Spur ausprobieren.
- **Strom:** das geschlossene Netzteil außen festschnallen, weg von der Abluft des Trockners. Kabel mit gedruckter Tülle durch den Boden, dahinter der Sicherungskasten: 3 A für das Licht, 5 A für den Wechsler, 7,5 A für die Heizung. Der Stecker am Netzteil wird abgeschnitten, vorher messen. Keine Flüssigkeiten auf den Schrank stellen.
- **Thermosicherung:** Eine mit 84 °C hält auf Dauer nur 59 °C aus. Den Wert deshalb erst nach dem beaufsichtigten Probelauf festlegen.
- **Drucker als Brandquelle:** nicht unbeaufsichtigt drucken, Rauchmelder darüber.
- **Gleiter:** höchstens 10 mm hinter der Vorderkante, sonst kippt der Schrank leichter.
- **Fenster:** Scheibe von innen auf 2-mm-Vorlegeband legen und mit den gedruckten Leisten klemmen.
- **Türdichtung:** hohles P-Profil 9 × 5,5 mm. Ein volles Dichtband 10 × 4 mm bräuchte überschlägig 140 N oder mehr je Tür, das schaffen drei gefederte Scharniere nicht. Je Tür ziehen deshalb zwei Magnetschnäpper mit 4 kg. Ob das reicht, zeigt der Papierstreifen rundum.
- **Stecker am Netzteil:** R7B, Stift 1 und 4 plus, 2 und 3 minus. Eine Abschrift des Datenblatts nennt Stift 3 Erde, sie ist mit Minus verbunden. Vor dem Schneiden messen, danach die Adern mit dem Durchgangsprüfer zuordnen.
- **Spanplatte:** beim Sägen und Bohren absaugen, Staubmaske. Sie brennt, deshalb zählen die Abschalter am Trockner doppelt.
- **Trockene Luft:** entschieden für den SUNLU FilaDC i10 (199 €, Lieferzeit etwa 3 Monate). Verworfen sind Durchlauftrockner (reicht nicht) und Membran (zu schwach für 450 Liter). Reihenfolge: Versuch mit Pappe vor der offenen Gerätetür, Ziel unter 30 %, dann Fotos vom Gerät, dann erst die Löcher am Gerät festlegen. Im Modell sind Aussehen, Gewicht und Löcher angenommen, nur die Außenmaße 395 × 300 × 508 mm stammen vom Hersteller. Welche davon Breite und Tiefe ist, am Gerät nachmessen.
- **Umluftlüfter:** an der 3-A-Sicherung vom Licht, vor dem Dimmer, läuft immer.
- **Feuchte:** eine Woche mit dem Hygrometer messen, bevor empfindliches Filament hineinkommt.

## Lastannahmen

| Fall | Annahme |
|---|---|
| Voll beladen, über Jahre | 34 Rollen zu 1,25 bis 1,3 kg, dazu 24 Aufwickler und ein Drucker mit 10 kg |
| Jemand hängt an der offenen Tür | 400 N nach unten an der Außenkante; oder 250 N Zug an der Oberkante |
| Jemand setzt sich auf die Arbeitsplatte | 80 kg, doppelt gerechnet: 1600 N |
| Stoß gegen ein Fenster | 500 N auf 100 × 100 mm |
| Tür zugeschlagen | 600 N kurz an der Außenkante, etwa 10 000-mal |
| Rolle hart abgesetzt | 300 N auf einen Rand, dazu 150 N von der Hand |
| Filament klemmt | bis 80 N Zug vom Antrieb, an einer Umlenkung 160 N |
| Schlitten läuft an | 60 N in Fahrtrichtung |
| Heizung schaltet nicht ab | 100 W ohne Ende bei stehendem Lüfter |
| Jemand bleibt am Schlauch oder Kabel hängen | 200 N in jede Richtung |

## Bekannte Abweichungen

- Klemmleisten der Fenster sind als ein Ring gezeichnet, gebaut werden vier Leisten.
- Die kleinen Schrauben an Scharnieren, Klemmleisten, Kappen und Griffen sind nicht gezeichnet.
- Scharniere sind vereinfacht gezeichnet. Bohrmaße mit dem Blatt der gekauften Scharniere vergleichen.
- Wellen und Kugellager der Aufwickler sind im Modell mit den Druckteilen verschmolzen gezeichnet.

## Nächste Schritte

1. Drucker messen (Bett ganz vorn und ganz hinten), dann Bretter bestellen und den Korpus bauen.
2. Test am Vyper: je Material 50-mal Spitze formen, 40 cm zurückziehen, neu laden. Die Spitze muss unter 1,85 mm bleiben.
3. Eine einzelne Spur bauen und 500 Wechsel laufen lassen.
4. Trockengerät: Versuch aus Schritt 11, danach Fotos und die Lage der Löcher.
5. Danach: Druckdateien der Aufwickler, Einstellungen für Klipper und Happy Hare, Druckskript mit Bestätigung der Farbzuordnung, Schaltplan und Programm für die Heizung.

## Neu erzeugen

Braucht Python 3.12 oder neuer und Node.js, für die Druckzeit und die Simulation auch PrusaSlicer. Alle Befehle starten im Hauptordner.

```bash
python3 -m venv venv && venv/bin/pip install -r werkstatt/requirements.txt

# einmalig für PDF und Bilder (den zweiten Befehl nur, wenn Chromium noch fehlt)
npm ci --prefix werkstatt/bericht
(cd werkstatt/bericht && npx playwright install chromium)

# Kostentabelle aus der Einkaufsliste (werkstatt/seite/einkauf.py), danach Bericht als Markdown und PDF
venv/bin/python3 werkstatt/rechnungen/kosten.py
venv/bin/python3 werkstatt/bericht/bericht.py
node werkstatt/bericht/pdf.mjs werkstatt/bericht/bericht.html zwischenstand.pdf

# Zuschnittliste und Bohrplan
venv/bin/python3 werkstatt/bericht/zuschnitt.py
node werkstatt/bericht/pdf.mjs werkstatt/bericht/zuschnitt.html zuschnittliste.pdf 'Filamentschrank, Zuschnitt und Bohrplan'

# Dateien des Online-Modells aus dem Generator, die Maße stehen in werkstatt/modell/masse.py
venv/bin/python3 werkstatt/modell/erzeugen.py

# Druckteile als STL, mit Zeiten aus PrusaSlicer
venv/bin/python3 werkstatt/modell/druckteile.py --zeit

# Bauanleitung: gepacktes 3D-Modell, Bilder der Schritte, Seite, danach im Browser prüfen
cd werkstatt/seite
../../venv/bin/python3 modell.py ../bericht/zu.json ../../bauanleitung/modell.json
node bilder.mjs ../../bauanleitung/bilder
../../venv/bin/python3 seite.py
node ansehen.mjs /tmp 1280:light 390:light
```

- **Online-Modell:** Es ist ein privates Artefakt vom Typ „3D Builds“ mit dem Titel „Filamentschrank mit Farbwechsler“. Dessen Kommandozeilen-Werkzeug gehört nicht hierher. `erzeugen.py --bauen` nutzt es, wenn die Variable `CAD` darauf zeigt. Es schreibt auch die STEP-Datei (`--step`).
- **Zwischenausbau mit 12 Spuren:** `AUSBAU=12` vor `gen.py` setzen.
- **Bauanleitung:** Worte der Schritte in `seite/anleitung.py`, Preise und Links in `seite/einkauf.py`, Teile und Blickwinkel je Schritt in `../bauanleitung/schritte.js`. Die Seite ist als privates Artefakt „Filamentschrank zum Selberbauen“ online. Ihre Links auf die Druckdateien zeigen auf den Arbeitszweig (`DATEIEN` in `seite.py`), nach dem Übernehmen in `main` umstellen.
- **Bilder:** mit dem gleichen Werkzeug `offen.json` und `zu.json` nach `werkstatt/bericht/` schreiben (`--built`, für `zu.json` zusätzlich `--pose door_l=0deg,door_r=0deg`). Dann dort `../../venv/bin/python3 daten.py`, `node rendern.mjs abend 1.3 40` (ebenso `tag` und `offen`) und `../../venv/bin/python3 nummern.py`.
- **Schrift:** Bericht und Nummern nutzen Inter. Ohne diese Schrift sieht das PDF etwas anders aus.
