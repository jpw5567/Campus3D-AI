"""Editable original Old Main fresco studies. No photographs are read.
North is 1488 x 694 with a central arch above y=215. East and west are
1488 x 372 friezes. Run with --render for the optional Edge JPEG export.
"""
import math,pathlib,os,subprocess,sys,shutil,random
from math import sin,cos,pi
dest=pathlib.Path(__file__).resolve().parent/'Fresco'
dest.mkdir(exist_ok=True)
ink='3d3431'
W=1488
R=random.Random(450)
def shade(c,n):
 return ''.join('%02x'%max(0,min(255,int(n*int(c[i:i+2],16)))) for i in (0,2,4))
def paint(c):
 if c.startswith('@'):return 'url(#'+c[1:]+')'
 return c if c=='none' else '#'+c
def sty(c,edge=None,w=1,o=1):
 return f'fill="{paint(c)}" stroke="{paint(edge) if edge else "none"}" stroke-width="{w}" opacity="{o}"'
def path(c,d,e=None,w=1,o=1):
 out.append(f'<path d="M{d}" {sty(c,e,w,o)}/>')
def line(d,e=ink,w=1,o=1):
 path('none',d,e,w,o)
def oval(c,x,y,a,b,e=None,w=1,o=1):
 out.append(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}" {sty(c,e,w,o)}/>')
def start(x=0,y=0,s=1,angle=0,flip=1,o=1):
 out.append(f'<g transform="translate({x} {y}) scale({flip*s:.4f} {s:.4f}) rotate({angle})" opacity="{o}">')
def stop():out.append('</g>')
def grad(id,colors,x2=.8,y2=.65):
 out.append(f'<linearGradient id="{id}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{j/(len(colors)-1):.3f}" stop-color="#{c}"/>' for j,c in enumerate(colors))+'</linearGradient>')
def prep(h):
 global out
 out=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" stroke-linecap="round" stroke-linejoin="round"><defs>
 <filter id="chalk" x="-2%" y="-2%" width="104%" height="104%" color-interpolation-filters="sRGB">
 <feTurbulence baseFrequency=".17 .21" type="fractalNoise" numOctaves="3" seed="22" result="scratch"/>
 <feDisplacementMap in="SourceGraphic" in2="scratch" scale="2.5" xChannelSelector="R" yChannelSelector="G"/>
 <feGaussianBlur stdDeviation=".47"/>
 </filter>
 <filter id="grain" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
 <feTurbulence baseFrequency=".61 .45" type="fractalNoise" numOctaves="3" seed="87" result="sand"/>
 <feColorMatrix type="matrix" values="1.8 0 0 0 -.40  1.8 0 0 0 -.40  1.8 0 0 0 -.40  0 0 0 0 1"/>
 </filter>
 <filter id="stain" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
 <feTurbulence baseFrequency=".018 .026" type="fractalNoise" numOctaves="5" seed="75"/>
 <feColorMatrix type="matrix" values="1.4 0 0 0 -.2  1.5 0 0 0 -.3  1.7 0 0 0 -.4  0 0 0 0 1"/>
 </filter>
 <radialGradient id="flame"><stop stop-color="#ffebb5"/><stop offset=".24" stop-color="#efa451"/><stop offset=".58" stop-color="#b34a31"/><stop offset="1" stop-color="#46383b"/></radialGradient>
 <radialGradient id="edge"><stop stop-color="#3c2514" stop-opacity="0" offset=".53"/><stop stop-color="#30261e" stop-opacity=".3" offset="1"/></radialGradient>''']
 for id,colors in {'skin':['f4d59b','c19b74','805340'],'jacket':['696677','33343e','22222b','121521'],'gilt':['ffdc93','b07836','6b4629'],'hay':['ffdc96','bc833f','65452f'],'soil':['b2946c','92785d','4c3734'],'blue':['abb5bb','5b6e7c','29384b'],'shirt':['f6ebcb','e3d0ac','908573'],'hair':['342b28','4b3f32','221a21'],'green':['acaa92','6c705a','383e38'],'hide':['a98c6e','6d4d33','3f3430'],'trousers':['5e5a51','342f31','23232a']}.items():
  grad(id,colors)
 for id,cs in [('clay',['ab7354','c6a476','8c634d','674839']),('sky',['535973','9dabb9','e6dcca','a9b4c4','b0b0a3']),('shade',['212630','443e42','8d6a52','c5a573'])]:
  grad(id,cs,0,1)
 out.extend(['</defs>','<g filter="url(#chalk)">'])
def save(name,h):
 out.extend(['</g>',f'<rect width="100%" height="100%" fill="#d5b88d" opacity=".055"/>',f'<rect width="100%" height="100%" fill="url(#edge)"/>',f'<rect width="100%" height="100%" opacity=".25" filter="url(#stain)" style="mix-blend-mode:overlay"/>',f'<rect width="100%" height="100%" filter="url(#grain)" style="mix-blend-mode:soft-light" opacity=".26"/>','</svg>'])
 (dest/(name+'.svg')).write_text('\n'.join(out),encoding='utf8')
def leather(d,c='895e38',w=4):
 line(d,'352925',w+2);line(d,c,w)
def head(x,y,s=1,tilt=-1,flip=1,hair='47332a',cap='',beard=False):
 """Three-quarter head facing left. Center at bridge of nose."""
 start(x,y,s,tilt,flip)
 out.append('<g transform="scale(%.2f %.2f)">'%(R.uniform(.89,1.1),R.uniform(.96,1.06)))
 path('@skin','-9 16L-7 32Q-2 42 16 32L16 2Z',ink)
 path('5b3730','-8 23L1 29L15 11L-8 11Z')
 path('@skin','-16 -12 Q-18 -22 1 -21 Q24 -21 16 7L10 14 L0 23Q-7 27 -13 20L-15 11L-19 9L-16 2Z',ink,1.1)
 path('7b5947','-12 16 Q-1 20 6 11L3 6L10 2L12 -8L5 -19L15 -13L16 7L8 17L0 23L-7 24Z',None,1,.73)
 path('fff1c9','-15 -11L6 -16L3 -9L-8 -5L-14 -6Z',None,1,.65)
 path('d2a375','12 0Q22 -6 16 7L12 9Z',ink,.8)
 line('14 6Q13 1 16 0','704736')
 path('574138','-16 -3 L-12 -5L-9 -2L-11 3L-15 2ZM-6 -1 Q-4 -7 6 -4L8 -2L1 -3L-3 3L-7 1Z')
 path('c3a580','-15 .3 L-13 -1L-11 0L-13 2ZM-5 1Q0 -2 5 0L0 2Z')
 oval('322824',-13,.3,1.25,1.55);oval('302728',-1,.4,1.58,1.5)
 line('-6 2Q-1 4 4 2M-9 -2L-12 7L-8 9L-5 8M-4 3L-6 7M-12 12L-7 11L-1 12L-6 13L-12 12M-10 15L-5 16','573930',1.1)
 line('-8 1L-10 7L-7 7M-13 10L-13 13M-10 18L-5 19M0 5L6 4','fae6bc',1.6)
 if beard:
  path(hair,'-14 14L-10 18L-2 16L6 12L10 7L12 -3L16 -1L11 15L2 25L-7 27L-13 23Z',ink,.6)
  line('-12 19L-8 23L2 20M3 19L10 12','b7a38a',1)
 path(hair,'-16 -7Q-24 -13 -15 -21Q-8 -28 6 -26Q21 -27 20 -11L17 -2L13 0L12 6L9 3L8 -11L3 -15Q-11 -17 -16 -7Z',ink,1.1)
 line('-15 -14Q-11 -22 2 -22M-5 -18Q2 -20 8 -16M11 -19Q18 -16 15 -7',shade(hair,1.45),1.3)
 if cap=='hat':
  path('@gilt','-17 -17L-19 -30L9 -34L16 -19Z',ink)
  path('@shirt','-30 -14Q-20 -14 -16 -18L16 -21Q21 -22 30 -26Q26 -15 1 -14L-23 -9Z',ink)
 elif cap=='mine':
  path('302c2d','-19 -9Q-21 -29 -4 -28Q15 -29 20 -20L18 -9L0 -14L-23 -7Z',ink)
  oval('bbaa86',-9,-21,7.5,8,ink,1.4);oval('fceac6',-9,-22,5,5.7,'896548',1.2)
 elif cap=='top':
  path('@jacket','-16 -19L-21 -44Q-17 -53 7 -53 Q19 -55 17 -48 L17 -19Z',ink)
  line('-16 -21L-18 -44L-7 -48','7a797d',2)
  path('262433','-32 -12Q-29 -21 6 -23Q36 -24 32 -20Q28 -18 13 -16Q-1 -17 -32 -12Z','928677',1)
 elif cap=='woman':
  oval(hair,18,-12,10,10,ink);line('11 -20L16 -13L15 -2','ad825b',2)
 elif cap=='flax':
  path('aa874e','-22 -11Q-32 -29 2 -34Q21 -31 24 -15L8 -17Z',ink,.8)
  line('-23 -18Q-21 -29 0 -30M-17 -16L-8 -23','ffdb88',2.5)
 stop();stop()
def hand(x,y,s=1,a=0,flip=1):
 start(x,y,s,a,flip)
 path('@skin','-6 -6L1 -7L7 -3L9 7L4 13L-3 12L-8 6L-7 -1Z',ink,.85)
 line('-5 1L-4 8L0 11M-1 0L0 7L4 12M3 1L4 7L7 9','764f42',.85)
 path('dbb88b','-6 -5Q-13 2 -9 9L-5 6L-4 1L1 0Z',ink,.7);stop()
def sleeve(x,y,x2,y2,w,c):
 length=math.hypot(x2-x,y2-y)
 start(x,y,1,math.degrees(math.atan2(y2-y,x2-x)))
 path(c,f'0 {-w*.48}Q{length*.48} {-w*.66} {length} {-w*.32}L{length+.5} {w*.32}Q{length*.4} {w*.6} 0 {w*.5}A{w*.48} {w*.49} 0 0 1 0 {-w*.48}Z',ink,1)
 path('302a29',f'0 {w*.23}Q{length*.47} {w*.33} {length} 0V{w*.32}L2 {w*.49}Z',None,1,.36)
 line(f'{length*.25} {-w*.24}Q{length*.58} {-w*.46} {length*.92} {-w*.14}','fff0be',1.9,.48);stop()
def arm(shoulder,elbow,wrist,c,width=25):
 sleeve(*shoulder,*elbow,width,c);sleeve(*elbow,*wrist,width*.84,c)
 hand(*wrist,width/28,math.degrees(math.atan2(wrist[1]-elbow[1],wrist[0]-elbow[0]))-90)
def reader(x,y,s,c='@shirt',flip=1,cap='',job='book',angle=0,hair='4c372a',seed=1):
 start(x,y,s,angle,flip)
 oval('372828',0,253,67,8,None,1,.45)
 shoe(-25,255,.72);shoe(32,255,.7,-1)
 path('@trousers','-39 126L-44 191L-38 251L-13 251L-1 167L21 247L44 249L33 177L39 137Z',ink)
 path('29262a','-17 141L-30 202L-27 234L-14 230L-1 170L4 149Z')
 path(c,'-35 39Q-27 29 -8 25L15 18Q39 23 42 40Q41 64 33 78L42 144L-41 141L-39 99L-46 61Z',ink,1.5)
 path('29272b','-37 45L-28 65L-18 92L-4 126L34 108L22 69L30 45L37 59L32 91L42 142L-41 141L-37 98L-46 67Z',None,1,.29)
 line('-8 34L-2 71L1 111M-29 39L-22 59M11 53L21 32','f2dbb5',2,.5)
 if cap in ('mine','hat'):
  path('@hide','-34 34L-23 31L-9 78L15 72L26 24L35 28L24 85L34 149L-34 147L-23 86Z',ink)
  line('-30 36L-17 81L20 76L30 27M-24 85L25 81','ba926e',2)
 if cap=='woman':
  path('@shirt','-34 31L-12 24L0 30L17 23L35 32L23 56L4 43L-14 58Z',ink)
 else:
  line('-29 36L-12 57L-1 43L15 51L24 29','f7e6ca',2,.7)
 for a in (-1,1):
  line(f'{a*22} 68l{-a*7} 21l{a*12} 25M{a*27} 88l{-a*15} 29','514035',2,.43)
 line('-27 153L-36 201L-35 240M19 162L28 194L32 231','c8ac86',1.75,.39)
 head(0,0,R.uniform(.93,1.05),R.randint(-16,-8) if job=='book' else R.randint(-7,8),1,R.choice([hair,'2a2422','523834','725138','8f7351']),cap,seed%4==0 or (cap not in ('woman','flax') and R.random()<.13))
 if job=='book':
  arm((-31,43),(-53,96),(-57,88),c)
  path('@shirt','-81 74L-52 79L-37 90L-20 85L9 82L9 113L-31 121L-69 108Z',ink,2)
  line('-37 90L-31 121M-1 84L-15 86M-65 84L-46 92M-62 88L-46 95','927051',1.8)
  arm((32,42),(53,107),(7,110),c)
 elif job=='tool':
  arm((-31,42),(-42,82),(-24,105),c)
  leather('-5 225L-41 -26','8c613f',5)
  path('4c5150','-69 -18Q-49 -32 -34 -29Q-22 -23 -18 -10L-25 -12L-40 -21Z',ink)
  arm((30,41),(38,103),(-32,63),c)
 elif job=='raise':
  arm((-33,38),(-65,-2),(-60,-54),c)
  arm((28,42),(45,115),(-6,118),c)
 else:
  arm((-35,42),(-51,96),(-68,116),c)
  arm((32,40),(44,107),(-7,118),c)
 stop()
def hills(y):
 path('@sky',f'0 -10H1490V{y+50}H0Z')
 for i in range(25):
  x=R.randint(-100,1500);t=R.randint(5,y-44);start(x,t,R.uniform(.35,1.5),R.randint(-12,12),1,.38)
  path(R.choice(['f0eadb','eee8ce','6a737e']),'0 4Q20 -3 54 -4Q66 -21 95 -14Q100 -31 135 -23Q164 -26 171 -10L223 1L137 4L89 12Z');stop()
 for idx,col in enumerate(['808798','536479','454f5a','686957']):
  prev=y-60
  for x in range(-100,W,50):
   ht=y+14*idx-R.randrange(18,53)
   path(col,f'{x} {prev}l25 {(ht-prev)*.6:.1f}L{x+51} {ht}V{y+56}H{x}Z')
   line(f'{x} {prev+4}L{x+49} {ht+5}','c8c3ad',1.1,.5);prev=ht
 path('@soil',f'0 {y+12}H1490V701H0Z')
 for i in range(220):
  x=R.randint(0,1500);t=y+R.randint(20,300)
  line(f'{x} {t}l{R.randint(-115,110)} {R.randint(-11,11)}',R.choice(['3d3b36','e0c292','d8b584']),R.uniform(.5,5),.32)
def building(x,y,s):
 start(x,y,s)
 path('@hide','-97 208V88L0 16L91 40L235 78V207Z',ink,2)
 path('@soil','11 204L9 61L154 6L235 78V207Z')
 path('4f3e35','-48 202L-52 62L6 35L51 57L50 208Z',ink,2)
 path('@blue','-104 87L-10 10L125 -15L190 28L153 11L54 64L7 37L-56 63L-50 73Z','ece4d3',2)
 for j in range(12):
  for k in range(4):
   x1=-80+j*24; y1=83+k*29-(j-3)*(2 if j<3 else 3.6)
   start(x1,y1,.82+max(0,j-3)*.016,-2)
   path('473e37','0 0L9 -1L9 13L0 14Z');line('10 -1V14L-2 15','e8c28d',1.4,.56);stop()
 path('@blue','-111 213L-52 182L134 174L189 213Z',ink)
 for x1 in range(-74,164,31):
  path('@hide',f'{x1} 212l15 -21l15 21v22h-30Z',ink)
 stop()
def town(y):
 for x in range(-10,W,53):
  k=R.randint(20,45)
  path(R.choice(['b09373','c3a477','8a7361']),f'{x} {y}v-{k}h67v{k}Z',ink,1)
  path('@blue',f'{x-4} {y-k+1}l17 -14h40l19 14Z',ink)
  for j in (6,19,32,45):
   path(ink,f'{x+j} {y-k+4}h6v10h-6Z')
 for x in range(-20,W,24):
  for j in range(3):
   oval(R.choice(['374334','625f46','a58a51','484f41']),x+R.randint(-18,20),y+R.randint(-20,10),R.randint(7,16),R.randint(10,19),None,1,.84)
def shoe(x,y,s=1,f=1):
 start(x,y,s,0,f)
 path('201f26','-14 -21L15 -20L16 0H-26Q-41 -4 -36 -8Z',ink)
 line('-37 -7L-22 -13L-14 -12M-32 -2H13','957557',1.5);stop()
def founders():
 oval('2b2927',777,658,168,27,None,1,.72)
 # Lincoln. Place the hat and globe of sky within the apex of the arch.
 shoe(821,647,1.2);shoe(882,652,1.16,-1)
 path('@jacket','785 401L881 402L907 629L866 641L845 513L835 637L793 631Z',ink,2)
 line('806 464L805 622M871 507L889 625','635b62',3)
 path('@jacket','812 203Q828 189 848 196L894 216Q914 223 905 275L890 358L923 547L836 564L824 506L813 562L768 558L791 345L780 247Z','372f30',2.3)
 head(822,195,1.51,-16,1,'322629','top',True)
 path('@shirt','802 242L825 250L854 227L830 296Z')
 path('252230','803 247L821 252L844 238L841 256L823 255L805 261Z')
 path('25232c','835 382L794 265L799 235L823 281L858 211L877 237L865 240L869 250Z','615961',1.8)
 path('171824','851 407L868 326L908 536L862 542Z')
 line('831 380L829 492M857 396L889 392M786 524L803 421L801 540','736d66',2,.58)
 for y in (341,375,405):oval('92775d',831,y,3.2,3.1,ink)
 arm((791,252),(785,337),(767,236),'@jacket',40)
 path('@jacket','886 222Q928 224 926 324L893 379L856 360L884 318L869 268Q864 238 886 222Z',ink,1.8)
 line('894 235L915 309L906 326M881 332L903 321M871 351L897 364','837875',3,.6)
 hand(874,373,1.66,24)
 # Student with rolled sleeves and vest
 shoe(714,633,1.03);shoe(752,633,1.03,-1)
 path('@hide','672 418L779 421L765 618L735 623L728 469L721 618L686 624Z',ink,2)
 path('413330','684 485L705 583L716 524L723 454L744 536L747 612L769 604L784 435L680 430Z',None,1,.65)
 line('684 446L696 589M737 461L755 573','bfab83',2.6)
 path('@green','666 300L704 278L744 276L773 296L774 441L724 455L713 441L674 453Z',ink,2)
 path('@shirt','691 283L709 267L740 260L758 282L726 324Z')
 path('54533f','682 298L697 281L722 318L742 282L749 307L736 310L741 321L720 345L694 314L699 309Z',ink,1.5)
 head(720,245,1.35,3,-1,'28262a')
 line('717 332L723 443M680 397L700 395M749 394L766 391','3e3a32',1.6)
 for y in range(343,431,22):oval('b29769',724,y,2.1,2.4,ink)
 arm((759,306),(783,377),(764,310),'@shirt',32)
 arm((673,314),(663,394),(738,419),'@shirt',38)
 # Rooted sapling and spade
 leather('711 638L737 420L769 235','876446',4)
 line('733 460L755 440L770 361L760 324M744 391L721 362L730 300M748 342Q745 308 735 286','493925',2.8)
 path('@green','767 244Q744 236 748 213Q768 220 767 244M767 238Q766 212 784 204Q789 231 767 238Z',ink,.9)
 for a in range(7):
  start(709,636,R.uniform(.6,1.3),a*22-67)
  line('0 0Q-5 16 3 22T-1 46','382920',2.8);line('0 3Q-4 17 4 22','a98a68',1.15);stop()
 for x,y in [(766,239),(736,417),(762,313)]:line(f'{x-5} {y}l12 4m-13 0l11 4m-12 0l11 4','d9b388',2)
def north():
 prep(694);hills(348)
 for x in range(-750,1790,64):
  path('f6e8cc',f'753 87L{x} 380L{x+20} 380Z',None,1,.1)
 town(384);building(575,172,.97)
 for j in range(7):
  reader(35+R.randint(0,1060),R.randint(358,391),.24+R.random()*.22,R.choice(['@blue','@hide','@shirt']),1,'hat','tool')
 # A barn raising and farm labor on the left
 start(0,236)
 path('@hide','0 181V56L84 -11L188 38V55H147V220H7Z',ink)
 path('453634','18 62L120 48V191H19Z',ink)
 line('18 188V67L118 54V194M20 64L120 177','98705a',7)
 path('@soil','-18 31L65 -10L163 34L97 24L-1 57Z',ink);stop()
 for args in [(44,344,.94,'@blue',-1,'hat','tool',-6),(99,321,.77,'@hide',1,'','raise',2),(173,365,.88,'@shirt',-1,'','tool',-14),(255,334,1.16,'@blue',1,'','raise',9),(325,318,.82,'@shirt',1,'hat','tool',-5),(418,339,1.18,'@green',-1,'hat','tool',4),(549,359,.94,'@shirt',-1,'hat','idle',-4),(620,393,1.02,'@hide',1,'','book',-9),(502,431,1.18,'@blue',1,'hat','idle',-9)]:
  reader(*args)
 # Survey and learning on right
 for args in [(1015,371,1.03,'@blue',1,'','book',-6),(970,407,1.03,'@hide',-1,'woman','book',6),(1116,379,1.16,'@green',-1,'','book',4),(1220,363,.81,'@soil',1,'hat','tool',-5),(1321,298,1.05,'@blue',-1,'','idle',-4),(1428,320,1.31,'@green',1,'','idle',-8)]:
  reader(*args)
 path('@hide','898 530L1234 507L1190 558L877 590Z',ink,2)
 line('906 576L914 680M1150 539L1170 665','443731',12)
 path('@shirt','937 534L996 520L1027 526L1056 507L1132 512L1107 539L1035 555L1012 549L946 561Z',ink,2)
 line('1027 527L1035 554M951 541L1005 535M954 546L1005 541M1053 521L1105 513M1053 525L1102 517','8b785b',1.4)
 for d in ('1270 569L1352 371','1432 590L1352 371','1354 586L1352 371'):leather(d,'886440',6)
 path('@gilt','1309 353L1386 354L1386 372L1311 374Z',ink)
 oval('30292a',1311,363,5,12)
 # Some loose plaster strokes
 for i in range(140):
  x=R.randint(0,W);y=R.randint(525,695)
  line(f'{x} {y}l{R.randint(-8,13)} {R.randint(1,36)}',R.choice(['44352b','e7c997']),1.6,.21)
 founders()
 save('north',694)
def wheel(x,y,r):
 start(x,y,r/100)
 for angle in range(0,360,30):
  start(0,0,1,angle);leather('0 0V-94','827460',6);stop()
 oval('none',0,0,95,95,'3e3433',14)
 oval('none',0,0,94,94,'84715b',7)
 oval('none',0,0,97,97,'d4b875',1.7)
 oval('@soil',0,0,18,18,ink,3)
 oval('@blue',0,0,8,8,ink,2);stop()
def east():
 prep(372)
 hills(160);town(176)
 # Track and bridge
 path('@hide','0 217L470 129L953 211V414H0Z')
 for i in range(5):
  start(4+i*107,202-i*20,.94)
  path('4a433c','0 133V67C0 10 90 10 90 67L95 143Z','c6b678',7)
  line('0 132V67C0 10 90 10 90 67L95 143','4b3d33',2);stop()
 line('-10 207L470 116L606 149','3c3532',10)
 for i in range(4):
  start(107*i,160-20*i,.95,-10)
  path('@blue','0 0H104V36H0Z',ink,1)
  for j in range(7):path('f6d088',f'{9+13*j} 9h9v12h-9Z')
  stop()
 path('@soil','466 10H1500V372H556Z')
 # Furnace and cutaway
 path('@shade','1028 0L1492 0V380H1002L963 73Z')
 oval('@flame',1290,151,240,196)
 for i in range(29):
  x=R.randint(1180,1374);y=R.randint(54,182)
  start(x,y,R.uniform(.3,.78))
  path(R.choice(['f9ba76','ffc876','ce5e41','ffdf6d','a54e34']),'0 0Q-3 34 17 77L48 146H-40Q0 70 0 0',None,1,.44)
  stop()
 for x in [1025,1090,1397,1441]:
  path('3d3541',f'{x} 214v-120h59v120Z',ink)
  for j in range(5):
   for k in range(2):
    path(R.choice(['b4a68b','8c735f','be8163','e5c68c']),f'{x+4+10*j} {106+k*31}h6v14h-6Z')
 for j in range(7):
  start(1185+j*27,42+j*6)
  path('@trousers','-3 0H6L11 164H-8Z','25212b',1)
  line('0 2L-1 168','c87d4d',2);stop()
 for j in range(3):line(f'1142 {125+j*14}L1410 {148+j*14}','423837',2.7)
 for k in range(12):line(f'{1150+k*21} {124+k*2}l19 27l5 -26','583c36',1.6)
 path('3a3334','1000 186L1498 215V372H989Z')
 line('982 190L1490 219','c29054',22)
 line('982 193L1490 224','ffe59e',6)
 for x in (1095,1210,1425):line(f'{x} 213V371','965735',9)
 for j in range(4):
  path('91715b',f'{1020+60*j} 236l81 9l90 121h-89Z',None,1,.21)
 for a in ((1211,257,.38,'@shirt',1,'mine','raise'),(1253,249,.36,'@soil',-1,'mine','idle'),(1397,279,.38,'@hide',1,'mine','tool')):
  reader(*a)
 # Wheel and ironwork
 for x in range(481,1061,78):line(f'{x} -7L{x+200} 360','4a3933',23)
 wheel(710,53,146);wheel(952,32,97)
 for d in ['463 -13L1053 153','484 96L1061 -29','1028 00V368','554 0V362']:
  leather(d,'93774b',19)
 for x in (554,1028):
  for y in range(15,370,28):oval('d3a875',x,y,4,4,ink)
 # Student notebook, surveying, colliery group
 for a in [(33,107,1.52,'@green',-1,'flax','book',4),(133,128,1.31,'@blue',1,'','idle',6),(271,128,1.49,'@shirt',-1,'woman','book',2),(387,85,1.35,'@gilt',1,'woman','book',-10),(500,81,1.38,'@hide',1,'','idle',4),(650,101,1.16,'@soil',1,'mine','raise',1),(718,95,1.24,'@shirt',1,'mine','idle',-4),(975,133,1.55,'@green',1,'mine','tool',-1)]:
  reader(*a)
 reader(585,154,1.86,'@blue',-1,'mine','idle',2,'68574a',4)
 reader(878,130,1.58,'@shirt',1,'mine','raise',-9)
 reader(758,202,1.52,'@hide',1,'mine','tool',4,'322323',8)
 # Low stone parapet
 path('@soil','0 356Q742 346 1512 360V386H0Z',ink,2)
 line('0 361Q702 352 1512 363','d1b78d',3)
 save('east',372)
def cow(x,y,s,c='@hair',flip=1):
 start(x,y,s,0,flip)
 oval('453933',4,178,123,11,None,1,.7)
 for xp in (65,-43):
  path('342d2a',f'{xp} 52l-8 72l-14 52h18l16 -53l15 -72Z',ink)
 path(c,'-79 -16Q-23 -12 53 -26Q112 -38 111 12L95 88L100 126L84 179H61L74 166L76 126L53 72Q7 95 -37 69L-48 128L-44 182H-68L-65 142L-72 81L-93 36Z',ink,2)
 path('272830','-52 35Q44 72 96 36L92 80L80 123L52 72Q-2 95 -37 69L-51 108Z',None,1,.5)
 line('107 1Q124 37 119 89L129 124','352e26',5)
 line('-71 -7Q-19 -3 44 -17Q79 -25 92 -9M79 4Q64 19 65 47M-63 69L-53 130','d1bf9f',4,.44)
 path(c,'-128 -62Q-156 -59 -146 -85L-140 -90Q-122 -80 -107 -92L-97 -99Q-88 -100 -74 -94L-38 -66L-3 -23L-52 43L-109 10L-120 -42Z',ink)
 path(c,'-134 -78Q-168 -92 -166 -69Q-151 -51 -135 -52L-150 -9Q-148 12 -111 1L-95 -38Q-60 -47 -67 -70Q-81 -78 -97 -65Q-111 -92 -134 -78Z',ink,2)
 path('6f615a','-145 -17Q-120 -24 -109 -10L-111 5L-148 6L-152 -4Z',ink)
 oval('201f26',-142,-5,4,5);oval('201f26',-124,-6,4,5)
 oval('b5975f',-112,-48,6,4,ink,2);oval('120e0c',-113,-48,3,4)
 line('-133 -65L-142 -31M-108 -59L-100 -53M-92 -39L-88 -12L-60 5','b19b86',2.7,.5)
 stop()
def horse(x,y,s,c='@hay',flip=1,advance=0):
 start(x,y,s,0,flip)
 oval('4d3428',4,221,175,16,None,1,.58)
 path('382e24','99 -6Q143 -24 154 51Q175 114 145 188L129 181Q143 109 113 40Z',ink)
 path('67432e','-12 20L5 93L-23 148L22 204L15 219L-2 212L-47 149L-29 50ZM85 28L66 114L74 203H57L35 105L55 34Z',ink)
 path(c,'-66 -15Q-27 4 45 -11Q132 -37 130 35L107 102L138 146L115 217L92 213L114 149L72 115L43 64Q1 84 -36 70L-53 116L-82 141L-57 183L-63 199L-84 184L-110 132L-82 92L-79 50Z',ink,2)
 path('603d2b','-56 31Q38 93 91 10L72 113L48 64Q0 83 -37 69L-56 116L-83 141L-75 168L-96 138L-68 104Z',None,1,.64)
 path(c,'-81 64Q-130 34 -131 -29Q-116 -118 -75 -164L-18 -149Q-43 -90 -17 -20L24 4L-19 32Z',ink,2)
 path('534331','-72 -172Q-27 -189 -9 -134L-1 -85L22 -19L-12 -25L-42 -91L-28 -140Z',ink,1)
 path(c,'-102 -135Q-105 -176 -67 -164Q-42 -200 -33 -191Q-31 -174 -43 -155L-38 -132L-52 -104L-75 -92L-113 -59L-139 -58L-147 -78L-118 -121L-128 -165Q-117 -165 -102 -135Z',ink,2)
 path('4c3629','-94 -121L-86 -138L-62 -148L-80 -123L-112 -93Z')
 oval('251e1d',-91,-122,7,5,'c59d65',2);oval('dac4a0',-94,-124,2,2)
 oval('332826',-134,-75,5,8,ink)
 line('-85 -94Q-100 -75 -132 -64M-71 -175L-60 -159M-74 -105L-51 -124M-67 -118L-56 -129M-101 -122L-136 -87','ffe2a1',3,.69)
 line('-107 3Q-119 -34 -83 -80M-75 41Q-53 50 -51 70M-53 82L-93 135M-42 -12Q-72 -51 -50 -85M45 0Q97 -36 118 13','ffde95',4,.57)
 path('302922','99 201L118 212L115 227L83 224ZM-72 178L-53 186L-52 207L-79 196Z',ink)
 leather('-41 -158L-73 -93L-126 -57M-142 -89L-111 -65M-105 -141L-56 -125','756950',6)
 oval('none',-113,-64,7,7,ink,3)
 line('-111 -60Q-122 74 -184 14','43362c',3)
 stop()
def west():
 prep(372);hills(173)
 # Barn and pasture, animals, students, a stone outcrop
 for x,y in [(380,63),(1030,23),(690,67)]:
  start(x,y);path('ae5a3d','0 128V52L132 0L262 8L339 54L349 130Z',ink)
  path('@blue','-22 48L80 -4L270 -8L355 53L167 47L93 4Z',ink)
  path('@hide','58 128V53H119V128Z',ink)
  line('60 56L115 128M115 56L60 128','d3ae76',3)
  for j in range(6):path('382e2d',f'{171+27*j} 58h15v19h-15Z')
  stop()
 for i in range(36):
  x=R.randrange(W);y=R.randint(152,188)
  oval(R.choice(['59623d','8a7d43','4a4b32']),x,y,R.randint(12,52),R.randint(7,19),ink,.7,.7)
 for x in range(0,W,64):
  line(f'{x} 178V256','74523c',6)
  line(f'{x} 195h66M{x} 223h66','dcbe92',5)
 path('@soil','0 216Q416 183 843 208T1499 201V380H0Z')
 for i in range(90):
  line(f'{R.randint(0,W)} {R.randint(235,370)}l{R.randint(11,118)} {R.randint(-8,7)}',R.choice(['624033','e0ad7f']),R.randint(1,4),.33)
 horse(620,153,.66,'@soil',-1)
 reader(485,119,.95,'@hide',-1,'','tool',-2)
 reader(556,126,.97,'@blue',1,'flax','idle',1)
 reader(782,78,.97,'@shirt',1,'','book',-2)
 reader(879,75,.97,'@green',-1,'flax','idle',7)
 cow(926,174,.62,'@hide')
 cow(783,205,.83)
 reader(384,129,1.16,'@green',-1,'flax','idle',-4)
 reader(262,153,1.35,'@shirt',1,'','book',-3)
 reader(148,116,1.5,'@soil',1,'woman','book',1,'b4774e')
 cow(98,331,1.31,'@trousers',-1)
 reader(999,99,1.01,'@shirt',-1,'','raise',-4)
 cow(1160,176,.86,'@hide',-1)
 reader(1269,98,1.05,'@blue',1,'hat','idle',2)
 reader(1372,117,.97,'@shirt',-1,'','book',5)
 # South end of the west wall. The first 565 pixels sit inside the vault.
 # Separate the livestock group from the other half of the farm study.
 out.append('<clipPath id="barn"><rect width="566" height="372"/></clipPath><g clip-path="url(#barn)">')
 path('a5674c','0 0H566V372H0Z')
 for j in range(6):
  for k in range(6):
   x=108*k-(53 if j%2 else 0)
   path(R.choice(['a97159','b57d67','bc8b6f','b88366']),f'{x} {j*36}h106v34h-106Z')
 path('a35b3d','0 186Q288 162 566 198V372H0Z')
 for j in range(88):
  x,y=R.randrange(560),R.randrange(187,372)
  line(f'{x} {y}l{R.randrange(15,82)} -3',R.choice(['674035','da9174','edb179']),3,.38)
 horse(143,136,.49,'@hide',-1)
 for x,y,c in [(49,130,'@blue'),(126,103,'@shirt'),(188,104,'@green'),(249,95,'@shirt')]:
  reader(x,y,.78,c,-1,'','idle',-4)
 cow(195,180,.79,'@hair',-1)
 cow(58,290,1.02,'@hide',-1)
 reader(152,159,.96,'@green',1,'','book',10)
 reader(279,119,.87,'@shirt',-1,'','raise',-7)
 # Chestnut with raised foreleg, then the second, slightly receding horse.
 horse(486,206,.666,'@gilt',1)
 horse(296,179,.763,'@hay',-1)
 reader(530,145,.86,'@trousers',1,'hat','tool',-8)
 leather('497 196Q453 234 435 150M280 147Q321 148 406 130','966041',2.1)
 line('434 137Q473 259 457 289Q433 286 452 246','47382b',2.1)
 out.append('</g>')
 for x in (19,425,994,1470):
  for i in range(14):
   line(f'{x+R.randint(-60,70)} 380l{R.randint(-24,24)} {-R.randint(11,42)}',R.choice(['71633f','ae8f56','635328']),3)
 save('west',372)
def render():
 code="""const {chromium}=require('playwright'),{pathToFileURL}=require('node:url'),path=require('path'),fs=require('fs');
 (async()=>{
 const b=await chromium.launch({headless:true,executablePath:process.env.EDGE_PATH,args:['--disable-background-networking','--disable-sync','--no-first-run']});
 try{
 for (let [n,h] of [['north',694],['east',372],['west',372]]) {
  if(process.env.FRESCO_ONLY && process.env.FRESCO_ONLY!==n)continue;
  if(!fs.existsSync(n+'.svg'))continue;
  let p=await b.newPage({viewport:{width:1488,height:h}});
  await p.goto(pathToFileURL(path.resolve(n+'.svg')).href);
  if(await p.locator('parsererror').count())throw Error('SVG syntax');
  await p.screenshot({path:n+'.jpg',type:'jpeg',quality:91});
  await p.close()
 }
 }finally{await b.close()}
 })().catch(e=>{console.error(e);process.exitCode=1})"""
 env=os.environ.copy()
 subprocess.run(['node','-e',code],cwd=dest,env=env,check=True)
if __name__=='__main__':
 north()
 if 'east' in globals():east();west()
 if '--render' in sys.argv:render()
