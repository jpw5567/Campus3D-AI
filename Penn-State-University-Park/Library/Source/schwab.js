// 2025 roof and step survey, Old Main stair foot datum. One shared campus frame.
const schX=109.24,schZ=158.23,schA=.793
const schWorld=(a,b)=>[schX+cos(schA)*a-sin(schA)*b,schZ+sin(schA)*a+cos(schA)*b]
const inSch=(a,b)=>relative(a,b,schX,schZ,schA)
const schBins=new Map(),schRails=new Map(),schMat={},schLight=vec(schX,10,schZ)
const schPoles=[[-2.76,21.556,24.8],[2.76,21.556,24.8],[0,27.681,29.423]]
function onSchRail(x,z,r=.152){
 for(const [u,a,b] of schPoles){
  if(abs(x-u)>r||z<a||z>b)continue
  const h=surfaceTop(schRails,u,z)
  if(Number.isFinite(h))return {a:u,b:z,h,name:'Schwab handrail'}
 }
}
function schFloor(x,z,base){
 if(abs(x-schX)>43||abs(z-schZ)>43)return base
 const [a,b]=inSch(x,z),f=surfaceTop(schBins,a,b),rail=onSchRail(a,b)
 return max(base,oldBase+f,rail?oldBase+rail.h:-Infinity)
}
function schMove(dx,dz){
 if(room||abs(p.x-schX)>38||abs(p.z-schZ)>38)return false
 const [u,v]=inSch(p.x,p.z)
 if(abs(u)>22||v>31||v< -23)return false
 const c=cos(schA),s=sin(schA),a=dx*c+dz*s,b=dz*c-dx*s
 const rail=onSchRail(u,v)
 if(rail&&p.grounded&&abs(p.y-oldBase-rail.h)<.03&&abs(a)<.32*abs(b)){dx=-s*b;dz=c*b}
 function move(ex,ez){
  if(abs(ex)+abs(ez)<.000001)return false
  const x=p.x+ex,z=p.z+ez
  if(collision(x,z,p.y,mode==='kart'?.85:.143)||groundAt(x,z,p.y)>p.y+(p.grounded?.316:.18))return false
  p.x=x;p.z=z;return true
 }
 if(!move(dx,dz)&&!move(-s*b,c*b))move(c*a,s*a)
 return true
}
function schSurfaces(){
 const rnd=prng(289),tile=fabric(512,(g,n)=>{
  g.fillStyle='#ded4c5';g.fillRect(0,0,n,n)
  for(let j=0;j<24;j++){
   for(let i=-1;i<5;i++){
    const l=232+rnd()*22
    g.fillStyle='rgb('+l+','+(l-2)+','+(l-5)+')'
    g.fillRect((i+j%2*.5)*n/5,j*n/24+1.63,n/5-1.67,n/24-1.54)
   }
  }
  variation(g,n,rnd,.044)
  for(let j=0;j<23000;j++){coat(g,rnd()*230,.09);g.fillRect(rnd()*n,rnd()*n,1,1)}
 })
 const leaded=fabric(512,(g,n)=>{
  const gr=g.createLinearGradient(0,0,0,n)
  gr.addColorStop(0,'#6a8597');gr.addColorStop(.53,'#405966');gr.addColorStop(1,'#233438')
  g.fillStyle=gr;g.fillRect(0,0,n,n)
  for(let i=0;i<9;i++)for(let j=0;j<6;j++){
   const w=n/9,h=n/6,x=w*i,y=h*j
   g.fillStyle='rgba(1,15,22,'+(rnd()*.27)+')';g.fillRect(x,y,w,h)
   for(let k=0;k<2;k++){
    const t=3+k*4,r=6
    g.strokeStyle=k?'#95a9a9':'#88a0a5';g.lineWidth=k?1.6:2.3
    g.beginPath();g.moveTo(x+t+r,y+t);g.lineTo(x+w-t-r,y+t);g.lineTo(x+w-t,y+t+r)
    g.lineTo(x+w-t,y+h-t-r);g.lineTo(x+w-t-r,y+h-t);g.lineTo(x+t+r,y+h-t)
    g.lineTo(x+t,y+h-t-r);g.lineTo(x+t,y+t+r);g.closePath();g.stroke()
   }
  }
 })
 const matFor=(k,opts)=>schMat[k]=new T.MeshLambertMaterial({vertexColors:true,side:T.DoubleSide,shadowSide:T.BackSide,...opts})
 matFor('Brick',{map:tile});matFor('Lead',{map:leaded});matFor('Glass',{});matFor('Globe',{})
 matFor('Trim',{});matFor('Solid',{});matFor('Slate',{})
 matFor('Paving',{map:mat.siteGrit.map})
 mallMaterials(matFor)
 // Approximate window reflections from view angle without a second scene render.
 schMat.Glass.onBeforeCompile=shader=>{
  shader.uniforms.rcReflection={value:mat.glass.map}
  shader.uniforms.rcSkyStrength={value:time>=3?.013:.283}
  schMat.Glass.sky=shader.uniforms.rcSkyStrength
  shader.fragmentShader='uniform sampler2D rcReflection; uniform float rcSkyStrength;\n'+shader.fragmentShader
  shader.fragmentShader=shader.fragmentShader.replace('#include <opaque_fragment>',`
   vec3 R=reflect(-normalize(vViewPosition),normal);
   vec3 axis=inverseTransformDirection(R,viewMatrix);
   vec2 sampleAt=vec2(atan(axis.x,axis.z)*.77,clamp(.27+.86*axis.y,.05,.98));
   vec3 reflection=texture2D(rcReflection,sampleAt).rgb;
   outgoingLight+=rcSkyStrength*(reflection*vec3(.86,.94,1.0)+vec3(.025,.059,.094)*smoothstep(-.24,.72,axis.y));
   #include <opaque_fragment>`)
 }
}
function schClimate(){
 if(!schMat.Glass)return
 const night=time>=3,amount=night?(time===5?.1:time===3?.32:.73):0
 if(bo.fill)bo.fill.intensity=time===5?.18:night?2.6:5.1
 if(schMat.Glass.sky)schMat.Glass.sky.value=night?.013:.283
 schMat.Glass.emissive.setHex(night?0x040604:0x111822)
 schMat.Lead.emissive.setHex(night?0x010304:0x090f16)
 schMat.Globe.emissive.setHex(night?0xffdea1:0x453d29)
 schMat.Globe.emissiveIntensity=night?1.61:.4
 schMat.Trim.emissive.setHex(0x8a6037);schMat.Trim.emissiveIntensity=amount*.116
 schMat.Brick.emissive.setHex(0xa96f4e);schMat.Brick.emissiveIntensity=amount*.116
 schMat.Slate.color.setRGB(...(weather>=4?[3.78,3.5,3.36]:[1,1,1]))
 for(const [o,l]of schLights)o.visible=night,o.intensity=(time===5?.57:time===3?.78:1)*l
}
function schSign(x,y,z,w,h,angle,historic=false){
 const canvas=document.createElement('canvas');canvas.width=512;canvas.height=historic?660:280
 const g=canvas.getContext('2d')
 g.fillStyle=historic?'#283c54':'#222329';g.fillRect(0,0,512,canvas.height)
 g.textAlign='center';g.fillStyle='#f8f4e6'
 if(historic){
  g.strokeStyle='#e1e5de';g.lineWidth=9;g.strokeRect(8,8,496,644)
  g.font='bold 38px Georgia';g.fillText('SCHWAB AUDITORIUM',256,98,454)
  g.font='bold 26px Arial'
  ;['THE FIRST CAMPUS BUILDING','TO BE FINANCED BY A PRIVATE','GIFT. CHARLES M. SCHWAB','CONTRIBUTED $150,000 FOR','THIS BEAUX-ARTS BUILDING,','COMPLETED IN 1903.','','PENN STATE ALUMNI ASSOCIATION'].forEach((l,i)=>g.fillText(l,256,194+i*51,445))
 }else{
  g.font='59px Arial';g.fillText('SCHWAB',256,125);g.fillText('AUDITORIUM',256,197)
 }
 const m=new T.CanvasTexture(canvas);m.colorSpace=T.SRGBColorSpace;m.anisotropy=4
 const [u,v]=schWorld(x,y),o=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshLambertMaterial({map:m}))
 o.rotation.y=-angle-schA;o.position.set(u,z+oldBase,v);o.receiveShadow=true;scene.add(o)
}
const schLights=[]
function buildSchwab(){
 frame(schX,oldBase,schZ,schA)
 schSurfaces()
 const bins={},layers=[{n:0,parts:data.schwab,levels:data.schAo},{n:20,parts:data.carnegie,levels:data.caAo},...additions]
 for(const owner of layers){
 let q=0
 const ao=owner.levels?atob(owner.levels):''
 for(const [part,groups] of Object.entries(owner.parts)){
   const n=parseInt(part)
   if(n>=40)frame(owner.x,oldBase,owner.z,owner.a)
   else if(n>=20)frame(caX,oldBase,caZ,caA)
   for(const [label,[vertices,faces]]of Object.entries(groups)){
    const [code,role]=label.split(' ')
    if(n===7||n===13||n===10&&role==='Paving'||n===12&&/Granite|Marker|Edging|Joint/.test(role))addFloor(vertices,faces,schBins)
    if(n===8)addFloor(vertices,faces,schRails)
    if(n>=30&&n<40&&role==='Paving')addFloor(vertices,faces,caBins)
    if(n>=40&&(role==='Paving'||role==='Turf'))addFloor(vertices,faces,owner.bins)
    const key=schMat[role]?role:'Solid'
    const leaf=n===54?-1:n===55?1:0
    const b=bins[owner.n+'/'+key+'/'+leaf]??={key,leaf,owner,p:[],uv:[],colors:[],ao:[]}
    const tint=rgb(key==='Lead'?'f5fafa':code),vs=vertices.map(([x,y,z])=>world(x,z,y))
    for(const [i,j,k]of faces){
     const a=vertices[i],u=vertices[j],v=vertices[k]
     const ax=u[0]-a[0],ay=u[1]-a[1],az=u[2]-a[2],bx=v[0]-a[0],by=v[1]-a[1],bz=v[2]-a[2]
     const nx=ay*bz-az*by,ny=az*bx-ax*bz
     const fac=abs(nx)>abs(ny)?1:0,dim=fac?.337:.3184
     for(const m of [i,k,j]){
      const p=vertices[m],xyz=vs[m]
      b.p.push(...xyz)
      if(key==='Lead'){
        const offset=fac?4.325:4.81
        const val=p[fac]-round(p[fac]/offset)*offset
        b.uv.push(val*dim+.5,(p[2]-8.29)/2.73)
      }else if(key==='Paving'||key==='Floor'||key==='Turf')b.uv.push(p[0]/2.11,(p[1]+p[2]*.4)/2.11)
      else b.uv.push(p[fac]/1.55,p[2]/1.55)
      let f=ao?ao.charCodeAt(q++)/255:1
      if(Math.hypot(nx,ny,ax*by-ay*bx)>1.6)f=.65+.35*f
      b.colors.push(tint.r,tint.g,tint.b);b.ao.push(f)
     }
    }
   }
 }
 delete owner.parts;delete owner.levels
 }
 const toggles=[]
 for(const b of Object.values(bins)){
   const k=b.key
   const g=new T.BufferGeometry()
   for(const [name,values,n]of [['position',b.p,3],['color',b.colors,3],['uv',b.uv,2]])g.setAttribute(name,new T.Float32BufferAttribute(values,n))
   const original=g.attributes.color.array.slice(),occ=new Float32Array(b.ao)
   const shade=()=>{const a=g.attributes.color;for(let i=0;i<a.array.length;i++)a.array[i]=original[i]*(occlusionOn?occ[floor(i/3)]:1);a.needsUpdate=true}
   shade();toggles.push(shade)
   g.computeVertexNormals();g.computeBoundingSphere()
   const m=new T.Mesh(g,schMat[k]);m.name='Schwab Auditorium';m.userData={kind:'schwab',level:0}
   m.castShadow=k!=='DoorGlass';m.receiveShadow=true;m.matrixAutoUpdate=false
   if(b.leaf){
     const hinge=new T.Group(),[x,z]=bo.pt(b.leaf*.596,4.843)
     hinge.position.set(x,oldBase+5.05,z);g.translate(-x,-oldBase-5.05,-z)
     hinge.add(m);scene.add(hinge);leafNodes.push([hinge,b.leaf])
   }else{scene.add(m);meshes.push(m)}
 }
 schMat.Solid.applyAO=()=>toggles.forEach(f=>f())
 delete data.schwab;delete data.schAo;delete data.carnegie;delete data.caAo
 mallSite();caSite();frame(schX,oldBase,schZ,schA)
 // Courtyard bounds leave the recessed exterior corners and stair edges accessible.
 const box=(u,v,w,d,h,name='Schwab Auditorium')=>localSolid(u,v,w,d,-30,oldBase+h,name)
 box(0,0,24.48,23,17.18)
 for(const s of [-1,1]){
  box(0,s*15.595,27.94,8.99,17.18)
  box(0,s*20.365,16.87,s>0?.742:1.714,17.18)
  if(s>0)for(const x of [-7.588,-2.405,2.405,7.588])box(x,21.005,1.58,.706,17.18)
  box(s*7.793,21.744,.51,.51,7.263,'Globe lamps')
  box(s*8.58,27.951,.206,.206,6.081,'Mall lamp')
 }
 box(14.86,2.087,5.23,18.56,3.814,'Basement terrace')
 for(const [x,y,w,d,theta,top] of data.bench||[]){
  const [u,v]=schWorld(-13.57-y,x-.12)
  rect(u,v,schA+pi/2+theta,w,d,-30,oldBase+2.83+top,'Atherton memorial')
 }
 schSign(12.467,20.295,6.56,1.805,1.012,0)
 schSign(-14.182,13.353,6.551,1.832,.989,pi/2)
 const [mx,mz]=schWorld(13.6,27.193)
 schSign(13.6,27.261,terrain(mx,mz)+.143-oldBase+1.561,.685,.9,0,true)
 frame()
 for(const s of [-1,1]){
  const [x,z]=schWorld(7.72*s,22.04)
  const o=new T.PointLight(0xffdfbe,0,8,1.55)
  o.position.set(x,oldBase+7.054,z);scene.add(o);schLights.push([o,19.5])
 }
}
