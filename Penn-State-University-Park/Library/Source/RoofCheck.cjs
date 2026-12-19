// Exercise the real movement code at multiple rates, including a fall off the eaves.
module.exports=async function(page,dest){
 const r=await page.evaluate(()=>{
  const e=explore,p=e.p,{abs,PI,hypot}=Math,bad=[],at=()=>e.omLocal().map(v=>+v.toFixed(3))
  let hz,checks=0
  const check=(c,name)=>{checks++;if(!c)bad.push([name,hz,at(),p.grounded,e.onOmRoof(),e.omSkin(...at())])}
  function place(x,z,h){[p.x,p.z]=e.omWorld(x,z);p.y=e.oldBase+2.424+h;p.vy=0;p.grounded=true;e.omTick(1)}
  function tick(t){while(t>1e-6){const dt=Math.min(t,1/hz);e.omTick(dt);e.step(dt);t-=dt}}
  function key(code){for(const type of ['keydown','keyup'])window.dispatchEvent(new KeyboardEvent(type,{code,bubbles:true}))}
  function walk(yaw,t){p.t=e.oldA+yaw;e.keys.KeyW=true;tick(t);e.keys.KeyW=false}
  function stable(){const [x,z,h]=e.omLocal();return e.onOmRoof()&&abs(e.omSkin(x,z)-h)<.015&&p.grounded}
  for(hz of [24,60,120]){
   e.omAim('omDeck');place(4.04,2.6,19.316);e.roofHop();tick(2)
   check(stable(),'balcony jump')
   const x=at()[0];walk(0,.78);check(stable()&&at()[0]>x+3.7,'along hip')
   key('Space');tick(.14);check(!p.grounded&&e.onOmRoof(),'takeoff');tick(1.5);check(stable(),'landing')
   place(12.25,2.6,e.omSkin(12.25,2.6));walk(-PI/2,.87);tick(.45)
   check(stable()&&at()[1]<-1.8,'across pitch')
   place(-16,2.6,e.omSkin(-16,2.6));walk(-PI/2,2.63);tick(2.1)
   check(!e.onOmRoof()&&at()[2]<2&&p.grounded,'eave')
   e.omAim('omDeck');e.roofHop();tick(2.5);check(stable()&&at()[0]>6.3&&at()[1]<8&&p.pitch>-.5,'default deck angle')
   for(let i=0;i<8;i++){
    const angle=PI*i/4
    e.omAim('omDeck');place(4.04*Math.cos(angle),2.60+4.04*Math.sin(angle),19.316)
    e.roofHop();tick(2.5)
    check(stable(),'compass '+i)
   }
   const s=e.omSkin(-12,2.6)
   place(-12,2.6,s+2);e.transport('fly');e.keys.ControlLeft=true;tick(.62);e.keys.ControlLeft=false
   check(at()[2]>=s-.02&&at()[2]<=s+.19,'descending flight')
   e.transport('walk');tick(1);check(stable(),'return to walk')
   for(const name of ['omCellar','omThree','omFour']){
    e.omAim(name);tick(.24);const a=at(),top=e.omTop(...a)
    key('Space');let peak=a[2]
    for(let i=0;i<hz*1.3;i++){tick(1/hz);peak=Math.max(peak,at()[2])}
    check(peak+1.68<=top+.02&&abs(at()[2]-a[2])<.05&&!e.onOmRoof(),name+' ceiling '+peak+'/'+top)
   }
   e.omAim('omUp');place(2.05,3.75,14.52);key('KeyE');tick(.2)
   check(e.omHere()===2,'tower shortcut')
  }
  e.omAim('foyer')
  return {checks,bad}
 })
 console.log('Roof and ceilings',JSON.stringify(r))
 if(r.bad.length)throw Error('Roof test failures: '+r.bad.length)
 return r
}
