"""Deterministic summer border. Local metres, independent of collision.
Flower mix, spacing and bin dimensions are approximate. Extents of
the two central beds come from the surveyed planting polygons.
"""
from math import sin,cos,pi,sqrt
import random
def grow(g,beds,ground,deck):
    from shapely.geometry import Point
    r=random.Random(749);f=r.uniform
    def head(x,y,z,w,h,colour):
        g.group(colour)
        a=f(0,pi)
        ring=[(x+w*cos(a+i*pi/2),y+w*sin(a+i*pi/2),z) for i in range(4)]
        for i in range(4):
            g.poly([ring[i-1],ring[i],(x,y,z+h)])
            g.poly([ring[i],ring[i-1],(x,y,z-h*.76)])
    def tuft(x,y,z,d,kind):
        r0=f(0,6.28)
        for j in range(9):
            a=r0+2.4*j;dx=d*cos(a);dy=d*sin(a)
            g.group('Sage' if j%3 else 'Shade')
            top=f(.5,1.1) if kind else f(.44,.96)
            g.poly([(x+dy*.39,y-dx*.39,z),(x-dy*.39,y+dx*.39,z),
                    (x+dx,y+dy,z+d*top),(x+dx*.56,y+dy*.56,z+d*(top+.21))])
        if kind==1:
            for j in range(4):
                a=r0+j*2.4
                u=x+d*.55*cos(a);v=y+d*.55*sin(a)
                h=d*f(1.16,1.72)
                g.group('Sage')
                g.poly([(x-.012,y-.009,z+.09),(x+.018,y+.011,z+.09),(u,v,z+h)])
                head(u,v,z+h,.025,f(.074,.141),r.choice(['Heather','Violet']))
        if kind==2:
            for j in range(3):
                a=r0+2.4*j
                head(x+d*.56*cos(a),y+d*.56*sin(a),z+d*f(.89,1.17),.042,.027,'Cream')
    q=beds.buffer(-.17)
    for i in range(64):
        for j in range(22):
            x=(i-32)*.39+f(-.14,.14);y=40.15+j*.39+f(-.14,.14)
            if q.contains(Point(x,y)):
                tuft(x,y,deck(x,y)+.077,f(.27,.42),2 if r.random()<.23 else 0)
    for s in [-1,1]:
        for i in range(22):
            for j in range(4):
                x=s*(5.96+i*.36)+f(-.11,.11);y=28.7+j*.4+f(-.13,.13)
                h=ground(x,y)+.006
                if y>29.8:h=min(deck(x,y)-.06,h)
                tuft(x,y,h,f(.32,.47),1 if j>0 else 0)
        for i in range(17):
            x=s*f(8,13.7);y=f(26,27.5)
            h=ground(x,y)
            head(x,y,h+.45,.81,.81,'Shade')
            for j in range(6):
                a=j*2.4
                u=x+.46*cos(a);v=y+.46*sin(a)
                head(u,v,h+.75,.5,f(.31,.59),r.choice(['Sage','Shade']))
                if j%2==1:tuft(u,v,h+1,.22,2)
    # Dark receptacle on the right of the stairs, beside the planting.
    x,y=5.29,29.52
    z=ground(x,y)+.008
    g.group('Bin')
    g.cyl(x,y,z+.442,.30,.86,20)
    for j in range(24):
        a=j*pi/12
        g.rod((x+.321*cos(a),y+.321*sin(a),z+.089),
              (x+.321*cos(a),y+.321*sin(a),z+.878),.018,5)
    for h in [.07,.81,.88]:g.ring(x,y,z+h,.358,.276,.05,24)
    g.ring(x,y,z+.92,.345,.169,.035,24)
    g.cyl(x,y,z+.95,.195,.018,20)
