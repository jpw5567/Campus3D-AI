"""Exterior stair on the lawn side of 018.

Sheet 2 shows an arrow and a drafting break. Sheet 4 shows the same
west-facing run outside the room wall, descending at the west end.
The present model has a terrace over that strip. Keep that existing
deck above the route pending an exterior photograph. The opening runs
out under its west end. All rises and finishes here are estimates.
"""
from pathlib import Path
import json
from foyer_bayglass import _outside

H, TOP = -3.347, -2.233
NORTH, SOUTH = 15.16, 16.46
START, WEST, EAST = -31.46, -36.08, -28.89
CZ = (NORTH+SOUTH)*.5
BACK = 13.88
CX = -30.13
HALF = .55
RISE = (TOP-H)/11

def cut(g,remove,origin):
    # Floor of the old terrace starts at -.124. Trim its buried retaining
    # solids only. The smaller box opens the thick wall behind the 018 leaf.
    cuts=[((WEST-.015,EAST+.025),(NORTH-.018,SOUTH+.004),(H-.03,-.137)),
          ((CX-HALF-.015,CX+HALF+.015),(BACK-.08,NORTH+.03),(H-.03,H+2.235))]
    def pieces(tri):
        out=[tri]
        for b in cuts:
            out=[piece for p in out for piece in _outside(p,b)]
        return out
    raw=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))
    g.group('Level B | 018 exterior cut')
    for code in 'ABC':
        masked=set(remove.get(code,[]))
        offset=0
        for name,(v,F) in raw[code].items():
            start=offset
            offset+=len(F)
            if name not in ('Halls • Continuous cores','Halls • Masonry','Terrace • Retaining walls'):
                continue
            pts=[(x,z-origin,y-2.424) for x,z,y in v]
            for i,f in enumerate(F,start):
                if i in masked:continue
                tri=[pts[j] for j in f]
                out=pieces(tri)
                if len(out)==1 and out[0] is tri:continue
                masked.add(i)
                for p in out:g.face(p,'b6a998')
        remove[code]=sorted(masked)
    # Some previously cut masonry triangles are already in the interior
    # mesh rather than in the outer shell. Preserve their material.
    for (name,m),(v,uv,F,ids) in list(g.m.items()):
        if not ('masonry' in name.lower() or 'cut backing' in name.lower()):continue
        keep=[]
        for j in range(0,len(F),3):
            tri=[v[u*3:u*3+3] for u in F[j:j+3]]
            out=pieces(tri)
            if len(out)==1 and out[0] is tri:keep.extend(F[j:j+3])
            else:
                for p in out:g.face(p,m)
        F[:]=keep

def fit(g,L,remove,origin):
    cut(g,remove,origin)
    g.group('Level B | 018 door reveal')
    B=g.box
    a,b=CX-HALF,CX+HALF
    d=NORTH-BACK
    B(CX,BACK+d/2,H-.064,2*HALF,d,.128,'paper')
    B(CX,BACK+d/2,H+2.16,2*HALF,d,.086,'paper')
    for x in (a,b):
        B(x,BACK+d/2,H+1.09,.085,d,2.18,'paper')
        L.walls.append([x,BACK,x,NORTH])
    # The turning space is beyond the facade, clear of all of 117.
    # No plan break is rendered as a physical wall.
    g.group('Level B | 018 areaway')
    soffit=-.129
    B((WEST+EAST)/2,CZ,soffit-.019,EAST-WEST,SOUTH-NORTH-.046,.038,'paper')
    for x0,x1,z in [(WEST,a,NORTH),(b,EAST,NORTH),(WEST,EAST,SOUTH)]:
        L.walls.append([x0,z,x1,z])
        B((x0+x1)/2,z,(H+soffit)/2,x1-x0,.062,soffit-H,'paper')
    L.walls.append([EAST,NORTH,EAST,SOUTH])
    B(EAST,CZ,(H+soffit)/2,.067,SOUTH-NORTH-.046,soffit-H,'paper')
    B((START+EAST)/2,CZ,H-.078,EAST-START,SOUTH-NORTH,.156,'paper')
    B((START+EAST)/2+.75,CZ,H+.0006,.16,SOUTH-NORTH-.065,.0012,'rule')
    g.group('Level B | 018 outside stair')
    for i in range(11):
        x=START-.33*i
        y=H+RISE*(i+1)
        w=.33 if i<10 else x-WEST
        B(x-w/2,CZ,y-.084,w,SOUTH-NORTH,.168,'paper')
        B(x-.014,CZ,y+.001,.028,SOUTH-NORTH-.069,.002,'rule')
    # Blend into the existing terrain just below ground level. The DEM
    # steps up by about 14 cm from its drawn grass to the player support.
    B(WEST-.187,CZ,TOP-.162,.374,SOUTH-NORTH,.324,'paper')
    g.group('Level B | 018 handrails')
    for s in (-1,1):
        z=CZ+s*.499
        line=[(START+.207,z,H+.954),(START,z,H+.954),
              (START-3.30,z,TOP+.954),(WEST+.22,z,TOP+.954)]
        for l,r in zip(line,line[1:]):g.rod(l,r,.023,'pencil',8)
        for x,_,y in [line[0],line[-1]]:
            g.rod((x,z,y),(x,z+s*.126,y),.023,'pencil',8)
        for i in (0,3,7,10):
            x=START-i*.33
            y=H+.954+(TOP-H)*i/10
            g.rod((x,z,y-.082),(x,z,y),.014,'rule',6)
            g.rod((x,z,y-.082),(x,z+s*.126,y-.082),.014,'rule',6)
