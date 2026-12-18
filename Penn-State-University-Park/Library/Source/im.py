"""Intramural Building, public entrance on Curtin Road. Units are metres in Berkey local coordinates.
OPP 1060, path 2212, walls 509 and 545, garden beds 1144 and 1145.
The entrance recess, direction changes, route and planted walls follow the map.
Step count and rise, vertical dimensions and plantings are photo estimates.
Images used for visual checks, not applied to geometry:
https://images.onwardstate.com/uploads/2017/10/IM-Building.jpg
https://onwardstate.com/2020/09/24/penn-state-to-reopen-im-building-september-25/
https://www.edgela.com/work/penn-state-intramural-building/
https://moodynolan.com/projects/penn-state-intramural-building/
"""
from math import pi,cos,sin,atan2,hypot
from random import Random
from creamery_shell import Frame, cylinder, link

FOOT=-6.28
RISE=.121
TOP=FOOT+5*RISE
BRICK='*924b3e'
BRICK2='*9c5140'
CAP=';dfd9ca'
AL='^b9b9ad'
SILVER='^babcba'
TRIM='^747571'
DARK='^4c5151'
GLASS='=547786'
GRAY='=57717b'
GREEN='=759797'
METAL='^e5dfcd'
GLOW='!fff4d3'
SOIL='695340'

def _walls(r):
    rng=Random(1060)
    def face(v,c):r.d['faces'].append([v,c])
    # Outline the actual irregular beds, with both the long and short ends.
    # A single rim at the top serves as a seat on the street-facing sides.
    def walls(coords,h):
        for a,b in zip(coords[:-1],coords[1:]):
            link(r,a,b,(h-7.112)/2,h+6.988,.471,BRICK)
            link(r,a,b,h-.059,.118,.521,CAP)
            link(r,a,b,h-.141,.043,.494,'7a493a')
            x,z=a;X,Z=b
            r.d['guards'].append([x,z,X,Z,-7.04,h])
            for i in (1,2):
                y=h-.12-i*.232
                link(r,a,b,y,.009,.475,'ac8773')
    walls([(-494.39,-.84),(-502.249,-.153),(-502.249,-4.512),
           (-513.942,-4.512),(-513.942,.857),(-502.249,-.153)],-5.536)
    walls([(-519.305,-.368),(-519.305,-4.518),(-536.78,-4.518),
           (-536.78,-2.048),(-519.305,-.368)],-5.53)
    for a,b,l,h in [(-513.702,-502.487,.614,-.384),(-536.53,-519.549,-2.261,-.636)]:
        y=-5.723
        face([[a,-4.261,y],[a,l,y],[b,h,y],[b,-4.261,y]],SOIL)
        r.block((a+b)/2,-3.28,-6.521,b-a,1.94,1.591)
        # Low planted masses in the triangular beds. Pink and white flowers.
        n=round((b-a)*1.78)
        for i in range(n):
            u=(i+.53)/n
            x=a+.35+(b-a-.7)*u
            z=rng.uniform(-3.855,l+(h-l)*u-.385)
            dx=.16+rng.random()*.234
            colour=rng.choice(('$496737','$536433','$324928','$76954c'))
            cylinder(r,x,z,y+.051,dx,.236,colour,7)
            cylinder(r,x,z,y+.197,dx*.703,.117,colour,6)
            for j in range(4):
                t=j*1.57+u
                bx=x+dx*cos(t)
                bz=z+dx*sin(t)
                face([ [x,z,y], [bx,bz,y+.161],
                       [bx+dx*.346*cos(t),bz+dx*.346*sin(t),y+.272],
                       [x-.133*sin(t),z+.133*cos(t),y+.105]],'$577d35')
            if i%3==1:cylinder(r,x,z,y+.294,.067,.11,'e2a3a1' if i%2 else 'ebdfc9',6)
    # A few courses at the returned corners make the material legible up close.
    for x,z in [(-514.178,-4.513),(-519.074,-4.517)]:
        for j in range(3):
            for k in range(2):
                r.box(x,z+k*.218-.103,-5.723-j*.078,.014,.208,.067,
                      '9a5445' if (j+k)%2 else '98503d')

def _plaza(r):
    # The wider middle platform separates the groups of steps. The near
    # railings follow each change of slope in the frontal Onward State photo.
    start=-4.743
    positions=(start,-4.383,-4.023,-2.386,-2.023,-1.66)
    bands=(-514.202,-519.043)
    center=sum(bands)/2
    for i in range(5):
        a,b=positions[i:i+2]
        h=FOOT+(i+1)*RISE
        r.box(center,(a+b)/2,h-.471,4.842,b-a,.942,';d1cab9',True)
        r.box(center,a+.026,h-.015,4.828,.076,.034,';e7e2d7')
        r.box(center,a-.003,h-.05,4.82,.009,.012,'ac9e8e')
    # Paving picked up at the top landing, then turned along the wall.
    def landing(x,X,z,Z):
        r.box((x+X)/2,(z+Z)/2,TOP-.46,X-x,Z-z,.92,';b7aa96',True)
    landing(-519.06,-514.193,-1.66,8.493)
    landing(-523.412,-519.058,.092,10.587)
    for x,X,z,Z in [(-519.027,-514.221,-1.633,8.42),(-523.38,-519.08,.128,10.51)]:
        n=int((X-x)/.143)
        for j in range(n):
            width=(X-x)/n
            a=x+(j+.5)*width
            r.box(a,(z+Z)*.5,TOP+.001,width-.009,Z-z,.006,
                  (';b7aa9b',';cec5b4',';b8b3a2',';9f9386',';c4bcad')[j*17%5])
            for k in range(5):
                v=z+(k+.19+.34*(j%2))*(Z-z)/5
                r.box(a,v,TOP+.005,width-.007,.012,.004,'8c867d')
    for u in (-514.311,-518.918):
        path=[(-4.972,FOOT+.067),(-4.972,FOOT+.899),
              (-4.725,FOOT+.899),(-3.969,FOOT+3*RISE+.899),
              (-2.513,FOOT+3*RISE+.899),(-1.956,TOP+.899),
              (-1.337,TOP+.899),(-1.337,TOP+.053)]
        for p,q in zip(path,path[1:]):r.rod(u,*p,u,*q,.026,METAL,8)
        for b,h,H in [(-4.954,FOOT,path[1][1]),(-3.955,FOOT+3*RISE,path[3][1]),
                      (-2.547,FOOT+3*RISE,path[4][1]),(-1.365,TOP,path[6][1])]:
            cylinder(r,u,b,(h+H)/2,.022,H-h,METAL,9)
            cylinder(r,u,b,h+.022,.062,.044,TRIM,8)
        r.d['guards'].append([u,-4.984,u,-1.312,FOOT,TOP+.92])
    # Side walk slopes gradually to the entrance. Align its far edge with
    # the surveyed lines of bed 2091 and the sidewalk along the east wing.
    for i in range(21):
        def edge(j):
            t=j/21
            return -537.7+t*14.293,.604+1.346*t,-6.03+t*(TOP+6.03)
        a,c,h=edge(i)
        b,d,H=edge(i+1)
        r.d['faces'].append([[[a,c,h],[b,d,H],[b,d+2.057,H],[a,c+2.057,h]],';d0c5b2'])
        r.support((a+b)/2,(c+d)/2+1.027,(h+H)/2,b-a,2.063)

def _elevation(r,a,b):
    x,z=a
    X,Z=b
    w=hypot(X-x,Z-z)
    f=Frame(r,x,z,atan2(z-Z,X-x))
    y=TOP
    c=w*.5
    n=round(w/1.424)
    pitch=w/n
    f.box(c,-.089,1.04,w,.17,14.598,BRICK)
    f.box(c,-.168,y+.359,w,.159,1.436,BRICK2)
    f.box(c,-.193,y+1.105,w,.204,.093,CAP)
    f.box(c,-.208,y+2.422,w,.072,2.575,GLASS)
    f.box(c,-.279,y+3.682,w,.565,.423,SILVER)
    f.box(c,-.347,y+6.152,w,.158,4.628,GRAY)
    f.box(c,-.442,y+4.931,w,.041,1.378,GREEN)
    f.box(c,-.263,y+11.144,w,.402,5.354,'^d1cfcb')
    for k in range(n+1):
        u=k*pitch
        f.box(u,-.253,y+2.42,.046,.046,2.611,AL)
        f.box(u,-.481,y+6.125,.052,.118,4.737,TRIM)
        f.box(u,-.468,y+11.144,.021,.026,5.349,'908e87')
        if k%3==1:
            f.box(u,-.627,y+7.509,.112,.516,6.093,AL)
            f.box(u,-.871,y+7.525,.103,.053,6.099,DARK)
            f.box(u,-.93,y+8.055,.063,1.031,.085,AL)
    for h in (3.935,5.646,8.345,8.538,13.778):
        f.box(c,-.463,y+h,w,.134,.073,AL)
    for j in range(5):
        f.box(c,-.68-j*.163,y+8.102,w,.094,.046,METAL)
    f.box(c,-1.397,y+8.075,w,.093,.151,SILVER)

def _entry(r):
    h=TOP
    # Glazed recess with two pairs of outward opening leaves, shown closed.
    r.box(-516.476,8.451,h+1.923,4.956,.132,3.863,DARK,True)
    r.box(-516.476,8.363,h+2.973,4.914,.061,1.26,GLASS)
    for u in (-514.194,-523.39):
        length=3.38 if u>-520 else 6.689
        z=8.494-length*.5 if u>-520 else 10.675-length*.5
        r.box(u,z,h+1.827,.124,length,3.751,GLASS,True)
        for j in range(5):
            r.box(u,z+(j-2)*length/4,h+1.846,.152,.051,3.739,AL)
    r.box(-521.249,10.508,h+1.794,4.298,.111,3.741,GLASS,True)
    r.box(-521.249,10.444,h+.59,4.298,.122,1.182,BRICK)
    r.box(-519.052,9.565,h+1.799,.116,2.27,3.773,BRICK,True)
    for j in range(5):
        x=-518.598+j*1.057
        r.box(x,8.302,h+1.806,.065,.126,3.612,AL)
        if j==4:continue
        v=x+.528
        r.box(v,8.304,h+1.147,.985,.101,2.296,AL)
        r.box(v,8.242,h+1.203,.843,.041,1.985,'=394f5d')
        r.box(v,8.204,h+1.041,.825,.052,.052,SILVER)
        r.box(v,8.223,h+.109,.925,.073,.154,'^a7aaa7')
        q=v+.359*(-1 if j%2 else 1)
        cylinder(r,q,8.145,h+1.122,.021,.927,METAL,8)
        for H in (.732,1.524):r.rod(q,8.212,h+H,q,8.145,h+H,.018,METAL,7)
    for a in (2.313,2.84,3.564):
        r.box(-516.475,8.278,h+a,4.946,.145,.073,AL)
    r.box(-516.45,7.891,h+.014,4.104,.731,.023,'~454644')
    # Upper floors bridge the recessed forecourt on the long glass elevation.
    r.box(-518.798,7.476,h+3.72,9.5,6.216,.284,'^79797a')
    for x in (-522.26,-520.472,-517.148,-515.577):
        r.box(x,6.485,h+3.557,.101,1.131,.056,GLOW)
    r.box(-518.787,7.271,h+9.269,9.496,5.411,10.867,BRICK)
    r.box(-518.792,4.367,h+6.214,9.59,.411,4.855,GLASS)
    r.box(-518.792,4.318,h+11.196,9.58,.325,5.276,'^c4c3be')
    for i in range(8):
        x=-523.366+1.302*i
        r.box(x,4.092,h+6.217,.072,.156,4.739,TRIM)
        r.box(x,4.143,h+11.206,.025,.073,5.232,TRIM)
    # The white canopy has open frames below translucent inset strips.
    r.box(-518.646,2.346,h+3.824,16.874,4.796,.109,'%b4c6cc')
    for x in (-526.94,-510.329):
        for s in (-1,1):
            r.rod(x,.288,h-.297,x+s*.717,.288,h+3.69,.073,METAL,10)
        cylinder(r,x,.288,h-.179,.123,.359,TRIM,10)
    for z in (-.033,.277,2.014,3.772,4.674):
        r.box(-518.635,z,h+3.761,16.871,.104,.165,METAL)
    for j in range(12):
        x=-527.039+1.525*j
        r.box(x,2.329,h+3.684,.109,4.829,.199,METAL)
        r.box(x,2.329,h+3.571,.159,4.829,.032,AL)
        r.box(x,3.917,h+3.51,.124,.257,.092,TRIM)
        r.box(x,3.892,h+3.452,.082,.163,.024,GLOW)
    r.box(-508.634,3.832,h+3.98,10.834,.257,1.604,BRICK)
    r.box(-508.634,3.786,h+4.826,10.876,.462,.098,CAP)
    r.sign(-511.012,3.677,h+4.074,4.982,.459,'INTRAMURAL BUILDING','e5e3d8','8c4b3e',pi)

def entry(r):
    _walls(r)
    _plaza(r)
    _elevation(r,(-514.19,5.12),(-436.86,-1.66))
    _elevation(r,(-569.15,-.36),(-523.45,4.04))
    _entry(r)
