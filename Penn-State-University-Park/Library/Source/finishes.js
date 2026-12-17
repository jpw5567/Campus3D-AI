// Seamless mipmapped noise. One tile supplies veins, pores and relief.
function quarryMap(){
 const size=512, N=size*size, rnd=prng(88721)
 const field=new Float32Array(N), fine=new Float32Array(N), dust=new Float32Array(N)
 for(let step=64;step;step>>=1){
  const n=size/step, knots=Float32Array.from({length:n*n},()=>rnd()-.5)
  const w=step>8?.5:step>1?.33:.19
  for(let y=0;y<size;y++){
   const row=floor(y/step)*n, next=(row+n)%(n*n)
   let b=(y%step)/step;b*=b*(3-2*b)
   for(let x=0;x<size;x++){
    const c=floor(x/step),d=(c+1)%n,o=y*size+x
    let a=(x%step)/step
    a*=a*(3-2*a)
    const t=mix(mix(knots[row+c],knots[row+d],a),mix(knots[next+c],knots[next+d],a),b)
    field[o]+=w*t
    if(step<=4)fine[o]+=t*.55
    if(step<32&&step>1)dust[o]+=t*.46
   }
  }
 }
 const rgba=new Uint8Array(N*4)
 const v=x=>clamp(round(x*255),0,255)
 for(let y=0;y<size;y++)for(let x=0;x<size;x++){
  const o=y*size+x,j=o*4
  rgba[j]=v(.5+field[o]*.67)
  rgba[j+1]=v(.5+fine[o]*.72)
  rgba[j+2]=v(.5+dust[o]*.64)
  rgba[j+3]=v(.5+2.6*(field[o]-field[y*size+(x+1)%size]*.5-field[((y+1)%size)*size+x]*.5))
 }
 const tex=new T.DataTexture(rgba,size,size,T.RGBAFormat)
 tex.wrapS=tex.wrapT=T.RepeatWrapping;tex.generateMipmaps=true
 tex.magFilter=T.LinearFilter;tex.minFilter=T.LinearMipmapLinearFilter
 tex.anisotropy=2;tex.needsUpdate=true;return tex
}
// Quad extents are independent of the diagonal used to triangulate them.
// Artificial occupancy for the late-night preset. A whole window is
// selected in building coordinates, never by a screen pixel or a frame.
// Three face the lawn, one faces east and one faces the rear.
const nightWindows=[[-19.41,15.68,8.864],[6.38,15.818,13.116],[30.15,19.682,8.864],
 [35.69,4.343,4.13],[-4.36,-21.015,8.99]]
function staysLit(a,b,c){
 const x=(a[0]+b[0]+c[0])/3,y=(a[1]+b[1]+c[1])/3,z=(a[2]+b[2]+c[2])/3
 return nightWindows.some(([u,v,h])=>abs(x-u)<.81&&abs(y-v)<.81&&abs(z-h)<1.2)
}
function ashlarTone(key,a,b,c){
 if(key!==0&&key!==4)return 128
 const lo=i=>min(a[i],b[i],c[i]), hi=i=>max(a[i],b[i],c[i])
 if(key===0&&hi(2)-lo(2)>.61)return 128
 // A central pane can be split along the mesh seam. Share one room
 // brightness on both halves and between the front and back of each pane.
 const cx=(lo(0)+hi(0))*.5,cy=(lo(1)+hi(1))*.5,cz=(lo(2)+hi(2))*.5
 if(key===4&&cz<5.6&&cz>2.95&&(abs(cy-15.817)<.028||abs(cy-19.817)<.028||abs(abs(cx)-24.48)<.03)){
  const roomKey=abs(abs(cx)-24.48)<.03?7:round(cx/3.19)
  const seed=sin(roomKey*27.135+round(cy/4)*17.69)*4179.113
  return round(255*(seed-floor(seed)))
 }
 if(key===4&&abs(cx)<1.1&&cy>15&&cy<16&&cz>5&&cz<6.2)return 172
 const t=key===4?sin((abs(cx)<.76?0:round(cx))*4.87+round(cy)*11.08+round(cz)*27.01)*804.667:
    sin((lo(0)+hi(0))*7.17+(lo(1)+hi(1))*9.77+(lo(2)+hi(2))*11.65)*521.1
 return round(255*(t-floor(t)))
}
