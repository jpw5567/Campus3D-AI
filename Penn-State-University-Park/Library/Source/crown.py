"""Cornices, stepped parapets, coping and folded metal roof."""
def make(q):
    globals().update({k:v for k,v in vars(q).items() if not k.startswith('_')})
    for i in range(4):
        side=i%2
        name='05  Cornice '+str(i)
        start(name)
        def run(a,b,y,depth=1.54):
            w=b-a;x=(a+b)/2
            # Fascia layers at the 15.09m measured upper ledge.
            # Recess the side backing below the transverse caps at the
            # four laps. Equal heights put coincident faces into Cycles.
            B(brick,x,y-depth/2,15.285,w,depth,3.386 if side else 3.41)
            for h,d,l,m in [(13.73,.12,.068,cream),(13.866,.171,.135,cream),(13.97,.205,.065,cap),(14.19,.119,.368,cream),(14.493,.373,.164,shade),(14.652,.52,.204,cream),(14.79,.602,.084,cap),(14.947,.69,.128,cream),(15.054,.726,.073,cap),(16.856,.043,.114,cream),(16.982,.109,.136,cream),(17.104,.189,.115,cap)]:
                B(m,x,y+d*.45,h-.005*side,w+d*1.91,d*1.13,l)
            n=max(1,round(w/.667))
            for j in range(n):
                u=a+(j+.5)*w/n
                B(cream,u,y+.237,14.419,.292,.501,.255)
                B(cap,u,y+.24,14.555,.352,.53,.09)
            for j in range(round(w/4)+1):
                u=a+.28+j*(w-.56)/max(1,round(w/4))
                B(brick,u,y+.102,16.005,.444,.232,1.84)
                B(cap,u,y+.119,17.035,.515,.36,.231)
        r=11.082 if side else 8.479
        x=20.069 if side else 13.96
        y=12.24 if side else 21.287
        u=13.969 if side else 20.102
        run(-r,r,y)
        for k in [-1,1]:
            run(*sorted([r*k,x*k]),u,2.814)
            # Returns joining the projecting and recessed parts of the cornice.
            for z,d,h,m in [(15.304,0,3.39,brick),(14.645,.49,.27,cream),(14.947,.69,.126,cream),(15.059,.705,.064,cap),(17.101,.175,.127,cap)]:
                B(m,r*k,(y+u)/2,z,d*2+.071,abs(y-u)+.058,h)
        rot(name,i)
    start('06  Standing seam')
    B(roof,0,0,16.31,23.24,39.29,.36)
    for i in (-1,1):
        for j in (-1,1):
            B(roof,i*11.77,j*15.43,16.27,3.729,9.124,.44)
            B(roof,i*5.86,j*19.78,16.91,1.97,1.149,.84,.089)
            B(base,i*5.86,j*19.78,17.341,2.128,1.25,.111)
            if j>0:
                B(roof,i*11.70,14.25,17.012,2.1,3.7,1.266,.052)
                B(base,i*11.70,14.25,17.637,2.12,3.74,.057)
            elif i<0:
                B(roof,-10.95,-14.05,17.343,2.3,2.1,1.998,.052)
                B(base,-10.95,-14.05,18.335,2.38,2.176,.055)
        B(brick,0,i*20.239,15.637,16.502,1.46,1.605)
    h=21.498;lo=16.745;a=10.883;b=17.784;r=b-a
    for s in (-1,1):
        P(slate,(0,-r,h),(s*a,-b,lo),(s*a,b,lo),(0,r,h)) if s==1 else P(slate,(0,r,h),(s*a,b,lo),(s*a,-b,lo),(0,-r,h))
        P(slate,(s*a,s*b,lo),(-s*a,s*b,lo),(0,s*r,h))
        for k in (-1,1):
            rod(roof,(0,s*r,h),(k*a,s*b,lo),.065,6)
        for i in range(-29,30):
            y=i*.604
            t=max(.0,abs(y)-r)
            rod('384655 Seam',(t*s,y,h-(h-lo)*t/a+.006),(s*a,y,lo+.006),.028,5)
        for i in range(-17,18):
            x=i*.604;t=abs(x)
            rod('384655 Seam',(x,s*(r+t),h-(h-lo)*t/a+.006),(x,b*s,lo+.006),.028,5)
    rod(roof,(0,-r,h),(0,r,h),.076,8)
    B(slate,0,0,16.584,a*2,b*2,.314)
