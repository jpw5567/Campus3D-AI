"""Curtin Road frontage. Local x points left while walking in from the street.

Public views: creamery.psu.edu/visit, Onward State 10 Oct 2024 and
sites.psu.edu/victoroliv/2020/04/26/curtin-road/. The lateral proportions
are adapted to the photo-scaled shop. The exact grade, canopy depth and
the rhythm of concealed supports are estimates. No source image is used
as a game texture. The shell supplies the complete vestibule and door leaves.
"""
from math import pi

SILVER='^c4c8c7'
DARK='^495966'
STEEL='^88979d'
IVORY='e7e0ce'
WHITE='f7f7eb'
SIGN='253844'
PANE='%7e9eb6'
PIERS=(-4.27,5.02,12.81)
AWNING=(-4.95,28.96,-1.43,2.28,3.35,3.59)
BRICK=('974f3c','a85a46','894736','9a513e','a76049','874130','9a5444')

def post(r,x,z,a,b,radius,c,n=12):
    r.rod(x,z,a,x,z,b,radius,c,n)

def pier(r,x,w):
    # Recessed limestone plinth, stretcher bond from ground to clerestory.
    r.box(x,1.113,3.04,w,2.25,6.72,'*995240')
    r.block(x,1.10,1.58,w,2.27,3.48)
    r.box(x,1.108,.291,w+.09,2.286,.918,':dcccb0')
    for i in range(3):
        r.box(x,-.045,.123+i*.244,w+.06,.021,.224,'dfd5c2')
        r.box(x+(.075 if i%2 else -.075),-.058,.123+i*.244,.009,.007,.218,'c4b9a9')
    r.box(x,1.096,.780,w+.116,2.338,.102,'ede4d2')
    for j in range(55):
        y=.876+.101*j
        if 3.335<y<3.641:continue
        step=w/3
        for i in range(4):
            a=max(-w/2,-w/2+(i-.5*(j%2))*step)
            b=min(w/2,-w/2+(i+1-.5*(j%2))*step)
            if b-a<.04:continue
            r.box(x+(a+b)/2,-.023,y,b-a-.009,.036,.09,BRICK[(13*i+j+j//6)%len(BRICK)])
    for s in (-1,1):
        r.box(x+s*(w/2+.004),1.108,2.073,.015,2.23,2.49,'*97503c')
        for j in range(12):
            r.box(x+s*(w/2+.014),1.108,.926+j*.202,.009,2.23,.01,'b88b79')

def high_bay(r,a,b,n,clear=False):
    w=b-a
    x=(a+b)*.5
    # Light reaches the tall seating bay. The other bays are backed by the
    # upper floor rather than looking into a fictitious second shop.
    if not clear:
        r.box(x,.238,4.932,w,.097,2.775,'365069')
        for j,c in enumerate(('435c69','536e7b','688493','7893a3')):
            r.box(x,.181,3.931+.648*j,w,.018,.646,c)
    r.box(x,.115,4.90,w,.025,2.63,PANE)
    for k in range(n+1):
        r.box(a+w*k/n,.068,4.91,.069,.113,2.71,STEEL)
    for j in range(5):
        y=3.58+j*.655
        r.box(x,.069,y,w,.182,.074,DARK)
        r.box(x,-.029,y+.019,w,.031,.03,'^afbdc3')
    r.box(x,.005,6.303,w,.203,.195,'85402f')
    r.box(x,-.108,6.369,w,.034,.053,'ad7157')
    r.box(x,1.22,6.308,w,2.12,.167,'d1caba')

def checks(r,a,b,z,y,step=.084):
    # Two staggered rows of square white vinyl on the high transoms.
    for i in range(int((b-a)/step)):
        r.box(a+step*(i+.5),z,y+(.037 if i%2 else -.037),step*.89,.011,.072,WHITE)

def identity(r):
    # Exterior face of the existing glass vestibule. The transom remains
    # legible looking from the pavement without blocking the doorway.
    r.box(0,-.084,3.133,5.62,.076,.431,SILVER)
    r.box(0,-.089,2.654,5.55,.033,.493,SIGN)
    r.box(0,-.106,2.408,5.61,.071,.054,STEEL)
    r.box(0,-.103,2.911,5.61,.07,.062,SILVER)
    for x in (-2.78,-1.81,0,1.81,2.78):
        r.box(x,-.112,2.661,.049,.059,.487,SILVER)
    for x in (-2.77,2.77):
        r.box(x,-.078,1.675,.104,.08,3.35,SILVER)
    r.sign(.883,-.129,2.654,1.268,.386,'BERKEY',WHITE,SIGN,pi)
    r.sign(-.945,-.129,2.654,1.456,.386,'CREAMERY',WHITE,SIGN,pi)
    for a,b in ((-2.73,-1.85),(-1.78,-1.675),(-.209,-.052),(.059,.246),(1.532,1.762),(1.85,2.73)):
        checks(r,a,b,-.127,2.655)
    for a,b in ((-3.907,-2.84),(2.87,4.635),(5.408,6.397),(8.383,9.74),(9.866,12.468),(13.17,15.13)):
        checks(r,a,b,2.248,2.755,.098)
    r.sign(7.388,2.222,2.755,1.90,.251,'BERKEY CREAMERY',WHITE,'344851',pi)
    for s in (-1,1):
        x=s*2.419
        post(r,x,-.60,-.085,1.038,.101,'^a3a8a8',18)
        post(r,x,-.60,.786,.872,.106,'eee5c8',18)
        post(r,x,-.60,1.036,1.056,.103,SILVER,18)
        r.block(x,-.60,.495,.213,.213,1.12)
        r.box(2.305*s,-.106,.083,.87,.089,.168,IVORY)
        r.box(2.305*s,-.079,1.42,.278,.016,.356,'233847')
        for j in range(6):
            r.box(2.305*s,-.092,1.532-.046*j,.14 if j==0 else .209,.008,.009 if j else .018,WHITE)

def canopy(r):
    a,b,c,e,y,h=AWNING
    w=b-a
    mid=(a+b)/2
    r.box(mid,(c+e)/2,3.502,w,e-c,.119,'^89949b')
    r.box(mid,c+.065,3.467,w,.123,.218,'^9da8ae')
    r.box(mid,c-.008,3.566,w+.04,.121,.046,'^417684')
    r.box(mid,c-.007,3.369,w,.026,.033,'^dae1e4')
    for x in [a+.044,-3.34,0,3.34,5.02,8.89,12.81,16.15,20.03,23.58,27.11,b-.048]:
        r.box(x,(c+e)/2,3.398,.093,e-c,.093,'^a3abb0')
    for x in (-3.35,0,3.35,7.05,10.64,14.35,18.13,21.63,25.67):
        r.box(x,-1.224,3.646,.075,.12,.188,DARK)
        r.rod(x,-1.214,3.669,x,-.112,6.379,.014,STEEL,8)
        r.rod(x,-1.22,3.665,x,-1.103,3.958,.031,SILVER,8)
        r.box(x,-.091,6.33,.092,.135,.108,DARK)
    for Y in [3.647,3.717]:
        r.rod(-3.35,-1.22,Y,28.24,-1.22,Y,.014,STEEL,8)
    for x in [4.10,8.6,13.45,17.5,21.6,25.89]:
        post(r,x,.75,3.001,3.455,.018,STEEL)
        post(r,x,.75,2.838,3.058,.075,'^798287',16)
        post(r,x,.75,2.826,2.839,.069,'!fff5d3',16)

def decorate(r):
    canopy(r)
    for x,w in zip(PIERS,(.70,.70,.64)):
        pier(r,x,w)
    high_bay(r,-3.92,4.67,6)
    high_bay(r,5.37,12.49,5)
    high_bay(r,13.13,19.67,5)
    r.box(-4.80,1.114,3.05,.36,2.297,6.70,'*945240')
    r.box(-4.778,1.114,.348,.496,2.352,1.075,':dcccb0')
    r.box(-4.778,1.114,.917,.521,2.382,.087,'e4d8bb')
    r.block(-4.80,1.114,1.61,.36,2.297,3.60)
    checks(r,15.13,19.67,2.248,2.755,.098)
    identity(r)
