"""Food Science's Curtin Road approach. Metres from Berkey's sill, +z inside.

OPP 819, paths 797/889/1863, beds 835/1389/1390, walls 567/568/660.
The Food Science front photograph shows five rises and a cylindrical column.
The 2010 Curtin Road photo places the benches. The 2024 tour informs the
marker, raised beds, stair and lettering. Heights, small fittings, planting
and marker text layout are estimates. The academic doors stay closed.
"""
from math import pi, sin, cos
from random import Random
from creamery_shell import Frame, cylinder, link

STONE=':dcc8a7'
CAP=':ede0c2'
PALE=';ddd0b8'
STEP=';cec1a9'
BRICK='*8d4c3e'
AL='^b7bcbb'
RIM='^707778'
METAL='^777067'
STEEL='^a7acaa'
PANE='=435960'
COOL='=7597a6'
IRON='^302f2f'
NAVY='162e55'
IVORY='f6f2de'
SOIL='5f4937'
FOOT=-.66
TOP=.03

def box(r,x0,x1,z0,z1,y0,y1,c,solid=False):
    r.box((x0+x1)/2,(z0+z1)/2,(y0+y1)/2,x1-x0,z1-z0,y1-y0,c,solid)

def masonry(r,a,b,c,d,h):
    box(r,a,b,c,d,-1.12,h-.091,STONE)
    box(r,a-.038,b+.038,c-.038,d+.038,h-.091,h,CAP,True)
    r.block((a+b)/2,(c+d)/2,(h-1.11)/2,b-a,d-c,h+1.11)
    box(r,a-.012,b+.012,c-.012,d+.012,h-.117,h-.091,'b4a68b')

def shrub(r,x,z,y,H,R,rng):
    # Four irregular lobes, coarse enough to repeat along the beds.
    for k in range(4):
        a=k*1.57+.62
        q=x+.359*R*cos(a)
        t=z+.359*R*sin(a)
        radius=R*rng.uniform(.49,.75)
        high=y+H*rng.uniform(.655,1.03)
        col=rng.choice(('$344a2a','$455530','$41562c','$54633f'))
        r.rod(q,t,y,q,t,(y+high)*.5,radius,col,7)
        for j in range(7):
            i=j*2*pi/7
            u=(j+1)*2*pi/7
            r.d['faces'].append([[[q+radius*cos(i),t+radius*sin(i),(y+high)*.5],
                                   [q+radius*cos(u),t+radius*sin(u),(y+high)*.5],
                                   [q+.33*radius*cos(u),t+.33*radius*sin(u),high],
                                   [q+.33*radius*cos(i),t+.33*radius*sin(i),high]],col])
        cylinder(r,q,t,high,radius*.34,.012,col,7)

def landscape(r):
    # Street-facing edges of wall 568. The rectangular notch behind the
    # conifer leaves an open return to the top landing.
    for args in [(-44.038,-40.475,-6.825,-6.258,.772),
                 (-44.035,-43.461,-6.254,-3.707,.772),
                 (-44.035,-41.824,-3.706,-3.186,.772),
                 (-41.824,-41.237,-3.692,.737,.772),
                 (-41.216,-40.555,.21,.762,.772),
                 (-41.053,-40.467,-6.255,.214,.772)]:
        masonry(r,*args)
    box(r,-43.46,-41.049,-6.254,-3.702,-.97,.632,SOIL,True)
    box(r,-41.81,-41.03,-3.701,.223,-.94,.608,SOIL,True)
    # The stone enclosure on the tower side doubles as the stair parapet.
    for args in [(-54.53,-49.704,-6.847,-6.379,.768),
                 (-54.53,-54.115,-6.378,-4.574,.768),
                 (-50.126,-49.704,-6.374,-4.584,.768)]:
        masonry(r,*args)
    box(r,-54.107,-50.119,-6.378,-4.574,-1.02,.661,SOIL,True)
    # Sloping low cap on wall 567. The 1.49 m path between the walls is open.
    for i in range(19):
        c=-6.86+.4*i
        y=.197+.032*i
        x=-38.944-.006*i
        box(r,x,x+.538,c,c+.4,-1.11,y-.07,STONE,True)
        box(r,x-.029,x+.566,c,c+.4,y-.073,y,CAP,True)
    # Low planting along the open arcade. Keep the recess at path 1863.
    face_bed=[(-38.425,-7.104),(-37.568,-7.724),(-34.053,-7.72),
               (-34.028,-6.912),(-31.65,-6.906),(-31.65,-7.71),(-16.39,-7.691),
               (-15.493,-7.174),(-15.283,-5.69),(-10.061,-5.688)]
    for (x,z),(q,t) in zip(face_bed,face_bed[1:]):
        if q-x < .032:continue
        y=lambda u,v:-.68+.014*(u+39)+.044*(v+7.75)
        r.d['faces'].append([[[x,z,y(x,z)],[q,t,y(q,t)],[q,.756,y(q,.756)],[x,.756,y(x,.756)]],'$555d36'])
    # The short planter at the crosswalk continues the existing shop wall.
    masonry(r,-15.26,-10.125,-6.452,-5.694,.245)
    masonry(r,-10.137,-9.91,-3.075,.911,.245)
    rng=Random(568)
    for k in range(5):
        shrub(r,-53.65+.763*k,-5.391,.661,.344,.41,rng)
    # The evergreen is visible above the west wall in the university photo.
    x=-42.445
    z=-4.926
    cylinder(r,x,z,1.414,.059,1.579,'@6a5844',8)
    for j in range(6):
        rad=.86-.124*j
        h=.831+j*.241
        for k in range(9):
            a=k*2*pi/9+j
            t=a+2*pi/9
            p=[x+rad*cos(a),z+rad*sin(a),h]
            q=[x+rad*cos(t),z+rad*sin(t),h+.066]
            o=[x+.059*cos(t),z+.059*sin(t),h+.589]
            r.d['faces'].append([[p,q,o,[x+.059*cos(a),z+.059*sin(a),h+.589]],rng.choice(('$273420','$37452a','$354027'))])
    for i in range(20):
        a=-37.78+i*1.126
        b=-6.283+rng.uniform(-.2,.29)
        shrub(r,a,b,-.646+.013*(a+39),rng.uniform(.225,.411),rng.uniform(.399,.579),rng)

def stair(r):
    # Path 889 has four intermediate treads in a surveyed run of 1.23 m.
    # Each solid top is walkable. Extend below the DEM to hide the cut edge.
    rise=(TOP-FOOT)/5
    run=1.23/4
    for i in range(5):
        z=-6.35+run*i
        h=FOOT+(i+1)*rise
        end=z+run if i<4 else -2.938
        box(r,-49.696,-44.057,z,end,-.96,h,STEP if i<4 else PALE,True)
        box(r,-49.69,-44.06,z-.013,z+.027,h-.034,h+.001,'e4d8bf')
        box(r,-49.69,-44.06,z-.003,z+.002,h-.059,h-.046,'b8aa94')
    # Return path at the rear of 568 around to the side of the landing.
    for a,b,c,d in [(-44.059,-42.442,-5.123,-3.198),(-44.02,-42.443,-3.195,.748),
                     (-44.025,-38.873,.751,2.15),(-42.443,-41.825,-3.157,.759)]:
        box(r,a,b,c,d,-.906,TOP,PALE,True)
    # Slope at the side of the raised planting bed. Use identical endpoints
    # for the visible plane and the closely spaced floor supports.
    lo=-6.83
    hi=.751
    for i in range(40):
        def edge(t):
            return (-40.48-.073*t,-38.967-.095*t,lo+(hi-lo)*t,-.681+(TOP+.681)*t)
        a,b,z,h=edge(i/40)
        p,q,v,y=edge((i+1)/40)
        r.d['faces'].append([[[a,z,h],[b,z,h],[q,v,y],[p,v,y]],PALE])
        r.support((a+b)*.5,(z+v)*.5,(h+y)*.5,b-a,v-z)
    # The rails end in vertical half-circles rather than a squared-off elbow.
    for x in (-49.546,-44.213):
        def tube(a,b,rad=.022):
            r.rod(x,*a,x,*b,rad,'^c4c3ba',9)
        for z,h in [(-6.47,FOOT),(-5.77,FOOT+2*rise),(-4.866,TOP)]:
            top=.244+max(0,min(1,(z+6.324)/1.263))*.68
            tube((z,h-.008),(z,top),.023)
            tube((z,h),(z,h+.032),.063)
        tube((-6.53,.244),(-6.32,.244))
        tube((-6.32,.244),(-5.06,.924))
        tube((-5.06,.924),(-4.777,.924))
        for z,y,d,foot in [(-6.53,.244,-1,-6.47),(-4.777,.924,1,-4.866)]:
            prev=(z,y)
            for j in range(1,11):
                a=j*pi/10
                nxt=(z+d*.151*sin(a),y-.151*(1-cos(a)))
                tube(prev,nxt)
                prev=nxt
            tube(prev,(foot,y-.302))
        r.d['guards'].extend([[x,-6.692,x,-5.72,FOOT,.603],[x,-5.72,x,-4.608,FOOT,.96]])

def entry(r):
    # Academic lobby. West reveal continues into the last arcaded bay.
    box(r,-44.058,-43.973,-2.938,2.193,TOP,16.151,BRICK)
    box(r,-44.048,-37.645,2.086,2.222,-.91,16.202,BRICK,True)
    box(r,-44.024,-37.614,1.868,2.19,TOP,.844,STONE)
    box(r,-44.05,-37.622,1.818,2.049,.847,.957,CAP)
    box(r,-44.034,-37.621,1.841,2.043,.959,3.034,PANE)
    for i in range(5):
        x=-43.98+i*1.576
        box(r,x-.033,x+.033,1.77,1.871,.952,3.04,AL)
        box(r,x-.021,x+.021,-.01,.118,3.746,6.242,STEEL)
    box(r,-44.044,-37.621,-.022,2.192,3.041,3.75,AL)
    box(r,-44.04,-37.62,.044,.168,3.751,6.244,COOL)
    for i in range(5):
        h=3.77+.617*i
        box(r,-44.03,-37.617,-.059,.201,h-.027,h+.027,RIM)
    box(r,-44.05,-37.607,-.009,2.21,6.26,16.174,BRICK)
    for i,x in enumerate((-42.673,-39.532)):
        for h in (9.386,13.561):
            r.box(x,-.057,h,1.482,.114,2.141,RIM)
            r.box(x,-.123,h,1.347,.055,2.06,COOL)
            r.box(x,-.158,h,.042,.046,2.067,AL)
            r.box(x,-.158,h+.537,1.369,.052,.058,AL)
            r.box(x,-.162,h-1.081,1.588,.239,.111,CAP)
    box(r,-44.097,-37.477,-.139,2.238,16.093,16.276,CAP)
    # The footprint jogs toward the curb at the pale stair tower. Retain the
    # narrow tower and lobby as separate volumes, including the side reveals.
    box(r,-54.626,-49.688,-4.578,2.161,-.925,17.33,STONE,True)
    for h in (1.062,3.292,7.77,12.227,16.936):
        box(r,-54.675,-49.634,-4.627,2.217,h-.041,h+.042,'e4d4b7')
    box(r,-54.705,-49.604,-4.654,2.26,17.326,17.428,'dccfb8')
    # Lettering position matches the current university facade photograph.
    for title,w,h in [('RODNEY A. ERICKSON',2.56,2.905),('FOOD SCIENCE BUILDING',2.868,2.636)]:
        r.sign(-51.998,-4.601,h,w,.319,title,'23212a','d9c6a9',pi)
    r.sign(-49.653,-3.814,1.73,.579,.291,'FOOD SCIENCE',IVORY,'252727',pi/2)
    box(r,-49.68,-44.047,-2.928,2.206,-.736,16.743,COOL,True)
    # Broad transom grid and upper projecting glass shaft.
    for x in (-49.664,-49.06,-47.73,-46.008,-44.689,-44.071):
        box(r,x-.031,x+.032,-3.079,-2.901,TOP,7.958,AL)
    for h in (.23,.957,2.33,3.12,3.831,4.531,5.232,5.931,6.631,7.327,7.992):
        box(r,-49.646,-44.039,-3.075,-2.916,h-.026,h+.028,STEEL)
    box(r,-49.676,-44.04,-3.086,-2.831,.03,.216,STONE)
    box(r,-49.691,-44.04,-4.553,-2.91,7.75,9.342,AL)
    box(r,-49.684,-44.029,-4.477,-2.916,9.347,16.72,COOL)
    box(r,-49.72,-43.985,-4.583,-2.898,16.718,17.016,AL)
    for i in range(5):
        x=-49.651+1.388*i
        r.box(x,-4.536,12.175,.047,.053,8.922,STEEL)
    for i in range(12):
        h=9.416+i*.644
        r.box(-46.861,-4.559,h,5.6,.249,.065,'^586265')
        r.box(-46.861,-4.692,h+.014,5.627,.031,.031,AL)
    # Projecting flat porch roof, paired can lights and a full-height post.
    box(r,-49.743,-43.902,-5.693,-2.931,4.27,4.615,'^a4a7a3')
    box(r,-49.761,-43.882,-5.719,-2.929,4.586,4.669,AL)
    for x in (-48.21,-45.382):
        cylinder(r,x,-4.824,4.261,.13,.026,RIM,14)
        cylinder(r,x,-4.824,4.243,.094,.018,'!fff7d7',14)
    cylinder(r,-44.623,-4.018,3.896,.246,7.739,AL,24)
    cylinder(r,-44.623,-4.018,.072,.259,.093,STEEL,24)
    r.block(-44.623,-4.018,2.161,.469,.469,4.32)
    # Flush doors with separate rails, safety strips, kickplates and handles.
    box(r,-47.803,-45.935,-3.104,-2.93,.036,2.392,AL,True)
    for j in (-1,1):
        x=-46.869+.444*j
        r.box(x,-3.115,1.178,.84,.072,2.291,STEEL)
        r.box(x,-3.164,1.244,.704,.036,1.991,'=34484f')
        r.box(x,-3.184,1.007,.73,.036,.073,AL)
        r.box(x,-3.203,.952,.699,.018,.066,'a82d3f')
        r.sign(x,-3.215,.951,.33,.037,'EXIT',IVORY,'922632',pi)
        r.box(x,-3.173,.198,.761,.057,.194,'^a1a3a1')
        v=-46.869+j*.087
        cylinder(r,v,-3.256,1.193,.017,1.956,'^5d605e',8)
        for h in (.31,2.082):
            r.rod(v,-3.166,h,v,-3.254,h,.014,STEEL,7)
        r.rod(x,-3.181,1.506,x,-3.197,1.506,.082,'48638a',12)
    r.sign(-48.389,-3.112,1.639,.774,.133,'MAIN ENTRANCE',IVORY,'475458',pi)
    for i in range(4):
        r.box(-48.449,-3.102,1.513-.062*i,.773-.058*(i%2),.009,.016,'dadbd4')
    box(r,-47.74,-45.994,-3.729,-3.14,TOP,TOP+.012,'~353938')

def street_bench(r,x,y):
    # Street-facing slats, a rolled lip, two black loop arms and flared shoes.
    z=-7.349
    for i in range(8):
        r.box(x,z-.241+i*.059,y+.446-.018*sin(pi*i/7),1.943,.049,.034,
              '@644637' if i%3 else '@735140')
    for i in range(7):
        r.box(x,z+.188+i*.017,y+.509+.049*i,1.895,.029,.04,
              '@664a3a' if i%2 else '@583d2d')
    for u in (-.842,.842):
        def bar(a,b,radius=.019):
            r.rod(x+u,z+a[0],y+a[1],x+u,z+b[0],y+b[1],radius,IRON,8)
        bar((-.269,-.044),(-.211,.438),.026)
        bar((.218,-.044),(.152,.429),.026)
        bar((-.234,.418),(.192,.396),.025)
        bar((.164,.401),(.305,.852),.024)
        bar((-.213,.415),(-.213,.544))
        bar((-.103,.652),(.212,.652))
        bar((.212,.652),(.212,.486))
        for j in range(6):
            def curve(k):return (-.104-.109*cos(k*pi/12),.544+.109*sin(k*pi/12))
            bar(curve(j),curve(j+1))
        for v in (-.264,.218):
            cylinder(r,x+u,z+v,y-.006,.049,.036,IRON,8)
    r.block(x,z,y+.187,1.94,.5,.499)
    r.block(x,z+.238,y+.63,1.94,.112,.417)

def marker(r):
    # HMDB 77054 gives the historical facts. The lower text is a short
    # paraphrase. The crossing in the walk guides this provisional location.
    f=Frame(r,-15.476,-7.642,pi)
    base=-.403
    f.tube(0,0,base+1.092,.029,2.32,'^203449',9)
    f.tube(0,0,base+.038,.079,.121,'^223348',9)
    f.tube(0,0,base+1.261,.049,.134,'^223348',9)
    r.block(f.x,f.z,.311,.095,.095,1.582)
    h=base+1.808
    f.box(0,0,h,.87,.057,1.047,NAVY)
    for j in range(6):
        y=h+.527+j*.018
        f.box(0,0,y,.826-.016*j*j,.047,.021,NAVY)
    for u in (-.397,.397):
        f.box(u,.031,h,.009,.008,.966,IVORY)
    for y in (h-.482,h+.476):
        f.box(0,.032,y,.795,.008,.009,IVORY)
    f.sign(0,.033,h+.373,.722,.122,'THE CREAMERY',IVORY,NAVY)
    f.box(0,.04,h+.281,.67,.01,.009,IVORY)
    for i,line in enumerate(('1892 • Penn State teaches','the making of ice cream.',
                             'Patterson Building, 1904','Borland Laboratory, 1932',
                             'Berkey Creamery, 2006')):
        f.sign(0,.034,h+.197-i*.092,.654,.073,line,IVORY,NAVY)
    f.sign(0,.034,h-.377,.563,.049,'Penn State Alumni Association',IVORY,NAVY)
    r.d['guards'].append([f.x-.44,f.z,f.x+.44,f.z,h-.53,h+.63])

def approach(r):
    entry(r)
    landscape(r)
    stair(r)
    street_bench(r,-42.35,-.721)
    street_bench(r,-51.80,-.722)
    marker(r)
