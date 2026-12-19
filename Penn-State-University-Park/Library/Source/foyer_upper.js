// Multiple flights share a shaft. Choose its span by the walking height as
// well as the lane. Portal coordinates are common to the mesh and the map.
function atticRoof(x,z){
 x=abs(x)
 return min(14.83,max(13.60,17.34-min(
  max(abs(z-2.59)*.502,(x-22.63)*.557),
  max(x*.50,(abs(z+13.36)-5.1)*.535),
  max(abs(x-30.15)*.712,(abs(z-.84)-7.2)*.598))))
}
function upperFlight(x,z,h){
 const a=abs(x),central=x>7.785&&x<11.445&&z>2.95&&z<9.01
 const side=abs(a-23.6)<1.67&&z<.321&&z>=-4.87
 if(!central&&!side)return null
 const d=central?z-4.58:-z-.50,u=central?x-9.56:a-23.60
 const f2=h<6.42&&d<.01
 if(d<0){
  if(!f2)return null
  if(!central&&u<0)return null
  return [4.32,6.808,central?(abs(u)>1.403&&z<3.32||abs(u)>1.48):abs(u)>(d<-.48?.98:1.369)]
 }
 // At the second floor the west half of the south flight is closed at
 // its heel. Behind it is the return from the upper storey.
 if(u<0&&h<5.80)return central?[4.32,6.85,true]:null
 if(d> (central?4.33:4.29))return null
 const far=d>=3.16
 const step=(n)=>clamp(Math.floor((d+.000001)*n/3.16),0,n-1)
 function flight(base,top,n){
  return far?(base+top)*.5:base+(top-base)*(u>0?1+step(n):2*n-step(n)-1)/(2*n)
 }
 const low=flight(4.32,9.744,14),up=flight(9.744,12.42,8)
 const high=h>(low+up)*.5
 const floor=high?up:low
 const roof=high?atticRoof(x,z):up-.245
 const block=(abs(u)>1.36||d>(central?4.055:4.02)||d<3.405&&abs(u)<.347||
  (u>0&&h>11.82&&d<.41)||(u<0&&h<8.98&&d<.34)||
  (u<0&&h>=9.38&&h<11.08&&d<.40&&high))
 return [floor,roof,block]
}
function towerApproach(x,z,h){
 return h>12.09&&h<16.62&&x>1.46&&x<7.8&&z>3.08&&z<4.45
}
function upperAt(x,z,h){
 if(h<4.01||h>16.66)return null
 const a=abs(x)
 if(towerApproach(x,z,h)){
  const top=12.42+.15*clamp(ceil((5.99-x)/.24),0,14)
  return [top,x<6.645?16.32:14.81,x<1.787||z<3.371||z>4.164]
 }
 // The stair by 201 opens across the gallery wall (sheet 5, rotated).
 // Leave the 200 corridor clear up to its actual slanted south wall.
 if(h<6.42&&x>7.24&&x<11.58&&z>1.115&&z<4.58){
  const d=z-wingShift(x)
  if(x<8.345)return [4.32,6.674,abs(z-2.72)>.401&&d>1.112]
  if(d>1.112)return [4.32,7.68,d<1.832||x>11.195]
 }
 if(a<26&&a>7.71&&z<9.03&&z>=-4.87){
  const stair=upperFlight(x,z,h)
  if(stair)return stair
 }
 if(h<9.4||h>14.37)return null
 const A=data.foyer.upper[h>=12.11?'4':'3']
 const [r,n,s,b,t,w,m,u]=A.bounds
 if(a>w||z<(a<=r?n:a<=b?t:m)||z>(a<=b?s:u))return null
 const edge=a>w-.255||z<m+.245&&a>b||z>u-.25||
  (a<b+.22&&z>s-.25)||(a>r-.245&&a<b+.24&&z<t+.25)||
  (a<r&&z<n+.25)||(x>7.77&&x<11.39&&z>8.68)
 const nearShaft=a>21.9&&a<25.3&&z<.315
 const roof=A.floor>12?min(atticRoof(x,z),levelTop(A,x,z)):levelTop(A,x,z)
 return [A.floor,roof,edge||nearShaft&&z<-.51||levelBlock(A,x,z,h)]
}
function upperBlocked(q,h){
 return q[2]||q[0]>h+.286||h>q[0]+1.86||q[1]<h+1.70
}
