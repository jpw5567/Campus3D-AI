from pathlib import Path
import json,math
d=json.load(open(Path(__file__).resolve().parents[2]/'Source'/'campus.json',encoding='utf8'))
c,s=math.cos(.793),math.sin(.793)
X,Z=109.24,158.23
def dem(x,z):
    a=(x+2268)/9;b=(z+2070)/9;i=int(a);j=int(b);a-=i;b-=j
    H=d['dem']
    return (1-max(a,b))*H[j][i]+min(a,b)*H[j+1][i+1]+((a-b)*H[j][i+1] if a>b else (b-a)*H[j+1][i])
ob=dem(179.96+30*math.sin(.7745),166.44+30*math.cos(.7745))+.157
def ground(u,v):return dem(X+u*c-v*s,Z+u*s+v*c)-ob+.143
def local(x,y):return ((x-X)*c+(y-Z)*s,-(x-X)*s+(y-Z)*c)
if __name__=='__main__':
 print(ob,X,Z)
 for v in range(36,-36,-4): print(v, ' '.join('%5.2f'%ground(x,v)for x in range(-24,25,6)))
 for k in ('pad','steps','path','garden','walk','plaza'):
    for i,r in enumerate(d['s'].get(k,[])):
        vs=[local(x,y) for x,y in zip(r[0][::2],r[0][1::2])]
        if not any(-20<x<20 and -24<y<33 for x,y in vs):continue
        print(k,i,len(vs),' '.join('%0.1f,%0.1f'%v for v in vs if -22<v[0]<22 and -26<v[1]<35)[:155])
 print(list(d['s']))

