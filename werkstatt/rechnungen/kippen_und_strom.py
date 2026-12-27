#!/usr/bin/env python3
"""Tipping of the one-metre cabinet with both doors open and somebody hanging on one of them, and the load on the 24 V supply."""
G = 9.81
FULL = 105.7                 # kg, all bodies of the model
SPOOLS = 34 * 1.25           # kg
DOORS = 2 * 3.9              # kg
PIVOT = .0345                # m behind the front: front edge of the recessed plinth, the cabinet turns over it
MIDDLE = .20                 # m behind the front: centre of mass of the cabinet without doors
DOOR = .21                   # m in front of the front: centre of mass of the open doors
HAND = .44                   # m in front of the front: where somebody hangs on the door
BRACKETS = 1.05              # m above the floor: height of the wall brackets
for name, mass in (('empty', FULL - SPOOLS), ('full', FULL)):
    hold = (mass - DOORS) * G * (MIDDLE - PIVOT)
    for force in (250, 400):
        turn = DOORS * G * (DOOR + PIVOT) + force * (HAND + PIVOT) - hold
        print(f'{name}, {force} N down on the open door: ' + (f'tips without brackets ({turn:.0f} Nm), both brackets together carry {turn / BRACKETS:.0f} N' if turn > 0 else f'stands without brackets ({-turn:.0f} Nm to spare)'))
load = {'heater': 100, 'LED strip, 2.52 m at 10 W/m': 25.2, 'two motors': 20, 'fans': 8, 'board and sensors': 6}
print(f'24 V load, everything on at once: {sum(load.values()):.0f} W of 221 W (' + ', '.join(f'{k} {v:g}' for k, v in load.items()) + ')')
