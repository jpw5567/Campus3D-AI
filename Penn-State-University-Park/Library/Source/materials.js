// Three texture sets generated once per session. Independent local seeds
// keep every placement and every game-world random decision fixed.
function prng(s){return ()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)}
let styleId=2
const sets=[],paintWeight={value:0}
function fabric(n,fn){
 const a=document.createElement('canvas');a.width=a.height=n
 fn(a.getContext('2d'),n)
 const m=new T.CanvasTexture(a)
 m.wrapS=m.wrapT=T.RepeatWrapping;m.colorSpace=T.SRGBColorSpace;m.anisotropy=4;return m
}
function leafShape(g,x,y,rx,ry,ang){
 g.beginPath();g.ellipse(x,y,rx,ry,ang,0,tau);g.fill()
}
function coat(g,v,alpha=1,b=0){
 const i=round(v)
 g.fillStyle='rgba('+i+','+round(i+b)+','+round(i-b)+','+alpha+')'
}
function variation(g,n,r,w){
 // Wrapped randomized blocks at three scales for irregular stone and patina.
 for(let span of [8,24,88]){
  let tmp=document.createElement('canvas');tmp.width=tmp.height=span+2
  let t=tmp.getContext('2d')
  for(let j=0;j<span;j++)for(let i=0;i<span;i++){
   coat(t,45+r()*210)
   for(let x of (i===0?[1,span+1]:i===span-1?[0,span]:[i+1]))
    for(let y of (j===0?[1,span+1]:j===span-1?[0,span]:[j+1]))t.fillRect(x,y,1,1)
  }
  g.globalAlpha=w;g.drawImage(tmp,1,1,span,span,0,0,n,n);g.globalAlpha=1
 }
}
function materialSet(id){
 const arty=id===1,real=id===0,hybrid=id===2
 const r=prng(345)
 let ret={}
 ret.stone=fabric(768,(g,n)=>{
  // Random lengths of cut limestone with a raised highlight and recessed joint.
  g.fillStyle=arty?'#987f76':real?'#8e8c85':'#96877b';g.fillRect(0,0,n,n)
  const height=arty?96:real?48:64
  for(let y=0;y<n;y+=height){
   let x=0,sp=[]
   while(x<n){
    let w=Math.min(n-x,(floor(r()*3)+2)*height*.78);if(n-x-w<height*.96)w=n-x
    sp.push([x,w]);x+=w
   }
   let off=floor(r()*n)
   for(let [x,w]of sp){
    const c=arty?218+r()*36:real?193+r()*61:210+r()*43,margin=arty?3:1.6,b=(r()-.45)*(real?12:7)
    for(let dx of [off,off-n]){
     let px=x+dx
     coat(g,c,.99,b);g.fillRect(px+margin,y+margin,w-margin,height-margin)
     coat(g,255,.73);g.fillRect(px+margin,y+margin,w-margin*2,arty?6:2)
     coat(g,104,.29);g.fillRect(px+margin,y+height-2,w-margin,2)
     if(arty||hybrid)for(let s=0;s<(arty?4:12);s++){
      let X=px+w*(r()*.6+.1),Y=y+height*(.21+r()*.54)
      if(X>n||X< -w)continue
      coat(g,r()<.46?130:255,(arty?.14:.08)*r())
      leafShape(g,X,Y,w*r()*.25,r()*height*.09,-.26)
     }
    }
   }
  }
  if(!arty){
   variation(g,n,r,real?.115:.048)
   for(let j=0;j<(real?67000:16900);j++){coat(g,r()<.48?32:255,r()*(real?.25:.14));g.fillRect(r()*n,r()*n,1+r()*2,.68+r()*2)}
  }
 })
 ret.grass=fabric(512,(g,n)=>{
  coat(g,arty?235:227);g.fillRect(0,0,n,n)
  variation(g,n,r,real?.183:arty?.044:.082)
  if(real){
   // Small clusters of differently coloured blades. The wrap at each
   // edge keeps the shifts in hue continuous across the turf.
   for(let i=0;i<425;i++){
    const x=r()*n,y=r()*n,radius=8+r()*35
    g.fillStyle=r()<.52?'rgba(235,200,124,.088)':'rgba(125,176,174,.113)'
    for(let j of [x,x-n,x+n])for(let k of [y,y-n,y+n]){
     if(j+radius>0&&k+radius>0&&j-radius<n&&k-radius<n)leafShape(g,j,k,radius,radius*.42,.49)
    }
   }
  }
  const count=real?31000:arty?1450:8600
  for(let j=0;j<count;j++){
   const x=r()*n,y=r()*n,k=r()
   coat(g,r()<.58?88:255,r()*(arty?.25:.37),r()*12)
   const w=arty?5+r()*11:real?.64+r()*2:1.3+r()*5,h=w*(.24+.51*r())
   g.save();g.translate(x,y);g.rotate(k*.94-.47)
   if(arty){
    g.beginPath();g.moveTo(-w,0);g.lineTo(-w*.74,-h*.53);g.lineTo(-w*.1,-h*.36)
    g.lineTo(w*.34,-h);g.lineTo(w,-h*.9);g.lineTo(w*.53,0);g.fill()
   }else leafShape(g,0,0,w,h,0)
   g.restore()
  }
 })
 ret.bough=fabric(256,(g,n)=>{
  const rnd=prng(655)
  if(real){
   // Layer branching sprays, preserving negative space near the tips.
   for(let i=0;i<35;i++){
    const a=i*2.3999,d=sqrt(rnd())*89,x=126+cos(a)*d,y=122+sin(a)*d
    const hue=181+.27*(124-y)+rnd()*33
    for(let j=0;j<32;j++){
     const f=rnd()*tau,l=30*sqrt(rnd()),dx=x+cos(f)*l,dy=y+sin(f)*l
     const sz=2.4+3.76*rnd(),turn=f+.41
     coat(g,hue+rnd()*54-17,1,4+rnd()*8)
     leafShape(g,dx,dy,sz,sz*(.38+.29*rnd()),turn)
     if(j%3===1){coat(g,252,.55);leafShape(g,dx,dy-.57,sz*.79,sz*.13,turn)}
    }
   }
   return
  }
  for(let i=0;i<43;i++){
   let a=i*2.3999,d=Math.sqrt(rnd())*85,x=128+cos(a)*d,y=125+sin(a)*d
   for(let j=0;j<(real?62:arty?16:31);j++){
    const f=rnd()*tau,l=31*Math.sqrt(rnd()),dx=x+cos(f)*l,dy=y+sin(f)*l
    let light=222-(dy-125)*.37+rnd()*47-27
    if(arty)light=light<192?159:light<228?217:253
    coat(g,light,1,4)
    const sz=(arty?16:real?6:10)*(.43+rnd()*.74)
    leafShape(g,dx,dy,sz,sz*(arty?.7:.47),f+.5)
    if(j%4===1){coat(g,255,.57);leafShape(g,dx,dy-1,sz*.59,sz*.12,f+.5)}
   }
  }
 })
 ret.sprig=fabric(64,(g,n)=>{
  for(let i=0;i<(arty?5:15);i++){
   let x=r()*53,y=8+41*r(),w=arty?8:2+r()*3
   coat(g,209+46*r());g.beginPath();g.moveTo(x,64);g.lineTo(x-10+r()*20,y);g.lineTo(x+w,64);g.fill()
  }
 })
 ret.concrete=fabric(256,(g,n)=>{
  coat(g,237);g.fillRect(0,0,n,n);variation(g,n,r,real?.096:.034)
  if(real){
   const gravel=prng(7689)
   for(let i=0;i<n;i+=128)for(let j=0;j<n;j+=128){
    coat(g,111,gravel()*.076,gravel()*10-8);g.fillRect(i,j,128,128)
   }
   for(let i=0;i<18500;i++){
    coat(g,gravel()<.6?90:255,gravel()*.29)
    g.fillRect(gravel()*n,gravel()*n,.4+gravel()*1.47,.44+gravel()*1.12)
   }
  }
  for(let i=0;i<n;i+=128){coat(g,143,.72);g.fillRect(i,0,1.25,n);g.fillRect(0,i,n,1.25);coat(g,255,.62);g.fillRect(i+1.25,0,1.36,n);g.fillRect(0,i+1.25,n,1.36)}
 })
 ret.roof=fabric(256,(g,n)=>{
  for(let y=0;y<n;y+=16)for(let x=-(y%32);x<n;x+=32){
   coat(g,198+r()*53);g.fillRect(x,y,32,16);coat(g,67,.6);g.fillRect(x,y,32,1.93);g.fillRect(x,y,1,16)
  }
 })
 // Cool sky at the top of a window, treeline below.
 ret.glass=fabric(256,(g,n)=>{
  const gl=g.createLinearGradient(0,0,0,n)
  gl.addColorStop(0,arty?'#bafaff':'#c0d9ed');gl.addColorStop(.49,arty?'#5dc6fe':'#91b8d7')
  gl.addColorStop(.59,'#ccddea');gl.addColorStop(.63,'#52697b');gl.addColorStop(1,'#2b3c51')
  g.fillStyle=gl;g.fillRect(0,0,n,n)
  g.fillStyle=arty?'#c4faff5f':'#caedff27'
  for(let x of [32,58,92,211]){
   g.beginPath();g.moveTo(x+115,0);g.lineTo(x+138,0);g.lineTo(x+3,256);g.lineTo(x-30,256);g.fill()
  }
 })
 return ret
}
function groundContact(){
 // One static shade map anchors nearby trunks, shrubs, retaining walls
 // and the sundial base even at the low shadow setting.
 const map=fabric(768,(g,n)=>{
  g.fillStyle='white';g.fillRect(0,0,n,n)
  const ground=(x,z,r,strength)=>{
   const a=(x-138)*6,b=(z-126)*6,h=r*6
   if(a<0||a>n||b<0||b>n)return
   const shade=g.createRadialGradient(a,b,0,a,b,h)
   shade.addColorStop(0,'rgba(0,0,0,'+strength+')')
   shade.addColorStop(.46,'rgba(0,0,0,'+(.37*strength)+')')
   shade.addColorStop(1,'rgba(0,0,0,0)')
   g.fillStyle=shade;g.fillRect(a-h,b-h,2*h,2*h)
  }
  for(const [x,z,h,r] of data.trees){
   ground(x,z,r*1.43,.135)
   ground(x,z,.54+.115*r,.31)
  }
  for(const [x,z,r] of data.shrubs)if(r>.59)ground(x,z,r*1.7,.45)
  const place=(a,b,r,w)=>ground(oldX+cos(oldA)*a-sin(oldA)*b,oldZ+sin(oldA)*a+cos(oldA)*b,r,w)
  place(-.376,45.969,1.41,.47)
  for(let i=4.2;i<36;i+=.45)for(let k of [-1,1])place(i*k,i<14.4?25:21.71,1.12,.083)
 })
 map.wrapS=map.wrapT=T.ClampToEdgeWrapping
 return map
}
function studyMaterials(){
 sets.push(...[0,1,2].map(materialSet))
 const contact=groundContact()
 material('bough',sets[2].bough,1,{alphaTest:.37});material('sprig',sets[2].sprig,1,{alphaTest:.5})
 mat.glass.map=sets[2].glass
 // Keep the actual shadow attenuation while separating painted lighting bands.
 for(let key of ['plain','leaf','bough','wood','sprig','grass','stone','roof','concrete','glass']){
  let m=mat[key]
  m.onBeforeCompile=shader=>{
   const ground=['grass','concrete','stone','sprig'].includes(key)
   if(ground){
    shader.uniforms.rcGround={value:contact}
    shader.vertexShader='varying vec2 rcXZ;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nrcXZ=position.xz;')
    shader.fragmentShader='varying vec2 rcXZ; uniform sampler2D rcGround;\n'+shader.fragmentShader
   }
   shader.uniforms.paintWeight=paintWeight
   shader.fragmentShader='uniform float paintWeight;\n'+shader.fragmentShader.replace('#include <opaque_fragment>',`
    vec3 paper = max(vec3(0.002),diffuseColor.rgb);
    vec3 d0=reflectedLight.directDiffuse / paper;
    float lit=dot(d0,vec3(.4,.44,.16));
    float ramp=.12*smoothstep(.035,.07,lit)+.22*smoothstep(.18,.23,lit)+.285*smoothstep(.38,.44,lit)+.14*smoothstep(.65,.7,lit);
    vec3 painted = reflectedLight.indirectDiffuse * vec3(.99,1.01,1.13) + totalEmissiveRadiance + paper * (d0 / max(.035,lit)) * ramp;
    outgoingLight=mix(outgoingLight,painted,paintWeight);
    float luminance=dot(outgoingLight,vec3(.23,.64,.13));
    outgoingLight=mix(vec3(luminance),outgoingLight,1.+paintWeight*.18);
    ${key==='bough'?`// Soft ambient transmission through overlapping leaves.
      outgoingLight+=reflectedLight.indirectDiffuse*vec3(.70,.68,.57)*(.53+.68*vMapUv.y);`:''}
    ${ground?`vec2 local=(rcXZ-vec2(138.,126.))/128.;
      float fade=1.-smoothstep(.44,.5,max(abs(local.x-.5),abs(local.y-.5)));
      outgoingLight*=mix(1.,texture2D(rcGround,vec2(local.x,1.-local.y)).r,fade);`:''}
    ${key==='grass'?`float stripe=sin(dot(rcXZ,vec2(.937,-.917)));
      vec3 mottled=texture2D(map,vec2(rcXZ.x+rcXZ.y,rcXZ.x-rcXZ.y)*.034).rgb;
      outgoingLight*=clamp(vec3(.785+.029*stripe)+.42*mottled,vec3(.72),vec3(1.25));`:''}
    #include <opaque_fragment>
   `)
  }
  m.customProgramCacheKey=()=> 'oldMainVegetation3'+key
 }
}
function applyMaterials(id){
 const set=sets[id]
 for(const [k,map]of Object.entries(set))mat[k].map=map
 paintWeight.value=[0,.94,.36][id]
 let tints=[
  {stone:'e5e6e6',plain:'ffffff',grass:'d7e3ce',leaf:'c9d7bf',bough:'dbe4dc',sprig:'d4e4bf',glass:'bfd5df',roof:'b5bdc4',concrete:'f1f4ff'},
  {stone:'ffe6ba',plain:'fff1d4',grass:'a9f698',leaf:'87fd93',bough:'93ff8f',sprig:'fffb73',glass:'83e2ff',roof:'9bdcff',concrete:'ffe6bc'},
  {stone:'ffeacc',plain:'fff8e8',grass:'cdf5af',leaf:'ace9a0',bough:'bff09b',sprig:'fcfa92',glass:'a4d9fb',roof:'b1c9df',concrete:'ffeddb'}
 ][id]
 let snow=cover===2||weather>=4,day=time<3
 for(let [k,c]of Object.entries(tints)){
  if((k==='grass'||k==='leaf'||k==='sprig'||k==='bough')&&(snow||cover===1)){
   if(k==='bough'||k==='sprig')mat[k].color.copy(mat.leaf.color)
   continue
  }
  if((k==='concrete'||k==='roof')&&(snow||weather===2||weather===3))continue
  mat[k].color.copy(rgb(c)).multiplyScalar(k==='glass'?4.1:k==='bough'?[1.44,1.78,1.66][id]:k==='stone'?[1.67,1.67,1.63][id]:k==='grass'?[1.14,1.15,1.18][id]:k==='plain'?[1.03,1.15,1.09][id]:1.08)
 }
 if(!day)mat.glass.color.multiplyScalar(.35)
 if(day)mat.glass.emissive.setHex([0x0d1725,0x002341,0x0e2030][id])
}
