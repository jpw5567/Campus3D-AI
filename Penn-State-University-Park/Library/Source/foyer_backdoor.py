"""Rear doorway under the gooseneck lantern. Open the existing wooden
leaves and clear the dressed plinth, three backing planes and glazing.
Exterior axes from entries.portal. Interior depth/swing are estimates.
"""
from pathlib import Path
import json
from foyer_bayglass import _outside

def fit(g,hinges,remove,origin):
    shell=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))
    for code,s in [('A',-1),('B',1)]:
        offset=0
        cuts=set(remove[code])
        name='North exit | '+('west' if s<0 else 'east')+' leaf'
        # Hinge sits just inside the outer jamb. Both leaves swing to the walk.
        hinges[name]=[s*.887,-26.305,-s,'garden',0,-26.252,0]
        box=((-1.002,1.002),(-26.77,-25.25),(-.149,3.243))
        found=0
        for label,(v,faces) in shell[code].items():
            start=offset
            offset+=len(faces)
            if label not in ('Halls • Masonry','Halls • Continuous cores',
                             'North • Fanlight glass','North • Bowed pulls','North • Panelled leaves'):
                continue
            local=[(x,z-origin,y-2.424) for x,z,y in v]
            for i,face in enumerate(faces,start):
                if i in cuts:continue
                pts=[local[j] for j in face]
                if min(p[1] for p in pts)>-25.25 or max(p[1] for p in pts)<-26.77:continue
                if min(abs(p[0]) for p in pts)>1.01:continue
                if label.startswith('North'):
                    if not all(abs(x)<1.005 and -26.54<z<-26.12 for x,z,y in pts):continue
                    cuts.add(i)
                    if label.endswith('glass'): continue
                    g.group(name)
                    # Pull back the hinge edge by 2 cm to clear the jamb all
                    # the way through the quarter turn. Raised panels stay.
                    g.face([(s*min(.884,abs(x)),z,y+.014) for x,z,y in pts],
                           'brass' if label.endswith('pulls') else 'b88f5e' if min(z for x,z,y in pts)<-26.31 else 'wood')
                    found+=1
                else:
                    pieces=_outside(pts,box)
                    if len(pieces)==1 and pieces[0] is pts:continue
                    cuts.add(i)
                    g.group('North exit | cut backing')
                    for piece in pieces:g.face(piece,'b6a998')
        assert found>500,(found,code)
        remove[code]=sorted(cuts)
        g.group('North exit | threshold')
        # Inner molding with its own handle on the room side.
        g.group(name)
        for y in (.875,1.162):
            g.rod((s*.129,-26.213,y),(s*.129,-26.136,y),.014,'brass',8)
        g.rod((s*.129,-26.136,.875),(s*.129,-26.136,1.162),.016,'brass',10)
        g.group('North exit | reveal')
        g.box(s*.971,-25.713,1.57,.086,.907,3.346,'paper')
        g.box(s*.923,-25.714,1.58,.024,.904,3.33,'rule')
        g.box(s*.972,-25.239,1.623,.11,.052,3.246,'rule')
    g.group('North exit | transom')
    g.face([(x,-26.243,y) for x,y in [(-.965,2.655),(.965,2.655),(.965,3.238),(-.965,3.238)]],'crystal')
    g.box(0,-25.744,3.289,2.,1.015,.095,'paper')
    g.box(0,-25.256,3.233,2.055,.072,.064,'rule')
    g.box(0,-26.169,2.627,1.824,.065,.066,'wood')
    g.group('North exit | threshold')
    # A shallow saddle covers the seam between the original tread and the ramp.
    def ramp(q):
        return [(x,z,y+q) for x,z,y in [(-.995,-26.194,-.084),(.995,-26.194,-.084),(.995,-25.26,0),(-.995,-25.26,0)]]
    g.loft(ramp(-.105),ramp(0),'paper')
    g.box(0,-26.434,-.102,1.85,.489,.038,'limestone')
    g.box(0,-26.178,-.084,1.853,.042,.015,'brass')
