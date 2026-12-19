"""Level B • Old Main west wing window studies.

The seven west and three rear wells follow the openings on sheet 2. The
sash centers align with the bays overhead. Heights and divisions are
estimated. Well caps follow the campus DEM at the outer wall. No windows
are assumed across the 018 stair in this elevation study.
"""
from pathlib import Path
import json
from foyer_bayglass import _outside, _meets

# axis, center, local grade at well. Foyer axes run east and south.
BAYS=[(0,c,h) for c,h in zip((-10.26,-7.10,-3.99,-.817,5.428,8.578,11.776),
                             (-1.12,-1.249,-1.370,-1.486,-1.719,-1.880,-2.098))]
BAYS+=[(1,c,h) for c,h in zip((-33.17,-30.15,-27.13),(-.865,-.762,-.723))]
FACE=(-36.,-13.46)
INSIDE=(-34.94,-12.18)
BOTTOM,TOP=-2.112,-.604
R=.642
PANE=.183

def aperture(axis,c):
    depth=(FACE[axis]-.05,INSIDE[axis]+.105)
    span=(c-R,c+R)
    return (span,depth,(BOTTOM,TOP)) if axis else (depth,span,(BOTTOM,TOP))

CUTS=[aperture(a,c) for a,c,h in BAYS]

def _cut(q):
    pieces=[q]
    for box in CUTS:
        if _meets(q,box):
            pieces=[r for p in pieces for r in _outside(p,box)]
    return pieces

def _slice(g,remove,origin):
    # Lower cuts may cross a triangle already split at an upper opening.
    # Split only extant backing, then surviving triangles in the original.
    for (name,m),(verts,uv,I,ids) in list(g.m.items()):
        if name not in ('Level B | plan walls','Level B | masonry edges','Level B | 018 exterior cut') and 'backing' not in name:
            continue
        if not verts or min(verts[0::3])>-26 or min(verts[2::3])>TOP:continue
        g.group('Basement wells | lining' if m=='paper' else 'Basement wells | exterior backing')
        kept=[]
        for j in range(0,len(I),3):
            tri=[verts[3*i:3*i+3] for i in I[j:j+3]]
            if min(v[2] for v in tri)>TOP or min(v[0] for v in tri)>-26:
                kept.extend(I[j:j+3]);continue
            parts=_cut(tri)
            if len(parts)==1 and parts[0] is tri:kept.extend(I[j:j+3])
            else:
                for p in parts:g.face(p,m)
        I[:]=kept
    a=json.loads(Path(__file__).with_name('geometry.json').read_text(encoding='utf8'))['A']
    g.group('Basement wells | exterior backing')
    masked=set(remove['A'])
    offset=0
    for name,(v,F) in a.items():
        if name in ('Halls • Continuous cores','Halls • Masonry','Terrace • Retaining walls'):
            verts=[(x,z-origin,y-2.424) for x,z,y in v]
            for j,f in enumerate(F,offset):
                if j in masked:continue
                tri=[verts[i] for i in f]
                if min(v[2] for v in tri)>TOP or min(v[0] for v in tri)>-26:continue
                parts=_cut(tri)
                if len(parts)==1 and parts[0] is tri:continue
                masked.add(j)
                for p in parts:g.face(p,'b6a998')
        offset+=len(F)
    remove['A']=sorted(masked)

def _bay(g,axis,c,h):
    # u is along the wall, d inward from the exterior masonry.
    length=INSIDE[axis]-FACE[axis]-.057
    def pos(u,d,y):
        return (c+u,FACE[axis]+d,y) if axis else (FACE[axis]+d,c+u,y)
    def box(u,d,y,w,t,k,m):
        g.box(*pos(u,d,y),w if axis else t,t if axis else w,k,m)
    g.group('Basement wells | splayed reveals')
    for s in (-1,1):
        for u,v,a,b,m in ((R,.57,length,.255,'paper'),(.57,.57,.255,.124,'rule'),(.57,.604,.124,0,'bda583')):
            g.face([pos(s*q,d,y) for q,d,y in ((u,a,BOTTOM),(v,b,BOTTOM),(v,b,TOP),(u,a,TOP))],m)
        # Fill the shallow shoulder beyond the splayed exterior reveal.
        g.face([pos(u*s,0,y) for u,y in ((.604,BOTTOM),(R,BOTTOM),(R,TOP),(.604,TOP))],'bda583')
    for y in (BOTTOM,TOP):
        g.face([pos(u,d,y) for u,d in ((-R,0),(R,0),(R,length),(-R,length))],'paper')
    box(0,.004,BOTTOM-.038,1.397,.21,.076,'c9b495')
    box(0,length-.026,BOTTOM-.018,1.365,.164,.036,'rule')
    g.group('Basement wells | sash')
    mid=(TOP+BOTTOM)/2
    for s in (-1,1):
        box(s*.536,PANE,mid,.069,.128,TOP-BOTTOM+.008,'eee6d2')
        box(0,PANE,mid+s*((TOP-BOTTOM)/2-.032),1.009,.128,.072,'eee6d2')
    box(0,PANE-.012,mid,1.01,.078,.049,'e1d6b8')
    box(0,PANE,mid,.032,.049,TOP-BOTTOM-.134,'eee6d2')
    g.group('Basement wells | glazing')
    # Four separated panels. Keep bars out of the transparent surfaces.
    for a,b in ((-.503,-.015),(.015,.503)):
        for k,l in ((BOTTOM+.067,mid-.024),(mid+.024,TOP-.067)):
            g.face([pos(u,PANE,y) for u,y in ((a,k),(b,k),(b,l),(a,l))],'crystal')
    g.group('Basement wells | stone and iron')
    cap=h+.111
    # The DEM is clipped to a depth of .864 and an overall width of 1.70.
    toe=BOTTOM-.308
    box(0,-.848,(cap+toe)/2,1.848,.158,cap-toe,'998470')
    box(0,-.38,toe+.048,1.64,.812,.096,'594f43')
    box(0,-.848,cap+.014,1.877,.184,.028,'bba98e')
    for s in (-1,1):
        box(.842*s,-.354,(cap+toe)/2,.159,.83,cap-toe,'998470')
        box(.842*s,-.35,cap+.014,.179,.811,.028,'bba98e')
    for k in range(-8,9):
        box(k*.088,-.403,cap-.036,.013,.748,.034,'414545')
    for d in (-.039,-.383,-.753):
        box(0,d,cap-.057,1.557,.026,.047,'414545')

def fit(g,remove,origin):
    _slice(g,remove,origin)
    for axis,c,h in BAYS:_bay(g,axis,c,h)

def project(raw):
    """Show the projected sash in plan, even though the sill is above the cut."""
    walls,glass=raw
    for a,c,h in BAYS:
        def xy(u,t):return (c+u,t) if a else (t,c+u)
        glass.append((xy(-.60,FACE[a]+PANE),xy(.60,FACE[a]+PANE)))
        for s in (-1,1):
            walls.append((xy(.6*s,FACE[a]+PANE),xy(.64*s,INSIDE[a])))
