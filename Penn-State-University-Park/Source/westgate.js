// The three surveyed cycleway sections are a single overpass.
// The two end elevations are fixed to the adjoining sidewalks. The center
// height is inferred from the crossing clearance, not a measured deck height.
const westWalk=[[-362.72,541.90],[-334.97,514.23],[-321.94,504.72],[-304.82,493.93],[-285.53,484.61],[-264.87,475.67],[-242.59,463.59],[-225.24,452.38],[-209.39,437.89],[-199.33,427.38]]
function westgate(){
 section='Westgate • Shared path'
 frame()
 const walk=westWalk,N=walk.length,stations=[0],w=1.98
 for(let j=1;j<N;j++)stations.push(stations.at(-1)+hypot(walk[j][0]-walk[j-1][0],walk[j][1]-walk[j-1][1]))
 const length=stations.at(-1)
 function heading(j){
  let [a,b]=walk[max(0,min(N-2,j))],[x,z]=walk[max(0,min(N-2,j))+1];return atan2(z-b,x-a)
 }
 function pos(i,r){
  const [x,z]=walk[i],t=(heading(i-1)+heading(i))/2,m=r/cos(t-heading(i-1))
  return [x-sin(t)*m,z+cos(t)*m]
 }
 function height(d,x,z){
  const h0=terrain(...walk[0])+.145,h1=terrain(...walk.at(-1))+.145
  let t=clamp(min(d/82,(length-d)/72),0,1),a=mix(h0,h1,d/length)
  const grade=mix(a,9.24,t*t*(3-2*t)),g=terrain(x,z)+.143
  return mix(g,max(g,grade),clamp(min(d,length-d)/6,0,1))
 }
 for(let i=0;i<N-1;i++){
  const [a,b]=walk[i],[x,z]=walk[i+1],L=stations[i+1]-stations[i],u=(x-a)/L,v=(z-b)/L
  const A=Math.tan((heading(i)-heading(i-1))/2),B=Math.tan((heading(i+1)-heading(i))/2)
  const at=(d,r)=>height(stations[i]+d,a+d*u-v*r,b+d*v+u*r)
  bridges.push({x:min(x,a)-3,z:min(z,b)-3,X:max(x,a)+3,Z:max(z,b)+3,a,b,u,v,L,half:w,at,A,B,west:true})
  let pt=(d,r,h=0)=>{
   const p=pos(i,r),q=pos(i+1,r),X=mix(p[0],q[0],d/L),Z=mix(p[1],q[1],d/L)
   return [X,height(stations[i]+(X-a)*u+(Z-b)*v,X,Z)+h,Z]
  }
  const n=ceil(L/1.44)
  for(let j=0;j<n;j++){
   const f=j*L/n,t=(j+1)*L/n
   quad(pt(f,-w),pt(t,-w),pt(t,w),pt(f,w),'b8b5ac','concrete')
   quad(pt(f,-w,-.43),pt(t,-w,-.43),pt(t,w,-.43),pt(f,w,-.43),'818484')
   for(let r of [-w,w]){
    quad(pt(f,r),pt(t,r),pt(t,r,-.43),pt(f,r,-.43),'999da4')
    for(let h of [.46,.86,1.15])rod(pt(f,r,h),pt(t,r,h),.034,'384657',5)
    rod(pt(f,r),pt(f,r,1.16),.055,'37434b',6)
   }
  }
  if(i>0&&i<N-1&&![4,5].includes(i)){
   const h=at(0,0)-terrain(a,b)
   if(h>.55)cyl(a,terrain(a,b)+h/2-.29,b,.33,h-.18,'aa9e8d',7,.45,'concrete')
  }
 }
 flush()
}
function blockBase(id,y,index,label){
 for(const r of data.lower[index]){
  const name=label||'Covered passage'
  let lo=Infinity
  for(const ring of r)for(let i=0,j=ring.length-2;i<ring.length;j=i,i+=2){
   const x=ring[j],z=ring[j+1],u=ring[i],v=ring[i+1],a=terrain(x,z)-1,b=terrain(u,v)-1
   let span=hypot(u-x,v-z)
   const useWindows=span>4&&id!==464&&id!==80
   face([x,a,z],[u,b,v],[u,y+.045,v],[x,y+.045,z],useWindows?'dfd9d2':'aba395',useWindows?(id===653?'blueglass':id===985?'buff':'red'):'stone',[0,0,.5*max(1,round(span/3.8)),(y-a)/7.6])
   lo=min(lo,a,b)
  }
  solid(r,lo,y+.03,name)
 }
}
