"""Under-stair walks to the two surveyed north court landings.

The first-floor diagrams (sheets 3 and 4) show the exit direction at
each return stair. The court opening, sill and stoop are in entries.py.
There is no measured section through this junction. Floor pitch, soffit,
returns and outward swing are proposed connections in white study finish.
"""
import json
from pathlib import Path
from foyer_exits import shift
from foyer_side_detail import paired
from foyer_bayglass import _outside
from foyer_wings import FRONT, LANDING, BACK


def _cut(g,side,shell,remove,origin):
    # Preserve original cut-stone surround, rebated jambs, sill, arch and
    # fanlight. Cut through the horizontal stone belt and all layers of
    # masonry at the exit. Some large core faces were already split by
    # the window/central exit installer and now belong to an inside mesh.
    bounds=(tuple(sorted((side*21.978,side*23.822))),(-6.2,-4.53),(-.146,2.532))
    count=offset=0
    g.group('Court exits | masonry returns')
    for label,(v,faces) in shell.items():
        start=offset
        offset+=len(faces)
        door=label in ('North • Panelled leaves','North • Bowed pulls')
        if not door and label not in ('Halls • Masonry','Halls • Continuous cores'):
            continue
        local=[(x,z-origin,y-2.424) for x,z,y in v]
        for j,f in enumerate(faces,start):
            if j in remove:continue
            pts=[local[n] for n in f]
            if door:
                if all(abs(x-side*22.9)<.84 and -6.1<z<-5.68 for x,z,y in pts):
                    remove.add(j)
                    count+=1
                continue
            parts=_outside(pts,bounds)
            if len(parts)==1 and parts[0] is pts:continue
            remove.add(j)
            for part in parts:g.face(part,'b6a998')
    assert count==1456,(side,count)
    for (section,mat),(v,uv,F,ids) in list(g.m.items()):
        if not section.endswith(('masonry backing','cut backing')):continue
        kept=[]
        for i in range(0,len(F),3):
            pts=[v[j*3:j*3+3] for j in F[i:i+3]]
            parts=_outside(pts,bounds)
            if len(parts)==1 and parts[0] is pts:
                kept.extend(F[i:i+3])
            else:
                for part in parts:g.face(part,mat)
        F[:]=kept


def _passage(g,s,hinges):
    cx=s*22.90
    room=('East' if s>0 else 'West')+' court | under stair'
    g.group(room)
    def P(d,q,y):
        if g.current==room and abs(d-35.7585)<.023:d=71.585-d
        return cx+q,30.04-d,y
    def B(d,q,y,w,b,h,m):
        if m=='oak' and g.current==room:d-=.120
        if m=='brass' and abs(q)>.76:d=71.585-d
        g.box(*P(d,q,y),b,w,h,m)
    # The original north portal has the same 1.630 m clear jamb spacing
    # as the west vestibule. Set the pivot on the *outside* arris to put
    # the leaf swing clear of the low slab above the passage.
    def leafname(_,k,kind):return room+' leaf '+str(k)
    tmp={}
    paired(g,P,B,-1,0,tmp,room,leafname,True)
    for name,(_,q,dir,kind) in tmp.items():
        hinges[name]=[cx+q,-5.7865,dir,'court',cx,-5.7865,0]
    g.group(room+' lining')
    def line(a,d):return s*a,shift(s*a)-d
    # The upper return is wider than the escape walk underneath it.
    # The basement flight rises to the right of this wall.
    left,right=21.93,23.175
    def pair(d):return [line(a,d) for a in (left,right)]
    # Meet the existing slab and the landing at their exact bearing.
    start=pair(FRONT)
    bend=pair(LANDING)
    end=pair(BACK)
    jamb=[(s*a,-5.6365) for a in (21.994,23.806)]
    def flat(a,b,h1,h2,t,m):
        ring=[(*a[0],h1),(*a[1],h1),(*b[1],h2),(*b[0],h2)]
        g.loft([(x,z,y-t) for x,z,y in ring],ring,m)
    flat(start,bend,-.002,-.1015,.105,'paper')
    flat(bend,end,-.1015,-.1015,.105,'paper')
    flat(end,jamb,-.1015,-.1015,.105,'paper')
    flat(end,jamb,2.16,2.16,.115,'paper')
    # Seal the recess between the lower soffit and the taller arched head.
    g.box(cx,-5.604,2.769,1.833,.066,1.448,'paper')
    for j,k in enumerate((-1,1)):
        def edge(p):return (*p[j],-.13)
        a,b=edge(end),edge(jamb)
        wall=[a,b,(*b[:2],2.16),(*a[:2],2.16)]
        g.loft(wall,[(x+k*s*.121,z,y) for x,z,y in wall],'paper')
        # Low trim closes the underside of the inside wall by the ramp.
        for p,q,y,u in ((start,bend,-.002,-.1015),(bend,end,-.1015,-.1015)):
            def section(a,h):
                x,z=a[j]
                return [(x+k*s*delta,z,h+height) for delta,height in
                        ((-.017,-.039),(.043,-.039),(.043,.148),(-.017,.148))]
            g.loft(section(p,y),section(q,u),'rule')
        g.box(cx+k*.864,-5.659,1.19,.088,.145,2.59,'wood')
    g.box(cx,-5.6365,-.101,1.797,.045,.009,'brass')


def fit(g,hinges,remove,origin):
    shell=json.loads(Path(__file__).with_name('geometry.json').read_text('utf8'))
    for code,s in [('A',-1),('B',1)]:
        cuts=set(remove[code])
        _cut(g,s,shell[code],cuts,origin)
        remove[code]=sorted(cuts)
        _passage(g,s,hinges)
