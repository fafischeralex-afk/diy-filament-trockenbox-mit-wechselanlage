"""Words of the building steps: title, screws (blue line), points, warning. The pictures and the 3D view take the parts from bauanleitung/schritte.js, same order."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'modell'))
from masse import *
f = lambda v: f'{v:g}'.replace('.', ',')
hz = [f(DOOR_Z + z) for z in HINGE_Z]
ETAPPEN = [
('Etappe 1: der Schrank', 'Danach hast du ein dichtes Lager mit Licht für 34 Rollen, der Drucker steht obendrauf. Maße, Druckdateien und Einkaufsliste dafür stehen alle auf dieser Seite.', [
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
  'Die großen Löcher bohrst du erst später, sonst kommt dort feuchte Luft herein: H1 und H2 rechts in Schritt 11, L1 und L2 links in Etappe 3.'),
 ('Boden und Querleiste einsetzen', '10 Konfirmatschrauben 7 × 50', [
  f'Bohr zuerst das Kabelloch in den Boden: {TUBE_HOLE} mm, {f(GLAND[0] + BAY / 2)} mm von links und {f(GLAND[1] - Y_SIDE)} mm von vorn.',
  f'Stell den Boden zwischen die Seiten auf zwei Klötze von {FLOOR_Z} mm. Vorn und hinten bündig.',
  'Die Querleiste sitzt hochkant ganz vorn und oben bündig.',
  'Bohr durch S1 bis S5 mit 5 mm vor, 35 mm tief in die Kante. Dreh die Schrauben von Hand fest, sonst reißt die Platte.'], ''),
 ('Rückwand aufschrauben', '17 Schrauben 4 × 50', [
  'Leg den Korpus auf die Vorderseite. Die Rückwand liegt oben und seitlich bündig, unten endet sie an der Unterseite vom Boden.',
  'Miss beide Diagonalen. Sind sie gleich, ist der Schrank rechtwinklig. Erst dann schrauben.',
  f'Durch die Rückwand mit 4,5 mm vorbohren, in die Kante mit 3 mm. Alle Löcher liegen {f(T / 2)} mm vom Rand.'], ''),
 ('Netzteil und Kabel unter den Boden', '4 Schrauben 4 × 16', [
  'Stell den Korpus zu zweit auf den Kopf und nagle vier Gleiter in die Unterkanten der Seiten. Die vorderen sitzen höchstens 10 mm hinter der Vorderkante, sonst kippt der Schrank leichter.',
  f'Schraub zwei Magnetschnäpper für die Sockelleiste unter den Boden, {PLINTH_CATCH_X} mm links und rechts der Mitte und {PLINTH_Y + T + PLATE_T - Y_SIDE} mm hinter der Vorderkante der Seiten.',
  'Steck das Netzteil ein und miss am Stecker: 24 Volt zwischen den Stiften 1 und 4 (plus) und 2 und 3 (minus). Zieh es wieder heraus und schneid dann erst den Stecker ab.',
  'Such mit dem Durchgangsprüfer am abgeschnittenen Stecker, welche Ader zu welchem Stift gehört. Zwei sind plus, zwei minus, jedes Paar kommt in eine Klemme. Von dort geht das Kabel mit 2 × 2,5 mm² durch die gedruckte Tülle nach innen, ein Kabelbinder am Hals hält es fest.',
  'Kante zwei Bügel aus Bandstahl, 20 mm breit und 1,5 mm dick, gestreckt etwa 220 mm lang. Innen sind sie 85,5 mm weit und 46,3 mm hoch. Miss vorher dein Netzteil nach.',
  f'Schraub das Netzteil hinten links fest. Die Schrauben sitzen {f(Y_BACK - GLAND[1] - 54)} mm vor der Hinterkante vom Boden.'],
  'Das Netzteil bleibt zu und außerhalb vom Schrank. Sein Stromkabel steckst du erst ein, wenn innen alles angeschlossen ist. Mit dem Schnitt verlierst du Rückgabe und Garantie.'),
 ('Arbeitsplatte aufsetzen', '6 Winkel mit 24 Schrauben 4 × 16, 2 Schrauben 4 × 70', [
  f'Sie steht links und rechts je {(TOP_W - W) // 2} mm über, vorn {Y_SIDE - Y_TOP} mm. Hinten schließt sie mit der Zimmerwand ab.',
  f'Zwei Winkel je Seite, {TOP_BRACKETS_Y[0] - Y_SIDE} und {TOP_BRACKETS_Y[1] - Y_SIDE} mm hinter der Vorderkante, und zwei an der Rückwand.',
  f'Vorn von unten durch die Querleiste schrauben, {SCREWS_RAIL_TOP[1]} mm links und rechts der Mitte.',
  'Das Loch für den Schlauch kommt erst in Etappe 2.'], ''),
 ('Rohre einschieben', '24 Schrauben 3 × 16', [
  f'Säg sechs Rohre auf {W} mm, entgrate sie und wisch das Öl ab.',
  'Schieb sie von einer Seite durch. Dafür brauchst du dort gut 1 m Platz.',
  'Steck auf jedes Ende eine gedruckte Kappe. Die Kerbe gehört auf die Schweißnaht im Rohr. Zwei Schrauben halten sie an der Seitenwand.'], ''),
 ('Türen vorbereiten', '53 Schrauben 3 × 16', [
  f'Säg die Fenster aus, {WIN_W} × {WIN_H} mm. Seitlich bleiben {BORDER} mm stehen, oben {TOP_BORDER}. Danach die Kante innen aufbügeln.',
  f'Bohr innen je drei Scharniertöpfe: {CUP_D} mm Durchmesser, {f(CUP_DEEP)} mm tief, Mitte {f(CUP_X)} mm vom Rand und {HINGE_Z[0]}, {HINGE_Z[1]} und {HINGE_Z[2]} mm über der Unterkante.',
  'Kleb das 2-mm-Band um das Fenster, leg die Scheibe von innen auf und schraub die gedruckten Klemmleisten daneben fest. Schau vorher an der Probe, ob Scheibe und Band in die Stufe passen.',
  f'Bohr die Griffe mit 4,5 mm, {HANDLE_X} mm vom freien Rand, {HANDLE_Z - HANDLE_L // 2} und {HANDLE_Z + HANDLE_L // 2} mm über der Unterkante.',
  f'Die Schlagleiste kommt mit fünf Schrauben innen an die rechte Tür, {FLOOR_TOP + 3 - DOOR_Z} mm über der Unterkante. {STRIP_ON} mm liegen auf, der Rest deckt den Spalt zur linken Tür ab. Kleb vorher zwei Streifen 2-mm-Band darauf, einen für jede Tür.'],
  'Die Töpfe nicht durchbohren: Von 19 mm bleiben nur 6,5 stehen. Stell den Tiefenanschlag an einem Rest ein.'),
 ('Türen einhängen', 'Schrauben liegen bei den Scharnieren', [
  'Kleb das P-Profil rundum auf die Vorderkanten. Zwischen Tür und Schrank sollen davon 3 mm bleiben.',
  f'Die Scharnierplatten sitzen {PLATE_Y} statt der üblichen 37 mm hinter der Vorderkante, weil die Dichtung die Tür etwas abhält. Bau das zuerst an zwei Reststücken nach und vergleiche es mit dem Blatt zu deinen Scharnieren.',
  f'Schraub je Tür zwei Magnetschnäpper an, einen auf den Boden und einen unter die Querleiste, {CATCH_X} mm neben der Mitte. Sie ziehen die Türen an die Dichtung, die Scharniere allein sind dafür wohl zu schwach.',
  'Stell die Türen so ein, dass oben und in der Mitte 4 mm Luft bleiben. Klemm dann rundum einen Papierstreifen ein: Rutscht er ohne Widerstand heraus, stell dort nach.',
  'Die linke Tür geht immer zuerst auf.'], 'Häng dich nie an eine offene Tür.'),
 ('Strom und Licht anschließen', '', [
  'Schraub den Sicherungskasten innen an die linke Seite, 180 bis 236 mm hinter der Vorderkante und 880 bis 962 mm über dem Fußboden. Der Dimmer passt direkt dahinter.',
  'Führ das dicke Kabel hinten an der Seite hoch. Auf die Enden am Kasten kommen Kabelschuhe, schau vorher nach der Größe seiner Schrauben.',
  'Kleb das LED-Band ein: an jeder Seite 414 und 224 mm, dazu 840 mm hinter der Querleiste unter die Arbeitsplatte. Schneiden nur an den Markierungen, die Stücke verbindest du mit Steckverbindern und Kabel.',
  'Das Licht bekommt eine Sicherung mit 3 Ampere, davor sitzt der Dimmer.'],
  'Alles stromlos anschließen. Prüf plus und minus, bevor du die Sicherung steckst.'),
 ('Luft trocken halten', '', [
  f'Bohr zwei Löcher in die rechte Seite, H1 und H2: 35 mm, {AIR_Y - Y_SIDE} mm hinter der Vorderkante, {AIR_Z[0]} und {AIR_Z[1]} mm hoch. Streich die Schnittkanten mit Klarlack, damit die Platte dort keine Feuchte aufnimmt.',
  'Schraub außen zwei gedruckte Schlauchstutzen darauf, mit einem Ring aus 2-mm-Band darunter. Innen sitzt vor H2 der kleine Lüfter und bläst nach außen. Er hängt an der 3-A-Sicherung vom Licht, aber vor dem Dimmer, und läuft immer.',
  f'Stell das Trockengerät rechts daneben, {AIR_GAP // 10} cm vom Schrank und 6 cm von der Wand. Es steckt in einer eigenen Steckdose und bläst seinen Dampf ins Zimmer.',
  'Bohr das Gerät noch nicht an. Mach zuerst den Versuch: Tür auf, die Öffnung mit Pappe und Klebeband dicht machen und beide Schläuche durch die Pappe stecken.',
  'Lass das eine Woche laufen, die Schranktüren bleiben zu. Zeigt das Hygrometer im Schrank danach unter 30 %, bleibt das Gerät. Fällt der Wert noch, warte weiter, denn auch die Platten geben Feuchte ab. Bleibt er darüber stehen, geht das Gerät zurück. Behalte die Rückgabefrist im Auge.',
  'Schick mir dann Fotos vom Gerät mit Lineal, innen, seitlich und hinten. Danach sage ich dir, wo die zwei Löcher hinkommen.'],
  'Im Gerät sitzen 230 Volt und eine Heizung. Zieh vor dem Bohren den Stecker und bohr nur dort, wo du die Rückseite siehst. Danach ist die Rückgabe weg, wahrscheinlich auch die Garantie.'),
 ('Festschrauben, beladen, Drucker drauf', '8 Schrauben 5 × 30, dazu Dübel und Schrauben für deine Wand', [
  f'Leer wiegt der Schrank gut 70 kg: Schieb ihn zu zweit an die Wand und richte ihn aus. Schraub die zwei Wandwinkel erst auf die Arbeitsplatte, {WALL_X[1]} mm links und rechts der Mitte, dann an die Wand. Sie verschwinden hinter dem Drucker.',
  f'Schraub die Gegenplatten an die Sockelleiste und setz sie ein, {PLINTH_Y - Y_SIDE} mm hinter der Vorderkante der Seiten.',
  'Belade von unten nach oben. Oben passen 12 Rollen, in die Mitte 12, unten 5 rechts und noch einmal 5 links, solange der Trockner fehlt.',
  'Schreib eine Woche lang auf, was die Hygrometer oben und unten zeigen, einmal mit und einmal ohne Trockengerät. Daran siehst du, wie dicht der Schrank ist.'],
  'Erst festschrauben, dann beladen. Häng einen Rauchmelder darüber und lass den Drucker nicht unbeaufsichtigt laufen: Spanplatte brennt.')]),
('Etappe 2: der Farbwechsler', 'Der Wechsler ist ein TradRack von Annex Engineering. Druckdateien, Teileliste und die genaue Montage kommen aus dem <a href="https://github.com/Annex-Engineering/TradRack" target="_blank" rel="noopener">Originalprojekt</a>, hier siehst du, wie er in deinen Schrank kommt. Aufwickler und Gehäuse der Steuerung sind als Modell fertig, die Druckdateien dafür zeichne ich erst, wenn deine Testspur läuft.', [
 ('Einen Aufwickler bauen', '', [
  'Er klemmt auf den zwei oberen Rohren. Die Rolle liegt auf der Trommel hinten und der Laufrolle vorn.',
  'Schiebt der Wechsler Filament zurück, dreht es über ein Rad mit Freilauf die Trommel, und die Rolle wickelt auf. Einen Motor braucht er nicht.',
  'Es passen Rollen mit 110 bis 205 mm Durchmesser und bis 73 mm Breite.'],
  'Bau zuerst nur einen. Erst wenn er sauber aufwickelt, lohnen sich die anderen 23.'),
 ('Träger und Schiene einbauen', '', [
  f'Säg das Aluprofil auf {BAY} mm. Es sitzt mit zwei Winkeln zwischen den Seiten.',
  f'Die Achse der Spuren liegt {ZL} mm über dem Fußboden und {YC - Y_SIDE} mm hinter der Vorderkante der Seiten.',
  'Schraub die Linearschiene mit Nutensteinen auf und richte sie gerade aus, bis der Wagen überall leicht läuft.'], ''),
 ('Schlitten zusammenbauen', '', [
  'Motor, Zahnräder und Servo kommen an den Schlitten. Halte dich an die Anleitung von TradRack.',
  'Das Servo drückt das Filament an das Zahnrad, der Motor schiebt es.'],
  'Begrenze den Strom vom Antriebsmotor. Mit voller Kraft zieht er eine Rolle vom Aufwickler.'),
 ('Riemen und Fahrmotor', '', [
  'Links sitzt der Motor, rechts die Umlenkung. Der Riemen läuft über den ganzen Träger, also über alle 24 Spuren.',
  'Schieb den Schlitten von Hand einmal ganz durch. Er darf nirgends klemmen.'], ''),
 ('Eine Spur testen, dann alle 24', '', [
  'Bau zuerst nur Spur 1 ein und schließ sie mit einem Schlauch an.',
  'Forme je Material 50-mal eine Spitze. Sie muss durch ein Loch von 1,85 mm passen.',
  'Lass danach 500 Wechsel laufen. Erst wenn das ohne Halt klappt, druckst du die anderen 23 Spuren.',
  'Alle Spuren sitzen 17 mm auseinander. 1 bis 12 gehören zur oberen Reihe, 13 bis 24 zur mittleren.'],
  'Diese Probe entscheidet, ob sich der Rest lohnt. Saubere Filamentspitzen sind das größte offene Risiko.'),
 ('Die restlichen Aufwickler', '', [
  'Elf kommen noch in die obere Reihe und zwölf in die mittlere, im Abstand von 77 mm.',
  'Fang mit der mittleren Reihe an, solange du von oben gut herankommst.',
  'Rechne grob mit 120 bis 300 Stunden Druckzeit und 3,2 bis 4,6 kg Filament für alle 24. Jede fertige Spur kannst du schon benutzen.'], ''),
 ('Schläuche verlegen', '', [
  'Je Rolle ein PTFE-Schlauch vom Aufwickler zur Spur, 40 bis 101 cm lang, zusammen 16,5 m.',
  'Die Schläuche der mittleren Reihe laufen hinter denen der oberen nach oben. Verleg sie deshalb zuerst.',
  'Schneid sie rechtwinklig ab und steck sie ganz in die Anschlüsse.',
  'Keine engen Bögen, sonst muss der Motor gegen die Reibung schieben.'], ''),
 ('Steuerung, Anzeige und Auslass', '', [
  'Steuerplatine und Raspberry Pi sitzen oben links im gedruckten Gehäuse, eigene Sicherung mit 5 Ampere.',
  f'Stell den Drucker auf und bohr dann das Loch für Schlauch und USB-Kabel in die Arbeitsplatte: 35 mm, {f(TOP_W / 2 - OUTLET[0])} mm von rechts und {f(OUTLET[1] - Y_TOP)} mm von vorn.',
  'Am Druckkopf braucht es einen Filamentsensor. Der Schlauch wird nur gesteckt, damit nichts abreißt.',
  'Kontakte an den Türen halten den Schlitten an, sobald du öffnest.'], '')]),
('Etappe 3: der Trockner', 'Ein kleiner gedämmter Kasten unten links trocknet fünf Rollen auf einmal. Schaltplan, Programm und Druckdateien dafür sind noch nicht fertig. Bau ihn erst, wenn der Wechsler läuft und ich dir alles gegeben habe.', [
 ('Abluft durch die Wand', '', [
  f'Bohr jetzt L1 und L2 in die linke Seite: 35 mm, {VENTS_Y - Y_SIDE} mm hinter der Vorderkante, {VENTS_Z[0]} und {VENTS_Z[1]} mm hoch.',
  'Steck die gedruckten Rohre hinein. Feuchte Luft geht so ins Zimmer und nicht in den Schrank.',
  'Lass links vom Schrank 100 mm frei.'], ''),
 ('Dämmkasten einsetzen', '', [
  'Schneid aus der Dämmplatte: Boden und Decke je 430 × 334 mm, zwei Seiten 334 × 242, Rückwand 390 × 242 und den Deckel 424 × 256. Alles passt auf eine Platte 1200 × 600.',
  f'Zieh die zwei unteren Rohre heraus. Halt die Seiten vom Kasten an und zeichne die Löcher an: beide für die Rohre mit {TUBE_HOLE} mm, die linke dazu für die Abluft mit 35 mm.',
  'Stell den Kasten hinein, schieb die Rohre wieder durch und schließ die Fugen mit Alu-Klebeband.'], ''),
 ('Heizung und Hitzeschild', '', [
  'Kante das Hitzeschild aus Blech, 350 mm breit, 87 tief und 207 hoch, mit 10 mm Luft zur Dämmung.',
  'Heizer und zwei Lüfter sitzen im Blechkasten davor. Die Luft strömt von unten nach oben.',
  'Zwei Abschalter liegen hintereinander in der Heizleitung: der Bimetallschalter in der Luft und die Thermosicherung am Gehäuse. Beide arbeiten ohne die Steuerung.'],
  'Die Dämmplatte hält auf Dauer nur etwa 90 °C aus. Ohne beide Abschalter bleibt die Heizung aus.'),
 ('Probelauf und erstes Trocknen', '', [
  'Zieh den Lüfter ab und schalte die Heizung ein. Der Bimetallschalter soll sie jetzt ausschalten.',
  'Miss dabei die Temperatur am Gehäuse. Daraus ergibt sich der richtige Wert für die Thermosicherung.',
  'Danach trocknest du fünf Rollen bei etwa 60 °C im Kasten, PLA nur bei 45 bis 50 °C.'],
  'Bleib beim Probelauf und beim ersten Trocknen dabei. Der Rauchmelder hängt darüber.')])]
