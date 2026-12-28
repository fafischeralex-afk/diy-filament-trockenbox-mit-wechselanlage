# DIY Filament-Trockenbox mit Wechselanlage

![Schwarzer Schrank mit beleuchteten Filamentrollen, darauf ein 3D-Drucker](bilder/schrank_abends.jpg)

Ein Schrank zum Selberbauen, der Filament trocken lagert und dem 3D-Drucker die Farben automatisch wechselt. Der Korpus ist 100 × 60 × 105 cm groß und kommt aus Baumarkt-Zuschnitten, der Drucker steht darauf. Platz ist für 34 Rollen: 24 fertig eingefädelt, 5 im Lager, 5 im Trockner. Trocken hält ihn ein fertiges Trockengerät daneben, ohne Silikagel und ohne Wassertank. Zum Drucker gehen nur ein Schlauch und ein USB-Kabel.

> **Stand 28. Dezember 2026: Das ist ein Entwurf.** Gebaut ist noch nichts, alles ist gerechnet oder simuliert. Bevor jemand den Schrank benutzt, sollte eine Fachkraft den Entwurf ansehen, vor allem Strom, Heizung und Wandbefestigung.

- **[Bauanleitung](bauanleitung)**: Webseite mit drehbarem 3D-Modell, Einkaufsliste, Plänen und 24 Schritten. Zum Ansehen den Ordner herunterladen, darin `python3 -m http.server` starten und `localhost:8000` öffnen
- **[Zuschnittliste und Bohrplan](zuschnittliste.md)** ([PDF](zuschnittliste.pdf)): alle Maße für die Säge im Baumarkt
- **[Zwischenstand](zwischenstand.md)** ([PDF](zwischenstand.pdf)): Aufbau, Kosten mit Links, Risiken

## Was wo liegt

| Ordner | Inhalt |
|---|---|
| `bauanleitung/` | die Webseite mit Material und Bauschritten |
| `bilder/` | der Schrank am Tag, abends, offen und mit Nummern, dazu die Bohrpläne |
| `3d_modell/` | `filamentschrank.step` für CAD-Programme wie Fusion oder FreeCAD, dazu die Druckdateien in `druckteile/` und die Dateien des Online-Modells |
| `mehrfarbig_drucken/` | Skript, das die Farben aus einer 3MF-Datei liest und sie slict, ein Beispiel und die [Ergebnisse der Simulation](mehrfarbig_drucken/simulation/ERGEBNISSE.md) |
| `werkstatt/` | [Arbeitsstand](werkstatt/STAND.md) zum Weiterarbeiten, Rechnungen und die Skripte für Modell, Bilder und Bericht |
| `frueherer_grosser_entwurf/` | erste Version mit 1,95 m und 100 Plätzen, überholt |

Achtung: `mehrfarbig_drucken/testprofil_6_farben.ini` ist nur für die Simulation gedacht, nicht für einen echten Drucker.

## Vorbilder und Lizenzen

- **Farbwechsler:** im Modell vereinfacht nachgezeichnet nach [TradRack](https://github.com/Annex-Engineering/TradRack) von Annex Engineering, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.de). Diese Teile darf man nur mit Namensnennung, nicht kommerziell und unter derselben Lizenz weitergeben. Es sind `spur`, `schlitten`, `motorhalter`, `umlenkhalter` und `wechsler` in `3d_modell/online_modell/`, die beiden `gen2.py`, aus denen sie entstehen, und die beiden STEP-Dateien, in denen sie stecken, dazu das gepackte Modell und die Bilder in `bauanleitung/`.
- **Aufwickler:** eigene Form nach dem Prinzip des [Filamentalist](https://github.com/Enraged-Rabbit-Community/ERCF_v2/tree/master/Recommended_Options/Filamentalist_Rewinder) aus ERCF v2, GPL v3.
- **Simulation:** nutzt [Happy Hare](https://github.com/moggieuk/Happy-Hare), GPL v3. Der Code davon liegt nicht hier.
- **3D-Ansicht der Bauanleitung:** [three.js](https://threejs.org), MIT-Lizenz, liegt in `bauanleitung/three/`.
- Für alles andere ist noch keine Lizenz festgelegt.
