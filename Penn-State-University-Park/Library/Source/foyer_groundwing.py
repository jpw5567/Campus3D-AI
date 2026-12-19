"""First-floor rooms on either side of the central passages, sheets 3 and 4.

The corridor and outward facing masonry are registered separately. The
schematic room boundaries have been fitted to their actual window bays.
The curved partition at 101 follows the plan symbol. Its height, door
swings, frame types and details of the smaller returns are estimates.
"""
from math import hypot,atan2
from foyer_exits import shift
from foyer_wings import DOORS
from foyer_205 import door
import foyer_cross


def fit(g,wall):
    data=dict(walls=[],doors=[],entries=[])
    def segment(x,z,X,Z):
        length=hypot(x-X,z-Z)
        assert length>.002,(x,z,X,Z)
        data['walls'].append([x,z,X,Z])
        for y,h,w,m in ((1.68,3.36,.114,'paper'),(.059,.118,.144,'rule'),
                        (3.297,.043,.138,'rule')):
            g.box((x+X)/2,(z+Z)/2,y,length+.002,w,h,m,atan2(z-Z,X-x))

    def run(axis,c,a,b,openings=()):
        def loc(t):return (c,t) if not axis else (t,c)
        for t,d in openings:
            assert a<t-.48<t+.48<b,(axis,c,a,t,b)
            segment(*loc(a),*loc(t-.48))
            x,z=loc(t)
            dx,dz=(0,d) if axis else (d,0)
            data['doors'].append([x,z,dx,dz])
            old=g.current
            door(g,g.wing_hinges,x,z,dx,dz,'Room %+.2f %+.2f'%(x,z),'Ground wing',0)
            g.group(old)
            a=t+.48
        segment(*loc(a),*loc(b))
    def X(x,a,b,*openings):run(0,x,a,b,openings)
    def Z(z,a,b,*openings):run(1,z,a,b,openings)
    def n(x):return shift(x)-1.565
    def p(x):return shift(x)+1.565

    for s in (-1,1):
        for side in (-1,1):
            name=('West' if s<0 else 'East')+' | plan first floor '+('north' if side<0 else 'south')
            g.group(name)
            left,right=8.02,21.78 if side<0 else 25.43
            near=n if side<0 else p
            edge=-4.87 if side<0 else 10.03
            for a in DOORS[s,0][int(side>0)]:
                if left<a<right:data['entries'].append([s*a,side])
            # A continuous deck serves all the small rooms. Where the
            # plaster corridor curves overhead, close the 82 cm backing
            # strip above the vertical office wall up to the soffit.
            def slab(a,b,h,t):
                corners=[(s*left,a(s*left)),(s*right,a(s*right)),
                         (s*right,b(s*right)),(s*left,b(s*left))]
                g.loft(*[[(u,v,y) for u,v in corners] for y in (h,h+t)],'paper')
            for h,t in [(-.111,.108),(3.36,.108)]:
                slab(lambda x:shift(x)+1.397*side,lambda x:edge,h,t)
            slab(lambda x:shift(x)+1.425*side,lambda x:shift(x)+1.579*side,2.536,.83)
            wall(s,0,1,side,edge,left,right)
            for i in range(9,int(right)+1):
                a,b=sorted((near(s*i),edge))
                g.box(s*i,(a+b)/2,-.001,.008,b-a-.136,.002,'e2eaf0')
            for j in range(-4,10):
                if side*(j-edge)>-.08 or side*(j-near(s*left))<.08:continue
                l,r=left,right
                if side*(j-near(s*right))<.08:
                    r=left+(j-.08*side-near(s*left))*(right-left)/(near(s*right)-near(s*left))
                if r-l>.12:g.box(s*(l+r)/2,j,-.001,r-l-.08,.008,.002,'e2eaf0')
            if (s,side) in foyer_cross.CENTRES:
                foyer_cross.ends(g,s,side,*sorted([near(s*left),edge]))
            else:X(s*left,near(s*left),edge)
            if side<0:
                X(s*right,edge,near(s*right))
            elif s>0:
                X(right,near(right),edge)
            else:
                # The 117 passage continues past the tall outer wing.
                X(-right,near(-right),5.18)
                X(-right,6.38,edge)
                g.box(-right,5.78,2.847,.114,1.20,1.026,'paper')

    # 100 has its own entry from the hall. 108 opens into the two
    # adjacent bays and across into 107, which has a separate hall door.
    g.group('East | plan 100 108 107')
    X(12.14,-4.87,n(12.14),(-1.98,-1))
    Z(-2.89,8.02,12.14)
    Z(-2.81,12.14,15.86,(13.07,-1))
    X(15.86,-4.87,-2.81)
    X(17.92,-4.87,n(17.92),(-3.06,1))
    X(20.53,-1.69,n(20.53))
    Z(-1.69,20.53,21.78)

    # 113. The crossed square on sheet 4 lines up with its counterpart
    # above. It has a closed face and no passage into the stair.
    g.group('West | plan 113')
    X(-10.56,-4.87,n(-10.56),(-1.98,-1))
    Z(-2.96,-17.63,-10.56,(-15.58,-1),(-13.37,-1))
    X(-14.22,-4.87,-2.96)
    X(-17.63,-4.87,n(-17.63),(-2.35,-1))
    X(-19.55,-2.04,n(-19.55))
    Z(-1.72,-19.55,-17.63)
    Z(-2.04,-21.78,-19.55)
    def strip(l,r,low,high,d,m):
        g.face([(x,shift(x)-1.40+d,h) for x,h in
                ((l,low),(r,low),(r,high),(l,high))],m)
    strip(-21.15,-19.91,.24,2.28,.009,'rule')
    strip(-21.09,-19.97,.25,2.19,.014,'e2eaf0')
    strip(-20.54,-20.52,.25,2.19,.018,'rule')

    # 101 has a bowed dividing screen with routes around both ends.
    g.group('East | plan 101 102 103')
    def bow(t):return (10.97-.59*t*t,6.14+2.91*t)
    for j in range(-10,10):segment(*bow(j/10),*bow((j+1)/10))
    Z(6.14,10.97,14.93)
    X(14.93,p(14.93),10.03,(3.77,-1),(7.36,-1))
    Z(6.36,17.98,22.08)
    X(17.98,6.36,10.03,(7.48,1))
    X(22.08,p(22.08),10.03,(4.14,-1))
    X(24.74,8.11,10.03)
    Z(8.11,24.74,25.43)

    # 120 and the rooms reached through the west end of 117.
    g.group('West | plan 120 117')
    X(-14.86,p(-14.86),10.03)
    X(-11.43,p(-11.43),10.03,(5.24,1))
    Z(6.53,-14.86,-11.43,(-14.08,1))
    X(-20.24,p(-20.24),5.04)
    Z(6.49,-25.43,-14.86,(-23.39,1),(-21.39,1),(-15.57,1))
    X(-22.16,6.49,10.03)
    X(-18.58,7.77,10.03)
    return data
