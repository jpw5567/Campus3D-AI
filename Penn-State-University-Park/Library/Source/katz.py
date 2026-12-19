"""Lewis Katz Building, University Park (OPP 781). Exterior, local +Y south.

OPP outline and paving in the game map basis. Elevations in metres relative
to Old Main's 1168.12 ft datum. Sections of the rising crown and terrace
levels use the 2025 PASDA cloud, with Ennead's published project drawings
for the plan under the oversailing library. No interior or scan is bundled.
"""
from math import pi,sin,cos,hypot,atan2,ceil
from pathlib import Path
import json
from kit import Kit
from mcallister import Face

X,Z,A=-120.525798,-1048.500785,0.
SHOTS=[
 ['katz','Lewis Katz',8.5,96,15.4,1,5,10.8,54],
 ['katzentry','Entrance',-20.4,19.7,6.64,-24.6,11.8,6.85,47],
 ['katzglass','Curtain wall',-16,22.0,10.97,-23,13,13.7,74],
 ['katzsteps','Terraces',34,24.9,4.85,-14,12.2,7.67,34],
 ['katzwest','West end',-75.5,50.6,9.9,-49,19.7,11.98,41],
 ['katzpatio','Patio',-42.1,27.54,6.7,-27.8,14,7.28,55],
 ['katzeast','East end',93,-11,4.13,50,5,15.45,47],
 ['katznorth','North court',28,-67,16,-4,-10,10.8,47],
 ['katzroof','Planted roof',30,79,98,1,0,12.4,48]]
LAMP=(-22,12.88,7.78)
SOLIDS=[]
RAILS=[]
TEXTS=[]
ROUTES=[['Katz vestibule',[[-26.4,27.9],[-22.1,18.4],[-22.1,12.76]],5.02],
        ['Katz terraces',[[18,19.38],[16,19.11],[12,18.58],[-4,16.47],[-18,14.62],[-20,14.42]],5.02]]
AL='bbc5c6 Trim'
RIM='7b898e Gutter'
TIT='8b969f Slate'
DARK='353d40 Iron'
EDGE='29393f Solid'
SOFFIT='ebdfca Trim'
ASH='d7c0a0 Stone'
TAN='c7ac89 Stone'
BUFF='e5d3b9 Stone'
STONE='cfb391 Stone'
GL='395767 Glass'
G2='476778 Glass'
G3='547685 Glass'
G4='314956 Glass'
MILK='a4ced7 Glass'
SEA='8ebfcf Glass'
BRICK='bc704a HandBrick'
DECK='cfc0a5 Paving'
LIME='e2ceab Paving'
FLOOR='c9b18b Paving'
PAVE='d1b993 Paving'
# Glass outline at the underside of the cantilever, west to east.
FRONT=[(-62.65,26.53),(-44.95,26.33),(-24.66,14.21),(-23.3,13.63),
       (-21.87,13.27),(-20.4,13.15),(-18.92,13.27),(-17.95,13.49),
       (38.19,20.91),(39.56,21.01),(40.94,20.88),(42.26,20.49),
       (43.71,19.76),(62.78,8.61)]
# Cross sections align each station with its partner at the court.
SPINE=[(-55.4,19.31),(-44.93,8.74),(-37.7,1.5),(-34.5,-1.10),
       (-31,-3.01),(-27.4,-4.16),(-23.39,-4.83),(-19.6,-4.90),
       (32.6,5.11),(35.17,5.58),(37.66,5.86),(40.09,5.59),
       (42.85,4.74),(59.20,-1.33)]
NORTH=[(-62.78,14.68),(-43.18,-4.93),(-41.07,-6.69),(-38.82,-8.24),
       (-36.44,-9.58),(-33.94,-10.72),(-31.36,-11.62),(-28.70,-12.29),
       (-26.82,-12.62),(-24.1,-12.83),(-21.3,-12.90),(-19.12,-12.78),
       (-16.94,-12.44),(34.5,-2.54),(35.72,-2.31),(36.98,-2.33),
       (38.56,-2.71),(48.16,-6.21)]
CORE=[(-30,-14.87),(-31.06,-18.88),(-30.63,-25.76),(-26.13,-26.4),
      (-26.08,-25.39),(-23.45,-25.52),(-23.52,-26.53),(-18.87,-26.39),
      (-17.74,-19.63),(-18.36,-15.55)]
# Three glazed returns each have a door, plus one at the far end.
SAW=[(-20.38,10.98),(-12.43,12.75),(-12.2,11.35),(2.5,14.82),
     (2.89,13.35),(17.75,16.81),(17.98,15.34),(32.68,18.89),(32.82,16.92)]
POD=[(-41.4,20.74),(-39.42,21.3),(-29.28,15.19),(-25.54,11.57),(-25.12,10.96),(-25.00,10.5)]
EAST=[(32.82,16.92),(43.07,17.86),(56.82,10.75),(56.23,9.77),(59.23,7.46),
      (56.52,-.24),(50.54,.21)]
WEST=[(-62.78,14.68),(-57.97,19.53),(-56.98,18.55),(-53.67,21.2),
      (-55.62,22.93),(-45.55,22.89),(-41.4,20.74)]
def mix(a,b,t):return tuple(i+t*(j-i) for i,j in zip(a,b))
def pairs(q):return zip(q,q[1:])
def D(a,b):return hypot(b[0]-a[0],b[1]-a[1])
def face(g,a,b):
    x,y=mix(a,b,.5)
    return Face(g,x,y,atan2(b[1]-a[1],b[0]-a[0])),D(a,b)
def poly(g,m,*p):
    g.group(m);g.poly(list(p))
def quad(g,m,a,b,ha,hb,H,K):
    poly(g,m,(*a,ha),(*a,H),(*b,K),(*b,hb))
def top(g,m,q,h):
    # Unrestricted polygon lids, triangulated before export.
    pts=[(*p,h(*p) if callable(h) else h) for p in q]
    if pts[0]==pts[-1]:pts.pop()
    if sum(a[0]*b[1]-a[1]*b[0]for a,b in pairs(pts+pts[:1]))<0:pts.reverse()
    def cc(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    while len(pts)>2:
        for i,u in enumerate(pts):
            p,v=pts[i-1],pts[(i+1)%len(pts)]
            if cc(p,u,v)<=1e-9:continue
            if any(min(cc(p,u,o),cc(u,v,o),cc(v,p,o))>1e-8 for o in pts):continue
            poly(g,m,p,u,v);pts.pop(i);break
        else:raise ValueError(('non-simple lid',pts))
def strips(q,b,t,dy=.44):
    # Rectangle spans rasterized **inside** the walk-height outline.
    lo=min(a[1]for a in q); hi=max(a[1]for a in q)
    n=ceil((hi-lo)/dy);dy=(hi-lo)/n
    for i in range(n):
        y=lo+dy*(i+.5)
        xx=sorted(x+(u-x)*(y-z)/(v-z)for (x,z),(u,v) in pairs(q+q[:1]) if min(z,v)<=y<max(z,v))
        for l,r in zip(xx[::2],xx[1::2]):
            if r-l>.05:SOLIDS.append([round(.5*(l+r),4),round(y,4),round(r-l,4),round(dy+.003,4),b,t])
def soff(x):return 9.04+.0495*min(74,max(0,x+31))
LIP=[18.58,18.58,20.41,20.48,20.56,20.64,20.71,20.76,23.57,23.62,23.71,23.78,23.89,25.77]
RIDGE=[19.14,19.89,20.4,20.43,20.48,20.52,20.55,20.57,23.45,23.67,23.88,24.05,24.28,25.80]
def crest(x,outline=FRONT,z=LIP):
    for i,(a,b)in enumerate(pairs(outline)):
        if x<=b[0]:return z[i]+(x-a[0])/(b[0]-a[0])*(z[i+1]-z[i])
    return z[-1]
def slide(g,a,b,m,z,Z,r,s):
    # Façade z is a point along the leaning face, offset outward by s.
    f=face(g,a[:2],b[:2])[0]
    def pt(u,h):
        v=mix(a,b,u)
        return (v[0]-f.b*s,v[1]+f.a*s,h)
    poly(g,m,pt(0,z-r),pt(0,z+r),pt(1,Z+r),pt(1,Z-r))
def ribbon(g):
    # Butt-glazed outer skin, frit, vision strip and projecting mullions.
    # At the top, each bay is raked toward the roof garden.
    def cap(p,t):
        x,y=p
        return x+.47*t,y-.32*t
    counter=0
    for k,(a,b)in enumerate(pairs(FRONT)):
        n=[6,16,1,1,1,1,1,36,1,1,1,1,14][k]
        for j in range(n):
            p,q=mix(a,b,j/n),mix(a,b,(j+1)/n)
            def levels(x):
                z,t=soff(x),crest(x)
                if k==0:return [z,z+.95,z+1.53,z+3.33,z+4.52,z+6.27,t-1.52,t-.74,t]
                return [z,z+1.24,z+2.46,z+2.46+.34*(t-z-3.68),z+2.46+.68*(t-z-3.68),t-1.22,t]
            hp,hq=levels(p[0]),levels(q[0])
            def pos(P,h,i):
                return (*cap(P,(h[i]-h[0])/(h[-1]-h[0])),h[i])
            f,w=face(g,p,q)
            for i in range(len(hp)-1):
                if k==0:m=AL if i in (0,7) else (G4 if (i+j)%3==0 else GL)
                elif i==0:m=SEA
                elif i==1 and 13<=counter<67:m=G3 if counter%4 else G2
                elif i==5:m=SEA if j%4 else '94bdc7 Glass'
                else:m=[MILK,'97c5d2 Glass','9fc8d2 Glass','a9ced7 Glass','a2cbd6 Glass'][(counter//3+i//3)%5]
                poly(g,m,pos(p,hp,i),pos(p,hp,i+1),pos(q,hq,i+1),pos(q,hq,i))
                if k!=0 or (i+j)%2==0 or i in (0,7):
                    slide(g,pos(p,hp,i),pos(q,hq,i),RIM if i in (0,len(hp)-2) else '63818d Trim',hp[i],hq[i],.027 if k==0 else .014,.016)
            u,v=pos(p,hp,0),pos(p,hp,-1)
            f.bar(RIM if k==0 else TIT,(-w/2,.029,u[2]),(-w/2+.47*f.a-.32*f.b,.029-.47*f.b-.32*f.a,v[2]),.055 if k==0 else .038,4)
            slide(g,pos(p,hp,-1),pos(q,hq,-1),RIM,hp[-1],hq[-1],.054,.018)
            if k==0:
                f.bar(AL,(-w*.5,.16,hp[0]),(-w*.5,.16,hp[-1]),.112,4) if j==0 else None
            if j%2==0 and k!=0:
                a1,b1,h1=f.p(0,-.77,soff(.5*(p[0]+q[0])))
                g.group('fff1cd Trim');g.cyl(a1,b1,h1-.076,.1,.032,8)
            counter+=1
    for i in [0,-1]:
        p=FRONT[i]
        g.group(AL);g.rod((*p,soff(p[0])),(*cap(p,1),crest(p[0])),.113,5)
    # Squared silver reveal, east glass end and projecting top framing.
    a,b=FRONT[-1],SPINE[-1]
    f,w=face(g,a,b)
    z=soff(a[0]);H=25.78
    for j in range(4):
        u=w*((j+.5)/4-.5)
        f.slab([G2,G3,GL,G2][j],u,-.15,(z+H)/2,w/4,H-z)
        for i in range(1,4):f.rect(RIM,u,-.1,z+i*(H-z)/4,w/4,.1,.094)
    for j in range(5):f.rect(AL,w*(j/4-.5),.015,(z+H)*.5,.18 if j in (0,4) else .087,.36,H-z)
    for h in (z+.29,H-.28):f.rect(AL,0,.04,h,w,.5,.56)
    for j in range(9):
        u=w*((j+.5)/9-.5)
        f.rect(TIT,u,-.82,H-.24,.078,1.84,.2)
    a,b=SPINE[0],FRONT[0]
    poly(g,AL,(*a,soff(a[0])),(*a,RIDGE[0]),(*cap(b,1),LIP[0]),(*b,soff(b[0])))
    f,w=face(g,*FRONT[:2])
    for i in (-1,1):f.rect(AL,i*(w/2-.17),.13,13.8,.34,.44,9.53)
    for h in [9.34,18.28]:f.rect(AL,0,.13,h,w,.46,.59)
    f.rect(AL,0,.341,17.72,w,.082,.084)
    for i in range(13):f.rect(AL,w*((i+.5)/13-.5),.011,17.75,.067,.72,.08)

def planted(g):
    """Four planted beds. Silver seams and glazed eaves bound the roof."""
    cuts=[0, .09,.11,.49,.51,.89,.91,1]
    for i in range(len(FRONT)-1):
        a,b=FRONT[i:i+2];c,d=SPINE[i:i+2]
        ticks=cuts if i==7 else ([0,.57,.607,1]if i==1 else ([0,.913,1] if i==12 else [0,1]))
        for j,(start,end)in enumerate(pairs(ticks)):
            p,q=mix(a,b,start),mix(a,b,end)
            u,v=mix(c,d,start),mix(c,d,end)
            # Cross-roof bed height interpolated between measured edge cappings.
            def ridge(P,U,r):
                h=crest(P[0]);hu=crest(U[0],SPINE,RIDGE)
                s=(P[0]+.47,P[1]-.32)
                m=mix(s,U,r)
                if r<.111:k=-2.1*r
                elif r<.1505:k=-.23
                elif r<.959:k=(-.89+.12*r)*min(1,(62.78-P[0])*1.14)
                else:k=0
                return (*m,(1-r)*h+r*hu+k)
            breaks=[0,.108,.11,.15,.151,.958,.96,1]
            for k,(l,r)in enumerate(pairs(breaks)):
                m=[SEA,RIM,'dadfdb Stone',AL,'6a7941 Slate',AL,'ccd3ca Trim'][k]
                if k==4:
                    if j%2 or i in (0,12):m=('b8bfae Stone' if i!=12 else AL) if j%2 else '74814e Slate'
                    if i==7 and not j%2:m=['76804e Slate','687442 Slate','667346 Slate','747849 Slate','6d7742 Slate','778150 Slate'][j//2]
                poly(g,m,ridge(p,u,l),ridge(p,u,r),ridge(q,v,r),ridge(q,v,l))
            for k in range(max(1,round(D(p,q)/1.5))):
                t=k/max(1,round(D(p,q)/1.5))
                P,U=mix(p,q,t),mix(u,v,t)
                g.group(AL);g.rod(ridge(P,U,0),ridge(P,U,.11),.036,4)
            # North-facing clerestory above the office wing.
            hu=ridge(p,u,1)[2];hv=ridge(q,v,1)[2]
            quad(g,G3,v,u,soff(q[0]),soff(p[0]),hv,hu)
            n=max(1,round(D(u,v)/1.49))
            for s in range(n):
                t=s/n
                P=mix(u,v,t); H=hu*(1-t)+hv*t
                if H>17.92:
                    g.group(AL);g.rod((*P,17.92),(*P,H),.054,4)
            g.group(AL);g.rod((*u,hu),(*v,hv),.083,5)
            # Projecting cap on the north side of the rising clerestory.
            tx,ty=(v[1]-u[1])/D(u,v)*.257,(u[0]-v[0])/D(u,v)*.257
            poly(g,AL,(*u,hu),(u[0]+tx,u[1]+ty,hu),(v[0]+tx,v[1]+ty,hv),(*v,hv))
            # Only the overhanging band is visible from below.
            poly(g,SOFFIT,(*p,soff(p[0])),(*q,soff(q[0])),(*v,soff(v[0])),(*u,soff(u[0])))
            if (i==0 and j==0)or(i==12 and end==1):
                P,U=(p,u)if i==0 else(q,v)
                for l,r in pairs(breaks):
                    aa=ridge(P,U,l);bb=ridge(P,U,r)
                    quad(g,AL,aa[:2],bb[:2],aa[2]-.85,bb[2]-.85,aa[2],bb[2])
    # Exposed white office membrane, parapet, long skylight.
    rear=NORTH+[(50.54,.21),(48.88,.87),(49.37,2.23),(42.85,5.02)]+SPINE[-3::-1]+[(-57.97,19.53)]
    top(g,'d2d3cb Stone',rear,18.01)
    for a,b in pairs(NORTH):
        f,w=face(g,b,a);f.rect(TIT,0,-.16,18.60,w+.016,.32,1.18)
        f.rect(AL,0,-.295,19.20,w+.052,.658,.09)
    f,w=face(g,(-15,-5.3),(27.32,2.84))
    f.rect(TIT,0,-.83,18.25,w,1.46,.48)
    for i in range(24):
        f.rect(G2,(i-11.5)*w/24,-.83,18.51,w/24-.044,1.42,.045)
    for x,y in [(-32,-6),(-6,-5),(17,-1),(43,1)]:
        for j in (0,.57):
            g.group(RIM);g.cyl(x+j,y,18.25,.18,.57,8)
            g.group(TIT);g.cyl(x+j,y,18.56,.206,.12,8)
    f=Face(g,-18.4,-8,.19);f.rect(AL,0,0,18.49,5.34,4.68,.93)
    for j in range(11):f.rect(TIT,0,(j-5)*.37,18.98,4.96,.064,.05)
# Depths and section thicknesses are photographic estimates.
WINDOW_REVEAL=.146
OFFICE_SILL=.098
SHELL_DEPTH=.29
FRAME_DEPTH=.115
def window(f,u,z,w=1.29,h=1.86):
    d=WINDOW_REVEAL
    f.slab(EDGE,u,.008,z,w+.11,h+.12)
    f.slab(GL,u,.016,z,w,h)
    for t in [-1,1]:
        f.rect('a76644 HandBrick',u+t*(w+.078)/2,d/2,z,.082,d,h+.15)
        f.rect('caa78b Trim',u,d*.5,z+t*(h*.5+.037),w+.19,d+.031,OFFICE_SILL)
    f.slab(RIM,u,.028,z+h*.34,w,.042)
    f.slab(RIM,u-w*.32,.028,z,.052,h)
def rear(g):
    for k,(a,b)in enumerate(pairs(NORTH)):
        f,w=face(g,b,a)
        f.rect(BRICK,0,-SHELL_DEPTH/2-WINDOW_REVEAL,14.195,w+.16,SHELL_DEPTH,10.01)
        f.rect(RIM,0,-.039,9.27,w+.06,.31,.154)
        f.rect(TAN,0,-.37,4.595,w+.19,.47,9.19)
        for i in range(1,5):f.slab('b28c6e Stone',0,-.114,4.67+i*.923,w,.021)
        count=8 if k==0 else (15 if k==12 else (3 if k==16 else int(k in [1,3,5,7])))
        for j in range(count):
            u=w*((j+.5)/count-.5)
            if k==12:u=(((j//3)-2)*.193+(j%3-1)*.052)*w
            inner=Face(g,*f.p(0,-WINDOW_REVEAL,0)[:2],atan2(f.b,f.a))
            for z in (11.78,15.69):window(inner,u,z)
            if j%3==1:
                f.slab(G4,u,-.11,6.49,.69,4.38)
                f.rect(DARK,u,-.028,6.49,.039,.165,4.38)
        if k in (0,12,16):
            for j in range(count//2):
                u=(j+.5)*w/(count//2)-w/2
                f.rect('955334 HandBrick',u,-.141,14.19,.019,.023,9.94)
    for a,b in [(NORTH[-1],(50.54,.21)),((50.54,.21),(48.88,.87)),((48.88,.87),(49.37,2.23)),((49.37,2.23),(42.85,5.02))]:
        f,w=face(g,b,a);f.rect(BRICK,0,-.11,14.19,w+.04,.22,9.99)
        f.rect(AL,0,-.14,19.2,w+.09,.4,.061)
        f.rect(TAN,0,-.15,4.6,w+.05,.32,9.2)
        if w>4:f.rect(AL,-w*.36,.013,14.95,.57,.038,8.42)
    for i,(a,b)in enumerate(pairs(CORE+CORE[:1])):
        f,w=face(g,b,a)
        parapet=18.4 if i==len(CORE)-1 else (20.54 if i==3 else 21.48)
        f.rect('dae0e2 Trim' if i!=3 else GL,0,-.127,parapet*.5,w+.057,.254,parapet)
        f.rect(AL,0,-.391,parapet,w+.097,.8,.084)
        for h in [5.0,9.33,13.48,17.45]:f.rect('aab8bb Trim',0,.014,h,w,.048,.042)
        for j in range(round(w/1.35)):f.slab('a9b6b9 Trim',-w/2+j*1.35,.013,(parapet+4.7)/2,.022,parapet-4.7)
    top(g,'d7d6d0 Stone',CORE,18.02)
    f=Face(g,-24.52,-21.87,-.052)
    f.rect(AL,0,0,19.57,4.69,7.46,3.14)
    f.rect(TIT,0,0,21.17,4.5,7.29,.12)
    for j in range(9):f.rect(RIM,0,(j-4)*.7,21.33,4.18,.17,.15)
    for a,b in [((-26.82,-12.62),(-27.11,-15)),((-21.27,-15.39),(-21.3,-12.9))]:
        f,w=face(g,b,a)
        f.rect(G3,0,-.18,11.35,w,.36,13.48)
        for z in (8.42,9.37,13.34,17.75):f.rect(AL,0,.01,z,w,.12,.102)
        for j in [-1,0,1]:f.rect(AL,w*.48*j,.005,11.37,.062,.13,13.36)
        if a[0]>-23:door(f,0,4.985,1.97,2.67,True)
    top(g,'cececa Stone',[(-26.9,-12.3),(-27.12,-15.32),(-21.2,-15.71),(-21.28,-12.49)],18.06)
def rough_wall(g,a,b,z0,z1,detail=False):
    f,w=face(g,a,b)
    f.rect('a48268 Stone',0,-.135,(z0+z1)/2,w+.042,.235,z1-z0)
    # Course joints and broken ashlar on the close-up sandstone oval.
    n=round((z1-z0)/(.185 if detail else .227));t=(z1-z0)/n
    for i in range(n):
        start=0;j=0
        while start<w:
            width=(.42+((i*13+j*29)%37)/47 if detail else 2.83+((i+j*13)%7)*.51)
            if w-start<width+.21:width=w-start
            f.slab([ASH,TAN,STONE,ASH,STONE,BUFF,ASH][(i*3+j*5+i*j)%7],start+width*.5-w*.5,.002,z0+t*(i+.5),max(.01,width-.011),t-.012)
            start+=width;j+=1
def door(f,u,z,w,h,double):
    n=2 if double else 1
    f.rect(DARK,u,.016,z+h*.5,w+.094,.095,h+.084)
    for i in range(n):
        U=u+w*((i+.5)/n-.5)
        f.slab(G4,U,.072,z+h*.5,w/n-.083,h-.147)
        f.slab('456373 Glass',U,.076,z+h*.53,w/n-.136,h-.224)
        f.rect(TIT,U,.086,z+.085,w/n-.056,.044,.155)
        v=U+(w/n*.5-.096)*(-1 if i else 1)
        f.bar(AL,(v,.19,z+.24),(v,.19,z+h-.13),.018,8)
        for hz in [.36,h-.29]:f.bar(AL,(v,.076,z+hz),(v,.19,z+hz),.016,6)
        f.rect(AL,v,.114,z+1.06,.05,.069,.105)
    for s in (-1,1):f.rect(RIM,u+s*(w/2+.051),.05,z+h*.5,.081,.107,h+.08)
    f.rect(AL,u,.106,z+.017,w+.21,.32,.034)
def south(g):
    for i,(a,b)in enumerate(pairs(SAW)):
        f,w=face(g,a,b)
        z=[4.414,4.414,3.792,3.792,3.17,3.17,3.17,3.17][i]
        za,zb=soff(a[0]),soff(b[0])
        n=1 if i%2 else round(w/1.86)
        for j in range(n):
            p,q=mix(a,b,j/n),mix(a,b,(j+1)/n)
            quad(g,[GL,G4,G2,G4][(i+j//2)%4],p,q,z-1.15,z-1.15,soff(p[0])+.13,soff(q[0])+.13)
            u=w*(j/n-.5);zt=soff(p[0])
            f.rect(DARK,u,.019,(zt+z-.56)*.5,.063,FRAME_DEPTH,zt-z+.68)
        if i%2:
            f.rect(TIT,w*.5,.02,(zb+z)/2,.21,.291,zb-z+.1)
            door(f,-.029,z,1.04,2.38,False)
        else:
            for j in range(8):
                hz=z+1.205*j
                W=w if hz<za-.04 else w*max(0,min(1,(zb-hz)/max(.01,zb-za)))
                if W>.05:f.rect(RIM,(w-W)/2,.042,hz,W,FRAME_DEPTH,.059)
            f.rect(DARK,w/2,.027,(zb+z)/2,.093,.14,zb-z)
        f.bar(TIT,(-w/2,.015,za),(w/2,.015,zb),.083,4)
    for i,(a,b)in enumerate(pairs(EAST)):
        f,w=face(g,a,b)
        rough_wall(g,a,b,.31,10.39)
        f.rect(TAN,0,0,10.38,w+.095,.26,.13)
        f.slab(G2,0,-.07,11.57,w+.095,2.41)
        for j in range(ceil(w/1.56)):f.rect(RIM,-w*.5+j*w/ceil(w/1.56),-.041,11.57,.071,.16,2.42)
        if i==1:
            f.rect(TIT,2.81,.038,4.95,4.72,.128,.84)
            f.slab(G4,2.81,.114,4.95,4.55,.672)
            f.rect(RIM,2.81,.13,4.95,.077,.057,.71)
        if i==5:door(f,0,2.11,1.24,2.44,False)
    for i,(a,b)in enumerate(pairs(WEST)):
        f,w=face(g,a,b)
        if i<2:
            f.rect(BRICK,0,-.072,14.2,w+.045,.166,9.95)
            f.rect(TAN,0,-.05,4.64,w+.039,.124,9.28)
        else:
            f.rect(G4,0,-.061,6.44,w+.06,.124,5.39)
            for j in range(ceil(w/1.69)):
                f.rect(TIT,w*(j/ceil(w/1.69)-.5),.03,6.8,.074,.16,4.65)
            for hz in (5.06,6.06,8.95):f.rect(TIT,0,.067,hz,w,.057,.067)
    for x in (-57.9,-48.76):
        g.group(AL);g.cyl(x,24.63,6.858,.176,4.43,12)
    for i,(a,b)in enumerate(pairs(POD)):rough_wall(g,a,b,4.59,max(soff(a[0]),soff(b[0]))+.16,True)
    f,w=face(g,*POD[2:4])
    f.rect(BUFF,.03,.03,6.94,3.54,.086,.57)
    TEXTS.append([*f.p(.03,.086,6.94),3.21,.314,'LEWIS KATZ BUILDING',True,atan2(f.b,f.a)])
    for a,b in [(POD[-1],(-24.09,9.76)),((-24.09,9.76),SAW[0])]:
        f,w=face(g,a,b);f.rect(G4,0,-.059,6.92,w+.028,.118,4.48)
        f.rect(RIM,0,.021,8.13,w,.052,.057)
    # Vestibule has two sidelights, dark returns, full-height pulls.
    f,w=face(g,(-23.9,12.22),(-20.38,11.96))
    f.rect(DARK,0,-1.206,6.51,w,2.38,3.03)
    for s in [-1,1]:
        f.rect(TIT,s*(w/2-.072),.039,6.51,.144,.19,3.11)
        f.slab(GL,s*1.264,.024,6.39,.533,2.55)
        for hz in (5.84,7.08):f.rect(EDGE,s*w*.5,-1.2,hz,.019,2.39,.018)
    f.rect(TIT,0,.054,7.98,w,.22,.186)
    door(f,0,5.024,1.876,2.644,True)
    f.slab('dce2e3 Trim',.485,.086,6.41,.41,.014)
    f.slab('dce2e3 Trim',.485,.086,6.37,.28,.011)
PARK=[(-12.17,-28.8),(-14.03,-29.15),(-19.32,-29.66),(-22.47,-29.92),
      (-25.68,-29.84),(-28,-29.65),(-31.45,-29.22),(-33.5,-28.84),
      (-31.98,-24.68),(-30.71,-24.52)]+CORE[2:]+[(-21.27,-15.39),
      (-21.3,-12.9),(-19.12,-12.78),(-16.59,-12.38),(-13.47,-23.96),
      (-11.08,-23.49),(-10.27,-25.27),(-12.99,-25.84)]
DELI=[(-47.83,26.36),(-46.41,27.61),(-45.6,28.05),(-44.46,28.44),
      (-43.28,28.64),(-41.68,28.74),(-40.08,28.58),(-38.22,28.16),
      (-36.4,27.51),(-34.65,26.64),(-33,25.57),(-31.8,24.63),(-30.3,23.23),
      (-28.99,21.67),(-27.86,19.96),(-26.95,18.12),(-26.25,16.2)]
class Deck:
    def __init__(self,g):self.g=g
    def pad(self,q,h,m=DECK,d=.87):
        top(self.g,m,q,h)
        for a,b in pairs(q+q[:1]):
            ha,hb=(h(*a),h(*b)) if callable(h) else (h,h)
            quad(self.g,TAN,a,b,ha-d,hb-d,ha,hb)
    def path(self,a,b,c,d,h1,h2=None,n=1):
        if h2 is None:h2=h1
        for j in range(n):
            lo=j/n;hi=(j+1)/n
            p,q,r,s=mix(a,d,lo),mix(b,c,lo),mix(b,c,hi),mix(a,d,hi)
            v=h1*(1-lo)+h2*lo;u=h1*(1-hi)+h2*hi
            m=[DECK,LIME,PAVE,DECK,FLOOR,DECK][j%6]
            poly(self.g,m,(*p,v),(*q,v),(*r,u),(*s,u))
            quad(self.g,TAN,p,s,v-.87,u-.87,v,u)
            quad(self.g,TAN,r,q,u-.87,v-.87,u,v)
def fixtures(g):
    deck=Deck(g)
    deck.pad(PARK,4.985)
    deck.pad(DELI+[(-25.6,16.3),(-24.41,19.61),(-21.53,20.58),(-18.31,13.4),
        (-17.61,11.33),(-20.34,10.74),(-24.11,9.69),(-25,10.4),(-25.08,10.83),
        (-25.57,11.47),(-29.34,15.08),(-39.45,21.19),(-40.35,21.27),
        (-41.44,20.63),(-45.54,22.77),(-48.45,22.8)],5.02,PAVE,.94)
    deck.path((-24.41,19.61),(-21.53,20.58),(-38.41,58.82),(-41.13,57.55),5.02,3.87,68)
    for a,b in pairs(DELI):
        f,w=face(g,a,b)
        f.rect(TAN,0,.223,5.03,w+.037,.456,.71)
        f.rect(BUFF,0,.239,5.42,w+.077,.484,.084)
        SOLIDS.append([*mix(a,b,.5),abs(a[0]-b[0])+.08,abs(a[1]-b[1])+.09,4.66,5.45])
    # Lateral paths meet the four surveyed terraces without flattening the site.
    for q,h in [
       ([(-16.86,13.64),(-16.2,11.73),(-12.4,12.7),(-12.19,11.29),(-3.16,13.39),(-3.16,15.45),
         (-13.54,38.77),(-14.47,37.1),(-11.49,30.43),(-12.32,30.04),(-11.45,28.16),(-10.65,28.52),
         (-7.81,22.19),(-8.66,21.82),(-7.79,19.92),(-6.97,20.28),(-5.42,16.77),(-16.66,15.31),
         (-19.45,21.55),(-19.95,20.57)],4.414),
       ([(-1.69,15.64),(-.98,13.87),(2.51,14.72),(2.88,13.26),(11.94,15.36),
         (11.94,17.45),(-4.19,53.94),(-5.25,52.47),(-2.44,46.13),(-3.25,45.75),
         (-2.38,43.86),(-1.59,44.21),(-1.2,43.35),(-2.03,42.99),(-1.16,41.1),
         (-.35,41.45),(0,40.62),(-.81,40.26),(.05,38.36),(.85,38.72),
         (4.8,29.79),(3.98,29.42),(4.84,27.53),(5.65,27.87),(6.06,26.96),(5.25,26.6),
         (6.14,24.69),(6.93,25.01),(9.72,18.76),(-1.47,17.26),(-11.19,39.09),(-11.58,37.81)],3.792),
       ([(13.42,17.63),(14.18,15.88),(17.74,16.71),(17.94,15.22),(32.69,18.78),
         (32.82,16.84),(43.07,17.82),(45.27,20.21),(43.76,21.06),(41.55,22.05),
         (40.14,22.42),(38.67,22.54),(26.35,20.97),(24.84,20.78),(13.63,19.27),(-1.87,54.13),(-2.37,53.09)],3.17)]:
        deck.pad(q,h,DECK,.94)
    deck.path((24.84,20.78),(26.35,20.97),(5.87,67.17),(4.81,65.90),3.17,3.12,75)
    # OPP stair polygons 1790, 733, 732 run down the lawn, steps across.
    for a,b,c,d,H,h in [
     ((-18.31,13.4),(-16.86,13.64),(-19.95,20.57),(-21.53,20.58),5.02,4.414),
     ((-3.16,15.45),(-1.69,15.64),(-11.58,37.81),(-13.22,37.99),4.414,3.792),
     ((11.94,17.45),(13.42,17.63),(-2.37,53.09),(-3.92,53.24),3.792,3.17)]:
        a1=(a[0]+.9,a[1]-2.02);b1=(b[0]+.9,b[1]-2.02)
        for i in range(4):
            p,q=mix(a1,b1,i/4),mix(a1,b1,(i+1)/4)
            r,s=mix(d,c,(i+1)/4),mix(d,c,i/4)
            k=H-(i+1)*(H-h)/5
            deck.pad([p,q,r,s],k,LIME if i%2 else PAVE,.235)
            f,w=face(g,p,s)
            f.rect(BUFF,0,.014,k-.027,w,.044,.051)
        # At the building end each rail is along the drop, clear of the route.
        p=(a[0]+.245,a[1]-.55,H+.91)
        q=(b[0]+.245,b[1]-.55,h+.91)
        RAILS.append([*p,*q]);g.group(AL)
        g.rod(p,q,.027,8)
        for pt in (p,q):g.rod(pt,(*pt[:2],pt[2]-.95),.022,7)
        for j in range(max(1,round(D(a,d)/8))):
            x,y=mix(a,d,(j+.46)/max(1,round(D(a,d)/8)));x-=.5
            g.group(DARK);g.cyl(x,y,H+.315,.107,.63,12)
            g.group('ffedc5 Trim');g.cyl(x,y,H+.594,.108,.14,12)
            g.group(DARK)
            for n in range(5):g.cyl(x,y,H+.533+n*.035,.11,.013,12)
            g.cyl(x,y,H+.692,.115,.046,12,.068)
    # Small staggered slabs at the photographed entrance and on the west patio.
    for x,y,nu,nv in [(-22.11,12.44,9,11),(-35.17,20.97,14,7),(-41.53,24.44,10,6)]:
        f=Face(g,x,y,.416 if x>-30 else -.52)
        for i in range(nv):
            for j in range(nu):
                u=(j-nu/2+.5)*.294
                v=i*.613+(j%2)*.306
                a,b,h=f.p(u,v,5.03)
                if x>-30 and (a+.444*(b-13.4)>-18.92 or b<12.52):continue
                m=['d7bf9d Stone','d4bf9e Stone','d2b898 Stone','cbb294 Stone','e0caad Stone','d7c3a8 Stone'][(i*7+j*9+i*j)%6]
                f.surface(m,*[(u+p,v+q,5.027)for p,q in [(-.144,-.302),(.144,-.302),(.144,.302),(-.144,.302)]])
    # Benches align to the small OPP landings off the upper walk.
    for x,y,z in [(-7.80,21.05,4.414),(-11.46,29.28,4.414),
        (6.10,25.81,3.792),(4.78,28.65,3.792),(.83,39.43,3.792),(-1.22,42.11,3.792),(-2.49,44.9,3.792)]:
        f=Face(g,x,y,1.988)
        for j in range(6):f.rect('946c4d Trim',0,(j-2.5)*.073,z+.47,1.76,.068,.055)
        for side in [-1,1]:
            u=.67*side
            f.rect(DARK,u,0,z+.398,.065,.472,.092)
            for s in [-1,1]:
                f.bar(DARK,(u,.133*s,z+.4),(u,.203*s,z+.03),.029)
        SOLIDS.append([x,y,.71,1.56,z,z+.488])
def furniture(g):
    # The patio mesh chairs have individual legs and separate tables.
    for j,(x,y) in enumerate([(-31.46,20.06),(-34.24,22.49),(-37.11,23.92),(-40.37,25.19),(-44.05,25.32)]):
        g.group(RIM);g.cyl(x,y,5.373,.058,.71,10)
        for a in (0,pi/2):
            f=Face(g,x,y,a);f.rect(TIT,0,0,5.063,.785,.065,.074)
        g.group('bfc7c2 Trim');g.cyl(x,y,5.751,.505,.067,24)
        g.group(AL);g.ring(x,y,5.766,.514,.502,.054,24)
        SOLIDS.append([x,y,.86,.86,4.99,5.79])
        for i in range(3):
            a=j*1.57+2*i*pi/3
            u,v=x-.814*sin(a),y+.814*cos(a)
            f=Face(g,u,v,a)
            f.rect(RIM,0,0,5.47,.408,.407,.049)
            f.rect(TIT,0,.198,5.713,.438,.045,.326)
            for t in [-1,1]:
                f.bar(AL,(t*.202,-.204,5.04),(t*.202,-.161,5.471),.016,5)
                f.bar(AL,(t*.21,.207,5.04),(t*.21,.208,5.89),.016,5)
                f.bar(AL,(t*.21,.208,5.89),(-t*.21,.208,5.89),.016,5) if t==1 else None
    for x,y,z in [(-24.541,11.60,5.02),(2.04,15.27,3.79),(17.32,17.29,3.17)]:
        g.group(EDGE);g.cyl(x,y,z+.419,.275,.82,16)
        for i in range(18):
            a=i*pi/9
            g.group(DARK);g.cyl(x+.282*cos(a),y+.282*sin(a),z+.445,.015,.842,5)
        g.ring(x,y,z+.87,.313,.217,.053,20)
        g.ring(x,y,z+.733,.302,.242,.044,20)
        SOLIDS.append([x,y,.525,.525,z,z+.895])
def collisions():
    envelope=WEST+POD[1:]+[(-24.09,9.76),(-23.9,12.22),(-20.38,11.96)]+SAW+EAST[1:]+NORTH[::-1]
    strips(envelope,-4,9.04,.31)
    strips(CORE,-4,21.48)
    strips([(-26.82,-12.54),(-27.11,-15.22),(-21.27,-15.56),(-21.3,-12.77)],-4,18.03)
    strips(NORTH+[(50.54,.21),(48.88,.87),(49.37,2.23),(42.85,5.02)]+SPINE[-3::-1]+[(-57.97,19.53)],9,18.16,.58)
    strips(FRONT+SPINE[::-1],12.7,18,.68)
    for x in [-57.9,-48.76]:SOLIDS.append([x,24.63,.31,.31,4.61,9.05])
def make():
    SOLIDS.clear();RAILS.clear();TEXTS.clear()
    collisions()
    out={}
    for key,fn in [('180  Rising library glass',ribbon),('181  Planted roof and skylight',planted),
        ('182  North offices and tower',rear),('183  Stone court and south entries',south),
        ('184  Stepped lawns',fixtures),('185  Terrace furniture',furniture)]:
        g=Kit(key);fn(g)
        out[key]={k:v for k,v in g.groups.items() if v[1]}
    return out
if __name__=='__main__':
    result=make()
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,separators=(',',':')),encoding='utf8')
    print('Lewis Katz',sum(len(f)for d in result.values()for v,f in d.values()),'triangles',len(SOLIDS),'colliders')
