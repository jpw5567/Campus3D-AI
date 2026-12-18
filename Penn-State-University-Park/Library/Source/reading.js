// Pattee Library. X points away from the Mall. Z points toward Paterno.
// Desktop and web share geometry. Only the web shader supplies simulated light and surface patterns.
function buildReadingRoom(T,g){
 const env=new T.Scene(),shader=readingMaterial(T,g),units=new Map(),materials=new Map()
 const PI=Math.PI,Y=new T.Vector3(0,1,0),group=()=>new T.Group(),boxShape=new T.BoxGeometry(1,1,1)
 function B(hex,k=0){
    const key=hex+'|'+k
    if(!materials.has(key)){const m=new T.MeshBasicMaterial({color:'#'+hex.replace(/[!#]/g,'')});m.userData.k=k;materials.set(key,m)}
    return materials.get(key)
 }
 function put(parent,shape,x,y,z,color,k=0,theta=0){
    const mesh=new T.Mesh(shape,B(color,k));mesh.position.set(x,y,z);mesh.rotation.y=theta;parent.add(mesh);return mesh
 }
 function box(a,x,y,z,w,h,d,c,k=0,theta=0){
    const o=put(a,boxShape,x,y,z,c,k,theta);o.scale.set(w,h,d);return o
 }
 function cyl(a,x,y,z,r,h,c,k=0,n=12,top=r){
    return put(a,new T.CylinderGeometry(top,r,h,n),x,y,z,c,k)
 }
 // Collect a repeated assembly once. Use small batches for long rows to permit frustum culling.
 function unit(name,obj,poses=[[0,0,0,0]],size=0){
    if(!poses.length)return
    const p=[],co=[],nor=[],mat=[],idx=[]
    obj.updateMatrixWorld(true)
    const v=new T.Vector3(),n=new T.Matrix3()
    obj.traverse(mesh=>{
      if(!mesh.isMesh)return
      const geom=mesh.geometry,base=p.length/3,c=mesh.material.color,a=geom.attributes
      n.getNormalMatrix(mesh.matrixWorld)
      for(let i=0;i<a.position.count;i++){
        v.fromBufferAttribute(a.position,i).applyMatrix4(mesh.matrixWorld);p.push(v.x,v.y,v.z)
        v.fromBufferAttribute(a.normal,i).applyNormalMatrix(n);nor.push(v.x,v.y,v.z)
        co.push(c.r,c.g,c.b);mat.push(mesh.material.userData.k||0)
      }
      if(geom.index)for(const x of geom.index.array)idx.push(x+base)
      else for(let j=0;j<a.position.count;j++)idx.push(j+base)
    })
    if(!p.length)return
    const geom=new T.BufferGeometry()
    for(let [key,arr,count] of [['position',p,3],['normal',nor,3],['tone',co,3],['kind',mat,1]])geom.setAttribute(key,new T.Float32BufferAttribute(arr,count))
    geom.setIndex(idx);geom.computeBoundingSphere()
    units.set(name,{geom,poses})
    const mx=new T.Matrix4()
    for(let off=0;off<poses.length;off+=size||poses.length){
      let chunk=poses.slice(off,off+(size||poses.length))
      const inst=new T.InstancedMesh(geom,shader,chunk.length);inst.name=name
      chunk.forEach(([x,y,z,t],i)=>inst.setMatrixAt(i,mx.makeRotationY(t).setPosition(x,y,z)))
      inst.computeBoundingSphere();env.add(inst)
    }
 }
 const furniture={...readingFurniture(T,B),...readingLounge(T,B)}
 for(const [key,poses] of Object.entries(g.layout))unit(key,furniture[key],poses,key==='chair'?16:key==='table'?2:key==='lamp'?4:0)
 const shell=group(),decor=group(),roof=group(),cabinets=group(),endBooks=group(),frames=group()
 const cream='efe4cc',trim='fcf0d9',brass='bd9251',mahogany='50311f',walnut='39221a',ebony='261e19',rail='805431'
 const W=5.50,L=34.05,H=5.89
 // Face +Z in local coordinates. Inward normal = +X along the Mall wall.
 const face=(x,z,t=0,parent=shell)=>{const q=group();q.position.set(x,0,z);q.rotation.y=t;parent.add(q);return q}
 function wall(a,l,h,y0,y1,col=cream,d=.18,z=-.09,k=0){if(h-l>.001&&y1-y0>.001)box(a,(l+h)/2,(y0+y1)/2,z,h-l,y1-y0,d,col,k)}
 function vent(a,x,y,w,h,dark=false){
   box(a,x,y,.014,w+.065,h+.065,.036,trim)
   box(a,x,y,.04,w,h,.03,dark?'4a4237':'978c72')
   for(let j=1;j<12;j++)box(a,x,y-h*.5+h*j/12,.065,w,.012,.013,dark?'96836c':'d3c4a5')
   for(let j of [-1,1])box(a,x+w*j/6,y,.065,.016,h,.015,cream)
 }
 function windowBay(a,u,w,color,kind){
   const bottom=.684,top=4.849
   wall(a,u-w/2,u+w/2,0,bottom);wall(a,u-w/2,u+w/2,top,H)
   const high=top-bottom,mid=(top+bottom)/2
   for(let j of [-1,1])box(a,u+j*w*.5,mid,-.088,.048,high,.285,trim)
   box(a,u,mid,-.224,w,high,.03,color,kind)
   for(let j=0;j<=4;j++)box(a,u-w*.5+j*w/4,mid,-.148,j%4?.046:.088,high,.094,ebony,6)
   for(let j=0;j<=6;j++)box(a,u,bottom+j*high/6,-.14,w,j%6?.046:.084,.087,ebony,6)
   box(a,u,.33,.124,w+.12,.66,.303,mahogany,1);box(a,u,.676,.045,w+.21,.077,.56,rail,1)
   for(let j=-1;j<=1;j++){
     box(a,u+j*w/3,.344,.281,w*.295,.405,.023,'281e18',6)
     for(let t=0;t<11;t++)box(a,u+j*w/3-w*.132+t*w*.0264,.337,.297,.011,.387,.012,'563922',2)
   }
 }
 let seed=3693;const random=()=>((seed=seed*16807%2147483647)/2147483647)
 const books=['753233','35495b','5b6946','384632','633726','395968','95462e','392723','383939','613b45','25463e','274567','604939']
 // One editable row of bound volumes, repeated in sections. Different widths and heights by set.
 const cases=[]
 function bookBay(){
 const shelf=group()
 box(shelf,0,1.317,0,.872,2.49,.072,'211613',6)
 for(let r=0;r<5;r++){
    const y=.16+r*.421
    box(shelf,0,y,.155,.883,.041,.407,'68432b',1)
    let x=-.417
    while(x<.385){
       const ht=.243+.118*random(),color=books[Math.floor(random()*books.length)],w=.036+random()*.035,cnt=2+Math.floor(random()*7)
       for(let i=0;i<cnt&&x+w<.427;i++){
          const h=ht+random()*.013,cx=x+w*.5,d=.298+random()*.04
          box(shelf,cx,y+.022+h*.5,d-.119,w-.003,h,.238,color,12)
          box(shelf,cx,y+.065,d+.002,w*.83,.043,.004,'c2b9a5')
          box(shelf,cx,y+h-.028,d+.002,w*.75,.007,.004,'d2ab69',2)
          x+=w
       }
       if(x+w>=.426)break
    }
 }
 box(shelf,-.431,1.14,.148,.031,2.26,.405,mahogany,1)
 return shelf
 }
 function caseRun(a,l,r,solid=false){
    const w=r-l
    if(w<=.08)return
    const x=(l+r)*.5
    box(a,x,1.251,.01,w,2.50,.09,walnut,6)
    for(const [y,h,d,c] of [[.078,.156,.432,walnut],[2.26,.098,.437,rail],[2.454,.312,.372,mahogany],[2.639,.068,.419,rail],[2.694,.05,.477,walnut]])box(a,x,y,d*.5,w,h,d,c,1)
    const count=solid?0:Math.floor((w-.12)/.874)
    if(count){
       for(let i=0;i<count;i++){
          const v=new T.Vector3(x+(i-(count-1)/2)*.874,0,.054).applyAxisAngle(Y,a.rotation.y).add(a.position)
          cases.push([v.x,0,v.z,a.rotation.y])
       }
    }
    const pad=(w-.874*count)*.5
    if(count)for(const j of [-1,1])box(a,x+j*(w-pad)/2,1.22,.199,pad,2.134,.368,mahogany,1)
    else{box(a,x,1.16,.146,w,2.19,.322,mahogany,1)
        const n=Math.ceil(w/1.05)
        for(let j=0;j<n;j++){box(a,l+(j+.5)*w/n,1.21,.32,w/n-.108,1.829,.058,rail,1);box(a,l+(j+.5)*w/n,1.21,.358,w/n-.143,1.778,.026,mahogany,1)}
    }
    for(const j of [-1,1]){
      box(a,x+j*(w-.096)*.5,1.289,.225,.111,2.543,.46,mahogany,1)
      box(a,x+j*(w-.096)*.5,2.277,.23,.162,.076,.5,rail,1)
      for(const side of [-1,1])box(a,x+j*(w-.096)*.5+side*.033,1.237,.463,.009,1.95,.012,rail,1)
    }
 }
 function door(a,x,w,open=false){
    const h=2.54
    wall(a,x-w/2,x+w/2,h,H)
    for(const s of [-1,1]){
       box(a,x+s*(w*.5+.083),1.34,.124,.16,2.68,.263,walnut,1)
       if(open)continue
       const xc=x+s*w*.25
       box(a,xc,1.23,-.016,w*.5-.014,2.46,.079,'e4d9bd',1)
       box(a,xc,.457,.028,w*.5-.2,.6,.025,'c8bba3',0)
       for(let k of [-1,1])for(let i=0;i<3;i++)box(a,xc+w*.097*k,1.105+i*.486,.03,w*.161,.449,.03,'474541',9)
       box(a,x+s*.088,1.2,.061,.08,.36,.024,'805f35',2)
       cyl(a,x+s*.088,1.2,.116,.018,.26,brass,2)
       for(const j of [-1,1])box(a,x+s*.088,1.2+j*.12,.086,.035,.035,.08,brass,2)
    }
    box(a,x,2.616,.119,w+.45,.162,.42,mahogany,1)
    box(a,x,2.492,.126,w+.18,.095,.298,trim)
 }
 box(shell,0,-.073,0,11.02,.146,2*L,'908576',7)
 box(roof,0,H+.08,0,11.04,.16,2*L,'fffdf5',0)
 const ceilingBand=(a,len,thick=true)=>{
    box(a,0,5.245,.012,len,.302,.03,'c08944',10)
    for(const [y,h,d,c] of [[5.46,.102,.094,trim],[5.562,.084,.23,'eadcc0'],[5.642,.078,.329,trim],[5.788,.215,.625,cream],[5.819,.107,.661,brass]])box(a,0,y,d*.5,len,h,d,c)
 }
 for(let side of [-1,1]){
    const a=face(side*W,0,-side*PI/2)
    const events=(side<0?g.fixed.mall:g.fixed.inner).map(z=>[z*side,1.83,'w'])
    if(side<0)for(const z of g.fixed.sideDoors)events.push([z*side,1.48,'d'])
    else events.push([0,2.36,'p'])
    events.sort((a,b)=>a[0]-b[0]);let prev=-L
    for(const [u,w,type] of events.concat([[L,0,'end']])){
       const edge=u-w/2,q=(prev+edge)/2
       wall(a,prev,edge,0,H)
       let start=prev+.034,end=edge-.034
       if(side===1&&q< -24&&q> -28){
          caseRun(a,start,q-.581);caseRun(a,q+.581,end)
          box(a,q,1.23,.077,1.16,2.46,.155,'3a281c',1)
          box(a,q,1.25,.168,.971,2.29,.037,'55402e',1)
          box(a,q,1.18,.216,.704,.05,.072,'bfab85',2)
          box(a,q,2.496,.188,1.21,.12,.374,walnut,1)
          box(a,q,2.60,.41,.393,.14,.08,'197150',11)
       }else caseRun(a,start,end,Math.abs(q)<10.4)
       if(side===-1&&Math.abs(q)>12&&Math.abs(q)<28)vent(a,q,4.31,.446,.402,true)
       if(type==='w')windowBay(a,u,w,side===-1?'fff5ce':'5f6874',side===-1?8:9)
       else if(type!=='end')door(a,u,w,type==='p')
       prev=u+w/2
    }
    ceilingBand(a,2*L)
    for(let s of [-1,1]){
       for(let j of [-.37,.37]){
          vent(a,side*s*31.96+j,3.7,.594,.65)
          if(side<0)vent(a,side*s*10.58+j,4.058,.677,.621,true)
       }
    }
 }
 for(const s of [-1,1]){
    const a=face(0,s*L,s===-1?0:PI)
    const hw=.959
    if(s<0)windowBay(a,0,hw*2,'fffaed',13)
    else {wall(a,-hw,hw,0,H);caseRun(a,-hw,hw,true)}
    for(let j of [-1,1]){
       let lo=j<0?-W:hw,hi=j<0?-hw:W;wall(a,lo,hi,0,H)
       caseRun(a,lo+.045,hi-.045)
    }
    ceilingBand(a,11)
 }
 for(let z of g.fixed.piers){
    box(roof,0,5.435,z,11,.889,1.06,cream)
    for(const j of [-1,1]){
       box(roof,0,5.245,z+j*.541,10.96,.302,.024,'bc8643',10)
       box(roof,0,5.49,z+j*.586,11,.131,.141,trim)
       box(roof,0,5.746,z+j*.625,11,.14,.275,'ceb27b')
       const u=3.89*j
       box(decor,u,2.51,z,.928,5.02,.947,cream)
       for(let k of [-1,1])for(let f of [-1,1]){
          for(let i=0;i<3;i++)cyl(decor,u+k*(.386+i*.035),2.53,z+f*.472,.017,4.827,i===1?'cfbd9e':'f3e6ce',0,7)
       }
       box(decor,u,.123,z,1.021,.246,1.049,'d7c8ad');box(decor,u,.27,z,1.018,.053,1.05,trim)
       box(decor,u,4.913,z,1.025,.183,1.068,trim)
    }
 }
 const pendant=group(),hangers=[]
 cyl(pendant,0,5.847,0,.122,.066,'976c39',2)
 cyl(pendant,0,5.173,0,.012,1.33,'7b664f',2,8)
 cyl(pendant,0,4.536,0,.044,.146,'978474',2)
 cyl(pendant,0,4.439,0,.374,.061,ebony,2,36)
 for(let j=0;j<3;j++)cyl(pendant,0,4.413+j*.02,0,.378,.008,'967753',2,36)
 const bowl=put(pendant,new T.SphereGeometry(.356,32,10,0,2*PI,PI/2,PI/2),0,4.414,0,'fffcec',4)
 bowl.scale.y=.714
 for(const s of [-1,1]){
   for(let d of [6.33,12.15,18.06,24.01,29.96]){
      for(let side of [-1,1])hangers.push([side*3.01,0,s*d,0])
   }
   for(let z of [3.29,15.06,21.04,27.02,32.46]){
      box(roof,0,5.781,s*z,10.26,.225,.41,cream)
      for(let d of [-1,1])box(roof,0,5.809,s*z+d*.222,9.751,.113,.037,'d2a15f')
   }
 }
 unit('Bowl pendants',pendant,hangers)
 for(let j=0;j<3;j++)unit('Book bays '+(j+1),bookBay(),cases.filter((p,i)=>i%3===j),6)
 unit('Library joinery and windows',shell)
 unit('Fluted piers',decor)
 unit('Coffered ceiling',roof)
 // First floor, ground and passages use the shared metric room format.
 const parts=[group(),group(),group(),group()]
 for(const [x,z,y,w,d,h,c] of g.boxes){
    const k=c[0]==='!'?4:0
    box(parts[y< -4.87?0:y<-.16?1:2],x,y,z,w,h,d,c,k)
 }
 for(const [x,z,y,X,Z,C,r,c,n] of g.rods){
    const v=new T.Vector3(X-x,C-y,Z-z)
    const ob=cyl(parts[3],(x+X)*.5,(y+C)*.5,(z+Z)*.5,r,v.length(),c,c[0]==='!'?4:0,n)
    ob.quaternion.setFromUnitVectors(Y,v.normalize())
 }
 parts.forEach((ob,i)=>unit(['Ground floor','Main floor','Upper landing','Rails and fittings'][i],ob))
 for(let [x,z,y,w,h,tx,fg,bg,a] of g.signs){
    if(tx==='~waves~')tx='PATERNO'
    const cn=document.createElement('canvas');cn.width=768;cn.height=Math.max(42,Math.min(680,Math.round(h/w*768)))
    const ctx=cn.getContext('2d');ctx.fillStyle='#'+bg;ctx.fillRect(0,0,cn.width,cn.height)
    ctx.fillStyle='#'+fg;ctx.font='600 '+cn.height*.585+'px Segoe UI, Arial';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(tx,384,cn.height*.47,730)
    const tex=new T.CanvasTexture(cn);tex.colorSpace=T.SRGBColorSpace
    const ob=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:tex,side:T.DoubleSide}));ob.position.set(x,y,z);ob.rotation.y=a;env.add(ob)
 }
 env.background=new T.Color('#d4d9de')
 // The solid floor hides the reading hall from the lower stories.
 // Keep the staircase and structural shell visible around each landing.
 env.userData.checkLevel=(feet,x,z)=>{
   for(const o of env.children)if(o.isInstancedMesh){
      if(o.name==='Ground floor')o.visible=feet< -2.4
      else if(o.name==='Main floor'||o.name==='Upper landing'||o.name==='Rails and fittings')o.visible=true
      else o.visible=feet> -1.7&&x<19
   }
 }
 window.readingExport=()=>({groups:Array.from(units,([name,{geom,poses}])=>({name,poses,p:Array.from(geom.attributes.position.array),c:Array.from(geom.attributes.tone.array),f:Array.from(geom.index.array)}))})
 return {env,shader}
}
