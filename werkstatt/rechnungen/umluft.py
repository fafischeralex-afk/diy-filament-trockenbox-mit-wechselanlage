#!/usr/bin/env python3
"""Air between the cabinet and the drying unit: does vapour spread by itself, is the small fan strong enough, how much water comes in.
All inputs marked with a star are assumptions, nothing here is measured."""
import math, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'modell'))
import masse as M
satt = lambda t: 216.7 * 6.112 * math.exp(17.62 * t / (243.12 + t)) / (273.15 + t)      # g of water in 1 m3 of saturated air
T, RAUM, ZIEL, GERAET = 20, 50, 30, 15                      # deg C, % in the room*, wanted in the cabinet, leaving the unit*
V = M.BAY * (M.SIDE_D - 20) * (M.SIDE_H - M.FLOOR_TOP) / 1e9
D = 2.5e-5                                                  # water vapour in air, m2/s
print(f'cabinet about {V * 1000:.0f} l, vapour spreads over half a metre in about {.5 ** 2 / (2 * D) / 3600:.1f} h without any fan')
g = satt(T) / 100
for q in (1, 2, 5):                                         # m3/h through the hoses
    v = q / 3600 / (math.pi * (M.PORT_BORE / 2000) ** 2); loss = 1.2 / 2 * v * v * (4 * 1.5 + .05 * 2 * .3 / .027)      # four ends with 1.5* each, two short hoses
    print(f'{q} m3/h: {v:.2f} m/s in the ports, {loss:.1f} Pa, takes {q * 24 * g * (ZIEL - GERAET):.0f} g of water a day out of the cabinet at {ZIEL} %')
for n in (.5, 2, 5): print(f'air of the cabinet changed {n:g} times a day by leaks*: {n * V * g * (RAUM - ZIEL):.1f} g of water a day come in')
chips = 680 * M.T / 1000 * sum(n * a * b for _, n, a, b, t, *_ in M.BOARDS if t == M.T) / 1e6
print(f'chipboard {chips:.0f} kg: every per cent of moisture it gives up is {chips * 10:.0f} g of water')
