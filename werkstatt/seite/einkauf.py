"""Shopping list of the page: shops with their items. An item is name, link, price in euro, whether the price was seen in a shop, note.
Prices were seen on 28 December 2026 in search results; the others are estimates."""
STAND = '28. Dezember 2026'
G, S = True, False      # gesehen, geschätzt
E1 = [
 ('Baumarkt', 0, 'Sägen lassen und mitnehmen. Was der Markt für Schnitte nimmt, kommt noch dazu.', [
  ('2 Spanplatten schwarz, 19 mm, 2650 × 1032 mm', 'https://www.hornbach.de/conf/spanplatte-schwarz-190pe-2650x1032x19-mm-zuschnitt-online-reservierbar/5691782/', 131.00, G, 'Hornbach. Alle Teile passen auf zwei Platten. Nach Fläche wären es 3,51 m² oder 84 € plus Zuschlag, frag nach dem günstigeren Weg.'),
  ('Küchenarbeitsplatte Eiche, 38 mm, 60 cm tief, 1 m', 'https://www.obi.de/p/2474989/kaindl-arbeitsplatte-chalet-eiche-60-cm-x-3-8-cm-meterware', 44.99, G, 'OBI, Meterware. Jedes andere Dekor geht genauso.'),
  ('Kante passend zur Arbeitsplatte, 2 × 60 cm', None, 10.00, S, 'liegt im Regal neben der Platte'),
  ('2 Bügelgriffe schwarz, 160 mm Lochabstand', 'https://www.hornbach.de/p/moebelgriff-schrankgriff-buegelgriff-923-schwarz-160-mm/12805378/', 6.98, G, 'Hornbach, 3,49 € je Stück'),
  ('Spanplattenschrauben, Sortiment', 'https://www.hornbach.de/p/spanplattenschrauben-sortiment-jd79-galv-gelb-verzinkt-1145-tlg/3843321/', 13.95, G, 'Du brauchst 17 × 4×50, 2 × 4×70, 28 × 4×16, 89 × 3×16 und 8 × 5×30. Schau, ob alle Größen drin sind.'),
  ('Möbelwinkel 30 × 30 mm, 20 Stück', 'https://www.hornbach.de/p/stuhlwinkel-verzinkt-30x30x15-mm/6827593/', 4.40, G, 'Hornbach, 6 nötig'),
  ('2 Winkelverbinder 60 × 60 × 60 mm', 'https://www.obi.de/p/6426316/winkelverbinder-verzinkt-60-mm-x-60-mm-x-60-mm', 2.98, G, 'OBI, für die Wand. Gerechnet ist mit 3 mm Dicke, miss nach.'),
  ('Dübel und Schrauben für deine Wand', None, 5.00, S, 'je Winkel zwei, passend zu Beton, Ziegel oder Gipskarton'),
  ('2 × 4 Magnetschnäpper, 4 kg', 'https://www.obi.de/moebelausstattung/hettich-magnetschnaepper-4-kg-platte-starr-braun-4-stueck/p/3789906', 8.58, G, 'OBI. 4 ziehen die Türen an die Dichtung, 2 halten die Sockelleiste.'),
  ('Kunststoffgleiter mit Nagel, 20 mm, 16 Stück', 'https://www.hornbach.at/p/tarrox-kunststoffgleiter-mit-nagel-o-20-mm-16-stueck/6163622/', 3.30, G, 'Hornbach, 4 nötig'),
  ('Vorlegeband 9 × 2 mm, 10 m, schwarz', 'http://bondic.bauhaus.info/fensterdichtungen/primo-vorlegeband/p/30456053', 7.95, G, 'Bauhaus. Das 2-mm-Band für Scheiben und Schlagleiste, knapp 6 m nötig.'),
  ('Bandstahl 20 × 1,5 mm, 1 m', None, 4.00, S, 'für die zwei Bügel am Netzteil. Ein Rest Stahlblech geht auch.'),
  ('Kabelschuhe, Sortiment', 'https://www.hornbach.de/s/Kabelschuhe', 14.49, G, 'Hornbach, 300 Teile. Ringe passend zu den Schrauben vom Sicherungskasten, für 0,75 bis 2,5 mm².'),
  ('Kabelbinder', None, 3.00, S, ''),
  ('Rauchmelder mit 10-Jahres-Batterie', 'https://www.hornbach.de/p/rauchmelder-10-jahres-batterie-vds-geprueft-q-label-weiss/12054680/', 12.49, G, 'Hornbach. Hängt über Schrank und Drucker.')]),
 ('Amazon', 0, 'Mit Prime ohne Versandkosten.', [
  ('Topfscharniere 35 mm, gedämpft, 8 Stück', 'https://www.amazon.de/dp/B07RQNGGCY', 19.84, G, '6 nötig, 110 Grad, für aufliegende Türen'),
  ('Konfirmatschrauben 7 × 50, 100 Stück', 'https://www.amazon.de/dp/B0CNXRQ52Y', 3.59, G, '10 nötig'),
  ('Kante schwarz zum Aufbügeln, 22 mm, 2 × 10 m', 'https://www.amazon.de/dp/B01M5IRG4D', 27.36, G, 'etwa 16 m nötig'),
  ('P-Profil-Dichtung EPDM 9 × 5,5 mm, 6 m, schwarz', None, 8.00, S, 'rundum an den Türen, gut 4 m nötig. Es ist innen hohl und für Spalte von 2 bis 5 mm gemacht, das gibt es auch im Baumarkt bei den Fensterdichtungen.'),
  ('Aluminium flach 40 × 2 mm, 1 m', 'https://www.amazon.de/dp/B07M78ZPY7', 7.34, G, 'wird die Schlagleiste'),
  ('LED-Band COB, 24 V, 4000 K, 5 m', 'https://www.amazon.de/dp/B09KS4XV35', 19.99, G, 'gut 2 m nötig'),
  ('Steckverbinder für LED-Band, 2-polig, mit Kabel', None, 8.00, S, 'für fünf Stücke, passend zur Breite vom Band. Löten geht genauso.'),
  ('Dimmer mit Schraubklemmen, 6 A', 'https://www.amazon.de/dp/B0DF6QQWR5', 7.29, G, 'schaltet das Licht'),
  ('Sicherungskasten, 6-fach, mit Minusschiene', 'https://www.amazon.de/dp/B08PXS9D25', 12.89, G, 'für 32 V'),
  ('Flachsicherungen 3, 5 und 7,5 A', None, 5.00, S, 'Schau zuerst, ob sie beim Kasten dabei sind.'),
  ('Kabel 2 × 2,5 mm², Kupfer, 10 m', 'https://www.amazon.de/dp/B01LFA7MHM', 19.99, G, 'vom Netzteil zu den Sicherungen, 2 m nötig. Achte auf reines Kupfer und höchstens 8 mm außen. Für ein dickeres bohrst du die Tülle auf, bis 11 mm.'),
  ('Kabel 2 × 0,75 mm², Kupfer, 10 m', None, 8.00, S, 'zum Licht und zum Umluftlüfter'),
  ('Lüfter 40 × 40 × 10 mm, 24 V, leise', None, 6.00, S, 'bewegt die Luft zwischen Schrank und Trockengerät. Ein ruhiger mit 5 bis 10 m³/h reicht.'),
  ('Klemmen WAGO 221-413, 12 Stück', 'https://preisvergleich.heise.de/wago-compact-verbindungsklemme-3-leiter-221-413-a2517028.html?hloc=at', 12.26, G, '6 nötig, einzeln beim Elektriker billiger'),
  ('Hygrometer, 4 Stück', 'https://www.amazon.de/dp/B0D56LD4L6', 7.99, G, 'eins oben, eins unten'),
  ('PETG schwarz, 1 kg', None, 18.00, S, '0,6 kg nötig. Hast du sicher noch da.'),
  ('Kaltgerätekabel', None, 5.00, S, 'fehlt beim Netzteil. Liegt oft noch vom alten PC herum.')]),
 ('Reichelt', 5.95, 'Versand etwa 5,95 €.', [
  ('Netzteil Mean Well GST220A24-R7B, 24 V, 221 W', 'https://www.reichelt.com/de/en/shop/product/desktop_power_supply_220_w_24_v_9_2_a-171079', 73.80, G, 'auch bei <a href="https://www.conrad.de/de/p/mean-well-gst220a24-r7b-tischnetzteil-festspannung-24-v-dc-9-2-a-220-w-1439256.html" target="_blank" rel="noopener">Conrad</a> für 73,90 €')]),
 ('stahl-shop24', 15, 'Versand steht erst im Warenkorb, 15 € sind geschätzt. Dein Stahlhändler am Ort ist oft billiger.', [
  ('6 Stahlrohre 21,3 × 2,65 mm, je 1 m', 'https://www.stahl-shop24.de/Stahl-Rundrohr-21-3x2-65mm-1000mm', 17.28, G, '2,88 € je Stück, das ist halbzölliges Rohr')]),
 ('ws-onlineshop', 8, 'Versand geschätzt.', [
  ('2 Scheiben Polycarbonat klar, 4 mm, 373 × 563 mm', 'https://www.ws-onlineshop.de/polycarbonatplatte-4mm-farblos-klar.html', 20.48, G, 'nach Maß, ab 48,76 € je m²')]),
 ('Trockengerät', 0, 'Bestell es zusammen mit den Brettern, die Lieferzeit ist lang. Bezahl so, dass du es zurückgeben kannst.', [
  ('SUNLU FilaDC i10', 'https://www.welectron.com/sunlu-filadc-i10-filament-dehumidifying-cabinet', 199.00, G, 'Welectron, Versand frei, Lieferzeit etwa 3 Monate. Bei <a href="https://de.store.sunlu.com/en/products/filament-entfeuchtungsschrank-filadc-i10" target="_blank" rel="noopener">SUNLU</a> stand er mit 179,99 € zur Vorbestellung.'),
  ('Absaugschlauch 32 mm innen, leicht, 2 m', 'https://www.kaufland.de/product/459516568/', 17.56, G, 'Kaufland, 8,78 € je Meter. Achte auf 32 mm innen. Eingebaut brauchst du etwa 30 cm, der Rest ist für den Versuch.')])]
E2 = [
 ('Amazon', 0, 'Mit Prime ohne Versandkosten.', [
  ('Steuerplatine BTT SKR Pico', 'https://www.amazon.de/dp/B09LC34SCK', 36.99, G, 'steuert beide Motoren, das Servo und später die Heizung'),
  ('Kugellager 608ZZ, 2 × 50 Stück', 'https://www.amazon.de/dp/B0D9JWYDJW', 17.98, G, 'für die Aufwickler'),
  ('Freilauflager HF081412, 3 × 10 Stück', 'https://www.amazon.de/dp/B0C3CN4QGX', 27.99, G, 'je Aufwickler eins, dazu Reserve'),
  ('PTFE-Schlauch 2,5 × 4 mm, 2 × 10 m, mit Schneider', 'https://www.amazon.de/dp/B0FNVYXMJ9', 20.96, G, '16,5 m liegen im Schrank, der Rest geht zum Drucker'),
  ('Steckanschlüsse PC4-M6, 3 × 20 Stück', 'https://www.amazon.de/dp/B0DYJVDNGG', 29.97, G, 'etwa 52 nötig')]),
 ('eBay und Fachhandel', 12, 'Preise schwanken, Versand geschätzt.', [
  ('3 Schrittmotoren NEMA17', 'https://www.ebay.de/itm/334697346050', 20.00, S, '2 nötig: einer schiebt Filament, einer fährt den Schlitten'),
  ('BMG-Zahnradsatz', 'https://www.roboter-bausatz.de/p/bmg-extruder-teile-kit-mit-zahnraeder-aus-gehaertetem-stahl', 20.00, G, 'Roboter-Bausatz'),
  ('Linearschiene MGN9 mit Wagen H, 450 mm', 'https://www.ebay.de/itm/134341758290', 16.00, S, 'reicht für alle 24 Spuren. Angebote liegen bei 12 bis 16 €.'),
  ('Aluprofil 20 × 20, Nut 6, 1 m', 'https://alu-verkauf.de/en/products/aluminium-profile-profil-8s106b2020', 8.00, S, 'auf 934 mm sägen'),
  ('Zahnriemen GT2, 6 mm, 2 m, mit 2 Rädern', 'https://www.ebay.de/itm/291854013883', 8.00, S, 'für den Schlitten'),
  ('Kugellager 623ZZ, 100 Stück', 'https://www.ebay.de/p/24006832452', 9.00, G, 'je Spur eins'),
  ('Servo FT1117M oder PS-1171MG', None, 16.00, S, 'für beide gibt es fertige Einstellungen'),
  ('Wellen 8 mm, O-Ringe, Federn für 24 Aufwickler', None, 60.00, S, 'erst nach der Testspur kaufen'),
  ('Schrauben M3 und M5, Nutensteine, Gewindeeinsätze, Schalter', None, 35.00, S, 'genaue Mengen stehen in der Teileliste von TradRack'),
  ('Filament für alle Druckteile, 5,5 kg ASA oder PETG', None, 100.00, S, 'Kauf zuerst 1 kg für die Testspur. Druckteile des Wechslers laut TradRack aus ASA')])]
E3 = [
 ('Baumarkt und Reste', 0, '', [
  ('Dämmplatte PIR 20 mm, 1200 × 600 mm', 'https://www.obi.de/p/1861574/iko-fussbodendaemmplatte-enertherm-pir-alu-1-200-mm-x-600-mm-x-20-mm', 8.00, S, 'OBI verkauft sie im Paket. Frag nach einer einzelnen oder einem Rest.'),
  ('Blech verzinkt, 0,8 mm, 350 × 300 mm, und Alu-Klebeband', None, 12.00, S, 'wird das Hitzeschild, du kantest es selbst')]),
 ('Amazon und eBay', 4, 'Versand geschätzt.', [
  ('Keramikheizer 24 V, 100 W', 'https://www.amazon.de/dp/B0BX2F4LGM', 16.31, G, ''),
  ('Bimetallschalter KSD301, 70 °C, öffnend', 'https://www.amazon.de/dp/B09BD7WYJ9', 5.25, G, 'erster Abschalter, sitzt im Luftstrom'),
  ('Thermosicherungen, 5 Stück', 'https://www.ebay.de/itm/306412962574', 6.00, S, 'zweiter Abschalter. Den Wert erst nach dem Probelauf festlegen: Eine mit 84 °C hält auf Dauer nur <a href="https://de.farnell.com/thermodisc/g4a01084c/temperatursicherung-84grad-5st/dp/476572" target="_blank" rel="noopener">59 °C</a> aus.'),
  ('2 Lüfter 60 mm, 24 V', None, 12.00, S, ''),
  ('Temperaturfühler NTC 100k und Schalter für den Deckel', None, 6.00, S, '')])]
summe = lambda E: sum(v + sum(i[2] for i in items) for _, v, _, items in E)
