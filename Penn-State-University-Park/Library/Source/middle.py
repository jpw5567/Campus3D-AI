"""Pattee connecting galleries. PSU548 and PSU550 provide the bay rhythm,
front wings and rear stack orientation. Furnishings, gate positions, colors
and the connection down to the lower study are interpretive. The rear model
stops at the central stack block. It does not reproduce today's service layout.
"""
from math import pi


def build(r):
    low=-4.68
    b,rod=r.box,r.rod
    ivory,trim,stone='e4dccb','faf2dd','c0b4a2'
    wood,base,iron,ink='9d714a','695546','48535a','16394e'

    def wall(x,z,y,w,d):
        b(x,z,y+2.22,w,d,4.44,ivory,True)
        b(x,z,y+.094,w+.024,d+.024,.188,base)
        b(x,z,y+3.97,w+.075,d+.075,.137,stone)
        b(x,z,y+4.09,w+.12,d+.12,.103,trim)

    def slab(x0,x1,z0,z1,y,c):
        x=(x0+x1)/2
        z=(z0+z1)/2
        r.floor(x,z,y,x1-x0,z1-z0,c)

    def light(x,z,y):
        for j in (-1,1):
            rod(x,z+j*.53,y+3.84,x,z+j*.53,y+4.43,.013,iron)
        b(x,z,y+3.839,.44,1.54,.1,base)
        b(x,z,y+3.777,.38,1.48,.066,'!fff1ca')

    def sash(x,z,s,y):
        # Recess illusion on the inside face of the masonry.
        b(x,z,y+2.245,.079,1.77,2.78,'!a6c3d1')
        x+=s*.06
        for k in (-1,0,1):
            b(x,z+k*.887,y+2.245,.09,.075,2.89,trim)
        for k in range(5):
            b(x,z,y+.846+k*.70,.09,1.81,.084 if k%2==0 else .036,trim)
        b(x+s*.055,z,y+.772,.308,2.02,.11,stone)

    def reading_table(x,z,y):
        b(x,z,y+.729,1.23,2.65,.075,wood)
        b(x,z,y+.644,1.10,2.53,.096,base)
        r.block(x,z,y+.383,1.23,2.65,.766)
        for s in (-1,1):
            for t in (-1,1):
                b(x+s*.488,z+t*1.16,y+.313,.09,.09,.626,base)
                cx=x+s*.825
                cz=z+t*.658
                r.block(cx,cz,y+.451,.457,.46,.902)
                b(cx,cz,y+.42,.457,.46,.092,'6e5343')
                b(cx+s*.214,cz,y+.748,.059,.46,.301,wood)
                for k in (-1,1):
                    b(cx+s*.195,cz+k*.182,y+.344,.047,.048,.688,base)
                    b(cx-s*.172,cz+k*.182,y+.201,.047,.048,.402,base)

    def stack(x,z,y,w):
        b(x,z,y+1.016,w,.13,2.03,base)
        r.block(x,z,y+1.04,w,.56,2.08)
        for k in range(7):
            b(x,z,y+.084+k*.327,w,.57,.035,wood)
        for j in range(6):
            b(x+w*(j/5-.5),z,y+1.04,.043,.59,2.08,base)
        # Muted runs of bound volumes. No claim about individual holdings.
        colors=('5c6359','816055','4a5664','607475','765448','9b8065')
        for k in range(6):
            for j in range(5):
                b(x+w*(j/5-.4),z,y+.229+k*.327,w/5-.062,.487,.247,
                  colors[(k+3*j+int(abs(z)))%6])

    def link(s,label):
        z=s*31.8
        for a in (-1,1):
            b(a*1.13,z,low+1.22,.26,.42,2.44,wood,True)
            b(a*1.13,z,low+.09,.3,.45,.18,iron)
        b(0,z,low+2.94,2.52,.42,1.,wood)
        for i in range(20):
            h=.018+.15*(abs(i-9.5)/9.5)**3
            b(-.95+i*.1,z,low+2.44-h/2,.1,.42,h,wood)
        r.sign(0,z-s*.217,low+2.94,2.32,.42,label,'ffffff',ink,pi if s>0 else 0)
        r.sign(0,z+s*.217,low+2.94,2.32,.42,'Pattee','ffffff',ink,0 if s>0 else pi)

    for s in (-1,1):
        a,c=sorted((9.1*s,34.05*s))
        slab(-5.5,5.5,a,c,low,'c7baab')
        b(0,(a+c)/2,low+4.469,11,c-a,.076,'f2e9d7')
        wall(0,s*33.967,low,11,.166)
        for t in (-1,1):
            wall(t*5.415,(a+c)/2,low,.17,c-a)
            b(t*1.62,(a+c)/2,low+.003,.073,c-a,.006,base)
            for u in (14.28,19.85,25.32,30.46):
                sash(t*5.296,s*u,-t,low)
            for u in (12.34,17.34,22.34,27.34):
                reading_table(t*3.35,s*u,low)
                light(t*3.35,s*u,low)
        link(s,'Paterno café' if s>0 else 'West Pattee')

    # The ground stair cutout must remain open all the way to the last tread.
    for u,v,w,d in ((12,20,-9.1,9.1),(20,30,-9.1,2.68),
                    (20,30,5.32,9.1),(30,31.6,-9.1,9.1)):
        slab(u,v,w,d,low,'c7baab')
    slab(12,31.6,-9.1,9.1,0,'b6ab99')
    for y in (low,0):
        b(21.8,0,y+4.474,19.6,18.2,.092,'ede8dc')
        wall(31.51,0,y,.18,18.2)
        for s in (-1,1):
            wall(21.8,s*9.012,y,19.6,.176)
            for z in (3.0,6.52):
                reading_table(15.79,s*z,y)
                light(15.79,s*z,y)
            for x in (13.57,16.32):
                b(x,s*8.89,y+2.23,1.75,.074,2.59,'!adc9d1')
                for k in (-1,0,1):
                    b(x+.872*k,s*8.82,y+2.23,.083,.074,2.7,trim)
                    b(x,s*8.82,y+2.23+1.3*k,1.82,.074,.082,trim)
            for z in (1.81,3.59,5.37,7.15):
                if y==low and s>0 and 2<z<6:
                    continue
                stack(25.32,z*s,y,6.84)
            for x in (21.12,29.67):
                for z in (2.04,6.51):
                    light(x,z*s,y)
        # Axial signs are navigation aids for these linked studies.
        r.sign(12.04,0,y+3.092,2.26,.383,'Reading room' if y==0 else 'Mall entrance',
               'ffffff',ink,pi/2)
    for z in (2.695,5.305):
        r.block(25,z,low+.5,10.015,.082,1.)
        for i in range(11):
            rod(20+i,z,low,20+i,z,low+1.018,.026,iron)
        for h in (.502,1.013):
            rod(20,z,low+h,30,z,low+h,.032,iron)
    r.block(30.015,4,low+.5,.09,2.66,1.)
    for h in (.502,1.013):
        rod(30,2.695,low+h,30,5.305,low+h,.032,iron)
    for z in (3.55,4.45):
        rod(30,z,low,30,z,low+1.018,.026,iron)
    r.sign(20.19,4,low+2.676,2.28,.383,'Ground floor','ffffff',ink,-pi/2)
    for z in (3.15,4.85):
        rod(20.19,z,low+2.84,20.19,z,low+4.43,.013,iron)
    r.spawn('rrStacks',18.55,.36,-.08,-.098,level=0)
    r.d['middleTest']=[[19,4,low],[19,0,low],[-4.5,0,low]]
    r.d['middleNotes']='Historic plans 548 and 550 guide the wing and stack bays. Furniture, stairs and signed links are schematic.'
