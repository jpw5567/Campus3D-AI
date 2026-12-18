"""North sidewalk from the Berkey Creamery east to the IM Building.

The points are in the Creamery frame from geo.py. X decreases to the east
along Curtin Road. Each row is a label, a camera position and a look target.
This is a hand-traced centerline, not a transit route. The Penn State OPP
sidewalks in campus.json supply the paved areas. OPP crossing line pairs
260/261, 397/475, 398/399 take priority over approximate OpenStreetMap
crossing pins. Points 438 and 444 locate the campus bus stops.
https://mapservices.pasda.psu.edu/server/rest/services/pasda/PSU_Campus/MapServer/7

The geometry is exported once. It has no frame callbacks, added collision
volumes, ground, trees or repeated checks in the player movement loop.
"""
from math import pi, sin, cos, sqrt
from random import Random

# s.path 1865 -> 1863 -> 2884/2880 -> 2876/2887 -> 2886 -> 2173 ->
# 2208 -> 2213 -> 2212. Keep clear of the benches, beds, curb fixtures,
# East Halls bus turnout, tree at -391.01,-7.09 and the IM bus shelter.
STOPS = (
    ('Creamery steps',       0.00,-8.28, -13.2,-8.84),
    ('Street planter',     -13.08,-8.72, -28.4,-9.06),
    ('Curtin Road',        -28.55,-9.08, -42.0,-9.12),
    ('Blue banner',        -38.4,-8.53,  -45.5,-6.90),
    ('Erickson walk',      -43.62,-8.40, -51.1,-5.20),
    ('Food Science',       -53.18,-8.95, -70.5,-8.94),
    ('Curb lamp',          -65.95,-8.91, -81.0,-7.42),
    ('Corner approach',    -80.05,-9.04, -86.5,-7.54),
    ('Drain',              -83.13,-8.82, -88.2,-6.04),
    ('Bigler corner',      -86.97,-6.95, -91.8,-3.90),
    ('West curb',          -90.05,-4.19,-100.0,-2.71),
    ('Bigler Road',        -94.81,-3.18,-103.5,-3.25),
    ('East curb',         -101.31,-2.96,-109.8,-7.20),
    ('East Halls walk',   -105.86,-6.74,-121.3,-6.85),
    ('Bigler phone',      -115.40,-7.85,-131.4,-6.02),
    ('Bigler Hall',       -137.50,-7.84,-157.5,-5.99),
    ('Garden edge',       -158.85,-8.09,-176.4,-5.52),
    ('Curtin Hall',       -179.70,-8.14,-197.3,-2.24),
    ('Bus turnout',       -191.25,-7.95,-197.2,-5.12),
    ('Shelter approach',  -196.35,-5.45,-204.8,-.85),
    ('East Halls stop',   -205.85,-3.96,-207.6,-.19),
    ('Martin Hall',       -221.62,-4.78,-230.2,-7.55),
    ('East Halls bend',   -231.88,-7.85,-253.4,-7.85),
    ('Martin walkway',    -254.70,-7.95,-271.5,-5.10),
    ('Pennypacker phone', -277.50,-8.02,-302.5,-6.70),
    ('Pennypacker Hall',  -309.80,-8.05,-329.3,-7.68),
    ('Drive approach',    -324.68,-7.49,-330.7,-6.04),
    ('Softball Stadium Drive',-330.71,-6.04,-336.7,-7.56),
    ('East crossing curb',-334.30,-6.62,-341.8,-8.51),
    ('Wagner walk',       -337.20,-8.39,-369.2,-8.48),
    ('Tree approach',     -374.65,-8.42,-384.6,-4.08),
    ('Path bends north',  -385.44,-3.91,-399.5,-3.86),
    ('Around the tree',   -399.94,-3.99,-407.8,-8.43),
    ('Path returns',      -407.58,-8.63,-417.9,-8.36),
    ('IM approach',       -417.17,-8.60,-426.7,-6.73),
    ('West crossing curb',-421.25,-6.91,-432.0,-6.73),
    ('IM crossing',       -426.74,-6.73,-440.5,-6.62),
    ('Intramural Building',-438.60,-6.61,-456.0,-4.14),
    ('IM grounds',        -459.40,-6.56,-474.0,-6.51),
    ('IM bus stop',       -466.04,-6.68,-483.5,-5.51),
    ('IM shelter',        -486.50,-6.54,-488.4,-4.12),
    ('Entrance gardens',  -506.10,-6.18,-516.4,-5.83),
    ('Main walk',         -516.49,-6.03,-516.5, 8.50),
    ('Between the walls', -516.49, 0.00,-516.4, 8.50),
    ('IM forecourt',      -516.42, 5.70,-516.4, 8.53),
)

# Heights in the shop frame at the specified object anchors. These are
# precomputed to avoid loading the 9 m campus grid in the shipped player.
# If h=oldFloor - cc.base then h = DEMtriangle(world(x,z)) - 364.69102072.
# oldFloor uses terrain+.143 and cc.base uses oldBase+8.50694. The drawn
# sidewalk sits .040 below this player height. A bed sits .088 below it.
# The first pole uses the local scene's observed elevation, as requested.
# Pole, drain and basket locations are photo estimates against the OPP curb,
# not points surveyed by OPP. Only the first banner is visible in the tour.
POLES = ((-42.,-9.12,-.802,True),(-65.,-10.12,-1.0784,False),(-87.,-8.72,-1.5764,False))
# campus.json furn[15] and furn[92], OPP layer 18. No duplicate call boxes
# or north-side bus signs in the base street renderer.
PHONES = ((-118.66,-5.29,-2.3023),(-277.82,-5.36,-4.9257))
# The two nearby Blue Loop stops face the other way across Curtin. The
# north-side CATA stop numbers are from the White Loop stop list below.
# https://realtime.catabus.com/InfoPoint/Minimal/Stops/ForRoute?routeId=57
# At East Halls the mapped point is in the pedestrian aisle. Project to
# 45 cm behind the -6.43 m curb for the pole. The IM pin is already there.
# Sign graphics are a simplified legend, not a copy of a timetable.
FLAGS = ((-205.85,-5.98,-3.4984,155),(-466.04,-7.45,-6.6102,154))
# Photo-guided clumps inside OPP bed 2570. Exact outlines are estimated.
GRASSES = ((-161.,-5.86,-2.820),(-162.,-5.70,-2.8707),(-163.6,-6.03,-2.9168),
           (-166.,-5.93,-2.897),(-173.1,-5.90,-3.0299),(-174.1,-6.,-3.0736),
           (-180.9,-5.88,-3.1482),(-187,-5.81,-3.2527),(-190,-5.2,-3.3276),
           (-192,-4.53,-3.3564))

# OPP records 183 and 1138. Skip the generic makeBlock shelters for those
# IDs in this version. The width and depth come from the surveyed shells.
# The dorm shelter's dark framing, shallow roof and glazing are visible in
# https://www.youtube.com/watch?v=GGRjOBS3U2g&t=76s
# IM uses the same family at its own surveyed size. Heights and bays
# are approximate. Each last coordinate is the grade underneath the roof.
SHELTERS=((-204.80,-.14,4.34,1.83,4,-3.3855),
          (-486.48,-4.11,6.56,1.84,6,-6.5822))


def _lamp(r,x,z,h,banner):
    black='^222b31'
    steel='^374146'
    # The square black housing overhangs the roadway, toward negative Z.
    def post(a,b,radius,color=black):
        r.rod(x,z,h+a,x,z,h+b,radius,color,9)
    post(-.148,.044,.205,'b0aa99')
    post(.032,.11,.177)
    post(.098,.38,.121)
    post(.315,5.91,.079)
    post(5.87,5.98,.088,steel)
    r.box(x,z-.355,h+5.873,.106,.775,.116,black)
    r.box(x,z-.871,h+5.90,.443,.733,.134,black)
    r.box(x,z-.878,h+5.826,.393,.692,.036,steel)
    r.box(x,z-.878,h+5.801,.331,.592,.019,'!fff1d6')
    for a in (-.28,.28):
        r.box(x,z-.88+a,h+5.783,.341,.018,.022,black)
    if banner:
        # Keep the cloth unlettered until a readable frame is available.
        for a in (2.69,4.267):
            post(a-.045,a+.045,.093,steel)
            r.rod(x,z,h+a,x,z+.841,h+a,.019,black,6)
        r.box(x,z+.465,h+3.478,.019,.689,1.577,'~205093')
        for v in (.13,.8):
            r.box(x,z+v,h+3.478,.024,.013,1.574,'~163967')


def _phone(r,x,z,h):
    # Type is an illustrative campus blue-light pole. The specific on-site
    # revision and orientation are unconfirmed. No keypad or invented label.
    # https://www.police.psu.edu/blue-light-emergency-telephones
    r.box(x,z,h+.018,.354,.35,.226,'a39d90')
    r.box(x,z,h+1.153,.204,.181,2.185,'^1b3547')
    r.box(x,z-.099,h+1.25,.163,.029,.296,'^afb9ba')
    for k in range(4):
        r.box(x,z-.115,h+1.284+.016*k,.09,.007,.006,'1a2930')
    r.rod(x,z-.112,h+1.188,x,z-.129,h+1.188,.025,'be3f33',10)
    r.box(x,z,h+2.233,.227,.211,.074,'^173247')
    r.rod(x,z,h+2.252,x,z,h+2.407,.083,'!3786f9',10)
    r.rod(x,z,h+2.40,x,z,h+2.421,.092,'^132939',10)


def _grasses(r):
    # Bent blades use a single pair of quads and a shared deterministic seed.
    face=r.d.setdefault('faces',[]).append
    rng=Random(2570)
    for x,z,h in GRASSES:
        for j in range(28):
            a=2.399963*j
            u,v=cos(a),sin(a)
            reach=rng.uniform(.13,.44)
            height=.97-.75*reach+rng.uniform(-.09,.13)
            color=rng.choice(('8b9546','a8a557','71883d','69803d','81994a','b6ac69'))
            def span(d,y,w):
                return [[x+d*u+t*v,z+d*v-t*u,h-.118+y] for t in (-w,w)]
            b=span(reach*.39,0,.023)
            m=span(reach*.55,height*.69,.018)
            e=span(reach,height,.0016)
            for p,q in ((b,m),(m,e)):face([[*p,*q[::-1]],color])


def _drain(r):
    # The grate's parallel ribs are clipped to a small circular opening.
    x,z,h=-82.50,-9.94,-1.4506-.04
    r.rod(x,z,h-.025,x,z,h+.015,.282,'^50534e',20)
    r.rod(x,z,h+.014,x,z,h+.018,.248,'242e32',20)
    for j in range(-5,6):
        d=j*.042
        r.box(x+d,z,h+.021,.015,2*sqrt(.248**2-d*d),.009,'^666b65')


def _flag(r,x,z,h,number):
    h-=.04
    ink='163e6a'
    white='faf9f3'
    r.rod(x,z,h-.11,x,z,h+.043,.107,'^565e61',10)
    r.rod(x,z,h+.03,x,z,h+2.675,.036,'^707c80',8)
    r.box(x,z,h+2.49,.085,.465,.709,'^6c7677')
    # Two faces perpendicular to the bus path.
    for side in (-1,1):
        def line(y,w,d,t,fg,bg):
            r.sign(x+side*.046,z,h+y,w,d,t,fg,bg,side*pi/2)
        line(2.736,.448,.189,'CATA',white,ink)
        line(2.547,.448,.189,'BUS STOP',ink,white)
        line(2.380,.448,.145,str(number),white,ink)
        line(2.227,.448,.160,'WHITE LOOP',ink,white)


def _bench(r,x,z,h,w):
    # Horizontal silver slats, rounded side rails, clear of the walking line.
    for v in (-.365*w,.365*w):
        for u in (-.165,.165):
            r.box(x+v,z+u,h+.164,.054,.061,.58,'^646f72')
        r.box(x+v,z,h+.414,.059,.495,.057,'^6c7778')
        r.box(x+v,z+.196,h+.64,.048,.042,.506,'^626e71')
        r.rod(x+v,z-.192,h+.447,x+v,z-.192,h+.687,.023,'^939e9f',6)
        r.rod(x+v,z-.192,h+.687,x+v,z+.2,h+.687,.023,'^939e9f',6)
    for i in range(6):
        r.box(x,z-.203+.077*i,h+.46,w,.069,.036,'^b2babc')
    for i in range(4):
        r.box(x,z+.161,h+.594+.077*i,w,.031,.069,'^aeb9ba')


def _shelter(r,x,z,w,d,n,h):
    h-=.04
    dark='^263338'
    rail='^3f4e52'
    glass='=8fadb1'
    def box(u,v,y,W,D,H,c=dark):
        r.box(x+u,z+v,h+y,W,D,H,c)
    a,b=(w-.09)/2,(d-.09)/2
    # Single-layer glass avoids doubled darkening at the joints.
    def sheet(p,q):
        r.d.setdefault('faces',[]).append([[[x+u,z+v,h+y] for (u,v),y in
            [(p,.172),(q,.172),(q,2.224),(p,2.224)]],glass])
    box(0,0,2.354,w+.14,d+.14,.136)
    box(0,0,2.443,w+.037,d+.037,.056,rail)
    box(0,0,2.262,w,.105,.066,rail)
    for j in range(n+1):
        u=-a+2*a*j/n
        box(u,b,1.13,.062,.063,2.34)
        box(u,0,2.245,.045,d,.088)
        if j:sheet((u-2*a/n,b),(u,b))
    for y in (.147,1.011,2.197):
        box(0,b,y,w,.058,.049,rail)
    for q in (-a,a):
        sheet((q,-b),(q,b))
        for y in (.147,1.011,2.197):
            box(q,0,y,.059,d,.049,rail)
        for v in (-b,b):
            box(q,v,1.10,.081,.081,2.36)
            box(q,v,.022,.145,.145,.184,rail)
        box(q,0,1.194,.044,.044,2.11)
    for j in range(n//2):
        _bench(r,x-a+(j+.5)*4*a/n,z+b-.38,h,4*a/n-.34)


def _east_details(r):
    # Fittings in the approach and the area beyond the shelter are placed
    # by their order in the 1:16 and 2:22 tour frames, subject to the OPP
    # path edge, planting boundary and bench bay. Individual ties estimated.
    for x,z,h in ((-180,-8.5,-3.0962),(-186,-8,-3.2248)):
        h-=.04
        for v,R,c in ((.011,.352,'^414546'),(.019,.313,'^686862'),(.023,.267,'^595e5c')):
            r.rod(x,z,h-.052,x,z,h+v,R,c,20)
        for j in range(-4,5):
            dx=j*.055
            r.box(x+dx,z,h+.025,.009,2*sqrt(.264**2-dx**2),.006,'^444948')
    r.box(-190,-9.38,-3.365,.712,.51,.039,'^393e3c')
    for j in range(12):
        r.box(-190.33+.06*j,-9.38,-3.34,.025,.496,.021,'^707470')
    x,z,h=-183.86,-19.6,-3.19
    yellow='^e5bb34'
    for a,b,R in ((-.084,.13,.165),(.09,.566,.115),(.532,.629,.157),(.62,.725,.122),(.719,.794,.079),(.785,.83,.034)):
        r.rod(x,z,h+a,x,z,h+b,R,yellow,10)
    r.rod(x-.186,z,h+.40,x+.186,z,h+.40,.061,yellow,10)
    r.rod(x,z,h+.414,x,z-.17,h+.414,.085,yellow,10)
    for q in (-1,1):
        r.rod(x+.18*q,z,h+.40,x+.201*q,z,h+.40,.072,yellow,8)
    _bench(r,-267,-5,-4.658,1.94)
    x,z,h=-275,-5,-4.87
    r.box(x,z,h+.25,2.437,.434,.831,'*884c40')
    r.box(x,z,h+.665,2.49,.469,.071,':e3dcd0')
    r.box(x,z,h+1.016,2.39,.34,.637,'19375b')
    r.box(x,z,h+1.387,2.51,.426,.113,':e8e7dd')
    r.sign(x,z-.173,h+1.016,2.293,.284,'East Residence Halls','f6f6ef','19375b',pi)


def route(r):
    """Append a fixed-size survey walk and non-colliding decorative objects."""
    r.d['routeStops']=[list(row) for row in STOPS]
    for args in POLES:_lamp(r,*args)
    for args in PHONES:_phone(r,*args)
    for args in FLAGS:_flag(r,*args)
    for args in SHELTERS:_shelter(r,*args)
    _east_details(r)
    _drain(r)
    # Reuse the shop's slatted basket geometry. It normally adds a local
    # room collider. Keep this separate inventory entirely visual instead.
    from creamery_furniture import basket
    class Visual:
        def __init__(self,room):
            self.d=room.d
            self.box,self.rod=room.box,room.rod
        def block(self,*args):pass
    basket(Visual(r),-81.,-6.67,-1.3088-.088)
    _grasses(r)
    r.d.setdefault('parts',{})['Curtin Road']=[len(r.d[k]) for k in ('boxes','rods','faces')]


if __name__=='__main__':
    import json
    print(json.dumps(STOPS,separators=(',',':')))
