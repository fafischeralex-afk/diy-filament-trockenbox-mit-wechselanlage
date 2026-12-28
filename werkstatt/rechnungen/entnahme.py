#!/usr/bin/env python3
"""Can every spool be lifted out to the front? 2D path over the front support, least clearance to everything above or in front. y, z in mm."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'modell'))
from masse import *
RT = R_TUBE
D = (84, 26, 32.5); I = (-66, 26, 19.5)                       # rear drive drum, front idler: y, z above the pipe axis, radius
def rest(R, loaded):
    if not loaded: return 0, math.sqrt((R + RT) ** 2 - HALF ** 2)
    a, b = R + I[2], R + D[2]; L = D[0] - I[0]; s = (a * a - b * b + L * L) / (2 * L); return I[0] + s, I[1] + math.sqrt(a * a - s * s)
def over(y, z, supports, R, stop):
    """roll forward over the supports (y, z, radius), always touching the highest one"""
    while y > stop:
        yield y, max([z] + [sz + math.sqrt((R + sr) ** 2 - (y - sy) ** 2) if abs(y - sy) < R + sr else -1e9 for sy, sz, sr in supports])
        y -= .25
    yield y, z
Y, LOW, MID, TOP = Y0, Z_LOW, Z_MID, Z_TOP
def row_above(z): return [('pipe above', [(Y + s * HALF, z, RT) for s in (-1, 1)]), ('front roller above', [(Y + I[0], z + I[1], 22.5)]), ('drum above', [(Y + D[0], z + D[1], 36.6)])], {'rewinder frame above': (Y - 84, Y + 128, z - 4)}
arm = lambda k: {'hinge arm': (Y_SIDE, Y_SIDE + 74, DOOR_Z + HINGE_Z[k] - 26)}
changer = {'lane lights': (YC - 33.5, YC - 31.5, ZL - 35), 'beam': (YC - 31.5, YC - 11.5, ZL - 35), 'lanes': (YC - 11.5, YC + 42, ZL - 35), 'display': (132, 146, ZL - 33), 'controller': (138, 198, ZL - 15),
           'end holder': (YC - 45, YC - 11, ZL - 15), 'belt motor': (YC - 85, YC - 45, ZL - .5), 'front rail': (Y_SIDE, Y_SIDE + T, RAIL_Z), **arm(2)}
for name, z0, loaded, (circles, boxes) in (('top row, loaded', TOP, True, ([], changer)), ('middle row, stored', MID, False, row_above(TOP)), ('middle row, loaded later', MID, True, row_above(TOP)), ('store and dryer', LOW, False, row_above(MID))):
    if z0 == MID: boxes = {**boxes, 'hinge arm': (Y_SIDE + 1, Y_SIDE + 67, DOOR_Z + HINGE_Z[1] - 8)}
    for d in (165, 200, 205):
        R = d / 2; y, z = rest(R, loaded); fr = (Y + I[0], z0 + I[1], I[2]) if loaded else (Y - HALF, z0, RT)
        worst = (1e9, None)
        for yy, zz in over(Y + y, z0 + z, [fr], R, -120):
            c = [(math.hypot(yy - a, zz - b) - R - r, n) for n, L in circles for a, b, r in L]
            for n, (a, b, zb) in boxes.items():
                dy = max(a - yy, 0, yy - b); c.append((math.hypot(dy, zb - zz) - R if zb > zz else -1, n))
            worst = min(worst, min(c))
        print(f'{name}, d {d}: least clearance {worst[0]:5.1f} mm at {worst[1]}')
print(f'ceiling of the dryer {DRYER[2] + 282 - 25 - (Z_LOW + rise(102.5, RT) + 102.5):.1f} mm above a 205 mm spool at rest')
