"""Upper north rooms along the passages, from Old Main sheets 5 and 6.

On sheet 5 turn the drawing 180 degrees before reading the wall gaps.
Register the hall centerline, return stairs and existing window reveals
separately. Interior widths, clear heights and door swings are estimates.
The crossed square is represented as a closed shaft with no assigned use.
"""
from foyer_wings import ARCADE, DOORS, STOREY
from foyer_exits import shift


def fit(g,wall):
    H=STOREY
    data=dict(doors=[],walls=[],passages=[list(v) for v in ARCADE],entries=[])
    for s in (-1,1):
        name=('West' if s<0 else 'East')+' | plan upper north'
        g.group(name)
        left,right=8.02,21.78
        def line(a):return shift(s*a)-1.58
        edge=-4.87
        data['entries'].extend(s*a for a in DOORS[s,1][0])
        # Fit against the original masonry. Carry one structural plane
        # under the entire run, including the new door thresholds.
        outline=[(s*left,edge),(s*right,edge),
                 (s*right,line(right)+.182),(s*left,line(left)+.182)]
        for height in (H-.111,H+3.36):
            g.loft(*[[(x,z,y) for x,z in outline] for y in (height,height+.108)],'paper')
        wall(s,H,1,-1,edge,left,right)
        for x in range(9,22):
            z=line(x)
            g.box(s*x,(edge+z)/2,H-.001,.009,z-edge-.08,.002,'e2eaf0')
        for z in (-4,-3,-2,-1):
            start=max(left,7.78+(z+1.628)*24.08/(2.16 if s>0 else 2.36))
            if start<right-.09:
                g.box(s*(start+right)/2,z,H-.0015,right-start-.08,.008,.003,'e2eaf0')
        def segment(x,z,X,Z):
            # Coordinates in absolute wing distance. Store the same signed
            # wall ends for the walking code instead of a second room map.
            assert x==X or z==Z
            data['walls'].append([s*x,z,s*X,Z])
            for y,h,d,m in [(1.68,3.36,.102,'paper'),(.058,.116,.136,'rule'),
                            (3.308,.044,.126,'rule')]:
                g.box(s*(x+X)/2,(z+Z)/2,H+y,abs(X-x)+d,abs(Z-z)+d,h,m)
        def gate(x,z,dx,dz):
            # Local u runs along the wall. Positive v is the open side.
            # All six inner doors open into the room away from circulation.
            x*=s
            assert (dx,dz) in ((1,0),(0,-1))
            data['doors'].append([x,z,dx,dz])
            def place(u,v):return x+dx*v-dz*u,z+dz*v+dx*u
            def box(u,v,y,w,d,h,mat):
                g.box(*place(u,v),H+y,*((d,w) if dx else (w,d)),h,mat)
            box(0,0,2.788,.934,.102,1.144,'paper')
            box(0,0,2.18,.928,.158,.076,'rule')
            box(0,0,.005,.924,.184,.016,'rule')
            for k in (-1,1):
                box(k*.438,0,1.074,.046,.155,2.148,'rule')
                box(k*.417,-.045,1.074,.044,.023,2.148,'rule')
                box(k*.445,-.083,1.082,.012,.012,2.164,'pencil')
            section=name+' leaf %+.2f %+.2f'%(x,z)
            g.group(section)
            g.wing_hinges[section]=[*place(-.399,.031),1,'partition',x,z,H]
            box(0,0,1.079,.80,.047,2.112,'paper')
            for k in (-1,1):
                box(.316,k*.027,1.015,.047,.008,.185,'rule')
                box(.317,k*.055,1.041,.017,.064,.019,'pencil')
                box(.271,k*.084,1.042,.117,.023,.02,'pencil')
            g.group(name)
        def across(a,b,z,gaps):
            for c in gaps:
                segment(a,z,c-.502,z)
                gate(c,z,0,-1)
                a=c+.502
            segment(a,z,b,z)
        def along(x,a,b,c):
            segment(x,a,x,c-.502)
            gate(x,c,1,0)
            segment(x,c+.502,x,b)
        for x in (left,right):
            segment(x,edge,x,line(x))
        if s>0:
            # Room 200. Behind the two posts are three openings and
            # a right turn. The first partition clears the window jamb.
            across(left,17.65,-2.56,(10.04,11.66,15.0))
            for x in (10.64,14.32):
                segment(x,edge,x,-2.56)
            along(17.65,edge,line(17.65),-1.79)
            segment(20.15,line(20.15),20.15,-1.74)
            segment(20.15,-1.74,right,-1.74)
        else:
            # 206A connects sideways to its next room. Two small returns
            # at the corridor are separate from the shaft by the stairs.
            along(12.19,edge,line(12.19),-1.87)
            segment(17.67,edge,17.67,line(17.67))
            segment(16.18,line(16.18),16.18,-1.98)
            segment(16.18,-1.98,17.67,-1.98)
            across(17.67,right,-2.29,(18.37,))
            segment(19.48,-2.29,19.48,line(19.48))
            # A shallow flush outline on the corridor face. Never cut
            # the wall here or create an ordinary walk-through leaf.
            def p(u,y,d):
                x=-20.23+u
                return x,shift(x)-1.4+d,H+y
            def strip(a,b,c,d,t,m):
                g.face([p(x,y,t) for x,y in ((a,c),(b,c),(b,d),(a,d))],m)
            strip(-.621,.621,.127,2.28,.009,'rule')
            strip(-.554,.554,.129,2.195,.013,'e2eaf0')
            strip(-.008,.008,.13,2.193,.015,'rule')
    return data
