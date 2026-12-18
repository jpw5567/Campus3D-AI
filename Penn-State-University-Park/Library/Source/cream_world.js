// The shop and the pavement share one campus camera and depth buffer.
const cc={g:data.creamStudy,x:229.300653,z:-630.309011,yaw:2.198592654,ready:false}
function ccXZ(x,z){const a=x-cc.x,b=z-cc.z;return [cc.c*a+cc.s*b,cc.c*b-cc.s*a]}
function ccWorld(x,z){return [cc.x+cc.c*x-cc.s*z,cc.z+cc.s*x+cc.c*z]}
function ccRegion(x,z){
 if(x>=-537.13&&x<=-494.28&&z>=-4.99&&(z<1.14||x>=-523.4&&x<=-514.05&&z<=(x<-519.1?10.61:8.54)))return 2
 if(x>=29.2&&x<=48.50&&z>=0&&z<24.45)return 2
 if(x>=-58&&x<=40&&z>=-9.92){
   if(z<2.28&&(z<0||abs(x)>2.8))return 2
   if(x>=25.29&&z<15&&(z<10.5||x>26.02&&z<11.7||x>27.5))return 2
 }
 return hcPoly(x,z,cc.g.shell.outer)?1:0
}
function ccHere(x,z,y){return cc.ready&&!room&&mode==='walk'&&abs(x-cc.x)<365&&abs(z-cc.z)<465&&y<cc.base+6.64&&ccRegion(...ccXZ(x,z))}
// The leaves are stored fully open for Blender. A proximity curve opens
// both leaves before the player reaches the outward swing on either side.
function ccDoorOpen(u,v){
 const t=clamp((3.16-hypot(u-25.323,max(0,abs(v-9.43)-.78)))/1.78,0,1)
 return t*t*(3-2*t)
}
function ccCeil(u,v){
 if(abs(u-25.292)<.113&&v>8.39&&v<10.47)return 2.307
 if(u< -490)return v>0&&u>=-523.4&&u<=-514.05?-2.245:100
 if(u>29){
   for(const [x,z]of cc.g.parasols){const d=hypot(u-x,v-z);if(d<1.48)return 2.51-d*.315}
   return 100
 }
 if(u< -12)return v<-.2?100:3.102
 if(u< -4.95)return v>-.17?3.031:100
 if(v< -1.48)return 100
 if(abs(u-27.96)<.28&&[1.18,3.46,6.09,8.72,10.67].some(a=>abs(a-v)<.28))return 2.866
 if(u>25.29&&v>2.25)return v<11.57?3.32:100
 if(u>27.48&&v>10.65)return 3.302
 if(v< -.15||abs(u)>2.8&&v<2.26)return abs(v-.75)<.32&&[4.1,8.6,13.45,17.5,21.6,25.89].some(x=>abs(x-u)<.35)?2.81:3.325
 if(v<2.49&&abs(u)<2.8)return 2.217
 if(abs(u-4.48)<.62&&abs(v-3.39)<.33||abs(u-5.83)<.62&&abs(v-6.222)<.33)return 2.115
 if(hypot(u-8.592,v-10.36)<.472||hypot(u-6.752,v-10.344)<.486||hypot(u-5.259,v-12.029)<.486)return 1.965
 if(hypot(u-7.47,v-9.84)<.62||hypot(u-4.88,v-12.1)<.62)return 2.025
 if(hypot(u-7.6,v-12.6)<3.01)return 2.651
 if(u>=9.74&&v>=2.27&&v<10.51){
   if(u<=9.82+1.77*(1-((v-6.39)/4.11)**2))return 3.228
   return 6.11
 }
 if(u> -1.38&&u<6.34&&v>4.61&&v<7.11)return 3.058
 if(u>6.4&&v>4.21&&abs(hypot(u-5.87,v-6.51)-3.18)<.35)return 3.125
 return 3.31
}
function ccEye(){
 const q=cc.bookmarkEye
 if(q&&hypot(p.x-q[0],p.z-q[1])<.04&&p.grounded)return q[2]
 cc.bookmarkEye=null
 return 1.61
}
function ccHead(){return cc.base+ccCeil(...ccXZ(p.x,p.z))}
function ccGrade(u,v){
 if(ccRegion(u,v)===1)return 0
 if(u< -490&&u>=-523.4&&u<=-514.05&&v>=-4.98&&v<=(u<-519.1?10.61:8.54)){
   if(u>=-519.06&&u<=-514.193&&v>=-4.743)return -6.28+.121*(1+(v>=-4.383)+(v>=-4.023)+(v>=-2.386)+(v>=-2.023))
   if(u< -519.06&&v>.092)return -5.675
 }
 const [U,V,H]=cc.g.grade
 if(u<U[0]||u>U.at(-1)||v<V[0]||v>V.at(-1))return oldFloor(...ccWorld(u,v),cc.base)-cc.base
 let i=0,j=0
 while(i<U.length-2&&u>U[i+1])i++
 while(j<V.length-2&&v>V[j+1])j++
 const s=(u-U[i])/(U[i+1]-U[i]),t=(v-V[j])/(V[j+1]-V[j])
 const a=H[j][i],b=H[j][i+1],c=H[j+1][i],d=H[j+1][i+1]
 return s<t?a+(c-a)*t+(d-c)*s:a+(b-a)*s+(d-b)*t
}
function ccFoot(u,v,y){
 let top=ccGrade(u,v)
 for(const [a,b,c,d,H] of cc.g.support)if(u>=a-.005&&u<=b+.005&&v>=c-.005&&v<=d+.005&&H<=y+.319&&H>top)top=H
 return top
}
function ccWalkable(u,v,y){
 const g=cc.g,r=.149
 const up=max(ccFoot(u,v,y),y)+indoorBodyHeight
 const porch=abs(u-25.292)<1.4&&abs(v-9.43)<1.38
 if(porch){
   const k=ccDoorOpen(u,v)
   for(const [x,z,t] of g.westDoors){
     const a=t*k,sg=t>0?1:-1
     const side=(u-x)*cos(a)-(v-z)*sin(a)
     const along=sg*((u-x)*sin(a)+(v-z)*cos(a))
     if(hypot(max(-along,along-.912,0),max(0,abs(side)-.036))<r)return false
     if(along>.08&&along<.89&&side>-.095-r&&side<.032)return false
     if(hypot(along-.803,max(0,side-.12,-side))<r)return false
   }
 }
 if(up>ccCeil(u,v)+.0001)return false
 if(v<=.16&&v>=-.17&&abs(u)<2.94&&(abs(u)>1.56||abs(u)<.273))return false
 if(hypot(abs(u)-2.42,v+.60)<.26&&y<.99)return false
 for(const [a,b] of [[u-r,v],[u+r,v],[u,v-r],[u,v+r]]){
   if(b>0&&v>0&&abs(u)>1.58){
     const n=ccRegion(a,b),m=ccRegion(u,v)
     if(n!==m&&(n===1||m===1||a>-57.99&&a<28.15&&b<14.61)){
       if(!(porch&&abs(a-25.29)<.17&&abs(u-25.29)<.17&&n+m===3&&b>8.50&&b<10.36))return false
     }
   }
   if(up>ccCeil(a,b)+.0001)return false
 }
 for(const [x,X,z,Z,bot,top] of g.walls){
   if(y+.316<top&&y+1.79>bot&&u>x-r&&u<X+r&&v>z-r&&v<Z+r)return false
 }
 for(const [x,z,X,Z,bot,top] of g.guards)
   if(y+.316<top&&y+1.79>bot&&hcDist(u,v,x,z,X,Z)<.181)return false
 return true
}
function ccStep(dx,dz){
 if(!cc.ready||room||mode!=='walk'||abs(p.x-cc.x)>365||abs(p.z-cc.z)>465||p.y>cc.base+6.64)return false
 const [x,z]=ccXZ(p.x,p.z),[a,b]=ccXZ(p.x+dx,p.z+dz),y=p.y-cc.base
 let here=ccRegion(x,z),next=ccRegion(a,b)
 if(!here&&!next)return false
 if(!here&&next===1)return true
 const go=(u,v)=>{
   if(!ccRegion(u,v)){
     if(v>-.28&&u>-57.99&&u<28.15&&v<14.61)return false
     const [X,Z]=ccWorld(u,v)
     if(collision(X,Z,p.y,.21))return false
     p.x=X;p.z=Z;return true
   }
   if(!ccWalkable(u,v,y))return false
   ;[p.x,p.z]=ccWorld(u,v);return true
 }
 if(!go(a,b)){
   if(abs(a-x)>.00001&&go(a,z))return true
   if(abs(z-b)>.00001)go(x,b)
 }
 return true
}
function ccAim(k){
 let [u,v,t,pitch,h]=cc.g.views[k]
 teleport(...ccWorld(u,v),cc.yaw+t,pitch)
 p.y=cc.base+ccGrade(u,v)+h; if(!ccRegion(u,v))p.y=oldFloor(p.x,p.z,cc.base)+h
 cc.current=k;hc.hold=true
 cc.bookmarkEye=(k==='creamFlagsOut'||k==='creamFlagsFront')?[p.x,p.z,4.932]:k==='creamReturn'?[p.x,p.z,1.29]:k==='creamBrewers'?[p.x,p.z,1.652]:null
 camera.fov=cc.g.lenses[k]||70;camera.updateProjectionMatrix()
 scActive=63;schPage(true);hud()
}
function ccNav(){
 if(!cc.ready||room||activeShot||mode!=='walk')return false
 if(cc.current!=='creamIM'&&!cc.current?.startsWith('creamRoute')&&(abs(p.x-cc.x)>76||abs(p.z-cc.z)>76||p.y>cc.base+7))return false
 if(!ccHere(p.x,p.z,p.y)&&hypot(p.x-cc.x,p.z-cc.z)>29&&cc.current!=="creamIM"&&!cc.current?.startsWith("creamRoute"))return false
 const el=$('roomViews'),key='cc-'+cc.current
 if(el.dataset.shown!==key){
  $('hud').classList.add('insideRoom')
  el.dataset.shown=key;el.hidden=false;el.replaceChildren()
  if(cc.current?.startsWith("creamRoute")){ccRoadPreset(cc.current);return true}
  for(const [k,s] of Object.entries({creamRoute0:'Walk to IM →',...cc.g.labels,hubShell:'HUB ↗'})){
   if(k.startsWith('creamRoute')&&k!=='creamRoute0')continue
   const b=document.createElement('button');b.textContent=k==='creamRoute0'?'Curtin walk →':s;b.classList.toggle('here',k===cc.current)
   b.onclick=()=>{if(k==='hubShell')hcAim(k);else ccAim(k);$('view').focus()};el.append(b)
  }
 }
 return true
}
function ccInstall(){
 const {x,z,yaw,g}=cc
 cc.c=cos(yaw);cc.s=sin(yaw);cc.base=oldBase+8.50694
 const {creamInside,...labels}=g.labels
 g.labels={creamInside,creamOutside:"Curtin Road",creamThreshold:"Entrance",creamBackDoor:"Back door",creamUpper:"Upper windows",...labels}
 g.labels.creamOutside='Curtin Road';g.views.creamOutside=[-.92,-9.67,Math.PI/2,.134,0];g.lenses.creamOutside=74
 g.labels.creamThreshold='Entrance';g.views.creamThreshold=[-.92,-3.13,Math.PI/2,.022,0];g.lenses.creamThreshold=75
 const pos=new T.Vector3(x,cc.base+2,z),orig=new Map(),cut=hcMask(g.shell.outer).replaceAll('vHP','vShop')
 for(const m of meshes){
    const s=m.geometry.boundingSphere,mat=m.material
    if(!s||pos.distanceTo(s.center)>s.radius+550||!mat?.isMaterial||mat.isShaderMaterial)continue
    if(!orig.has(mat)){
      const a=mat.clone(),previous=mat.onBeforeCompile.bind(mat)
      a.customProgramCacheKey=()=>mat.customProgramCacheKey()+'_Berkey'
      a.onBeforeCompile=function(sh,renderer){
        previous(sh,renderer)
        sh.vertexShader='varying vec3 vShop;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vec3 cs=(modelMatrix*vec4(position,1.)).xyz - vec3('+x+','+cc.base+','+z+');vShop=vec3(dot(cs.xz,vec2('+cc.c+','+cc.s+')),cs.y,dot(cs.xz,vec2('+(-cc.s)+','+cc.c+')));')
        sh.fragmentShader='varying vec3 vShop;\n'+sh.fragmentShader.replace('void main() {','void main() { if(vShop.x> -537.1&&vShop.x< -494.3&&vShop.z> -4.85&&vShop.z<1.17&&vShop.y> -6.04&&vShop.y< -4.8)discard; if(vShop.y> -1.62&&vShop.y<17.55){if(vShop.x>29.2&&vShop.x<48.5&&vShop.z>=0.&&vShop.z<24.45&&vShop.y<1.85)discard;if(vShop.x> -55.&&vShop.x< -37.445&&vShop.z> -5.4&&vShop.z<2.32)discard;if(vShop.x> -58.&&vShop.x<40.&&vShop.z> -9.92&&vShop.z<15.&&vShop.y<1.82&&(vShop.z<2.28||(vShop.x>25.28&&(vShop.z<11.67||vShop.x>28.135))))discard;if(vShop.x>-4.993&&vShop.x<27.577&&vShop.z>-.14&&vShop.z<15.63&&vShop.y<6.4){if(vShop.z<2.29||(vShop.x>25.21&&vShop.z<11.54)||'+cut+')discard;}if(vShop.x> -37.45&&vShop.x<27.6&&vShop.z>-.15&&vShop.z<.16)discard;if(vShop.x>27.45&&vShop.x<27.71&&vShop.z>-.01&&vShop.z<11.87)discard;}')
      }
      orig.set(mat,a)
    }
    m.material=orig.get(mat)
 }
 const regular=[],letters=[],brews=new Set(g.brewPrint.map(e=>e[0]))
 g.signs.forEach((r,i)=>!brews.has(i)&&(g.pennantLabels.some(([l,h])=>i>=l&&i<h)?letters:regular).push(r))
 const {env,shader,hinges}=buildStudy(T,{...g,signs:regular})
 ccLettering(env,letters)
 ccBrewerGraphics(env,g)
 cc.hinges=hinges
 cc.group=new T.Group()
 for(const a of [...env.children])cc.group.add(a)
 cc.group.position.set(x,cc.base,z);cc.group.rotation.y=-yaw
 cc.group.name='Berkey Creamery';scene.add(cc.group);cc.shader=shader
 cc.ready=true
}
function ccTick(){
 if(!cc.ready)return
 cc.group.visible=abs(p.x-cc.x)<650&&abs(p.z-cc.z)<650
 if(!cc.group.visible)return
 const [u,v]=ccXZ(p.x,p.z)
 const openness=!room&&p.y<cc.base+3.18?ccDoorOpen(u,v):0
 if(cc.openness!==openness){
   cc.openness=openness
   cc.hinges.forEach((pivot,i)=>{pivot.rotation.y=(openness-1)*cc.g.westDoors[i][2]})
 }
 cc.shader.uniforms.dark.value=[0,.04,.13,.42,.81,1][time]
 for(const mat of cc.brewInk)mat.color.setScalar(.935-cc.shader.uniforms.dark.value*.731)
 cc.pennantInk.color.setScalar(1-cc.shader.uniforms.dark.value*.74)
 cc.shader.uniforms.ao.value=occlusionOn?1:0
}


// The walk is a sequence of viewpoints on one continuous campus.
function ccRoadPreset(k){
 const stops=cc.g.routeStops;
 if(!stops||!stops.length)return;
 const at=Number(k.replace("creamRoute","")),i=Math.max(0,Math.min(at,stops.length-1));
 let dist=0,total=0;
 for(let j=1;j<stops.length;j++){
  const d=Math.hypot(stops[j][1]-stops[j-1][1],stops[j][2]-stops[j-1][2]);
  total+=d;if(j<=i)dist+=d
 }
 const el=$("roomViews"),go=(title,n,sel=false)=>{
  const b=document.createElement('button'); b.textContent=title;b.classList.toggle('here',sel);
  b.onclick=()=>{ccAim(typeof n==='number'?'creamRoute'+n:n);$('view').focus()};el.append(b)
 }
 go('‹ Creamery','creamEast');
 if(i>0)go('← Previous',i-1);
 go(stops[i][0]+' · '+Math.round(dist)+' / '+Math.round(total)+' m',i,true)
 if(i<stops.length-1)go('Next →',i+1)
 for(let n of [0,4,11,20,27,36,44])if(stops[n]&&n!==i)go(stops[n][0],n)
}


// One transparent atlas serves every upright letter on both faces.
function ccLettering(env,rows) {
 const sheet=document.createElement("canvas");sheet.width=sheet.height=1024
 const ctx=sheet.getContext('2d'),positions=[],uv=[],tri=[]
 ctx.textAlign="center";ctx.textBaseline="middle"
 const letters=new Map()
 for(const [x,z,y,w,h,text,ink,,a] of rows){
  const key=text+ink
  let i=letters.get(key)
  if(i===undefined){
    i=letters.size;letters.set(key,i)
    ctx.fillStyle='#'+ink;ctx.font='900 62px Arial'
    ctx.fillText(text,(i%12)*84+42,Math.floor(i/12)*84+44,69)
  }
  const l=(i%12)*84,b=Math.floor(i/12)*84,n=positions.length/3
  for(const [s,t] of [[-1,-1],[1,-1],[1,1],[-1,1]]){
    positions.push(x+cos(a)*s*w/2,y+t*h/2,z-sin(a)*s*w/2)
    uv.push((l+42+s*40)/1024,1-(b+42-t*40)/1024)
  }
  tri.push(n,n+1,n+2,n,n+2,n+3)
 }
 const geo=new T.BufferGeometry()
 geo.setAttribute('position',new T.Float32BufferAttribute(positions,3))
 geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2));geo.setIndex(tri)
 const tex=new T.CanvasTexture(sheet);tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
 cc.pennantInk=new T.MeshBasicMaterial({map:tex,transparent:true,depthWrite:false,side:T.FrontSide})
 const mesh=new T.Mesh(geo,cc.pennantInk);mesh.renderOrder=1
 mesh.name='Café pennants • lettering';env.add(mesh)
}
// One indexed mesh for the twelve round graphics. UVs select the roundel
// on the original game badge.
function ccBrewerGraphics(env,g){
 const positions=[],uv=[],index=[]
 for(const [x,z,y,r] of g.brewSeals){
   const off=positions.length/3
   positions.push(x,y,z);uv.push(.5,.5)
   for(let i=0;i<=48;i++){
      const s=Math.cos(i*Math.PI/24),t=Math.sin(i*Math.PI/24)
      positions.push(x+r*s,y+r*t,z);uv.push(.5+117/334*s,.5+117/236*t)
      if(i)index.push(off,off+i,off+i+1)
   }
 }
 function attach(pos,uv,indices,tex,name){
   const geo=new T.BufferGeometry()
   geo.setAttribute('position',new T.Float32BufferAttribute(pos,3))
   geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2)); geo.setIndex(indices)
   tex.colorSpace=T.SRGBColorSpace;tex.anisotropy=4
   const mat=new T.MeshBasicMaterial({map:tex,alphaTest:.2,side:T.FrontSide})
   const mesh=new T.Mesh(geo,mat)
   mesh.name=name;env.add(mesh);return mat
 }
 const logo=new T.TextureLoader().load('data:image/png;base64,BREWER_BADGE_PNG',()=>{cc.sealReady=true})
 const seal=attach(positions,uv,index,logo,'Creamery • game badge')
 const canvas=document.createElement('canvas');canvas.width=1024;canvas.height=512
 const k=canvas.getContext('2d'),pts=[],coords=[],tris=[],cells=new Map()
 k.textAlign='center';k.textBaseline='middle'
 function print(t,x,y,size,width,fg){k.font='bold '+size+'px Arial';k.fillStyle=fg;k.fillText(t,x,y,width)}
 for(const [ix,kind] of g.brewPrint){
    const [x,z,y,w,h,t,fg,bg,a0]=g.signs[ix],key=t+bg+kind
    if(!cells.has(key)){
      const idx=cells.size
      if(idx>=32)throw Error('Coffee labels exceed sheet')
      cells.set(key,idx);k.save();k.translate((idx%4)*256,Math.floor(idx/4)*64)
      k.fillStyle='#'+bg;k.fillRect(0,0,256,64)
      if(kind==='warning'){
         k.fillStyle='#df8a21';k.fillRect(100,2,154,24)
         print('WARNING',177,15,20,144,'#151719')
         print('HOT LIQUID',176,44,28,142,'#f5f5ee')
         k.fillStyle='white';k.fillRect(19,34,55,7);k.fillRect(24,41,45,8)
         k.font='26px Arial';k.fillText('~ ~ ~',47,21)
      }else if(kind==='tap'){
         k.fillStyle='#994742';k.fillRect(14,3,228,2);k.fillRect(14,59,228,2)
         print('BUNN',128,23,44,205,'white');print('SAFETY-FRESH',128,48,17,192,'#ebe7e4')
      }else print(t,128,33,kind==='blend'?31:41,232,kind==='blend'&&['ede7ce','e9c775'].includes(bg)?'#253452':'#ffffff')
      k.restore()
    }
    const i=cells.get(key),N=kind==='warning'?12:1
    const cs=Math.cos(a0),sn=Math.sin(a0)
    for(let l=0;l<=N;l++){
       const a=2*l/N-1,off=pts.length/3
       for(const b of [-1,1]){
          let u=a*w*.5,v=b*h*.5
          if(kind==='warning'){
             // Parameterise the decal on the same frustum as the steel basket.
             const r=.069+.32*(y-1.575)+.001,t=a0+u/r,rt=r+.32*v
             pts.push(x-r*sn+rt*Math.sin(t),y+v,z-r*cs+rt*Math.cos(t))
          }else pts.push(x+cs*u,y+v,z-sn*u)
          coords.push(((i%4)*256+128+a*126)/1024,1-(Math.floor(i/4)*64+32-b*31)/512)
       }
       if(l>0)tris.push(off-2,off,off+1,off-2,off+1,off-1)
    }
 }
 const printing=attach(pts,coords,tris,new T.CanvasTexture(canvas),'Coffee labels and caution plates')
 cc.brewInk=[seal,printing]
}
