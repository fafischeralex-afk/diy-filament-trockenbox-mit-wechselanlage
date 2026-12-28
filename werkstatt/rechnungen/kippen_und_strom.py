#!/usr/bin/env python3
"""Tipping of the sideboard with both doors open and somebody hanging on one of them or sitting on its front edge, and the load on the 24 V supply."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'modell'))
import masse as M
G = 9.81; m = lambda v: v / 1000
CHIP, TOP = 680, 680                       # kg/m3 coated chipboard and worktop
def board(a, b, t, rho=CHIP): return m(a) * m(b) * m(t) * rho
door = board(M.DOOR_W, M.DOOR_H, M.T) - board(M.WIN_W, M.WIN_H, M.T) + board(M.PANE_W, M.PANE_H, 4, 1200) + .4
parts = [                                  # name, kg, distance of the middle behind y = 0 in mm; without doors
 ('sides', 2 * board(M.SIDE_D, M.SIDE_H, M.T), M.Y_SIDE + M.SIDE_D / 2), ('floor', board(M.BAY, M.SIDE_D, M.T), M.Y_SIDE + M.SIDE_D / 2),
 ('back', board(M.W, M.BACK_H, M.T), M.Y_BACK + M.T / 2), ('top', board(M.TOP_W, M.TOP_D, M.TOP_T, TOP), M.Y_TOP + M.TOP_D / 2),
 ('rail and plinth', board(M.BAY, M.RAIL_H + M.PLINTH_H, M.T), 50), ('pipes', 6 * m(M.W) * 1.2, M.Y0),
 ('changer, dryer, electronics', 7, 220), ('power supply', 1.1, 500)]
spools = [('spools', 34 * 1.25, M.Y0), ('rewinders', 24 * .18, M.Y0)]
printer = [('printer', 10, 300)]
PIVOT = M.Y_SIDE + 10                      # it would turn over the front gliders, 10 mm behind the front edge of the side boards
print(f'one door {door:.1f} kg; body without spools and printer {sum(p[1] for p in parts) + 2 * door:.0f} kg')
def hold(items): return sum(kg * G * m(y - PIVOT) for _, kg, y in items)
door_arm = m(M.DOOR_W / 2 + PIVOT - M.Y_SIDE); hand = m(M.DOOR_W + PIVOT - M.Y_SIDE)
for name, items in (('empty', parts), ('empty with printer', parts + printer), ('full with printer', parts + spools + printer)):
    h = hold(items) - 2 * door * G * door_arm; mass = sum(p[1] for p in items) + 2 * door
    line = f'{name}, {mass:.0f} kg: doors open, tips from {h / hand / G:.0f} kg on the outer edge of a door'
    for force in (250, 400):
        turn = force * hand - h
        line += f'; {force} N: ' + (f'needs {turn / m(M.H):.0f} N from the wall brackets' if turn > 0 else 'stands')
    line += f'; push at the front edge of the worktop tips from {hold(items) / m(M.H):.0f} N pulled forward (doors closed)'
    print(line)
load = {'heater': 100, 'LED strip, 2.2 m at 10 W/m': 22, 'two motors': 20, 'fans of the dryer': 6, 'fan to the drying unit': 2, 'board and sensors': 6}
print(f'24 V load, everything on at once: {sum(load.values()):.0f} W of 221 W (' + ', '.join(f'{k} {v:g}' for k, v in load.items()) + ')')
