"""Old Main levels 3–4. Height registration uses the ceiling, upper sashes
and roof hips. Slopes and flights are fitted estimates, not surveyed sections.
The last marked UP flight leads to a study landing, then a shortcut.
"""
from pathlib import Path
import json
from foyer_level import Level
from foyer_upperplan import fit as partitions
from foyer_bayglass import _outside

Y=(4.32,9.744,12.42)
SECTIONS={'3':(7.9,-25.26,10.03,25.43,-4.87,34.94,-12.18,13.88),
          '4':(7.,-23.75,9.,26.,-3.95,34.05,-11.,12.8)}
def runs(bounds):
    r,n,s,b,z,w,t,u=bounds
    return [(-r,r,n,s),(-b,-r,z,s),(r,b,z,s),(-w,-b,t,u),(b,w,t,u)]
def border(L,shape):
    g=L.g
    r,n,s,b,z,w,t,u=shape
    g.group(L.name+'envelope')
    def wall(axis,c,a,b,s):
        mid=(a+b)/2
        dep=c+s*.057
        g.box(mid if axis else dep,dep if axis else mid,L.H+L.clear/2,
              b-a if axis else .114,.114 if axis else b-a,L.clear,'paper')
    wall(1,n,-r-.114,r+.114,-1)
    wall(1,s,-b,b,1)
    for sign in (-1,1):
        wall(0,sign*r,n,z,sign)
        if L.key=='4':
            # Headroom over the return landing extends behind the attic setback.
            wall(1,z,*sorted((sign*r,sign*21.93)),-1)
            wall(1,z,*sorted((sign*25.27,sign*b)),-1)
        else:wall(1,z,*sorted((sign*r,sign*b)),-1)
        wall(0,sign*b,t,z,-sign)
        wall(0,sign*b,s,u,-sign)
        wall(1,t,*sorted((sign*(b-.114),sign*(w+.114))),-1)
        wall(1,u,*sorted((sign*(b-.114),sign*(w+.114))),1)
        wall(0,sign*w,t,u,sign)
    for side in [-1,1]:
        a=23.60*side
        L.wall(0,a-1.67,z,.32)
        L.wall(0,a+1.67,z,.32)
        L.wall(1,.32,a-1.67,a+1.67,(a,0,2.55))

def roof(x,z):
    # Hip heights, set inside the model's existing roof surfaces.
    x=abs(x)
    return min(14.83,max(13.60,17.34-min(
        max(abs(z-2.59)*.502,(x-22.63)*.557),
        max(x*.50,(abs(z+13.36)-5.1)*.535),
        max(abs(x-30.15)*.712,(abs(z-.84)-7.2)*.598))))
def plaster(g):
    # A wall can cross a valley even when its two ends are well below
    # the slate. Subdivide above the low ceiling instead of drawing a
    # single chord through a hip. Keep the trim the same depth below it.
    from foyer_neutral import split
    from math import floor
    for name,mat in list(g.m):
        if not name.startswith('Level 4 | plan ') or not name.endswith(('envelope','walls','piers')):continue
        v,uv,faces,ids=g.m.pop((name,mat))
        g.group(name)
        def pieces(p,axis):
            a=min(k[axis] for k in p);b=max(k[axis] for k in p)
            # Skip flat spans and retain only changes of slope. Cutting
            # every 125 mm along a level wall wastes over 100k triangles.
            v=min(k[1-axis] for k in p);w=max(k[1-axis] for k in p)
            samples=[a]+[i/8 for i in range(floor(a*8)+1,floor(b*8)+1) if a+1e-5<i/8<b-1e-5]+[b]
            cuts=set()
            for t in (v,(v+w)/2,w):
                h=[roof(t,x) if axis else roof(x,t) for x in samples]
                for i,x in enumerate(samples[1:-1],1):
                    u=(x-samples[i-1])/(samples[i+1]-samples[i-1])
                    if abs(h[i]-h[i-1]*(1-u)-h[i+1]*u)>.0001:cuts.add(x)
            for x in sorted(cuts):
                left,p=split(p,axis,x)
                if len(left)>2:yield left
            if len(p)>2:yield p
        def fit(x,z,h):
            if h<=12.55:return x,z,h
            if mat=='paper':return x,z,12.42+(h-12.42)*(roof(x,z)+.021-12.42)/2.41
            return x,z,h+roof(x,z)-14.83
        for i in range(0,len(faces),3):
            tri=[v[3*k:3*k+3] for k in faces[i:i+3]]
            if max(t[2] for t in tri)<14:
                g.face(tri[::-1],mat)
                continue
            for seg in pieces(tri,0):
                for q in pieces(seg,1):
                    g.face([fit(*k) for k in q[::-1]],mat)
    g.group('Attic | sloped ceiling')
    def tile(a,b,c,d):
        if min(b-a,d-c)<.001:return
        x=[a]+[k*.5 for k in range(-72,72) if a<k*.5<b]+[b]
        z=[c]+[k*.5 for k in range(-54,32) if c<k*.5<d]+[d]
        for i,u in enumerate(x[:-1]):
            for j,w in enumerate(z[:-1]):
                def quad(a,b,c,d,depth):
                    pts=[(m,n,roof(m,n)) for m,n in [(a,c),(a,d),(b,d),(b,c)]]
                    midx,midz=(a+b)/2,(c+d)/2
                    if depth and max(p[2] for p in pts)-min(p[2] for p in pts)>.018 and (abs((pts[0][2]+pts[2][2])*.5-roof(midx,midz))>.009 or abs(pts[0][2]+pts[2][2]-pts[1][2]-pts[3][2])>.018):
                        for l,r in ((a,midx),(midx,b)):
                            for t,h in ((c,midz),(midz,d)):quad(l,r,t,h,depth-1)
                    else:g.face(pts,'paper')
                quad(u,x[i+1],w,z[j+1],2)
    for a,b,c,d in runs(SECTIONS['4']):
        # The narrow stair climbs through the ceiling beside 401.
        if a<1.46 and b>6:
            tile(a,b,c,3.08);tile(a,1.46,3.08,4.45);tile(a,b,4.45,d);tile(6.90,b,3.08,4.45)
        else:tile(a,b,c,d)
    for s in [-1,1]:tile(*sorted((s*21.93,s*25.27)),-4.79,-3.95)
def decking(L,shape):
    # Each return stair cuts both floor and ceiling. The flight assembly
    # supplies the missing landing, its treads and the wall behind them.
    holes=[(-25.27,-21.93,-4.79,-.50),(21.93,25.27,-4.79,-.50),(7.85,11.27,4.58,8.91)]
    for a,b,c,d in runs(shape):
        xs=sorted(set([a,b]+[v for h in holes for v in h[:2] if a<v<b]))
        zs=sorted(set([c,d]+[v for h in holes for v in h[2:] if c<v<d]))
        for l,r in zip(xs,xs[1:]):
            for m,n in zip(zs,zs[1:]):
                if any(x<(l+r)/2<y and f<(m+n)/2<t for x,y,f,t in holes):continue
                L.floor(l,r,m,n)
                if L.key=='3':L.ceiling(l,r,m,n)
def flights(g):
    from foyer_exits import shift
    from math import pi,cos,sin
    # Local depth increases in the outbound direction. The outer lane
    # goes up, leaving the inside lane available for the return.
    for i,(a,s,z,sgn) in enumerate([(-23.6,-1,-.50,-1),(23.60,1,-.50,-1),(9.56,1,4.58,1)]):
        center=i==2
        length=3.16
        landing=4.33 if center else 4.29
        span=1.69 if center else 1.649
        def box(u,d,y,w,t,h,mat):g.box(a+s*u,z+sgn*d,y,w,t,h,mat)
        def pos(u,d,y):return (a+s*u,z+sgn*d,y)
        g.group('Upper stair '+str(i)+' | lining')
        # The second-floor ceiling ends well below the third-floor slab.
        # Close that void at the mouth of the shaft, behind the last tread.
        ceiling=7.68
        head=Y[1]-.014
        box(0,-.054,(ceiling+head)/2,3.40,.108,head-ceiling,'paper')
        box(0,.004,ceiling+.032,3.298,.034,.037,'rule')
        if not center:
            # At 2F retain the skewed mouth from the original flight.
            box(.84,-.34,4.297,1.635,.68,.038,'paper')
            left,right=sorted((a-s*1.67,a+s*1.67))
            outline=[(left,z),(right,z),(right,shift(right)-1.40),(left,shift(left)-1.40)]
            g.loft(*[[(x,q,y) for x,q in outline] for y in (ceiling,ceiling+.12)],'paper')
            for k in [-1,1]:
                box(k*1.694,2.03,(7.00+head)/2,.105,4.555,head-7.00,'paper')
                box(k*1.69,3.89,12.976,.104,.829,1.35,'paper')
            # The original rear wall is skewed too. Continue straight to
            # the landing slab so there is no opening at its short corner.
            box(0,landing+.035,(7.00+head)/2,3.373,.070,head-7.00,'paper')
        else:
            # At 201 the west wall steps back at ceiling height. The east
            # lining reaches the foot of the flight, covering the offset
            # between the narrower stair and the lower room wall.
            box(-1.698,landing/2,(7.66+head)/2,.114,landing+.04,head-7.66,'paper')
            box(-1.571,landing/2,7.74,.265,landing,.12,'paper')
            box(1.766,landing/2,(4.315+head)/2,.250,landing,head-4.315,'paper')
            box(.112,landing+.058,(4.315+head)/2,3.60,.116,head-4.315,'paper')
            box(-.857,.009,6.011,1.59,.106,3.392,'paper')
        if not center:box(0,landing+.026,12.997,span*2,.055,1.475,'paper')
        for j in range(2):
            g.group('Upper stair '+str(i)+' | '+str(j+2)+' to '+str(j+3))
            n=(14,8)[j];base=Y[j];rise=(Y[j+1]-base)/(2*n)
            pitch=length/n
            mid=base+n*rise
            box(0,.5*(length+landing),mid-.069,span*2,landing-length,.138,'paper')
            # A full centre spine separates flights on the upper levels.
            box(0,length/2,base+n*rise,.14,length,2*n*rise,'paper')
            for k in (1,-1):
                if j==1:
                    # Plaster underside of the overhead flight. The last
                    # return tread is already level with the landing.
                    end=length if k>0 else length-pitch
                    def soffit(d):
                        return mid-.138-k*rise*(end-d)/pitch
                    for start,stop in [(0,end),(end,length)]:
                        if stop<=start:continue
                        profile=((.067,start),(span,start),(span,stop),(.067,stop))
                        g.loft(*[[pos(k*u,d,soffit(min(d,end))+h) for u,d in profile]
                                 for h in (0,.112)],'paper')
                for m in range(n):
                    top=base+rise*(m+1 if k>0 else 2*n-m-1)
                    d=(m+.5)*pitch
                    box(k*(span+.07)/2,d,top-.053,span-.07,pitch,.106,'paper')
                    edge=m*pitch if k>0 else (m+1)*pitch
                    if not (j==1 and k<0 and m==n-1):
                        box(k*(span+.07)/2,edge+k*.012,top-.075-rise/2,span-.07,.024,rise+.057,'rule')
                    box(k*(span+.07)/2,edge+k*.016,top+.0015,span-.08,.023,.003,'pencil')
                for t in (.135,span-.088):
                    A=base+rise*(1 if k>0 else 2*n)
                    end=length-pitch if j==0 and k>0 else length
                    def rail(d):return A+.904+k*rise*min(d,end)/pitch
                    g.rod(pos(k*t,0,rail(0)),pos(k*t,end,rail(end)),.027,'pencil',8)
                    if end<length:
                        g.rod(pos(k*t,end,rail(end)),pos(k*t,length,rail(end)),.027,'pencil',8)
                    for m in range(0,n,3):
                        d=(m+.3)*pitch
                        g.rod(pos(k*t,d,base+rise*(m+1 if k>0 else 2*n-m-1)),pos(k*t,d,rail(d)),.018,'rule',6)
            if j==0:
                # Return the inside rail around the spine. The outer rail
                # follows both walls without cutting across the turn.
                level=mid+.904
                def turn(path):
                    for p,q in zip(path,path[1:]):
                        g.rod(pos(*p,level),pos(*q,level),.027,'pencil',8)
                turn([(.135*cos(pi*i/12),length+.105*sin(pi*i/12)) for i in range(13)])
                side=span-.088
                back=landing-.093
                r=.098
                arc=[(side-r+r*cos(pi*i/12),back-r+r*sin(pi*i/12)) for i in range(7)]
                turn([(side,length)]+arc+[(-x,d) for x,d in reversed(arc)]+[(-side,length)])
                for k in (-1,1):
                    g.rod(pos(k*side,length+.36,level),pos(k*1.67,length+.36,level),.018,'rule',6)
                    g.rod(pos(k*.98,back,level),pos(k*.98,landing+.02,level),.018,'rule',6)
        g.group('Upper stair '+str(i)+' | top guard')
        for q in range(10):box(.08+q*.165,-.004,12.928,.027,.033,1.016,'rule')
        box(.84,0,13.44,1.63,.046,.054,'pencil')
    g.group('Attic | indicated west flight')
    for j in range(14):
        t=12.42+(j+1)*.15
        x=5.99-(j+.5)*.24
        g.box(x,3.765,(12.422+t)*.5,.24,1.252,t-12.422,'paper')
        g.box(x+.105,3.765,t+.002,.021,1.245,.004,'pencil')
    g.box(2.045,3.765,14.456,1.17,1.252,.128,'paper')
    g.box(1.48,3.765,14.405,.09,1.369,3.97,'paper')
    g.box(2.045,3.765,13.436,1.17,1.262,2.037,'paper')
    for z in [3.107,4.422]:
        g.box(4.187,z,15.588,5.448,.071,1.577,'paper')
        g.rod((5.99,3.765+(z-3.765)*.87,13.46),(2.63,3.765+(z-3.765)*.87,15.425),.026,'pencil',8)
    g.box(4.187,3.765,16.365,5.45,1.37,.086,'paper')
    g.box(6.857,3.765,15.588,.104,1.352,1.577,'paper')

def fit(g,hinges):
    data={}
    for j,key in enumerate(('3','4')):
        L=Level(g,hinges,key,Y[j+1],(2.52,2.41)[j])
        shape=SECTIONS[key]
        border(L,shape)
        decking(L,shape)
        labels=partitions(L,key)
        data[key]=dict(L.out(),labels=labels,bounds=shape)
    plaster(g)
    flights(g)
    return data
