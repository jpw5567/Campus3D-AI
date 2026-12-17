// The rendering pass owns lookIndex and applyLook(). The selector also
// reflects changes made by presets or the campus lighting menu.
let returnLight=4
function darkToggle(){
 if(time===5)time=returnLight
 else{ returnLight=time;time=5 }
 climate()
}
function syncLookUI(){
 const bar=$('lookToolbar')
 if(!bar)return
 for(const b of bar.children){
  const current=Number(b.dataset.look)===lookIndex
  b.setAttribute('aria-pressed',String(current))
 }
 const ao=$('lookAO')
 if(ao){
  ao.setAttribute('aria-checked',String(occlusionOn))
  ao.title='Ambient occlusion '+(occlusionOn?'on':'off')+' · Toggle with O · Hide controls with H'
 }
 const lighting=$('lookTime'), label=$('timeSelect').value||$('light').textContent
 if(!lighting)return
 lighting.querySelector('span').textContent=time===5?'Late night':label
 const dark=$('darkToggle')
 if(dark){
  dark.setAttribute('aria-pressed',String(time===5))
  dark.title=time===5?'Restore previous lighting (L)':'Dark mode · only five windows lit (L)'
 }
 lighting.dataset.phase=time>=4?'night':label==='Daylight'?'day':'low'
 lighting.title=label+' · Change time of day (T)'
 lighting.setAttribute('aria-label',lighting.title)
}

function initLookUI(){
 if($('lookToolbar'))return
 const names=['Natural','Cinema','Gouache','Cel']
 const bar=document.createElement('div')
 bar.id='lookToolbar'
 bar.setAttribute('role','group')
 bar.setAttribute('aria-label','Rendering style. Use left and right brackets to switch.')
 bar.setAttribute('aria-keyshortcuts','[ ]')
 // Small landscape symbols keep all four choices visible even in a side pane.
 const thumb='<svg viewBox="0 0 20 20" aria-hidden="true"><rect width="20" height="20" fill="var(--sky)"/><circle cx="13.5" cy="5.8" r="2.9" fill="var(--sun)"/><path d="M-1 8 3 5.5 12 12 21 8V21H-1Z" fill="var(--hill)"/><path d="M-1 17 5 14 11 13 19 9 21 10V21H-1Z" fill="var(--near)"/></svg>'
 names.forEach((name,i)=>{
  const b=document.createElement('button')
  b.type='button'
  b.dataset.look=String(i)
  b.setAttribute('aria-label',name)
  b.title=name+' · Use [ and ] to switch styles'
  b.innerHTML=thumb+'<span>'+name+'</span>'
  b.addEventListener('click',e=>{
   if(i!==lookIndex)applyLook(i)
   if(e.detail)$('view').focus({preventScroll:true})
  })
  bar.appendChild(b)
 })
 $('hud').appendChild(bar)
 const ao=document.createElement('button')
 ao.id='lookAO'
 ao.type='button'
 ao.setAttribute('role','switch')
 ao.setAttribute('aria-label','Ambient occlusion')
 ao.setAttribute('aria-keyshortcuts','O')
 ao.innerHTML='AO<i aria-hidden="true"></i>'
 ao.addEventListener('click',e=>{
  toggleOcclusion()
  if(e.detail)$('view').focus({preventScroll:true})
 })
 $('menuBtn').before(ao)
 const timeButton=document.createElement('button')
 timeButton.id='lookTime'
 timeButton.type='button'
 timeButton.setAttribute('aria-keyshortcuts','T')
 timeButton.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+
   '<g class="skyDay"><circle cx="12" cy="12" r="4.2"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></g>'+
   '<path class="skyLow" d="M2 16h20M6 20h12M7 16a5 5 0 0 1 10 0M12 4v3M4 8l2 2M18 10l2-2"/>'+
   '<path class="skyNight" d="M20.8 14.3A9.2 9.2 0 0 1 9.7 3.2a9 9 0 1 0 11.1 11.1Z"/></svg><span></span>'
 timeButton.addEventListener('click',e=>{
  $('light').click()
  if(e.detail)$('view').focus({preventScroll:true})
 })
 const dark=document.createElement('button')
 dark.id='darkToggle'
 dark.type='button'
 dark.setAttribute('aria-label','Dark mode')
 dark.setAttribute('aria-keyshortcuts','L')
 dark.innerHTML='<svg viewBox="0 0 18 18" width="15" height="15" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><rect x="2.5" y="2.5" width="13" height="13" rx="1.6"/><path d="M9 2v14M2 9h14M1 16.5h16"/><path fill="#f4b761" stroke="none" d="M3.3 9.8h4.9v4.9H3.3z"/></svg><span>Dark</span>'
 dark.onclick=()=>{darkToggle();$('view').focus()}
 $('menuBtn').before(timeButton,dark)
 // climate() updates the hidden original button for T, N, menu and preset changes.
 new MutationObserver(syncLookUI).observe($('light'),{childList:true,characterData:true,subtree:true})
 window.addEventListener('keydown',e=>{
  if(e.repeat||e.altKey||e.ctrlKey||e.metaKey||e.isComposing||!$('panel').hidden)return
  if(e.target.isContentEditable||/^(INPUT|SELECT|TEXTAREA)$/.test(e.target.tagName))return
  if(e.code==='KeyL'){e.preventDefault();darkToggle();return}
  if(e.code==='KeyO'){e.preventDefault();toggleOcclusion();return}
  const direction=e.code==='BracketLeft'||e.key==='['?-1:e.code==='BracketRight'||e.key===']'?1:0
  if(!direction)return
  e.preventDefault()
  applyLook((lookIndex+names.length+direction)%names.length)
 })
 syncLookUI()
}
