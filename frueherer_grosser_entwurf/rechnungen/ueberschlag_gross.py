import math
def psat(T): return 6.112*math.exp(17.62*T/(243.12+T))
def absh(T,rh): return 216.7*psat(T)*rh/100/(273.15+T)
W,D,H=928,353,1840   # Innenmass C+P 1950x930x400 laut Katalog
V=W*D*H/1e9
print("== Schrank innen %dx%dx%d mm, %.2f m3"%(W,D,H,V))
# Breite: 3 Tragplatten 12 mm, 2 Felder a 6 Rollen
bay=(W-3*12)/2; print("Feldbreite %.0f mm -> je Rolle %.1f mm bei 6 Rollen (Standardrolle 66-70 mm)"%(bay,bay/6))
# Hoehe
tech,mach=300,370; lv=(H-tech-mach)/5; print("5 Ebenen a %.0f mm (Rolle 200 mm)"%lv)
print("Rollen: 5x12 =",5*12,"davon geladen 2x12 =",24,"+ Trockenfach 5")
# Tiefe
print("Tiefe: 5 Luft + 205 Rolle + 15 Schlauchraum + 3+118+3 Puffer =",5+205+15+124,"von",D)
print("== Feuchte bei 22C/50% Raum, Ziel 15%")
d=absh(22,50)-absh(22,15); print("Differenz %.1f g/m3"%d)
for n in (0.02,0.05,0.1): print("  Luftwechsel %.2f/h -> %.1f g Wasser/Tag"%(n,V*n*24*d))
print("  je Tueroeffnung hoechstens %.1f g"%(V*d))
for kg,use in ((2.5,0.07),(2.5,0.09)):
    cap=kg*1000*use; print("  %.1f kg Silikagel, nutzbar %.0f%% = %.0f g ->"%(kg,use*100,cap), ", ".join("%.0f Tage bei %.1f g/Tag"%(cap/x,x) for x in (3,6,11)))
wood=3*0.215*1.25*0.012*600; pp=0; mdf=2.98*0.003*800
print("Einmalig aus Holz: Tragplatten %.1f kg x 4%% = %.0f g; Puffer aus MDF %.1f kg x 4%% = %.0f g; aus PP-Hohlkammer 0 g"%(wood,wood*40,mdf,mdf*40))
print("== Trockenfach 380x250x215 innen, 25 mm Daemmung")
A=2*(.38*.25+.38*.215+.25*.215); U=1/(0.025/0.035+0.2); 
for T in (50,65,70):
    q=A*U*(T-20); luft=0.5*1.2*1006*(T-20)/3600; print("  %d C: Verlust %.0f W + Abluft 0,5 m3/h %.0f W = %.0f W"%(T,q,luft,q+luft))
C=5*(1000*1.6+200*1.3)
for P in (100,150):
    T=20.;t=0
    while T<64 and t<36000: T+=(P-A*U*(T-20)-0.5*1.2*1006*(T-20)/3600)*10/C; t+=10
    print("  %d W: 5 Rollen auf 64 C in %.1f h"%(P,t/3600))
e=psat(22)*0.5
print("  Restfeuchte erwaermter Raumluft:",", ".join("%dC: %.0f%%"%(T,e/psat(T)*100) for T in (50,65,70)))
print("== ganzer Schrank auf 45 C (Stahl, ungedaemmt)")
A2=2*(W*D+W*H+D*H)/1e6; print("  Flaeche %.1f m2 -> %.0f W"%(A2,A2*5.5*25))
print("== Waehler 24 Bahnen"); n=24; span=(n-1)*17; print("  Weg %d mm, Schiene >= %.0f mm, Riemen %.0f mm, Kette ~%.0f mm"%(span,span+39.9,199.1+2*span+30,span/2+120))
print("== Puffer: 24 Schaechte"); 
for pitch in (20,22): print("  Raster %d -> %d mm breit"%(pitch,24*pitch+3))
print("  Streifen 118x1150: 25 Stueck = %.2f m2"%(25*.118*1.15), "| Rueckzug bei 1150 mm: %.2f m"%(2*(1150-115)/1000))
print("== Gewicht: 65 Rollen x 1.25 kg = %.0f kg + Schrank 49 + Einbau ~25"%(65*1.25))
print("== Zeit je Wechsel: Simulator 59,6 s; 4-Farben-Modell 300 Schichten, 3 Wechsel/Schicht: %d Wechsel = %.1f h"%(900,900*59.6/3600))
