// Connected Old Main shell. Coordinates are metres, relative to the foyer column grid.
const om={root:null,shutters:[],sides:[],manualUntil:0,inner:[],doorAngle:0,until:0,angle:0,shot:'',inside:false,faces:{},light:{value:0},eye:{value:new T.Vector3()},ao:{value:1}}
const omVS=`
 attribute float finish;
 attribute vec3 tint;
 varying vec3 coords,tone,carved;
 varying float tag;
 varying vec2 tex;
 void main(){
  coords=position;tone=tint;tag=finish;tex=uv;carved=normal;
  gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);
 }`
const omFS=`
 varying vec3 coords,tone,carved;
 varying float tag;
 varying vec2 tex;
 uniform float dark,occ;
 uniform vec3 eye;
 uniform sampler2D map0;
 float hash(vec2 q){vec3 p=fract(vec3(q.xyx)*.1031);p+=dot(p,p.yzx+33.33);return fract((p.x+p.y)*p.z);}
 float noise(vec2 p){vec2 f=fract(p),k=floor(p);f=f*f*(3.-2.*f);return mix(mix(hash(k),hash(k+vec2(1.,0.)),f.x),mix(hash(k+vec2(0.,1.)),hash(k+1.),f.x),f.y);}
 float stripe(float s,float d){return 1.-smoothstep(.002*d,.006*d+fwidth(s)*.56,abs(fract(s+.5)-.5));}
 void main(){
  vec3 p=coords;
  vec3 n=normalize(cross(dFdx(p),dFdy(p))),v=normalize(eye-p);
  if(dot(n,v)<0.)n=-n;
  vec3 c=tone;float id=floor(tag+.5);
  if(id==12.&&dot(carved,carved)>.0001){
   n=normalize(carved);
   if(dot(n,v)<0.)n=-n;
   vec3 key=normalize(vec3(.36,.85,.74)), rim=normalize(vec3(-.52,.36,-.5));
   vec3 u=(p-vec3(2.87*sign(p.x),1.432,-3.75))*83.;
   vec2 q=vec2(u.x+.51*u.z,u.y-.72*u.z);
   float patina=noise(q*1.17)*.55+noise(q*.39)*.33+.12*noise(q*4.);
   vec3 relief=vec3(noise(q*1.7),noise(q+31.04),noise(q-59.22))-.5;
   vec3 g=normalize(n+relief*.192+(hash(floor(q*4.))-.5)*.16);
   vec3 h=normalize(key+v);
   float shine=pow(max(0.,dot(g,h)),32.)*.195+pow(max(0.,dot(g,normalize(v+rim))),12.)*.172;
   float side=pow(1.-max(0.,dot(v,n)),3.);
   float value=.455+.78*max(dot(g,key),0.)+.36*max(dot(g,rim),0.)+.12*g.y+.081*g.z;
   c=mix(c,c*vec3(.64,.82,.84),.5*patina)*(.948+.403*(patina-.4)+.128*(hash(floor(q*3.))-.5));
   float chin=smoothstep(.12,.28,p.y-1.432)*(1.-smoothstep(.25,.313,p.y-1.432));
   c*=1.-.4*chin*(1.-smoothstep(.045,.137,p.z+3.75));
   c=c*value+vec3(.99,.9,.737)*(shine+.091*side);
   gl_FragColor=vec4(c*mix(vec3(1.),vec3(.74,.63,.48),dark),1.);return;
  }
  vec2 x=abs(p.xz);float y=p.y;
  vec2 u=abs(n.y)>.7?p.xz:(abs(n.x)>.74?p.zy:p.xy);
  // Fade sub-pixel plaster noise instead of resampling it at every step.
  vec2 grainPx=fwidth(u)*445.;
  float grain=(hash(floor(u*445.))-.5)*(1.-smoothstep(.45,1.42,max(grainPx.x,grainPx.y)));
  vec3 l=normalize(vec3(-.52,.64,.41));
  float nl=max(dot(n,l),0.);
  if(id==10.){
   // Model paper is still white. Keep enough form shading to read the
   // reveal, stair turn, treads and the change from plaster to paper.
   float deckY=step(4.105,y)*4.32;
   float sideZ=p.z-(p.x>0.?2.16:2.36)*clamp((x.x-7.78)/24.08,0.,1.);
   float margin=1.4-abs(sideZ);
   float floorY=y-deckY;
   if(y>9.74)floorY=y-(y>=12.41?12.42:9.744);
   if(y< -1.22)floorY=y+3.347;
   if(x.x<7.8){
    margin=min(10.38-p.z,p.z-7.794);
    if(y< -1.22)floorY=y+3.347;
   }else if(sideZ< -1.4&&abs(x.x-23.6)<1.76){
    margin=min(1.67-abs(x.x-23.6),6.257+sideZ);
   }
   float shade=.836+.095*n.y+.061*nl+.035*n.x;
   shade*=.92+.08*smoothstep(.0,.44,abs(n.y)>.55?margin:abs(floorY));
   // Keep the study white, but give the corridor floor a continuous
   // one-metre grid between doorways and a visible wall contact line.
   if(n.y>.96&&((abs(y-4.32)<.005&&x.x>7.88&&abs(sideZ)<1.407)||abs(y-9.744)<.002||abs(y-12.42)<.002||abs(y+3.347)<.002)){
    if(y>9.74||y<0.)sideZ=p.z;
    vec2 q=vec2(x.x,sideZ);vec2 fw=max(fwidth(q),vec2(.0001));
    vec2 line=1.-smoothstep(vec2(.003),vec2(.005)+fw*.62,abs(fract(q+.5)-.5));
    float weight=1.-smoothstep(.035,.14,max(fw.x,fw.y));
    shade*=.958-.155*max(line.x,line.y)*weight;
   }
   gl_FragColor=vec4(c*shade*vec3(.975,.993,1.)*mix(vec3(1.),vec3(.68,.71,.765),dark),1.);return;
  }
  float top=step(19.,y);
  if(top>.5){
   gl_FragColor=vec4(c*(.68+nl*.42)*mix(vec3(1.),vec3(.38,.43,.53),dark),1.);return;
  }
  float deck=id==2.?smoothstep(3.1,5.2,y):step(4.115,y);
  float height=y-4.32*deck;
  float hall=1.-smoothstep(4.,4.9,max(x.x,x.y));
  float well=1.-smoothstep(3.35,5.25,max(x.x,x.y));
  vec3 lamp=vec3(0.,7.10,.03)-p;
  float lampDist=length(lamp);
  float under=1.-smoothstep(3.5,4.91,y);
  float fill=.629+.075*n.y+.058*n.z+.089*nl;
  float center=1.-smoothstep(.1,8.,lampDist);
  vec3 light=vec3(fill)+vec3(1.,.839,.578)*(.26*center+.221*max(dot(n,normalize(lamp)),0.))*(.36+.64*well+.12*deck);
  float glare=0.;
  vec2 cc=vec2(abs(x.x-1.433),p.z+1.48);
  float stair=1./(1.+dot(cc,cc)*.26+.62*(y-2.39)*(y-2.39));
  float chandelier=.30/(1.+.39*dot(lamp,lamp));
  float side=1./(1.+.7*((x.x-6.17)*(x.x-6.17)+p.z*p.z)+.55*(height-3.)*(height-3.));
  light+=vec3(1.,.86,.61)*(.23*stair+.33*side+.051*under);
  // One chain-hung lamp in each rear bay, on each floor.
  vec3 rearDelta=vec3(x.x-6.08,p.z+6.115,min(abs(y-2.835),abs(y-7.14)));
  float rearLamp=1./(1.+dot(rearDelta,rearDelta)*.87);
  light+=vec3(1.,.858,.59)*rearLamp*(.27+.21*max(dot(n,normalize(-rearDelta)),0.));
  float daylight=1.-dark;
  light+=vec3(.92,.976,1.)*(.161*daylight*smoothstep(1.,10.5,p.z)+.081*daylight);
  light*=mix(vec3(1.),vec3(.81,.744,.65),dark);
  float shadow=1.;
  float corner=min(7.66-x.x,min(7.66+p.z,10.42-p.z));
  if(x.x>7.7){
   float offset=(p.x>0.?2.16:2.36)*clamp((x.x-7.78)/24.08,0.,1.);
   float z=p.z-offset;
   float dx=x.x>31.86?x.x-33.644:mod(x.x-10.35+2.15,4.30)-2.15;
   light+=vec3(1.,.875,.63)*.43/(1.+.65*(dx*dx+z*z+(height-2.8)*(height-2.8)));
   corner=1.41-abs(z);
  }
  if(y>3.65&&y<4.10&&p.z>4.33&&n.y<-.65){
   vec2 led=p.xz-vec2(0.,6.154);
   light+=vec3(.85,.668,.37)/(1.+3.6*dot(led,led));
  }
  // West gallery. Place the pool of light inside the open lampshade.
  if(p.x< -4.8 && p.x> -7.72 && p.z>4.8 && p.z<10.4 && y>4.25 && y<8.2){
   vec3 urn=vec3(-6.995,5.522,7.485)-p;
   float ur2=dot(urn,urn);
   light+=vec3(.58,.375,.147)*(.37+.63*max(0.,dot(n,urn*inversesqrt(ur2+.0001))))/(1.+3.8*ur2);
   if(y<4.344 && n.y>.84){
    vec2 stool=abs(p.xz-vec2(-6.976,6.39));
    vec2 sideTable=abs(p.xz-vec2(-6.995,7.485));
    float feet=min(length(stool-vec2(.355,.302)),length(sideTable-vec2(.238,.338)));
    float scoot=length(max(stool-vec2(.256,.228),vec2(0.)));
    float end=length(max(sideTable-vec2(.17,.24),vec2(0.)));
    shadow*=(.39+.61*smoothstep(.017,.126,feet))*(.52+.48*smoothstep(.01,.45,scoot))*(.69+.31*smoothstep(.01,.47,end));
   }
   if(abs(y-4.9845)<.002 && n.y>.8)shadow*=.54+.46*smoothstep(.10,.223,length(urn.xz));
  }
  float floorGap=min(abs(height),abs(y-4.32)+hall*3.);
  if(abs(n.y)<.7&&id!=2.)shadow*=.78+.22*smoothstep(.01,.91,floorGap);
  float edge=abs(x.x-4.48)+abs(x.y-4.52);
  if(abs(n.y)>.65)shadow*=.72+.28*smoothstep(.02,1.,corner);
  if(id==1.){
    vec2 t=p.xz/vec2(.27,.135);vec2 footprint=fwidth(t);t.x+=.5*mod(floor(t.y),2.);
    vec2 j=abs(fract(t)-.5);
    vec2 f=smoothstep(vec2(.474)-footprint*.4,vec2(.499)+footprint*.4,j);
    float k=hash(floor(t));
    c*=vec3(.784,.913,.965)*(.903+.092*k+.052*grain+.055*noise(u*4.));
    c=mix(c,vec3(.29,.199,.148),max(f.x,f.y)*.51);
    if(deck<.5){
     float r=min(min(length(x-vec2(1.735,4.52)),length(x-vec2(4.48,1.735))),length(x-vec2(4.48,4.52)));
     shadow*=.43+.57*smoothstep(.27,1.38,r);
     shadow*=.52+.48*smoothstep(0.,.825,length(max(abs(vec2(x.x,p.z)-vec2(2.87,-3.75))-.285,0.)));
     shadow*=.59+.41*smoothstep(.01,.80,length(max(vec2(x.x-1.58,p.z+1.10),0.)));
     c*=1.-.156*smoothstep(4.30,5.54,max(x.x,x.y));
     vec3 refl=reflect(-v,n);
     vec2 q=p.xz+refl.xz*2.42/max(.09,refl.y);
     q+=.035*vec2(k,noise(t*2.));
     float ph=length((vec2(abs(q.x),q.y)-vec2(1.43,-1.48))*vec2(1.36,.65));
     glare+=.32/(1.+13.*ph*ph);
     vec2 w=p.xz+refl.xz*7.1/max(.05,refl.y);
     glare+=.24/(1.+.89*dot(w,w));
     // Reflected vestibule lantern, with breakup along each glazed tile.
     vec2 uv=p.xz+refl.xz*3.11/max(.08,refl.y);
     uv.x+=.13*(k-.5)+.058*grain;
     float stripeL=1./(1.+4.*uv.x*uv.x+.123*pow(abs(uv.y-6.15),2.));
     // Intersect the reflected ray with the transom and the two outer
     // windows. Keep these highlights fixed to the openings as you turn.
     float d=(7.69-p.z)/max(.035,refl.z);
     vec2 door=p.xy+d*refl.xy+vec2(.12*(k-.5),.14*grain);
     float horizon=smoothstep(.08,.64,refl.z)*(1.-smoothstep(6.41,7.70,p.z));
     float scatter=(.64+.53*k+.76*grain)*(1.-.51*max(f.x,f.y));
     float panel=(1.-smoothstep(.35,1.29,abs(door.x)))*smoothstep(.05,1.85,door.y)*(1.-smoothstep(2.42,3.8,door.y));
     float windowLight=(1.-smoothstep(.26,1.21,abs(abs(door.x)-6.36)))*(1.-smoothstep(.5,1.56,abs(door.y-1.83)));
     float cdepth=(4.52-p.z)/max(.05,refl.z);
     float col=abs(abs(p.x+cdepth*refl.x)-1.735);
     float reflectedShaft=(1.-smoothstep(.23,.54,col))*smoothstep(0.,.2,cdepth)*(1.-smoothstep(.14,2.4,cdepth*refl.y));
     shadow*=1.-reflectedShaft*horizon*.58;
     c+=vec3(.59,.83,1.12)*daylight*horizon*scatter*(.76*stripeL+.59*panel+.28*windowLight);
     glare+=.021*daylight*horizon*scatter;
    }
  }else if(id==13.){
   float r=length(vec2(x.x-2.87,p.z+3.75));
   c*=.93+.091*noise(u*43.)+.132*grain+.094*(hash(floor(u*167.))-.5);
   if(p.y>1.33)c*=.51+.49*smoothstep(.039,.201,r);
  }else if(id==2.){
   c*=.94+.095*noise(vec2(u.x*2.8,.62*u.y))+.029*grain;
   c+=.021*sin(24.*noise(u*.8)+u.y*4.5);glare+=.095*pow(abs(dot(v,reflect(-l,n))),14.);
   shadow*=.80+.20*smoothstep(.05,.68,abs(y-8.19));
  }else if(id==3.){
   c*=.989+.024*noise(u*2.4)+.013*grain;
   if(abs(n.z)>.8&&p.z< -7.)light+=vec3(.105,.081,.067);
  }else if(id==4.||id==5.){
   glare+=(id==4.?.38:.15)*(pow(max(0.,dot(v,reflect(-l,n))),19.)+.45*pow(max(0.,dot(v,reflect(-normalize(lamp),n))),12.)+.22*pow(1.-abs(dot(n,v)),2.));
  }else if(id==6.){
   c*=.90+.074*noise(u*16.)+.091*grain; c*=vec3(.88,.94,1.06);
  }else if(id==7.){
   gl_FragColor=vec4(mix(vec3(1.,.997,.96),vec3(1.,.883,.661),dark),1.);return;
  }else if(id==8.){
   gl_FragColor=vec4(mix(vec3(.92,.974,1.)+.051*noise(u*4.),vec3(.093,.149,.235),dark),1.);return;
  }else if(id==9.){
   c=texture2D(map0,tex).rgb;
   light=vec3(.976,.947,.888)*(.975+.069*noise(p.xy*1.13))*(1.-dark*.14);
  }else if(id==14.){
   c=texture2D(map0,tex).rgb;light=light*.81+vec3(.167);
  }else if(id==15.){
   float facing=1.-clamp(abs(dot(n,v)),0.,1.);
   float bright=.065*daylight*smoothstep(.33,2.4,y);
   float sheen=smoothstep(.981,1.,cos(13.4*reflect(-v,n).y+dot(v,vec3(5.2,1.6,3.5))));
   float fresnel=facing*facing*facing;
   vec3 pane=mix(vec3(.56,.718,.818),vec3(.135,.183,.26),dark)+bright+sheen*.085;
   gl_FragColor=vec4(pane,.093+.26*fresnel+.036*sheen);return;
  }else if(id==11.){
   c*=.945+.073*noise(vec2(u.x*38.,u.y*.64))+.047*grain;
  }else{c*=.975+.047*noise(u*4.)+.018*grain;}
  if(id!=1.&&id!=2.&&id!=9.&&y<4.)shadow*=.925+.075*smoothstep(.04,.77,3.975-y);
  if(p.z>10.72&&x.x<.945&&y<2.78&&id!=4.){
   light*=vec3(.442,.565,.829)*(.64+.435*max(n.z,0.)+.29*n.y);
  }
  vec3 rgb=c*light*mix(1.,shadow,occ)+vec3(1.,.886,.72)*glare;
  gl_FragColor=vec4(rgb,1.);
 }`
function omStart(){

 const {meshes:foyerMeshes,labels,colors,paintings,origin}=data.foyer;
 const group=om.root=new T.Group(),[X,Z]=toSite(0,origin);
 group.name='Old Main · Stair hall'; group.position.set(X,oldBase+2.424,Z);group.rotation.y=-oldA;scene.add(group)
 const tags={tile:1,marble:2,plaster:3,brass:4,iron:5,runner:6,glow:7,glass:8,north:9,east:9,west:9,paper:10,rule:10,pencil:10,wood:11,oak:11,chintz:14,damask:14,portraits:14,crystal:15,rug:6,border:6,'a37335':4,'d9a957':4};
 const loader=new T.TextureLoader(),batches=new Map();
 const casts=new Set('5a6250 505546 71715b 3c4338 414739 292f26 514739 463f35 655a45 352e27 332d28 24201e'.split(' '))
 for(const [section,matName,pts,uvs,indices] of foyerMeshes){
  const door=data.foyer.hinges[section]||section.startsWith('Slide')||section.startsWith('Inner'), mural=[9,14].includes(tags[matName]), glass=matName==='crystal'
  const cast=section.includes('bronze')&&casts.has(matName)
  const name=cast?'Bronzes':door?section+(glass?' glass':''):mural?matName:glass?'door glass':section.startsWith('Tower')?'Tower':section.includes(' | plan ')?'Wings':'Stair hall'
  if(!batches.has(name))batches.set(name,{p:[],c:[],i:[],t:[],uv:[],tex:mural?loader.load(paintings[matName]):null})
  const b=batches.get(name),offset=b.p.length/3
  const code=parseInt(colors[matName]||matName,16), rgb=[(code>>16)/255,((code>>8)&255)/255,(code&255)/255]
  for(let i=0;i<pts.length;i+=3){
   b.p.push(pts[i],pts[i+2],pts[i+1]);b.c.push(...rgb);b.t.push(cast?12:section.includes('plinth')&&!section.startsWith('Tower')?13:tags[matName]||0)
  }
  for(const t of uvs)b.uv.push(t)
  for(const i of indices)b.i.push(i+offset)
 }
 for(const [name,b] of batches){
  if(name==='chintz'||name==='damask'){b.tex.wrapS=b.tex.wrapT=T.RepeatWrapping}
  const geo=new T.BufferGeometry()
  for(const [key,w,v] of [['position',3,b.p],['tint',3,b.c],['finish',1,b.t],['uv',2,b.uv]])geo.setAttribute(key,new T.Float32BufferAttribute(v,w))
  geo.setIndex(b.i);geo.computeBoundingSphere()
  if(name==='Bronzes'){
   // Merge the shading across patina changes, keeping the palette and original indices.
   geo.computeVertexNormals()
   const groups=new Map(),norm=geo.attributes.normal
   for(let i=0;i<norm.count;i++){
    const key=b.p.slice(i*3,i*3+3).join(',')
    if(!groups.has(key))groups.set(key,[])
    groups.get(key).push(i)
   }
   for(const same of groups.values())if(same.length>1){
    const n=new T.Vector3()
    for(const j of same)n.add(new T.Vector3().fromBufferAttribute(norm,j))
    n.normalize(); for(const j of same)norm.setXYZ(j,n.x,n.y,n.z)
   }
  }
  const mat=new T.ShaderMaterial({side:T.DoubleSide,uniforms:{dark:om.light,eye:om.eye,occ:om.ao,map0:{value:b.tex}},vertexShader:omVS,fragmentShader:omFS})
  const m=new T.Mesh(geo,mat);m.name='Old Main · '+name
  if(name.endsWith('glass')){mat.transparent=true;mat.depthWrite=false}
  if(name==='Wings')om.wings=m
  const portal=data.foyer.hinges[name.replace(/ glass$/,'')]
  if(portal){
   const [x,z,dir,kind,cx,cz=z,floor=4.32]=portal,hinge=new T.Group()
   hinge.position.set(x,0,z);group.add(hinge)
   m.position.copy(hinge.position).multiplyScalar(-1);hinge.add(m)
   om.sides.push({hinge,x,z,dir,kind,cx,cz,floor,rot:0})
  }else if(name.startsWith('Inner')){
   const s=name.startsWith('InnerL')?-1:1
   const hinge=new T.Group();hinge.position.set(s*.955,0,7.794);group.add(hinge);m.position.copy(hinge.position).multiplyScalar(-1);hinge.add(m);om.inner.push([hinge,s])
  }else if(name.startsWith('Slide')){
   const s=name==='SlideL'?-1:1
   const hinge=new T.Group();hinge.position.set(s*.928,0,10.96);group.add(hinge);m.position.copy(hinge.position).multiplyScalar(-1);hinge.add(m);om.shutters.push([hinge,s])
  }else group.add(m)
 }
 for(const [x,z,y,w,h,str,col,theta] of labels){
  const cv=document.createElement('canvas');cv.width=640;cv.height=128
  const c=cv.getContext('2d');c.fillStyle='#'+col;c.textAlign='center';c.textBaseline='middle';c.font='bold 105px Georgia';c.fillText(str,320,65,605)
  const map=new T.CanvasTexture(cv);map.colorSpace=T.SRGBColorSpace
  const plane=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map,transparent:true,depthWrite:false}))
  plane.position.set(x,y,z);plane.rotation.y=theta;group.add(plane)
 }
 delete data.foyer.meshes;delete data.foyer.paintings
}
function omTick(dt){
 if(!om.root)return
 const [x,z,h]=omLocal()
 om.root.visible=!room&&abs(x)<94&&abs(z)<96
 if(!om.root.visible)return
 for(const door of om.sides){
  const s=Math.sign(door.x),dist=abs(x-door.x),q=abs(z-wingShift(door.x))
  const localDoor=door.cx!==undefined
  const near=mode==='walk'&&(localDoor?
    roomDoorNear(door,x,z,h)||door.hold>performance.now():
    h>-.39&&h<2.9&&q<1.8&&
    (dist<(door.kind==='arch'?4.7:2.36)||(om.manualUntil>performance.now()&&s===om.manualSide&&dist<5.66)))
  door.rot+=clamp((near?1:0)-door.rot,-2.25*dt,((door.kind==="study"||door.kind==="subexit"||door.kind==="office"||door.kind==="partition"||door.kind==="garden"||door.kind==="court")?12.5:6.5)*dt)
  door.hinge.rotation.y=door.rot*door.dir*1.561
 }
 const want=mode==='walk'&&abs(x)<1.48&&abs(z-7.794)<2.25&&abs(h)<2.27
 om.doorAngle=clamp(om.doorAngle+clamp((want?1:0)-om.doorAngle,-dt*2,dt*7),0,1)
 for(const [hinge,s] of om.inner)hinge.rotation.y=s*om.doorAngle*1.568
 om.eye.value.set(x,h+1.64+(om.lift||0),z);om.ao.value=occlusionOn?1:0
 om.light.value=[0,.07,.1,.43,.85,1][time]
 const near=mode==='walk'&&abs(x)<1.31&&abs(z-10.96)<1.72&&abs(h)<2.25&&activeShot!==7
 if(near)om.until=max(om.until,performance.now()+840)
 const d=performance.now()<om.until?1:0
 om.angle=clamp(om.angle+clamp(d-om.angle,-dt*2.48,dt*5.65),0,1)
 for(const [hinge,s] of om.shutters)hinge.rotation.y=-s*om.angle*1.567
}
