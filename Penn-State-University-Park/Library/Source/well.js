// Clip only the few DEM triangles that cross Steidle's open western well.
// Intersections stay on the old triangle plane so the rest of the surface is identical.
function trimWell(b,x,z,col) {
 const m=additions.find(q=>q.name==='steidle')
 const q=[[x,z],[x,z+9],[x+9,z+9],[x+9,z]].map(([X,Z])=>[X,terrain(X,Z),Z,...m.local(X,Z)])
 function patch(a){
   if(a.length<3)return
   const i=b.p.length/3
   for(const [X,Y,Z] of a)vert(b,[X,Y,Z],col,X/8,Z/8)
   for(let j=2;j<a.length;j++)b.ix.push(i,i+j-1,i+j)
 }
 for(let p of [[q[0],q[1],q[2]],[q[0],q[2],q[3]]]){
  for(const [axis,k,s]of [[3,-35.772,1],[3,-29.19,-1],[4,11.296,1],[4,18.529,-1]]){
   if(!p.length)break
   const a=[],w=[]
   let prev=p[p.length-1],t=(prev[axis]-k)*s
   for(const v of p){
    const d=(v[axis]-k)*s
    if(t*d<0){const r=prev.map((r,j)=>r+(v[j]-r)*t/(t-d));a.push(r);w.push(r)}
    if(d>=0)a.push(v)
    if(d<=0)w.push(v)
    prev=v;t=d
   }
   patch(w);p=a
  }
 }
}
