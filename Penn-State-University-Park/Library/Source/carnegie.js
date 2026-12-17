// Carnegie • the northwest bridge and the Pollock Road entrance have different heights.
const caX=8.526932,caZ=169.636105,caA=-.7745-pi/2,caBins=new Map(),caRails=new Map(),caLamp=vec(caX,10,caZ)
const caWorld=(a,b)=>[caX+cos(caA)*a-sin(caA)*b,caZ+sin(caA)*a+cos(caA)*b]
const inCa=(x,z)=>relative(x,z,caX,caZ,caA)
function caBar(a,b,r=.141){
 if(b>21.278&&b<24.583)for(const x of [-1.81,.12,2.05]){
  if(abs(x-a)>r)continue
  return {h:6.333-1.25*clamp((b-21.63)/2.61,0,1),x,z:b,name:'Mall stair rail'}
 }
 if(a>=15.43&&a<=25.42)for(const z of [-5.65,-3.07]){
  if(abs(z-b)>r)continue
  return {h:6.653-.025*(a-15.4),x:a,z,name:'Carnegie bridge rail'}
 }
}
function caFloor(x,z,h,feet){
 if(abs(x-caX)>43||abs(z-caZ)>43)return h
 const [a,b]=inCa(x,z),f=surfaceTop(caBins,a,b)
 if(!Number.isFinite(f))return h
 if(a>=14.8&&a<25.5&&b< -2.91&&b> -5.81&&feet!=null&&feet<oldBase+f-1&&oldBase+f-h>1.1)return h
 let foot=oldBase+f
 if(a< -6.4&&b>19.63&&b<21.58)return foot
 const rail=caBar(a,b)
 return max(h,foot,rail?oldBase+rail.h:-Infinity)
}
function caMove(dx,dz){
 if(room||abs(p.x-caX)>44||abs(p.z-caZ)>44)return false
 const [u,v]=inCa(p.x,p.z)
 if(abs(u)>31||abs(v)>31)return false
 const c=cos(caA),s=sin(caA),a=c*dx+s*dz,b=c*dz-s*dx
 function go(i,j){
  if(abs(i)+abs(j)<1e-7)return false
  const [x,z]=caWorld(u+i,v+j)
  if(collision(x,z,p.y,mode==='kart'?.76:.144)||groundAt(x,z,p.y)>p.y+(p.grounded?.312:.169))return false
  p.x=x;p.z=z;return true
 }
 const r=caBar(u,v)
 if(r&&p.grounded&&abs(p.y-oldBase-r.h)<.03){
  if(v>21&&abs(a)<abs(b)*.31&&go(r.x-u,b))return true
  if(u>15&&abs(b)<abs(a)*.31&&go(a,r.z-v))return true
 }
 if(!go(a,b)&&!go(a,0))go(0,b)
 return true
}
function caSite(){
 frame(caX,oldBase,caZ,caA)
 const box=(x,z,w,d,lo,hi,name='Carnegie Building')=>localSolid(x,z,w,d,oldBase+lo,oldBase+hi,name)
 box(0,-.48,30.80,30.93,-25,16.13)
 box(.1,17.56,28.8,5.50,-25,16.16)
 box(.12,20.51,10.24,.80,-25,16.16)
 box(-.08,-18.37,20.44,5.09,-25,16.16)
 for(const s of [-1,1])for(const d of [2.617,4.238])box(.12+s*d,21.293,1.15,1.15,5.4,14.43,'Column')
 box(-10.87,21.678,9.20,.203,-20,4.853,'Ramp guard')
 box(-6.349,20.94,.176,1.24,-20,4.11,'Ramp end')
 box(-11.1,24.878,3.701,.78,0,4.49,'Bellisario College')
 box(7.142,25.662,1.392,.657,0,5.22,'Recycling')
 for(const s of [-1,1])box(.12+s*5.677,24.637,.31,.31,0,8.037,'Mall lamp')
 // Use the observed names on separate, editable planes. The two inscriptions differ.
 function textAt(x,y,h,w,d,angle,line,stone=false){
  const surface=document.createElement('canvas');surface.width=1024;surface.height=Math.max(70,Math.round(1024*d/w))
  const g=surface.getContext('2d')
  const H=surface.height
  g.textAlign='center';g.textBaseline='middle'
  g.font=(stone?'':'500 ')+Math.round(H*.86)+'px '+(stone?'Georgia':'Arial')
  g.fillStyle=stone?'#fff7de':'#15171a'
  g.fillText(line,512,H*.53+1,1005)
  g.fillStyle=stone?'#897860':'#e4e0d7'
  g.fillText(line,512,H*.51,1005)
  const tex=new T.CanvasTexture(surface)
  tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
  const m=new T.Mesh(new T.PlaneGeometry(w,d),new T.MeshLambertMaterial({map:tex,transparent:true,depthWrite:false}))
  m.position.set(...world(x,h,y));m.rotation.y=-angle-caA;m.receiveShadow=true;m.name='Carnegie • '+line;scene.add(m)
 }
 textAt(.12,21.036,8.035,2.396,.241,0,'C A R N E G I E   B U I L D I N G')
 textAt(.12,21.207,9.588,2.334,.227,0,'•  A . D . M C M I I I  •',true)
 textAt(.12,22.206,14.727,7.721,.571,0,'C A R N E G I E    H A L L',true)
 textAt(-15.605,-13.548,5.287,1.512,.174,pi/2,'CARNEGIE BUILDING')
 textAt(15.605,-3.062,8.555,1.512,.174,-pi/2,'CARNEGIE BUILDING')
 const z0=terrain(...caWorld(-11.1,24.878))+.054-oldBase
 textAt(-11.1,25.271,z0+.526,3.024,.226,0,'DONALD P. BELLISARIO')
 textAt(-11.1,25.271,z0+.293,3.089,.179,0,'COLLEGE OF COMMUNICATIONS')
 for(const s of [-1,1]){
  const [x,z]=caWorld(.12+s*5.677,25.401)
  const lamp=new T.PointLight(0xffdcad,0,9,1.62)
  lamp.position.set(x,terrain(x,z)+3.448,z);scene.add(lamp);schLights.push([lamp,13.6])
 }
 const [x,z]=caWorld(.12,21.511)
 const l=new T.PointLight(0xffe1ba,0,8,1.7)
 l.position.set(x,oldBase+8.732,z);scene.add(l);schLights.push([l,11.85])
 frame()
}
