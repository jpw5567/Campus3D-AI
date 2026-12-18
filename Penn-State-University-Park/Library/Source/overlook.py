"""Upper gallery as seen from the café. Dimensions inferred from two reverse photos.
Only the visible bay and shallow space behind its windows are modeled.
"""
from math import sqrt
from creamery_shell import link,cylinder
def build(r):
    chalk='f2f1ea'
    white='fcfaf4'
    dark='282a2f'
    bright='^b8b9b4'
    def rim(z,d=0):return (9.8+1.77*(1-((z-6.39)/4.11)**2)+d,z)
    # Two straight sides of the recess return to the existing low ceiling.
    def slab(a,b,y,c,x=9.744,offset=-.012):
        p,q=rim(a,offset),rim(b,offset)
        r.d['faces'].append([[[x,a,y],[x,b,y],[*q,y],[*p,y]],c])
    def trim(a,b,y,h,d,offset,c):
        # Shell bands share their corner vertices, including the joint
        # between the painted face and the dark reveal.
        if y>3.313:
            p,q=rim(a,offset+d/2),rim(b,offset+d/2)
            P,Q=rim(a,offset-d/2),rim(b,offset-d/2)
            lo,hi=y-h/2,y+h/2
            def band(u,v,L,H):r.d['faces'].append([[[*u,L],[*u,H],[*v,H],[*v,L]],c])
            band(p,q,lo,hi)
            band(Q,P,lo,hi)
            for H in (lo,hi):r.d['faces'].append([[[*p,H],[*q,H],[*Q,H],[*P,H]],c])
            if abs(a-3.39)<.0001 or abs(a-6.35)<.0001 or abs(a-7.346)<.0001 or abs(a-5.98)<.0001:band(P,p,lo,hi)
            if abs(b-3.39)<.0001 or abs(b-6.35)<.0001 or abs(b-7.346)<.0001 or abs(b-5.98)<.0001:band(q,Q,lo,hi)
        else:link(r,rim(a,offset),rim(b,offset),y,h,d,c)
    def run(A,B):
        n=max(1,round((B-A)/.185))
        for j in range(n):yield (A+(B-A)*j/n,A+(B-A)*(j+1)/n)
    for A,B,glass in [(2.28,3.39,False),(3.39,4.61,True),(4.61,5.98,True),(5.98,6.35,False),(6.35,7.346,True),(7.346,10.5,False)]:
        for a,b in run(A,B):
            slab(a,b,3.313,white)
            trim(a,b,3.365,.106,.094,-.021,white)
            trim(a,b,3.435,.035,.097,-.025,'171b20')
            trim(a,b,3.931,.958,.115,-.052,chalk)
            trim(a,b,6.077,.194,.126,-.054,chalk)
            if not glass:
                trim(a,b,5.196,1.574,.115,-.052,chalk)
                if B<=3.39 or A>=7.346:trim(a,b,4.817,2.725,.071,.023,'f5f3ef')
            else:
                trim(a,b,4.406,.043,.194,-.085,white)
                trim(a,b,5.99,.038,.19,-.079,chalk)
        if not glass:continue
        # A flat sheet in each of three bays. Horizontal mullions meet at
        # the angled post instead of overlapping at each short wall chord.
        p,q=rim(A,-.109),rim(B,-.109)
        link(r,p,q,5.196,1.544,.015,'%75848b')
        for h in (4.453,4.961,5.462,5.951):
            link(r,p,q,h,.055,.093,dark)
            link(r,rim(A,-.061),rim(B,-.061),h+.006,.026,.028,bright)
        for z in ((A,B) if A!=4.61 else (B,)):
            x,_=rim(z,-.066)
            r.box(x,z,5.184,.123,.064,1.544,dark)
            r.box(x+.063,z,5.184,.027,.042,1.545,bright)
    # No vertical wall through the glazing. Keep the borrowed view short.
    r.box(7.86,6.39,3.729,3.88,8.221,.54,'827767')
    r.box(5.98,6.39,5.08,.12,8.219,2.17,'766e60')
    r.box(7.865,6.39,6.149,3.874,8.22,.066,'bebbb1')
    for z in (2.393,10.45):
        r.box(7.86,z,5.112,3.91,.12,2.16,'afa99c')
    for a,b in run(2.28,10.5):
        slab(a,b,4.004,'726553',9.779,-.081)
        slab(a,b,6.107,'b9b9ac',9.78,-.067)
    for i in range(7):
        z=2.403+i*1.228
        end=min(10.996,rim(z,-.096)[0])
        r.box((6.024+end)/2,z,6.086,end-6.024,.017,.018,'8a887d')
    for x in (6.7,7.94,9.19,10.43):
        start=2.444 if x<9.8 else 6.39-4.11*sqrt(1-(x-9.68)/1.77)
        r.box(x,(9.394+start)/2,6.082,.018,9.394-start,.021,'8a887d')
        for z in (3.818,6.29):
            cylinder(r,x,z,6.077,.084,.014,'^afa89c',12)
            cylinder(r,x,z,6.066,.063,.013,'!ffe9c2',12)
    # A few furniture silhouettes appear through the narrow and wide lights.
    # Their positions and shapes are estimates. The rest of the floor is unknown.
    for x,z in ((10.212,6.84),(10.171,4.976)):
        cylinder(r,x,z,4.738,.484,.037,'795640',28)
        cylinder(r,x,z,4.365,.045,.733,bright)
        cylinder(r,x,z,4.027,.297,.047,'50483d',20)
        for s in (-1,1):
            a=x+.661*s
            r.box(a,z,4.447,.436,.468,.056,'764833')
            r.box(a+.213*s,z,4.782,.042,.431,.630,'774f37')
            for v in (-1,1):
                for t in (-1,1):cylinder(r,a+v*.163,z+t*.174,4.223,.011,.434,bright,7)
    # Round cans, detectors, and the slim bars on the underside of the reveal.
    for z in (3.049,4.199,5.457,6.777,8,9.148):
        x,_=rim(z,-.266)
        cylinder(r,x,z,3.308,.091,.011,bright,18)
        cylinder(r,x,z,3.299,.067,.011,'!fff6d7',18)
    for a,b in [(3.348,4.149),(4.35,5.54),(5.741,6.89),(7.11,8.249),(8.46,9.212)]:
        trim(a,b,3.304,.016,.056,-.589,'b5aea3')
        trim(a,b,3.293,.014,.038,-.589,'!fff9e9')
    for x,z in ((10.55,4.762),(10.7,6.171),(10.236,8.295)):
        cylinder(r,x,z,3.283,.061,.065,'e6e1d9',12)
        cylinder(r,x,z,3.246,.038,.018,'bcb8b4',12)
