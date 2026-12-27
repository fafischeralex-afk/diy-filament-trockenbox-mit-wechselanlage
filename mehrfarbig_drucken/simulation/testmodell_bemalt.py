#!/usr/bin/env python3
# Bemaltes Testmodell: EIN Koerper, Farben als Malerei auf der Oberflaeche (PrusaSlicer-Format), Farbwerte stehen in der Datei selbst
import trimesh, numpy as np, zipfile, math
colors=['#E6261F','#F7D038','#34BB3F','#2F6FDE','#FFFFFF','#111111']
m=trimesh.creation.cylinder(radius=18,height=14,sections=96); m=m.subdivide(); m.apply_translation((0,0,7))
code=lambda n: {1:'4',2:'8'}.get(n) or '%XC'%(n-3)
tri=''
for f in m.faces:
    c=m.vertices[f].mean(axis=0); a=(math.degrees(math.atan2(c[1],c[0]))+360)%360
    tri+='<triangle v1="%d" v2="%d" v3="%d" slic3rpe:mmu_segmentation="%s"/>'%(*f,code(int(a//60)+1))
model='<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:slic3rpe="http://schemas.slic3r.org/3mf/2017/06">\n<metadata name="slic3rpe:Version3mf">1</metadata>\n<metadata name="slic3rpe:MmPaintingVersion">1</metadata>\n<resources><object id="1" type="model"><mesh><vertices>'
model+=''.join('<vertex x="%.5f" y="%.5f" z="%.5f"/>'%tuple(v) for v in m.vertices)+'</vertices><triangles>'+tri+'</triangles></mesh></object></resources>\n<build><item objectid="1" transform="1 0 0 0 1 0 0 0 1 120 120 0" printable="1"/></build></model>'
cfg='<?xml version="1.0" encoding="UTF-8"?>\n<config>\n<object id="1" instances_count="1"><metadata type="object" key="name" value="bemalt"/><metadata type="object" key="extruder" value="1"/><volume firstid="0" lastid="%d"><metadata type="volume" key="name" value="bemalt"/><metadata type="volume" key="volume_type" value="ModelPart"/><metadata type="volume" key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/></volume></object></config>'%(len(m.faces)-1)
pe='; extruder_colour = %s\n; filament_colour = %s\n'%(';'.join(colors),';'.join(colors))
with zipfile.ZipFile('bemalt.3mf','w',zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
    z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
    z.writestr('3D/3dmodel.model',model); z.writestr('Metadata/Slic3r_PE_model.config',cfg); z.writestr('Metadata/Slic3r_PE.config',pe)
print('ok',len(m.faces))
