// Stadium and arena in local metres, based on University Park OPP footprints
// 1012 and 283 and recreation polygon 173. Generic scoreboard graphics,
// modelled heights and seating sections. No external assets or team artwork.
// Stadium origin (748.10938, -1579.51948), heading -0.784899405.
// +X points northeast, +Z southeast. Open the ends for pedestrian access.
function stadium(){
 const navy='1a304b',silver='c1c8cb',chalk='eeeede',ash='80878b',iron='58646d',blue='314a6b',black='172730'
 const {cos,sin,PI}=Math
 const post=(a,b,r=.27,c=silver)=>rod(a,b,r,c,5)
 const panel=(x1,x2,z1,z2,y,c)=>quad([x1,y,z1],[x1,y,z2],[x2,y,z2],[x2,y,z1],c)
 // Paint into a single tile surface. Overlapping green, chalk and navy
 // quads only centimetres apart used to lose most lines at aerial range.
 const marks=[]
 const rect=(x,z,w,d,c)=>marks.push([x-w*.5,x+w*.5,z-d*.5,z+d*.5,c])
 function fieldSurface(){
  const edges=[...new Set(marks.flatMap(a=>a.slice(2,4)).map(q=>+q.toFixed(5)))].sort((a,b)=>a-b)
  const tiles=[],last=new Map()
  for(let i=1;i<edges.length;i++){
   const a=edges[i-1],b=edges[i],z=(a+b)*.5
   let strips=[]
   for(let [l,r,lo,hi,color] of marks){
    if(z<lo||z>hi)continue
    let cut=[]
    for(let [u,v,c] of strips){
     if(v<=l||u>=r){cut.push([u,v,c]);continue}
     if(u<l)cut.push([u,l,c])
     if(v>r)cut.push([r,v,c])
    }
    cut.push([l,r,color]);strips=cut
   }
   for(const [l,r,c] of strips){
    const key=l+','+r+','+c,t=last.get(key)
    if(t&&t[3]===a)t[3]=b
    else{const segment=[l,r,a,b,c];last.set(key,segment);tiles.push(segment)}
   }
  }
  for(const [l,r,a,b,c] of tiles)panel(l,r,a,b,.18,c)
 }
 // One low-resolution alphabet, built from planar strips in the scene.
 const glyph={
  '0':'7555557','1':'2622227','2':'7117447','3':'7117117','4':'5557111','5':'7447117',
  '6':'7447557','7':'7112222','8':'7557557','9':'7557117',':':'0200020',
  A:'2557555',B:'6556556',C:'3444443',D:'6555556',E:'7446447',F:'7446444',G:'3445553',
  H:'5557555',I:'7222227',K:'5556555',L:'4444447',M:'5777555',N:'6577555',O:'2555552',
  P:'6556444',R:'6556655',S:'3442116',T:'7222222',U:'5555557',V:'5555552',W:'5557775',Y:'5552222'
 }
 function lettering(msg,scale,plane,c=chalk,turf=false){
  const cell=(x,y)=>plane(scale*(x-(msg.length*4-1)/2),scale*(y-3.5))
  for(let n=0;n<msg.length;n++){
   const bitmap=glyph[msg[n]]
   if(!bitmap)continue
   for(let i=0;i<7;i++)for(let j=0;j<3;){
    if(!(Number(bitmap[i])&(4>>j))){j++;continue}
    const a=n*4+j
    while(j<3&&(Number(bitmap[i])&(4>>j)))j++
    const b=n*4+j
    if(!turf)quad(cell(a,i),cell(b,i),cell(b,i+1),cell(a,i+1),c)
    else{
     const [l,u]=cell(a,i),[r,v]=cell(b,i+1)
     marks.push([Math.min(l,r),Math.max(l,r),Math.min(u,v),Math.max(u,v),c])
    }
   }
  }
 }
 // A 120 yd by 53 1/3 yd pitch, with room beyond the boundary ropes.
 const yd=.9144
 rect(0,0,67.8,124.8,'447046')
 rect(0,0,57.4,117,'457448')
 for(let i=-12;i<12;i++)rect(0,(i+.5)*5*yd,48.768,5*yd,i%2?'457b4e':'4e8454')
 for(let s of [-1,1]){
  rect(24.55*s,0,.38,110.27,chalk)
  rect(0,54.98*s,49.45,.36,chalk)
  rect(0,50.3*s,48.62,8.79,navy)
  lettering('PENN STATE',.76,(a,b)=>[a*s,50.28*s+b*s],chalk,true)
  for(let y=-40;y<=40;y+=10){
   const n=50-Math.abs(y)
   lettering(String(n),.27,(a,b)=>[s*(17.8+b),y*yd-a*s],chalk,true)
  }
  for(let z=-50;z<=50;z++)if(z%5){
   // hash marks along the two inbounds lines and the sidelines
   rect(6.096*s,z*yd,.61,.109,chalk)
   rect(23.79*s,z*yd,.65,.125,chalk)
  }
  for(let x of [-24.36,24.36])for(let z of [45.72,54.86])box(x,.45,s*z,.16,.56,.16,'e1763d')
  const z=s*54.86,gold='f1c94d'
  cyl(0,1.36,z+2.3*s,.26,2.5,navy,7)
  post([0,2.56,z+2.3*s],[0,3.22,z],.093,gold)
  post([-2.82,3.22,z],[2.82,3.22,z],.084,gold)
  for(let x of [-2.82,2.82]){
   post([x,3.22,z],[x,12.35,z],.069,gold)
   box(x+.18,12.3,z,.42,.13,.055,'f3a244')
  }
  // Open gates face the sidewalks beyond the two end zones.
  box(0,-.15,99*s,14,.6,74,'b5aea1','concrete')
  for(let t of [-1,1]){
   box(s*29.8,.48,t*13,1.3,.63,18,navy)
   box(s*29.8,.865,t*13,1.52,.16,18,silver)
   box(s*30.4,1.03,t*13,.14,.83,18,ash)
  }
 }
 for(let z=-50;z<=50;z+=5)rect(0,z*yd,48.77,Math.abs(z)===50?.32:.175,chalk)
 fieldSurface()

 // Match OPP's rounded opening within the seating bowl. Each radial
 // sector has its own aisles, access portals and exposed steel rakers.
 // x extent, z extent, corner radius and elevation at each tier.
 const edge=[34.5,62.6,11.3,1.52],lower=[66,93,41,15.7]
 const upperStart=[64,89.5,39,18.1],upperEnd=[101,127,76.5,38.3]
 const mix=(A,B,f)=>A.map((n,i)=>n+(B[i]-n)*f)
 const up=(p,y)=>[p[0],p[1]+y,p[2]]
 const atY=(p,y)=>[p[0],y,p[2]]
 const mid=(a,b,t=.5)=>mix(a,b,t)
 const band=(a,b,lo,hi,c,m='plain')=>quad(up(a,lo),up(b,lo),up(b,hi),up(a,hi),c,m)
 let sectors=[]
 function line(kind,s,n,make){
  for(let j=0;j<n;j++)sectors.push({kind,s,j,n,get:(v,t)=>make(v,(j+t)/n)})
 }
 for(const s of [-1,1]){
  line('sideline',s,10,([x,z,r,h],t)=>[s*x,h,(z-r)*(2*t-1)])
  line('end',s,6,([x,z,r,h],t)=>[(x-r)*(2*t-1),h,s*z])
  for(let sx of [-1,1])line('corner',s,6,([x,z,r,h],t)=>[sx*(x-r+cos(t*PI/2)*r),h,s*(z-r+sin(t*PI/2)*r)])
 }
 for(const {kind,s,j,n,get} of sectors){
  const south=kind==='end'&&s>0||kind==='corner'&&s>0&&j>=2
  const gate=kind==='end'&&(j===2||j===3)
  const aisle=(a,b,t0,t1,y,color)=>{
   const l=get(a,t0),r=get(a,t1),L=get(b,t0),R=get(b,t1)
   quad(up(l,y),up(r,y),up(R,y),up(L,y),color)
  }
  function seating(a,b,rows,tier,hi,lo){
   // End entry cuts start at ground level and pass beneath the first
   // rows. The remainder forms the roof over the two short tunnels.
   const first=gate&&!tier?5:0
   const start=mix(a,b,first/rows)
   const l=get(start,0),r=get(start,1),L=get(b,0),R=get(b,1)
   const step=(b[3]-a[3])/rows
   band(l,r,tier?-1.8:gate?-.97:-2.9,0,tier?navy:'8b887f',tier?'plain':'concrete')
   quad(up(l,-1.18),up(r,-1.18),up(R,-1.18),up(L,-1.18),'727b82','concrete')
   band(L,R,-1.2,.33,hi)
   aisle(start,b,0,1,0,'93999c')
   for(let row=first;row<rows;row++){
    const V=mix(a,b,row/rows),W=mix(a,b,(row+1)/rows)
    const P=get(V,.064),Q=get(V,.936),U=get(W,.064),T=get(W,.936)
    const y=U[1]+.032
    quad(P,Q,atY(Q,y),atY(P,y),lo)
    quad(atY(P,y),atY(Q,y),up(T,.032),up(U,.032),row%6===1&&!south?'d0d5d5':hi)
   }
   if((j%3===1||gate)&&kind!=='corner'){
    // Dark recess on a stair aisle, framed in silver.
    const p=mix(a,b,.57),q=mix(a,b,.69)
    aisle(p,q,.366,.634,.95,black)
    band(get(p,.366),get(p,.634),-.7,.97,black)
    band(get(q,.33),get(q,.67),.77,1.34,chalk)
   }
   if(tier){
    band(l,r,-.22,.78,navy)
    band(l,r,.78,1.01,chalk)
   }
   if(j===n-1||j===0){
    const base=j?R:L,front=j?r:l
    quad(front,base,up(base,-1.2),up(front,-1.2),ash)
   }
   return [l,r,L,R]
  }
  seating(edge,lower,17,false,'c7c6bd','807e79')
  const [a,b,A,B]=seating(upperStart,upperEnd,20,true,south?'284576':'c0c8ce',south?'192e4e':'869096')
  const n1=get(upperEnd,0),n2=get(upperEnd,1)
  const floor=mix(upperStart,upperEnd,.8)
  const p=get(floor,0),q=get(floor,1)
  const f=atY(p,-4.5)
  // Under-stand edge, concourse belt and cross-braced outer wall.
  const steel=j%2?'a5adb3':'bcc6c9'
  const back=get(lower,0),back2=get(lower,1)
  if(kind!=='end'||j!==3){
   post(atY(back,-4.4),up(back,-1),.56,'8d9394')
   post(f,up(p,-.68),.57,steel)
  }
  post(up(a,-1),up(A,-.81),.57,'8f999e')
  post(atY(p,12),up(B,-1.06),.31,silver)
  post(atY(q,12),up(A,-1.06),.31,'adb8bf')
  if(!gate){
   post(atY(q,12),atY(p,-.3),.21,ash)
   band(atY(p,11.3),atY(q,11.3),-.76,.5,navy)
   quad(atY(back,11.39),atY(back2,11.39),atY(q,11.39),atY(p,11.39),ash,'concrete')
   band(atY(back,4.2),atY(back2,4.2),-8,4.2,'a69d8e','concrete')
  }
  // Thin perimeter guardrails catch the evening light.
  post(up(A,.5),up(B,.5),.105,silver)
  if(gate){
   const side=j===2?-8.1:8.1
   box(side,1.1,79*s,1.1,8.2,33,'aba79d','concrete')
  }
 }
 // Three dark glazed levels above the eastern seats with pale parapets.
 function suite(s,x,y,d,h,length){
  box(s*x,y+h*.5,0,d,h,length,'c8c9c3','concrete')
  for(const face of [-1,1]){
   const a=s*x+face*(d*.5+.08)
   for(let j=0;j<3;j++){
    box(a,y+2.05+j*h/3,0,.18,h*.216,length-.8,'243d53','glass')
    box(a+face*.18,y+3.74+j*h/3,0,.58,.27,length,'d9ddda')
   }
   for(let i=-7;i<=7;i++)box(a+face*.09,y+h*.5,i*length/15,.36,h-.15,.28,'87939a')
  }
  box(s*x,y+h+.23,0,d+1.8,.64,length+1.5,chalk,'roof')
  for(let i=-3;i<=3;i++)box(s*x,y+h+1.25,i*13,3.8,1.8,6.2,'8d979c')
  for(let sign of [-1,1])for(let i=-4;i<=4;i++)post([s*x+sign*d*.38,-5,12*i],[s*x+sign*d*.38,y,12*i],.79,silver)
 }
 suite(1,107,38,14,13.3,108)
 // West rim and its covered concourse (the 2026 works are simplified).
 box(-103,19.5,0,11,1,109,'b5b9b5','concrete')
 box(-107,14.7,0,1.08,8.6,102,'9b9f9e','concrete')
 box(-107.7,16,0,.63,3.9,101,navy,'glass')
 for(let j=-5;j<=5;j++){
  box(-106.2,8,j*10.2,1.05,22,1.14,silver)
  post([-102,19,j*10.2],[-100.5,37.1,j*10.2],.5,silver)
 }
 for(const s of [-1,1]){
  for(let j of [-1,1]){
   const x=s*(s>0?112:107),z=j*54
   // Exit towers at the four corners of the sideline stands.
   box(x,12.25,z,10.4,32.4,13,'aaa99e','concrete')
   for(let i=0;i<5;i++){
    box(x+s*5.28,3.5+i*5.12,z,.36,2.37,10.8,'465c6b','glass')
    box(x+s*5.51,5+i*5.12,z,1.22,.39,13.7,chalk)
   }
   box(x,28.74,z,11.6,.9,14,'d8dbd5','roof')
   const shade=s>0?navy:'546679'
   box(x+s*5.46,1.6,z,.51,3.4,5.3,black,'glass')
   box(x+s*5.67,4,z,1.53,.51,6.8,shade)
   // Light racks use a silver frame with repeated lamp apertures.
   const high=s>0?55.4:45.3
   for(let u of [-1,1])post([s*99.6,37,z+u*7.5],[s*99.6,high+1,z+u*7.5],.24,silver)
   box(s*99.6,high,z,.8,2.72,16.1,iron)
   for(let k=-4;k<=4;k++){
    box(s*99.1,high,z+k*1.7,.34,2.04,1.47,'fff7cd')
   }
  }
  // Two freestanding boards with original, simplified graphics.
  const z=s*126.4
  for(let i of [-1,1]){
   post([i*16,-3,z+s*4],[i*16,54,z],.91,silver)
   post([i*23,0,z+s*1.4],[i*16,41,z],.57,ash)
   post([i*16,22,z+s*3],[i*23,0,z+s*1.4],.32,silver)
  }
  box(0,47.5,z,44.4,16.6,3.6,iron)
  box(0,47.35,z-s*1.85,42.3,14.6,.22,black)
  box(0,47.35,z+s*1.85,42.3,14.6,.22,navy)
  const text=(msg,y,size,color=chalk)=>lettering(msg,size,(a,b)=>[-s*a,y-b,z-s*2.22],color)
  text('HOME    VISITOR',51.05,.57)
  text('00  15:00  00',44.75,.65,'ffdf8a')
  lettering('BEAVER STADIUM',.66,(a,b)=>[s*a,47.55-b,z+s*2.22])
  box(0,8.13,s*125.2,26,1.24,8.7,navy)
  for(let k of [-1,1])box(k*10.7,2.34,s*126,1.12,10.5,1.1,silver)
  lettering(s>0?'SOUTH GATE':'NORTH GATE',.27,(a,b)=>[s*a,8.1-b,s*129.76])
 }
}

// Jordan Center origin (800.05293, -1175.80287), heading +0.629547684.
// The brick apron and adjoining wing follow the published OPP wall
// offsets. The faceted silver upper ring and heights are interpretations.
function jordanCenter(){
 const {sin,cos,PI}=Math
 const cx=-15,brick='a56754',red='985d4c',limestone='d8cfb5',tin='ccd0cd',glass='395563',steel='829197'
 const n=28
 const P=(k,h,x,z)=>[cx+x*cos((k+.5)*PI*2/n),h,z*sin((k+.5)*PI*2/n)]
 function skin(k,a,b,c,m='plain'){
  quad(P(k,...a),P(k+1,...a),P(k+1,...b),P(k,...b),c,m)
 }
 // Shallow standing-seam roof and flared aluminium fascia. The gaps
 // beneath the eaves are filled with recessed vertical louvres.
 for(let i=0;i<n;i++){
  skin(i,[-5,52,63],[13,52,63],i%2?brick:red,'brick')
  skin(i,[12.5,52,63],[13.2,52.5,63.5],limestone)
  skin(i,[13.2,50.7,61.6],[18.8,50.7,61.6],'63757c')
  skin(i,[13.2,52.5,63.5],[13.2,50.7,61.6],steel)
  for(let j=0;j<10;j++){
   const at=i+j/10
   quad(P(at,13.2,50.85,61.75),P(at+.036,13.2,50.85,61.75),P(at+.036,18.7,50.85,61.75),P(at,18.7,50.85,61.75),'9faaaa')
  }
  rod(P(i,12.85,51.5,62.5),P(i,19.1,51.5,62.5),.49,limestone,6)
  skin(i,[18.7,50.7,61.6],[19.2,53.3,64.3],steel)
  skin(i,[19.2,53.3,64.3],[20.2,53.3,64.3],'e0ded3')
  skin(i,[20.2,53.3,64.3],[26.5,55.2,66.2],i%2?'cdd3d1':'c2cbc9')
  for(let k=1;k<=3;k++){
   const h=20.2+1.575*k,d=53.33+.475*k
   skin(i,[h,d,d+11],[h+.09,d+.04,d+11.04],'98a5a6')
  }
  rod(P(i,20.2,53.3,64.3),P(i,26.63,55.2,66.2),.127,'e4e5dc',4)
  skin(i,[26.5,55.2,66.2],[27,55.2,66.2],tin)
  skin(i,[27,55.2,66.2],[28.64,41,49],'d9dbd8','roof')
  skin(i,[28.64,41,49],[30.27,22,27],'dedfd9','roof')
  tri(P(i,30.27,22,27),P(i+1,30.27,22,27),[cx,30.96,0],'dedfd9','roof')
 }
 // Rotated planes leave the service wing's two chamfered corners.
 const shell=[[32,-38],[78,-53],[76,-24],[73,-23],[73,24],[76,24],[78,53],[32,38]]
 for(let i=0;i<shell.length;i++){
  const [a,b]=shell[i],[u,v]=shell[(i+1)%shell.length]
  quad([a,-10,b],[u,-10,v],[u,9.4,v],[a,9.4,b],i%2?red:brick,'brick')
  quad([a,9.4,b],[u,9.4,v],[u,9.83,v],[a,9.83,b],limestone)
  tri([a,9.83,b],[u,9.83,v],[50,9.83,0],'909b99','roof')
 }
 // The service court is 7.3 m below the arena origin on the 9 m DEM.
 // Carry the concrete retaining wall beneath the lowest driveway.
 box(69,1.625,0,8.3,23.25,47,red,'brick')
 const service=-7.11
 box(73.19,-7.35,0,.08,5.3,47,'959593','concrete')
 box(69,13.46,0,8.85,.52,47.58,tin,'roof')
 for(let j=-2;j<=2;j++){
  box(73.24,service+2.23,j*8,.22,5.2,5.39,'6d7a80')
  for(let r=1;r<5;r++)box(73.38,service+r*.87,j*8,.17,.081,5.39,tin)
  box(73.62,service+5.3,j*8,1.6,.4,6.31,limestone)
  box(73.23,9.6,j*8,.27,2.9,6.1,glass,'glass')
 }
 for(let k=-2;k<=2;k++)box(55,10.89,k*10,7.1,2.05,4.1,tin)
 // Main entrance pavilions. The two opposed end elevations have wide
 // banks of glazing above a row of glass doors, offset between brick piers.
 function entrance(x,z,angle,w,reach,datum){
  // Match thresholds to their own forecourts. They differ by over 4 m.
  const ceiling=datum+5.3
  const put=(u,h,v,a,b,d,color,m='plain')=>box(x+u*cos(angle)-v*sin(angle),h,z+u*sin(angle)+v*cos(angle),a,b,d,color,m,angle)
  put(0,4,-reach/2,w,17.5,reach,brick,'brick')
  put(0,12.88,-reach/2,w+.34,.33,reach+.3,limestone,'roof')
  put(0,datum+1.98,.072,w-4,4.98,.24,glass,'glass')
  put(0,datum+4.84,.48,w-2,.88,2.3,limestone,'concrete')
  put(0,(ceiling+12.07)*.5,.08,w-7,12.07-ceiling,.32,'76878d','glass')
  put(0,12.07,.22,w-6.4,.43,.86,tin)
  const count=Math.round((w-7)/3.4)
  for(let i=0;i<=count;i++){
   const dx=(w-7)*(i/count-.5)
   put(dx,(ceiling+12.07)*.5,.34,.19,12.07-ceiling,.28,tin)
   put(dx,datum+1.98,.34,.13,4.98,.22,tin)
   if(i<count)put(dx+1.68,datum+1.345,.34,.08,3.84,.14,tin)
   if(i%4===0)put(dx,datum+1.98,1.05,.64,4.98,.64,limestone)
  }
  put(0,datum+3.19,.37,w-4,.095,.17,tin)
  for(const j of [-1,1]){
   put(j*(w/2-1.2),4.59,0,2.64,18.57,1.02,red,'brick')
   put(j*(w/2-1.2),14.02,0,2.78,.32,1.27,tin)
   put(j*(w/2-1.18),6.37,.75,.77,.35,.5,'efecdd')
  }
 }
 entrance(cx,77.06,0,61.2,22,-1.22)
 entrance(cx,-77.06,PI,61.2,22,-1.22)
 entrance(-78.15,0,PI/2,50,23,2.94)
 for(let s of [-1,1]){
  box(-62,3.4,s*31,23,16.2,14.6,brick,'brick')
  box(-62,11.66,s*31,23.3,.39,14.8,tin,'roof')
  box(cx,6.37,s*59,88.5,15.64,7.7,red,'brick')
  box(cx,14.34,s*59,89,.32,8.01,tin,'roof')
  for(let j of [-1,1]){
   box(cx+j*39,4.45,s*47,12.6,18.4,23,brick,'brick')
   box(cx+j*39,13.81,s*47,13.1,.38,23.5,limestone,'roof')
   box(cx+j*40,5.02,s*41,24.5,14.6,16.1,red,'brick')
   box(cx+j*40,12.49,s*41,24.9,.42,16.58,tin,'roof')
   const sill=s>0?(j<0?2.77:.045):(j<0?.99:1.3)
   box(cx+j*33.1,sill+1.62,s*63.1,4.02,3.9,.25,glass,'glass')
   box(cx+j*33.1,sill+3.82,s*63.55,6.05,.5,2.7,limestone)
  }
 }
}
