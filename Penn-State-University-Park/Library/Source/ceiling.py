"""Berkey interior ceilings. The tile direction, two heights, dark edge and
fixture types follow the café, pennant and pickup photographs. The lattice
spacing, register count and exact light locations are estimates in metres.
"""
from math import pi, sqrt, sin, cos, hypot
from creamery_shell import H, Frame, cylinder, link, LIGHT, SATIN, WALL

def build(r):
    # Clip a single continuous diagonal grid against each footprint. Use real
    # trim so the web scene and the editable Blender parts agree at the edges.
    step=.6096*sqrt(2)
    x0,z0=12.28,3.42
    grid='bdc0bc'
    def cross(poly,h):
        for sign in (1,-1):
            for i in range(-40,40):
                u=x0+sign*z0+(i+.5)*step
                hits=[]
                for (a,b),(c,d) in zip(poly,poly[1:]+poly[:1]):
                    lo=a+sign*b
                    hi=c+sign*d
                    if min(lo,hi)<=u<max(lo,hi):
                        t=(u-lo)/(hi-lo)
                        hits.append((a+(c-a)*t,b+(d-b)*t))
                hits.sort()
                for p,q in zip(hits[::2],hits[1::2]):
                    if hypot(q[0]-p[0],q[1]-p[1])>.017:
                        link(r,p,q,h-.002,.004,.0105,grid)
    high=[(9.8,2.28),(25.29,2.28),(25.29,10.5),(9.8,10.5)]
    low=[(-2.8,0),(2.8,0),(2.8,2.28),(9.8,2.28),(9.8,15.6),(4.65,15.6),
         (4.65,15.3),(.1,15.3),(-2.9,12.3),(-2.9,5.95),(-4.62,5.95),(-4.62,2.28),(-2.8,2.28)]
    cross(high,6.16)
    cross(low,H)
    for p,q in [((10.04,2.611),(24.955,2.611)),((24.955,2.611),(24.955,10.14)),
                ((24.955,10.14),(10.055,10.14))]:
        link(r,p,q,6.151,.017,.038,'373c40')
    # Both luminaire and register centres sit in uncut tiles.
    for ix in range(-18,15,2):
        for iz in range(-2,14,2):
            x=x0+ix*step
            z=z0+iz*step
            if x< -4.16 or z<.42 or z>14.83 or x>24.81:continue
            if z<2.71 and abs(x)>2.24 or z>5.52 and x< -2.44 or z>10.06 and x>9.8 or z>x+14.43:continue
            if x>9.8:
                if x<10.3+1.77*(1-((z-6.39)/4.11)**2):continue
                if hypot(x-20.51,z-5.037)<.59:continue
                h=6.16
            else:
                if (-1.76<x<6.75 and 4.22<z<7.49) or hypot(x-7.6,z-12.6)<3.27:continue
                if abs(hypot(x-5.87,z-6.51)-3.18)<.71 and x>5.7:continue
                h=H
            if (ix//2+3*(iz//2))%9==3:
                f=Frame(r,x,z,pi/4)
                f.box(0,0,h-.008,.595,.595,.016,'d9d9d4')
                f.box(0,0,h-.018,.521,.521,.012,'797e7f')
                for j in range(13):f.box(0,.0385*(j-6),h-.026,.505,.021,.009,'bbc0bd')
            else:
                cylinder(r,x,z,h-.008,.101,.016,SATIN,18)
                cylinder(r,x,z,h-.017,.086,.006,'636663',18)
                cylinder(r,x,z,h-.022,.077,.008,LIGHT,18)
    # Continuous curved return below the tile field. The last geometry used
    # overlapping rectangular segments, leaving saw teeth at the outer edge.
    def point(t,d,y):return [5.87+d*sin(t),6.51+d*cos(t),y]
    def face(points,c):r.d['faces'].append([points,c])
    ends=(.072*pi,.72*pi)
    def ring(inner,outer,bottom,top,col):
        sec=[(inner,top),(outer,top),(outer,bottom),(inner,bottom)]
        def vertices(t):return [point(t,d,y) for d,y in sec]
        n=46
        for i in range(n):
            a,b=[vertices(ends[0]+j*(ends[1]-ends[0])/n) for j in (i,i+1)]
            for j in (1,2,3,0):face([a[j-1],b[j-1],b[j],a[j]],col)
            if i==0:face(a,col)
            if i==n-1:face(b[::-1],col)
    ring(2.88,3.48,3.15,3.349,WALL)
    ring(3.267,3.341,3.137,3.151,'bdc0bd')
    ring(3.278,3.330,3.131,3.138,LIGHT)
