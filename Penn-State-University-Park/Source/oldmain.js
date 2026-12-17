// Penn State University Park, Old Main. Local X runs along the portico,
// Z faces the lawn. Metres relative to the bottom of the central stairs.
// OPP plan supplied by campus model. Facade and tower proportions estimated
// from public views in OldMainSources.md. Each function can be moved alone.
function oldMain(){
 const {sin,cos,PI}=Math, tau=2*PI
 const field='ad9f87',end='b5a88e',buff='d9ccaf',edge='efe4cd',slate='525d60',slate2='5e6b72',copper='7c9f91',dark='374652',shadow='716b61',frame='ece8d8',bronze='66543e',honey='ba9d6e',cap='ddd2b6'
 // Planar side in local coordinates. fw is the surface normal (x,z).
 function wall(x,z,nx,nz){
  function pt(u,y,k=0){return [x+u*nz+k*nx,y,z-u*nx+k*nz]}
  function rect(u,y,k,w,h,c,m='plain'){
   quad(pt(u-w/2,y-h/2,k),pt(u+w/2,y-h/2,k),pt(u+w/2,y+h/2,k),pt(u-w/2,y+h/2,k),c,m)
  }
  function lip(u,y,k,w,h,d,c,m='plain'){
   const a=pt(u,y,k);box(a[0],y,a[2],nx?d:w,h,nx?w:d,c,m)
  }
  function fan(u,y,k,rx,ry,c,half=true,n=8){
   for(let j=0;j<n;j++){
    const a=(half?PI:tau)*j/n,b=(half?PI:tau)*(j+1)/n
    tri(pt(u,y,k),pt(u+rx*cos(a),y+ry*sin(a),k),pt(u+rx*cos(b),y+ry*sin(b),k),c)
   }
  }
  function strip(a,b,k,r,c){
   // Square end caps prevent hairline breaks in the letters at lawn scale.
   const dx=b[0]-a[0],dy=b[1]-a[1],l=r*.5/(Math.hypot(dx,dy)||1)
   const v=(p,s,t)=>pt(p[0]+l*(dx*s-dy*t),p[1]+l*(dy*s+dx*t),k)
   quad(v(a,-.8,1),v(a,-.8,-1),v(b,.8,-1),v(b,.8,1),c)
  }
  function glass(u,y,w,h,kind=0){
   let light=kind===2?'58717c':kind===1?'627a86':'455e6a'
   rect(u+.04,y-.059,.039,w+.28,h+.22,shadow)
   rect(u,y,.061,w+.19,h+.16,frame)
   rect(u,y,.082,w,h,light,'glass')
   rect(u,y,.099,.045,h,frame)
   for(let j of [-.25,0,.25])rect(u,y+j*h,.105,w,j?.035:.071,frame)
   if(kind!==3)rect(u,y-h*.5-.105,.125,w+.43,.128,buff)
  }
  function bays(offsets,ornament=true,doors=false,inside=false,details=1){
   for(const [i,u] of offsets.entries()){
    const light=(i*7+Math.round(x)+80)%3
    if(doors&&Math.abs(u)<4.5){
     rect(u,3.91,.06,2.21,3.06,edge)
     rect(u,3.86,.09,1.94,2.91,'8b826c')
     for(const s of [-1,1]){
      let q=u+s*.465
      rect(q,3.86,.115,.9,2.84,'a9a28d')
      rect(q,3.17,.13,.69,1.07,'817761')
      rect(q,3.2,.15,.58,.94,'97907a')
      rect(q,4.53,.145,.7,1.24,'38464d','glass')
      rect(q,4.53,.178,.7,.045,bronze)
      lip(u+s*.107,3.59,.218,.061,.48,.118,'ded3a2')
     }
     fan(u,5.32,.085,1.108,.89,buff)
     fan(u,5.32,.137,1,.78,dark)
     for(let j=1;j<6;j++)strip([u,5.32],[u+cos(PI*j/6),5.32+.79*sin(PI*j/6)],.166,.04,buff)
     lip(u,5.32,.129,2.16,.106,.235,frame)
    }else{
     if(ornament||inside){
      fan(u,5.23,.051,.83,.317,buff)
      fan(u,5.23,.071,.69,.19,dark)
     }
     glass(u,4.13,1.27,2.15,light)
    }
    if(ornament){
     rect(u,8.71,.012,2.25,4.92,'897e6e','stone')
     rect(u,8.6,.021,2.08,4.89,end,'stone')
     fan(u,11.1,.025,1.122,1.04,'897e6e')
     fan(u,11.1,.032,1.024,.923,end)
     lip(u,12.06,.057,.283,.29,.145,buff)
     rect(u,6.99,.065,1.72,.59,buff)
     rect(u,6.99,.079,1.45,.39,shadow)
     for(let j=-3;j<=3;j++)rect(u+j*.185,6.99,.092,.078,.394,edge)
    }
    glass(u,8.99,1.26,2.34,(light+1)%3)
    glass(u,13.36,1.26,1.83,light)
    if(details&&i%2===0)rect(u,14.456,.068,1.64,.143,buff)
   }
  }
  return {pt,rect,lip,fan,strip,bays,glass}
 }
 function masonry(x,z,w,d,c){
  box(x,5.865,z,w,18.55,d,c,'stone')
  for(const [y,h,out,col]of [[1.84,1.03,.07,'978c79'],[2.41,.215,.13,buff],[6.1,.146,.11,buff],[14.91,.22,.136,buff],[15.124,.198,.26,edge],[15.322,.219,.338,shadow]]){
   box(x,y,z,w+2*out,h,d+2*out,col)
  }
 }
 function hip(x,z,w,d,h,rise,ridge,alongZ=false){
  const m=w/2,n=d/2,pt=(u,l,v)=>alongZ?[x+v,h+l,z+u]:[x+u,h+l,z+v]
  for(const s of [-1,1]){
   quad(pt(-m,0,s*n),pt(m,0,s*n),pt(ridge,rise,0),pt(-ridge,rise,0),s>0?slate2:slate,'roof')
   tri(pt(s*m,0,-n),pt(s*m,0,n),pt(s*ridge,rise,0),slate,'roof')
  }
  if(ridge>0)rod(pt(-ridge,rise,0),pt(ridge,rise,0),.103,'51595a',6)
 }
 masonry(0,7.45,48.6,17.1,field)
 masonry(0,-11.35,17.3,20.5,'a59782')
 hip(0,7.45,61.3,17.8,15.43,4.46,22.63)
 hip(0,-8.5,26.9,17.92,15.43,4.46,5.1,true)
 // Rear wing at the top of the T, screened by two chimney stacks.
 wall(0,-21.6,0,-1).bays([-6.3,-3.15,0,3.15,6.3],false,true)
 const port=wall(0,16,0,1)
 port.bays([-9.57,-6.38,-3.19,0,3.19,6.38,9.57],false,true,true)
 for(const s of [-1,1]){
  const x=s*30.15
  masonry(x,5.7,11.7,28.6,end)
  hip(x,5.7,29.3,12.44,15.43,4.42,7.2,true)
  const bays=[-3.02,0,3.02]
  wall(x,20,0,1).bays(bays,true)
  wall(x,-8.6,0,-1).bays(bays,false)
  wall(36*s,5.7,s,0).bays([-11.8,-8.52,-5.27,-1.951,1.357,4.6,7.96,11.1],false,false,false,0)
  wall(8.65*s,-11.35,s,0).bays([-8.13,-4.89,-1.61,1.61,4.89,8.13],false,false,false,0)
  wall(s*16.475,-1.1,0,-1).bays([-5.44,-1.84,1.84,5.44],false)
  wall(s*24.3,-4.85,-s,0).bays([-1.69,1.69],false)
  port.bays([12.6,15.93,19.21,22.45].map(y=>s*y))
  // Tall brick chimney, vents on the roof and copper downspouts.
  box(23.84*s,18.37,9.25,1.19,7.46,1.69,'815846','brick')
  box(23.84*s,22.13,9.25,1.31,.24,1.81,'624339')
  box(23.84*s,22.26,9.25,1.08,.052,1.51,dark)
  box(6.37*s,18.565,-14.25,1.38,4.84,1.21,'8c6756','brick')
  box(6.37*s,20.98,-14.25,1.52,.22,1.34,'756050')
  for(const [u,z]of [[14.23,16.22],[20.91,16.22],[35.47,20.22],[35.47,-8.82],[8.12,-21.83],[10.8,-1.32]]){
   cyl(s*u,8.79,z,.073,12.8,'574f44',7)
   for(let i=0;i<4;i++)cyl(s*u,3.2+i*3.65,z,.102,.097,bronze,6)
  }
  for(const z of [-7.98,19.39]){
   cyl(36.26*s,8.77,z,.076,12.81,bronze,7)
  }
 }
 function dormer(x,z,nx,nz){
  const {pt,rect,lip,glass}=wall(x,z,nx,nz)
  lip(0,16.78,-.94,1.645,1.84,1.91,'dfd8c4')
  glass(0,16.82,.977,1.41,3)
  tri(pt(-.994,17.62,.035),pt(.994,17.62,.035),pt(0,18.47,.035),edge)
  tri(pt(-.712,17.72,.064),pt(.712,17.72,.064),pt(0,18.31,.064),'cdc6af')
  for(const s of [-1,1]){
   quad(pt(0,18.47,.113),pt(s*1.04,17.62,.113),pt(s*1.04,17.62,-3.39),pt(0,18.47,-3.39),slate,'roof')
   quad(pt(0,18.53,.114),pt(s*1.04,17.68,.114),pt(s*1.04,17.54,.114),pt(0,18.39,.114),buff)
  }
 }
 for(const s of [-1,1]){
  for(const x of [13.76,17.26,20.76])dormer(x*s,15,0,1)
  for(const x of [13.64,19.46])dormer(x*s,-.18,0,-1)
  dormer(30.15*s,19.25,0,1)
  dormer(30.15*s,-7.9,0,-1)
  for(const z of [-.83,4.04,8.95,13.84])dormer(35.58*s,z,s,0)
  for(const z of [-16.59,-12.1,-7.62])dormer(7.72*s,z,s,0)
 }
 dormer(0,-20.29,0,-1)
 // Limestone terrace with a 16-tread flight rising from the plaza.
 box(0,-.44,18.8,72,5.52,5.6,'988970','stone')
 box(0,2.35,18.76,72.18,.1,5.68,'bd846b','brick')
 box(0,-.47,23.3,28.8,5.612,3.4,'a2927c','stone')
 box(0,2.366,23.3,28.96,.068,3.4,'c98e72','brick')
 for(const s of [-1,1]){
  const x=-.3+s*(9.07+s*.15)
  box(x,2.91,24.63,10.06+s*.3,1.02,.79,'ada28c','stone')
  box(x,3.455,24.63,10.18+s*.3,.12,.93,buff)
  box(14.055*s,2.95,23.2,.74,1.1,3.01,'988f7f','stone')
  box(14.055*s,3.485,23.2,.81,.134,3.16,buff)
  box(25.1*s,2.87,21.3,21.42,.975,.64,'a59986','stone')
  box(25.1*s,3.418,21.3,21.54,.121,.728,buff)
  for(let i=0;i<6;i++){
   const u=s*(16.2+i*3.48)
   box(u,1.97,21.633,.68,.46,.045,'4b5250')
   for(let k=0;k<4;k++)wall(0,21.667,0,1).rect(u-.225+k*.15,1.97,0,.033,.49,bronze)
  }
  // End posts flanking the opening
  const f=-.3+s*4.35
  box(f,2.85,24.67,.866,1.31,.913,field,'stone')
  box(f,3.55,24.67,.94,.16,1.041,edge)
 }
 for(let i=0;i<16;i++){
  const y=(i+1)*.15,z=30-(i+.5)*.3125
  box(-.3,y/2-1.021,z,8.08,y+1.958,.3125,'998e7e','concrete')
  box(-.3,y-.026,z+.0115,8.1,.052,.3355,'e5d9be','concrete')
 }
 // Solid limestone stringers connect the stair flight to the terrace.
 for(const sign of [-1,1]){
  const x=-.3+sign*4.179
  for(const side of [-1,1]){
   const u=x+.155*side
   quad([u,-1,24.95],[u,-1,30.108],[u,.225,30.108],[u,2.697,24.95],'baac95','stone')
  }
  quad([x-.155,.225,30.108],[x+.155,.225,30.108],[x+.155,2.697,24.95],[x-.155,2.697,24.95],buff)
  quad([x-.155,-1,30.108],[x+.155,-1,30.108],[x+.155,.225,30.108],[x-.155,.225,30.108],'baac95')
 }
 for(const x of [-4.19,-1.62,1.02,3.58]){
  const rail=z=>1.05+(30-z)*.48
  for(let j=0;j<=4;j++){
   const z=29.921-1.224*j,y=rail(z)
   rod([x,y-1.196,z],[x,y+.009,z],.033,bronze,6)
  }
  rod([x,rail(30.041),30.041],[x,rail(24.94),24.94],.044,'8f815f',7)
 }
 // Eight gently tapering limestone columns with layered capitals.
 for(let i=0;i<8;i++){
  const x=(i-3.5)*2.98,z=21.03
  if(typeof localSolid==='function')localSolid(x,z,1.27,1.27,oy+2.23,oy+14.32,'Old Main column')
  box(x,2.571,z,1.59,.342,1.59,buff)
  for(const [y,r,hh,t,c]of [[2.79,.814,.145,.749,edge],[2.942,.726,.201,.647,buff],[8.042,.68,10.12,.572,'e1d7bf'],[13.11,.636,.143,.606,edge],[13.3,.614,.302,.615,buff],[13.526,.636,.171,.659,edge],[13.776,.666,.344,.78,buff],[14.053,.791,.201,.846,edge]]){
   cyl(x,y,z,r,hh,c,12,t)
  }
  for(let j=0;j<12;j++){
   const p=tau*j/12
   tri([x+.676*cos(p-.155),13.51,z+.676*sin(p-.155)],[x+.75*cos(p),13.94,z+.75*sin(p)],[x+.676*cos(p+.155),13.51,z+.676*sin(p+.155)],'bdb095')
  }
  box(x,14.205,z,1.71,.163,1.71,buff)
  if(i===0||i===7){
   box(x,8.412,16.229,1.32,11.902,.442,'c8baa3')
   box(x,14.115,16.283,1.65,.376,.587,buff)
  }
 }
 // Deep cornice and inscription, drawn with strokes so it remains
 // legible after export without any system fonts or separate text assets.
 for(const [w,y,h,d,c]of [[23.54,14.395,.28,6.12,edge],[23.35,14.924,.79,6.03,buff],[23.644,15.414,.205,6.23,edge],[24.112,15.682,.337,6.56,shadow],[24.446,15.952,.258,6.74,buff],[23.72,16.23,.293,6.35,slate],[23.111,17.319,1.923,5.96,'ccbea3'],[23.37,18.368,.199,6.195,buff],[23.391,18.521,.119,6.251,slate]]){
  box(0,y,19.005,w,h,d,c)
 }
 box(0,17.999,16.31,22.68,.681,11.114,'6c857b','roof')
 const textFace=wall(0,22.027,0,1)
 const capitals=[
  [[-.35,-.5],[-.5,-.32],[-.5,.32],[-.35,.5],[.35,.5],[.5,.32],[.5,-.32],[.35,-.5],[-.35,-.5]],
  [[-.5,.5],[-.5,-.5],[.5,-.5]],
  [[-.5,-.5],[-.5,.5],[.11,.5],[.5,.2],[.5,-.2],[.11,-.5],[-.5,-.5]],
  [[-.5,-.5],[-.5,.5],[0,-.15],[.5,.5],[.5,-.5]],
  [[-.5,-.5],[0,.5],[.5,-.5]],
  [[0,-.5],[0,.5]],
  [[-.5,-.5],[-.5,.5],[.5,-.5],[.5,.5]]
 ]
 // Keep strokes over one pixel at the 1072 x 650 lawn viewpoint.
 // The light stone panel is set proud of the shadow line under the cap.
 textFace.lip(0,14.911,.018,6.94,.737,.047,'e5d7b9')
 for(let i=0;i<7;i++){
  const u=(i-3)*.807+(i<3?-.235:.235),ink='493724'
  const pts=capitals[i].map(([x,y])=>[u+.474*x,14.918+.547*y])
  for(let j=1;j<pts.length;j++)textFace.strip(pts[j-1],pts[j],.084,.102,ink)
  if(i===4)textFace.strip([u-.137,14.8],[u+.137,14.8],.084,.08,ink)
  if(i===5)for(const y of [14.646,15.19])textFace.rect(u,y,.084,.269,.081,ink)
 }
 for(const s of [-1,1]){
  for(let i=0;i<3;i++){
   textFace.fan((i+1.5)*s*2.98,14.946,.015,.266,.266,'a1947f',false)
   textFace.fan((i+1.5)*s*2.98,14.946,.04,.171,.171,'f0e7d6',false)
  }
  textFace.fan(9.29*s,17.35,-.009,.553,.542,'a09682',false)
  textFace.fan(9.29*s,17.35,.02,.435,.451,buff,false)
 }
 for(let j=0;j<69;j++)textFace.rect((j-34)*.34,15.471,.24,.16,.223,'c9b793')
 // Open octagonal cupola. The four clocks sit below the arched openings.
 const z=7.46
 function oct(y,r,h,col,top=r,n=8){cyl(0,y,z,r,h,col,n,top)}
 function side(a,r){return wall(sin(a)*r,z+cos(a)*r,sin(a),cos(a))}
 for(const [y,r,h,c]of [[19.15,5.18,4.82,'b1a58f'],[21.61,5.36,.216,slate],[22.115,5.14,.885,'d8caab'],[22.58,5.19,.173,edge],[24.94,3.56,4.712,buff],[27.321,3.769,.245,shadow],[27.532,3.88,.21,buff],[27.91,3.459,.57,'cec1a8'],[28.254,3.53,.16,edge]]){
  oct(y,r,h,c,r,r>4?12:8)
 }
 for(let i=0;i<4;i++){
  const q=side(i*PI/2,3.306)
  q.rect(0,24.649,.155,2.62,4.08,'c6bba2')
  q.rect(0,24.55,.221,1.496,2.303,'534f48')
  for(let j=0;j<9;j++)q.rect(0,23.55+.209*j,.244,1.444,.075,'807566')
  for(const s of [-1,1]){
   q.rect(s*1.24,25.11,.36,.16,4.666,edge)
   q.strip([0,28.57],[s*1.66,27.384],.42,.199,edge)
   tri(q.pt(0,28.56,.411),q.pt(s*1.65,27.27,.41),q.pt(0,27.23,.415),'aa9e85')
  }
  const y=26.397
  q.fan(0,y,.491,1.247,1.247,'827c70',false,24)
  q.fan(0,y,.519,1.17,1.17,frame,false,24)
  q.fan(0,y,.54,1.065,1.065,'243135',false,24)
  for(let j=0;j<12;j++){
   const a=tau*j/12
   q.strip([.73*sin(a),y+.73*cos(a)],[.99*sin(a),y+.99*cos(a)],.585,.078,edge)
  }
  q.strip([-.52,y+.292],[.107,y-.077],.607,.092,edge)
  q.strip([-.15,y-.101],[.765,y+.403],.625,.059,edge)
  q.fan(0,y,.64,.103,.103,honey,false)
 }
 for(let i=0;i<8;i++){
  const a=(i+.5)*PI/4,u=2.91*sin(a),v=z+2.91*cos(a)
  cyl(u,32.108,v,.725,7.653,'cfbfa4',7,.649)
  const s=side(a,3.33)
  for(const sign of [-1,1]){
   const [x,,z]=s.pt(.238*sign,0)
   cyl(x,32.031,z,.281,7.542,'e6dbc4',8,.251)
   cyl(x,35.58,z,.276,.487,buff,8,.369)
   cyl(x,28.516,z,.348,.349,buff,8,.334)
  }
  const q=side(i*PI/4,3.127)
  // Edge of each arched opening and its stone soffit.
  for(let j=0;j<8;j++){
   const seg=(k,o)=>q.pt(.806*cos(k*PI/8),34.556+.856*sin(k*PI/8),o)
   quad(seg(j,0),seg(j+1,0),q.pt(.806*cos((j+1)*PI/8),35.89,0),q.pt(.806*cos(j*PI/8),35.89,0),buff)
   quad(seg(j,0),seg(j+1,0),seg(j+1,-.543),seg(j,-.543),'9b8d78')
  }
  for(let j=-2;j<=2;j++){
   q.rect(j*.301,28.636,0,.117,.658,edge)
  }
  rod(q.pt(-.88,28.976),q.pt(.88,28.976),.088,buff,5)
 }
 oct(35.937,3.718,.443,buff)
 oct(36.269,3.94,.269,edge)
 oct(36.432,3.884,.136,slate)
 for(let i=0;i<7;i++){
  const a=i*PI/16,b=(i+1)*PI/16,r=t=>3.41*cos(t),h=t=>36.457+3.571*sin(t)
  oct((h(a)+h(b))*.5,r(a),h(b)-h(a),['b2a898','bfb5a2','c8bda4','ccc4ae','cfc8b3','d0c8ae','ded4bd'][i],r(b),16)
 }
 oct(39.968,1.01,.227,shadow)
 oct(40.186,1.02,.204,buff)
 oct(41.118,.78,1.822,'645d54')
 for(let i=0;i<8;i++){
  const a=tau*i/8
  cyl(.771*cos(a),41.1,z+.771*sin(a),.124,1.82,edge,5)
 }
 oct(42.06,1,.252,buff);oct(42.248,1.083,.188,slate)
 oct(42.653,1.021,.676,'cfc9b9',.439)
 oct(43.43,.43,.951,'d2c8b4',.14)
 oct(44.017,.147,.319,bronze,.07)
}

// The two 90-foot poles fly 12 by 18 foot flags. Either draw the pair
// together or call separately with -1 (US) and 1 (Pennsylvania).
function oldMainFlags(side=0){
 for(const sign of side?[side]:[-1,1]){
  const x=side?0:sign*15.47,brass='ae9051'
  if(typeof localSolid==='function'){
   localSolid(x,0,2.09,2.09,oy-.5,oy+.645,'Flagpole plinth')
   localSolid(x,0,1.18,1.18,oy+.5,oy+1.94,'Flagpole pedestal')
   localSolid(x,0,.222,.222,oy+1.9,oy+27.66,'Flagpole')
  }
  cyl(x,-.095,0,1.31,1.18,'827862',8,1.31,'stone')
  cyl(x,.54,0,1.36,.161,'d0c3a6',8)
  cyl(x,1.215,0,.764,1.26,'9c907b',8,.51,'stone')
  cyl(x,1.866,0,.552,.188,'d4cfba',8,.463)
  cyl(x,14.537,0,.139,25.81,'e6e7e2',8,.076)
  cyl(x,27.545,0,.131,.245,brass,8,.105)
  const p=(u,v)=>[x+.066+u*5.25,26.894-v*3.656-.405*u+.37*u*Math.sin(8*u+sign),.11*u+.515*Math.sin(8*u+.63*v)*Math.min(1,u*4)]
  // Evaluate emblems on the same triangle grid as the folded cloth.
  // A small normal offset on each side keeps them readable from the lawn.
  const cols=sign<0?10:16,rows=sign<0?13:6
  const patch=(l,t,r,b,c)=>quad(p(l,t),p(r,t),p(r,b),p(l,b),c)
  function ink(u,v,f){
   const i=Math.floor(u*cols),j=Math.floor(v*rows),a=u*cols-i,b=v*rows-j
   const A=p(i/cols,j/rows),B=p((i+1)/cols,(j+1)/rows)
   const C=a>b?p((i+1)/cols,j/rows):p(i/cols,(j+1)/rows)
   return A.map((q,k)=>q*(1-Math.max(a,b))+B[k]*Math.min(a,b)+C[k]*Math.abs(a-b)+(k===2?f*.013:0))
  }
  if(sign<0){
   for(let j=0;j<13;j++)for(let i=0;i<10;i++)patch(i/10,j/13,(i+1)/10,(j+1)/13,i<4&&j<7?'203866':j%2?'efeee5':'ad3847')
   for(let j=0;j<9;j++)for(let i=0;i<(j%2?5:6);i++){
    const u=(1+i*2+(j%2))*.4/12,v=(j+1)*7/130
    for(const f of [-1,1])quad(ink(u-.013,v,f),ink(u,v-.019,f),ink(u+.013,v,f),ink(u,v+.019,f),'fff8df')
   }
  }else{
   for(let j=0;j<rows;j++)for(let i=0;i<cols;i++)patch(i/cols,j/rows,(i+1)/cols,(j+1)/rows,'173d72')
   // A distant silhouette of the Pennsylvania arms.
   for(const side of [-1,1])for(let j=0;j<2;j++){
    const f=u=>.5+(j?u:-u)
    const brush=(a,b,d,e,c)=>quad(...[a,b,d,e].map(([u,v])=>ink(f(u),v,side)),c)
    for(let i=0;i<6;i++){
     const u=i*.026,v=u+.026
     brush([u,.681-u*.4],[v,.681-v*.4],[v,.718-v*.4],[u,.718-u*.4],'c84c46')
    }
    const horse='443329'
    brush([.017,.358],[.072,.341],[.124,.425],[.074,.454],horse)
    brush([.074,.454],[.124,.425],[.15,.575],[.091,.547],horse)
    brush([.121,.517],[.156,.496],[.134,.644],[.114,.644],horse)
    brush([0,.414],[.068,.414],[.062,.568],[0,.613],'d3b364')
    brush([0,.332],[.092,.278],[.072,.357],[0,.387],'bb9152')
   }
  }
 }
}
function oldMainSphere(){
 if(typeof localSolid==='function')localSolid(0,0,1.01,1.01,oy-.4,oy+3.24,'Armillary sphere')
 const c='566556'
 cyl(0,.058,0,.625,.499,'b7ad97',8,.59,'stone')
 cyl(0,.728,0,.431,1.15,'beac91',8,.382,'stone')
 cyl(0,1.285,0,.502,.14,'d6c6a7',8)
 cyl(0,1.481,0,.287,.297,c,8,.122)
 function hoop(p){
  for(let j=0;j<16;j++)rod(p(j*Math.PI/8),p((j+1)*Math.PI/8),.039,c,4)
 }
 for(const a of [0,1.57,.75])hoop(t=>[.837*Math.cos(t)*Math.cos(a),2.396+.837*Math.sin(t),.837*Math.cos(t)*Math.sin(a)])
 hoop(t=>[.835*Math.cos(t),2.396+.281*Math.sin(t),.795*Math.sin(t)])
 rod([-.91,1.694,-.168],[.91,3.098,.168],.043,c,6)
}
function oldMainBell(){
 if(typeof localSolid==='function')localSolid(0,0,1.87,1.22,oy-.45,oy+2.76,'Old Main Bell')
 const c='282e31',gold='bd9c65'
 for(const s of [-1,1]){
  const x=s*.784
  for(const r of [-1,1]){
   rod([x,-.157,r*.651],[x,1.537,r*.066],.097,c,6)
   rod([x,1.481,r*.066],[x,2.081,0],.093,c,6)
  }
  const p=t=>[x,.119+.487*Math.sin(t),.551*Math.cos(t)]
  for(let j=0;j<10;j++)rod(p(j*Math.PI/10),p((j+1)*Math.PI/10),.087,c,6)
 }
 rod([-1.09,1.967,0],[1.02,1.967,0],.087,c,8)
 box(0,2.184,0,.67,.22,.198,c)
 for(const s of [-1,1])rod([.31*s,2.178,0],[.759*s,1.972,0],.096,c)
 const wheel=t=>[.944,1.967+.77*Math.sin(t),.77*Math.cos(t)]
 for(let i=0;i<20;i++){
  rod(wheel(i*Math.PI/10),wheel((i+1)*Math.PI/10),.044,c,5)
  if(i%4===0)rod([.944,1.967,0],wheel(i*Math.PI/10),.05,c,5)
 }
 const profile=[[1.104,.611],[1.156,.62],[1.239,.555],[1.395,.416],[1.623,.325],[1.913,.287],[1.984,.224],[2.04,.127]]
 for(let j=1;j<profile.length;j++){
  const [a,r]=profile[j-1],[b,t]=profile[j]
  cyl(0,(a+b)/2,0,r,b-a,j%2?gold:'a68a5c',12,t)
 }
 for(const a of [1.23,1.818,1.861])cyl(0,a,0,a<1.6?.587:.328,.017,'dbc180',12)
 cyl(0,1.055,0,.069,.223,'584631',7,.037)
}
