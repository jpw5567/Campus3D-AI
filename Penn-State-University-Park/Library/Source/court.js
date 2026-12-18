// Shared triangle floor. Register the source surface in local metres, before
// the renderer releases its authoring data. The grid holds triangle indices.
const surfaceBins=new Map(),railBins=new Map()
// Each square plinth is one step up from the terrace. Its top is made
// of two triangles. Only the shaft should obstruct horizontal movement.
const columnRadius=.67
function registerPortico(vertices,faces){
 const caps=new Set()
 for(const [a,b,c] of faces){
  const [x,y,h]=vertices[a],[u,v,k]=vertices[b],[s,t,l]=vertices[c]
  if(h<=2.4||h>=3||h!==k||h!==l)continue
  // Exclude the much smaller triangles closing the turned mouldings.
  if((u-x)*(t-y)-(v-y)*(s-x)<1)continue
  const x0=min(x,u,s),x1=max(x,u,s),y0=min(y,v,t),y1=max(y,v,t)
  const id=x0+','+y0
  if(caps.has(id))continue
  caps.add(id)
  // Include the 22 mm bevel and allow a shoe to overhang it by 4 cm.
  const d=.062
  addFloor([[x0-d,y0-d,h],[x1+d,y0-d,h],[x1+d,y1+d,h],[x0-d,y1+d,h]],[[0,1,2],[0,2,3]])
  const ring=[]
  for(let j=0;j<32;j++){
   const [X,,Z]=world((x0+x1)/2+columnRadius*cos(j*pi/16),0,(y0+y1)/2+columnRadius*sin(j*pi/16))
   ring.push(X,Z)
  }
  solid([ring],oy+2.409,oy+14.3,'Column')
 }
}
function addFloor(vertices,faces,grid=surfaceBins){
 for(const [i,j,k] of faces){
  const [x,y,h]=vertices[i], [x1,y1,h1]=vertices[j], [x2,y2,h2]=vertices[k]
  const a=x1-x,b=y1-y,c=x2-x,d=y2-y,D=a*d-b*c
  if(abs(D)<.0000001)continue
  const t=[x,y,h,d/D,-c/D,-b/D,a/D,h1-h,h2-h]
  for(let u=floor(min(x,x1,x2)-.0001);u<=floor(max(x,x1,x2)+.0001);u++)
   for(let v=floor(min(y,y1,y2)-.0001);v<=floor(max(y,y1,y2)+.0001);v++){
    const id=u*128+v
    if(!grid.has(id))grid.set(id,[])
    grid.get(id).push(t)
   }
 }
}
function surfaceTop(grid,x,y){
 let top=-Infinity
 const bin=grid.get(floor(x)*128+floor(y))
 if(!bin)return top
 for(const t of bin){
  const dx=x-t[0],dy=y-t[1],a=t[3]*dx+t[4]*dy,b=t[5]*dx+t[6]*dy
  if(a>=-.000001&&b>=-.000001&&a+b<=1.000001)top=max(top,t[2]+a*t[7]+b*t[8])
 }
 return top
}
function courtHeight(x,y){
 let top=surfaceTop(surfaceBins,x,y)
 // Fill only the thin mortar gaps between adjacent treads and caps.
 if(y>=25&&y<30.02&&abs(x)<4)top=max(top,.15*clamp(ceil((30.02-y)/.3125),1,16))
 if(y>=25&&y<30.114&&abs(abs(x)-4.17)<.1825)top=max(top,.225+.48*(30.108-y))
 return top
}
// The closest point on a rail provides the support height from its actual
// triangles. Give a shoe room to land, then centre it on the pipe only once.
const railPaths=[
 ...[-3.86,-1.32,1.32,3.86].map(u=>[u,24.8,0,1,5.4,'Stair rail']),
 ...[-.832,-.503,.51,.832].map(a=>[26.75*sin(a),21+26.75*cos(a),sin(a),cos(a),1.28,'Plaza rail'])
]
function barAt(u,v,r=.16,feet=Infinity){
 if((v<0&&v>=-9&&abs(abs(u)-12.75)<2.3)||(v>0&&v<13&&abs(u)>35&&abs(u)<42)){
  let best=null,limit=r*r
  for(const line of data.sideRails){
   // The high east landing guard crosses above the lower approach.
   if(u>36&&feet<oldBase+1.36&&line[0][0]>36&&line[0][2]>3&&abs(v-7.031)<1.035)continue
   for(let j=1;j<line.length;j++){
    const [x,y,z]=line[j-1],[x1,y1,z1]=line[j]
    const dx=x1-x,dy=y1-y,len=hypot(dx,dy),du=dx/len,dv=dy/len
    const t=clamp((u-x)*du+(v-y)*dv,0,len),a=x+t*du,b=y+t*dv
    const d=(u-a)**2+(v-b)**2
    if(d>limit)continue
    limit=d;best={a,b,du,dv,h:mix(z,z1,t/len)+.037,name:'Side handrail'}
   }
  }
  return best
 }
 if(v<23||v>49||abs(u)>23)return
 for(const [x,y,du,dv,len,name]of railPaths){
  const d=clamp((u-x)*du+(v-y)*dv,0,len)
  const a=x+d*du,b=y+d*dv
  if((a-u)**2+(b-v)**2>r*r)continue
  const h=surfaceTop(railBins,a,b)
  if(Number.isFinite(h))return {a,b,du,dv,h,name}
 }
}
function landOnBar(){
 if(mode!=='walk'||room||abs(p.x-oldX)>60||abs(p.z-oldZ)>60)return
 const bar=barAt(...relative(p.x,p.z,oldX,oldZ,oldA))
 if(bar&&abs(p.y-oldBase-bar.h)<.01)[p.x,p.z]=toSite(bar.a,bar.b)
}
function walkCourt(dx,dz){
 if(room||abs(p.x-oldX)>68||abs(p.z-oldZ)>68)return false
 const [u,v]=relative(p.x,p.z,oldX,oldZ,oldA)
 if(v<14||v>55||abs(u)>37)return false
 // Small steering errors along the pipe are forgiving. A deliberate
 // lateral input or a jump always releases the player.
 if(mode==='walk'&&p.grounded){
  const bar=barAt(u,v)
  if(bar&&abs(p.y-oldBase-bar.h)<.01){
   const tx=bar.du*cos(oldA)-bar.dv*sin(oldA),tz=bar.du*sin(oldA)+bar.dv*cos(oldA)
   const along=dx*tx+dz*tz
   if(abs(dx*tz-dz*tx)<.32*abs(along)){dx=tx*along;dz=tz*along}
  }
 }
 const tryDelta=(x,z,slide=false)=>{
  if(abs(x)+abs(z)<1e-8)return false
  let X=p.x+x,Z=p.z+z
  const r=mode==='kart'?.86:.16
  const hit=collision(X,Z,p.y,r)
  if(hit){
   if(!slide||mode!=='walk'||hit.name!=='Column')return false
   // Preserve the tangential part of the step, even with long frames.
   // Recheck the new position so a slide cannot bypass a nearby wall.
   const a=X-hit.mx,b=Z-hit.mz,len=hypot(a,b)
   if(len<1e-8)return false
   const scale=(columnRadius+r+.001)/len
   X=hit.mx+a*scale;Z=hit.mz+b*scale
   if(collision(X,Z,p.y,r))return false
  }
  if(groundAt(X,Z,p.y)>p.y+(p.grounded?.315:.15))return false
  p.x=X;p.z=Z;return true
 }
 if(tryDelta(dx,dz,true))return true
 // Slide along the building axes so that a rotated stair does not catch feet.
 const c=cos(oldA),s=sin(oldA),a=dx*c+dz*s,b=dz*c-dx*s
 if(!tryDelta(-s*b,c*b))tryDelta(c*a,s*a)
 return true
}
function clipCourt(b){
 clipRect(b,-15.6,-6.44,20.32,21.56,23,38,154,170,true)
 clipRect(b,-24,24,29.8,53,181,235,170,222)
 // Clip walk layers as well as bare terrain. Avoid reprocessing distant tiles.
 if(!b.p.some((x,i)=>i%3===0&&x>149&&x<229&&b.p[i+2]>124&&b.p[i+2]<182))return
 clipRect(b,36,40.29,5.989,8.073,208,217,141,149)
 for(const s of [-1,1]){
   const edge=s>0?18.69:18.45
   clipRect(b,s>0?11.715:-edge,s>0?edge:-11.715,-8.145,-1.085,152,199,139,185)
 }
 clipRect(b,8.629,11.57,-21.485,-1.078,158,192,137,165)
}
function clipRect(b,x0,x1,y0,y1,west,east,north,south,isCarnegie=false){
 // Subtract one rectangle from the broad DEM and walk overlays. Interpolate
 // colour and texture coordinates at every boundary, including diagonal cuts.
 const p=b.p,prev=b.ix,ix=[],planes=[[0,x0,1],[0,x1,-1],[1,y0,1],[1,y1,-1]]
 const vertex=i=>{
  const k=i*3,x=p[k],z=p[k+2]
  return [...(isCarnegie?inCa(x,z):relative(x,z,oldX,oldZ,oldA)),x,p[k+1],z,b.c[k],b.c[k+1],b.c[k+2],b.uv[i*2],b.uv[i*2+1]]
 }
 const keep=poly=>{
  if(poly.length<3)return
  const i=b.p.length/3
  for(const a of poly){b.p.push(a[2],a[3],a[4]);b.c.push(a[5],a[6],a[7]);b.uv.push(a[8],a[9])}
  for(let j=1;j<poly.length-1;j++)ix.push(i,i+j,i+j+1)
 }
 for(let j=0;j<prev.length;j+=3){
  const a=prev[j],c=prev[j+1],d=prev[j+2],i=a*3,k=c*3,l=d*3
  if(max(p[i],p[k],p[l])<west||min(p[i],p[k],p[l])>east||max(p[i+2],p[k+2],p[l+2])<north||min(p[i+2],p[k+2],p[l+2])>south){
   ix.push(a,c,d);continue
  }
  let poly=[vertex(a),vertex(c),vertex(d)]
  for(const [axis,h,sign] of planes){
   if(poly.length<3)break
   const inside=[],outside=[]
   let f=poly[poly.length-1],s=(f[axis]-h)*sign
   for(const e of poly){
    const t=(e[axis]-h)*sign
    if((s>=0)!==(t>=0)){
     const hit=e.map((v,n)=>mix(f[n],v,s/(s-t)))
     inside.push(hit);outside.push(hit)
    }
    ;(t>=0?inside:outside).push(e);f=e;s=t
   }
   keep(outside);poly=inside
  }
 }
 b.ix=ix
}
function buildCourt(){
 const palette={Lawn:['grass','76994e'],Approach:['concrete','d8ceba'],Apron:['concrete','ded4c3'],
  Dividers:['grit','96887d'],Joints:['plain','aa9f90'],'Sweep steps':['concrete','d5cbbd'],
  Nosing:['plain','e6dcce'],Riser:['stone','ad9b89'],'Bed wall':['concrete','bcb29f'],
  Coping:['concrete','d4c7b6'],'Coping seam':['plain','887868'],Mulch:['mulchBed','ffffff'],
  Edging:['concrete','c7b9a7'],Guard:['plain','eeeae2']}
 const botanical={Sage:'657f48',Shade:'435f31',Heather:'ac8ecb',Violet:'775ca7',Cream:'fbf5df',Bin:'272329'}
 for(const [key,co]of Object.entries(botanical))palette[key]=['plain',co]
 const was=section
 section='Armillary court'
 for(const [key,[verts,faces]] of Object.entries(data.court)){
  if(key==='Guard')addFloor(verts,faces,railBins)
  if(!botanical[key]&&!['Guard','Riser','Coping seam','Joints','Dividers'].includes(key))addFloor(verts,faces)
  const [k,col]=palette[key],b=bucket(k,oldX,oldZ),base=b.p.length/3,v=rgb(col)
  for(const [u,w,h] of verts){
   const pos=world(u,h,w),s=repeats[k]||4
   if(key==='Bed wall'||key==='Riser')vert(b,pos,v,27*atan2(u,w-21)/s,h/s)
   else vert(b,pos,v,pos[0]/s,(pos[2]+h*.5)/s)
  }
  for(const [a,c,d]of faces)b.ix.push(base+a,base+d,base+c)
 }
 flush();section=was;delete data.court
 localSolid(5.29,29.52,.62,.62,oy-.5,oy+.86,'Litter bin')
}
