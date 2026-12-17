const times=['Daylight','Sunrise','Golden hour','Twilight','Night'],weatherNames=['Clear','Cloudy','Rain','Heavy rain','Snow','Heavy snow']
const palettes=[
 ['3e8ccc','d3e7ed','fff4d6','fffefa',1.38,1.94, .52,.89,-.23],
 ['739bd0','ffdfbb','ffc097','fff6f4',1.34,1.9,.95,.47,.1],
 ['4778ae','ffc991','ffb862','f8e6e9',1.06,2.54,-.36,.42,.89],
 ['3e518a','e58672','fca88a','938fba',1.04,1.21,-.8,.29,.2],
 ['101c35','394961','bed4ff','a8c6fd',.58,.39,-.31,.77,-.5]]
let time=0,weather=0,quality=1,cover=0,sky,particles,stars
function skyInit(){
 const shader=new T.ShaderMaterial({
  uniforms:{zen:{value:rgb('448bd1')},hor:{value:rgb('ebebed')},lightDir:{value:sun.position.clone()},cloud:{value:.25},phase:{value:0},light:{value:1}},
  vertexShader:'varying vec3 ray;void main(){ray=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:`varying vec3 ray;uniform vec3 zen,hor,lightDir;uniform float phase,cloud,light;
    float hash(vec2 p){vec3 u=fract(p.xyx*vec3(.1031,.103,.0973));u+=dot(u,u.yzx+33.33);return fract((u.x+u.y)*u.z);}
    float noise(vec2 p){vec2 a=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hash(a),hash(a+vec2(1.,0.)),f.x),mix(hash(a+vec2(0.,1.)),hash(a+vec2(1.)),f.x),f.y);}
    void main(){
     vec3 d=normalize(ray);float h=max(0.,d.y);vec3 col=mix(hor,zen,smoothstep(0.,.85,pow(h,.68)));
     float sun=max(0.,dot(d,lightDir));col+=vec3(1.,.72,.45)*(pow(sun,9.)*.2+pow(sun,360.)*1.6+smoothstep(.999,.9997,sun))*light;
     if(h>.02){vec2 p=d.xz/(.12+h)*2.15+phase;float n=noise(p)*.55+noise(p*2.1)*.25+noise(p*4.2)*.13+noise(p*8.1)*.07;
     vec3 c=mix(hor*.69,vec3(.99,.98,.97)*light,smoothstep(.48,.8,n));
     col=mix(col,c,smoothstep(.12,.72,h+.13)*smoothstep(.52-cloud,.64-cloud,n));}
     gl_FragColor=vec4(col,1.);
     #include <colorspace_fragment>
    }`,side:T.BackSide,depthWrite:false})
 sky=new T.Mesh(new T.SphereGeometry(1980,32,18),shader);sky.renderOrder=-1;sky.frustumCulled=false;scene.add(sky)
 const pts=new Float32Array(3300*3)
 for(let i=0;i<pts.length;i+=3){pts[i]=rand()*54-27;pts[i+1]=rand()*33;pts[i+2]=rand()*54-27}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(pts,3))
 particles=new T.Points(g,new T.PointsMaterial({size:.082,transparent:true,opacity:.78,color:0xffffff,depthWrite:false}))
 particles.frustumCulled=false;scene.add(particles)
}
const haloGroup=new T.Group()
// Save two sets of vertex colours for the facade. No extra per-frame lights.
const eveningColours=[]
function nightInit(){
 for(const mesh of meshes){
  if(mesh.name!=='Old Main')continue
  const {position,color}=mesh.geometry.attributes,day=color.array.slice(),night=day.slice()
  for(let i=0;i<color.count;i++){
   const [a,b]=relative(position.getX(i),position.getZ(i),oldX,oldZ,oldA)
   const y=position.getY(i)-oldBase
   if(b>26||b< -20||y<1.8)continue
   const tower=clamp((y-16)/4,0,1),front=clamp((b-8)/9,0,1)
   const k=.44+max(tower*6.6,front*(abs(a)<14.3?4.2:1.5))*(.83+.17*cos(a*1.42))
   night[i*3]*=1+1.92*k;night[i*3+1]*=1+1.02*k;night[i*3+2]*=1+.44*k
  }
  eveningColours.push([color,day,night])
 }
 const c=document.createElement('canvas');c.width=c.height=64;const g=c.getContext('2d'),gr=g.createRadialGradient(32,32,0,32,32,32)
 gr.addColorStop(0,'rgba(255,243,177,1)');gr.addColorStop(.22,'rgba(255,189,81,.43)');gr.addColorStop(1,'rgba(255,200,112,0)')
 g.fillStyle=gr;g.fillRect(0,0,64,64)
 const sm=new T.SpriteMaterial({map:new T.CanvasTexture(c),transparent:true,blending:T.AdditiveBlending,depthWrite:false})
 for(let i=0;i<32;i++){let o=new T.Sprite(sm);o.scale.set(5.8,5.8,1);haloGroup.add(o)}
 scene.add(haloGroup)
}
let sunAxis=vec(),litX=1e4,litZ=1e4,sunLevel=0
function climate(){
 let [z,h,s,c,ambient,d,x,y,v]=palettes[time],night=time>=3,gloom=weather>0,snow=weather>=4
 for(const [attr,day,lamp]of eveningColours){attr.array.set(night?lamp:day);attr.needsUpdate=true}
 let u=sky.material.uniforms
 sunAxis.set(x,y,v).normalize()
 u.zen.value=rgb(z).clone().lerp(rgb('85929a'),gloom?.65:0).multiplyScalar(gloom&&night?.32:1)
 u.hor.value=rgb(h).clone().lerp(rgb(snow?'dbe2e5':'8c9ba8'),gloom?(night?.24:.72):0)
 u.lightDir.value=sunAxis;u.cloud.value=gloom?.34:.022;u.light.value=(night?(time===4?.072:.55):1)*(gloom?.67:1)
 const far=weather===5?158:weather===3?241:gloom?560:(quality===0?610:quality===2?1470:930)
 scene.fog=new T.Fog(u.hor.value,far*.136,far);scene.background=u.hor.value
 hem.color.copy(rgb(c));hem.groundColor.copy(rgb(night?'727188':'d2c8a7'));hem.intensity=ambient*(gloom?1.23:1)
 sun.color.copy(rgb(s));sunLevel=sun.intensity=d*(gloom?.31:1)
 litX=10000;renderer.shadowMap.enabled=quality>0&&!gloom
 mat.light.emissiveIntensity=night?2.6:.17;haloGroup.visible=night
 for(let k of ['glass','blueglass','modern','buff','red','town','labs'])mat[k].emissive.setHex(night?0x282323:k==='glass'?0x1a2433:0)
 for(let k of ['grass','leaf','asphalt','concrete','roof']){
  mat[k].color.setHex(0xffffff)
  const winter=cover===2||snow
  mat[k].emissive.setHex(winter?(k==='grass'?0x9eafc9:k==='leaf'?0x3e4856:k==='asphalt'?0x34373c:0x707678):0)
  mat[k].emissiveIntensity=night?.23:weather===5?1:.8
  if(winter)mat[k].color.setHex(0xb4b4bd)
  if(!winter&&cover===1&&k==='leaf'){mat[k].color.setHex(0xff9d54);mat[k].emissive.setHex(0x74280b)}
  if(weather===2||weather===3)if(k==='asphalt'||k==='concrete')mat[k].color.setHex(0xabbac1)
 }
 particles.visible=weather>=2;particles.material.size=snow?.097:.052
 particles.geometry.setDrawRange(0,weather===3||weather===5?3300:990)
 $('light').textContent=$('timeSelect').value=times[time]
 $('weather').textContent=$('weatherSelect').value=weatherNames[weather]
}
function weatherTick(dt){
 const a=camera.position
 sky.position.copy(a);sky.material.uniforms.phase.value+=dt*.012
 if(abs(litX-a.x)+abs(litZ-a.z)>9){
  litX=a.x;litZ=a.z;sun.target.position.copy(a);sun.target.updateMatrixWorld()
  sun.position.copy(a).addScaledVector(sunAxis,173);renderer.shadowMap.needsUpdate=true
  const near=lamps.filter(([x,y,z])=>hypot(x-a.x,z-a.z)<115)
  haloGroup.children.forEach((o,i)=>{o.visible=!!near[i];if(o.visible)o.position.set(...near[i])})
 }
 particles.visible=!room&&weather>=2
 if(particles.visible){
  const snow=weather>=4
  let A=particles.geometry.attributes.position
  particles.position.set(a.x,a.y-6,a.z)
  for(let j=0;j<A.array.length;j+=3){
   A.array[j+1]-=dt*(snow?2.65:18.2)
   A.array[j]+=dt*(snow?1.8:4.05)
   if(A.array[j+1]<0)A.array[j+1]+=33
   if(A.array[j]>27)A.array[j]-=54
  }
  A.needsUpdate=true
 }
}
