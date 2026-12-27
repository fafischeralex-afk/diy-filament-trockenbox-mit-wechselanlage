#!/usr/bin/env python3
"""Puts the numbers 1 to 10 on the picture of the open cabinet and saves all pictures as JPG in bilder/. Positions fit offen.png at scale 1.3."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE=Path(__file__).resolve().parent; OUT=HERE.parents[1]/'bilder'; k=3; r=27*k
# where the badge sits and, if it is not on the part itself, the point it refers to
B={'1':(916,455),'2':(770,584),'3':(987,222),'4':(1487,268),'5':(740,1030),'6':(985,1000),'7':(1190,952),'8':(440,500),'9':(701,232),'10':(480,150)}
T={'3':(987,292),'4':(1412,272),'9':(701,300),'10':(588,160)}
o=Image.open(HERE/'offen.png').convert('RGB'); W,H=o.size
big=o.resize((W*k,H*k),Image.LANCZOS); d=ImageDraw.Draw(big); f=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',30*k)
for n,(tx,ty) in T.items():
    x,y=B[n]; d.line([(x*k,y*k),(tx*k,ty*k)],fill='#1d1f21',width=9*k); d.line([(x*k,y*k),(tx*k,ty*k)],fill='white',width=4*k)
    d.ellipse([(tx-8)*k,(ty-8)*k,(tx+8)*k,(ty+8)*k],fill='white',outline='#1d1f21',width=3*k)
for n,(x,y) in B.items():
    d.ellipse([x*k-r,y*k-r,x*k+r,y*k+r],fill='white',outline='#1d1f21',width=4*k); d.text((x*k,y*k),n,font=f,fill='#1d1f21',anchor='mm')
big.resize((W,H),Image.LANCZOS).save(HERE/'offen_nummern.png',optimize=True)
for a,b in (('abend','schrank_abends'),('tag','schrank_am_tag'),('offen','schrank_offen'),('offen_nummern','schrank_nummern')):
    if (HERE/(a+'.png')).exists(): Image.open(HERE/(a+'.png')).convert('RGB').save(OUT/(b+'.jpg'),quality=90,optimize=True,progressive=True,subsampling=0); print('saved',b)
