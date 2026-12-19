"""Old Main, two provisional connections from the basement to the first floor.

The paired B/1 plans show stairs by 017 and 007. The landing height, number
of risers and flight widths are estimates. The inner court path and the
existing turn to the second floor share the shaft. The basement outer lane
climbs to the north, then returns in the middle lane facing the south.
"""
from foyer_bayglass import _outside
from foyer_exits import shift

H=-3.347
RISE=-H/20
TURN=H+RISE*9
A,B,C,D=23.205,24.045,24.13,25.27
FRONT=-.69
BACK=-3.49
END=-4.59

def lines(first=False):
    pieces=[]
    for s in (-1,1):
        for a,b,count in ((A,B,11),(C,D,9)):
            if first and a==C:
                for i in range(12):
                    z=-1.925-i*.26
                    pieces.append(((s*a,z+shift(s*a)),(s*b,z+shift(s*b))))
            else:
                for i in range(count):
                    z=FRONT+(BACK-FRONT)*i/count
                    pieces.append(((s*a,z),(s*b,z)))
        pieces.append(((s*B,FRONT),(s*B,BACK)))
    return pieces

def _ceiling(g):
    label='Level B | plan ceiling'
    boxes=[(tuple(sorted((s*23.18,s*25.299))),(-4.635,-.632),(-.41,-.29)) for s in (-1,1)]
    for (section,mat),(v,uv,tri,ids) in list(g.m.items()):
        if section!=label:continue
        g.group('Level B | side stair ceiling edges')
        kept=[]
        for i in range(0,len(tri),3):
            pts=[v[3*j:3*j+3] for j in tri[i:i+3]]
            result=[pts]
            for box in boxes:
                result=[piece for q in result for piece in _outside(q,box)]
            if len(result)==1 and result[0] is pts:kept.extend(tri[i:i+3])
            else:
                for q in result:g.face(q[::-1],mat)
        tri[:]=kept

def fit(g):
    _ceiling(g)
    for s in (-1,1):
        def block(a,b,z,Z,h,H,m='paper'):
            if H>h:g.box(s*(a+b)/2,(z+Z)/2,(h+H)/2,b-a,Z-z,H-h,m)
        def rod(a,b,r=.021,m='pencil'):
            g.rod((s*a[0],*a[1:]),(s*b[0],*b[1:]),r,m,8)
        g.group('Level B | '+('west' if s<0 else 'east')+' stair lining')
        # The slanted first floor meets the straight top of the lower stair.
        pts=[(s*a,z,0) for a,z in ((A,FRONT),(D,FRONT),(D,shift(s*D)-1.925),(A,shift(s*A)-1.925))]
        g.loft([(x,z,-.141) for x,z,y in pts],pts,'paper')
        block(A,D,FRONT,-.636,-.39,-.122)
        # Walls enclose the narrow centre lane. Close the ends above the
        # landing, short of the upper treads and the north outside wall.
        block(23.145,A,END,FRONT,-.386,2.047)
        block(D,25.37,END,FRONT,-.39,.009)
        block(A,D,END-.083,END,H,2.044)
        block(A,D,END,BACK,TURN-.17,TURN)
        block(A,D,END,BACK,H,TURN-.17,'rule')
        # Rear of the divider is open at the basement half landing.
        block(B,C,BACK,FRONT,H,1.993)
        # Return slotted into the side of the first-floor court route.
        # End the divider below the paper deck at the skewed start.
        for a,b,h in ((B,C,.932),(23.156,A,.932)):
            block(a,b,FRONT,-.545,-.384,h)
        # Facing of the basement wall above the opening and outer stringer.
        block(C,D,-.638,-.53,-.387,-.143)
        g.group('Level B | '+('west' if s<0 else 'east')+' stair treads')
        for a,b,n,base,up in ((C,D,9,H,1),(A,B,11,0,-1)):
            pitch=(FRONT-BACK)/n
            for i in range(n):
                z=FRONT-i*pitch
                top=base+(i+1)*up*RISE
                block(a,b,z-pitch,z,H-.015,top-.029,'rule')
                block(a,b,z-pitch,z,top-.029,top)
                edge=z-.015 if up>0 else z-pitch+.015
                block(a+.018,b-.018,edge-.012,edge+.012,top,top+.002,'rule')
            for u in (a+.04,b-.04):
                def top(d):return base+(d+(up>0))*up*RISE+.885
                end=n-1 if up>0 else n
                rod((u,FRONT,top(0)),(u,FRONT-end*pitch,top(end)))
                if up>0:rod((u,FRONT-end*pitch,top(end)),(u,BACK,top(end)))
                for j in (0,3,6,n-1):
                    t=j+.26
                    z=FRONT-t*pitch
                    rod((u,z,base+(j+1)*up*RISE),(u,z,top(min(t,end))),.014,'rule')
        z=END+.074
        for u in (A+.04,D-.04):
            rod((u,BACK,TURN+.885),(u,z,TURN+.885))
            rod((u,z,TURN),(u,z,TURN+.885),.016,'rule')
        rod((A+.04,z,TURN+.885),(D-.04,z,TURN+.885))
