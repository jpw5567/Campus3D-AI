"""Second floor, lawn side. Sheet 6 has two cross doors near 210.
The east sheet gives 201 a separate stair bay and one connecting door.
The stair aligns with the stacked flights on sheets 7–10.
"""
from foyer_exits import shift
from foyer_205 import door,H
from foyer_bayglass import _outside

# On the east sheet the portico is at the top. Rotating it half a turn
# puts the gap on the gallery side, between the corridor and first tread.
# Only the side of entry is known. Position, width, height and trim are
# estimates. The plan doesn't establish the presence of a moving leaf.
Z201=2.72
WIDTH=1.30
HEAD=2.36

def _entry201(g):
    a,b=Z201-WIDTH/2,Z201+WIDTH/2
    top=H+HEAD
    opening=((7.48,7.95),(a-.023,b+.023),(H-.02,top+.022))
    for mat in ('plaster','base','trim'):
        key=('Gallery | surrounds',mat)
        pts,uv,idx,_=g.m[key]
        keep=[]
        pieces=[]
        for i in range(0,len(idx),3):
            face=[pts[3*j:3*j+3] for j in idx[i:i+3]]
            split=_outside(face,opening)
            if len(split)==1 and split[0] is face:keep.extend(idx[i:i+3])
            else:pieces.extend(split)
        idx[:]=keep
        g.group(key[0])
        for p in pieces:g.face(p[::-1],mat)

    # The painted east wall is an original study. Preserve the entire UV
    # rectangle and aspect ratio of its southern panel, on the unbroken
    # wall beside the opening. Never crop a figure or paint onto a door.
    # Duplicate the shared edge so the neighbouring lintel stays in place.
    key='Fresco | east wall'
    left,right=3.616,7.516
    scale=(right-left)/(7.635-1.44)
    bottom=6.165-1.775*scale
    cap=6.165+1.775*scale
    for mat in ('east','wood'):
        pts,uv,idx,_=g.m[key,mat]
        keep=[]
        moved=[]
        for i in range(0,len(idx),3):
            tri=idx[i:i+3]
            if all(pts[3*j]>7.5 and pts[3*j+1]>=1.439 for j in tri):
                if mat=='east':
                    moved.append(([(7.615,left+(pts[j*3+1]-1.44)*scale,
                                   bottom+(pts[j*3+2]-4.39)*scale) for j in tri],
                                  [uv[j*2:j*2+2] for j in tri]))
            else:keep.extend(tri)
        idx[:]=keep
        g.group(key)
        for p,t in moved:g.face(p[::-1],mat,t[::-1])
        if mat=='east':assert len(moved)==2, 'Unexpected east mural panel'
    g.group('Gallery | east panel surround')
    for z in (left-.019,right+.019):g.box(7.613,z,6.165,.097,.039,cap-bottom,'rim')
    for y in (bottom-.019,cap+.019):g.box(7.613,(left+right)/2,y,.097,right-left+.078,.039,'rim')

    # Continuous reveal through the two distinct wall linings.
    g.group('Gallery | 201 opening')
    for k in (-1,1):
        z=Z201+k*(WIDTH/2+.018)
        # Recess the jamb into each floor finish by several millimetres.
        # Keep the bottom faces at distinct depths through the threshold.
        g.box(7.820,z,H+HEAD/2-.003,.586,.038,HEAD+.006,'cream')
        g.box(7.563,z+k*.045,H+HEAD/2-.004,.196,.105,HEAD+.008,'limestone')
        g.box(7.457,z+k*.076,H+HEAD/2-.005,.022,.024,HEAD+.010,'trim')
        g.box(8.110,z+k*.021,H+HEAD/2-.006,.024,.084,HEAD+.012,'rule')
    g.box(7.820,Z201,top+.021,.586,WIDTH+.078,.046,'cream')
    g.box(7.563,Z201,top+.071,.197,WIDTH+.247,.142,'limestone')
    g.box(7.552,Z201,top+.157,.251,WIDTH+.312,.032,'trim')
    g.box(8.110,Z201,top+.054,.026,WIDTH+.166,.108,'rule')
    g.box(7.837,Z201,H-.046,.554,WIDTH+.003,.124,'limestone')
    g.box(7.908,Z201,H+.018,.024,WIDTH-.007,.004,'brass')

def fit(g,hinges):
    gates=[]
    for x,d,label in [(-14.65,1,'210 east'),(-18.24,-1,'210 west'),(21.07,1,'201 east')]:
        g.group('Gallery | plan '+label)
        a=shift(x)+1.562
        z=round(a+1.33,4)
        for b,c in [(a,z-.48),(z+.48,10.03)]:
            g.box(x,(b+c)/2,H+1.68,.114,c-b,3.36,'paper')
            g.box(x,(b+c)/2,H+.06,.147,c-b,.12,'rule')
        gates.append([x,z,d,0])
        door(g,hinges,x,z,d,0,label,'Lawn')
    # The stair footprint next to 201 reaches the upper floors.
    g.group('Gallery | east stair lining')
    g.box(9.79,5.74,H-.068,3.58,8.58,.136,'paper')
    g.box(11.506,5.86,H+1.69,.125,8.6,3.38,'paper')
    a,b=Z201-WIDTH/2-.023,Z201+WIDTH/2+.023
    for z,t in ((1.56,a),(b,10.16)):
        g.box(8.039,(z+t)/2,H+1.69,.125,t-z,3.38,'paper')
    g.box(8.039,Z201,H+(HEAD+.022+3.38)/2,.125,b-a,3.38-HEAD-.022,'paper')
    g.box(9.79,10.074,H+1.69,3.45,.114,3.38,'paper')
    # Match the slanted edge of the wing ceiling all the way to the
    # straight stair head. The old rectangular slab left a wedge of sky.
    left,right=8.039,11.506
    outline=[(left,shift(left)+1.40),(right,shift(right)+1.40),
             (right,4.58),(left,4.58)]
    g.loft(*[[(x,z,y) for x,z in outline] for y in (H+3.36,H+3.48)],'paper')
    _entry201(g)
    return gates
