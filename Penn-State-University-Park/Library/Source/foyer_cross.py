"""Doorways from the main hall into the side rooms, plan sheets 3 and 4.
The right wall beside 101 has no gap on sheet 3. Use the corridor there.
"""
from math import pi
from foyer_wings import _door
from foyer_exits import shift
CENTRES={(-1,-1):-4.164,(1,-1):-4.164,(-1,1):4.342}

def ends(g,s,k,z0,z1):
    # Complete the other face of a wall which connects to a corridor room.
    c=CENTRES[s,k]
    def panel(a,b,low,high):
        if b>a:
            g.box(s*7.988,(a+b)/2,(low+high)/2,.064,b-a,high-low,'paper')
    panel(z0,c-.57,0,3.36)
    panel(c+.57,z1,0,3.36)
    panel(c-.57,c+.57,2.194,3.36)
    for l,r in [(z0,c-.57),(c+.57,z1)]:
        g.box(s*8.03,(l+r)*.5,.061,.02,r-l,.122,'rule')

def fit(g,hinges):
    for (s,side),zc in CENTRES.items():
        g.group(('West' if s<0 else 'East')+' | hall transfer '+str(side))
        b=g.box
        start,end=sorted((1.407*side,7.779*side))
        for l,r in [(start,zc-.57),(zc+.57,end)]:
            b(s*7.775,(l+r)/2,2.157,.232,r-l,4.326,'plaster')
            for x,y,d,h,mat in [(7.593,.09,.134,.18,'base'),(7.593,.206,.134,.046,'trim'),
                               (7.593,.906,.134,.076,'rim'),(7.612,.082,.154,.164,'332921')]:
                b(s*x,(l+r)/2,y,d,r-l,h,mat)
        b(s*7.775,zc,3.257,.232,1.14,2.126,'plaster')
        for k in (-1,1):
            b(7.814*s,zc+k*.565,1.086,.436,.046,2.18,'cream')
            b(7.564*s,zc+k*.613,1.107,.168,.104,2.214,'limestone')
            b(7.473*s,zc+k*.636,1.12,.024,.028,2.239,'trim')
        b(7.819*s,zc,2.201,.42,1.17,.067,'cream')
        b(7.558*s,zc,2.252,.171,1.391,.121,'cream')
        b(7.54*s,zc,2.334,.224,1.432,.047,'trim')
        b(7.904*s,zc,-.015,.317,1.142,.047,'limestone')
        b(7.919*s,zc,.009,.033,1.094,.004,'brass')
        _door(g,s*7.678,zc,0,-s*pi/2,1.14)
        name,(x,z,d,*_)=g.wing_hinges.popitem()
        hinges[name]=[x,z-shift(x),d,'cross',s*7.678,zc,0]
