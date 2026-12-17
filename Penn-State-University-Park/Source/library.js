// Pattee Mall survey. Front elevation follows Penn State's library entrance
// photograph. The entry plaza point sits 21.3 m down the hill from the doors.
const libX=-72.94,libZ=32.38,libA=-.778,libY=12.52
function libraryPortico(){
 section='Pattee • Mall entrance'
 frame(libX,libY,libZ,libA)
 const wall='decaae',cap='eee3cc',glass='273a49',ledge='b1a897',iron='384e56'
 // Continuous stone wings frame a recessed loggia.
 for(let f of [-1,1]){
  box(11.71*f,5.74,.51,8.36,13.5,1.31,wall,'stone')
  box(11.71*f,.12,.76,8.47,1.63,1.57,'b8af99','stone')
  box(11.71*f,.97,.79,8.59,.17,1.75,cap)
  for(let x of [10.55,14.01]){
   box(x*f,7.47,1.21,1.98,7.68,.2,glass)
   for(let i of [-.85,-.28,.28,.85])box(x*f+i,7.47,1.34,.068,7.85,.094,'1c303a')
   for(let i=4;i<12;i++)box(x*f,i,1.37,1.99,.093,.1,'1e303a')
   box(x*f,2.56,1.37,2.18,2.1,.24,cap,'stone')
   box(x*f,2.62,1.53,1.06,1.29,.11,ledge)
  }
 }
 box(0,5.53,.24,15.04,13.08,.85,'a99d87','stone')
 for(let i of [-1,0,1]){
  let x=i*4.69
  box(x,5.64,.77,2.49,10.24,.22,'283442')
  box(x,3.98,.99,2.95,.84,.44,cap,'stone')
  box(x,1.75,.98,2.34,3.55,.12,'263b46','glass')
  for(let j of [-1,0,1])box(x+j*.96,1.81,1.06,.092,3.62,.12,'695948')
  for(let h=5;h<11;h++)box(x,h,.95,2.63,.07,.07,'566068')
  for(let f of [-1,1])box(x+f*.17,1.44,1.17,.066,.66,.08,'bea77a')
 }
 for(let j of [-1.5,-.5,.5,1.5]){
  const x=j*4.69
  box(x,5.99,3.17,1.08,11.97,1.08,cap,'stone')
  for(let y of [.21,11.76])box(x,y,3.17,1.36,.42,1.36,'e8d6bc')
  for(let y of [.49,11.45])box(x,y,3.17,1.24,.16,1.24,ledge)
  box(x,12.86,3.98,.63,.61,.19,'bfae99','stone')
  localSolid(x,3.17,1,1,libY,libY+11.7,section)
 }
 box(0,12.81,1.49,31.96,1.73,4.82,cap,'concrete')
 box(0,13.78,1.52,32.51,.31,4.97,'c0b59f','stone')
 box(0,14.05,1.55,32.67,.21,5.09,'82796f')
 box(0,16.89,.52,31.86,5.51,1.51,wall,'stone')
 for(let i=-6;i<=6;i++){
  box(i*2.27,16.84,1.37,1.57,3.69,.29,glass)
  for(let a of [-1,0,1])box(i*2.27+a*.51,16.86,1.54,.059,3.72,.07,'273847')
  for(let b of [-1,0,1])box(i*2.27,16.86+b*.93,1.54,1.57,.054,.065,'293d4a')
 }
 box(0,19.75,.49,32.44,.38,1.95,'e5dbc2')
 box(0,20.06,.52,32.56,.28,2.02,'a69b88')
 box(0,-.49,2,16.28,1,4.46,'d8cdb6','concrete')
 for(let j=0;j<18;j++){
  let z=4+j*.746
  box(0,-.168*j-.46,z,16.17,.93,.775,'cbbda3','stone')
  box(0,-.168*j,z+.392,16.19,.065,.085,'ece1cd')
 }
 for(let j of [-7.86,-4.71,0,4.71,7.86]){
  rod([j,.96,3.72],[j,-2.064,17.13],.051,iron)
  for(let i=0;i<19;i+=3)rod([j,-i*.168,3.72+i*.745],[j,.96-i*.168,3.72+i*.745],.043,iron)
 }
 for(let f of [-1,1]){
  box(f*8.42,-.53,4.32,1.29,2.81,4.55,'c4baa6','stone')
  board(f*8.42,.46,6.61,1.29,.52,'PATTEE LIBRARY','c3baa8','2c3436')
  board(f*8.42,.067,6.61,1.29,.4,'PATERNO LIBRARY','c3baa8','2c3436')
  for(let i=0;i<10;i++){
   let x=f*(9.22+rand()*1.72),z=6.81+rand()*9.73,y=terrain(...[world(x,0,z)[0],world(x,0,z)[2]])-libY
   oval(x,y+.45,z,1.09,.74,1.21,'41673a',7,3,'leaf')
   for(let m=0;m<5;m++){let a=x+f*(rand()-.5),b=z+rand()-.5;cyl(a,y+1.17,b,.078,.63,'9076b1',4,.01)}
  }
 }
 entrance(libX-.99*sin(libA),libZ+.99*cos(libA),libA,'Pattee Library','library')
 frame()
}
function libraryFloor(x,z,h){
 if(abs(x-libX)>28||abs(z-libZ)>28)return h
 const [a,b]=relative(x,z,libX,libZ,libA)
 if(abs(a)>8.18||b<-.36||b>18.75)return h
 const y=libY+.036-clamp((b-4)/.746,0,18)*.168
 return mix(h,max(h,y),clamp((18.75-b)/1.32,0,1))
}
