# Arbeitsstand vom 27. Dezember 2026

Zum Weiterarbeiten, auch in einer neuen Claude-Sitzung. Der verständliche Überblick steht in [zwischenstand.md](../zwischenstand.md).

**Stand:** Der Entwurf mit 3D-Modell ist fertig, die vier Fragen am Ende des Berichts sind noch offen. Gebaut, gekauft oder an echten Teilen getestet ist nichts.

## Auftrag

- Trockenschrank mit automatischem Farbwechsler zum Selberbauen, optimiert auf Kosten und Funktion. Vorhandene Möbel dürfen umgebaut werden. Größe und Form sind egal, er soll aber gut aussehen (kein alter Kühlschrank).
- 20 bis 30 Rollen verschiedener Art reichen.
- Eine mehrfarbige Datei geht an Claude, und Claude soll sie so drucken können: slicen, Farben zuordnen, drucken.
- Nicht an einen Drucker gebunden. Jetzt ist es ein Anycubic Vyper, später vielleicht ein anderer. Dann soll ein kleiner Umbau oder ein längerer Schlauch reichen.
- Werkzeug: 3D-Drucker, Holz- und Metallwerkstatt, keine CNC-Fräse.
- Am Ende: komplettes 3D-Modell, Bauanleitung, Materialliste mit Shops und Links. Reihenfolge: erst der Zwischenstand, dann entscheiden, dann die Anleitung.

## Warum der Entwurf so aussieht

| Entscheidung | Grund |
|---|---|
| Stahlschrank 100 × 93 × 40 cm | trägt das Gewicht, ist gebraucht billig und wirkt mit Fenstern, Licht und Eiche wie ein Möbel. Die erste Version mit 1,95 m und 100 Plätzen war größer als nötig |
| Wechsler nach TradRack | ein Antrieb für alle Spuren. Jede weitere Spur kostet nur ein Druckteil, ein Lager, Schrauben und Steckanschlüsse |
| Aufwickler je Rolle statt eines gemeinsamen Speichers | einfach einzufädeln, kein Motor, passt sich der Rollenbreite an |
| Nur ein kleiner Kasten wird geheizt | den ganzen Stahlschrank ohne Dämmung auf 45 °C zu halten bräuchte grob 500 W |
| Netzteil außen | in den Schrank gehen nur 24 V |
| Klipper mit Happy Hare | unterstützt TradRack mit 24 Fächern, Farbzuordnung und Spoolman |

## Maße und Grenzen

- 231 Teile, voll etwa 106 kg. Reihen auf 118, 372 und 634 mm, Wechsler auf 918 mm Höhe, Spurabstand 17 mm.
- Geladene Rollen 110 bis 205 mm Durchmesser und bis 73 mm breit. Kleinere stoßen auf dem Aufwickler an die Rohre, im Lager gehen sie ab 90 mm. Zwölf je Reihe passen, wenn sie im Schnitt höchstens 69 mm breit sind (die Walzen sind 3,6 mm breiter als die Rolle), sonst elf.
- Größere Rollen und Rollen mit 2 bis 3 kg passen nicht. TPU nur lagern und trocknen.
- Strom etwa 160 W von 221 W, wenn alles gleichzeitig läuft (`rechnungen/kippen_und_strom.py`, die Werte der Verbraucher sind geschätzt).
- 24 Aufwickler drucken: grob 120 bis 300 Stunden und 3,2 bis 4,5 kg Filament (`rechnungen/druckzeit.py`).
- Ein 90 cm breiter Schrank ergibt 22 geladene Rollen, 4 im Lager und 5 im Trockner, ein 80 cm breiter etwa 20 geladene.
- Vor dem Zuschneiden den echten Schrank ausmessen. Passteile nur nach echten Maßen, zuerst ein Probestück drucken.

## Geprüft

Gerechnet oder simuliert, nichts davon an echten Teilen.

| Was | Ergebnis | Womit |
|---|---|---|
| Überschneidungen | keine | 3D Builds, `--check 'no_collisions(sweep: [])'` |
| Türen und Schlitten | stoßen in den geprüften Stellungen nicht an, dazwischen nicht geprüft | 3D Builds, `--move` |
| Tragrohr, volle Reihe und eine Rolle mit 300 N abgesetzt | Reserve 1,9 (Ziel 1,5) | 3D Builds, `--test all` |
| Wandwinkel, 400 N an der offenen Tür | Reserve 2,8 (Ziel 2), ohne Dübel und Wand | 3D Builds, `--test all` |
| Zugrohr | Reserve 7,3 (Ziel 2) | 3D Builds, `--test all` |
| Kippen, Schrank leer, Türen offen, 400 N an der Türkante | kippt ohne Wandwinkel; mit ihnen etwa 113 N Zug auf beide zusammen | `rechnungen/kippen_und_strom.py` |
| Rolle herausnehmen | mindestens 7,1 mm Luft bei 200 mm, 2,1 mm bei 205 mm | `rechnungen/entnahme.py` |
| Aufwickler | Rollen von 110 bis 205 mm Durchmesser liegen frei von den Rohren. Eine volle Rolle kippt ab etwa 43 N Zug am Filament, normal sind 1 bis 3 N | `rechnungen/aufwickler.py` |
| Fenster, 500 N in der Mitte | biegt sich 10 bis 20 mm, Rand wandert 1,2 mm bei 12 mm Auflage, etwa 13 MPa. Die Rechnung endet am Schrittlimit, also nur eine Schätzung | `rechnungen/fenster.py`, auch mit `4 2300 held` |
| STEP-Datei | öffnet in einem zweiten CAD-Kern, alle 231 Körper gültig | `rechnungen/step_pruefen.py` |
| Farbkette | 81 und 356 Wechsel ohne Halt, richtige Rollen | [simulation](../mehrfarbig_drucken/simulation/ERGEBNISSE.md) |

**Nicht geprüft:** saubere Filamentspitzen am Vyper (größtes Risiko), echte Mechanik und Elektronik, Schrauben, Schweißnähte, Dübel, Luftfeuchte, Lautstärke, bemalte Dateien aus Bambu Studio und OrcaSlicer, OBJ mit Farben, das Senden an den Drucker.

## Vorgaben für Bauanleitung und Elektrik

- **Kippen:** zuerst an die Wand schrauben, dann von unten nach oben beladen. Der Winkel überbrückt 0 bis 40 mm Fußleiste.
- **Rahmen:** die zwei Zugrohre sind an Endplatten geschweißt, je vier Schrauben halten sie in den Seitenwangen. Splinte umbiegen, sonst wandern die losen Rohre.
- **Heizung:** höchstens 100 W am Bett-Ausgang der SKR Pico. Bimetallschalter bei etwa 75 °C und eine Thermosicherung, beide unabhängig von der Steuerung. Ein Schalter am Deckel stoppt die Heizung. PIR-Platten halten dauerhaft nur etwa 90 °C aus, deshalb das Hitzeschild aus Blech.
- **Erstes Trocknen:** Abschalter mit ausgestecktem Lüfter testen, dabeibleiben, Rauchmelder darüber.
- **Bewegung:** Türkontakte stoppen den Schlitten.
- **Klemmendes Filament:** der Antrieb kann bis etwa 80 N ziehen und damit eine volle Rolle aus dem Aufwickler heben. Den Motorstrom begrenzen und das im Test mit der einzelnen Spur ausprobieren.
- **Strom:** das geschlossene Netzteil außen festschnallen, weg von der Abluft des Trockners. Kabel mit Verschraubung durch die Seitenwand, dahinter vier Sicherungen. Keine Flüssigkeiten auf den Schrank stellen.
- **Fenster:** Scheibe von innen auf ein Gummiprofil legen und klemmen. Blechkanten sind scharf: Handschuhe und Brille.
- **Alter Schrank:** keinen Feuerschutzschrank nehmen (Asbest), alten Lack nicht trocken schleifen (Blei).
- **Trockenmittel:** oranges Silikagel ohne Kobalt, die Kassette vor dem Anfassen abkühlen lassen.
- **Feuchte:** erst eine Woche mit dem Hygrometer messen, dann die Türen aussägen.

## Lastannahmen

| Fall | Annahme |
|---|---|
| Voll beladen, über Jahre | 34 Rollen zu 1,25 bis 1,3 kg, dazu 24 Aufwickler |
| Jemand hängt an der offenen Tür | 400 N nach unten, 45 cm vor der Front; oder 250 N Zug an der Oberkante |
| Stoß gegen ein Fenster | 500 N auf 100 × 100 mm |
| Tür zugeschlagen | 600 N kurz an der Außenkante, etwa 10 000-mal |
| Rolle hart abgesetzt | 300 N auf einen Rand, dazu 150 N von der Hand |
| Filament klemmt | bis 80 N Zug vom Antrieb, an einer Umlenkung 160 N |
| Schlitten läuft an | 60 N in Fahrtrichtung |
| Heizung schaltet nicht ab | 100 W ohne Ende bei stehendem Lüfter |
| Jemand bleibt am Schlauch oder Kabel hängen | 200 N in jede Richtung |

## Bekannte Abweichungen

- Klemmleisten der Fenster: im Modell 3 mm dick, in der Kostentabelle 2 mm. Beim Modell mit allen Einzelteilen festlegen.
- Wellen und Kugellager der Aufwickler sind im Modell mit den Druckteilen verschmolzen gezeichnet.

## Nächste Schritte

1. Antworten auf die vier Fragen im Bericht.
2. Test am Vyper: je Material 50-mal Spitze formen, 40 cm zurückziehen, neu laden. Die Spitze muss unter 1,85 mm bleiben.
3. Eine einzelne Spur bauen und 500 Wechsel laufen lassen.
4. Danach: Modell mit allen Einzelteilen, Bauanleitung, Zuschnittliste, Einkaufsliste mit aktuellen Preisen, Einstellungen für Klipper und Happy Hare, Druckskript mit Bestätigung der Farbzuordnung.

## Neu erzeugen

Braucht Python 3.12 oder neuer und Node.js, für die Druckzeit und die Simulation auch PrusaSlicer. Alle Befehle starten im Hauptordner.

```bash
python3 -m venv venv && venv/bin/pip install -r werkstatt/requirements.txt

# einmalig für PDF und Bilder (den zweiten Befehl nur, wenn Chromium noch fehlt)
npm ci --prefix werkstatt/bericht
(cd werkstatt/bericht && npx playwright install chromium)

# Kostentabelle, danach Bericht als Markdown und PDF
venv/bin/python3 werkstatt/rechnungen/kosten.py
venv/bin/python3 werkstatt/bericht/bericht.py
node werkstatt/bericht/pdf.mjs werkstatt/bericht/bericht.html zwischenstand.pdf

# Dateien des Online-Modells aus dem Generator, die Maße stehen oben in werkstatt/modell/gen.py
venv/bin/python3 werkstatt/modell/erzeugen.py
```

- **Online-Modell:** Es ist ein privates Artefakt vom Typ „3D Builds“ mit dem Titel „Filamentschrank mit Farbwechsler“. Dessen Kommandozeilen-Werkzeug gehört nicht hierher. `erzeugen.py --bauen` nutzt es, wenn die Variable `CAD` darauf zeigt. Es schreibt auch die STEP-Datei (`--step`).
- **Bilder:** mit dem gleichen Werkzeug `offen.json` und `zu.json` nach `werkstatt/bericht/` schreiben (`--built`, für `zu.json` zusätzlich `--pose door_l=0deg,door_r=0deg`). Dann dort `../../venv/bin/python3 daten.py`, `node rendern.mjs abend 1.3 40` (ebenso `tag` und `offen`) und `../../venv/bin/python3 nummern.py`.
- **Schrift:** Bericht und Nummern nutzen Inter. Ohne diese Schrift sieht das PDF etwas anders aus.
