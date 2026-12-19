function southHeader(x,z){
 return data.foyer.south.some(([a,b])=>abs(x-a)<.30&&abs(z-b)<.60)
}
function southBlock(x,z){
 for(const [u,v,s] of data.foyer.south){
  const d=(x-u)*s,t=z-v
  if(abs(d)<.293&&abs(t)>.19)return true
  if(d>-.16&&d<1.04&&t<-.17&&t>-.64)return true
 }
 return false
}
