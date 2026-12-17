// Ground surfaces are split along both grid axes and the diagonal of each
// DEM square. This avoids burying steps, crosswalks and lane paint in slopes.
function floorFace(poly,h,col,k){
 const tint=rgb(col),scale=repeats[k]||1
 function clip(p,axis){
  if(p.length<3)return
  for(;axis<3;axis++){
   let lo=Infinity,hi=-Infinity
   for(const q of p){
    const v=axis===2?q.x-q.y:axis===0?q.x:q.y
    lo=min(lo,v);hi=max(hi,v)
   }
   let edge=9*(floor((lo+.000001)/9)+1)
   if(hi<edge+.000001)continue
   if(hi-lo>18)edge=9*round((hi+lo)/18)
   const a=[],b=[]
   let r=p[p.length-1],f=(axis===0?r.x:axis===1?r.y:r.x-r.y)-edge
   for(const q of p){
    const d=(axis===0?q.x:axis===1?q.y:q.x-q.y)-edge
    if(f<-.0000001&&d>.0000001||f>.0000001&&d<-.0000001){
     const t=f/(f-d),v={x:mix(r.x,q.x,t),y:mix(r.y,q.y,t)}
     a.push(v);b.push(v)
    }
    if(d<.0000001)a.push(q)
    if(d>-.0000001)b.push(q)
    f=d;r=q
   }
   clip(a,axis);clip(b,axis);return
  }
  const m=bucket(k,p[0].x,p[0].y),i=m.p.length/3
  for(const q of p){
   m.p.push(q.x,terrain(q.x,q.y)+h,q.y);m.c.push(tint.r,tint.g,tint.b);m.uv.push(q.x/scale,-q.y/scale)
  }
  for(let j=2;j<p.length;j++)m.ix.push(i,i+j-1,i+j)
 }
 clip(poly,0)
}
function pave(r,h,c,k='plain'){
 const [p,ix]=tessellate(r)
 for(const [a,b,d]of ix)floorFace([p[a],p[d],p[b]],h,c,k)
}
function ribbon(x,z,X,Z,w,col,h,k='plain',offset=0){
 const l=hypot(X-x,Z-z);if(l<.01)return
 const u=(Z-z)/l,v=(x-X)/l
 const pt=(a,b,d)=>({x:a+u*(offset+d),y:b+v*(offset+d)})
 floorFace([pt(x,z,-w/2),pt(x,z,w/2),pt(X,Z,w/2),pt(X,Z,-w/2)],h,col,k)
}
function segments(p,cb){
 for(let j=2;j<p.length;j+=2)cb(p[j-2],p[j-1],p[j],p[j+1],j)
}
const style={
 park:[.009,'8eae67','grass'],wood:[.016,'638854','grass'],grass:[.022,'90b360','grass'],green:[.024,'75a75c','grass'],
 water:[.034,'599fae','glass'],sand:[.046,'d7c29f','grit'],bed:[.055,'866a53','grit'],garden:[.056,'7f9443','grass'],
 sportgrass:[.026,'70a053','grass'],turf:[.051,'679e63','grass'],track:[.064,'b96653','asphalt'],dirt:[.06,'ba8262','grit'],
 blue:[.068,'4670a3','asphalt'],court:[.065,'7b8485','asphalt'],lot2:[.043,'82868b','asphalt'],lot:[.058,'797e81','asphalt'],
 osmwalk:[.079,'d7cbb4','concrete'],plaza:[.069,'d4bfa4','stone'],pad:[.084,'ccbfa7','concrete'],
 path:[.103,'d8ceba','concrete'],brickway:[.106,'c68d76','brick'],bitumen:[.101,'878888','asphalt'],stoneway:[.105,'b7b3a9','stone'],
 curb:[.134,'cbc7ba','concrete'],gravel:[.118,'b9aa8a','grit'],road:[.14,'70737a','asphalt'],osmroad:[.126,'72757a','asphalt'],
 white:[.198,'fff9df'],sportpaint:[.162,'fff9e8'],yellow:[.168,'f8c24a']
}
const angleStad=-.784899405,sx=748.10938,sz=-1579.51948,sy=terrain(sx,sz)
function relative(x,z,a,b,t){return [(x-a)*cos(t)+(z-b)*sin(t),(z-b)*cos(t)-(x-a)*sin(t)]}
function gradeStadium(){
 for(let j=29;j<78;j++)for(let i=312;i<359;i++){
  const [x,z]=relative(i*9-2268,j*9-2070,sx,sz,angleStad)
  let f=clamp(max(abs(x)-56,abs(z)-149)/20,0,1)
  dem[j][i]=mix(sy+baseY,dem[j][i],f)
 }
}
function land(){
 gradeStadium()
 section='Ground';frame()
 for(let j=0;j<422;j++)for(let i=0;i<504;i++){
  let x=i*9-2268,z=j*9-2070
  const v=rgb(pick(['91b164','93b568','96b66a','94b565'])),b=bucket('grass',x,z),a=b.p.length/3
  for(const [u,w]of [[x,z],[x,z+9],[x+9,z+9],[x+9,z]])vert(b,[u,terrain(u,w),w],v,u/8,w/8)
  b.ix.push(a,a+1,a+2,a,a+2,a+3)
 }
 flush()
}
function groundLayer(k){
 section='Pavement';lod=['sportpaint','yellow','curb'].includes(k)?2:0
 for(const r of data.s[k]||[])pave(r,...style[k])
 flush();lod=0
}
const bridges=[]
function paintRoads(){
 section='Pavement';lod=2
 for(const [i,p] of data.decals)segments(p,(a,b,x,z)=>ribbon(a,b,x,z,i===8?.19:.104,i===3?'eee4c3':'fbf6e7',i===3?.086:i===11?.112:.195))
 const lights=data.points.filter(t=>t[0]==='traffic_signals')
 for(const r of data.paint.cross)pave(r,.185,'f8f4df')
 for(const [idx,[name,w,p,kind]]of data.roads.entries()){
  const [oneway,lanes]=data.paint.lanes[idx]||[0,0]
  if(!/^(primary|secondary|tertiary|trunk)$/.test(kind)||w<6)continue
  segments(p,(a,b,x,z,j)=>{
   const d=hypot(x-a,z-b)
   if(d<.38)return
   const v=(x-a)/d,u=(z-b)/d
   let start=0,end=d
   for(let [,X,Z]of lights){
    if(hypot(X-a,Z-b)<6)start=6
    if(hypot(X-x,Z-z)<6)end=d-6
   }
   if(start>end)return
   if(oneway){
    for(let i=1;i<lanes;i++)for(let t=start;t<end-.55;t+=8.6)
     ribbon(a+t*v,b+t*u,a+min(t+3.08,end)*v,b+min(t+3.08,end)*u,.127,'fbf7e5',.17,'plain',(i-lanes/2)*3.19)
    return
   }
   for(let f of [-1,1])ribbon(a+start*v,b+start*u,a+end*v,b+end*u,.108,'f2be59',.166,'plain',f*.112)
   if(w>10.4)for(let t=start;t<end-1;t+=8.8)
    for(let f of [-1,1])ribbon(a+v*t,b+u*t,a+v*min(t+3.25,end),b+u*min(t+3.25,end),.135,'f8f6ed',.17,'plain',f*3.32)
  })
 }
 lod=0
 // Keep the ride's wheel tracks paved, even where the two survey edges
 // terminate differently. Place this below both measured road layers.
 for(let j=1;j<data.loop.points.length;j++){
  const [a,b]=data.loop.points[j-1],[x,z]=data.loop.points[j],l=hypot(x-a,z-b)
  if(l<.05)continue
  const dx=(x-a)*.82/l,dz=(z-b)*.82/l
  ribbon(a-dx,b-dz,x+dx,z+dz,5.84,'73777c',.114,'asphalt')
 }
 flush();frame()
}
function deckHeight(x,z,feet){
 let best=terrain(x,z)+.143
 for(const q of bridges){
  if(x<q.x||x>q.X||z<q.z||z>q.Z)continue
  const d=(x-q.a)*q.u+(z-q.b)*q.v,r=(z-q.b)*q.u-(x-q.a)*q.v
  if(abs(r)>q.half||d<(q.west?r*q.A-.012:0)||d>q.L+(q.west?-r*q.B+.012:0))continue
  const y=q.at(d,r)
  if(feet!=null&&feet<y-.9&&y-best>1.2)continue
  best=max(best,y)
 }
 return best
}
function overpasses(){
 westgate()
 section='Bridges'
 for(const [kind,w,name,p] of data.bridges){
  const a=p[0],b=p[1],x=p.at(-2),z=p.at(-1),L=hypot(x-a,z-b)
  const car=/secondary|primary/.test(kind)
  if(L<4||kind==='cycleway'&&a>-380&&a< -194&&b>424&&b<556)continue
  const u=(x-a)/L,v=(z-b)/L,half=car?w/2+.75:max(1,w/2)
  const A=terrain(a,b),B=terrain(x,z),angle=atan2(v,u)
  const at=(d,r)=>{let g=terrain(a+u*d-v*r,b+v*d+u*r),t=d/L
   return mix(g,max(g,mix(A,B,t)+sin(pi*t)*(L>36?1.1:.24)),min(1,d/3.5,(L-d)/3.5))+.152}
  bridges.push({x:min(x,a)-half,z:min(z,b)-half,X:max(x,a)+half,Z:max(z,b)+half,a,b,u,v,half,L,at})
  frame(a,0,b,angle)
  const N=ceil(L/1.1),pt=(d,r,h=0)=>[d,at(d,r)+h,r]
  for(let j=0;j<N;j++){
   const d=L*j/N,e=L*(j+1)/N
   for(let h=-half;h<half-.001;h+=1.25){
    let k=min(half,h+1.25)
    quad(pt(d,h),pt(e,h),pt(e,k),pt(d,k),car?'797e83':'c9bfa9',car?'asphalt':'concrete')
   }
   for(const r of [-half,half]){
    quad(pt(d,r),pt(e,r),pt(e,r,-.48),pt(d,r,-.48),'968f84')
    for(const h of [.56,1.07])rod(pt(d,r,h),pt(e,r,h),.044,'415462',5)
    if(j%2===0)rod(pt(d,r),pt(d,r,1.09),.064,'415462',5)
   }
   if(car)quad(pt(d,-.1,.034),pt(e,-.1,.034),pt(e,.1,.034),pt(d,.1,.034),'f3c047')
  }
 }
 flush();frame()
}
