"""Working pairs for Old Main's east and west passages.

d is distance out along the wing, q is offset across the opening. The
stone profiles and the outer leaf divisions come from entries.portal.
Interior mouldings, hardware, colours and swing direction are estimates.
"""
from math import sin, cos, pi


def fanlight(g,P,B,vault,outer):
    """Pierce the end wall and line the cut all the way to the clear pane."""
    if outer:
        back,front,pane=35.1675,35.714,35.726
        rx,ry,spring=.898,.688,2.552
        # The outside shell already has voussoirs, radial bars and a lamp.
        B(35.531,0,2.525,.722,1.807,.064,'wood')
        B(35.152,0,2.519,.067,1.993,.079,'oak')
        B(35.111,0,2.491,.019,2.009,.017,'rim')
        B(35.776,0,2.540,.209,1.798,.046,'oak')
    else:
        back,front,pane=31.86,32.02,31.939
        rx,ry,spring=.918,.918,2.254
        B(31.94,0,2.204,.207,1.857,.108,'wood')
        for d in (31.822,32.058):
            B(d,0,2.217,.042,1.979,.086,'oak')
            B(d,0,2.178,.052,2.016,.014,'rim')
    def ring(d,a,offset=0):
        return P(d,(rx+offset)*cos(a),spring+(ry+offset)*sin(a))
    def band(a,b,d0,d1,r0,r1,mat):
        # Closed, mitred profiles without repeated caps at the segment joins.
        profile=[(d0,r0),(d1,r0),(d1,r1),(d0,r1)]
        g.loft(*[[ring(d,t,r) for d,r in profile] for t in (a,b)],mat,False)
    for i in range(24):
        a,b=i*pi/24,(i+1)*pi/24
        # The surrounding plaster ends at the curve, not behind the glass.
        for d in ((back,) if outer else (back,front)):
            g.face([ring(d,a),ring(d,b),vault(d,b),vault(d,a)],'plaster')
            for t,q in ((0,1.4),(pi,-1.4)):
                if i==0:g.face([ring(d,t),P(d,q,spring),vault(d,t)],'plaster')
        if outer:
            band(a,b,back,front,-.017,.004,'cream')
            band(a,b,35.115,35.183,-.008,.099,'wood')
            band(a,b,35.097,35.128,.069,.095,'rim')
            band(a,b,35.686,35.724,-.047,-.012,'oak')
        else:
            band(a,b,31.835,32.045,-.075,0,'wood')
            for d in (31.83,32.05):
                band(a,b,d-.022,d+.022,-.052,.065,'oak')
                band(a,b,d-.031,d+.031,.028,.043,'rim')
            if i in (4,8,12,16,20):
                g.rod(P(31.923,0,spring),ring(31.923,a,-.066),.016,'wood',8)
            g.rod(ring(31.924,a,-.628),ring(31.924,b,-.628),.012,'wood',7)
        # One two-sided plane per light to avoid double opacity.
        g.face([P(pane,0,spring),ring(pane,a,-.037),ring(pane,b,-.037)],'crystal')


def sidelights(g,P,B):
    """Narrow east lights above the original lower solid sill panels."""
    for k in (-1,1):
        g.face([P(35.807,k*q,y) for q,y in
                ((.684,.641),(.898,.641),(.898,2.494),(.684,2.494))],'crystal')
        B(35.772,k*.791,.275,.05,.21,.742,'wood')
        B(35.743,k*.791,.292,.016,.148,.604,'oak')
        B(35.736,k*.791,.292,.013,.113,.562,'805634')
        for u in (.693,.885):
            B(35.807,k*u,1.568,.109,.027,1.856,'oak')
        for h in (.648,2.475):
            B(35.808,k*.79,h,.119,.21,.043,'wood')
        B(35.818,k*.897,1.198,.157,.033,2.593,'oak')
        B(35.772,k*.631,1.198,.036,.102,2.592,'wood')


def panel(g,P,d,f,q,y,w,h):
    """A raised timber field with a mitred bead and a sloped shoulder."""
    def rect(t,r):
        return [P(d+f*t,q+a*(w/2-r),y+b*(h/2-r))
                for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]
    prev=rect(-.001,0)
    for t,r,mat in ((.006,.004,'oak'),(.011,.011,'986943'),
                    (.004,.018,'wood'),(.002,.024,'oak'),(.009,.045,'94603a')):
        row=rect(t,r)
        g.loft(prev,row,mat,False)
        prev=row
    g.face(prev,'835333')


def handle(g,P,B,d,f,k,h):
    """Bow handle on a narrow back plate, with two sockets and screws."""
    # Stay on the meeting stile even on the narrow east and glazed leaves.
    q=k*.044
    B(d+f*.003,q,h,.007,.053,.366,'a37335')
    B(d+f*.007,q,h,.003,.044,.351,'brass')
    for j in (-1,1):
        y=h+j*.122
        g.rod(P(d+f*.007,q,y),P(d+f*.019,q,y),.024,'brass',10,.018)
        g.rod(P(d+f*.008,q,h+j*.163),P(d+f*.011,q,h+j*.163),.005,'d9a957',7)
    # Tangents into the two sockets, straight grip in the middle.
    profile=[(.014,-.122),(.037,-.122),(.049,-.115),(.054,-.101),
             (.054,.101),(.049,.115),(.037,.122),(.014,.122)]
    for (u,v),(r,t) in zip(profile,profile[1:]):
        g.rod(P(d+f*u,q,h+v),P(d+f*r,q,h+t),.011,'brass',10)


def paired(g,P,B,s,z,pivots,room,leafname,outer):
    """The fixed barrel sits directly on the animated pivot of its leaf."""
    if outer:
        kind,hinge,edge,opening='outer',35.7585,(.575 if s>0 else .815),1
        back,front,low,high=35.769,35.821,-.091,2.482
        panels=[(.55,.756),(1.32,.447),(1.895,.399),(2.346,.218)] if s>0 else [
                (.435,.571),(1.008,.337),(1.867,1.07)]
    else:
        kind,hinge,edge,opening='vestibule',31.967,.843,-1
        back,front,low,high=31.900,31.956,.021,2.142
    for k in (-1,1):
        if outer:
            # The stone jamb starts just outside the hinge and is retained.
            B(35.845,k*(edge-.004),1.196,.039,.022,2.595,'oak')
            B(35.854,k*(edge+.045),2.462,.112,.091,.071,'wood')
        else:
            B(31.94,k*.881,1.076,.158,.076,2.152,'wood')
            B(31.873,k*.836,1.076,.034,.018,2.151,'oak')
            for d in (31.83,32.05):
                B(d,k*.924,1.095,.085,.114,2.19,'oak')
                B(d,k*.947,1.096,.102,.017,2.192,'rim')
        for y in (low+.21,(low+high)/2,high-.204):
            B(hinge+opening*.014,k*(edge+.021),y,.018,.046,.088,'a37335')
            g.rod(P(hinge,k*edge,y-.053),P(hinge,k*edge,y+.053),.010,'brass',10)
            for side in (-1,1):
                g.rod(P(hinge,k*edge,y+side*.048),P(hinge,k*edge,y+side*.055),.012,'d9a957',10)
        name=leafname(s,k,kind)
        pivots[name]=[s*hinge,z+k*edge,s*k*opening,kind]
        g.group(name)
        mid=(back+front)/2
        half=edge/2
        # 10 mm total meeting gap accommodates both square corners in motion.
        width=edge-.010
        if outer:
            B(mid,k*half,(low+high)/2,front-back,width,high-low,'wood')
            for off,h in panels:
                for d,f in ((front,1),(back,-1)):
                    panel(g,P,d,f,k*half,off-.120,width-(.14 if s>0 else .23),h)
            handle(g,P,B,front,1,k,1.02)
            # The back has a low kick plate and a push bar at the waist.
            B(back-.002,k*half,low+.066,.005,width-.034,.094,'a37335')
            for q in (.074,edge-.074):
                B(back-.004,k*q,.895,.01,.056,.126,'a37335')
                B(back-.036,k*q,.895,.057,.026,.034,'brass')
            B(back-.06,k*half,.895,.027,width-.107,.045,'brass')
            B(back-.074,k*half,.911,.004,width-.112,.005,'d9a957')
        else:
            # Glazing between continuous side stiles and the top rail.
            B(mid,k*half,.235,front-back,width,.428,'wood')
            for d,f in ((front,1),(back,-1)):
                panel(g,P,d,f,k*half,.243,.635,.264)
                handle(g,P,B,d,f,k,1.102)
            g.face([P(mid,k*q,y) for q,y in
                    ((.074,.462),(.768,.462),(.768,2.104),(.074,2.104))],'crystal')
            for q in (.044,edge-.044):
                B(mid,k*q,1.2955,front-back,.078,1.693,'wood')
            B(mid,k*half,1.286,.033,.032,1.621,'wood')
            for h,t in ((.472,.046),(1.017,.032),(1.566,.032),(2.101,.082)):
                B(mid,k*half,h,.049,width-.156,t,'wood')
        for y in (low+.21,(low+high)/2,high-.204):
            B(hinge+opening*.010,k*(edge-.025),y,.007,.047,.086,'brass')
        g.group(room)
