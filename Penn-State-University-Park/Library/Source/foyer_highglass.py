"""Third-storey sightlines through Old Main's existing exterior.

The model's upper sashes are short, and the central lights belong to both
halves of the building. Read the actual painted units from the original
glass faces. Cut only the lining and the masonry behind those panes. The
lower floor installers sometimes already replaced large shared backing
faces, so those pieces need the same cuts as the original shell.
"""
from pathlib import Path
import json
from foyer_bayglass import _outside, _meets, GLASS, BACKING


# Exact third-storey glass depths in local metres, paired to inside walls.
# The twin short side runs on the tall ends turn inward to the recess.
DEPTHS = {0: {8.468:7.90, 24.482:25.43, 35.818:34.94},
          1: {-26.278:-25.26, -13.278:-12.18, -5.778:-4.87,
              10.958:10.03, 14.958:13.88}}
LOW,HIGH=9.829,11.555


def panels(shell,origin,remove):
    result=set()
    for code in 'AB':
        offset=0
        cuts=set(remove[code])
        for title,(v,f) in shell[code].items():
            if title!=GLASS:
                offset+=len(f)
                continue
            for j,face in enumerate(f,offset):
                tri=[(v[i][0],v[i][1]-origin,v[i][2]-2.424) for i in face]
                if not all(LOW-.001<=h<=HIGH+.001 for x,z,h in tri):continue
                cuts.add(j)
                # Each full pane has two broad faces (10 or 12 triangles
                # counting their thickness). Ignore thin edges and top.
                for axis in (0,1):
                    a,b=zip(*[(p[axis],p[1-axis]) for p in tri])
                    if max(a)-min(a)>.0001 or max(b)-min(b)<.45:continue
                    outer=a[0]
                    sign=-1 if not axis and outer<0 else 1
                    base=min(DEPTHS[axis],key=lambda t:abs(sign*outer-t))
                    if abs(sign*outer-base)>.012:
                        raise ValueError(('Unexpected upper wall plane',axis,outer))
                    c=round((min(b)+max(b))/2,4)
                    if axis and abs(c)<.55:c=0.
                    result.add((axis,sign*DEPTHS[axis][base],sign*base,c))
            break
        remove[code]=sorted(cuts)
    return sorted(result)


def cutting_box(axis,inside,pane,c):
    # Old rear core faces are 12 cm inside the fitted wall on this level.
    depth=(min(inside,pane)-.21,max(inside,pane)+.21)
    span=(c-.516,c+.516)
    return (*((depth,span) if not axis else (span,depth)),(LOW+.014,HIGH-.014))


def lining(g,axis,inside,pane,c):
    sign=1 if pane>inside else -1
    depth=abs(pane-inside)
    def point(u,d,y):
        k=inside+sign*d
        return (k,c+u,y) if not axis else (c+u,k,y)
    def box(u,a,b,y,w,h,m):
        x,z,_=point(u,(a+b)/2,y)
        g.box(x,z,y,w if axis else b-a,b-a if axis else w,h,m)
    g.group('Level 3 | sash reveals')
    # The sides extend into the backing, never into the existing bars.
    middle=(LOW+HIGH)*.5
    end=depth-.013
    for k in (-1,1):
        box(k*.518,-.018,end,middle,.040,HIGH-LOW-.019,'paper')
        box(k*.533,-.032,-.014,middle,.036,HIGH-LOW+.053,'rule')
    box(0,-.021,end,HIGH-.021,1.036,.047,'paper')
    box(0,-.062,end,LOW+.026,1.079,.052,'rule')
    box(0,-.026,-.009,HIGH+.013,1.105,.033,'rule')
    g.group('Level 3 | sash glass')
    g.face([point(u,depth,y) for u,y in
            [(-.545,LOW),(.545,LOW),(.545,HIGH),(-.545,HIGH)]],'crystal')


def trimmed(tri,boxes):
    heights=[p[2] for p in tri]
    if min(heights)>=HIGH or max(heights)<=LOW:return None
    pieces=[tri]
    for box in boxes:
        if _meets(tri,box):
            pieces=[piece for p in pieces for piece in _outside(p,box)]
    if len(pieces)==1 and pieces[0] is tri:return None
    return pieces


def fit(g,remove,origin):
    original=g.current
    shell=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))
    lights=panels(shell,origin,remove)
    if len(lights)!=70:raise ValueError(('Check third-floor panes',len(lights)))
    boxes=[cutting_box(*q) for q in lights]
    lined=False
    # First cut the new room lining and all reused strips from earlier work.
    # Interior source faces already have reversed winding in Model.m.
    for (name,m),(v,uv,F,ids) in list(g.m.items()):
        envelope=(name=='Level 3 | plan envelope')
        if not envelope and name!='Gallery | north wing side reveals' and not name.endswith(
            ('masonry returns','masonry backing','cut backing')):
            continue
        if not v or max(v[2::3])<LOW:continue
        g.group('Level 3 | window surrounds' if envelope else 'Level 3 | trimmed backing')
        keep=[]
        for j in range(0,len(F),3):
            tri=[v[k*3:k*3+3] for k in F[j:j+3]]
            pieces=trimmed(tri,boxes)
            if pieces is None:
                keep.extend(F[j:j+3])
            else:
                if envelope:lined=True
                for piece in pieces:g.face(piece[::-1],m)
        F[:]=keep
    if not lined:raise ValueError('Third-floor glazing needs the Level 3 | plan envelope group')
    # Then the original external masonry, excluding triangles already removed.
    for code in 'AB':
        g.group('Level 3 | masonry backing')
        offset=0
        cuts=set(remove[code])
        for name,(vertices,faces) in shell[code].items():
            if name in BACKING:
                positions=[(x,z-origin,y-2.424) for x,z,y in vertices]
                for j,face in enumerate(faces,offset):
                    if j in cuts:continue
                    tri=[positions[i] for i in face]
                    pieces=trimmed(tri,boxes)
                    if pieces is None:continue
                    cuts.add(j)
                    for poly in pieces:g.face(poly,'b6a998')
            offset+=len(faces)
        remove[code]=sorted(cuts)
    for light in lights:lining(g,*light)
    g.group(original)
    print('Third-floor clear sash bays',len(lights))
    return lights
