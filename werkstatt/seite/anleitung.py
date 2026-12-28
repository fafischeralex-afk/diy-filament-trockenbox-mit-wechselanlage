"""Words of the building steps: title, screws (blue line), points, warning. The pictures and the 3D view take the parts from bauanleitung/schritte.js, same order."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'modell'))
from masse import *
f = lambda v: f'{v:g}'.replace('.', ',')
hz = [f(DOOR_Z + z) for z in HINGE_Z]
ETAPPEN = [
('Etappe 1: der Schrank', 'Danach hast du ein trockenes Lager mit Licht für 34 Rollen, der Drucker steht obendrauf. Dieser Teil ist vollständig: Maße, Druckdateien und Einkaufsliste gehören zusammen.', [
 ('Bretter prüfen, Kanten aufbügeln', '', [
  'Miss jedes Brett nach und beschrifte es innen: links, rechts, oben, vorn.',
  f'Säg den Streifen auf: Querleiste {BAY} × {RAIL_H} und Sockelleiste {PLINTH_W} × {PLINTH_H}.',
  'Bügle die schwarze Kante auf: beide Seiten und der Boden vorn, die Rückwand links und rechts, die Türen rundum, die Querleiste unten. Die Arbeitsplatte bekommt ihre eigene Kante links und rechts.',
  'Überstand abziehen und die Ecken leicht brechen.'],
  'Beim Sägen und Bohren von Spanplatte absaugen, dazu Staubmaske und Schutzbrille.'),
 ('Seiten bohren', '', [
  f'Miss zuerst deine Rohre. Sie müssen sich durch ein Loch mit {TUBE_HOLE} mm schieben lassen, probier es an einem Reststück.',
  'Leg beide Seiten mit den Innenflächen aufeinander, vorn und unten bündig, und klemm sie fest. Ein Restbrett kommt darunter.',
  f'Bohr durch beide zusammen: A bis F mit {TUBE_HOLE} mm, S1 bis S5 mit 7 mm. S1 bis S5 außen ansenken.',
  f'Zeichne innen die Scharnierplatten an: {PLATE_Y} mm hinter der Vorderkante, Mitte auf {hz[0]}, {hz[1]} und {hz[2]} mm Höhe. Die gedruckte Bohrlehre hält den Abstand.'],
  'Die zwei großen Löcher L1 und L2 links bohrst du erst in Etappe 3. Vorher käme dort nur feuchte Luft herein.'),
 ('Boden und Querleiste einsetzen', '10 Konfirmatschrauben 7 × 50', [
  f'Bohr zuerst das Kabelloch in den Boden: {TUBE_HOLE} mm, {f(GLAND[0] + BAY / 2)} mm von links und {f(GLAND[1] - Y_SIDE)} mm von vorn.',
  f'Stell den Boden zwischen die Seiten auf zwei Klötze von {FLOOR_Z} mm. Vorn und hinten bündig.',
  'Die Querleiste sitzt hochkant ganz vorn und oben bündig.',
  'Bohr durch S1 bis S5 mit 5 mm vor, 35 mm tief in die Kante. Dreh die Schrauben von Hand fest, sonst reißt die Platte.'], ''),
 ('Rückwand aufschrauben', '17 Schrauben 4 × 50', [
  'Leg den Korpus auf die Vorderseite. Die Rückwand liegt oben und seitlich bündig, unten endet sie an der Unterseite vom Boden.',
  'Miss beide Diagonalen. Sind sie gleich, ist der Schrank rechtwinklig. Erst dann schrauben.',
  f'Durch die Rückwand mit 4,5 mm vorbohren, in die Kante mit 3 mm. Alle Löcher liegen {f(T / 2)} mm vom Rand.'], ''),
 ('Netzteil unter den Boden hängen', '4 Schrauben 4 × 16', [
  'Stell den Korpus auf den Kopf und nagle vier Gleiter in die Unterkanten der Seiten. Die vorderen sitzen höchstens 10 mm hinter der Vorderkante, sonst kippt der Schrank leichter.',
  'Kante zwei Bügel aus Stahlblech, 20 mm breit und 1,5 mm dick, gestreckt etwa 220 mm lang. Innen sind sie 85,5 mm weit und 46,3 mm hoch. Miss vorher dein Netzteil nach.',
  f'Schraub das Netzteil hinten links fest. Die Schrauben sitzen {f(Y_BACK - GLAND[1] - 54)} mm vor der Hinterkante vom Boden.'],
  'Das Netzteil bleibt zu und außerhalb vom Schrank. In den Schrank gehen nur 24 Volt.'),
 ('Arbeitsplatte aufsetzen', '6 Winkel mit 24 Schrauben 4 × 16, 2 Schrauben 4 × 70', [
  f'Sie steht links und rechts je {(TOP_W - W) // 2} mm über, vorn {Y_SIDE - Y_TOP} mm. Hinten schließt sie mit der Zimmerwand ab.',
  f'Zwei Winkel je Seite, {TOP_BRACKETS_Y[0] - Y_SIDE} und {TOP_BRACKETS_Y[1] - Y_SIDE} mm hinter der Vorderkante, und zwei an der Rückwand.',
  f'Vorn von unten durch die Querleiste schrauben, {SCREWS_RAIL_TOP[1]} mm links und rechts der Mitte.',
  'Das Loch für den Schlauch kommt erst in Etappe 2.'], ''),
 ('Rohre einschieben', '24 Schrauben 3 × 16', [
  f'Säg sechs Rohre auf {W} mm, entgrate sie und wisch das Öl ab.',
  'Schieb sie von einer Seite durch. Dafür brauchst du dort gut 1 m Platz.',
  'Steck auf jedes Ende eine gedruckte Kappe. Die Kerbe gehört auf die Schweißnaht im Rohr. Zwei Schrauben halten sie an der Seitenwand.'], ''),
 ('Türen vorbereiten', '48 Schrauben 3 × 16', [
  f'Säg die Fenster aus, {WIN_W} × {WIN_H} mm. Seitlich bleiben {BORDER} mm stehen, oben {TOP_BORDER}. Danach die Kante innen aufbügeln.',
  f'Bohr innen je drei Scharniertöpfe: {CUP_D} mm Durchmesser, {f(CUP_DEEP)} mm tief, Mitte {f(CUP_X)} mm vom Rand und {HINGE_Z[0]}, {HINGE_Z[1]} und {HINGE_Z[2]} mm über der Unterkante.',
  'Kleb Dichtband um das Fenster, leg die Scheibe von innen auf und schraub die gedruckten Klemmleisten daneben fest. Schau vorher an der Probe, ob Scheibe und Band in die Stufe passen.',
  'Griffe anschrauben. Die Schlagleiste kommt innen an die rechte Tür und deckt den Spalt zur linken ab, darunter Dichtband.'],
  'Die Töpfe nicht durchbohren: Von 19 mm bleiben nur 6,5 stehen. Stell den Tiefenanschlag an einem Rest ein.'),
 ('Türen einhängen', 'Schrauben liegen bei den Scharnieren', [
  'Kleb das Dichtband rundum auf die Vorderkanten. Es drückt sich von 4 auf etwa 3 mm zusammen.',
  f'Die Scharnierplatten sitzen {PLATE_Y} statt der üblichen 37 mm hinter der Vorderkante, weil die Dichtung die Tür etwas abhält. Bau das zuerst an zwei Reststücken nach und vergleiche es mit dem Blatt zu deinen Scharnieren.',
  'Stell die Türen so ein, dass oben und in der Mitte 4 mm Luft bleiben.',
  'Die linke Tür geht immer zuerst auf.'], 'Häng dich nie an eine offene Tür, solange der Schrank nicht an der Wand fest ist.'),
 ('Strom und Licht anschließen', '', [
  'Steck das Netzteil ein und miss am Stecker: 24 Volt zwischen den Stiften 1 und 4 (plus) und 2 und 3 (minus). Danach ausstecken.',
  'Schneid den Stecker ab. Je zwei Adern gehören zusammen, sie gehen in je eine Klemme und von dort mit 2 × 2,5 mm² durch die gedruckte Tülle nach oben zum Sicherungskasten. Ab hier nimmt der Händler das Netzteil nicht mehr zurück.',
  'Kleb das LED-Band ein: an jeder Seite 414 und 224 mm, unter die Querleiste 840 mm. Schneiden nur an den Markierungen.',
  'Licht und Lüfter bekommen eine Sicherung mit 3 Ampere. Der Dimmer sitzt nur vor dem Licht, der Lüfter läuft immer.'],
  'Alles stromlos anschließen. Prüf plus und minus, bevor du die Sicherung steckst.'),
 ('Trockenmittel und Lüfter einsetzen', '4 Schrauben 3 × 35', [
  'Füll 1,8 kg oranges Silikagel in den gedruckten Kasten und setz den Deckel auf.',
  'Kleb Schaumstoff unter den Lüfter und schraub ihn auf den Deckel. Er bläst nach unten durch das Gel.',
  'Der Kasten steht auf den unteren Rohren, knapp rechts der Mitte. Links davon bleibt Platz für den Trockner.',
  'Wird das Gel blass oder grün, trocknest du es bei 110 bis 120 °C auf dem Backblech und lässt es abkühlen.'], ''),
 ('Festschrauben, beladen, Drucker drauf', 'Dübel und Schrauben für deine Wand', [
  f'Schieb den Schrank an die Wand und richte ihn aus. Schraub die zwei Wandwinkel fest, {WALL_X[1]} mm links und rechts der Mitte. Sie verschwinden hinter dem Drucker.',
  'Setz die Sockelleiste mit den Magneten ein.',
  'Belade von unten nach oben. Oben passen 12 Rollen, in die Mitte 12, unten 5 neben das Trockenmittel und noch einmal 5, solange der Trockner fehlt.',
  'Lies nach einem Tag das Hygrometer ab. Bleibt es über 30 %, sind Dichtung oder Silikagel dran.'],
  'Erst festschrauben, dann beladen. Häng einen Rauchmelder darüber und lass den Drucker nicht unbeaufsichtigt laufen: Spanplatte brennt.')]),
('Etappe 2: der Farbwechsler', 'Der Wechsler ist ein TradRack von Annex Engineering. Druckdateien, Teileliste und die genaue Montage kommen aus dem <a href="https://github.com/Annex-Engineering/TradRack" target="_blank" rel="noopener">Originalprojekt</a>, hier siehst du, wie er in deinen Schrank kommt. Die Gestelle der Aufwickler sind als Modell fertig, die Druckdateien dafür zeichne ich erst nach deiner Testspur.', [
 ('Einen Aufwickler bauen', '', [
  'Er klemmt auf den zwei oberen Rohren. Die Rolle liegt auf der Trommel hinten und der Laufrolle vorn.',
  'Schiebt der Wechsler Filament zurück, dreht es über ein Rad mit Freilauf die Trommel, und die Rolle wickelt auf. Einen Motor braucht er nicht.',
  'Es passen Rollen mit 110 bis 205 mm Durchmesser und bis 73 mm Breite.'],
  'Bau zuerst nur einen. Erst wenn er sauber aufwickelt, lohnen sich die anderen elf.'),
 ('Träger und Schiene einbauen', '', [
  f'Säg das Aluprofil auf {BAY} mm. Es sitzt mit zwei Winkeln zwischen den Seiten.',
  f'Die Achse der Spuren liegt {ZL} mm über dem Fußboden und {YC - Y_SIDE} mm hinter der Vorderkante der Seiten.',
  'Schraub die Linearschiene mit Nutensteinen auf und richte sie gerade aus, bis der Wagen überall leicht läuft.'], ''),
 ('Schlitten zusammenbauen', '', [
  'Motor, Zahnräder und Servo kommen an den Schlitten. Halte dich an die Anleitung von TradRack.',
  'Das Servo drückt das Filament an das Zahnrad, der Motor schiebt es.'],
  'Begrenze den Strom vom Antriebsmotor. Mit voller Kraft zieht er eine Rolle vom Aufwickler.'),
 ('Riemen und Fahrmotor', '', [
  'Links sitzt der Motor, rechts die Umlenkung. Der Riemen läuft über den ganzen Träger, auch für die späteren Spuren.',
  'Schieb den Schlitten von Hand einmal ganz durch. Er darf nirgends klemmen.'], ''),
 ('Eine Spur testen, dann zwölf', '', [
  'Bau zuerst nur Spur 1 ein und schließ sie mit einem Schlauch an.',
  'Forme je Material 50-mal eine Spitze. Sie muss durch ein Loch von 1,85 mm passen.',
  'Lass danach 500 Wechsel laufen. Erst wenn das ohne Halt klappt, druckst du die anderen elf Spuren.',
  'Alle Spuren sitzen 17 mm auseinander. Rechts bleibt Platz für 13 bis 24.'],
  'Diese Probe entscheidet, ob sich der Rest lohnt. Saubere Filamentspitzen sind das größte offene Risiko.'),
 ('Die restlichen Aufwickler', '', [
  'Zwölf Stück sitzen im Abstand von 77 mm auf den Rohren.',
  'Rechne grob mit 60 bis 150 Stunden Druckzeit und 1,6 bis 2,3 kg Filament für alle zusammen.'], ''),
 ('Schläuche verlegen', '', [
  'Je Rolle ein PTFE-Schlauch vom Aufwickler zur Spur, 40 bis 68 cm lang, zusammen 6,3 m.',
  'Schneid sie rechtwinklig ab und steck sie ganz in die Anschlüsse.',
  'Keine engen Bögen, sonst muss der Motor gegen die Reibung schieben.'], ''),
 ('Steuerung, Anzeige und Auslass', '', [
  'Steuerplatine und Raspberry Pi sitzen oben links im gedruckten Gehäuse, eigene Sicherung mit 5 Ampere.',
  f'Stell den Drucker auf und bohr dann das Loch für Schlauch und USB-Kabel in die Arbeitsplatte: 35 mm, {f(TOP_W / 2 - OUTLET[0])} mm von rechts und {f(OUTLET[1] - Y_TOP)} mm von vorn.',
  'Am Druckkopf braucht es einen Filamentsensor. Der Schlauch wird nur gesteckt, damit nichts abreißt.',
  'Kontakte an den Türen halten den Schlitten an, sobald du öffnest.'], '')]),
('Etappe 3: der Trockner', 'Ein kleiner gedämmter Kasten unten links trocknet fünf Rollen auf einmal. Schaltplan und Programm für die Heizung sind noch nicht fertig. Bau ihn erst, wenn der Wechsler läuft und ich dir beides gegeben habe.', [
 ('Dämmkasten einsetzen', '', [
  'Schneid aus der Dämmplatte: Boden und Decke je 430 × 334 mm, zwei Seiten 334 × 242, Rückwand 390 × 242 und den Deckel 424 × 256. Alles passt auf eine Platte 1200 × 600.',
  'Zieh die zwei unteren Rohre heraus, stell den Kasten hinein und schieb sie wieder durch.',
  'Die Fugen mit Alu-Klebeband schließen.'], ''),
 ('Heizung und Hitzeschild', '', [
  'Kante das Hitzeschild aus Blech, 350 mm breit, 87 tief und 207 hoch, mit 10 mm Luft zur Dämmung.',
  'Heizer und zwei Lüfter sitzen im Blechkasten davor. Die Luft strömt von unten nach oben.',
  'Zwei Abschalter liegen hintereinander in der Heizleitung: der Bimetallschalter in der Luft und die Thermosicherung am Gehäuse. Beide arbeiten ohne die Steuerung.'],
  'Die Dämmplatte hält auf Dauer nur etwa 90 °C aus. Ohne beide Abschalter bleibt die Heizung aus.'),
 ('Abluft durch die Wand', '', [
  f'Bohr jetzt L1 und L2 in die linke Seite: 35 mm, {VENTS_Y - Y_SIDE} mm hinter der Vorderkante, {VENTS_Z[0]} und {VENTS_Z[1]} mm hoch.',
  'Steck die gedruckten Rohre hinein. Feuchte Luft geht so ins Zimmer und nicht in den Schrank.',
  'Lass links vom Schrank 100 mm frei.'], ''),
 ('Probelauf und erstes Trocknen', '', [
  'Zieh den Lüfter ab und schalte die Heizung ein. Der Bimetallschalter soll sie jetzt ausschalten.',
  'Miss dabei die Temperatur am Gehäuse. Daraus ergibt sich der richtige Wert für die Thermosicherung.',
  'Danach trocknest du fünf Rollen bei etwa 60 °C im Kasten, PLA nur bei 45 bis 50 °C.'],
  'Bleib beim Probelauf und beim ersten Trocknen dabei. Der Rauchmelder hängt darüber.')])]
