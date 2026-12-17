// Tiled ground materials. One repeat spans 2.4–5 metres, so running-bond
// dimensions, broom strokes and aggregate stay stable from step to step.
function groundMaterials(){
 const r=prng(19870)
 function speck(g,n,qty){
  for(let i=0;i<qty;i++){
   g.fillStyle=r()>.52?'rgba(255,244,218,.21)':'rgba(31,24,18,.18)'
   g.fillRect(n*r(),n*r(),.4+1.7*r(),.38+1.6*r())
  }
 }
 const brick=fabric(768,(g,n)=>{
  g.fillStyle='#aa907e';g.fillRect(0,0,n,n)
  const h=n/24,w=n/12
  for(let j=0;j<24;j++)for(let i=-1;i<12;i++){
   const x=i*w+j%2*w/2,y=j*h
   g.fillStyle=['#bf7862','#bb715c','#c2816e','#b26957','#bf7f69','#ac6352','#ab6250','#cd8a73'][floor(8*r())]
   g.fillRect(x+1.8,y+1.7,w-1.9,h-1.9)
   g.fillStyle='rgba(255,227,203,.31)';g.fillRect(x+1.8,y+1.8,w-2.8,1.45)
   g.fillStyle='rgba(61,39,31,.25)';g.fillRect(x+w-1.4,y+1,1.43,h-1);g.fillRect(x+1,y+h-1,w-1,1.13)
  }
  variation(g,n,r,.067);speck(g,n,49000)
 })
 const weave=fabric(768,(g,n)=>{
  g.fillStyle='#937064';g.fillRect(0,0,n,n)
  const d=n/12
  for(let i=0;i<12;i++)for(let j=0;j<12;j++)for(let k=0;k<2;k++){
   const turned=(i+j)%2,w=turned?d:d/2,h=turned?d/2:d
   const x=i*d+(turned?0:k*w),y=j*d+(turned?k*h:0)
   g.fillStyle=['#ac6250','#bc7662','#b9705d','#c07e6b','#a86652','#b46554'][floor(6*r())]
   g.fillRect(x+1,y+1,w-2,h-2)
   g.fillStyle='#edd4b254';g.fillRect(x+1,y+1,w-2,1.3)
   g.fillStyle='#54251754';g.fillRect(x+1,y+h-2,w-2,1.2)
  }
  variation(g,n,r,.086);speck(g,n,55000)
 })
 material('pollockBrick',weave,2.46)
 const cement=fabric(768,(g,n)=>{
  g.fillStyle='#938676';g.fillRect(0,0,n,n)
  for(let j=0;j<3;j++)for(let i=0;i<3;i++){
   let c=205+14*r(),x=i*256,y=j*256
   g.fillStyle='rgb('+c+','+(c-9)+','+(c-23)+')';g.fillRect(x+2,y+2,254,254)
   g.fillStyle='rgba(245,236,215,.35)';g.fillRect(x+2,y+2,253,2);g.fillRect(x+2,y+2,2,253)
   for(let k=0;k<115;k++){
    g.fillStyle=r()>.48?'#4334200f':'#ffffff19'
    g.fillRect(x+6+r()*12,y+r()*256,217+r()*21,.8)
   }
  }
  variation(g,n,r,.069);speck(g,n,74000)
 })
 const mulch=fabric(512,(g,n)=>{
  g.fillStyle='#543d30';g.fillRect(0,0,n,n)
  for(let k=0;k<12440;k++){
   g.save();g.translate(n*r(),n*r());g.rotate(r()*pi)
   g.fillStyle=['#704f3c','#493a2e','#806142','#654735','#44312a','#65442d','#3d3027'][floor(7*r())]
   g.fillRect(-7,-1,4+12*r(),1+2.9*r());g.restore()
  }
  variation(g,n,r,.075)
 })
 const grit=fabric(512,(g,n)=>{
  g.fillStyle='#edeae4';g.fillRect(0,0,n,n)
  variation(g,n,r,.064);speck(g,n,50520)
 })
 const stone=fabric(512,(g,n)=>{
  g.fillStyle='#eee9dd';g.fillRect(0,0,n,n)
  variation(g,n,r,.052);speck(g,n,41000)
 })
 material('mallBrick',brick,2.46);material('mallPaver',cement,4.41);material('mulchBed',mulch,2.4)
 material('siteGrit',stone,2.3);mat.asphalt.map=grit
}
function updatePaving(){
 const snow=weather>=4||cover===2
 for(const k of ['pollockBrick','mallBrick','mallPaver','mulchBed']){
  const m=mat[k]
  m.color.setHex(weather===2||weather===3?0xbac5d3:0xffffff)
  m.emissive.setHex(snow?0xa2aac0:0);m.emissiveIntensity=time>=3?.12:.69
 }
}
