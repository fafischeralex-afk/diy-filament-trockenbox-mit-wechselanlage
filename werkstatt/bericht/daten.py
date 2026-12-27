#!/usr/bin/env python3
"""Turns the exported shapes into a compact file for the picture: one entry per body with matrix, material and a colour per face."""
import json, re, os, sys
from pathlib import Path
HERE=Path(__file__).resolve().parent; P=HERE.parents[1]/'3d_modell'/'online_modell'
def colours(f):
    out={}; core=None
    for m in re.finditer(r'^\s*color\s+([\w\.\[\]\(\)]+)\s+"(#[0-9a-fA-F]{6})"',open(P/(f+'.txt'),encoding='utf8').read(),re.M):
        out[re.split(r'[.\[]',m[1])[0]]=m[2]
        if m[1].startswith('spool.side'): core=m[2]
    return out,core
for name in ('offen','zu'):
    d=json.load(open(HERE/(name+'.json'))); C={}; B=[]
    for b in d['bodies']:
        f=b['file']; C.setdefault(f,colours(f)); own,core=C[f]; sh=d['shapes'][b['shape']]; cols=[]
        for face,info in zip(sh['faces'],b['faces']):
            c=b['color']
            for ft in info['features']:
                if ft in own and not core: c=own[ft]
            if core and not (face['kind']=='cylinder' and abs(face.get('radius',0)-94)<8.1): c=core
            cols.append([face['first'],face['count'],c])
        B.append(dict(id=b['id'].split('#')[1],file=f[:-5],shape=b['shape'],m=b['matrix'],mat=b['material'],cols=cols))
    json.dump(dict(bodies=B,shapes={k:dict(p=v['positions'],n=v['normals'],i=v['indices']) for k,v in d['shapes'].items()}),open(HERE/(name+'.scene.json'),'w'))
    print(name,len(B),os.path.getsize(HERE/(name+'.scene.json'))//1000,'kB', {k:v for k,v in list(C.items()) if v[0]} if name=='offen' and '-v' in sys.argv else '')
