#!/usr/bin/env python3
"""Rewinder geometry on a pair of pipes: where the spool sits, what it touches, and which pull would tip it."""
import math
RD, RDF, RI, RIF = 32.5, 36.6, 19.5, 22.5          # drive drum run/flange radius, idler run/flange radius
PIPE, HALF = 10.65, 42
D, I = (84.0, 26.0), (-66.0, 26.0)                  # drive and idler axle: y, z from the row centre at pipe height
CDR = 14.2 + .9                                      # filament line above the drive axle
def centre(R, d=D, i=I):
    a, b = R + RI, R + RD; vx, vz = d[0]-i[0], d[1]-i[1]; L = math.hypot(vx, vz)
    s = (a*a - b*b + L*L) / (2*L); h = math.sqrt(a*a - s*s); ux, uz = vx/L, vz/L
    return i[0] + s*ux - h*uz, i[1] + s*uz + h*ux
if __name__ == '__main__':
    print('axle gaps: drum-pipe %.1f idler-pipe %.1f' % (math.hypot(D[0]-HALF, D[1]) - RDF - PIPE, math.hypot(I[0]+HALF, I[1]) - RIF - PIPE))
    for dia in (104, 110, 120, 150, 165, 180, 195, 200, 205):
        R = dia/2; y, z = centre(R)
        gap = min(math.hypot(y-HALF, z), math.hypot(y+HALF, z)) - R - PIPE
        # lifting out: the spool rolls forward over the idler; highest point under the front pipe of the row above (y=-42..)
        need = 0
        for k in range(0, 200):
            yy = y - k*0.5
            zz = I[1] + math.sqrt(max((R+RI)**2 - (yy-I[0])**2, 0)) if yy > I[0]-R*.9 else 0
            zz = max(zz, 0)
            for px in (-HALF, HALF):
                if abs(px-yy) < R + PIPE: need = max(need, zz + math.sqrt((R+PIPE)**2 - (px-yy)**2))
        print('d %3d centre y %6.2f z %6.2f top %6.1f gap to pipes %5.1f  rows must be %.1f apart' % (dia, y, z, z+R, gap, need))
    print('gap below 0: the spool touches the pipes. Drums are 3.6 mm wider than the spool, 924 mm per row: 12 spools of at most %.1f mm on average, 11 of at most %.1f mm' % (924/12-3.6, 924/11-3.6))
    # tipping: pull F along the filament from the winding (radius r) to the drive roller
    print('pull needed to tip a 200 mm spool:')
    y, z = centre(100); P = (D[0], D[1] + CDR)
    for r, kg in ((94, 1.25), (85, 1.0), (75, .78), (60, .5), (45, .28)):
        vy, vz = P[0]-y, P[1]-z; dist = math.hypot(vy, vz); base = math.atan2(vz, vy); al = math.acos(r/dist)
        t = base - al; Q = (y + r*math.cos(t), z + r*math.sin(t)); uy, uz = (P[0]-Q[0])/math.hypot(P[0]-Q[0], P[1]-Q[1]), (P[1]-Q[1])/math.hypot(P[0]-Q[0], P[1]-Q[1])
        out = []
        for name, ax, ra in (('rear', D, RD), ('front', I, RI)):
            L = math.hypot(y-ax[0], z-ax[1]); c = (ax[0] + (y-ax[0])*ra/L, ax[1] + (z-ax[1])*ra/L)
            mw = (y-c[0]) * (-kg*9.81); mf = (P[0]-c[0])*uz - (P[1]-c[1])*uy
            out.append('%s %s' % (name, 'never' if mw*mf > 0 else '%.0f N' % abs(mw/mf)))
        print('  winding radius %d, %.2f kg: over the %s' % (r, kg, ', over the '.join(out)))
    w = 12.3; y, z = centre(100); a = math.asin((y-I[0])/(100+RI)); b = math.asin((D[0]-y)/(100+RD))
    nd = w*math.sin(a)/math.sin(a+b); print('drive drum carries %.1f N of a full spool, %.1f N of an empty one' % (nd, nd*.25/1.25))
