"""Old Botany. Public campus survey 909, 1952 Zoology drawings, contemporary photographs.
Local X follows the long wall. Local Y points out to Pollock Road. Z is height in metres
above the foot of Old Main. The walkable hall deliberately follows the 1952 plan.
"""
import json, random
from pathlib import Path
from kit import Kit, sin,cos,pi,sqrt
import botany_roof,botany_site

CREAM='f2e5c5 Trim'; RED='793831 Trim'; DARK='372828 Wood'
IRON='232730 Iron';BRASS='ad8650 Brass'; GLASS='384145 Glass'
CLEAR='a5c6c8 DoorGlass'; MORTAR='807b71 Fieldstone'; BRICK='ffffff BotBrick'
DRESSED='cec9b6 Fieldstone'; JAMB='d6c6aa Trim'; SILT='a59c8b Fieldstone'
stones=['aaa89e','a4a6a2','9c9e9f','acada7','cac5ba','a5a6a2','b1aeaa','bbc0be','abaea9','c9ab89','aba79c','b6bab8','b7b4ad','a9a39a','969799','8e9190','b69f83']
soldier=['aa503b','a94838','974135','b65441','ad4a37','9d4837']
X,Z,A=65.4233475,117.5519775,-.7745
def start(section):
    global g
    g=Kit('Old Botany')
    parts[section]=g.groups
def turn(a):
    g.groups.pop('Structure',None)
    for v,f in g.groups.values():
        v[:]=[(round(x*cos(a)-y*sin(a),5),round(x*sin(a)+y*cos(a),5),z) for x,y,z in v]
def B(m,x,y,z,w,d,h,b=0):
    g.group(m);g.box(x,y,z,w,d,h,b)
def strip(m,l,r,y0,y1,z0,z1):
    if r-l>.001 and z1-z0>.001:B(m,(l+r)/2,(y0+y1)/2,(z0+z1)/2,r-l,y1-y0,z1-z0)
def rod(m,a,b,r,n=8):
    g.group(m);g.rod(a,b,r,n)
def cutouts(l,r,ops):
    for a,b in sorted(ops):
        if a>l:yield l,a
        l=max(l,b)
    if l<r:yield l,r
def rubble(l,r,y,z,h):
    # Four worn edges slope inward from a split, irregular face.
    while r-l>.025:
        end=l+rng.uniform(.31,1.04)
        if end>r-.235:end=r
        d=rng.uniform(.016,.058)
        g.group(rng.choice(stones)+' Fieldstone')
        out=[];back=[]
        for a,b in [(0,0),(0,1),(1,1),(1,0)]:
            x=l+(end-l)*a;t=z+h*b
            back.append((x,y-.061,t))
            out.append((x+(1-2*a)*rng.uniform(.009,.027),y+d+rng.uniform(-.011,.011),t+(1-2*b)*rng.uniform(.008,.018)))
        for i in range(4):g.poly([back[i-1],back[i],out[i],out[i-1]])
        p=(l+.54*(end-l),y+d+rng.uniform(.002,.026),z+.52*h)
        for i in range(4):g.poly([out[i-1],out[i],p])
        l=end
def arch(x,y,w,z,sag,band=.30,n=25,upper=False):
    # Concentric segmental arches with individually tapered brick voussoirs.
    R=w*w/(8*sag)+sag/2
    from math import asin
    a=asin(w*.5/R);h=z+sag-R
    def point(t,d):return (x+(R+d)*sin(t),h+(R+d)*cos(t))
    for j in range(n):
        p=a*(2*j/n-1);q=p+2*a/n
        g.group('d0bca3 Joint')
        g.extrude([point(p,0),point(q,0),point(q,band),point(p,band)],y-.062,y+.009)
        g.group(rng.choice(soldier)+' HandBrick')
        t=(q-p)*.061
        g.extrude([point(p+t,0),point(q-t,0),point(q-t,band),point(p+t,band)],y-.032,y+.028)
        g.group(DARK)
        g.extrude([point(p,0),point(q,0),point(q,-.058),point(p,-.058)],y-.263,y-.005)
        g.group(CREAM)
        g.extrude([point(p,-.03),point(q,-.03),point(q,-.095),point(p,-.095)],y-.264,y-.168)
        g.group(BRICK)
        g.extrude([point(p,0),point(q,0),(point(q,0)[0],z+sag+.035),(point(p,0)[0],z+sag+.035)],y-.295,y-.026)
def ac(x,y,h):
    B('dfd9c5 Trim',x,y+.105,h,.535,.39,.32,.018)
    B('434446 Iron',x,y+.307,h,.449,.014,.237)
    for j in range(8):B('b6afa1 Trim',x,y+.325,h-.105+.03*j,.44,.03,.012)
    for i in (-1,1):B('867c6b Trim',x+.187*i,y+.333,h,.014,.027,.238)
def upper(x,y,unit=False):
    arch(x,y,.9,11.20,.115,.278,15,True)
    strip(GLASS,x-.449,x+.449,y-.262,y-.234,9.37,11.304)
    for i in (-1,1):
        B(CREAM,x+i*.416,y-.17,10.30,.064,.127,1.87)
        B(RED,x+i*.356,y-.188,10.28,.052,.076,1.82)
    for h,c,b in [(9.405,CREAM,.082),(9.485,RED,.083),(10.68,RED,.093),(10.745,CREAM,.061),(11.138,RED,.066),(11.207,CREAM,.077)]:
        B(c,x,y-.165,h,.758,.08,b)
    if unit:ac(x,y,9.60)
def large(x,y,w,wide=False,unit=False,hall=False):
    low=5.63; z=6.01 if wide else 7.67; rise=1.945 if wide else .265
    arch(x,y,w,z,rise,.34,45 if wide else 29)
    v=y-.183
    B(DRESSED,x,y-.062,5.62,w+.237,.508,.131,.014)
    def crown(dx): 
        r=w*w/(8*rise)+rise/2
        return z+rise-r+sqrt(max(0,r*r-dx*dx))
    div=[-w/2,-.504,.504,w/2] if not wide else [w*j/14 for j in range(-7,8,2)]
    for i,(l,r) in enumerate(zip(div,div[1:])):
        d=(r-l);a=x+l+d*.5
        h=crown(max(abs(l),abs(r)))
        m=CLEAR if hall else GLASS
        pts=[(x+l,5.665),(x+r,5.665)]+[(x+r-d*j/6,crown(r-d*j/6)-.035) for j in range(7)]
        g.group(m);g.extrude(pts,v-.102,v-.083)
        for j in (-1,1):
            dx=a+j*(d/2-.086)
            B(RED,dx,v-.016,(5.67+crown(dx-x)-.066)*.5,.049,.08,crown(dx-x)-.066-5.67)
        t=min(7.21,h-.14) if wide else 7.194
        for k,c in [(5.743,RED),(t-.062,RED),(t,CREAM),(min(h-.12,t+.526),RED)]:
            B(c,a,v-.007,k,d-.094,.09,.072)
    for d in div:
        hh=crown(d)-.02
        B(CREAM,x+d*.971,v+.021,(5.67+hh)/2,.101,.132,hh-5.67)
    if unit:ac(x,y,5.89)
def cellar(x,y,opaque):
    B('403331 Iron',x,y-.054,4.485,2.22,.116,.584)
    B(SILT,x,y,4.86,2.52,.186,.179,.012)
    for s in (-1,1):
        dx=x+s*.613
        B('d3cdbd Trim' if opaque and s==1 else GLASS,dx,y+.021,4.489,.802,.037,.423)
        for h in [4.291,4.689]:B(RED,dx,y+.046,h,.837,.051,.055)
        for t in [-1,1]:B(CREAM,dx+.431*t,y+.028,4.485,.064,.089,.477)
    for t in (-1,0,1):B('c9c7bb Fieldstone',x+t*1.162,y+.032,4.487,.27,.154,.565,.012)
def wall(which):
    long=which<2
    y=5.095 if long else 8.23; by=4.84 if long else 8
    W=8.23 if long else 5.095; bw=8.0 if long else 4.84
    low=[(-4.71,2.13,5.63),(0,2.13,5.025 if which==0 else 5.63),(4.71,2.13,5.63)] if long else ([(-1.65,1.013,4.996)] if which==2 else [(0,3.89,5.63)])
    uppercenters=[c+t*.594 for c in (-4.71,0,4.71) for t in (-1,1)] if long else ([-.594,.594] if which==2 else [-2.78,-.92,.92,2.78])
    under=[-4.71,4.71] if long else ([-2.22,2.22] if which==3 else [])
    for a,b in cutouts(-bw,bw,[(t-.45,t+.45) for t in uppercenters]):strip(BRICK,a,b,by-.29,by,9.37,11.35)
    strip(BRICK,-bw,bw,by-.29,by,11.35,12.336)
    for z,t in [(11.735,.064),(11.899,.111),(12.003,.073)]:B('9b4431 HandBrick',0,by+.019,z,bw*2,.103,t)
    for x in uppercenters:upper(x,by,which==1 and x in [uppercenters[i] for i in [1,2,4]])
    for x in ([-4.71,0,4.71] if long else [0] if which==2 else uppercenters):
        B('ede4cf Trim',x,by-.076,9.341,2.465 if long or which==2 else 1.16,.338,.113,.012)
    head=7.67 if which!=3 else 6.01
    over=[(x-w*.5,x+w*.5) for x,w,k in low if which!=2]
    if which==2:strip(BRICK,-bw,bw,by-.295,by,7.67,9.37)
    else:
        crown=7.97 if long else 7.99
        for a,b in cutouts(-bw,bw,over):strip(BRICK,a,b,by-.295,by,7.67,crown)
        strip(BRICK,-bw,bw,by-.295,by,crown,9.37)
    rows=[2.8,3.67,3.99,4.215,4.485,4.77,4.975,5.22,5.41,5.63,5.865,6.01,6.295,6.569,6.868,7.117,7.405,7.67]
    for z,t in zip(rows,rows[1:]):
        holes=[(x-w/2,x+w/2) for x,w,k in low if t>k+.005 and not (which==2 and z>=7.405)]
        holes.extend((x-1.212,x+1.212) for x in under if z>=4.215 and t<=4.975)
        for a,b in cutouts(-W,W,holes):
            strip(MORTAR,a,b,y-.54,y-.026,z,t)
            rubble(a,b,y,z,t-z)
    for x in under:cellar(x,y,which==0 and x>0)
    for x,w,k in low:
        if which==0 and not x:entry()
        elif which==2:side_door(x)
        else:large(x,y,w,which==3,which==3 or which==1 and x>0,which==0 and x<0)
    if long:
        for t in [-1,1]:
            dx=t*7.81
            path=[(dx,y+.124,3.86),(dx,y+.124,7.57),(dx,by+.115,7.91),(dx,by+.115,11.96),(dx,5.4,12.244)]
            for a,b in zip(path,path[1:]):rod('62413a Gutter',a,b,.058,10)
            for h in [4.46,6.8,8.38,11.22]:B('483733 Iron',dx,(by if h>8 else y)+.105,h,.196,.155,.046)
    turn([0,pi,pi*.5,-pi*.5][which])
def side_door(x):
    B(DARK,x,8.033,6.213,1.03,.112,2.418)
    for s in [-1,1]:B(CREAM,x+s*.469,8.133,6.226,.081,.184,2.407)
    B(CREAM,x,8.127,7.334,.911,.143,.112)
    B(RED,x,8.115,6.152,.856,.071,2.233)
    B(GLASS,x,8.159,6.564,.681,.036,.924)
    B(IRON,x+.334,8.202,6.027,.164,.1,.034)
    B(DRESSED,x,8.238,7.498,1.32,.30,.208,.01)
def entry():
    arch(0,5.095,2.13,7.67,.265,.344,29)
    for s in [-1,1]:
        for x,h in [(.643,2.771),(1.017,2.641)]:B(CREAM,s*x,4.82,5.04+h/2,.086,.228,h)
        B(RED,.83*s,4.805,5.396,.301,.108,.684)
        B(CREAM,.83*s,4.866,5.41,.178,.019,.459)
        B(RED,.83*s,4.882,5.41,.112,.017,.383)
        B(CLEAR,.83*s,4.8,6.723,.31,.033,1.972)
        for x in [.705,.95]:B(RED,x*s,4.85,6.731,.043,.058,2.02)
        for z in [5.716,7.247,7.65]:B(CREAM,.833*s,4.878,z,.32,.11,.081)
        B(CREAM,.641*s,4.894,7.573,.144,.175,.263,.015)
        B(CREAM,.641*s,4.904,7.724,.222,.234,.065,.009)
    B(CREAM,0,4.825,7.244,1.279,.186,.103)
    B(CLEAR,0,4.79,7.575,1.198,.044,.61)
    for s in [-1,1]:B(RED,.567*s,4.831,7.571,.052,.053,.536)
    B(RED,0,4.833,7.819,1.122,.06,.057)
    B('998873 Iron',0,4.902,5.055,1.245,.216,.022)
    # Lantern and plaque use the recent facade photo for position.
    B(IRON,0,5.141,8.048,.152,.094,.239,.018)
    rod(IRON,(0,5.156,8.06),(0,5.462,8.06),.023)
    for i in [-1,1]:
        for j in [-1,1]:rod(IRON,(.069*i,5.425+.069*j,7.717),(.103*i,5.425+.103*j,7.966),.012,6)
    for mat,z,r,d,q in [(IRON,7.71,.044,.063,.106),('ffd496 Globe',7.833,.095,.226,.137),(IRON,7.972,.182,.039,.182),(IRON,8.04,.173,.111,.033),(IRON,8.113,.03,.067,.012)]:
        g.group(mat);g.cyl(0,5.425,z,r,d,4,q,pi/4)
    B('273f53 Iron',-2.08,5.182,6.115,.759,.103,.492,.011)
    B('d9d8b8 Trim',-2.08,5.236,6.128,.622,.004,.008)
    B('3e3937 Iron',-.672,4.972,6.145,.084,.091,.183,.007)
    B('b68f69 Brass',-.666,5.02,6.145,.038,.017,.117)
def leaf(s):
    start('54  Left door' if s<0 else '55  Right door')
    x=.301*s
    for q in [-1,1]:
        B(RED,x+.22*q,4.842,6.132,.149,.08,2.137,.008)
        B(CREAM,x+.153*q,4.844,6.517,.021,.095,1.182)
        B(CREAM,x+.14*q,4.846,5.447,.036,.092,.433)
    for z,h in [(5.501,.912),(7.134,.133)]:B(RED,x,4.841,z,.31,.086,h)
    for z in [5.241,5.655]:B(CREAM,x,4.849,z,.292,.091,.032)
    for z in [5.948,7.093]:B(CREAM,x,4.846,z,.309,.092,.026)
    B(CLEAR,x,4.832,6.528,.295,.013,1.128)
    if s<0:
        B('e9e7d7 Trim',x,4.856,6.191,.16,.006,.096)
        for dz in [-.019,0,.023]:B('455c62 Iron',x,4.861,6.19+dz,.12,.003,.005)
        for j in [-1,1]:
            y=4.842+j*.046
            B('503a2e Iron',-.074,y,5.991,.082,.016,.238,.009)
            for h in (5.924,6.055):rod(BRASS,(-.074,y,h),(-.074,y+.062*j,h),.014)
            rod(BRASS,(-.074,y+.062*j,5.914),(-.074,y+.062*j,6.068),.017,12)
    turn(0)
def hall():
    start('56  Zoology 1952 hall study')
    wood='724934 Wood'; rim='543329 Wood';wall='ecdcc2 Plaster';mint='809988 Trim'
    B('ddc9a6 Floor',0,0,4.976,15.6,9.23,.148)
    B('ddc9a6 Floor',0,4.783,4.975,1.4,.424,.15)
    B('fff4da Plaster',0,0,8.675,15.59,9.21,.21)
    for x,y,w,d in [(-3.12,1.508,9.49,.176),(1.496,3.02,.165,3.19),(-7.664,3.017,.114,3.15)]:
        B(wall,x,y,6.8,w,d,3.55)
        for z,hh,mat,t in [(5.574,1.068,mint,.016),(5.147,.197,rim,.042),(6.118,.082,wood,.064),(6.18,.032,rim,.042),(8.434,.182,wood,.09),(8.288,.066,rim,.043)]:
            B(mat,x,y,z,w+t,d+t,hh)
    # Plastered inner return. Preserve openings at the window and double door.
    for a,b in [(-7.65,-5.775),(-3.645,-1.065),(1.065,1.408)]:
        strip(wall,a,b,4.503,4.592,5.05,8.55)
        strip(mint,a,b,4.476,4.513,5.05,6.138)
        strip(wood,a,b,4.43,4.514,6.084,6.158)
        strip(rim,a,b,4.43,4.514,5.05,5.204)
    strip(wall,-7.65,1.42,4.491,4.558,7.962,8.55)
    strip(wood,-7.65,1.42,4.438,4.561,8.326,8.453)
    strip(mint,-5.775,-3.645,4.478,4.597,5.05,5.636)
    B(wood,-4.71,4.542,5.625,2.219,.332,.096,.012)
    # 1952 sheet 2. Two doorways in the office wall, one toward room 1.
    for x in [-3.665,.079]:
        B(wood,x,1.638,6.199,.906,.069,2.312)
        for i in (-1,1):
            B(rim,x+.489*i,1.648,6.221,.09,.135,2.328,.013)
            for z,h in [(5.566,.696),(6.647,1.113)]:
                B(rim,x+.194*i,1.683,z,.32,.031,h,.009)
                B('81583e Wood',x+.194*i,1.703,z,.266,.04,h-.065,.012)
        B(wood,x,1.676,7.427,1.135,.162,.128,.015)
        B(BRASS,x+.334,1.723,6.055,.071,.066,.197,.013)
        rod(BRASS,(x+.334,1.745,6.055),(x+.334,1.824,6.055),.042)
    B(wood,1.378,3.03,6.213,.09,.957,2.32)
    B(rim,1.355,3.03,7.4,.143,1.14,.163,.014)
    for s in [-1,1]:B(rim,1.358,3.03+.503*s,6.187,.128,.095,2.34,.012)
    B(BRASS,1.283,3.376,6.091,.096,.061,.091)
    for j in range(6):
        x=-4.934-.293*j
        B(wood,x,3.976,5.05+.087*(j+1),.295,1.115,.174*(j+1))
        B(rim,x+.012,3.976,5.05+.174*(j+1)-.016,.328,1.136,.041,.008)
    B(wood,-7.082,3.975,5.571,1.087,1.145,1.042)
    for j in range(6):
        y=3.264-.285*j
        B(wood,-7.072,y,5.05+.087*(j+7),1.088,.286,.174*(j+7))
        B(rim,-7.072,y+.016,5.05+.174*(j+7)-.014,1.101,.302,.038,.008)
    for i in range(12):
        x=-4.86-.144*i; z=5.985+i*.0854
        rod(wood,(x,3.415,5.122+.174*(i//2)),(x,3.415,z),.027)
    rod(rim,(-4.815,3.415,5.966),(-6.545,3.415,6.986),.056)
    rod(rim,(-6.545,3.415,6.986),(-6.545,1.62,8.06),.055)
    for j in range(4):
        y=3.174-.422*j
        rod(wood,(-6.545,y,5.77),(-6.545,y,7.13+j*.25),.037)
    for x in [-.31,-4.123]:
        rod(IRON,(x,3,8.55),(x,3,8.055),.019)
        for z,r,h,m,q in [(8.052,.253,.125,IRON,.046),(7.94,.141,.17,'ffe6ac Globe',.186),(7.836,.046,.069,IRON,.119)]:
            g.group(m);g.cyl(x,3,z,r,h,12,q)
    B('544538 Fabric',-.02,3.911,5.056,1.634,1.155,.013)
    turn(0)

def make():
    global parts,rng
    parts={};rng=random.Random(909)
    for i,label in enumerate(['40  Pollock facade','41  Rear garden','42  Shop return','43  Arched return']):
        start(label);wall(i)
    parts.update(botany_roof.make());parts.update(botany_site.make())
    leaf(-1);leaf(1);hall()
    return parts
if __name__=='__main__':
    p=make()
    Path(__file__).with_name('botany.json').write_text(json.dumps(p,separators=(',',':')))
    print('Old Botany',sum(len(f) for o in p.values() for v,f in o.values()),'triangles')
