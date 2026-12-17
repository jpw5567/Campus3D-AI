"""Atherton's memorial at Schwab. Metres, viewed from +y. Local grade = 0.

Place with rot(section,1,-13.57,-.12,2.83) in the laser-adjusted scene,
or rot(section,1,-12.57,.32,2.83) in raw GIS. Refs: April 2025 OPP lidar
and Onward State, DSC_8251.jpg (May 2025), Lily Whitmoyer (March 2021).
The bronze and incised elements are interpretations of the photographs.
The top of the stone slopes toward the sidewalk. Use the full footprint
of each item for collision, not an enclosing rectangle across the seat.
"""
from math import sin,cos,pi,hypot,atan2
from random import Random

# Edges on the visible inside faces. Depth extends away from the visitor.
WALL=[(-1.49,0),(.79,0),(1.04,0),(1.68,.60),(2.06,2.07),(2.43,3.54)]
SEAT=[(-2.05,.03),(-2.39,1.60),(-2.72,3.22)]
HEIGHT=1.61
def direction(a,b):
    u,v=b[0]-a[0],b[1]-a[1]
    l=hypot(u,v)
    return u/l,v/l,l

def blocks():
    boxes=[]
    for points,d,h in [(WALL,.20,HEIGHT),(SEAT,.18,.974)]:
        for a,b in zip(points,points[1:]):
            u,v,w=direction(a,b)
            if points is SEAT:u,v=-u,-v
            boxes.append([(a[0]+b[0]+v*d)/2,(a[1]+b[1]-u*d)/2,w+.02,d,atan2(v,u),h])
    u,v,w=direction(SEAT[0],SEAT[-1])
    boxes+=[[-2.385+v*.23,1.625,w,.46,atan2(v,u),.465],
            [-1.77,.015,.53,.19,0,.974],
            [.026,1.28,1.07,2.39,0,.141]]
    # Eight low steps approximate the slope of the marker for standing.
    boxes.extend([[.026,.22+(j+.5)*.261,.838,.262,0,.465-(j+.5)*.0175] for j in range(8)])
    return boxes

def build(g):
    rnd=Random(1982)
    def poly(m,*p):
        g.group(m);g.poly(list(p))
    def box(m,x,y,z,w,d,h,b=0):
        g.group(m);g.box(x,y,z,w,d,h,b)
    def rod(m,a,b,r,n=5):
        g.group(m);g.rod(a,b,r,n)
    grain=['97867e Granite','998882 Granite','917f7a Granite']
    shadow='544842 Joint'
    bronze='3b4943 Patina'
    worn='64766a Copper'
    black='27322f Recess'
    def slab(a,b,d,bottom,top,m,bevel=.005):
        u,v,l=direction(a,b)
        # Local y points toward the court.
        center=((a[0]+b[0]+v*d)/2,(a[1]+b[1]-u*d)/2)
        verts=[]
        for z in (bottom,top):
            verts.append([(center[0]+u*x-v*y,center[1]+v*x+u*y,z)
                          for x,y in [(-l/2+bevel,-d/2),(l/2-bevel,-d/2),
                                      (l/2-bevel,d/2),(-l/2+bevel,d/2)]])
        g.group(m);g.loft(*verts)
    # Main wall with narrow darker mortar joints. A mitre bridges each corner.
    for i,(a,b) in enumerate(zip(WALL,WALL[1:])):
        u,v,l=direction(a,b)
        slab(a,b,.20,-.09,HEIGHT,grain[i%3])
        for t in [0,l]:
            t=.005 if t==0 else l-.005
            pt=lambda w,h:(a[0]+u*t+v*w,a[1]+v*t-u*w,h)
            poly('756460 Edge',pt(0,0),pt(0,HEIGHT),pt(.20,HEIGHT),pt(.20,0))
        if i:
            k,j,_=direction(WALL[i-1],a)
            p,q=a[0]+.20*j,a[1]-.20*k
            r,s=a[0]+.20*v,a[1]-.20*u
            # Join nearly collinear panels with a shadow gap.
            vtx=[(a[0]-.008*k,a[1]-.008*j),(p-.008*k,q-.008*j),(r+.008*u,s+.008*v),(a[0]+.008*u,a[1]+.008*v)]
            g.group(shadow);g.loft(*[[(x,y,h) for x,y in vtx] for h in (-.08,HEIGHT-.002)])
        # Two-tone flecks break up polished stone at walking distance.
        for n in range(int(l*38)):
            t=rnd.uniform(.01,l-.01);h=rnd.uniform(.02,HEIGHT-.01)
            scale=rnd.uniform(.001,.006)
            p=lambda e,f:(a[0]+u*(t+e*scale)-v*.001,a[1]+v*(t+e*scale)+u*.001,h+f*scale)
            poly(rnd.choice(['776a63 Mica','b5a79f Quartz']),p(-1,-.5),p(.25,1),p(1,-.1))
    # Short granite return, lower back and the seat slab.
    box(grain[1],-1.77,.01,.445,.53,.19,1.058,.006)
    for a,b in zip(SEAT,SEAT[1:]):
        slab(b,a,.18,-.08,.974,grain[0])
        slab(a,b,.10,.03,.46,shadow)
        slab((b[0]+.457,b[1]+.094),(a[0]+.457,a[1]+.094),.48,.235,.465,grain[1])
    # Interlocking serif caps, dark flanks and a patina highlight on the top edge.
    paths={
      'A':[[(0,0),(.43,1.1),(.92,0)],[(.18,.42),(.75,.42)],[(-.08,0),(.22,0)]],
      'T':[[(0,.96),(.72,.96)],[(.35,.94),(.35,0)],[(.22,0),(.50,0)]],
      'H':[[(.06,.96),(.06,0)],[(.61,.96),(.61,0)],[(.01,.50),(.62,.5)],[(0,.96),(.17,.96)],[(.50,0),(.72,0)]],
      'E':[[(.55,.82),(.54,.95),(.04,.95),(.04,.02),(.54,.02),(.6,.15)],[(.04,.50),(.44,.50)]],
      'R':[[(.02,0),(.02,.97),(.35,.99),(.52,.87),(.54,.70),(.42,.54),(.04,.49)],[(.24,.51),(.57,.02),(.72,-.025)]],
      'O':[[(.34+.334*cos(i*pi/7),.472+.475*sin(i*pi/7)) for i in range(15)]],
      'N':[[(.03,0),(.03,.94),(.7,.035),(.7,.95)],[(.53,.96),(.8,.96)]]
    }
    for c,offset in zip('ATHERTON',[0,.82,1.48,2.24,2.94,3.51,4.14,4.93]):
        for stroke in paths[c]:
            for (i,j),(k,t) in zip(stroke,stroke[1:]):
                x,z=-1.246+(offset+i)*.293,.995+j*.236
                end,up=-1.246+(offset+k)*.293,.995+t*.236
                length=hypot(end-x,up-z)
                w=.013 if c!='A' else .016
                dx,dz=w*(up-z)/length,-w*(end-x)/length
                if dz<0:dx,dz=-dx,-dz
                for sign,m in [(1,worn),(-1,bronze)]:
                    pt=[(x+sign*dx,.019,z+sign*dz),(x,.038,z),(end,.038,up),(end+sign*dx,.019,up+sign*dz)]
                    # choose winding so the raised face is toward the walk.
                    if ((end-x)*dz-(up-z)*dx)*sign>0:pt.reverse()
                    poly(m,*pt)
                    poly(black,pt[3],pt[0],(pt[0][0],0,pt[0][2]),(pt[3][0],0,pt[3][2]))
    # Portrait relief. Sections describe the beard, profile, ear and bald crown.
    a,b=WALL[-2:]
    u,v,l=direction(a,b)
    def face(x,z,y):
        return (a[0]+u*(l*.51+x)-v*y,a[1]+v*(l*.51+x)+u*y,z)
    bands=[
      (.683,-.27,.30,.059),(.725,-.25,.30,.082),(.80,-.11,.235,.08),
      (.82,-.295,.207,.105),(.86,-.336,.202,.111),(.92,-.322,.207,.12),
      (.988,-.288,.235,.118),(1.04,-.275,.26,.123),(1.075,-.319,.267,.125),
      (1.108,-.337,.269,.132),(1.14,-.299,.264,.13),(1.195,-.266,.258,.13),
      (1.224,-.242,.25,.121),(1.245,-.258,.245,.13),(1.289,-.238,.235,.137),
      (1.36,-.22,.213,.124),(1.415,-.181,.182,.097),(1.447,-.113,.12,.077),
      (1.466,-.041,.054,.038),(1.469,-.004,.018,.015)]
    last=None
    for i,(z,left,right,high) in enumerate(bands):
        ring=[face(left,z,.003)]
        for j in range(13):
            t=j/12
            relief=high*(.333+.667*sin(t*pi)**.64)
            if 1.07<z<1.14 and t<.23:relief+=.03
            if .81<z<1.06 and t<.47:relief+=rnd.uniform(-.009,.011)
            ring.append(face(left+t*(right-left),z,relief))
        ring.append(face(right,z,.003))
        if last:
            for j in range(len(ring)-1):
                m=black if j in (0,len(ring)-2) else ('495c55 Patina' if i>=15 else bronze)
                poly(m,last[j],ring[j],ring[j+1],last[j+1])
        last=ring
    # Low collar, ear, brow, eye socket and moustache.
    for m,pts,radius in [
       (worn,[(-.245,.70,.045),(-.104,.78,.087),(.048,.82,.112),(.218,.85,.071)],.011),
       (black,[(-.245,1.183,.089),(-.186,1.175,.113),(-.13,1.183,.127)],.012),
       (worn,[(-.263,1.215,.075),(-.192,1.218,.114),(-.117,1.199,.13)],.011),
       (worn,[(-.317,1.071,.085),(-.273,1.058,.107),(-.216,1.014,.13)],.016),
       (black,[(-.30,1.035,.071),(-.211,1.016,.113)],.012),
       (worn,[(.026,1.163,.128),(.065,1.19,.133),(.097,1.164,.129),(.105,1.114,.128),(.056,1.064,.135),(.031,1.09,.14)],.013),
       (black,[(.053,1.149,.139),(.068,1.115,.139),(.055,1.105,.143)],.011)]:
        for p,q in zip(pts,pts[1:]):rod(m,face(*p),face(*q),radius,5)
    for _ in range(48):
        h=rnd.uniform(.85,1.045)
        x=rnd.uniform(-.275,-.063)
        depth=.12*(.333+.667*max(.0,sin((x+.31)/.53*pi))**.64)+.009
        poly(rnd.choice([black,worn,bronze]),face(x-.015,h+.017,depth),face(x+.012,h+.012,depth),face(x,h-.022,depth+.002))
    # A low stone with a sloping upper face over the double plinth.
    box('a49f91 Edging',.026,1.28,.064,1.07,2.39,.154,.008)
    box('757769 Granite',.026,1.27,.148,.875,2.152,.057,.004)
    def ht(y):return .465-.14*(y-.22)/2.088
    outline=[(-.393,.22),(.445,.22),(.445,2.308),(-.393,2.308)]
    g.group('b9b6a9 Marker')
    g.loft([(x,y,.168) for x,y in outline],[(x,y,ht(y)) for x,y in outline])
    # Small flag at the head and scattered petals on the slab as in May 2025.
    rod(black,(-.09,.175,.14),(-.091,.175,.205),.016,8)
    rod('6f5742 Staff',(-.09,.175,.19),(-.117,.175,1.24),.007,7)
    def cloth(i,j):
        t=i/13
        f=j/7
        return (-.112-.064*f+.076*t+.024*sin(2*pi*f),.177+.10*t+.077*f+.027*sin(pi*3*t+f),1.198-.146*t-f*.356)
    for i in range(13):
        for j in range(7):
            m='243e60 Field' if i<7 and j<3 else ('a02933 Stripe' if i%2==0 else 'fff3e9 Stripe')
            p=[cloth(i,j),cloth(i+1,j),cloth(i+1,j+1),cloth(i,j+1)]
            poly(m,*p)
    # Fifty small marks follow the folds of the blue canton.
    for col in range(9):
        for row in range(6-col%2):
            u,v=(row+.5+.5*(col%2))*7/6,(col+.5)/3
            i,j=int(u),int(v)
            a,b,d=cloth(i,j),cloth(i+1,j+1),cloth(i+1,j) if u-i>v-j else cloth(i,j+1)
            m,n=min(u-i,v-j),abs((u-i)-(v-j))
            x,y,z=[A+(B-A)*m+(D-A)*n for A,B,D in zip(a,b,d)]
            poly('fff3e9 Stripe',(x-.002,y+.001,z-.002),(x+.003,y+.003,z-.002),(x,y+.002,z+.003))
    for n in range(19):
        x,y=rnd.uniform(-.255,.24),rnd.uniform(1.21,1.68)
        short=.019*rnd.uniform(.65,1.45)
        poly(rnd.choice(['c8244c Petal','ed4770 Petal','b71430 Petal']),
             (x-short,y-.011,ht(y)+.005),(x+short,y-.007,ht(y)+.009),(x+.006,y+.019,ht(y)+.012))
    # Arching blades with pale outer tips, plus taller stems near the inside corner.
    for n in range(76):
        y=rnd.uniform(.23,3.05)
        x=rnd.uniform(.71,1.40+.20*y)
        h=rnd.uniform(.096,.182) if n>=12 else rnd.uniform(.23,.39)
        if n<12:x,y=rnd.uniform(.72,1.36),rnd.uniform(.22,1.1)
        for k in range(7):
            angle=rnd.uniform(0,2*pi)
            x0,y0=x+rnd.uniform(-.045,.045),y+rnd.uniform(-.035,.035)
            H=h*rnd.uniform(.55,1.14)
            length=rnd.uniform(.071,.227)
            s,c=sin(angle),cos(angle)
            u0,v0=.02*s,.02*c
            mid=(x0+length*c*.48,y0+length*s*.48,H)
            tip=(x0+length*c,y0+length*s,H*rnd.uniform(.2,.86))
            a0=(x0-u0,y0+v0,-.021)
            b0=(x0+u0,y0-v0,-.022)
            a1=(mid[0]-u0*.55,mid[1]+v0*.55,H)
            b1=(mid[0]+u0*.55,mid[1]-v0*.55,H)
            poly(rnd.choice(['546241 Grass','667847 Grass','778756 Grass']),a0,b0,b1,a1)
            poly(rnd.choice(['8c985e Grass','7a914f Grass','a8a871 Grass']),a1,b1,tip)
