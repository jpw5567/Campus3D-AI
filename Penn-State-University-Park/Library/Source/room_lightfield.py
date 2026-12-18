"""Bake local contact shading and the reach of window light, in meters.
The campus time control mixes daylight and fixture light at run time.
"""
from base64 import b64encode
from pathlib import Path
import numpy as np, math, scipy.ndimage as ndi, json
def prepare(room):
    # Compact JSON preserves the shared campus coordinate system.
    def compact(a):
        if isinstance(a,(float,np.floating)): return round(float(a),5)
        if isinstance(a,(tuple,list)):return [compact(x) for x in a]
        if isinstance(a,dict):return {k:compact(x) for k,x in a.items()}
        return a
    r=compact(room)
    left,right,start,end=r['bounds']
    high=min(6.5 if "creamInside" in r.get("labels",{}) else 15 if r.get("shell") else 7,max(y+h/2 for x,z,y,w,d,h,c,*rest in r['boxes']))
    origin=np.array([left-.21,-.21,start-.21])
    extent=np.array([right+.21,high+.24,end+.21])-origin
    cell=max(.047,(extent.prod()/1250000)**(1/3))
    shape=np.ceil(extent/cell).astype(int)
    solid=np.zeros(tuple(shape),dtype=np.float32)
    for x,z,y,w,d,h,c,*rest in r['boxes']:
        if c[:1] in ['%','!']:continue
        if min(w,h,d)<.017 and max(w,h,d)<.6:continue
        theta=rest[0] if rest else 0
        if theta:
            co,si=abs(math.cos(theta)),abs(math.sin(theta))
            w,d=w*co+d*si,d*co+w*si
        mid=(np.array([x,y,z])-origin)/cell
        half=np.maximum(np.array([w,h,d])/cell,.7)*.5
        lo=np.maximum(0,np.floor(mid-half+.5).astype(int))
        hi=np.minimum(shape,np.floor(mid+half+.5).astype(int))
        if np.any(hi<=lo):continue
        solid[tuple(slice(a,b) for a,b in zip(lo,hi))]=1
    # Sample air just beyond each surface in the shader. Two blurs retain
    # contact details and spread deeper shade into recesses.
    field=np.clip(1.-.90*ndi.gaussian_filter(solid,.094/cell,mode='constant')-.73*ndi.gaussian_filter(solid,.37/cell,mode='constant'),.24,1)
    # Directly sample the sky contribution along paths to daylight openings.
    dims=[int(x) for x in shape]
    sun=np.zeros_like(solid)
    ii=np.ogrid[tuple(slice(0,x) for x in shape)]
    lamps=r.get('daylights',[])[:6]
    for x,z,y,v in lamps:
        window=(np.array([x,y,z])-origin)/cell
        a,b,c=[(k+.5-window[i])*cell for i,k in enumerate(ii)]
        length=a*a+b*b*.58+c*c
        value=v/(1.+.185*length)
        # Five samples suppress "light through walls". The room end of a ray
        # can start against furnishings, so give occlusion a little tolerance.
        occ=np.zeros_like(solid)
        for t in (.13,.26,.4,.55,.73,.87):
            at=[np.clip(np.rint((1-t)*k+t*(window[i]-.5)).astype(int),0,shape[i]-1) for i,k in enumerate(ii)]
            occ+=solid[tuple(at)]
        sun+=value*np.maximum(.035,1.-.79*occ)
    sky=ndi.gaussian_filter(np.minimum(1.,sun),.17/cell)
    if r.get('shell'):field=np.clip(.54+.47*field,.45,1)
    pixels=np.round(np.stack([field,sky],axis=-1).transpose(2,1,0,3)*127).astype(np.uint8)*2
    r['field']={'size':dims,'start':origin.round(5).tolist(),'span':(shape*cell).round(6).tolist(),'data':b64encode(pixels.tobytes()).decode()}
    r['study']=True
    return r
