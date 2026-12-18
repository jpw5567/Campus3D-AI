// Offline headroom regression. Called like SpacesCheck.cjs, on a loaded game.
module.exports = page => page.evaluate(() => {
 const q=explore,p=q.p,errors=[],cases=[],check=(yes,...row)=>{if(!yes)errors.push(row)}
 const stop=q.stop,previous=q.room?.spot
 q.stop=true
 function jump(spot,pos,dt,draw){
   q.publicView(spot)
   if(pos)[p.x,p.z,p.y]=pos
   const g=q.room.space,r=g.study?.145:.157,base=p.y
   let roof=Infinity
   for(const [a,b,c,d,h,t=h] of g.ceilings||[])
     if(base+.316<t&&p.x>=a-r&&p.x<=b+r&&p.z>=c-r&&p.z<=d+r)roof=Math.min(roof,h)
   let peak=base,first=false,second=false,n=0,eye=null
   // Same impulses as Space and double Space in atlas.js.
   p.vy=7.94;p.grounded=false;p.hop=1
   do{
     let prev=p.vy
     q.step(dt)
     peak=Math.max(peak,p.y)
     check(p.y+1.8625<=roof+.0001,spot,'head passed through',p.y,roof)
     if(prev>0&&p.vy<=0&&!first){
       first=true
       if(draw){q.draw(.01);eye=q.camera.position.y;check(eye+.14<=roof+.0001,spot,'camera',eye,roof)}
       p.vy=6.76;p.hop=2;p.grounded=false
     }else if(first&&p.vy<=0)second=true
   }while(!p.grounded&&++n<Math.ceil(3/dt))
   const minGain=Math.min(roof-base-1.868,dt<.02?2.55:2.11)
   check(first&&second&&peak-base>=minGain-.05,spot,'jump too short',peak-base,minGain)
   check(p.grounded&&Math.abs(p.y-base)<.025&&p.hop===0,spot,'landing',p.y,base,p.hop)
   cases.push({spot,base,roof,dt,peak,eye})
 }
 try{
   const keys=['eastDouble','garden','paterno','main','lobby','upper','ground','mallHall','reading','stacks']
   for(const spot of keys)if(Object.values(q.data.rooms).some(g=>g.views[spot])){
     jump(spot,null,1/60,['eastDouble','garden','paterno'].includes(spot))
     jump(spot,null,.075,false)
   }
   // HUBCheck.cjs runs the continuous atrium jump tests.
   check(!Object.hasOwn(q.data.rooms,'hub'),'old HUB room included')
   check(q.hc?.ready&&q.hc.g.shell?.upper>q.hc.g.shell?.underside,'missing connected HUB')
 }finally{if(previous)q.publicView(previous);else if(q.room)q.interact();q.stop=stop}
 return {cases,errors}
})
