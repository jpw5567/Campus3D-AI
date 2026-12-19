// Local coordinates in metres, shared with the collision and section code.
const omGuide={open:false,near:false,wide:false,level:'',key:'',last:''}
function omMapInit(){
 const section=document.createElement('section')
 section.id='omGuide'
 section.setAttribute('aria-label','Old Main floor map')
 section.innerHTML='<button type="button" id="omMapButton" aria-expanded="false" aria-controls="omMapSheet"><kbd>M</kbd> Floor map</button>'+
 '<div id="omMapSheet" hidden><div class="omTitle"><strong id="omLevel"></strong>'+
 '<button type="button" id="omNear" aria-pressed="false">Nearby</button>'+
 '<button type="button" id="omWide" aria-pressed="false">Expand</button>'+
 '<button type="button" id="omClose" aria-label="Close floor map">×</button></div>'+
 '<svg id="omPlot" role="img" aria-label="Your position and direction in Old Main" xmlns="http://www.w3.org/2000/svg">'+
 '<g id="omDrawing"></g><g id="omHereMark"><circle r="1.86" fill="#1260ee" fill-opacity=".14"/>'+
 '<path d="M0 -2.22L1.04 .98L0 .55L-1.04 .98Z" fill="#1061de" stroke="white" stroke-width=".28" stroke-linejoin="round"/></g></svg>'+
 '<div class="omKey"><span>▲ You</span><span>Door</span><span>Glass</span><small id="omSide"></small></div></div>'
 $('hud').append(section)
 omGuide.el=section
 // Keep a constant screen size for the arrow at every map zoom and panel width.
 new ResizeObserver(([entry])=>{
  omGuide.width=entry.contentRect.width;omGuide.last=''
 }).observe($('omPlot'))
 for(const type of ['pointerdown','mousedown','touchstart','wheel','dblclick','click'])section.addEventListener(type,e=>e.stopPropagation())
 $('omMapButton').onclick=$('omClose').onclick=omMapToggle
 $('omNear').onclick=()=>{omGuide.near=!omGuide.near;omMapUpdate()}
 $('omWide').onclick=()=>{omGuide.wide=!omGuide.wide;omMapUpdate()}
 for(const button of section.querySelectorAll('button'))button.addEventListener('click',()=>button.blur())
}
function omMapToggle(){
 omGuide.open=!omGuide.open
 if(!omGuide.open)omGuide.wide=false
 omMapUpdate()
}
function omMapUpdate(){
 const g=omGuide,k=omHere()
 if(!k){if(g.el&&!g.el.hidden){g.el.hidden=true;g.level=''}return}
 if(!g.el)omMapInit()
 if(g.el.hidden)g.el.hidden=false
 if(!g.open){
  if(! $('omMapSheet').hidden){
   $('omMapSheet').hidden=true;$('omMapButton').hidden=false
   $('omMapButton').setAttribute('aria-expanded','false');g.el.classList.remove('wide');g.key=''
  }
  return
 }
 const [x,z,h]=omLocal(),stairs=omUpperStairs(x,z,h)
 const level=k===2?'T':k===3?'U':stairs?.level||omLevelCode(omFloor(x,z,h))
 const tower=k>1,near=!tower&&g.near
 const status=stairs?(stairs.landing?'Landing':'Stairs'):''
 const key=level+Number(near)+Number(g.wide)+status
 if(key!==g.key){
  g.key=key;g.last=''
  $('omMapSheet').hidden=false;$('omMapButton').hidden=true
  $('omMapButton').setAttribute('aria-expanded','true')
  g.el.classList.toggle('wide',g.wide)
  $('omNear').hidden=tower
  $('omNear').setAttribute('aria-pressed',String(near))
  $('omNear').textContent=near?'Full floor':'Nearby'
  $('omWide').setAttribute('aria-pressed',String(g.wide))
  $('omWide').textContent=g.wide?'Shrink':'Expand'
  const a=data.foyer.maps[level]
  $('omLevel').textContent=stairs?'Floor '+stairs.span+' · '+status:
   ({'1':'Old Main · Floor 1','2':'Old Main · Floor 2','B':'Old Main · Basement','3':'Old Main · Floor 3','4':'Old Main · Floor 4','T':'Tower deck','U':'Belfry'})[level]
  $('omSide').textContent=tower?'Top is rear':'Lawn ↓'
  const small=!near&&!g.wide, scale=tower?.46:near?.74:small?1.36:1
  const line=(name,color,w)=>'<path fill="none" stroke-linejoin="round" stroke-linecap="round" stroke="'+color+'" stroke-width="'+w*scale+'" d="'+a[name]+'"/>'
  let drawing=line('stairs','#859caf',.084)+line('walls','#203e52',.133)+line('glass','#008d8e',.19)+line('doors','#d85820',.30)
  const size=tower?.65:small?1.53:near?.78:.98
  for(const [u,v,text] of a.labels){
   drawing+='<text x="'+u+'" y="'+(v+size*.32)+'" fill="#132f43" font-size="'+size+'" text-anchor="middle" font-weight="700" stroke="#f7f9fb" paint-order="stroke" stroke-width="'+size*.34+'">'+text+'</text>'
  }
  $('omDrawing').innerHTML=drawing
  if(!near)$('omPlot').setAttribute('viewBox',level==='T'?'-10 -3.28 20 11.76':level==='U'?'-4.82 -.24 9.64 5.68':'-38 -28 76 44.75')
 }
 g.level=level
 const X=x.toFixed(2),Z=z.toFixed(2),ang=Math.round((p.t-oldA+pi/2)*180/pi)
 const token=X+'/'+Z+'/'+ang
 if(token===g.last)return
 g.last=token
 if(near)$('omPlot').setAttribute('viewBox',[(x-14).toFixed(2),(z-8.24).toFixed(2),28,16.48].join(' '))
 const worldWidth=level==='T'?20:level==='U'?9.64:near?28:76
 const r=worldWidth*(g.wide?5.5:4.5)/(g.width||465)
 $('omHereMark').setAttribute('transform','translate('+X+' '+Z+') rotate('+ang+') scale('+r+')')
}
