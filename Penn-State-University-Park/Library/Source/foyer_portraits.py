"""Four fictional oil portrait studies for the Old Main reconstruction.

Run in Python with Pillow and numpy. Every curve is drawn here. No source
image is sampled. These stand-ins make no identification of any sitter.

The JPEG contains four upright panels from left to right, each 288 by 384.
Use U=(panel+u)/4, V=v. A one-pixel margin avoids filtering the neighbour.
"""
import math
from math import pi
from pathlib import Path
from random import Random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W,H=288,384
S=2


def rgb(col):
    return tuple(bytes.fromhex(col))


def wash(pigment,alpha,*path,soft=0,stroke=0):
    """Polygon or brush line, in local coordinates. A six-value segment
    is a cubic Bézier, with its first point taken from the preceding mark."""
    vertices=[]
    for seg in path:
        if len(seg)==2:
            vertices.append(seg)
        else:
            x,y=vertices[-1]
            a,b,c,d,e,f=seg
            for j in range(1,13):
                t=j/12
                u=1-t
                vertices.append((u**3*x+3*u*u*t*a+3*u*t*t*c+t**3*e,
                                 u**3*y+3*u*u*t*b+3*u*t*t*d+t**3*f))
    A,B,C,D,E,F=matrix
    coords=[((A*x+B*y+C)*S,(D*x+E*y+F)*S) for x,y in vertices]
    pad=math.ceil((soft*3+stroke+1)*S)
    px,py=zip(*coords)
    x0,y0=int(min(px))-pad,int(min(py))-pad
    sx,sy=math.ceil(max(px))+pad-x0,math.ceil(max(py))+pad-y0
    mask=Image.new('L',(sx,sy))
    xy=[(round(u-x0),round(v-y0)) for u,v in coords]
    draw=ImageDraw.Draw(mask)
    if stroke:
        draw.line(xy,fill=round(alpha*255),width=max(1,round(stroke*S)),joint='curve')
    else:
        draw.polygon(xy,fill=round(alpha*255))
    if soft:
        mask=mask.filter(ImageFilter.GaussianBlur(soft*S))
    canvas.paste(rgb(pigment),(x0,y0,x0+sx,y0+sy),mask)


def oval(col,a,x,y,w,h,b=0):
    wash(col,a,*[(x+w*math.cos(j*math.pi/16),y+h*math.sin(j*math.pi/16))
                  for j in range(32)],soft=b)


def line(col,a,w,*path,b=0):
    wash(col,a,*path,soft=b,stroke=w)


def noise(rng,scale,stretch=1.):
    field=rng.normal(0,1,(max(2,int(H/scale)),max(2,int(W*stretch/scale)))).astype('f')
    return np.asarray(Image.fromarray(field).resize((W*S,H*S),Image.Resampling.BICUBIC))


def ground(i,rng):
    global canvas,matrix
    matrix=(1,0,0,0,1,0)
    yy,xx=np.mgrid[:H*S,:W*S]/S
    dark=('251f1d','1f211e','261d1a','201c19')[i]
    light=('a7774d','777355','936647','947955')[i]
    beam=np.clip(1.-((xx-84)**2+(yy-140)**2*.52)/49000.,0,1)**1.5
    haze=noise(rng,39)*3.+noise(rng,11)*1.85
    img=np.asarray(rgb(dark))+(np.asarray(rgb(light))-rgb(dark))*beam[:,:,None]*.83
    canvas=Image.fromarray(np.clip(img+haze[:,:,None],0,255).astype('uint8'))
    if i in (0,2):
        wash('522d27',.69,(211,-20),(296,-20),(301,376),(252,302),(244,77),soft=11)
        line('97583b',.63,8,(247,-20),(227,76,269,152,279,244),b=8)
        line('341a19',.8,12,(231,-10),(220,104,248,165,247,251),b=10)
    else:
        wash('bab38b',.23,(0,-20),(47,-20),(31,225),(0,253),soft=5)
        line('d1b382',.33,5,(28,-5),(20,210),b=3)
        wash('453427',.8,(0,177),(110,191),(91,221),(0,231),soft=4)
    oval('1c1817',.72,182,143,66,87,25)


def coat(i):
    global matrix
    # Lean in different directions beneath the collar, with one broader
    # seated pose. Keep the buttons and the shirt on the same axis.
    matrix=[(1,0,0,0,1,0), (1.08,-.118,11.,.035,1.,-4.9),
            (.928,.146,-17.,-.084,1.,11.7), (.99,.082,-14.,.042,1.,-5.9)][i]
    # Three-quarter pose. The far shoulder is narrow, with soft lost edges.
    base=('24252a','1e2527','23201f','212026')[i]
    lights=('535158','494e4e','554946','4a4851')[i]
    wash(base,1.,(5,390),(29,269,26,221,70,201),(112,178),(159,163),
         (213,186),(281,206,255,281,286,390),soft=2.6)
    wash('100f11',.83,(173,173),(185,210,202,248,188,376),(284,391),
         (254,204),(213,191),soft=8)
    wash(lights,.65,(24,327),(54,203),(118,178),(71,224),(68,301),soft=12)
    wash('131317',.77,(37,327),(111,239),(73,277,62,320,72,389),(5,390),soft=7)
    wash('171519',.84,(133,230),(116,289),(104,389),(184,394),(181,223),soft=6)
    # Ivory shirt, lapels and the shadow under the chin.
    wash('a79e8e',1.,(93,189),(120,161),(165,153),(189,201),(145,301),soft=1.3)
    wash('ece1c2',.93,(106,192),(133,221),(174,198),(142,261),soft=1.2)
    wash('473735',1.,(108,164),(114,141),(171,138),(165,187),(129,208),soft=1.2)
    wash('a16949',.85,(116,156),(158,161),(135,199),(111,190),soft=3)
    wash('d8cfb3',1.,(99,182),(118,171),(135,207),(109,195),soft=.65)
    wash('aea38c',.9,(137,204),(169,165),(176,189),(150,212),soft=.65)
    wash('18171a',1.,(107,195),(133,201),(159,188),(155,207),(138,212),
         (128,234),(120,210),(98,213),soft=.7)
    line('575256',.79,2,(105,200),(126,203),(144,202),b=.8)
    if i in (1,3):
        wash('272128',1.,(123,210),(139,206),(150,231),(143,278),(126,263),soft=1)
        line('615755',.66,3,(131,218),(137,248),b=1.3)
    wash(lights,.84,(62,223),(106,176),(136,257),(151,345),(84,242),(100,232),soft=1.1)
    wash(base,.63,(60,227),(118,198),(139,290),(101,233),soft=4)
    line('a5947d',.45,1.3,(82,242),(138,300),b=.7)
    wash('353236',.96,(170,162),(214,209),(194,216),(210,225),(150,328),soft=1)
    wash('1e1e23',.94,(183,188),(207,220),(154,300),soft=4)
    line('817361',.59,1.4,(188,185),(166,251),(150,305),b=.75)
    for j in range(3):
        oval('544639',1,146+j*2,295+31*j,4,4,.6)
        line('b49b6a',.77,1.3,(143+j*2,294+j*31),(146+j*2,292+j*31))
    if i==0:
        line('b49158',.75,1.45,(141,337),(127,371,81,341,95,317),b=.55)
        line('dbc38e',.78,1,(111,349),(120,350),(132,346))
    if i==2:
        # Bound volume at the foot of the portrait.
        wash('572d25',1.,(0,336),(85,302),(119,354),(34,395),(0,392),soft=2)
        line('b58b4e',.75,3,(5,342),(83,310),(109,352),b=1)
        line('d9b374',.72,2,(17,356),(90,324),b=1)
    if i==1:
        wash('17181a',1.,(17,325),(28,264),(61,233),(59,307),(103,360),
             (135,388),(8,396),soft=3.5)
        line('495150',.85,5.,(39,320),(74,339),(109,374),b=3.)
        wash('aaa69b',.84,(95,376),(118,356),(131,384),(106,393),soft=2.)
        wash('a87955',.94,(114,381),(142,350,158,360,174,379),
             (173,398),(129,398),soft=3)
        for j in range(3):
            line('dda279',.7,4.,(129+j*9,378-j*4),(148+j*8,387-j),
                 (155+j*9,399),b=2.7)
    if i==3:
        wash('28262a',1.,(166,202),(189,188),(215,219),(186,224),
             (194,250),(96,394),(82,394),soft=1.6)
        line('61575a',.74,2.,(103,355),(110,324,141,263,177,220),b=1.4)
        for x,y in [(165,297),(146,350)]:
            oval('745137',.91,x,y,5,5,.8)
            line('d8b580',.65,1.5,(x-3,y-2),(x+1,y-3),b=.6)
        wash('bcb3a1',.78,(194,271),(209,261),(216,266),(225,263),(232,267),soft=1.25)


def head(i):
    global matrix
    # Different skull proportions, tilt and turns. Local left is the light.
    tilt=(.03,-.061,.09,-.025)[i]
    sx=(.96,1.17,1.00,1.035)[i]
    sy=(1.,.94,.93,.97)[i]
    matrix=(sx,-tilt,139-139*sx+106*tilt,tilt,sy,109-139*tilt-106*sy)
    skin=('bc7855','b78362','985736','ae7555')[i]
    mid=('d29a73','dcac86','bc7b53','d4956e')[i]
    hi=('f4c898','ecd1aa','e4a773','f4bd8f')[i]
    deep=('6d3d2e','744838','522b20','653629')[i]
    ink='321e1b'
    hair=('34231e','62584a','261c1a','4a3730')[i]
    bright=('997050','d3c5a6','735543','b89b78')[i]
    face=[(99,78),(100,61,120,53,147,59),(174,62,181,85,177,119),
          (173,145,158,164,133,172),(120,177,111,173,108,165),
          (100,153),(94,128,93,110,99,78)]
    wash(deep,1.,*face,soft=1)
    wash(skin,1.,(98,81),(113,56),(146,61),(154,79),(153,122),
         (127,164),(106,160),(95,120),soft=2.6)
    # Glazing of the planes of the brow, temple, cheek and jaw.
    oval(mid,.95,123,81,24,19,5)
    oval(hi,.58,114,80,13,9,4)
    wash('f0c089',.56,(101,78),(111,66),(133,69),(118,89),(104,91),soft=3.7)
    wash(deep,.82,(152,73),(176,82),(167,145),(141,156),(147,125),soft=5)
    wash(mid,.95,(123,119),(157,107),(153,131),(132,146),(126,141),soft=3)
    oval('b2543b',.53,142,126,12,8,4)
    wash(hi,.74,(127,117),(145,112),(150,117),(134,121),soft=1.8)
    wash('f7c28a',.7,(96,112),(110,114),(107,132),(98,128),soft=2.5)
    wash('592e24',.82,(141,144),(166,123),(155,151),(129,170),soft=4)
    oval(mid,.8,118,160,14,9,2.8)
    oval(hi,.47,114,160,7,4,2.7)
    # Ear goes behind the lifted dark temple curl.
    oval(deep,1.,175,114,9,16,1.1)
    line(skin,.92,3,(172,106),(186,94,183,122,172,127),b=1.2)
    line(ink,.81,2,(172,119),(181,115,175,105,174,113),b=1.)
    for x,y,w in ((104,104,7),(133,104,10)):
        oval('6d3828',.85,x,y,w+3,8,4)
        line(ink,.92,3.3,(x-w-1,y-5),(x-3,y-11,x+6,y-10,x+w+3,y-6),b=1.2)
        line('e6b286',.76,2.,(x-w,y-2),(x,y-5),(x+w,y-1),b=.7)
        wash('b6a38a',.72,(x-w,y+1),(x-4,y-3,x+4,y-3,x+w,y),
             (x+4,y+4,x-4,y+4,x-w,y+1),soft=.75)
        oval('392b22',1.,x-1,y+.3,3.6,3.6,.38)
        oval('191719',1.,x-1,y,1.84,2.45)
        line('3c211c',1.,1.5,(x-w,y+1),(x-5,y-3,x+4,y-3,x+w,y),b=.48)
        oval('fff2c1',.69,x-2.2,y-.47,.73,.71)
        line(deep,.76,1.28,(x-w+2,y+4),(x-1,y+7),(x+w,y+3),b=.7)
        line(hi,.46,1.25,(x-w+4,y+5),(x,y+7),(x+w,y+5),b=.8)
    # Nose bridge, nostril and reflected light.
    wash(deep,.94,(119,100),(120,119),(129,130),(118,136),(110,131),soft=1.8)
    wash(mid,1.,(115,98),(118,107),(118,123),(124,129),(108,130),soft=1.15)
    line(hi,.91,2.7,(115,105),(110,124),(108,128),(114,129),b=.9)
    line(ink,.77,2.,(111,132),(115,133),(120,130),b=.72)
    oval(hi,.7,123,128,2,2,1.)
    line('81402d',.73,2,(128,130),(133,136),(136,144),b=1.6)
    # The mouth corners follow the head turn.
    wash('954534',.93,(104,144),(113,140),(121,141),(135,144),
         (121,150),(112,149),soft=1.1)
    line(ink,.94,1.85,(104,144),(111,144,119,143,134,144),b=.72)
    line('e5a07d',.73,2,(110,147),(116,148),(122,146),b=.82)
    line(deep,.91,2.6,(111,152),(120,154),(126,151),b=1.6)
    if i in (1,3):
        for y in [83,88,92]:
            line(deep,.5,1.1,(106,y),(111,y-1,131,y-2,139,y-1),b=.86)
    # The individual hairlines change the outline above each face.
    if i==1:
        wash(hair,1.,(95,97),(89,62,103,43,129,44),(155,26,199,55,185,100),
             (170,108),(160,118),(154,73),(142,65),(134,54),(103,66),soft=2.1)
        oval(mid,.71,121,64,22,12,5)
    elif i==3:
        wash(hair,1.,(92,102),(84,43,136,29,172,51),(194,60,194,93,174,108),
             (165,126),(157,105),(155,80),(143,63),(121,55),(100,74),soft=2.1)
        oval(mid,.73,122,64,21,12,5)
    else:
        wash(hair,1.,(97,98),(87,86,78,49,113,43),(132,20,187,41,188,67),
             (195,86,181,104,168,110),(163,124),(158,92),(148,83),(142,57),
             (128,70,108,73,101,74),soft=1.65)
    for j in range(45):
        a=R.uniform(-1,1)
        x=R.uniform(89,105)
        y=(64 if i in (0,2) else 61)+a*12
        if i in (1,3) and a>.01:continue
        line(bright,R.uniform(.14,.52),R.uniform(.8,3),
             (x,y),(x+2,y-18,129,y-28,145,y-13),b=R.uniform(.4,1.55))
    for j in range(32):
        x=R.uniform(149,171)
        y=R.uniform(47,73)
        line(bright,R.uniform(.11,.44),R.uniform(.7,2.9),
             (x,y),(x+8,y+14,x+23,y+6,170+R.uniform(-7,13),y+36),b=R.uniform(.5,1.35))
    if i==1:
        wash('6e5741',.88,(97,131),(108,158),(132,154),(163,119),
             (156,162),(137,179),(112,184),(102,169),soft=2.7)
        for j in range(43):
            x=R.uniform(100,156)
            y=155-max(0,x-127)*.84
            line('d7c6a6',R.uniform(.25,.71),R.uniform(.9,3),
                 (x,y),(x+1,y+9,x+3,y+13,111+(x-100)*.51,y+R.uniform(17,33)),b=1.)
    if i in (1,2):
        wash(hair,1.,(98,148),(107,133,115,135,119,138),(129,135,139,141,143,152),
             (131,148),(117,143),(108,145),soft=1.35)
        for j in range(12):
            x=R.uniform(109,130)
            line(bright,.55,1.4,(x,138),(x+(3 if x>117 else -3),144),b=.6)
    if i==2:
        for j in range(6):
            x=153+j*4
            oval(hair,.96,x,60-j*.8,17-j*.68,15-j*.53,1.2)
            line(bright,.58,1.8,(x-9,55),(x+4,44,x+13,63,x+7,67),b=1.)
        for j in range(4):
            x=109+j*8
            line(hair,.93,5,(x-12,62),(x-16,38,x+19,34,x+30,56),b=1.3)
    if i==3:
        for x,w in [(103,11),(135,15)]:
            line('38291d',.91,1.7,*[(x+w*math.cos(k*pi/16),107+10*math.sin(k*pi/16))
                                      for k in range(33)],b=.5)
            line('c7ab77',.84,1,(x-w,106),(x-w,100,x+2,94,x+w-2,101),b=.4)
        line('d6b978',.94,1.7,(114,104),(117,102),(120,104))
        line('a6875b',.87,1.7,(149,104),(175,103))


def portrait(i):
    global R
    R=Random(960+i)
    rng=np.random.default_rng(1760+i)
    ground(i,rng)
    coat(i)
    head(i)
    # Brush drag and a fine tooth in the ground break up the painted edges.
    y,x=np.mgrid[:H*S,:W*S]
    u=noise(rng,4,1.6)*.81+noise(rng,1.2)*.68
    v=noise(rng,2.5)*.91
    raw=np.asarray(canvas).astype('f')
    a=raw[np.rint(y+v).astype(int).clip(0,H*S-1),np.rint(x+u).astype(int).clip(0,W*S-1)]
    grain=noise(rng,8,2.1)*1.95+noise(rng,3,2)*1.93+rng.normal(0,4,x.shape)
    tooth=np.sin(x*1.86)*1.94+np.cos(y*2.54)*1.8
    edge=np.maximum(0,((x/(S*W)-.5)**2+(y/(S*H)-.5)**2)-.17)
    paint=(raw*.27+a*.73)*(1.-edge[:,:,None]*.79)+(grain+tooth)[:,:,None]
    if i in (1,3):
        paint=paint[:,::-1]
    return Image.fromarray(paint.clip(0,255).astype('uint8')).resize((W,H),Image.Resampling.LANCZOS)


def build():
    atlas=Image.new('RGB',(4*W,H))
    for i in range(4):
        atlas.paste(portrait(i),(W*i,0))
    dest=Path(__file__).resolve().parent/'Fresco'/'portraits.jpg'
    dest.parent.mkdir(exist_ok=True)
    atlas.save(dest,quality=92,subsampling=0,optimize=True)
    print(dest,atlas.size,dest.stat().st_size)


if __name__=='__main__':
    build()
