#!/usr/bin/env python3
"""One-metre cabinet: can every spool be lifted out to the front? 2D path over the front support, least clearance to everything above. y,z in mm."""
import math
ROWS=[118,372,634]; LOADED={1,2}; HALF=42; RT=10.65; ZL=918; YC=178; Y0=146
D=(84,26,32.5); I=(-66,26,19.5)                       # rear drive drum, front idler: y, z above the pipe axis, radius
BOX_TOP=float(__import__('sys').argv[1]) if len(__import__('sys').argv)>1 else 1e9
def rest(R,loaded):
    if not loaded: return 0, math.sqrt((R+RT)**2-HALF**2)
    a,b=R+I[2],R+D[2]; L=D[0]-I[0]; s=(a*a-b*b+L*L)/(2*L); return I[0]+s, I[1]+math.sqrt(a*a-s*s)
def path(R,loaded):
    y,z=rest(R,loaded); fy,fz,fr=(I[0],I[1],I[2]) if loaded else (-HALF,0,RT)
    while y>fy: yield y,fz+math.sqrt(max((R+fr)**2-(y-fy)**2,0)); y-=.25
    top=fz+R+fr
    while y>-160: yield y,top; y-=.5
for r,z0 in enumerate(ROWS):
    loaded=r in LOADED
    for d in (165,200,205):
        R=d/2; worst=(1e9,None); dry=1e9
        for y,z in path(R,loaded):
            yy,zz=Y0+y,z0+z; c=[]
            if r<2:
                zu=ROWS[r+1]
                c+=[(math.hypot(yy-(Y0+s*HALF),zz-zu)-R-RT,'pipe above') for s in (-1,1)]
                c+=[(math.hypot(yy-(Y0+I[0]),zz-(zu+I[1]))-R-22.5,'front drum above'),(math.hypot(yy-(Y0+D[0]),zz-(zu+D[1]))-R-36.6,'rear drum above')]
            else:
                for name,(y1,y2,zb) in {'lane lights':(144.5,146.5,ZL-35),'beam':(146.5,166.5,ZL-35),'lanes':(166.5,220,ZL-35),'display':(132,146,ZL-15-18),'controller':(138,198,ZL-15),'end holder':(133,167,ZL-15),'belt motor':(93,133,ZL+20.65-21.15)}.items():
                    dy=max(y1-yy,0,yy-y2); c.append((math.hypot(dy,zb-zz)-R if zb>zz else -1,name))
            if r==0: dry=min(dry,BOX_TOP-(zz+R))
            worst=min(worst,min(c))
        print(f'row {r} d{d}: least clearance {worst[0]:5.1f} mm at {worst[1]}'+(f'; under the dryer ceiling {dry:.1f} mm' if r==0 and BOX_TOP<1e8 else ''))
