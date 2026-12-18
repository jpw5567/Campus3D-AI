// The HUB interior stays in the outdoor scene. Physical coordinates are
// shared with the campus. Camera presets only move the visitor.
const hc={g:data.hubShell,ready:false}
function hcXZ(x,z){const a=x-hc.x,b=z-hc.z;return [hc.c*a+hc.s*b,hc.c*b-hc.s*a]}
function hcWorld(x,z){return [hc.x+hc.c*x-hc.s*z,hc.z+hc.s*x+hc.c*z]}
function hcPoly(x,z,poly){
 let yes=false
 for(let j=poly.length-1,i=0;i<poly.length;j=i++){
  const [a,b]=poly[j],[c,d]=poly[i]
  if((b>z)!==(d>z)&&x<(c-a)*(z-b)/(d-b)+a)yes=!yes
 }
 return yes
}
function hcDist(x,z,a,b,c,d){
 const u=c-a,v=d-b,t=clamp(((x-a)*u+(z-b)*v)/(u*u+v*v),0,1)
 return Math.hypot(x-a-t*u,z-b-t*v)
}
function hcInside(x,z){
 if(!hc.ready||abs(x-hc.x)>104||abs(z-hc.z)>104)return false
 const [u,v]=hcXZ(x,z)
 return hcZone(u,v)
}
function hcZone(x,z){
 const g=hc.g
 if(hcPoly(x,z,g.shell.outer))return 1
 if(hcPoly(x,z,g.entry.cut))return 2
 if(abs(x+22.86)<.951&&z< -25.98&&z> -32.95)return 3
 const [u,v]=hcUV(x,z)
 if(abs(u)<1.04&&(v>=-.01&&v<2.51||v<=-59.67&&v> -62.18))return 5
 if(v>=-24&&v<0&&u>=-12&&u<=14||abs(u)<=3.67&&v>=-59.68&&v< -23.999||hcPoly(x,z,g.concourse.polys[2]))return 4
}
function hcUV(x,z){
 const [a,b,c,s]=hc.g.concourse.basis
 return [(x-a)*c+(z-b)*s,(z-b)*c-(x-a)*s]
}
function hcHall(u,v,y,head){
 const {upper,underside}=hc.g.shell,info=hc.g.concourse
 const north=v< -24,landing=abs(u)<=2.14&&v>=-21.26&&v<=-13.84
 if(head){
  if(abs(u)<1.3&&(abs(v)<1.09||abs(v+59.68)<1.09))return (north?upper:info.rise)+2.276
  if(v>=0||v< -59.68)return north?6.98:42
  if(abs(u)<6.2&&v> -21.26)return 10.39
  return north||y+.319>=upper?info.cap-.085:underside-.085
 }
 if(north)return upper
 if(landing)return upper/24*clamp(Math.ceil((-v-13.84)*24/7.42),0,24)
 if(y+.319>=upper&&(abs(u)>=6.2||v<=-21.26))return upper
 return v>0?info.rise-.0201*v:info.rise*clamp((v+3.4)/3.4,0,1)
}
function hcRamp(x,z){
 const e=hc.g.entry
 const [a,b,c,d]=e.cut
 const s=(b[0]-a[0])*(z-a[1])-(b[1]-a[1])*(x-a[0])
 const l=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
 const f=(b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0])
 const which=(c[0]-a[0])*(z-a[1])-(c[1]-a[1])*(x-a[0])
 if(z< -26.045)return e.rise+.0186*(z+26.045)
 const cross=(d[0]-c[0])*(z-a[1])-(d[1]-c[1])*(x-a[0])
 return e.rise*clamp(which>0?cross/(-((c[0]-a[0])*(d[1]-a[1])-(c[1]-a[1])*(d[0]-a[0]))):s/l,0,1)
}
function hcDeck(x,z,y){
 const g=hc.g,v=g.shell
 if(hcZone(x,z)>=4)return hcHall(...hcUV(x,z),y,false)
 if(hcZone(x,z)!==1)return hcRamp(x,z)
 let at=publicSupport(g,x,z,y)
 if(y+.319>=v.upper&&!hcPoly(x,z,v.opening))at=max(at,v.upper)
 for(const [a,b,c,d,low,top] of g.guards)
   if(y+.319>=top&&hcDist(x,z,a,b,c,d)<.072)at=max(at,top)
 return at
}
function hcHead(x,z,y){
 const g=hc.g,v=g.shell,zone=hcZone(x,z)
 if(zone>=4)return hcHall(...hcUV(x,z),y,true)
 if(zone===3&&z< -29.15)return 80
 if(zone===3&&z< -27.34)return 3.764
 if(zone===3||zone===2&&z< -25.08)return g.entry.head
 if(zone===2)return g.entry.roof-.024
 const open=hcPoly(x,z,v.opening)
 if(!open&&y+.316<v.upper)return v.underside-.023
 if(g.upperCaps.some(poly=>hcPoly(x,z,poly)))return 7.85
 return max(8.62,13.17-.101*abs(x+.17*z)-.232*max(0,-z-1.7)-.115*max(0,z-5.1))-.21
}
function hcWalking(){return hc.ready&&!room&&mode==='walk'&&p.y<hc.base+14&&!!hcInside(p.x,p.z)}
function hcCan(x,z,y){
 const g=hc.g,zone=hcZone(x,z),r=.151
 if(!zone)return false
 if((zone===2||zone===3)&&z< -25.08&&z> -28.95&&abs(x+22.86)>.78)return false
 const level=hcDeck(x,z,y),height=max(y,level)+indoorBodyHeight
 if(zone>=4){
   const [u,v]=hcUV(x,z)
   if(level>y+.321)return false
   if((v< -59.45||v>-.2)&&abs(u)>.87)return false
   if(abs(abs(u)-2.11)<.20&&v> -21.35&&v< -13.69&&y<5.18)return false
   if(v< -23.91&&y<g.shell.upper-.32)return false
   if(v> -21.26&&v< -13.84&&abs(u)<2.14&&level>y+.32)return false
   for(const [a,b,c,d,lo,hi] of g.concourse.rails)
     if(y<hi&&height>lo&&hcDist(u,v,a,b,c,d)<.272)return false
 }
 if(height>hcHead(x,z,y)+.00001)return false
 for(const [u,v] of [[x-r,z],[x+r,z],[x,z+r],[x,z-r]]){
   if(zone===3&&v<= -32.95)continue
   if(zone===5&&!hcZone(u,v)&&abs(hcUV(u,v)[0])<1.015)continue
   if(!hcZone(u,v)||height>hcHead(u,v,y)+.00001)return false
 }
 for(const [l,h,a,b,lo,hi] of g.walls){
   if(y+.316>=hi||y+1.78<lo||x<l-r||x>h+r||z<a-r||z>b+r)continue
   return false
 }
 for(const [a,b,c,d,low,top] of g.guards)
   if(y+.316<top&&y+1.78>=low&&hcDist(x,z,a,b,c,d)<.181)return false
 return true
}
function hcMove(dx,dz){
 if(room||mode!=='walk'||!hc.ready||p.y>hc.base+14||abs(p.x-hc.x)>104||abs(p.z-hc.z)>104)return false
 const [x,z]=hcXZ(p.x,p.z),[a,b]=hcXZ(p.x+dx,p.z+dz),y=p.y-hc.base
 const current=hcZone(x,z),next=hcZone(a,b)
 if(!current&&!next)return false
 if(!current&&next!==3&&next!==5)return true
 const go=(u,v)=>{
    if((z< -29.05&&v<= -29.05||current===5&&abs(hcUV(u,v)[0])<1.04)&&!hcZone(u,v)){
      const [X,Z]=hcWorld(u,v)
      if(!collision(X,Z,p.y,.14)){p.x=X;p.z=Z;return true}
      return false
    }
    if(!hcCan(u,v,y))return false
    ;[p.x,p.z]=hcWorld(u,v);return true
 }
 if(!go(a,b)&&!go(a,z))go(x,b)
 return true
}
function hcAim(k){
 const [u,v,t,tilt,h]=hc.g.views[k],pt=hcWorld(u,v)
 teleport(...pt,hc.yaw+t,tilt);p.y=hc.base+h
 if(k==='hubDoor')p.y=hc.base+hcRamp(u,v)
 if(k==='hubOutside')p.y=hc.base+hcRamp(u,v)
 if(k==='hubBeyond')p.y=oldFloor(p.x,p.z,hc.base+.82)
 hc.current=k;hc.hold=true
 camera.fov=hc.g.lenses[k]||67;camera.updateProjectionMatrix()
 scActive=63;schPage(true);hud()
}
function hcNav(){
 const on=hc.ready&&!room&&mode==='walk'&&abs(p.x-hc.x)<104&&abs(p.z-hc.z)<104&&p.y<hc.base+14&&!activeShot&&(hcWalking()||hc.hold||hypot(p.x-hc.door[0],p.z-hc.door[1])<8)
 if(!on)return false
 const el=$('roomViews'),str='hubVisit-'+hc.current
 if(el.dataset.shown!==str){
   $('hud').classList.add('insideRoom')
   el.dataset.shown=str;el.hidden=false;el.replaceChildren()
   for(const [key,label] of Object.entries({...hc.g.labels,creamInside:'Creamery ↗'})){
     const btn=document.createElement('button');btn.textContent=label
     btn.classList.toggle('here',hc.current===key);btn.onclick=()=>{if(key==="creamInside")ccAim(key);else hcAim(key);$('view').focus()};el.append(btn)
   }
 }
 return true
}
// Clip only the old massing and terrain in the measured volume. Keep both
// sides of the open door in the same depth buffer, with no scene switches.
function hcMask(poly){
 const num=v=>(+v).toFixed(5)
 return '('+poly.map(([x,z],i)=>{
  const [X,Z]=poly[(i+1)%poly.length]
  if(abs(Z-z)<.000001)return 'false'
  return '(((vHP.z>'+num(z)+')!=(vHP.z>'+num(Z)+'))&&(vHP.x<'+num(x)+'+(vHP.z-('+num(z)+'))*('+num((X-x)/(Z-z))+')))'
 }).join(' ^^ ')+')'
}
function hcInstall(){
 const b=additions.find(a=>a.name==='hub')
 const [x,z]=b.pt(38.6480827,-.3532675),yaw=2.18855637+b.a
 Object.assign(hc,{x,z,yaw,base:oldBase+2.735-hc.g.shell.upper,c:cos(yaw),s:sin(yaw),ready:true})
 hc.door=hcWorld(...hc.g.entry.center)
 hc.g.views.hubBeyond=[-22.96,-37.51,1.56,.061,0]
 hc.g.labels.hubBeyond='Sidewalk'
 const g=hc.g,shell=hcMask(g.shell.outer),entry=hcMask(g.entry.cut)
 const orig=new Map(),pos=new T.Vector3(x,hc.base+2,z)
 for(const m of meshes){
   const s=m.geometry.boundingSphere
   if(!s||pos.distanceTo(s.center)>s.radius+95)continue
   const a=m.material
   if(!a||!a.isMaterial||a.isShaderMaterial)continue
   if(!orig.has(a)){
    const mat=a.clone(),prev=a.onBeforeCompile.bind(a)
    mat.customProgramCacheKey=()=>a.customProgramCacheKey()+'_HUBcut'
    mat.onBeforeCompile=function(sh,ren){
      prev(sh,ren)
      sh.vertexShader='varying vec3 vHP;\n'+sh.vertexShader.replace('#include <begin_vertex>',`#include <begin_vertex>
       vec3 vv=(modelMatrix*vec4(position,1.)).xyz-vec3(${x.toFixed(6)},${hc.base.toFixed(6)},${z.toFixed(6)});
       vHP=vec3(dot(vv.xz,vec2(${hc.c},${hc.s})),vv.y,dot(vv.xz,vec2(${-hc.s},${hc.c})));`)
      sh.fragmentShader='varying vec3 vHP;\n'+sh.fragmentShader.replace('void main() {',`void main() {
       if(vHP.z< -26.543&&vHP.z> -32.96&&abs(vHP.x+22.858)<2.46&&vHP.y>.76+.0186*(vHP.z+26.045)&&vHP.y<6.13&&(vHP.z< -28.93||vHP.y<4.33))discard;
       if(vHP.y>-.38&&vHP.y<12.1){
        vec2 uvh=mat2(${g.concourse.basis[2]},${-g.concourse.basis[3]},${g.concourse.basis[3]},${g.concourse.basis[2]})*(vHP.xz-vec2(${g.concourse.basis[0]},${g.concourse.basis[1]}));
        bool lane=abs(uvh.x)<1.082;
        if(lane&&uvh.y>-.32&&uvh.y<.96&&vHP.y>.18&&vHP.y<2.57)discard;
        if(lane&&uvh.y< -59.41&&uvh.y> -60.47&&vHP.y>4.074&&vHP.y<6.48)discard;
        if(uvh.y<-.018&&uvh.y> -24.04&&uvh.x>=-12.&&uvh.x<=14.&&vHP.y<(abs(uvh.x)<6.25&&uvh.y> -21.33?11.97:7.82))discard;
        if(abs(uvh.x)<3.68&&uvh.y<= -23.9&&uvh.y>=-59.677&&vHP.y>4.06&&vHP.y<7.82)discard;
        if(uvh.x>13.97&&uvh.x<52.4&&vHP.y<7.815&&${hcMask(g.concourse.polys[2])})discard;
       }
       if(abs(vHP.x)<27.&&abs(vHP.z)<28.&&vHP.y<14.1&&vHP.y> -3.){
         bool jamb=abs(vHP.x+22.858)<.984&&vHP.z< -25.76&&vHP.z> -27.25&&vHP.y<3.144&&vHP.y>.866;
         if(jamb||(${entry}&&vHP.y<4.205)||(${shell}&&vHP.y<max(8.62,13.17-.101*abs(vHP.x+.17*vHP.z)-.232*max(0.,-vHP.z-1.7)-.115*max(0.,vHP.z-5.1))+.17)) discard;
       }`)
    }
    orig.set(a,mat)
   }
   m.material=orig.get(a)
 }
 const {env,shader}=buildStudy(T,g)
 hc.group=new T.Group()
 for(const obj of [...env.children])hc.group.add(obj)
 hc.group.position.set(x,hc.base,z);hc.group.rotation.y=-yaw
 hc.group.name='HUB • connected atrium';scene.add(hc.group)
 hc.shader=shader
}
