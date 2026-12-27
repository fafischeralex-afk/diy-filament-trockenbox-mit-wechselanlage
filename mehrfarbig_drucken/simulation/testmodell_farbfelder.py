#!/usr/bin/env python3
# Testmodell: 6 Farben, 3MF im PrusaSlicer-Format (ein Objekt, mehrere Teile mit je eigenem Extruder)
import trimesh, numpy as np, zipfile, sys
colors=['#E6261F','#F7D038','#34BB3F','#2F6FDE','#FFFFFF','#111111']
parts=[]
# Grundplatte (weiss) + 5 Farbfelder, die im selben Layer liegen -> echte Farbwechsel in jeder Schicht
for i in range(6):
    b=trimesh.creation.box(extents=(12,24,3)); b.apply_translation((i*12+6,12,1.5)); parts.append(b)
verts=[];tris=[];vol=[];off=0;t0=0
for m in parts:
    verts+= [tuple(v) for v in m.vertices]; tris+=[tuple(f+off) for f in m.faces]
    vol.append((t0,t0+len(m.faces)-1)); t0+=len(m.faces); off+=len(m.vertices)
model='<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">\n<metadata name="slic3rpe:Version3mf">1</metadata>\n<resources><object id="1" type="model"><mesh><vertices>'
model+=''.join('<vertex x="%.5f" y="%.5f" z="%.5f"/>'%v for v in verts)+'</vertices><triangles>'
model+=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%t for t in tris)+'</triangles></mesh></object></resources>\n<build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 86 110 0" printable="1"/></build></model>'
cfg='<?xml version="1.0" encoding="UTF-8"?>\n<config>\n<object id="1" instances_count="1">\n<metadata type="object" key="name" value="farbtest"/>\n'
for i,(a,b) in enumerate(vol):
    cfg+='<volume firstid="%d" lastid="%d"><metadata type="volume" key="name" value="feld%d"/><metadata type="volume" key="volume_type" value="ModelPart"/><metadata type="volume" key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/><metadata type="volume" key="extruder" value="%d"/></volume>\n'%(a,b,i,i+1)
cfg+='</object></config>'
with zipfile.ZipFile('farbtest.3mf','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    z.writestr('3D/3dmodel.model',model); z.writestr('Metadata/Slic3r_PE_model.config',cfg)
print('ok',len(verts),len(tris))
