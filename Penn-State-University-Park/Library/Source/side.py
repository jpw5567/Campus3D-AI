"""Berkey café window return and west entrance. Shop coordinates in metres.

Two user photographs, IKM 8/13, Spiral View's corner, the 2023 patio
photograph and the visitor panorama guide the assembly. The footprint
locates the outer pier. Glass setback, sign lettering, roof height and
doorway positions remain estimates. No reference images are embedded.
"""
from math import pi, sin, cos
from creamery_shell import Frame, cylinder
from creamery_front import post

BRICK='*904537'
LIME=':d2c1a7'
CAP=':e4d7bd'
AL='^aab0b0'
EDGE='^caced0'
SHADOW='^5d625f'
CHAR='363c41'
GLASS='%668992'
MILK='fffdf5'
DECK='^646763'
MID='^787c79'
LAMP='!fff6d5'

def panel(f,pts,c,b):
    f.r.d['faces'].append([[[*f.pt(u,b),y] for u,y in pts],c])

def stripe(f,start,end,y=2.237):
    """Two staggered rows of the white glass pattern, with an open field for the name."""
    n=max(2,round((end-start)/.068))
    for i in range(n):
        x=start+(i+.5)*(end-start)/n
        h=y+(.032 if i%2 else -.032)
        w=.031
        panel(f,[(x-w,h+.031),(x+w,h+.031),(x+w,h-.015),(x-w,h-.015)],'eeeeda',.026)
        panel(f,[(x-w,h-.014),(x+w,h-.014),(x+.002,h-.039),(x-.002,h-.039)],'eeeeda',.026)

def curtain(f,w,logo,side):
    # On both elevations four lights end at a substantial double corner post.
    # A painted lower spandrel and a sloped stone sill sit below the counter.
    c=w/2
    f.box(c,0,.064,w,.171,.13,LIME)
    panelpts=[[*f.pt(u,b),h] for u,b,h in [(0,.078,.14),(0,.151,.009),(w,.151,.009),(w,.078,.14)]]
    f.r.d['faces'].append([panelpts,'e1d0ab'])
    f.box(c,0,.513,w,.048,.745,'9aaaa8')
    f.box(c,.026,.518,w-.034,.013,.629,'a8b8b7')
    f.box(c,0,3.522,w,.031,5.287,GLASS)
    # Glazing pockets and exposed pressure caps. Three darker horizontal
    # blades on the upper glass project in front of the vertical mullions.
    for i in range(5):
        u=w*i/4
        f.box(u,-.018,3.129,.061,.136,6.068,SHADOW)
        f.box(u,.047,3.125,.047,.03,6.075,AL)
        f.box(u,-.084,3.12,.054,.026,6.051,AL)
    for y,h in ((.149,.054),(.20,.024),(.907,.048),(2.05,.047),(2.83,.056),
                (3.03,.063),(3.851,.06),(4.477,.061),(5.046,.054),(5.626,.059),(6.09,.067)):
        f.box(c,-.013,y,w,.134,h,SHADOW)
        f.box(c,.055,y,w,.021,h*.78,AL)
        f.box(c,-.077,y,w,.021,h*.87,AL)
        if 4.4<y<5.7:
            f.box(c,.12,y,w,.21,.036,MID)
            f.box(c,.222,y,w,.034,.055,'^626965')
    f.box(c,-.016,2.933,w,.135,.148,'^687675')
    f.box(c,-.011,2.856,w,.136,.022,EDGE)
    f.box(c,-.178,6.136,w,.026,.024,CHAR)
    # Wordmark occupies the third pane on the patio, the second on Curtin.
    unit=w/4
    a=unit*logo
    for i in range(4):
        if i!=logo:stripe(f,i*unit+.041,(i+1)*unit-.041)
    f.sign(a+unit/2,.034,2.237,unit-.092,.159,'BERKEY CREAMERY',MILK,'405051')
    from pennants import hang
    i=len(f.r.d['signs'])
    hang(f,w,side)
    f.r.d.setdefault('pennantLabels',[]).append([i,len(f.r.d['signs'])])

def masonry(r,x,z,w,d):
    # Limestone coursing at kick height, projecting beveled cap, brick above.
    r.box(x,z,3.663,w,d,5.554,BRICK)
    r.box(x,z,.403,w+.05,d+.05,.841,LIME)
    r.box(x,z,.851,w+.109,d+.109,.126,CAP)
    r.box(x,z,.919,w+.042,d+.042,.021,'c6ae93')
    r.block(x,z,1.583,w+.069,d+.069,3.25)
    for h in (.206,.406,.606,.797):
        r.box(x,z,h,w+.053,d+.053,.009,'ad9c83')
    for s in (-1,1):
        for j in range(4):
            r.box(x+s*(w/2+.027),z+(.088 if j%2 else -.088),.106+j*.197,.005,.011,.187,'ae9c87')
            r.box(x+(.088 if j%2 else -.088),z+s*(d/2+.027),.106+j*.197,.011,.005,.187,'ae9c87')
    for h in (3.334,3.654,6.195):
        r.box(x,z,h,w+.028,d+.028,.054,'*783d32')

def pair(f,w,side=False):
    # Doors stay shut. A projecting face, clear transom and dark perimeter
    # reveal separate the aluminum frames from the surrounding pale block.
    r=f.r
    f.box(w/2,-.08,1.616,w,.098,3.235,'283135')
    f.box(w/2,-.004,2.736,w-.047,.045,.767,'=536467')
    leaf=min(.911,(w-.076)/2)
    for j in (-1,1):
        u=w/2+(w/2-.032)*j
        f.box(u,0,1.618,.064,.129,3.236,AL)
        v=w/2+leaf*j/2
        f.box(v,.049,1.173,leaf-.009,.097,2.321,AL)
        f.box(v,.102,1.208,leaf-.14,.018,2.027,CHAR)
        f.box(v,.118,1.205,leaf-.161,.018,2.004,'=4e595b')
        f.box(v,.131,1.019,leaf-.114,.061,.077,AL)
        f.box(v,.119,.182,leaf-.067,.048,.052,EDGE)
        f.box(v,.108,2.328,.393,.029,.043,SHADOW)
        q=w/2+j*.093
        f.tube(q,.206,1.199,.019,1.686,EDGE,9)
        for h in (.436,1.961):
            r.rod(*f.pt(q,.096),h,*f.pt(q,.208),h,.016,AL,7)
        if not side:
            f.sign(v,.133,1.392,.622,.081,'CLASSROOM ENTRANCE',MILK,'364146')
            for k in range(3):f.box(v,.136,1.302-.041*k,.329+.053*(k%2),.008,.012,'d9d6cb')
    for h in (.032,2.348,3.135):f.box(w/2,0,h,w,.152,.072,AL)
    f.box(w/2,.088,.012,w,.279,.023,SHADOW)
    if side:stripe(f,.04,w-.04,2.584)
    f.guard(w,b=.111)

def tower(r):
    # A left turn from the patio reaches the classroom pair. The second
    # opening is around the brick pier, parallel to the café's side glass.
    r.box(26.946,15.302,8.423,2.381,7.317,17.38,LIME)
    r.block(27.355,14.957,1.774,1.56,6.628,3.641)
    for h in (1.142,3.696,7.955,11.938,15.978,17.132):
        r.box(28.15,15.303,h,.117,7.345,.067,'e2cfb4')
    for y,txt,w in [(2.761,'RODNEY A. ERICKSON',3.263),(2.462,'FOOD SCIENCE BUILDING',3.711)]:
        r.sign(28.159,14.686,y,w,.318,txt,'272524','d7c8af',pi/2)
    r.box(26.72,11.608,3.093,3.317,.164,6.472,LIME)
    r.box(28.036,11.547,1.593,.194,.318,3.252,LIME,True)
    r.box(27.463,11.292,4.864,.231,.755,3.174,LIME)
    r.box(26.651,11.454,4.871,1.435,.221,3.31,BRICK)
    # Reveal, classroom doors, narrow sidelight and entry mat.
    r.box(25.632,10.956,1.6,.742,.997,3.254,LIME,True)
    r.box(25.632,10.956,4.804,.742,.997,3.17,BRICK)
    pair(Frame(r,27.955,11.46,pi),1.952)
    r.box(26.979,10.947,.012,1.914,1.135,.022,'~262729')
    for j in range(13):r.box(26.979,10.485+.076*j,.025,1.845,.019,.005,'~353639')
    from patio_door import build as west_entry
    west_entry(r)
    r.box(25.37,9.41,4.775,.181,2.102,3.23,LIME)
    # Directory and downturned sconce in the pale return, per the corner photo.
    f=Frame(r,26.016,10.967,pi/2)
    f.box(0,0,1.677,.519,.048,.437,'161b1d')
    f.sign(0,.027,1.762,.447,.071,'Department of Food Science',MILK,'161b1d')
    for j in range(5):f.box(0,.029,1.686-j*.038,.269+.065*(j%2),.006,.009,'d7d9cf')
    f.box(0,.026,2.186,.332,.06,.196,MID)
    for u in (-.147,.147):
        r.rod(*f.pt(u,.039),2.267,*f.pt(u,.134),2.066,.018,MID,5)
    f.box(0,.087,2.096,.312,.097,.053,SHADOW)
    f.box(0,.09,2.065,.28,.083,.01,LAMP)


def pendant(r,x,z):
    post(r,x,z,3.072,3.347,.012,EDGE,8)
    post(r,x,z,3.314,3.355,.064,MID,10)
    post(r,x,z,3.056,3.098,.058,AL,12)
    post(r,x,z,2.907,3.061,.086,AL,12)
    post(r,x,z,2.898,2.929,.089,SHADOW,12)
    post(r,x,z,2.886,2.902,.087,EDGE,12)
    post(r,x,z,2.881,2.886,.068,LAMP,12)
    r.d['guards'].append([x-.091,z,x+.091,z,2.88,3.37])

def canopy(r):
    # Corner overlaps the existing street canopy only at its edge, z=2.28.
    # A slim slot between the glazing and the cantilever lets daylight in.
    r.box(27.732,6.91,3.52,2.456,9.26,.072,'^888983')
    for j in range(20):
        r.box(26.56+j*.123,6.91,3.482,.009,9.25,.012,CHAR)
    for x in (26.498,28.898):
        r.box(x,6.91,3.462,.073,9.28,.243,MID)
        for h in (3.343,3.574):r.box(x,6.91,h,.132,9.28,.019,AL)
        r.box(x+.069,6.91,3.565,.023,9.275,.047,'^26729a')
    r.box(27.71,11.511,3.46,2.448,.095,.238,MID)
    for h in (3.657,3.718,3.782):
        r.rod(28.795,-1.22,h,28.795,11.476,h,.013,AL,7)
        r.rod(28.241,-1.22,h,28.795,-1.22,h,.013,AL,7)
    for z in (.171,1.18,2.336,3.46,4.783,6.09,7.37,8.72,9.701,10.67,11.47):
        # Narrow web, flanged steel framing, paired diagonal braces.
        a=26.493
        r.box(27.701,z,3.413,2.404,.067,.161,MID)
        r.box(27.702,z,3.336,2.405,.104,.019,AL)
        for side in (-1,1):
            r.rod(27.737,z,3.353,27.737+side*1.057,z,3.483,.021,MID,6)
            r.rod(a+.161,z+side*.041,3.396,a+.161,z+side*.061,3.396,.014,SHADOW,7)
        r.box(27.713,z,3.431,.06,.075,.085,SHADOW)
        r.box(28.77,z,3.668,.06,.066,.234,SHADOW)
        if z in (1.18,3.46,6.09,8.72,10.67):
            pendant(r,27.96,z)
        if z in (1.18,4.783,8.72,10.67):
            r.box(27.604,z,6.956,.107,.129,.129,SHADOW)
            r.rod(28.786,z,3.641,27.641,z,6.954,.015,EDGE,8)
            r.rod(28.78,z,3.654,28.696,z,3.907,.031,AL,8)
            r.rod(28.343,z,4.91,28.29,z,5.07,.026,AL,8)
    # Diagonal corner strut and paired lamp lines.
    r.rod(28.786,-1.21,3.637,27.57,.007,6.943,.017,EDGE,8)
    r.box(28.774,-1.223,3.679,.124,.134,.214,SHADOW)
    r.box(26.496,1.143,3.423,.125,2.303,.166,MID)
    for i in range(22):
        r.box(23.5,-1.16+i*.148,3.436,6.41,.008,.012,SHADOW)

def facade(r):
    # Return around the final bay. The previous shop window ends at x=20.01.
    # Keep the brick posts detached from both sides of the corner glazing.
    masonry(r,27.048,.524,1.033,1.049)
    masonry(r,27.087,8.922,.953,.949)
    masonry(r,19.897,.427,.788,.863)
    # A short window turns from the recessed glass back to the face of the pier.
    r.box(20.021,1.564,3.094,.026,1.412,6.135,GLASS)
    r.block(20.021,1.565,1.587,.125,1.448,3.193)
    r.box(20.021,1.571,.522,.072,1.423,.745,'a1b4b1')
    r.box(20.021,1.571,.078,.195,1.423,.165,LIME)
    for h in (.155,.907,2.05,2.83,3.03,3.851,4.477,5.046,5.626,6.09):
        r.box(20.021,1.568,h,.102,1.433,.057,AL)
    stripe(Frame(r,20.054,2.28,pi/2),0,1.41)
    # Two actual elevations, four lower lights in each including the name pane.
    curtain(Frame(r,25.29,2.28,pi),5.27,1,False)
    curtain(Frame(r,25.29,8.398,pi/2),6.118,2,True)
    r.box(25.29,2.28,3.073,.148,.151,6.143,AL)
    r.box(25.359,2.209,3.093,.032,.032,6.086,EDGE)
    cylinder(r,25.123,2.45,3.078,.083,6.156,'^7a8083')
    # Pale cantilever soffit above the corner, narrow brick soldier course
    # under both office façades and two pairs of recessed downlights.
    r.box(23.935,1.104,6.293,7.274,2.383,.278,'b9c3c2')
    r.box(26.427,6.927,6.294,2.289,9.335,.278,'b9c3c2')
    r.box(23.816,.027,6.283,7.551,.204,.206,BRICK)
    r.box(27.53,5.992,6.277,.211,11.674,.202,BRICK)
    for x,z in [(22.128,1.176),(25.131,1.176),(26.477,3.997),(26.477,7.564)]:
        for y,q,col in [(6.144,.119,AL),(6.129,.102,CHAR),(6.122,.072,'e8e8df')]:
            cylinder(r,x,z,y,q,.014,col,12)
    for z in (2.349,5.792,8.472):
        r.box(26.411,z,6.151,2.122,.014,.008,'a3aeaf')
    tower(r)
    canopy(r)
