// Move with the live controls at 60 updates per second. Test every new handrail
// with an airborne landing and walk each main approach in both directions.
module.exports=page=>page.evaluate(()=>{
 const e=explore,p=e.p,errors=[],routes=[],rails=[],{abs,hypot,atan2}=Math
 const h=()=>p.y-e.oldBase,fix=x=>+x.toFixed(3)
 let b
 function now(){return [...b.local(p.x,p.z),h()].map(fix)}
 function go(name,to){
    const [x,z]=b.pt(...to)
    p.t=atan2(z-p.z,x-p.x)
    const start=now()
    let gap=0,air=0
    e.keys.KeyW=true
    for(let seconds=hypot(x-p.x,z-p.z)/5.35;seconds>1e-7;seconds-=1/60){
      const y=p.y;e.step(Math.min(seconds,1/60));gap=Math.max(abs(p.y-y),gap)
      if(!p.grounded)air++
    }
    e.keys.KeyW=false
    const drift=hypot(x-p.x,z-p.z),row={name,start,end:now(),gap:fix(gap),air,drift:fix(drift)}
    routes.push(row)
    if(drift>.035||gap>.31||air>2)errors.push(row)
 }
 function path(name,pts,H){
   e.teleport(...b.pt(...pts[0]),0,0)
   for(const pt of pts.slice(1))go(name,pt)
   if(abs(h()-H)>.063)errors.push([name,'threshold',now(),H])
   for(const pt of pts.slice(0,-1).reverse())go(name+' out',pt)
 }
 for(const [k,m] of e.additions.entries()){
   b=m;e.schView(18+k*9)
   if(document.getElementById('sites').value!==String(18+9*k))errors.push('menu '+m.name)
   if(k===0){
     path('Pollock',[[0,27.9],[0,5.36]],5.05)
     path('Shop',[[-10,-3.2],[-10,-1.68],[-8.52,-1.68]],5.015)
     e.teleport(...b.pt(0,5.599),0,0)
     if(!e.collision(...b.pt(0,4.84),p.y,.15))errors.push('closed door not solid')
     e.interact();for(let i=0;i<30;i++)e.step(1/60)
     if(e.boDoor.t<.98)errors.push('both leaves must open')
     go('Enter',[0,3.09]);go('Office',[-4.25,3.09]);go('Hall',[0,3.09]);go('Exit',[0,5.58])
     e.interact();for(let i=0;i<30;i++)e.step(1/60)
     if(e.boDoor.t>.01)errors.push('doors failed to close')
   }
   if(m.name==='sparks'){
     path('Liberal Arts',[[-.5,31.52],[-.5,12.19]],9.821)
     path('South wing',[[-39.29,31.05],[-39.29,20.765]],9.82)
     path('North wing',[[39.687,42.9],[39.687,20.782]],9.826)
     path('South rear',[[-39.495,-30],[-39.495,-14.68]],9.823)
     path('North rear',[[39.219,-24.65],[39.219,-14.66]],9.8)
   }
   if(m.name==='burrowes'){
     path('Burrowes',[[1.15,39],[1.15,13.54],[.12,12.68],[.12,9.963]],9.7)
   }
   if(m.name==='mcallister'){
     for(const x of [-4.87,5.42])path(x<0?'Left flight':'Right flight',[[x,23.75],[0,23.75],[0,21.91]],2.171)
   }
   for(const [label,pts,expected] of m.routes||[])path(label,pts,expected)
   if(m.name==='hub'){
     if(Object.hasOwn(e.data.rooms,'hub'))errors.push('duplicate HUB')
     for(const [alias,key] of [['hub','hubShell'],['food','hubLounge'],['gallery','hubPollock']]){
       if(!e.hc?.g?.views?.[key]){errors.push('Missing HUB view '+key);continue}
       e.publicView(alias)
       const [u,v]=e.hcXZ(p.x,p.z),[x,z]=e.hc.g.views[key]
       if(e.room||e.hc.current!==key||hypot(u-x,v-z)>.03)errors.push('HUB bookmark '+alias)
     }
     e.schView(18+k*9)
   }
   if(m.name==='library'){
     const [x,z]=b.pt(...b.entry)
     e.teleport(x,z,0,0)
     if(e.collision(x,z,p.y,.15))errors.push(m.name+' threshold obstructed')
     const feet=p.y
     e.interact()
     if(e.room?.idx!==1)errors.push(m.name+' sample room unavailable')
     e.interact()
     if(e.room||hypot(x-p.x,z-p.z,feet-p.y)>.04)errors.push(m.name+' return point moved')
   }
   for(const [a,c,h1,d,f,h2] of m.rails){
     const x=(a+d)/2,y=(c+f)/2,H=(h1+h2)/2
     e.teleport(...m.pt(x,y),0,0)
     p.y-=.92;p.vy=7.9;p.hop=1;p.grounded=false
     for(let i=0;i<69;i++)e.step(1/60)
     const r={building:m.name,position:now(),expected:fix(H)}
     rails.push(r)
     if(!p.grounded||abs(h()-H)>.046)errors.push(r)
   }
 }
 if(e.additions.length!==14||!['steidle','katz'].every(key=>e.additions.some(a=>a.name===key)))errors.push('expected 14 campus extensions including Steidle and Lewis Katz')
 return {errors,routes,rails}
})
