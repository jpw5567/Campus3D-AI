"""Mall steps, perimeter routes, luminaires and planting. See the photo ledger."""
def make(q):
    globals().update({k:v for k,v in vars(q).items() if not k.startswith('_')})
    def cyl(m,x,y,z,r,h,top=None,n=10):
        q.g.group(m);q.g.cyl(x,y,z,r,h,n,top)
    def path(m,x1,x2,y1,y2,a,b):
        # closed end panels, top and side faces of the approach ramp
        A=(x1,y1,a);U=(x2,y1,a);V=(x2,y2,b);D=(x1,y2,b)
        P(m,A,U,V,D)
        for l,r in [(A,U),(U,V),(V,D),(D,A)]:P(shade,l,l[:2]+(1.2,),r[:2]+(1.2,),r)
    def stair(x,y,w,top,bottom,count,d):
        for j in range(count):
            t=top+(bottom-top)*j/count
            B(paver,x,y+(j+.5)*d,(t+1.52)/2,w,d,t-1.52)
            B(cream,x,y+(j+1)*d-.035,t-.032,w+.016,.077,.065,.006)
            for k in range(-2,3):
                if w>6:B(fine,x+2.34*k+(.59 if j%2 else -.35),y+(j+.47)*d,t+.001,.011,d*.903,.002)
    start('07  Footing')
    B(paver,0,20.983,3.13,15.05,1.318,1.84)
    stair(0,21.642,14.86,4.05,2.673,8,.359)
    path(paver,-7.46,7.46,24.514,28.145,2.673,2.628)
    stair(0,28.145,14.932,2.628,2.19,3,.338)
    # Flare the last landing into the sloping walk using its actual game height.
    for j in range(18):
        x=-7.461+j*.829
        edge=lambda a:ground(a,30.08)+.003
        P(paver,(x,29.159,2.19),(x+.829,29.159,2.19),(x+.829,30.08,edge(x+.829)),(x,30.08,edge(x)))
    for j in range(-3,4):
        path(fine,2.1*j-.005,2.1*j+.005,24.516,28.142,2.675,2.63)
    for s in [-1,1]:
        for x,w,a,b,h in [(7.805,.86,21.19,22.187,4.99),(7.811,.749,22.187,23.457,4.058),(7.793,.709,23.457,24.567,3.374)]:
            B(base,s*x,(a+b)/2,(h+1.5)/2,w,b-a,h-1.5)
            B(cream,s*x,(a+b)/2,h+.041,w+.083,b-a+.054,.1,.01)
    start('08  Railings')
    for x,a,b,h,l in [(-2.76,21.556,24.8,4.968,3.458),(2.76,21.556,24.8,4.968,3.458),(0,27.681,29.423,3.512,3.018)]:
        rod(metal,(x,a,h),(x,b,l),.033,10)
        for t in ([0,.5,1] if x else [k/8 for k in range(9)]):
            y=a+(b-a)*t;z=h+(l-h)*t
            rod(metal,(x,y,z-1.132),(x,y,z),.026 if x else .022,8)
    start('09  Entry lights')
    for s in [-1,1]:
        x=s*7.793;y=21.757
        for h,r,t,top in [(5.119,.25,.13,.25),(5.265,.177,.28,.127),(5.5,.144,.163,.088),(6.051,.087,1.013,.059),(6.567,.101,.13,.101),(6.721,.104,.217,.181)]:
            cyl(metal,x,y,h,r,t,top)
        for h in (5.198,5.414,5.62,6.429,6.613,6.797):
            cyl(metal,x,y,h,.142 if h<6.69 else .215,.072)
        bead(x,y,7.043,.265,lamp,16)
    for side in [-1,1]:
        x=side*8.58;y=27.951;t=ground(x,y)
        cyl(metal,x,y,t+.305,.151,.754,.096)
        cyl(metal,x,y,t+2.302,.081,3.473,.057)
        for j in range(14):
            def arc(j):return (x-side*.545*(1-cos(pi*j/14)),y,t+4.006+.595*sin(pi*j/14))
            rod(metal,arc(j),arc(j+1),.042)
        for j in range(21):
            def curl(j):
                r=.035+.013*j;a=j*.35+1.56
                return (x-side*(.41+r*cos(a)),y,t+4.251+r*sin(a))
            rod(metal,curl(j),curl(j+1),.016)
        x-=side*1.09
        cyl(metal,x,y,t+3.894,.24,.266,.088)
        cyl(metal,x,y,t+3.764,.262,.065)
        bead(x,y,t+3.714,.196,lamp)
    for x,y in [(-19.32,29.152),(-19.315,33.342)]:
        h=ground(x,y)
        B('874938 Redbrick',x,y,h+.44,.551,.551,1.09)
        B(cream,x,y,h+1,.647,.647,.089)
        cyl(base,x,y,h+1.087,.452,.103,.063,4)
    x,y=13.6,27.193;z=ground(x,y)
    cyl(metal,x,y,z+.827,.035,1.82)
    B(cream,x,y,z+1.561,.733,.077,.96,.03)
    B('273e56 Enamel',x,y+.032,z+1.561,.691,.054,.902)
    bead(x,y,z+2.038,.093,'283e56 Enamel',8)
    # Low black post and chain visible in fall and winter photography.
    for side in [-1,1]:
        for j in range(6):
            x=side*(8.4+j*2.05);y=28.78;z=ground(x,y)
            cyl(metal,x,y,z+.266,.031,.72)
            bead(x,y,z+.636,.055,metal,6)
            if j:
                def chain(t):
                    u=x-side*2.05*t
                    return (u,y,ground(u,y)+.526-.685*t*(1-t))
                for i in range(7):rod(metal,chain(i/7),chain((i+1)/7),.009,4)
    # South-side basement roof. Rear service entrance and side stairs.
    start('10  Service surfaces')
    B('adaeac Concrete',14.861,2.085,2.817,5.277,18.571,1.99)
    B(cream,17.448,2.15,3.89,.232,18.71,.206)
    B(cream,14.818,-7.118,3.89,5.317,.209,.206)
    B(base,14.598,9.667,4.017,1.52,.72,.413)
    for i in range(8):B(steel,14.598,9.396+i*.08,4.231,1.387,.036,.033)
    B(paver,14.949,-14.645,3.043,2.117,2.038,1.984)
    for i in range(11):
        h=4.034-(i+.5)*.172
        B(paver,16.003+i*.286,-14.649,(h+1.26)/2,.286,1.855,h-1.26)
    for s in (-1,1):
        y=-14.65+s*.93
        rod(metal,(15.724,y,4.905),(19.021,y,3.127),.033)
        for t in (0,.5,1):rod(metal,(15.724+t*3.297,y,4.905-t*1.778),(15.724+t*3.297,y,3.797-t*1.778),.028)
    B(paver,-15.089,-14.606,3.046,2.23,1.985,1.975)
    # Pollock side, narrow ramp. Intermediate path inferred from the site plan.
    path(paver,-17.174,-16.175,-14.819,-5.073,4.032,2.8)
    B(paver,-16.693,-15.199,3.537,1.13,.827,.99)
    for x in (-17.133,-16.213):
        rod(metal,(x,-14.85,4.944),(x,-5.045,3.712),.035)
        for i in range(7):
            z=4.94-i*1.232/6
            rod(metal,(x,-14.85+i*1.634,z),(x,-14.85+i*1.634,z-.997),.023)
    start('11  Hedges')
    hedge_rows=[]
    def plant(x,y,r,h,flower=False):
        z=ground(x,y)-.094
        hedge_rows.append([round(p,4) for p in (x,y,z,r,h)]+[flower])
        for k in (0,1):
            m=rng.choice(['39522d Cypress','435e30 Cypress','506c3e Cypress','324b32 Cypress'])
            cyl(m,x,y,z+h*(.27+k*.45),r*(1 if k else .81),h*.52,r*(.29 if k else 1),7)
        if flower:
            for j in range(6):
                a=rng.random()*pi*2
                rr=r*.69*rng.random()
                cyl(rng.choice(['f4e7cb Blossom','dfd8b8 Blossom','c8cc99 Blossom']),x+rr*cos(a),y+rr*sin(a),z+h*.943+.13*rng.random(),.143,.224,.052,6)
    for s in (-1,1):
        for j in range(9):plant(s*(8.65+.684*j),23.032,.465,.963+rng.random()*.33)
        for j in range(7):plant(s*(8.79+.787*j),22.273,.638,1.467+rng.random()*.37,True)
        for j in range(16):plant(s*14.872,20-j*.691,.443,1.011+.304*rng.random())
        plant(s*9.217,21.26,.908,3.369)
    for i in range(21):plant(17.868,10.141-.799*i,.62,1.297+.321*rng.random())
    for i in range(14):
        if abs(6.665-i*.837)>3.3:plant(-13.15,6.665-i*.837,.544,.819+.173*rng.random())
    for j in range(7):plant(.83*j-2.5,-21.996,.633,.681+.19*rng.random())
    (here/'hedges.json').write_text(json.dumps(hedge_rows))
