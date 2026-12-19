// Shared mesh, camera, sun direction and vertex visibility in all four looks.
const lookParams=new URLSearchParams(location.search)
let lookIndex=clamp(parseInt(lookParams.get('look'))||0,0,3), occlusionOn=lookParams.get('ao')!=='off'
if(lookParams.has('time'))time=clamp(parseInt(lookParams.get('time'))||0,0,5)
const lookFX={rcKind:{value:0},rcNight:{value:0},rcDark:{value:0},rcAO:{value:1},rcDay:{value:1},
 rcQuarry:{value:null},rcWeather:{value:0},rcSun:{value:new T.Vector3()},rcStone:{value:null},rcPaint:{value:null},rcSlate:{value:null},
 rcPalette:{value:Array.from({length:17},()=>new T.Color())}}
function finishKind(label){
 if(label==='Access • Ivory guard')return 15
 if(label==='South • Glazing')return 4
 if(label==='South • Painted sash')return 15
 if(label==='South • Glazing bars')return 16
 if(label==='South • Cut stone')return 0
 if(label==='South • Pale sill')return 5
 if(/Fanlight glass/.test(label))return 4
 if(/Rear • Brick arch/.test(label))return 13
 if(/Rear • Pilasters/.test(label))return 5
 if(/Inscription/.test(label))return 27
 if(/Clock stage/.test(label))return 28
 if(/ventilation/.test(label))return 29
 if(/Stone drum/.test(label))return 9
 if(/Roman hours|zodiac|Cast terminal|Polar axis|Shaft collars|Bowed pulls|hinge barrels/.test(label))return 7
 if(/Armillary|Turtle|Pedestal/.test(label))return 6
 if(/Frosted/.test(label))return 10
 if(/Handrails|Lanterns/.test(label))return 3
 if(/Panelled|Rebated/.test(label))return 11
 if(/Cast clock/.test(label))return 24
 if(/Masonry|cores|Retaining walls|Parapets/.test(label))return 0
 if(/Recessed arcades/.test(label))return 26
 if(/hips/.test(label))return 2
 if(/Flues/.test(label))return 23
 if(/windows|dormers/.test(label))return 20
 if(/Double doors/.test(label))return 21
 if(/Treads|Landing|stringers/.test(label))return 9
 if(/Tower/.test(label))return 12
 if(/Columns|Entablature|tablet|Soffit/.test(label))return 5
 return 1
}
function finishFace(k,a,b,c){
 if(k<20)return k
 const dx=max(a[0],b[0],c[0])-min(a[0],b[0],c[0]),dy=max(a[1],b[1],c[1])-min(a[1],b[1],c[1]),dz=max(a[2],b[2],c[2])-min(a[2],b[2],c[2])
 const x=(a[0]+b[0]+c[0])/3,y=(a[1]+b[1]+c[1])/3,z=(a[2]+b[2]+c[2])/3
 if(k===20){
  if(z>17.60&&max(dx,dy)>2.6&&min(dx,dy)>.2)return 2
  return [1.449,2.362,1.852,2.172].some(h=>abs(dz-h)<.001)&&max(dx,dy)>.45&&min(dx,dy)<.06?4:1
 }
 if(k===27){
  // The stone plaque, cast characters, and the small engraved inscription
  // occupy separate depths on the entablature.
  if(abs(x)<3.4&&z<15.31&&max(a[1],b[1],c[1])<22.11)return 5
  return z>16?8:14
 }
 if(k===28){
  const u=max(abs(x),abs(y-7.46)),w=min(abs(x),abs(y-7.46))
  return z>=23.76&&z<26.29&&u<3.274&&w<.77?3:12
 }
 if(k===29)return min(a[1],b[1],c[1])>=21.394&&max(a[1],b[1],c[1])<=21.457?3:0
 if(k===21)return 1
 if(k===23)return abs(x)>22&&abs(x)<25&&y<11&&y>8||abs(x)<7.4&&y< -13&&y> -16?13:3
 if(k===24)return max(abs(x),abs(y-7.46))<=3.703?3:1
 if(k===26){
  // Guard rail and balusters sit inside the reveal. Classifying by
  // centroid height alone would split the two faces of a single ashlar.
  const u=abs(x)
  const rail=min(a[2],b[2],c[2])>6.55&&max(a[2],b[2],c[2])<7.4&&
   ((y< -20.9&&min(u,abs(u-4.36))<.902)||(abs(y+1.1)<.45&&abs(u-16.475)<.902)||min(abs(u-12.60),abs(u-15.93),abs(u-19.21),abs(u-22.45),abs(u-30.15))<.902)
  return rail?1:0
 }
 return 1
}
function finishFacade(m){
 m.color.set(0xffffff)
 lookFX.rcQuarry.value=quarryMap()
 const rough=prng(9885)
 lookFX.rcPaint.value=fabric(512,(g,n)=>{
  g.fillStyle='#bcbcbc';g.fillRect(0,0,n,n)
  for(let j=0;j<11200;j++){
   const w=j<600?33:j<4400?12:3,x=rough()*n,y=rough()*n
   coat(g,105+149*rough(),.32)
   leafShape(g,x,y,w*rough()+1,w*(.08+.38*rough()),-.45+rough()*.43)
  }
 })
 m.onBeforeCompile=s=>{
  Object.assign(s.uniforms,lookFX)
  const bridge='varying float vRC,vAsh,vOccupied; varying vec3 vSite; varying vec3 vTone;\n'
  s.vertexShader='attribute float surfaceKey,stoneSeed; uniform vec3 rcPalette[17];'+bridge+s.vertexShader.replace('#include <begin_vertex>',`
    #include <begin_vertex>
    vOccupied=step(32.,surfaceKey);
    vRC=surfaceKey-32.*vOccupied;vAsh=stoneSeed;
    vTone=rcPalette[int(vRC+.05)];
    vec3 pLocal=position-vec3(179.96,${oldBase.toFixed(6)},166.44);
    vSite=vec3(dot(pLocal.xz,vec2(${cos(oldA).toFixed(8)},${sin(oldA).toFixed(8)})),dot(pLocal.xz,vec2(${(-sin(oldA)).toFixed(8)},${cos(oldA).toFixed(8)})),pLocal.y);
  `)
  s.fragmentShader=bridge+`uniform float rcKind,rcNight,rcAO,rcDay,rcDark; uniform vec3 rcSun;
    uniform sampler2D rcStone,rcSlate,rcPaint,rcQuarry;
    uniform float rcWeather;
    // Soft near-field contribution of one frosted pendant globe.
    float pendant(vec3 offset,vec3 n){
      float d2=dot(offset,offset);
      float incidence=max(0.,dot(offset,n)*inversesqrt(d2+.005));
      return (1.-smoothstep(8.,36.,d2))*(.14+.86*incidence)*1.09/(.56+d2);
    }
    float mark(vec2 p){
      vec3 v=fract(p.xyx*vec3(.1031,.103,.0973));v+=dot(v,v.yzx+33.33);
      return fract((v.x+v.y)*v.z);
    }
    float rcLum(vec3 c){return dot(c,vec3(.224,.694,.082));}
    `+s.fragmentShader.replace('#include <color_fragment>',`
      #include <color_fragment>
      float visibility=mix(1.,max(.19,diffuseColor.r),rcAO);
      diffuseColor.rgb=vec3(1.);
    `).replace('#include <opaque_fragment>',`
      bool film=rcKind>.5&&rcKind<1.5;
      bool brush=rcKind>1.5&&rcKind<2.5;
      bool cel=rcKind>2.5;
      vec3 p=vSite;
      vec3 nw=inverseTransformDirection(normal,viewMatrix);
      vec3 eye=inverseTransformDirection(normalize(vViewPosition),viewMatrix);
      vec3 ref=reflect(-eye,nw);
      float facing=abs(dot(eye,nw));
      // Project along the dominant local direction. The diagonal tower
      // piers need a proper tangent to avoid streaks along the bevels.
      vec2 lawnN=vec2(dot(nw.xz,vec2(.71477,-.69936)),dot(nw.xz,vec2(.69936,.71477)));
      vec2 wall=vec2(abs(lawnN.y)>.47?p.x:p.y,p.z);
      vec2 tc=wall+vec2(p.z*.13,p.x*.46-p.y*.37);
      float grain=texture2D(rcPaint,tc*.41).r-.417;
      float patina=texture2D(rcPaint,tc*1.7).r-.417;
      float grit=texture2D(rcPaint,tc*5.6).r-.417;
      vec3 base=vTone;
      // The UVs remain in site coordinates so the grain stays fixed during movement.
      vec2 plane=abs(nw.y)>.75?p.xy:wall;
      vec4 bed=texture2D(rcQuarry,plane*vec2(.16,.35)+p.z*.012)-.5;
      vec4 fleck=texture2D(rcQuarry,plane*vec2(.72,1.09))-.5;
      float leak=texture2D(rcQuarry,plane*vec2(.46,.047)+.36).r-.5;
      float wear=(.5-bed.r)*.36+(.5-leak)*.64;
      float darken=.5+.5*(1.-visibility);
      float wet=smoothstep(1.5,2.5,rcWeather)*(1.-smoothstep(3.0,4.,rcWeather));
      float dCamera=length(vViewPosition);
      float blade=1.-smoothstep(55.,190.,dCamera);
      float key=rcLum(reflectedLight.directDiffuse);
      vec3 shade=reflectedLight.indirectDiffuse;
      vec3 beam=reflectedLight.directDiffuse;
      float aa=clamp(visibility,0.0,1.0);
      float rim=pow(1.-clamp(facing,0.,1.),3.);
      vec3 shine=vec3(0.);
      float matID=floor(vRC+.5);
      if(matID==0.||matID==13.){
        vec2 tile=matID==0.?wall/5.18:wall*vec2(.75,1.12);
        float stones=texture2D(rcStone,tile).r;
        // Use the coursing of the modeled ashlars exactly once.
        bool dressed=p.z>2.425&&p.z<14.87&&
          ((abs(p.y-16.)<.156&&abs(p.x)<24.34)||abs(p.y-20.)<.156||
           (abs(abs(p.x)-24.3)<.06&&p.y>16.&&p.y<20.));
        bool retaining=p.z<3.41&&(abs(p.y-21.6)<.06||abs(p.y-25.)<.06);
        float piece=dressed||retaining?vAsh-.5:0.;
        float relief=bed.b*.43+bed.g*.26+bed.a*.34+fleck.r*.24+fleck.a*.23;
        float mineral=bed.r*.34+fleck.b*.29+fleck.g*.18+grain*.14;
        float stoneTone=dressed||retaining?1.+piece*.422:clamp(.365+stones*1.04,.51,1.36);
        if(matID==13.)stoneTone=.34+stones*.99;
        float shadeLine=exp(-max(0.,14.8-p.z)*2.2)*step(p.z,14.8);
        float damp=exp(-abs(p.z-.23)*1.9)+.58*exp(-abs(p.z-2.44)*3.8);
        float aging=wear*(.33*shadeLine+.39*damp+.085)*darken;
        float finish=stoneTone+.52*mineral+.57*relief*blade-aging-.105*wet;
        if(cel)finish=mix(.74,1.16,step(.94,finish));
        base*=clamp(finish,.32,1.58);
        base+=vec3(.044,.009,-.047)*(bed.r+1.25*piece+fleck.b*.39);
      }else if(matID==2.){
        // Slate in staggered courses, projected along each roof ridge.
        vec3 localN=vec3(dot(nw.xz,vec2(.71477,-.69936)),dot(nw.xz,vec2(.69936,.71477)),nw.y);
        vec2 roof=vec2(abs(localN.y)>abs(localN.x)?p.x:p.y,p.z*1.56);
        vec2 uv=roof*vec2(3.3,4.55);
        uv.x+=mod(floor(uv.y),2.)*.5;
        vec2 cell=fract(uv);
        float grad=1.-smoothstep(.09,.73,fwidth(uv.y));
        float edgeTone=1.-.31*(1.-smoothstep(.01,.106,cell.y))-.19*(1.-smoothstep(0.,.078,cell.x));
        float weathering=texture2D(rcSlate,roof*.115).r-.56;
        base*=mix(.92,(.76+.44*mark(floor(uv)))*edgeTone,grad)+.50*bed.r+.29*fleck.r+.32*weathering;
        base+=vec3(.028,.032,.037)*max(0.,ref.y);
      }else if(matID==5.||matID==12.||matID==9.){
        float steep=smoothstep(.23,.84,abs(nw.y));
        float runoff=wear*(.54-visibility*.35)*(.45+.5*steep);
        float toe=exp(-abs(p.z-2.61)*1.86);
        float ledge=exp(-abs(p.z-14.3)*2.4)+exp(-abs(p.z-16.11)*2.1)+exp(-abs(p.z-21.42)*1.83);
        float form=bed.r*.17+bed.b*.12+fleck.b*.135+bed.g*.031+fleck.a*.088+leak*.062;
        base*=clamp(1.04+form-runoff-.23*wear*(toe+ledge)-.16*wet,.48,1.4);
        base+=vec3(.054,.02,-.025)*bed.r;
        if(matID==5.&&p.z>2.8&&p.z<13.94){
          float seam=abs(fract((p.z-2.76)*.854)-.5);
          base*=1.-.11*(1.-smoothstep(0.,.009,seam))*(1.-smoothstep(.018,.065,fwidth(p.z)));
        }
      }else if(matID==6.||matID==7.||matID==3.){
        bool gold=matID==7.;
        float rough=clamp(.42+grain*.47+.16*grit,0.,1.);
        float skyV=smoothstep(-.35,.75,ref.y);
        float band=exp(-abs(ref.y-.4)*9.);
        float spark=pow(max(0.,dot(rcSun,ref)),gold?45.:20.);
        vec3 metalTint=gold?vec3(1.,.64,.24):matID==3.?vec3(.39,.47,.5):vec3(.41,.82,.71);
        if(matID==6.&&!cel){
          base=mix(base,vec3(.035,.08,.06),clamp(.23-grain*1.8-patina*.67,0.,.73));
          base+=vec3(.035,.136,.118)*(grit+fleck.b*.62+bed.r*.64);
        }
        float f=.09+skyV*.24+band*.42+rim*.24+spark*1.25;
        if(gold)f+=.29*pow(max(0.,dot(normalize(vec3(.3,.91,.51)),ref)),6.);
        if(cel)f=floor(f*3.)/3.;
        shine=metalTint*f*mix(.12,1.,rcDay)*(.76+.23*rough)*mix(.56,1.05,smoothstep(.0,.19,key))*aa;
        if(!cel)base*=.91+.64*patina+.27*grit;
      }else if(matID==4.){
        // Reflected sky and an irregular canopy sit over dark glazing.
        // A room shares one seed, including its floor's overall brightness.
        float az=atan(ref.x,ref.z);
        vec2 env=vec2(az*.62,ref.y*.93);
        vec4 leaves=texture2D(rcQuarry,env*2.7)-.5;
        float skyline=.037+.044*sin(az*19.)+.026*sin(az*36.)+.096*leaves.r+.024*leaves.g;
        float height=ref.y+.014*(vAsh-.5)+.002*bed.b;
        float outside=smoothstep(skyline-.008,skyline+.019,height);
        float cloud=smoothstep(.065,.32,texture2D(rcQuarry,env*vec2(.32,.74)).r-.5);
        vec3 skyGlass=mix(vec3(.094,.153,.203),vec3(.055,.119,.203),smoothstep(.08,.69,height));
        skyGlass+=cloud*vec3(.093,.087,.076);
        vec3 canopy=vec3(.019,.038,.032)*(.69+leaves.r+.71*leaves.g);
        float shadeCloth=.012+.014*smoothstep(.4,.7,vAsh);
        float blind=step(.77,vAsh)*smoothstep(.11,.14,fract((p.z+.06)*.215));
        float slat=.5+.5*cos(p.z*86.);

        vec3 behind=vec3(.63,.79,.8)*shadeCloth+vec3(.052,.047,.039)*blind*(.74+.26*slat);
        float shineAmount=mix(.29,.55,vAsh)+.50*rim;
        shine=(mix(canopy,skyGlass,outside)*shineAmount+behind+vec3(.13)*rim)*(.08+.92*rcDay)*(.47+.53*aa);
        if(cel)shine=floor(shine*18.)/18.;
        base*=.056;
        float lit=mix(step(.49,vAsh),vOccupied*.89,rcDark);
        float interior=.66+.27*vAsh+.059*bed.r+.028*slat;
        shine*=1.-.65*rcDark;
        shine+=mix(vec3(1.,.52,.194),vec3(.91,.76,.57),smoothstep(.58,.975,vAsh))*
          rcNight*lit*(.37+.4*aa)*interior;
      }else if(matID==10.){
        shine=vec3(1.,.62,.24)*(.09+2.8*rcNight);
      }else if(!cel)base*=1.+.14*grain+.074*grit;
      // At a long view the glazing bars are narrower than one screen pixel.
      // Limit their peak contrast with the glass as their coverage drops.
      if(matID==16.)base*=1.-.24*smoothstep(15.,43.,length(vViewPosition));
      if(matID==15.){
        // Broad white casing remains distinct from the slimmer glazing bars.
        base*=1.04+.075*grain;
        shade+=vec3(.087,.099,.118)*rcDay;
      }
      if(matID==11.||matID==1.){
        // Fine enamel and shallow dirt along the bottoms of painted doors.
        float enamel=texture2D(rcQuarry,plane*vec2(2.,.36)).b-.5;
        base*=1.+.10*enamel+.061*fleck.g-.24*wear*exp(-abs(p.z-2.412)*4.1);
      }
      // Cool open shade, with warmer ground bounce under the portico.
      float shelter=(1.-smoothstep(10.86,12.63,abs(p.x)))*smoothstep(13.5,16.,p.y)*
        (1.-smoothstep(19.4,21.34,p.y))*(1.-smoothstep(13.68,14.71,p.z))*smoothstep(1.8,3.,p.z);
      float highSun=rcDay*step(rcWeather,.5);
      float reflectedLightLevel=.035*max(0.,.5-nw.y)*rcDay;
      shade*=1.-shelter*.49*rcDay;
      shade+=vec3(1.,.834,.62)*reflectedLightLevel;
      vec3 lighting=shade*aa+beam*mix(1.,aa,.21);
      if(matID==1.||matID==11.||matID==14.||wet>.5){
        float glint=pow(max(.0,dot(ref,rcSun)),matID==14.?34.:62.);
        shine+=vec3(1.,.934,.79)*(.18*glint+.019*rim)*smoothstep(.01,.26,key)*highSun;
      }
      if(cel){
        float sunBand=.31*step(.10,key)+.41*step(.43,key);
        lighting=vec3(.34,.41,.62)*mix(.3,1.,rcDay)*(.78+.22*step(.66,aa))+vec3(1.13,1.,.82)*sunBand;
        lighting*=mix(.29,1.,smoothstep(.04,.17,facing));
      }
      if(brush){
        float brushwork=.32*grain+.20*patina+.092*grit;
        vec3 band=beam/(key+.0001)*(.16*smoothstep(.02,.15,key+brushwork)+.33*smoothstep(.22,.44,key+brushwork)+.21*smoothstep(.49,.69,key+brushwork));
        lighting=shade*(.16+.84*aa)+mix(beam,band,.82)*(.47+.53*aa);
        lighting*=1.+brushwork;
      }
      if(rcNight>.001){
        // Two wall lanterns plus reflected light under the front cornice.
        vec3 N=vec3(lawnN,nw.y);
        float lamps=pendant(vec3(-1.595,16.415,5.14)-p,N)+pendant(vec3(1.595,16.415,5.14)-p,N);
        // Treat the seven small lenses as one soft source at a distance.
        // Limit the spill to the covered porch, including the back wall.
        if(abs(p.x)<12. && p.y>15.6 && p.y<22.2 && p.z<14.34 && p.z>2.37){
          vec3 delta=vec3(clamp(p.x,-8.94,8.94),21.03,14.29)-p;
          float st=dot(delta,delta);
          float rim=(1.-smoothstep(10.,12.,abs(p.x)))*(1.-smoothstep(21.46,22.2,p.y));
          float bounce=.26+.74*max(0.,dot(N,delta)*inversesqrt(st+.018));
          lamps+=rim*bounce*mix(.69,.29,rcDark)*(.24+.76/(1.+.047*st));
        }
        vec3 above=p-vec3(0.,7.46,27.115);
        float tower=(1.-smoothstep(4.1,6.45,length(above.xy)))*smoothstep(17.,22.5,p.z);
        float attenuation=1./(1.+.0055*above.z*above.z);
        float profile=.46+.54*max(0.,dot(N,normalize(vec3(-.39,.81,-.62))));
        float wash=tower*attenuation*profile*mix(.52,.294,rcDark);
        lighting+=rcNight*aa*(vec3(1.,.62,.3)*lamps+vec3(1.,.777,.49)*wash);
      }
      vec3 colour = max(vec3(.0001),base*lighting+shine);
      if(rcKind<.5){
        // A gentle shoulder keeps direct light on the pale cornice readable.
        vec3 excessive=max(colour-.78,vec3(0.));
        colour=min(colour,vec3(.78))+excessive/(1.+4.45*excessive);
        colour*=mix(vec3(.919,.958,1.014),vec3(1.01,1.,.998),smoothstep(.04,.41,rcLum(colour)));
      }
      if(film){
        float lum=rcLum(colour);
        colour=pow(colour,vec3(1.105))*1.12;
        colour+=vec3(.007,.021,.031)*(1.-smoothstep(.02,.28,lum));
        colour=colour/(1.+colour*.39);
      }
      if(brush)colour=mix(colour,vec3(.84,.47,.38),.06*rcDay)+vec3(.017,.008,.026);
      outgoingLight=colour;
      #include <opaque_fragment>
    `)
 }
 m.customProgramCacheKey=()=> 'retrocartOldMain4'
}
const finishPalettes=[
 'b7ae9e f4f4e9 626e74 252831 2b4657 e5decf 3e7869 af7437 8f826e b9b9b3 f7e7bb eae8d9 cfc7b2 90503e 392d24 fffdf5 b8b5ab',
 'ac9780 efe8d4 495761 2b272a 235563 e1d4bd 347a6f e9a03f 3d716c a99b85 f6d594 f6edda cdb998 814c37 402e22 fffdf5 b8b5ab',
 'c39279 ffefdb 636183 4d3e56 47578d fde8c9 509a99 ec9942 597288 d0a99a fce28c fff2d5 e8bca6 b05847 402e22 fffdf5 b8b5ab',
 'dfb382 fffcef 4c74ae 303659 416ac4 fff5d7 1caba5 f99827 3c9188 bcbac9 ffd95d fff5dc f6dbb5 af4731 402e22 fffdf5 b8b5ab'
]
function toggleOcclusion(){
 occlusionOn=!occlusionOn;lookFX.rcAO.value=occlusionOn?1:0;syncLookUI()
}
function syncLookLighting(){
 const id=lookIndex, bank=[0,0,1,2][id]
 applyMaterials(bank)
 syncRenderSky()
 lookFX.rcKind.value=id
 lookFX.rcWeather.value=weather
 lookFX.rcAO.value=occlusionOn?1:0
 lookFX.rcSun.value.copy(sunAxis)
 lookFX.rcDay.value=[1,.87,.78,.41,.095,.058][time]
 lookFX.rcNight.value=[0,0,.08,.68,1,1][time]
 lookFX.rcDark.value=time===5?1:0
 if(time===5)mat.glass.color.multiplyScalar(.32)
 lookFX.rcStone.value=sets[bank].stone
 lookFX.rcSlate.value=sets[bank].roof
 finishPalettes[id].split(' ').forEach((c,j)=>lookFX.rcPalette.value[j].copy(rgb(c)))
 const [skyTint,groundTint,beam,fill,strength]=[
 ['c4dcfa','d4c7b5','fff2df',1.11,3.52],
 ['9ebdcc','ac876c','ffca80',.97,3.74],
 ['f6d7e9','d2acc8','ffdcaa',1.25,2.35],
 ['d1e8ff','c9c2f5','fffada',1.22,2.97]][id]
 if(time===0&&!weather){
  hem.color.copy(rgb(skyTint));hem.groundColor.copy(rgb(groundTint));sun.color.copy(rgb(beam))
  hem.intensity=fill;sunLevel=sun.intensity=strength
 }else if(time===3||time===4){
  hem.color.lerp(rgb(skyTint),.22);sun.color.lerp(rgb(beam),.16)
 }
 if(time===0&&weather===0){scene.fog.color.copy(sky.material.uniforms.skyLow.value);scene.fog.near=55;scene.fog.far*=.73}
 if(id===1)scene.fog.near*=.56
 paintWeight.value=[0,.06,.63,1][id]
 syncLookUI()
}
function applyLook(i){
 lookIndex=(i+4)%4;climate()
}
