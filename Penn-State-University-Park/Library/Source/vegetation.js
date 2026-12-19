// Real tree centres, heights and crown radii. Only the trees on the front
// lawn need the fine branching visible when coming up from the Mall.
function leafSpray(x,y,z,s,v,a,tint){
 const dx=s*cos(a),dz=s*sin(a),r=sin(v)*s*.9,b=cos(v)*s*.9
 const pt=(i,j)=>world(x+dx*i-r*j*sin(a),y+b*j,z+dz*i+r*j*cos(a))
 face(pt(-1,-1),pt(1,-1),pt(1,1),pt(-1,1),tint,'bough',[0,0,1,1])
}
function studyTree(x,z,h,R,t,u,conifer){
 const aroundSchwab=hypot(x+23.88,z-311.69)<65||hypot(x+120.53,z+1048.5)<85||hypot(x-schX,z-schZ)<63||hypot(x-caX,z-caZ)<61||hypot(x-bo.x,z-bo.z)<48||hypot(x+67.96,z-114.34)<73||hypot(x-6.72,z-40.42)<73||hypot(x-232.31,z-47.44)<67||hypot(x-306.84,z-110.69)<68||hypot(x-326.68,z+26.24)<105||hypot(x-54.47,z-254.13)<76||hypot(x-112.58,z-47.58)<62
 if(!aroundSchwab&&Math.hypot(x-197,z-188)>91||R<.4)return false
 const old=section;section='Lawn trees'
 const rnd=prng(991+Math.floor(x*60+z*130))
 const near=hypot(x-206,z-193)<51||hypot(x-schX,z-schZ)<39||hypot(x-caX,z-caZ)<39||hypot(x-bo.x,z-bo.z)<39||hypot(x+67.96,z-114.34)<43||hypot(x-6.72,z-40.42)<43||hypot(x-232.31,z-47.44)<42||hypot(x-306.84,z-110.69)<38||hypot(x-54.47,z-254.13)<53||hypot(x-112.58,z-47.58)<42||hypot(x-326.68,z+26.24)<72
 const tone=rgb(t).clone().lerp(rgb('8ba550'),.28+rnd()*.18)
 const trunk='6a5540'
 if(conifer){
  cyl(0,h*.47-.21,0,u,h*.94+.5,'5b493c',7,u*.21,'wood')
  const n=h>6?13:9
  for(let i=0;i<=n;i++){
   const f=i/n,z0=h*(.155+.797*f),d=R*(1-.91*f)*(.88+.15*rnd())
   const tint=rgb('457053').clone().multiplyScalar(.53+.64*f)
   for(let j=0;j<9;j++){
    const a=i*2.399+j*tau/9+rnd()*.23,r=d*(.82+.27*rnd()),s=Math.max(r*.48,h/n*.55)
    const y=z0+rnd()*h/n*.52,rise=h/n*.41
    const col=tint.clone().multiplyScalar(.78+rnd()*.45).getHexString()
    if(j%3===0)rod([0,y+rise,0],[r*.78*cos(a),y,r*.78*sin(a)],u*(.091-.048*f),trunk,4)
    leafSpray(.67*r*cos(a),y,.67*r*sin(a),s,.98,a+pi/2,col)
    leafSpray(.38*r*cos(a),y+rise,.38*r*sin(a),s,-.23,a,col)
   }
  }
  section=old;return true
 }
 cyl(0,h*.195-.23,0,u*1.13,h*.39+.48,trunk,8,u*.69,'wood')
 cyl(0,.18,0,u*1.58,.53,'5c4938',8,u*1.05,'wood')
 const count=near?(R>4?14:10):(R>4?8:6),spread=.85+.15*rnd()
 const tilt=(rnd()-.5)*.33
 for(let i=0;i<=count;i++){
  const a=i*2.3999+.48*rnd(),f=i/count,d=i===count?0:R*(.44+.28*rnd())*(1-.44*f*f)
  const size=R*(.355+.144*rnd()),y=(.47+f*.36+.08*rnd())*h
  const x=cos(a)*d+tilt*R*f,z=sin(a)*d*spread
  const joint=[x*.37+h*.016*sin(a),h*(.33+.08*rnd()+f*.16),z*.39]
  rod([0,h*(.235+.14*f),0],joint,u*(.31+.19*f),trunk,5)
  rod(joint,[x,y,z],u*.217,'675342',4)
  const branch=tone.clone().lerp(rgb('c2c46b'),rnd()*.11)
  for(let k=0;k<(near?12:9);k++){
   const b=k*2.4+.66*rnd(),dy=(rnd()-.48)*size*1.22,s=size*(.58+.37*rnd()),l=sqrt(rnd())*.81*size
   const cx=x+cos(b)*l,cz=z+sin(b)*l,cy=min(y+dy,h-s*.78)
   if(near&&k<3)rod([x*.7+joint[0]*.3,y*.7+joint[1]*.3,z*.7+joint[2]*.3],[cx,cy,cz],u*.096,'5a4c3b',3)
   const light=clamp(.32+.81*(cy/h-.32)+.24*rnd()+.24*dy/size+.12*l/size,.28,1.32)
   const colour=branch.clone().multiplyScalar(light).getHexString()
   leafSpray(cx,cy,cz,s,(rnd()-.5)*2.19,b,colour)
   if(k<5)leafSpray(cx,cy,cz,s*.96,1.03,b+pi/2,colour)
  }
 }
 section=old
 return true
}
function studyMeadow(){
 // Individual grass tufts only on the lawn, outside paths and planting beds.
 const rnd=prng(7788)
 frame();section='Short grass';lod=1
 mallPlants()
 // Small interlocking leafy sprays break the faceted silhouettes of
 // the surveyed shrubs without placing extra hedges in the walks.
 const twig=prng(20263)
 for(const [u,v,ground,r,h,bloom] of data.schHedges){
  const [x,z]=schWorld(u,v)
  const count= h>2?138:56
  for(let j=0;j<count;j++){
   const a=j*2.4,f=twig(),d=r*(.89+twig()*.25)*(1-.65*max(0,(f-.51)*2))
   const s=r*(.32+.22*twig()),y=ground+oldBase+h*(.09+f*.887)
   const col=rgb('698747').clone().multiplyScalar(.28+.59*f+.3*twig()).getHexString()
   leafSpray(x+cos(a)*d,y,z+sin(a)*d,s,.47+twig(),a+pi/2,col)
   if(bloom&&f>.89)leafSpray(x+cos(a)*d,y+.06,z+sin(a)*d,.15,.62,a,'dfdaaf')
  }
 }
 delete data.schHedges
 // Follow the mapped planting beds, with clear openings at the lamps and stairs.
 for(const [u,v,n,dx,dz,w] of [[-14.76,22.57,16,.623,0,.71],[-14.65,23.79,9,.573,0,.83],
  [4.74,22.46,17,.544,0,.734],[8.33,23.78,10,.588,0,.683],
  [-16.22,-9.7,30,0,.638,.556],[16.37,-13.43,10,0,.604,.628],[16.36,-1.95,24,0,.631,.62]]){
  for(let i=0;i<n;i++){
   const [x,z]=caWorld(u+i*dx,v+i*dz),h=w*(.94+.48*twig())
   for(let k=0;k<39;k++){
    const a=k*2.4,d=sqrt(twig()),y=h*sqrt(1-d*d)*(.68+.31*twig())
    const tone=rgb('759548').clone().multiplyScalar(.27+.71*y/h+.1*twig()).getHexString()
    leafSpray(x+d*w*cos(a),terrain(x,z)+.106+y,z+d*w*sin(a),.206+.135*twig(),.21+1.12*twig(),a,tone)
   }
  }
 }
 for(const [x,z,r] of data.shrubs){
  if(r<.6||hypot(x-211,z-199)>56&&hypot(x-schX,z-schZ)>48&&hypot(x-caX,z-caZ)>48&&hypot(x-bo.x,z-bo.z)>35&&hypot(x+67.96,z-114.34)>53&&hypot(x-6.72,z-40.42)>54&&hypot(x-232.31,z-47.44)>42&&additions.every(v=>v.n<90||hypot(x-v.x,z-v.z)>v.r+7))continue
  const height=.42+r*.23
  for(let j=0;j<58;j++){
   const a=j*2.4,l=sqrt(twig()),s=.19+r*.143*twig()
   const y=.31+height*sqrt(1-l*l)+s*(twig()-.44)
   const col=rgb('77974c').clone().multiplyScalar(.31+.6*y+.31*twig()).getHexString()
   leafSpray(x+cos(a)*l*r,y+terrain(x,z),z+sin(a)*l*r,s,.2+1.24*twig(),a,col)
  }
 }
 // Groundcover follows the surveyed curved planting beds flanking
 // the armillary, leaving both the centre and all walks clear.
 for(const rings of data.s.garden||[]){
  const [u,v]=relative(rings[0][0],rings[0][1],oldX,oldZ,oldA)
  if(!(abs(u)<13&&v>41&&v<47))continue
  const b=bounds(rings[0])
  for(let j=0;j<620;j++){
   const x=mix(b.x,b.X,twig()),z=mix(b.z,b.Z,twig())
   if(!includes(rings[0],x,z))continue
   const [a0,b0]=relative(x,z,oldX,oldZ,oldA)
   const h=.1375-.01375*(b0-30)+oldBase+twig()*.195,s=.142+.13*twig(),a=twig()*tau
   const colour=rgb('8aab53').clone().multiplyScalar(.43+.39*twig()+.52*h).getHexString()
   leafSpray(x,h,z,s,.44+twig(),a,colour)
   leafSpray(x,h,z,s,.28+twig(),a+1.58,colour)
  }
 }
 // Soft silhouettes at the foot of the terrace. Keep the stems off the walks.
 for(const side of [-1,1])for(let i=0;i<870;i++){
  const u=side*(5.91+twig()*7.78),v=28.66+twig()*1.39
  const [x,z]=toSite(u,v)
  const h=terrain(x,z)+.21+.17*twig()
  leafSpray(x,h,z,.14+.12*twig(),twig(),twig()*tau,twig()<.45?'627843':'728356')
 }
 const mask=[]
 for(const k of ['plaza','bed','garden','road','path','brickway','pad','curb','stoneway','osmwalk','bitumen','osmroad','lot']){
  for(const rings of data.s[k]||[]){
   let b=bounds(rings[0])
   if(b.x<261&&b.X>183&&b.z<253&&b.Z>160)mask.push({...b,rings})
  }
 }
 for(let n=0;n<7400;n++){
  const a=(rnd()-.5)*65,b=33+rnd()*49,x=oldX+cos(oldA)*a-sin(oldA)*b,z=oldZ+sin(oldA)*a+cos(oldA)*b
  if(abs(a)<24&&b<53&&courtHeight(a,b)>-.01375*(b-30)-.53)continue
  if(mask.some(r=>r.x-.08<x&&r.X+.08>x&&r.z-.08<z&&r.Z+.08>z&&includes(r.rings[0],x,z,.09)&&!r.rings.slice(1).some(t=>includes(t,x,z))))continue
  const y=terrain(x,z)+.016,q=rnd()*6,s=.055+rnd()**3*.105,dx=s*cos(q),dz=s*sin(q)
  const t=['a3b859','899e42','c2dc85','aec76d','90b442'][floor(rnd()*5)]
  for(let j of [-1,1]){
   let u=j<0?dx:dz,v=j<0?dz:-dx
   face([x-u,y,z-v],[x+u,y,z+v],[x+u+.031,y+s,z+v],[x-u+.031,y+s,z-v],t,'sprig',[0,0,1,1])
  }
 }
 flush();lod=0
}
