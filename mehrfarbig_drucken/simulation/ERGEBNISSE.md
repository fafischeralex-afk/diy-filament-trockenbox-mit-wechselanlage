# Ergebnisse der Simulation

Echter Code von [Happy Hare](https://github.com/moggieuk/Happy-Hare) 4.3.1 (Stand `43e5901`), simulierte Mechanik eines TradRack mit 24 Fächern. An echten Teilen ist nichts getestet.

## Farben und Wechsel

Geladen waren 24 verschiedene Rollen aus PLA, PETG, ASA und TPU, absichtlich nicht in der Reihenfolge der Datei. Einige Farben gab es zusätzlich in einem anderen Material, um Verwechslungen zu finden.

| Datei | Wechsel | Pausen | je Wechsel |
|---|---|---|---|
| sechs Farbfelder (`testmodell_farbfelder.py`) | 81 | 0 | 59,7 s |
| bemaltes Modell (`../beispiel_bemalt.3mf`) | 356 | 0 | 59,9 s |

Beide Male kam jede Farbe von der richtigen Rolle:

| Farbe in der Datei | gewählte Rolle |
|---|---|
| `#E6261F` | Fach 3, PLA `#E02820` |
| `#F7D038` | Fach 10, PLA `#F5D030` |
| `#34BB3F` | Fach 5, PLA `#30B840` |
| `#2F6FDE` | Fach 1, PLA `#1F5FD0` |
| `#FFFFFF` | Fach 8, PLA `#FAFAFA` |
| `#111111` | Fach 6, PLA `#0F0F0F` |

- Mit `closest_color` nimmt Happy Hare die ähnlichste Rolle aus dem gleichen Material. Den Hinweis auf eine Abweichung gibt es sogar bei diesen kleinen Unterschieden. Er sagt also wenig darüber, ob die Farbe passt. Deshalb die Zuordnung vor jedem Druck ansehen.
- Mit `--strategie color` hält der Druck an, sobald eine Farbe nicht exakt geladen ist.

## Zeit je Wechsel mit langem Schlauch

Die Zeilen mit 1,0 und 1,5 m bei 100 / 80 mm/s stammen aus einem früheren Lauf mit 12 Fächern, die übrigen aus dem Lauf mit 24.

| Weg vom Wechsler zum Extruder | Laden / Entladen | Beschleunigung | je Wechsel |
|---|---|---|---|
| 1,0 m | 100 / 80 mm/s | 100 mm/s² | 69 s |
| 1,5 m | 100 / 80 mm/s | 100 mm/s² | 80 s |
| 2,0 m | 100 / 80 mm/s | 100 mm/s² | 91 s |
| 2,5 m | 100 / 80 mm/s | 100 mm/s² | 102 s |
| 3,5 m | 100 / 80 mm/s | 100 mm/s² | 125 s |
| 1,5 m | 150 / 150 mm/s | 400 mm/s² | 66 s |
| 2,0 m | 150 / 150 mm/s | 400 mm/s² | 72 s |
| 2,5 m | 150 / 150 mm/s | 400 mm/s² | 79 s |

Der Bericht rechnet mit dem langsamen Tempo und 1,5 m: etwa 1 m vom Wechsler durch die Arbeitsplatte zum Extruder und ein halber Meter für den eigenen Schlauch des Druckers. Das sind etwa 80 s je Wechsel.

## Wiederholen

Zuerst im Hauptordner die Python-Umgebung anlegen: `python3 -m venv venv && venv/bin/pip install -r werkstatt/requirements.txt`. Dann in diesem Ordner (`mehrfarbig_drucken/simulation/`):

```bash
git clone https://github.com/moggieuk/Happy-Hare && git -C Happy-Hare checkout 43e5901
export HAPPY_HARE=$PWD/Happy-Hare
PY=../../venv/bin/python3

# bemaltes Modell: Farben lesen, slicen (PrusaSlicer 2.7.2), abspielen
$PY ../drucke_datei.py ../beispiel_bemalt.3mf ../testprofil_6_farben.ini bemalt.gcode
$PY simulieren.py bemalt.gcode

# sechs Farbfelder: diese Datei nennt selbst keine Farben, sie stehen nur im Profil
$PY testmodell_farbfelder.py
prusa-slicer --load ../testprofil_6_farben.ini -g farbtest.3mf -o farbtest.gcode
$PY simulieren.py farbtest.gcode
$PY simulieren.py farbtest.gcode --schlauch 1500 --laden 100 --entladen 80 --beschleunigung 100
```
