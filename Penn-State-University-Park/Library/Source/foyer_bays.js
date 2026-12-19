// The wall ends, room depths and door centers come from the same source
// as the mesh. Coordinates are signed x, z toward the lawn and local height.
function bayAt(x,z,h){
 const a=abs(x)
 if(a<7.97||a>35||h<-.22||h>7.71)return null
 const d=z-wingShift(x),f=h>3.94?4.32:0
 if(abs(d)<=1.114&&!(f&&a>25.375))return null
 for(const b of data.foyer.bays){
  const [s,floor,side,left,right,end,doors,low]=b
  if(s*x<=0||floor!==f||a>right)continue
  if(!side){
   if(a>=25.375&&z>=low&&z<=end)return b
  }else if(a>=left&&d*side>=1.114&&side*(z-end)<=0)return b
 }
 return null
}
function bayTop(b,x,z){
 const [s,f,side]=b
 if(!side)return suiteTop(b,x,z)
 if(!f&&b[3]===25.43&&groundEndHeader(b,x,z))return 2.136
 if(f===4.32&&side===1&&southHeader(x,z))return f+2.136
 const d=side?side*(z-wingShift(x)):abs(x)-24.28
 return f+(d<1.818?2.136:3.36)
}
function bayBlock(b,x,z,h){
 const [s,f,side,l,r,end,doors,low]=b
 const a=s*x,d=z-wingShift(x)
 if(h+1.70>bayTop(b,x,z)||a>r-.255)return true
 if(!side)return suiteBlock(b,x,z,h)
 if(!f&&l===25.43&&s<0&&side===1&&a<25.70&&abs(z-5.78)<.37)return false
 if(!f&&l===25.43&&groundEndBlock(b,x,z))return true
 if(f===4.32&&side===1&&southBlock(x,z))return true
 if(a<l+.22||side*(end-z)<.266)return true
 const u=d*side
 if(u<1.824)return !doors.some(c=>abs(a-c)<.208)
 if(u<2.665){
  // Include the open leaf and lever only while the leaf is actually out.
  for(const c of doors){
   const offset=(x-s*c)*side
   if(offset>.163&&offset<.612&&baySwing(s*c,side*1.4+wingShift(s*c),f))return true
  }
 }
 return false
}
function baySwing(x,z,f){
 return om.sides.some(d=>d.kind==='office'&&d.cx===x&&abs(d.cz-z)<.002&&d.floor===f&&d.rot>.15)
}
function roomDoorNear(door,x,z,h,manual=false){
 if(door.kind==='subexit')return h>=door.floor-.31&&h<door.floor+1.8&&abs(x-door.cx)<2&&abs(z-door.cz)<2
 if(door.kind==='study'){
  if(h<door.floor-.31||h>door.floor+1.88)return false
  const ux=abs(x-door.cx),uz=abs(z-door.cz)
  return abs(door.x-door.cx)<.18?ux<1.57&&uz<.78:uz<1.57&&ux<.78
 }
 if(h<door.floor-(door.kind==='court'?.42:.31)||h>door.floor+2.87)return false
 const dx=abs(x-door.cx),dz=abs(z-door.cz)
 if(door.kind==='court')return h>=-.42&&h<1.8&&dx<1.46&&dz<2.20
 if(door.kind==='garden')return dx<1.31&&dz<2.36
 if(door.kind==='rear'||door.kind==='north')return dx<1.52&&dz<2.12
 if(door.kind==='partition'){
  const q=data.foyer.partitions.find(t=>t[0]===door.cx&&t[1]===door.cz)
  if(q&&q[3]&&q[0]===-3.12&&q[1]===-10.81)return dx<1.28&&dz<1.63
  return q&&q[3]?dx<.74&&dz<1.57:dx<1.57&&dz<.74
 }
 if(door.kind==='cross')return dx<1.95&&dz<.86
 if(door.kind==='suite')return dx<1.99&&dz<1.18
 const s=Math.sign(door.cz-wingShift(door.cx))
 // Allow an oblique approach from inside the room. Walking straight along
 // the corridor should not cause both rows of doors to open at once.
 const fromHall=s*(z-door.cz)<=0
 return dx<(manual?.94:fromHall?.69:1.13)&&dz<(manual?1.88:fromHall?1.28:1.87)
}

function crossRoom(x,z,h){
 const a=abs(x)
 if(h<-.24||h>=3.4||a<7.34||a>8.38)return false
 return abs(z+4.164)<.283||x<0&&abs(z-4.342)<.283
}
