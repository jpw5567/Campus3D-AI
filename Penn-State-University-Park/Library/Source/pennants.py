"""Two rows over the creamery seats. Units are metres.

Photos/pennants.png shows the reverse of the patio row from inside. The
order, colours and word lengths on the partly obscured return are estimates.
The symbols are ordinary letters. The name runs down both faces of a strip
inside the lighter diamond. Each label faces the reader from its own side.
"""
from math import pi, cos, sin, hypot

PATIO = (
    ('M', 'MARYLAND', '991f26', 'f3c444'),
    ('IU','INDIANA', '962027', 'fffdf5'),
    ('S', 'MICHIGAN STATE', '135946', 'fffdf5'),
    ('M', 'MICHIGAN', '152d59', 'f6c83a'),
    ('O', 'OHIO STATE', '991e2a', 'f0eee8'),
    ('I', 'IOWA', '191817', 'f2c74b'),
)
CURTIN = (
    ('N', 'NORTHWESTERN', '462e68', 'fffdf5'),
    ('I', 'ILLINOIS', 'd45d2a', '132847'),
    ('P', 'PENN STATE', '192e54', 'fffdf5'),
    ('M', 'MINNESOTA', '792034', 'efb54c'),
    ('N', 'NEBRASKA', 'b22c31', 'fffdf5'),
    ('P', 'PURDUE', '251c18', 'daba73'),
)


def hang(f,w,side):
    r=f.r
    faces=r.d.setdefault('faces',[])
    row=PATIO if side else CURTIN
    b=-.347
    pitch=(w-.476)/len(row)
    half=min(.293,w*.05)
    top,tip=5.579,4.327
    # Shorten the two rods so they stop before the return at the corner.
    margin=.238+pitch/2-half-.004
    assert margin > abs(b)+.019 and pitch > 2*half+.04
    steel='^53585b'
    r.rod(*f.pt(margin,b),5.59,*f.pt(w-margin,b),5.59,.012,steel,8)
    for a in (margin+.018,w-margin-.018):
        f.tube(a,b,5.880,.006,.586,steel,6)
        f.tube(a,b,6.149,.022,.032,steel,8)
    for i,(initial,word,ground,accent) in enumerate(row):
        u=.238+pitch*(i+.5)
        def panel(points,color,offset=0):
            faces.append([[[*f.pt(u+x,b+offset),y] for x,y in points],color])
        # A single opaque cloth layer hides the reverse lettering. Fine
        # piping and a turned sleeve surround the long two-colour insert.
        panel([(-half,top),(-.004,tip),(.004,tip),(half,top)],ground)
        f.box(u,b,top-.002,2*half,.027,.028,ground)
        for s in (-1,1):
            x=u+s*(half-.024)
            f.box(x,b,5.58,.019,.031,.046,'^ae9e7c')
            r.rod(*f.pt(u+s*half,b),top,*f.pt(u+s*.004,b),tip,
                  .0036,ground,5)
        def label(y,width,height,text,ink,paper):
            # The second rotation reverses the plane normal, keeping the
            # characters upright. Never mirror the text or reverse the name.
            for s,angle in ((1,f.t),(-1,f.t+pi)):
                r.sign(*f.pt(u,b+s*.007),y,width,height,text,ink,paper,angle)
            p,q=r.d['signs'][-2:]
            assert abs(hypot(p[0]-q[0],p[1]-q[1])-.014)<1e-6
            assert p[2:8]==q[2:8] and cos(p[8]-q[8])<-.999
            assert (p[0]-q[0])*sin(p[8])+(p[1]-q[1])*cos(p[8])>0
        label(5.410,.296 if len(initial)>1 else .236,.253,
              initial,accent,ground)
        # The diamond shoulders line up just below the school initials.
        apex,shoulder,point=5.263,5.136,4.397
        waist=half*.583
        for s in (-1,1):
            panel([(0,apex),(-waist,shoulder),(0,point),(waist,shoulder)],
                  accent,s*.003)
        # Keep the text well within the tapered applique and put half a
        # letter of space between words. Signs are single-line in this game.
        unit=min(.09,.615/sum(.53 if c==' ' else 1 for c in word))
        y=5.181
        prev=apex
        for char in word:
            if char==' ':
                y-=.53*unit
                continue
            low=y-unit
            width=min(unit*1.03,1.75*waist*(low-point)/(shoulder-point))
            assert prev>=y and low>point and width>0
            label(y-unit/2,width,.997*unit,char,ground,accent)
            y=prev=low
