"""Southwest gallery. Positions estimated from the lamp/chair photograph.
The wingback has its own origin. The shade is open underneath, with an
inner wall and three wires meeting the finial over a turned metal body.
"""
from math import sin,cos,pi
import foyer_wingback

def furniture(g):
    foyer_wingback.build(g,-6.945,6.39)
    g.group('South gallery | end table')
    x,z,y=-6.995,7.485,4.34
    def pos(u,v,h):return (x+u,z+v,y+h)
    def box(u,v,h,w,d,t,m):g.box(*pos(u,v,h),w,d,t,m)
    walnut='35211b'
    for a in (-1,1):
        for b in (-1,1):
            u,v=a*.238,b*.338
            box(u,v,.303,.041,.041,.606,walnut)
            box(u,v,.021,.046,.046,.058,'241815')
            for du,dv in [(-a,0),(0,-b)]:
                g.rod(pos(u,v,.466),pos(u+du*.104,v+dv*.104,.559),.009,walnut,7)
        box(.239*a,0,.574,.037,.674,.076,walnut)
        box(0,.338*a,.574,.472,.037,.076,walnut)
    box(0,0,.617,.566,.764,.036,walnut)
    box(0,0,.638,.581,.782,.013,'53352b')
    g.group('South gallery | urn lamp')
    def pt(r,h,t):return pos(r*cos(t),r*sin(t),h)
    def lathe(profile,material,n=28):
        last=None
        for h,r in profile:
            ring=[pt(r,h,k*2*pi/n) for k in range(n)]
            if last:g.loft(last,ring,material,False)
            last=ring
    lathe([(.644,.102),(.651,.124),(.673,.124),(.68,.103),(.688,.102),(.69,.076),(.705,.084),(.729,.074),(.737,.051),(.761,.047),(.792,.069),(.84,.101),(.886,.119),(.927,.12),(.955,.105),(.979,.078),(.99,.054),(1.028,.049),(1.043,.061),(1.05,.054),(1.067,.042),(1.076,.025)],'6d462e')
    for h,r in [(.672,.126),(.701,.085),(.739,.061),(.957,.105),(.996,.062),(1.037,.067)]:
        lathe([(h-.005,r-.005),(h,r),(h+.006,r-.004)],'bc9153')
    g.rod(pos(0,0,1.06),pos(0,0,1.214),.018,'brass')
    g.ball(*pos(0,0,1.182),.047,.047,.067,'glow',12)
    for k in range(3):
        g.rod(pos(0,0,1.327),pt(.139,1.332,2*pi*k/3),.0035,'brass',6)
    lathe([(1.061,.265),(1.336,.14)],'eac387',36)
    lathe([(1.334,.136),(1.061,.261)],'opal',36)
    for h,r in [(1.061,.265),(1.333,.141)]:lathe([(h-.004,r+.003),(h+.008,r+.001)],'c8a16a',36)
    g.rod(pos(0,0,1.307),pos(0,0,1.361),.009,'brass')
    g.ball(*pos(0,0,1.366),.018,.018,.023,'brass')

def panel(g):
    # Stop at the exposed underside of the barrel vault. The south return
    # and the continuing aisle have different spring lines.
    g.group('Fresco | arched livestock bay')
    x=-7.61
    def top(z):return 8.183+1.208*max(0,1-((z-7.46)/2.986)**2)**.5
    def paint(a,b,lo,ha,hb):
        pts=[(x,b,lo),(x,a,lo),(x,a,ha),(x,b,hb)]
        g.face(pts,'west',[((10.34-z)/15.34,(h-5.345)/4.05) for _,z,h in pts])
    for j in range(40):
        a,b=4.50+j*.145,4.50+(j+1)*.145
        paint(a,b,5.345,top(a),top(b))
    paint(1.44,4.50,5.345,7.94,7.94)
    for h,t,d,m in [(5.244,.063,.086,'cream'),(5.29,.026,.097,'wood'),(5.32,.05,.072,'trim')]:
        g.box(-7.591,5.87,h,d,8.86,t,m)
    g.box(-7.593,9.032,4.410,.134,2.524,.18,'332921')
    g.box(-7.593,9.032,4.526,.134,2.524,.046,'trim')
