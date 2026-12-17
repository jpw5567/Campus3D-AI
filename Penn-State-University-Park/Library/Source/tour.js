const scViews=[
// hash, caption, X, toward Mall, relative eye, target X, Y, height, fov
 ['schwab','Schwab',.47,33.58,0,0,20.7,9.413,73],
 ['entrance','Steps',-3.92,30.93,0,.5,20.56,7.23,69],
 ['ironwork','Balconies',3.21,24.25,7.4,0,20.35,9.33,69],
 ['pollock','Pollock Rd',-31.4,31,5.52,-6,7,9.96,51],
 ['atherton','Atherton',-21.38,-1.16,0,-14,.1,3.97,63],
 ['rear','Rear',-3.6,-45,8.7,0,-20,9.62,55],
 ['side','East side',32.92,-12.34,23.64,12.31,1,10.13,57],
 ['pair','Both halls',53,82,60,24,-4,7,49],
 ['approach','Walk',20.84,28.78,0,2.53,24,5.91,70],
 ['carnegie','Carnegie',.13,32.67,0,.12,20.34,9.571,80],
 ['castairs','Steps',-5.44,28.7,0,.12,21.12,8.49,72],
 ['calamp','Lantern',.52,23.28,8.14,.12,20.92,8.649,72],
 ['caroad','Pollock Rd',-31,30,6.13,-6.57,11.25,8.63,54],
 ['caside','Side doors',-26,-11.81,0,-15.4,-11.98,6.58,72],
 ['cabridge','Bridge',26.18,-4.34,0,14.8,-4.36,8.13,66],
 ['caback','Rear',-20,-36.1,11.95,-2,-16,8.61,57],
 ['caroof','Roof',27.38,50.2,52.03,0,1,8.11,49],
 ['mall','All three',37,158,96,-66,69,7,56]
]
for(const m of additions)scViews.push(...m.shots)
let scActive=-1,schMode=false,scOffset=0
function schPage(sc){
 schMode=sc
 const el=$('shotbar')
 el.classList.toggle('sch',sc)
 el.setAttribute('aria-label',sc?'Campus viewpoints':'Old Main viewpoints')
 scOffset=sc?floor(scActive/9)*9:0
 const page=sc?(scActive>=18?siteAt(scActive).name:scActive>=9?'ca':'sch'):'old'
 const sel=$('sites')
 if(sel)sel.value=sc?String(scOffset):'-1'
 for(const b of el.children)b.hidden=b.id!=='sites'&&(b.dataset.page||'old')!==page
}
function centerSch(){
 const host=$('comparison');host.replaceChildren()
 for(const t of [-1,0,1]){
  const button=document.createElement(t?'button':'span')
  button.textContent=t?(t>0?'›':'‹'):scActive===0?'Schwab Auditorium':scActive===9?'Carnegie Building':scViews[scActive][1]
  if(t){button.title=t>0?'Next angle (C)':'Previous angle';button.onclick=()=>schView(scActive+t)}
  host.appendChild(button)
 }
 host.hidden=false
}
function schView(i){
 i=(i+scViews.length)%scViews.length
 const m=i>=18?siteAt(i):null
 const [key,label,x,y,eye,u,v,h,fov]=scViews[i], [a,b]=(m?m.pt:i>=9?caWorld:schWorld)(x,y)
 const grounded=oldFloor(a,b)-oldBase+1.71
 const H=i===54||i===90?grounded:eye||grounded
 teleport(a,b,(m?m.a:i>=9?caA:schA)+atan2(v-y,u-x),atan2(h-H,hypot(u-x,v-y)),eye&&i!==54&&i!==90?H-grounded:0)
 if(!eye||i===54||i===90)mode='walk'
 scActive=i;schPage(true);activeShot=1;extraEye=0;centerSch();lens()
 p.zoom=0
 const r=m?(i===20?11:i===26?108:m.r+9):i===17?139:i===7?85:i===2||i===11?17:43
 caLamp.set(i===17?92:caX,10,i===17?164:caZ)
 Object.assign(sun.shadow.camera,{left:-r,right:r,top:r,bottom:-r});sun.shadow.camera.updateProjectionMatrix()
 sun.shadow.normalBias=.018;sun.shadow.bias=-.000095;litX=10000
 schLight.set(schX,10,schZ)
 if(i===7)schLight.set(148,11,172)
 for(const button of $('shotbar').children)button.setAttribute('aria-pressed',String(button.dataset.shot===key))
 hud()
}
function installSch(){
 const nav=$('shotbar')
 function button(text,title,f,sc=false,key=''){
  const b=document.createElement('button');b.type='button';b.innerHTML=text;b.title=title
  if(sc)b.dataset.page=typeof sc==='string'?sc:sc===2?'ca':'sch'
  if(key)b.dataset.shot=key
  else b.className='swap'
  b.onclick=()=>{f();$('view').focus()}
  nav.appendChild(b)
 }
 button('Schwab ↗','Switch to Schwab Auditorium (J)',()=>schView(0))
 button('Entries','Old Main • north, west and east entrances (C)',()=>setVantage(9))
 button('‹ Old Main','Return to Old Main (J)',()=>{lawnAngle=0;shot(1)},true)
 button('Carnegie ›','Visit Carnegie',()=>schView(9),true,'toCarnegie')
 button('‹ Schwab','Visit Schwab',()=>schView(0),2)
 button('Old Main','Visit Old Main',()=>{lawnAngle=0;shot(1)},2,'toOld')
 const sel=document.createElement('select');sel.id='sites';sel.setAttribute('aria-label','Visit building')
 for(const [v,label] of [[-1,'Old Main'],[0,'Schwab'],[9,'Carnegie'],...additions.map((b,i)=>[18+9*i,b.label])])sel.add(new Option(label,v))
 sel.onchange=()=>{const i=+sel.value;if(i===-1){lawnAngle=0;shot(1)}else schView(i);sel.blur();$('view').focus()}
 sel.onkeydown=e=>e.stopPropagation()
 nav.prepend(sel)
 scViews.forEach(([key,name],i)=>button('<b>'+(i%9+1)+'</b>'+name,name,()=>schView(i),i>=18?siteAt(i).name:i>=9?2:true,key))
 schPage(false)
 const i=scViews.findIndex(v=>'#'+v[0]===location.hash)
 if(!location.hash||i>=0){schView(i<0?90:i);return true}
 return false
}
