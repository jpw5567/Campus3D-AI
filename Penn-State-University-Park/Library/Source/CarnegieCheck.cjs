// Exercise the rendered surface, movement, collisions and menu in the actual game.
module.exports=page=>page.evaluate(()=>{
 const e=explore,p=e.p,errors=[],routes=[],rails=[]
 const {atan2,hypot,abs}=Math
 const h=()=>p.y-e.oldBase,fix=x=>+x.toFixed(3),now=()=>[...e.inCa(p.x,p.z),h()].map(fix)
 function walk(name,to){
   const [x,z]=to
   p.t=atan2(z-p.z,x-p.x)
   let start=now(),gap=0
   e.keys.KeyW=true
   for(let t=hypot(x-p.x,z-p.z)/5.35;t>1e-7;t-=1/60){
    const y=p.y;e.step(Math.min(t,1/60));gap=Math.max(abs(p.y-y),gap)
   }
   e.keys.KeyW=false
   const drift=hypot(x-p.x,z-p.z),row={name,start,end:now(),gap:fix(gap),drift:fix(drift)}
   routes.push(row)
   if(drift>.024||gap>.31||!p.grounded)errors.push(row)
 }
 function path(name,pts,y){
  e.teleport(...e.caWorld(...pts[0]),0,0)
  for(const a of pts.slice(1))walk(name,e.caWorld(...a))
  if(abs(h()-y)>.067)errors.push([name,'height',now(),y])
  for(const a of pts.slice(0,-1).reverse())walk(name+' reverse',e.caWorld(...a))
 }
 e.schView(9)
 if(document.querySelector('#shotbar button[aria-pressed=true]:not([hidden])')?.dataset.shot!=='carnegie')errors.push('view')
 path('left',[[-.93,28.3],[-.93,21.368]],5.37)
 path('right',[[1.15,28.3],[1.15,21.368]],5.37)
 path('bridge',[[30.13,-4.36],[15.93,-4.36]],5.54)
 path('recess',[[-16.52,27.4],[-16.52,20.942],[-6.7,20.942]],1.93)
 path('rear',[[0,-27.2],[0,-21.46]],2.61)
 path('Pollock',[[-20,-12.25],[-15.92,-12.25]],2.3)
 path('rear stair',[[7.53,-26.85],[12.71,-26.85]],3.16)
 for(const [x,z] of [[-1.81,22.8],[.12,22.8],[2.05,22.8],[19,-5.65],[19,-3.07]]){
   e.teleport(...e.caWorld(x,z),0,0)
   const bar=e.caBar(x,z)
   p.y-=.945;p.vy=7.94;p.hop=1;p.grounded=false
   for(let i=0;i<70;i++)e.step(1/60)
   if(!p.grounded||abs(h()-bar.h)>.025)errors.push(['rail',x,z,now()])
   rails.push(now())
 }
 e.teleport(...e.caWorld(-.965,21.79),0,0)
 walk('down the Mall stair',e.caWorld(-.965,28.4))
 walk('to the Pollock crossing',e.caWorld(-32,28.4))
 walk('across Pollock',e.caWorld(-42.6,28.4))
 walk('along the Mall',e.schWorld(-17.3,31.43))
 walk('up to Schwab',e.schWorld(-4.81,31.43))
 walk('Schwab threshold',e.schWorld(-4.81,21.41))
 return {routes,rails,errors}
})
