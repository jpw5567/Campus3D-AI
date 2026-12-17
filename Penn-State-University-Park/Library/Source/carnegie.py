"""Carnegie Building, OPP 984. X follows the front from left to right.
Y faces the Mall. H uses the Old Main datum, including across the bridge.
The partly hidden rear and bridge elevations are simplified interpretations.
"""
from kit import Kit,pi,sin,cos
from pathlib import Path
import json
src=Path(__file__).resolve().parent
cream='e9dbbf Stone';white='f3e9d6 Trim';shade='ae9c83 Band'
brick='ebdabe Brick';low='c6b8a4 Brick';foot='b0a696 Concrete'
iron='21262b Iron';black='151e23 Iron';glaze='57707d Glass'
bronze='ae8245 Brass';blue='485763 Steel';bronzed='62523c Bronze'
parts={}
def start(s):
    global g
    g=Kit(s);parts[s]=g.groups
def b(m,x,y,h,w,d,t,r=0):
    g.group(m);g.box(x,y,h,w,d,t,r)
def rod(m,p,q,r,n=6):
    g.group(m);g.rod(p,q,r,n)
def cyl(m,x,y,h,r,t,r2=None,n=18):
    g.group(m);g.cyl(x,y,h,r,t,n,r2)
def turn(a):
    c,s=round(cos(a)),round(sin(a))
    for vs,fs in g.groups.values():
        for j,(x,y,z) in enumerate(vs):vs[j]=(c*x-s*y,s*x+c*y,z)
def arc(m,x,y,z,rx,rz,r,start=0,end=2*pi,N=16):
    def pt(i):
        a=start+(end-start)*i/N
        return (x+rx*cos(a),y,z+rz*sin(a))
    for i in range(N):rod(m,pt(i),pt(i+1),r,5)
def garland(x,y):
    z=10.114
    b(cream,x,y+.058,z,2.36,.17,.817)
    b(white,x,y+.184,z+.432,2.631,.337,.095,.009)
    b(cream,x,y+.156,z+.34,2.51,.219,.088)
    for s in [-1,1]:
        u=x+s*1.007
        b(white,u,y+.156,z,.345,.213,.826,.024)
        b(shade,u,y+.258,z,.281,.043,.595)
        b(cream,u,y+.291,z,.216,.064,.514,.019)
        b(white,u,y+.128,z-.456,.417,.26,.135,.022)
        for j in range(11):
            t=j/10
            cyl(white,x+s*(.221+.614*t),y+.187,z+.212-.128*sin(pi*t),.045+.032*sin(pi*t),.092+.049*sin(pi*t),n=6)
    rod(cream,(x,y+.135,z),(x,y+.23,z),.234,20)
    arc(white,x,y+.24,z,.221,.221,.04)
    arc(shade,x,y+.239,z,.16,.16,.015)
def sash(x,y,upper,fancy=False,w=2.411):
    z,h=(10.595,3.031) if upper else (5.777,2.903)
    if fancy and upper:garland(x,y)
    # The sash is inset in a real opening with different centre and side lights.
    for t in [-1,1]:
        b(shade,x+t*(w/2+.031),y-.089,z+h*.5,.069,.29,h)
    b(black,x,y-.241,z+h/2,w,.118,h)
    for j,(a,c) in enumerate([(-.5,-.237),(-.237,.237),(.237,.5)]):
        u=x+(a+c)*w/2;l=(c-a)*w-.089
        for q,p in ([(0,.689),(.689,1)] if j==1 else [(0,.382),(.382,.689),(.689,1)]):
            b(glaze,u,y-.169,z+h*(q+p)/2,l,.049,h*(p-q)-.076)
        if j!=1:b(iron,u,y-.114,z+h*.382,l+.03,.085,.065)
    for u in [-.482,-.237,.237,.482]:b(iron,x+w*u,y-.105,z+h/2,.094,.143,h)
    for t in [.013,.689,.984]:b(iron,x,y-.102,z+h*t,w,.145,.096)
    b(cream,x,y+.017,z-.038,w+.204,.384,.104,.014)
    b(cream,x,y+.024,z+h+.121,w+.237,.164,.244)
    b(white,x,y+.092,z+h+.129,.351,.172,.352,.014)
    for t in [-1,1]:
        b(white,x+t*(w/2-.103),y+.048,z+h+.145,.401,.183,.274)
def course(x,y,w,main=False):
    # Restrict inward projection to the parapet edge. Low relief on the dentils.
    for h,d,t,m in [(13.984,.211,.131,cream),(14.146,.263,.133,white),(14.282,.334,.11,cream),
            (14.707,.267,.741,cream),(15.129,.429,.122,white),(15.383,.54,.113,cream),
            (15.529,.736,.178,white),(15.68,.807,.161,cream),(15.821,.944,.087,white),(15.975,1.005,.235,cream)]:
        b(m,x,y-.089,h+(0 if main else -.006),w+d*.872,d+.208,t)
    n=max(1,int(w/.275))
    for j in range(n):b(cream,x-w/2+(j+.5)*w/n,y+.188,15.263,.141,.235,.176)
def section(x,y,w,centers,fancy=False,basement=False,lowdoor=None,door=False,bridge=False):
    # Backing and pilasters. The full-height backing stays behind the glazing.
    b(brick,x,y-.795,10.14,w,.73,10.79)
    b(low,x,y-.776,3.056,w,.842,4.405)
    b(cream,x,y-.582,15.68,w,1.142,.708)
    for z,h,m in [(5.532,.446,cream),(7.214,2.97,brick),(9.619,1.885,brick),(12.1,3.07,brick),(13.893,.527,brick)]:
        if h in (2.97,3.07) or (z==9.619 and door):
            a=x-w/2
            for u in centers:
                half=1.21 if not (u==lowdoor and bridge and z<10) else 1.16
                if u-half>a:b(m,(a+u-half)/2,y-.227,z,u-half-a,.458,h)
                a=u+half
            if a<x+w/2:b(m,(a+x+w/2)/2,y-.227,z,x+w/2-a,.458,h)
        else:b(m,x,y-.227,z,w,.458,h)
    # Foundation panels, paired basement windows and the Pollock-side exit.
    b(low,x,y-.256,3.115,w,.456,4.345)
    for u in centers:
        isDoor=abs(u-(lowdoor if lowdoor is not None else 1000))<.01
        if not isDoor or not bridge:sash(u,y,False,fancy)
        else:secondary(u,y,5.54)
        sash(u,y,True,fancy)
        if basement and not isDoor and not fancy:
            for s in [-1,1]:
                a=u+s*.728
                b(black,a,y+.006,3.556,.949,.115,1.725)
                for i in range(2):
                    for j in range(4):b(glaze,a+.39*(i-.5),y+.064,3.556+(j-1.5)*.381,.331,.03,.342)
                b(cream,a,y+.013,2.687,1.068,.18,.111)
        if isDoor and not bridge:secondary(u,y,2.615 if y>18 else 2.27)
    for h,t,d,m in [(4.95,.254,.122,shade),(5.099,.171,.292,cream),(5.26,.228,.255,cream),(5.464,.169,.193,white)]:
        b(m,x,y+d*.27,h,w+.039,d,t)
    for s in [-1,1]:
        u=x+s*(w/2-.383)
        for i in range(16):b(brick,u,y+.033,5.82+i*.51,.745,.178,.49)
    course(x,y,w)
def secondary(x,y,base):
    b(black,x,y+.04,base+1.222,1.957,.254,2.485)
    for s in [-1,1]:
        u=x+s*.449
        b(blue,u,y+.181,base+1.192,.872,.115,2.38)
        b(cream,x+1.051*s,y+.1,base+1.238,.162,.39,2.517,.008)
        for i in [-1,1]:
            for j in range(4):b(glaze,u+i*.175,y+.256,base+.758+j*.397,.297,.062,.347)
        b(iron,x+s*.079,y+.298,base+1.161,.05,.094,.298)
    b(cream,x,y+.108,base+2.545,2.311,.44,.161,.015)
    cyl('5d888b Copper',x,y+.237,base+2.811,.141,.339,.117,8)
    cyl('394b51 Zinc',x,y+.237,base+3.045,.193,.151,.045,8)
    b(iron,x-1.298,y+.102,base+3.018,1.621,.19,.365)
def entrance():
    x=.12;y=20.956
    # The plane of the door and fanlight is behind the stone face.
    b(brick,x,y-1.642,10.72,10.34,1.044,10.6)
    b(foot,x,y-.684,3.166,10.34,1.364,4.401)
    b(brick,x,y-.883,12.6,10.34,.915,5.813)
    for s in [-1,1]:b(brick,x+s*3.27,y-.248,12.09,3.734,.419,3.45)
    for s in [-1,1]:
        b(brick,x+s*3.224,y-.655,7.525,3.87,1.226,4.414)
        b(cream,x+s*3.626,y-.017,5.267,3.014,.319,.297)
    b(black,x,y-.319,7.392,2.627,.331,4.123)
    for s in [-1,1]:
        u=x+.594*s
        b(iron,u,y-.131,6.642,1.163,.118,2.516,.01)
        for z,h in [(5.89,.79),(6.694,.578),(7.352,.578)]:
            b(black,u,y-.052,z,.722,.085,h)
            b('273339 Glass' if z>6.3 else iron,u,y-.002,z,.576,.045,h-.122)
            for j in [-1,1]:
                b(iron,u+.354*j,y+.017,z,.047,.05,h+.02)
                b(iron,u,y+.017,z+j*(h-.027)*.5,.713,.05,.037)
        b(bronzed,x+.117*s,y+.025,6.597,.098,.071,.491)
        rod(bronze,(x+.117*s,y+.12,6.457),(x+.117*s,y+.12,6.755),.025,10)
        for z in (6.457,6.755):rod(bronze,(x+.117*s,y+.057,z),(x+.117*s,y+.118,z),.024,8)
        for z in (5.731,6.71,7.645):cyl(bronzed,x+1.163*s,y-.058,z,.023,.138,n=7)
        b(black,x+1.219*s,y-.069,7.328,.096,.157,3.96)
        b(white,x+1.371*s,y-.046,7.341,.214,.423,3.96,.012)
        b(cream,x+1.598*s,y+.044,7.337,.27,.414,3.972,.018)
        b(white,x+1.595*s,y+.262,7.29,.171,.052,3.69)
        for z in (5.784,6.604,7.424,8.244,9.064):arc(shade,x+1.372*s,y+.17,z,.045,.045,.017,N=9)
        b(cream,x+1.633*s,y+.161,9.481,.349,.533,.872,.03)
        b(white,x+1.633*s,y+.393,9.717,.427,.309,.315,.016)
        for dz in [0,.724]:b(white,x+1.633*s,y+.265,9.105+dz,.421,.427,.118,.013)
    b(iron,x,y-.007,8.033,2.491,.147,.298)
    b(glaze,x,y-.141,8.721,2.419,.073,1.071)
    for j in range(10):
        for i in range(15-(j%2)):
            u=x+(i-7+.5*(j%2))*.156
            arc(iron,u,y-.013,8.192+.101*j,.079,.074,.009,0,pi,6)
    b(iron,x,y,9.245,2.542,.167,.104)
    b(cream,x,y+.039,9.562,2.899,.415,.523)
    for j in range(4):arc(shade,x+(j-1.5)*.836,y+.257,9.383,.046,.046,.016,N=10)
    for z,w,d,t in [(9.842,3.731,.47,.094),(9.971,3.829,.639,.117),(10.104,4.027,.801,.133),(10.25,4.171,.927,.178)]:
        b(white,x,y+.14,z,w,d,t,.018)
    for i in range(27):b(cream,x+(i-13)*.115,y+.316,9.921,.075,.135,.103)
    # Pendant lantern and short crook.
    rod(iron,(x,y+.015,9.26),(x,y+.371,9.26),.022)
    rod(iron,(x,y+.371,9.26),(x,y+.371,9.065),.022)
    cyl(iron,x,y+.371,9.025,.241,.182,.052,6)
    cyl('aec3c4 Globe',x,y+.371,8.717,.15,.431,.203,6)
    for j in range(6):
        t=j*pi/3
        rod(iron,(x+.154*cos(t),y+.371+.154*sin(t),8.48),(x+.207*cos(t),y+.371+.207*sin(t),8.929),.013)
    cyl(iron,x,y+.371,8.462,.078,.105,.184,6)
    sash(x,y-.011,True,False,2.78)
    for s in [-1,1]:
        for d in (2.617,4.238):
            u=x+s*d;v=y+.338
            b(white,u,v,5.604,1.394,1.391,.493,.022)
            for z,r,t,rt in [(5.9,.723,.129,.711),(6.014,.666,.103,.626),(6.106,.599,.065,.562),
                            (13.927,.531,.088,.557),(14.008,.574,.066,.564),(14.151,.553,.222,.676),
                            (14.291,.69,.082,.711)]:
                cyl(cream,u,v,z,r,t,rt,28)
            for i in range(12):
                z=6.132+.646*i
                cyl('eee2ca Stone' if i%4==0 else cream,u,v,z+.322,.579-.006*i,.644,.573-.006*i,28)
            for j in range(22):
                a=j*pi/11
                cyl(white,u+.603*cos(a),v+.603*sin(a),14.152,.061,.131,.043,7)
            b(white,u,v,14.392,1.504,1.507,.165,.019)
    b(cream,x,y-.121,15.224,10.527,2.553,1.66)
    course(x,y+1.062,10.518,True)
    b(white,x,y+1.172,14.724,10.452,.126,.691)
def rear():
    # University property inventory, 1951 plan and 1952 finished wing view.
    # Three upper bays above a single entrance with two lamps.
    y=20.944
    section(.08,y,20.497,[-3.95,.08,4.11])
    for x in (-3.95,4.11):
        b(black,x,y+.019,3.671,1.061,.123,1.55)
        for i in range(2):
            for j in range(4):b(glaze,x+(i-.5)*.438,y+.104,3.678+(j-1.5)*.352,.402,.049,.317)
        b(cream,x,y+.113,2.867,1.198,.21,.066)
    for s in [-1,1]:
        x=.08+1.659*s
        b(iron,x,y+.245,4.648,.302,.327,.486,.025)
        b('fbe7bd Globe',x,y+.393,4.648,.241,.071,.398)
        cyl(black,x,y+.22,4.953,.263,.176,.052,6)
        b(cream,.08+s*.787,y+.125,3.77,.217,.35,2.423,.012)
    b(cream,.08,y+.17,4.956,1.947,.409,.189)
    b(iron,.08,y+.063,3.728,1.389,.141,2.257)
    b(glaze,.08,y+.14,4.039,1.053,.061,1.368)
    b(bronze,-.43,y+.199,3.711,.071,.059,.354)
    for s in [-1,1]:
        u=.08+s*12.797
        section(u,16.023,5.224,[u],True)
        for t in [-1,1]:
            b(iron,u+t*.669,16.036,3.583,.894,.132,1.604)
            b(glaze,u+t*.669,16.107,3.583,.718,.034,1.421)
    turn(pi)
    for s in [-1,1]:
        start('25  Rear return '+str(s))
        section(s*18.48,10.237-.08*s,5.03,[s*18.48],False,True)
        turn(-s*pi/2)
def furniture():
    # Street lamps at either side of the stone entrance in the 2019 photograph.
    from gradecheck import dem,ob
    def ground(x,y):return dem(8.526932-.6993588*x+.7147708*y,169.636105-.7147708*x-.6993588*y)-ob+.054
    for s in [-1,1]:
        x=.12+s*5.677;y=24.637;z=ground(x,y)
        cyl(iron,x,y,z+.366,.159,.797,.112)
        cyl(iron,x,y,z+2.185,.101,3.198,.062)
        for h in [.12,.418,.76,2.962,3.66]:cyl(black,x,y,z+h,.146 if h<1 else .102,.067,n=10)
        arc(iron,x,y+.376,z+3.765,.368,.452,.049,0,pi)
        arc(iron,x,y+.364,z+3.806,.15,.146,.018,0,1.5*pi)
        cyl(iron,x,y+.752,z+3.68,.24,.241,.091,16)
        cyl('e6e3ca Globe',x,y+.752,z+3.433,.127,.217,.184,12)
        cyl(iron,x,y+.752,z+3.562,.247,.061)
    z=ground(-11.1,24.878)
    b(foot,-11.1,24.878,z+.31,3.693,.742,.829,.045)
    b(cream,-11.1,24.878,z+.753,3.817,.813,.117,.016)
    b('303c4d Enamel',-11.1,25.252,z+.407,3.286,.022,.506)
    for x in [6.791,7.493]:
        z=ground(x,25.662)
        cyl(iron if x<7 else '415c62 Zinc',x,25.662,z+.471,.326,1.025,.293,12)
        cyl(black,x,25.662,z+.979,.344,.068,None,12)
        cyl(iron,x,25.662,z+1.127,.321,.071,.228,12)
        for t in range(12):
            a=t*pi/6
            cyl(black,x+.292*cos(a),25.662+.292*sin(a),z+.638,.014,.99,None,5)
def assemble():
    start('20  Mall windows')
    for s in (-1,1):
        u=.12+9.799*s
        section(u,20.345,9.239,[u-1.971,u+1.971],True)
        b(brick,.12+5.12*s,20.646,10.153,.23,.67,9.941)
    start('21  Portico and doors');entrance()
    for s in (-1,1):
        start('22  Pollock Road' if s<0 else '23  Raised entrance')
        # At X negative, local U is -Y. Pollock lower door faces the road
        # from the rear outer bay. Elevated door aligns with its own bridge.
        u0=.55*s;side=15.402
        section(u0,side,30.94,[(-12.25 if s<0 and j==-3 else 4.36 if s>0 and j==1 else u0+4.247*j) for j in range(-3,4)],False,True,
          -12.25 if s<0 else 4.36,bridge=s>0)
        section(-17.633*s,14.427,5.384,[-17.633*s],True)
        b(brick,-14.943*s,14.742,9.18,.23,1.37,12.83)
        turn(-s*pi/2)
    start('24  Rear');rear()
    start('29  Mall furniture');furniture()
    parts.update(__import__('carnegie_roof').make())
    parts.update(__import__('carnegie_site').make())
    for sectionName,groups in parts.items():
        groups.pop('Structure',None)
        print(sectionName,sum(len(f) for v,f in groups.values()))
    (src/'carnegie.json').write_text(json.dumps(parts,ensure_ascii=False,separators=(',',':')),encoding='utf8')
if __name__=='__main__':assemble()
