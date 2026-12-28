# Zuschnittliste und Bohrplan

Alles in Millimetern. Fertig ist der Schrank 1000 breit, 600 tief und 1050 hoch, der Drucker steht obendrauf. Das ist ein Entwurf, gebaut hat ihn noch niemand: Lass bitte jemanden vom Fach draufschauen, bevor du ihn benutzt.

## Vor dem Bestellen

- **Drucker messen:** Bett ganz nach hinten und ganz nach vorn schieben. Von der hintersten bis zur vordersten Stelle, mit Kabeln, müssen es unter 600 sein.
- **Plattendicke:** Die Maße gelten nur für 19 mm. Bei 18 mm sag mir Bescheid, dann rechne ich um.
- **Standort:** links 100 Luft lassen, dort atmet der Trockner. Rechts etwa 600 für das Trockengerät. Die Rohre schiebst du von der Seite ein, dafür brauchst du einmal gut 1 m Platz.

## Für die Säge im Baumarkt

Beschichtete Spanplatte 19 mm, zum Beispiel schwarz, zusammen 3,51 m². Dazu ein Stück Küchenarbeitsplatte.

| Teil | Stück | Maß | Dicke | Kante aufbügeln | Hinweis |
|---|---|---|---|---|---|
| Seite | 2 | 1012 × 530 | 19 | 1 × 1012 vorn | links und rechts, stehen auf dem Boden |
| Boden | 1 | 934 × 530 | 19 | 1 × 934 vorn | zwischen den Seiten |
| Rückwand | 1 | 972 × 952 | 19 | 2 × 952 seitlich | wird hinten aufgeschraubt |
| Tür | 2 | 946 × 483 | 19 | rundum und im Fenster | das Fenster schneidest du danach selbst aus |
| Streifen für zwei Leisten | 1 | 934 × 115 | 19 | 1 × 934 an der Querleiste | trennst du selbst auf, die meisten Märkte sägen nichts unter 100 Breite |
| Arbeitsplatte | 1 | 1000 × 600 | 38 | 2 × 600 seitlich | 60 cm ist die normale Tiefe, nur auf 1 m kürzen lassen |

Dünne Kante (unter 0,5 mm) musst du nicht abziehen. Du brauchst etwa 16 m in 22 mm Breite für die Spanplatten, die Kante der Arbeitsplatte gibt es passend dazu.

## Selbst zusägen

| Teil | Stück | Maß | Material |
|---|---|---|---|
| Querleiste oben | 1 | 934 × 50 | aus dem Streifen, Kante unten |
| Sockelleiste | 1 | 932 × 58 | aus dem Streifen, 2 kürzer, damit sie sich abnehmen lässt |
| Tragrohr | 6 | 972 lang | Stahlrohr 21,3 × 2,65 (halbes Zoll), als 1-m-Stücke kaufen |
| Scheibe | 2 | 373 × 563 | Polycarbonat klar, 4 dick |
| Schlagleiste | 1 | 877 lang | Aluminium 40 × 2 |

Die Klemmleisten für die Scheiben kommen aus dem 3D-Drucker, die Dateien liegen in `3d_modell/druckteile`.

## Seiten bohren

![Bohrplan der Seiten](bilder/bohrplan_seite.svg)

Gezeichnet ist die linke Seite von innen, das ist zugleich die rechte von außen. Beide Seiten mit den Innenflächen aufeinanderlegen, Vorder- und Unterkanten bündig, festklemmen und zusammen durchbohren, dann fluchten die Rohre. Ein Restbrett darunter verhindert Ausrisse. L1 und L2 kommen nur in die linke Seite, und erst dann, wenn du den Trockner einbaust: Vorher wären es zwei offene Löcher. H1 und H2 kommen nur in die rechte Seite, wenn das Trockengerät da ist. Miss vorher den Außendurchmesser deiner Rohre: Sie müssen sich durch 22 schieben lassen.

| Loch | Durchmesser | von der Vorderkante | von unten | wo | wofür |
|---|---|---|---|---|---|
| A | 22 | 80 | 120 | beide Seiten | Tragrohr |
| B | 22 | 164 | 120 | beide Seiten | Tragrohr |
| C | 22 | 80 | 374 | beide Seiten | Tragrohr |
| D | 22 | 164 | 374 | beide Seiten | Tragrohr |
| E | 22 | 80 | 646 | beide Seiten | Tragrohr |
| F | 22 | 164 | 646 | beide Seiten | Tragrohr |
| S1 | 7 | 50 | 69,5 | beide Seiten | Schraube in den Boden |
| S2 | 7 | 180 | 69,5 | beide Seiten | Schraube in den Boden |
| S3 | 7 | 310 | 69,5 | beide Seiten | Schraube in den Boden |
| S4 | 7 | 430 | 69,5 | beide Seiten | Schraube in den Boden |
| S5 | 7 | 9,5 | 987 | beide Seiten | Schraube in die Querleiste |
| L1 | 35 | 296 | 152 | nur links | Luft für den Trockner |
| L2 | 35 | 296 | 292 | nur links | Luft für den Trockner |
| H1 | 35 | 376 | 150 | nur rechts | Schlauch zum Trockengerät |
| H2 | 35 | 376 | 420 | nur rechts | Schlauch zum Trockengerät |

## Türen

![Bohrplan der linken Tür](bilder/bohrplan_tuer.svg)

Gezeichnet ist die linke Tür von vorn, die rechte ist gespiegelt.

- **Fenster:** 353 × 543 aussägen. Die Scheibe liegt innen 10 auf dem Rand, die Klemmleisten schraubst du daneben fest. Fräsen musst du nichts.
- **Scharniere (blau):** innen 35 Durchmesser und 12,5 tief, nicht durchbohren.
- **Scharnierplatten an den Seiten:** 34 hinter der Vorderkante, Mitte auf 152, 638 und 934 über dem Fußboden, je zwei Schrauben mit 32 Abstand. Üblich sind 37, hier hält die Dichtung die Tür aber 3 mm ab. Bau das zuerst an zwei Reststücken nach und vergleiche es mit dem Blatt, das den Scharnieren beiliegt.
- **Griff:** zwei Löcher 4,5 mit 160 Abstand, 30 vom freien Rand, 560 und 720 über der Türunterkante.
- **Schlagleiste:** innen an der rechten Tür, 20 über der Türunterkante. 23 liegen auf der Tür, der Rest steht zur linken über. Fünf Schrauben 3 × 16.
- **Magnetschnäpper:** je Tür einer auf dem Boden und einer unter der Querleiste, 72 neben der Mitte vom Schrank.

## Arbeitsplatte und Boden

![Bohrung in der Arbeitsplatte](bilder/bohrplan_arbeitsplatte.svg)

- **Arbeitsplatte:** ein Loch mit 35 für Schlauch und USB-Kabel, 130 von rechts und 118 von vorn. **Erst bohren, wenn der Wechsler eingebaut wird und der Drucker oben steht.** Sitzt der Anschluss für das Filament links, bohrst du es spiegelverkehrt links.
- **Boden:** ein Loch mit 22 für das 24-Volt-Kabel, 27 von links und 465 von vorn.

## Zusammenschrauben

Spanplatte reißt ohne Vorbohren. Die Schrauben sind im 3D-Modell in voller Länge geprüft, sie treffen weder Rohre noch Kabel.

| Verbindung | Schrauben | Vorbohren | Lage |
|---|---|---|---|
| Seiten an Boden und Querleiste | 10 Konfirmat 7 × 50 | 7 durch die Seite und außen ansenken, 5 in die Kante, 35 tief | S1 bis S5 |
| Rückwand an die Seiten | 12 Stück 4 × 50 | 4,5 durch die Rückwand, 3 in die Kante | 9,5 vom Seitenrand, 40, 214, 389, 563, 738 und 912 über der Unterkante |
| Rückwand an den Boden | 5 Stück 4 × 50 | wie oben | 9,5 über der Unterkante: Mitte, 185 und 370 nach links und rechts |
| Querleiste an die Arbeitsplatte | 2 Stück 4 × 70 von unten | 4,5 durch die Leiste | 250 links und rechts der Mitte |
| Möbelwinkel unter der Arbeitsplatte | 6 Winkel 30 × 30 | 2 | je Seite 91 und 496 hinter der Vorderkante, hinten 250 links und rechts der Mitte |
| Wandwinkel auf der Arbeitsplatte | 2 Winkel 60 × 60 × 60, 3 dick, mit 8 Stück 5 × 30 | 3 | 330 links und rechts der Mitte, Dübel passend zur Wand |

- **Gleiter** ganz nach vorn setzen, höchstens 10 hinter die Vorderkante, sonst kippt der Schrank leichter.
- **Sockelleiste:** 40 hinter der Vorderkante der Seiten. Sie hält mit zwei Magnetschnäppern unter dem Boden, 300 links und rechts der Mitte, dahinter liegt das Netzteil.
- **Große Bohrer:** nur zwei, Forstner 22 und Forstner 35.
