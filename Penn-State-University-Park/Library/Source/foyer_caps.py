"""Clear indoor volumes out of the old exterior proxy and the backing
fragments produced during window installation. Retain roof slopes, jambs
and profiles. The tower landing is only a white study above the UP mark.
"""
from pathlib import Path
import json
from foyer_bayglass import _outside, _meets
import foyer_dormers as wells
from foyer_upper import runs,SECTIONS

# Each roof was a whole closed hip in halls.py. A shorter roof face can
# continue far below a crossing ridge, even into the fourth-floor hall.
# Compute the upper envelope in foyer metres. Never clip to a flat
# horizontal box, since that also removes the exposed outer eaves.
def _hip(x,z,rx,rz,kx,kz,peak):
    return [(k*s if axis==0 else 0.,k*s if axis==1 else 0.,1.,
             peak+k*(r+s*c)-.078)
            for axis,c,r,k in ((0,x,rx,kx),(1,z,rz,kz)) for s in (-1,1)]

ROOFS=(
    _hip(0,2.59,22.63,0,4.46/8.02,4.46/8.9,17.466),
    _hip(0,-13.36,0,5.1,4.46/8.96,4.46/8.35,17.466),
    *[_hip(30.15*s,.84,0,7.2,4.42/6.22,4.42/7.45,17.426) for s in (-1,1)]
)

def _visible(polygon,planes):
    """Convex polygon minus a single hip's subsurface solid."""
    inside=polygon
    visible=[]
    for ax,az,ay,c in planes:
        def dist(p):
            return c-ax*p[0]-az*p[1]-ay*p[2]
        # No interior points at this plane means no actual overlap.
        if all(dist(p)<=1e-7 for p in inside):
            return [polygon]
        a=inside[-1]
        left,right=[],[]
        for b in inside:
            da,db=dist(a),dist(b)
            if da*db<0:
                t=da/(da-db)
                hit=tuple(x+t*(y-x) for x,y in zip(a,b))
                left.append(hit)
                right.append(hit)
            if db>=0:left.append(b)
            if db<=0:right.append(b)
            a=b
        if len(left)<3:return [polygon]
        if len(right)>=3:visible.append(right)
        inside=left
    return visible

def _trim(tri,hip=True):
    # Retain original face indices with barycentric coordinates. This
    # preserves the exterior slate shader, smooth normals and vertex AO.
    shape=[(*p,u,v) for p,(u,v) in zip(tri,((1.,0.),(0.,1.),(0.,0.)))]
    pieces=[shape]
    for planes in (ROOFS if hip else ()):
        pieces=[q for p in pieces for q in _visible(p,planes)]
    # Trim only hidden slate inside the actual dormer shell. Preserve
    # the original vertex weights for colour, normals, and occlusion.
    for window in wells.BOXES:
        if _meets(tri,window):
            pieces=[q for p in pieces for q in _outside(p,window)]
    if len(pieces)==1 and pieces[0] is shape:return None
    result=[]
    for p in pieces:
        for i in range(2,len(p)):
            # Exterior draw buffers are wound A,C,B. Values are weights
            # on the first and second ORIGINAL (A,B,C) vertices.
            for q in (p[0],p[i],p[i-1]):
                result.extend((round(q[3],8),round(q[4],8)))
    return result

def fit(g,remove,origin):
    g.hipCuts={'A':[],'B':[]}
    boxes=[]
    for key,lo,hi in [('3',9.736,12.294),('4',12.392,14.862)]:
        for a,b,c,d in runs(SECTIONS[key]):
            boxes.append(((a-.012,b+.012),(c-.012,d+.012),(lo,hi)))
    boxes.extend([((1.513,6.83),(3.14,4.395),(14.78,16.847)),
                  ((7.85,11.27),(4.58,8.91),(7.26,12.46))])
    for s in [-1,1]:
        boxes.append((tuple(sorted((s*21.933,s*25.267))),(-4.788,-.498),(7.61,12.58)))
    # Trim the old hall ceiling within the thickness of the new upper floor.
    for (name,mat),(v,t,f,_) in list(g.m.items()):
        if name.startswith(('Level ','Attic','Tower','Upper stair')):continue
        if not v:continue
        if 9.744<max(v[2::3])<9.84:
            for j in range(2,len(v),3):v[j]=min(v[j],9.72)
    def clip(tri,limits,material):
        parts=[tri]
        for box in limits:
            parts=[q for p in parts for q in _outside(p,box)]
        if len(parts)==1 and parts[0] is tri:return False
        for q in parts:g.face(q[::-1],material)
        return True
    # Only remove roof faces which are original bottom caps. Keep the
    # pitched outer faces in front of the low perimeter ceiling.
    shell=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))
    g.group('Attic | retained exterior')
    for k in 'AB':
        off=0;cuts=set(remove[k])
        for name,(v,f) in shell[k].items():
            start=off;off+=len(f)
            if name not in ('Halls • Continuous cores','Halls • Masonry','Roof • Intersecting hips','Tower • Lower landing','Roof • Flues and downspouts','Rear • Brick arch','Roof • Gabled dormers'):continue
            pts=[(x,z-origin,h-2.424) for x,z,h in v]
            for i,t in enumerate(f,start):
                if i in cuts:continue
                tri=[pts[m] for m in t]
                if max(p[2] for p in tri)<7.25:continue
                if name=='Roof • Intersecting hips' and max(p[2] for p in tri)>13.015:
                    patch=_trim(tri)
                    if patch is not None:
                        cuts.add(i)
                        if patch:g.hipCuts[k].append((i,patch))
                    continue
                if name=='Roof • Gabled dormers':
                    if 36<=(i-start)%316<48:
                        cuts.add(i)
                        continue
                if clip(tri,boxes,'b6a998' if name.startswith('Halls') else '68696a'):
                    cuts.add(i)
                elif name=='Roof • Gabled dormers' and (i-start)%316<12:
                    # The front of the solid dormer shell sits 10 mm
                    # behind the replacement pane. Keep its outer rim.
                    patch=_trim(tri,False)
                    if patch is not None:
                        cuts.add(i)
                        if patch:g.hipCuts[k].append((i,patch))
        remove[k]=sorted(cuts)
    for (name,mat),(v,uv,f,_) in list(g.m.items()):
        if 'backing' not in name.lower() and 'masonry returns' not in name.lower() and name!='Gallery | north wing side reveals':continue
        if not v or max(v[2::3])<7.25:continue
        keep=[]
        for j in range(0,len(f),3):
            pts=[v[3*m:3*m+3] for m in f[j:j+3]]
            if max(p[2] for p in pts)<7.25 or not clip(pts,boxes,mat):keep.extend(f[j:j+3])
        f[:]=keep
    wells.trim(g)
