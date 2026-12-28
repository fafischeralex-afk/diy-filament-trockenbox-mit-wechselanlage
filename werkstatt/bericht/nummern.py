#!/usr/bin/env python3
"""Puts the numbers 1 to 10 on the picture of the open cabinet and saves all pictures as JPG in bilder/. The places come from rendern.mjs (offen.pts.json)."""
import json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent; OUT = HERE.parents[1] / 'bilder'; k = 3; r = 24 * k
big = Image.open(HERE / 'offen.png').convert('RGB'); W, H = big.size
big = big.resize((W * k, H * k), Image.LANCZOS); d = ImageDraw.Draw(big); f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf', 27 * k)
for n, (x, y) in json.loads((HERE / 'offen.pts.json').read_text()).items():
    x, y = x * k, y * k; d.ellipse([x - r, y - r, x + r, y + r], fill='white', outline='#1d1f21', width=4 * k); d.text((x, y), n, font=f, fill='#1d1f21', anchor='mm')
big.resize((W, H), Image.LANCZOS).save(HERE / 'offen_nummern.png', optimize=True)
for a, b in (('abend', 'schrank_abends'), ('tag', 'schrank_am_tag'), ('offen', 'schrank_offen'), ('offen_nummern', 'schrank_nummern')):
    Image.open(HERE / (a + '.png')).convert('RGB').save(OUT / (b + '.jpg'), quality=90, optimize=True, progressive=True, subsampling=0); print('saved', b)
