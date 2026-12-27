#!/usr/bin/env python3
"""Cost of the one-metre cabinet by stage: name, low, high, source (markdown). Writes the tables for the report (kosten.md) and the totals for the model page."""
import json, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
H='https://www.hornbach.at/conf/multiplexplatte-platte-unbehandelt-holz-2500-x-1220-x-18-mm/10578443/'
A = ("Etappe 1: Schrank, Lager, Licht, trockene Luft", [
 ("Stahlschrank ca. 100 × 93 × 40 cm, gebraucht oder neu", 50, 155, "gebraucht: [Kleinanzeigen](https://www.kleinanzeigen.de/s-haus-garten/fl%C3%BCgelt%C3%BCrenschrank/k0c80), Untergrenze geschätzt; neu in Schwarz, aber nur 90 cm breit (dann 11 statt 12 Rollen je Reihe): [OTTO 155 €](https://www.otto.de/p/vidaxl-aktenschrank-industrial-aktenschrank-anthrazit-90x40x100-cm-stahl-CS010P01H/); neu mit 93,5 cm: [Contorion 332 €](https://www.contorion.de/p/c-p-fluegeltuerenschrank-serie-13-h1000xb935xt400mm-7035-7035-58373574), nicht eingerechnet"),
 ("Lack mattschwarz (entfällt, wenn der Schrank schon schwarz ist)", 0, 25, "Schätzung"),
 ("Eiche-Leimholz 2000 × 400 × 18 mm für Platte und Griffe (weglassbar)", 55, 55, "[Hornbach](https://www.hornbach.de/shop/Leimholzplatte-Eiche-B-C-2000x400x18-mm/8203385/artikel.html)"),
 ("Polycarbonat klar 4 mm, zwei Scheiben je 403 × 610 mm", 30, 66, "[eBay](https://www.ebay.de/b/Polycarbonat-4mm/bn_7005721106), [Bauhaus](https://www.bauhaus.at/kunststoffplatten/kunstglas/p/29619304)"),
 ("Kantenprofil für die Fenster, 4 m", 11, 20, "[Kaufland, 2,64 € je m](https://www.kaufland.de/product/533124439/)"),
 ("Klemmleisten Alu 20 × 2 mm, drei Stück je 2 m", 14, 14, "[Bauhaus](https://www.bauhaus.info/stangen/kantoflex-flachprofil/p/10507936)"),
 ("Multiplex 18 mm für zwei Seitenwangen 217 × 909 mm", 18, 25, f"[Hornbach, 45 € je m²]({H})"),
 ("6 Stahlrohre 21,3 × 2,65 mm, je 1 m, mit Versand", 25, 40, "[stahl-shop24, 2,88 € je m](https://www.stahl-shop24.de/Stahl-Rundrohr-21-3x2-65mm-1000mm)"),
 ("Splinte, Schrauben, Wandwinkel, Endplatten, Magnete", 25, 40, "Schätzung"),
 ("LED-Band COB 24 V, 4000 K, 5 m", 29, 40, "[ledgrosshandel](https://www.ledgrosshandel.de/cob-led-streifen-512-leds-4000k-24v.html), [styronics](https://styronics.at/5m-cob-led-streifen-24v-neutralweiss-4000k-4w-480-leds-m-ip20/)"),
 ("Tischnetzteil 24 V, 221 W (Mean Well GST220A24)", 74, 80, "[Reichelt](https://www.reichelt.com/de/en/shop/product/desktop_power_supply_220_w_24_v_9_2_a-171079)"),
 ("Sicherungskasten, Kabel, Verschraubung", 15, 25, "Schätzung"),
 ("Silikagel, Lüfter, Türdichtung, Hygrometer", 30, 50, "[eBay, 5 kg ca. 36 €](https://www.ebay.de/i/114002517879?chn=ps), Rest Schätzung")])
B = ("Etappe 2: Farbwechsler und Aufwickler für 24 Rollen", [
 ("Kugellager 608, 100 Stück", 22, 38, "[eBay](https://www.ebay.de/itm/197918487424)"),
 ("Freilauflager HF081412, 30 Stück", 22, 35, "[eBay, 10 Stück ca. 10 € mit Versand](https://www.ebay.de/itm/183717789040)"),
 ("Welle 8 mm, O-Ringe, Federn, Schrauben für 24 Aufwickler", 45, 65, "Schätzung"),
 ("Kugellager 623ZZ, 100 Stück", 9, 9, "[eBay](https://www.ebay.de/p/24006832452)"),
 ("ca. 55 Steckanschlüsse für 4-mm-Schlauch", 40, 65, "[eBay](https://www.ebay.de/itm/306366239017)"),
 ("PTFE-Schlauch 2,5 × 4 mm, 20 m", 30, 32, "[nozzlenerds, 10 m 15,99 €](https://www.nozzlenerds.de/ptfe-schlauch-mehr-als-nur-ein-roehrchen)"),
 ("2 Motoren NEMA17", 18, 40, "[eBay 3er-Pack](https://www.ebay.de/itm/205394219304), [5er-Pack 48 mm](https://www.ebay.de/itm/204638353437)"),
 ("BMG-Zahnradsatz", 20, 20, "[Roboter-Bausatz](https://www.roboter-bausatz.de/p/bmg-extruder-teile-kit-mit-zahnraeder-aus-gehaertetem-stahl)"),
 ("Linearschiene MGN9, 500 mm", 20, 24, "[eBay](https://www.ebay.de/itm/275657839796)"),
 ("Aluprofil 2020, Riemen, Umlenkung, Servo", 22, 30, "[Kaufland](https://www.kaufland.de/product/401042528/), [eBay](https://www.ebay.de/itm/335585728092), Rest Schätzung"),
 ("Steuerplatine BTT SKR Pico", 28, 37, "[TinyTronics](https://www.tinytronics.nl/en/development-boards/3d-printing/bigtreetech-skr-pico-v1.0-3d-printer-motherboard), [Amazon](https://www.amazon.de/-/en/BIGTREETECH-PICO-V1-0-Control-Board/dp/B09MYKL9MP)"),
 ("Schalter, Gewindeeinsätze, Schleppkette, Kleinteile", 25, 35, "Schätzung"),
 ("kleine Anzeige (weglassbar, ein altes Handy geht auch)", 0, 40, "Schätzung"),
 ("Filament für alle Druckteile, ca. 5,5 kg", 80, 110, "Schätzung")])
C = ("Etappe 3: Trockner für 5 Rollen", [
 ("Dämmplatten PIR", 20, 25, "[Hornbach](https://www.hornbach.at/p/bachl-mehrzweckdaemmplatte-pur-pir-beidseitig-aluminium-kaschiert-stumpfe-kante-wlg-024-1250-mm-x-625-mm-x-30-mm-pack-10-94-m/8847801/)"),
 ("Heizelement 24 V, 100 W", 9, 16, "[eBay](https://www.ebay.de/itm/256326531622), [Amazon](https://www.amazon.de/PTC-Heizelement-Thermostatische-Temperaturbest%C3%A4ndiger-PTC-Lufterhitzer-Elektronisches/dp/B0BX2F4LGM)"),
 ("2 Lüfter, Fühler, zwei Abschalter, Hitzeschild, Dichtung", 30, 40, "Schätzung")])
r=lambda x,k: int(round(x/10.)*10)
out=[]; tot=[0,0]
for title,L in (A,B,C):
    lo,hi=sum(x[1] for x in L),sum(x[2] for x in L); tot[0]+=lo; tot[1]+=hi
    out.append(f'| {title} | € | Quelle |\n|---|---|---|\n'+'\n'.join(f'| {n} | {a if a==b else f"{a}–{b}"} | {q} |' for n,a,b,q in L)+f'\n| **Summe** | **ca. {r(lo,0)}–{r(hi,0)}** | |\n')
    print(title,lo,hi,file=sys.stderr)
print('total',tot,file=sys.stderr)
(HERE/'kosten.md').write_text('\n'.join(out)+'\n')
price=lambda word: next(x[1] for S in (A,B,C) for x in S[1] if x[0].startswith(word))
low=tot[0]-price('Eiche')-price('Filament')-price('2 Motoren')   # without oak, with leftover filament and motors from a broken printer
print('cheapest',low,file=sys.stderr)
e=lambda L:f'{r(sum(x[1] for x in L[1]),0)}–{r(sum(x[2] for x in L[1]),0)} €'
json.dump({"e1":e(A),"e2":e(B),"e3":e(C),"sum":f"{r(tot[0],0)}–{r(tot[1],0)} €","low":f"{r(low,0)} €"},open(HERE.parent/'modell'/'tabs'/'kosten.json','w'),ensure_ascii=False)
