import math
def psat(T): # hPa, Magnus
    return 6.112*math.exp(17.62*T/(243.12+T))
def absh(T,rh): return 216.7*psat(T)*rh/100/(273.15+T) # g/m3
print("== Feuchte: Raumluft nur erwaermt ==")
for Ta,rha in ((20,50),(22,50),(22,60),(24,65)):
    e=psat(Ta)*rha/100
    print(f"Raum {Ta}C/{rha}% ({absh(Ta,rha):.1f} g/m3) ->", ", ".join(f"{T}C:{e/psat(T)*100:.0f}%" for T in (40,45,50,55,65)))
print("== Waermeverlust ==")
def UA_box(w,d,h,U): return 2*(w*d+w*h+d*h)*U
# Kuehlschrank aus Energieverbrauch: kWh/a, dT, COP
for name,kwh,dT,cop in (("Vollraumkuehlschrank 115 kWh/a",115,25-4,2.0),("dito, schlecht 180 kWh/a",180,21,1.8),("Gefrierschrank 240 kWh/a",240,25+18,1.4)):
    q=kwh*1000/8760*cop; print(name,"UA=%.2f W/K -> 45C bei 20C Raum: %.0f W"%(q/dT,q/dT*25))
def U(layers): return 1/(0.13+0.04+sum(t/l for t,l in layers))
u19=U([(0.019,0.13)]); uxps=U([(0.012,0.13),(0.03,0.035),(0.003,0.13)]); uglas=2.3
for nm,w,d,h,u in (("Spanplattenschrank 60x60x180 19mm",.6,.6,1.8,u19),("Selbstbau 100x35x200 + 30mm XPS",1.0,.35,2.0,uxps),("PAX 100x58x236 16mm",1.0,.58,2.36,U([(0.016,0.13)])),("PAX + 30 XPS",1.0,.58,2.36,U([(0.016,0.13),(0.03,0.035)]))):
    ua=UA_box(w,d,h,u); print(f"{nm}: U={u:.2f} UA={ua:.1f} W/K -> 25K: {ua*25:.0f} W")
print("== Aufheizen ==")
m_fil=40*1.0; m_spool=40*0.2; frame=25
C=m_fil*1500+m_spool*1300+frame*1700
for P in (100,150,200):
    UA=1.3;T=20.;t=0;dt=60
    while T<44.5 and t<3600*48:
        T+= (P-UA*(T-20))*dt/C; t+=dt
    print(f"{P} W: 40 Rollen von 20 auf 44.5C in {t/3600:.1f} h (C={C/1000:.0f} kJ/K)")
E_heat=C*25/3.6e6; print("Aufheizenergie %.2f kWh; 24 h halten bei 1.3 W/K*25K: %.2f kWh"%(E_heat,1.3*25*24/1000))
print("== Wasser ==")
w=40*1000*0.004+ 20*180*0.06; print("Wasser: 40 kg Filament 0,4%% + 20 Pappspulen 6%%: %.0f g"%w)
for rh in (20,30): 
    d=absh(45,rh)-absh(22,50); print(f"innen 45C/{rh}%: Austrag {d:.1f} g/m3 -> {w/d:.0f} m3 Luft, Luft-Waerme {w/d*1.2*1.006*23/3600:.2f} kWh")
V=0.36; print("Luftwechsel je Tueroeffnung: %.1f g Wasser; Silikagel 2 kg nutzbar ~8%% = 160 g -> %d Oeffnungen"%(V*(absh(22,50)-absh(22,15)),160/(V*(absh(22,50)-absh(22,15)))))
print("== Pufferschacht ==")
for H in (600,900,1150,1300):
    print(H,"mm Schacht, Rad 105:",round(2*(H-55-60)),"mm Rueckzug")
EI=3500*math.pi/64*1.75**4; D=112
print("EI=%.0f Nmm2, Wandkraft Elastica ~%.2f N, Dehnung bei R56 %.2f%%, bei Spulenkern R40 %.2f%%"%(EI,5.74*EI/D**2,0.875/56*100,0.875/40*100))
print("== Zugkraft ==")
for m,r in ((1.2,95),(0.7,70),(0.3,45)):
    N=m*9.81/math.cos(math.radians(30)); rim=0.25*N*(4.0/12.5); F=rim*100/r
    path=F*math.exp(0.12*(math.pi/2+math.pi)); wheel=path*1.08; tot=wheel*math.exp(0.12*math.pi/2)
    print(f"Spule {m} kg, Wickelradius {r}: Abzug {F:.2f} N -> am Waehler {tot:.2f} N")
print("== Rollenstange 8mm Stahl ==")
q=6*1.2*9.81/2/math.cos(math.radians(30))/450; print("Durchbiegung %.2f mm"%(5*q*450**4/(384*210000*math.pi/64*8**4)))
