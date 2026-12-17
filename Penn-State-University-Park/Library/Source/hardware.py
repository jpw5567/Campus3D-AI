"""Entrance based on the close-up of the doors (Onward State, Apr. 2024)
and the May 2022 oblique view. Measurements are interpreted in metres.
"""
from math import pi,cos,sin,sqrt
from kit import cross,sub,unit

def circle(g,levels,n,fn):
    rings=[[fn(a,r,2*pi*j/n) for j in range(n)] for a,r in levels]
    g.poly(rings[0][::-1]); g.poly(rings[-1])
    for prev,nxt in zip(rings,rings[1:]):
        for j in range(n):g.poly([prev[j-1],prev[j],nxt[j],nxt[j-1]])

def pull(g,x,y,z,sign):
    # Shallow concentric mounting feet, with the grip bowing forward from them.
    for s in [-1,1]:
        circle(g,[(-.002,.0135),(.001,.0159),(.003,.0159),(.0045,.0145),(.005,.0127),(.007,.0121),(.009,.01065),(.011,.0094)],16,
               lambda a,r,t:(x+r*cos(t),y+a,z+s*.094-r*sin(t)))
    # Sweep smoothly through the two rounded shoulders and into a tapered spindle.
    path=[]
    for i in range(10):
        a=i*pi/18
        path.append((.008+.033*sin(a),-.094+.029*(1-cos(a)),.009-.0019*sin(a)))
    for i in range(1,20):
        t=i/20
        path.append((.041+.0115*sin(pi*t)**2,-.065+.13*t,.0071+.0077*sin(pi*t)**1.65))
    path.extend([(u,-v,r) for u,v,r in path[:10][::-1]])
    rings=[]
    for j,(u,v,r) in enumerate(path):
        a=path[max(0,j-1)];b=path[min(len(path)-1,j+1)]
        _,dy,dz=unit((0,b[0]-a[0],b[1]-a[1]))
        rings.append([(x+r*cos(i*pi/7)*.9,y+u+dz*r*sin(i*pi/7),z+v-dy*r*sin(i*pi/7)) for i in range(14)])
    g.poly(rings[0][::-1]);g.poly(rings[-1])
    for a,b in zip(rings,rings[1:]):
        for j in range(len(a)):g.poly([a[j-1],a[j],b[j],b[j-1]])
def panel(g,x,y,z,w,h):
    # Recessed shadow groove, stepped ogee band and raised centre field.
    levels=[(0,-.001),(.005,.005),(.010,.005),(.017,.001),(.024,.004),(.030,.011),(.042,.017),(.049,.021),(.054,.023)]
    rings=[[(x+sx*(w*.5-t),y+yy,z+sz*(h*.5-t)) for sx,sz in [(-1,-1),(-1,1),(1,1),(1,-1)]] for t,yy in levels]
    for a,b in zip(rings,rings[1:]):
        for i in range(4):g.poly([a[i-1],a[i],b[i],b[i-1]])
    g.poly(rings[-1]);g.poly(rings[0][::-1])
def build(g):
    for u in (-3.19,0,3.19):
        y=15.824
        g.group('Entrance • Rebated head and jambs')
        g.box(u,15.688,3.84,2.065,.099,2.89)
        g.box(u,15.94,5.272,2.144,.276,.133,.018)
        g.box(u,15.905,5.198,1.927,.189,.032,.009)
        # Seat the curved transom on the rebated head, bridging the
        # 74 mm reveal between the door face and the inset glass.
        g.box(u,15.753,5.304,2.041,.144,.082,.007)
        g.box(u,15.926,5.339,2.065,.286,.029,.005)
        g.box(u,15.932,2.411,2.071,.52,.026,.008)
        for s in (-1,1):
            g.group('Entrance • Rebated head and jambs')
            g.box(u+s*.989,15.853,3.822,.113,.308,2.821,.008)
            g.box(u+s*.972,15.878,3.818,.079,.129,2.79,.008)
            g.group('Entrance • Panelled leaves')
            mid=u+s*.468
            g.box(mid,y-.039,3.811,.929,.078,2.764,.004)
            mid-=s*.013
            for z,h in [(3.07,.751),(3.816,.275),(4.38,.63),(4.972,.27)]:
                panel(g,mid,y,z,.594,h)
            g.group('Entrance • Turned hinge barrels • smooth')
            for z in (2.452,3.352,4.257,5.161):
                for dz in (-.028,.028):
                    g.cyl(u+s*.93,y+.019,z+dz,.024,.052,12)
                g.cyl(u+s*.93,y+.019,z,.019,.117,12)
            g.group('Entrance • Bowed pulls • smooth')
            pull(g,u+s*.114,y,3.565,s)
