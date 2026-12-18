// Shared renderer for the three measured studies. Local coordinates in metres.
// Objects use one opaque draw, one transparent draw and the few separate signs.
function buildStudy(T,g){
 const env=new T.Scene(),shapes={},shape=new T.BoxGeometry(1,1,1)
 const M=new T.Matrix4(),P=new T.Vector3(),N=new T.Vector3(),Y=new T.Vector3(0,1,0),quat=new T.Quaternion()
 const newSet=()=>[0,1].map(()=>({position:[],normal:[],tone:[],surface:[],indices:[]}))
 const fixed=newSet(),panels=(g.westDoors||[]).map(()=>newSet())
 let sets=fixed
 const mats={'@':1,'~':2,'!':3,'^':5,'+':6,'&':7,'%':8,'*':9,':':10,';':11,'?':12,'=':13,'$':14}
 function push(geo,col){
    const tone=new T.Color('#'+col.replace(/^[^0-9a-fA-F]/,''))
    let k=mats[col[0]]||0
    if(k===3&&tone.b>tone.r)k=4
    const q=sets[+(k===8)],off=q.position.length/3,attr=geo.attributes
    for(let j=0;j<attr.position.count;j++){
        P.fromBufferAttribute(attr.position,j).applyMatrix4(M)
        N.fromBufferAttribute(attr.normal,j).transformDirection(M)
        q.position.push(P.x,P.y,P.z);q.normal.push(N.x,N.y,N.z)
        q.tone.push(tone.r,tone.g,tone.b);q.surface.push(k)
    }
    for(const i of geo.index.array)q.indices.push(i+off)
 }
 function section(rows,i){
   if(!panels.length)return
   g.westDoors.forEach((leaf,k)=>{sets=panels[k];rows(leaf[i],leaf[i+1])})
   sets=fixed
 }
 let ib=0,ir=0
 function boxRange(l,h){for(let j=l;j<h;j++){
    const [x,z,y,w,d,h,c,a]=g.boxes[j]
    M.makeRotationY(a||0).scale(P.set(w,h,d)).setPosition(x,y,z);push(shape,c)
 }
 }
 function rodRange(l,h){for(let j=l;j<h;j++){
    const [x,z,y,X,Z,H,r,c,n]=g.rods[j]
    const dir=new T.Vector3(X-x,H-y,Z-z),l=dir.length();if(l<.00001)continue
    quat.setFromUnitVectors(Y,dir.normalize())
    M.makeRotationFromQuaternion(quat).scale(P.set(r,l,r)).setPosition((x+X)/2,(y+H)/2,(z+Z)/2)
    push(shapes[n]??=new T.CylinderGeometry(1,1,1,n),c)
 }
 }
 for(const leaf of (g.westDoors||[])){
   boxRange(ib,leaf[3]);ib=leaf[4];rodRange(ir,leaf[5]);ir=leaf[6]
 }
 boxRange(ib,g.boxes.length);rodRange(ir,g.rods.length)
 section(boxRange,3);section(rodRange,5)
 if(g.faces){
   M.identity()
   for(const [face,col] of g.faces){
     const tmp=new T.BufferGeometry()
     tmp.setAttribute('position',new T.Float32BufferAttribute(face.flatMap(([x,z,y])=>[x,y,z]),3))
     tmp.setIndex([0,1,2,0,2,3]);tmp.computeVertexNormals();push(tmp,col);tmp.dispose()
   }
 }
 const bytes=Uint8Array.from(atob(g.field.data),a=>a.charCodeAt(0)),field=new T.Data3DTexture(bytes,...g.field.size)
 field.format=T.RGFormat;field.minFilter=field.magFilter=T.LinearFilter;field.unpackAlignment=1;field.needsUpdate=true
 const uniforms={hubStudy:{value:g.labels.creamInside?2:g.shell?1:0},dark:{value:0},ao:{value:1},field:{value:field},start:{value:new T.Vector3(...g.field.start)},span:{value:new T.Vector3(...g.field.span)},coffee:{value:g.labels.paterno?1:0},east:{value:g.labels.eastDouble?1:0}}
 const vertexShader=`
 attribute vec3 tone;attribute float surface;
 varying vec3 p,n,v;varying float m;
 void main(){p=position;n=normal;v=tone;m=surface;gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}
 `
 let fragmentShader=`
 uniform highp sampler3D field;uniform vec3 start,span;
 uniform float dark,ao,coffee,east,hubStudy;
 uniform mat4 modelMatrix;
 varying vec3 p,n,v;varying float m;
 float hash(vec2 p){
    vec3 q=fract(p.xyx*vec3(.1031,.1030,.0973));
    q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);
 }
 float wave(vec2 p){
    vec2 f=fract(p),i=floor(p);f=f*f*(3.-2.*f);
    return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1)),f.x),f.y);
 }
 float spot(vec3 src, vec3 N) {
   vec3 v=src-p;
   return (.16+.84*max(dot(N,normalize(v)),0.))/(1.+dot(v,v)*2.74);
 }
 void main(){
   vec3 norm=normalize(n);if(!gl_FrontFacing)norm=-norm;
   if(hubStudy>1.5 && p.y>1.575 && p.y<1.675 && p.x>5.14 && p.x<7.04 && p.z>4.862 && p.z<5.092 && abs(m-5.)<.25){
     float modX=mod(p.x-5.148,.47)-.235;
     vec2 local=vec2(modX-sign(modX)*.1125,p.z-4.981);
     vec3 smoothN=normalize(vec3(normalize(local+vec2(.000001)).x,-.32,normalize(local+vec2(.000001)).y));
     if(dot(smoothN,norm)>.95)norm=smoothN;
   }
   vec3 eye=normalize((inverse(modelMatrix)*vec4(cameraPosition,1.)).xyz-p);

   vec2 uv=abs(norm.y)>.65?p.xz:vec2(abs(norm.x)>.7?p.z:p.x,p.y);
   float pixel=max(fwidth(uv.x),fwidth(uv.y));
   float fleck=hash(floor(uv*370.))-.5;
   vec3 tint=v;
   float sheen=.048;
   if(abs(m-1.)<.3){
     if((norm.y>.7&&p.y<.03&&east>.5)||(abs(norm.y)<.3&&coffee<.5))uv=uv.yx;
     float t=uv.y+.035*wave(uv*vec2(1.27,7.6))+.008*wave(uv*vec2(4.,33.));
     float g=wave(vec2(uv.x*2.,t*186.))-.5;
     float grain=sin(t*496.+wave(uv*8.)*2.);
     tint*=1.+.29*g+.08*grain*(1.-smoothstep(.003,.011,pixel))+.025*fleck;
     sheen=.094;
   }else if(abs(m-2.)<.3||abs(m-6.)<.3){
     float c=hash(floor(uv*92.));
     float weave=sin(uv.x*1260.)*sin(uv.y*910.);
     tint*=1.+.225*fleck+.154*(c-.5)+.075*weave*(1.-smoothstep(.001,.006,pixel));sheen=.005;
     if(m>5.5){
       vec2 b=uv/.61;float code=hash(floor(b));
       vec2 t=code>.52?b.yx:b;
       tint*=.92+.09*code+.1*wave(t*vec2(95.,12.));
     }
   }else if(abs(m-5.)<.3){sheen=.38;tint*=.97+fleck*.08;}
   else if(abs(m-7.)<.3){
     vec2 b=uv/.60,edge=abs(fract(b+.5)-.5);
     tint*=(.944+.092*hash(floor(b))+.07*fleck)*mix(.58,1.,smoothstep(.001,.003+pixel*.82,min(edge.x,edge.y)));
     sheen=.11;
   }else tint*=1.+.033*fleck;
   vec2 occ=texture(field,clamp((p+norm*.076-start)/span,vec3(.001),vec3(.999))).rg;
   float sky=occ.g*(1.-dark);
   float shadow=mix(1.,.05+.93*pow(occ.r,1.48),ao);
   vec3 lamps=vec3(.99,.851,.688)*(.49-.095*coffee+.09*norm.y+.054*norm.z-.055*norm.x);
   lamps*=1.-(.55-.16*coffee)*dark;
   vec3 indirect=vec3(.099,.124,.162)*(.94+.27*norm.y)*(1.-.68*dark);
   vec3 light=lamps+indirect+vec3(.74,.86,1.08)*sky*(.689+.24*norm.y);
   if(hubStudy>1.5){
    float pink=exp(-1.36*abs(p.x+2.43)-max(0.,abs(p.z-8.725)-2.7));
    float butter=exp(-1.03*abs(p.z-14.736)-max(0.,abs(p.x-2.45)-2.25))+exp(-.92*abs(p.z-p.x-13.83)-max(0.,abs(p.x+1.)-1.4));
    float edge=exp(-.38*abs(p.z-2.28));
    float blue=exp(-1.12*abs(length(p.xz-vec2(7.6,12.6))-2.74));
    float day=1.-dark;
    light=vec3(.91,.89,.86)*(.92+.17*norm.y-.08*norm.x)*(.16+.84*day)+vec3(.49,.62,.95)*edge*day+vec3(.06,.07,.11);
    light+=(.37+.7*day)*(vec3(.48,.12,.21)*pink+vec3(.41,.34,.16)*butter+vec3(.04,.08,.32)*blue);
    float lum=exp(-1.01*max(0.,abs(p.z-6.26)-.45));
    light*=.855+.108*norm.y-.088*norm.z;
    light+=vec3(.20,.174,.143)*lum*(.72+.28*day);
    if(p.y<1.85&&p.x>5.44&&p.x<6.14&&abs(p.z-7.52)<.47){
     float shelf=fract((p.y-.135)/.288);
     tint*=.959+.094*hash(floor(p*231.).xy+floor(p.z*253.));
     light*=.755+.22*smoothstep(.0,.35,shelf)+.155*max(0.,-norm.x);
     sheen=.13;
    }
    if(p.y<=.032&&norm.y>.55){
     vec2 aisle=vec2(max(0.,abs(p.x-8.15)-2.28),max(0.,abs(p.z-7.52)-.41));
     vec2 coffeeBar=vec2(max(0.,abs(p.x-7.11)-2.46),max(0.,abs(p.z-4.68)-.51));
     float dist=min(min(length(aisle),length(coffeeBar)),min(abs(length(p.xz-vec2(7.6,12.6))-2.6),max(0.,length(p.xz-vec2(.49,6.89))-.64)));
     shadow*=1.-ao*(.41*exp(-5.2*dist)+.168*exp(-1.92*dist));
     float sand=hash(floor(p.xz*180.));
     tint*=.94+.114*sand-.23*smoothstep(.962,1.,hash(floor(p.xz*91.)));
     light+=.27*edge*day+.092*(pink+blue+butter);
     sheen=.27;
    }

    bool outside=(p.z<-.005||(p.z<2.272&&abs(p.x)>2.81)||p.x>25.297||p.y>6.24||p.x< -4.7||m>8.5);
    if(!outside&&p.x>4.68&&p.y<2.65){
      // Narrow highlights from the ceiling strips, dark seams and the
      // stainless counter's contact line under the coffee machines.
      if(abs(m-5.)<.3){
        vec3 rr=reflect(-eye,norm);
        float streak=pow(.5+.5*cos(11.*rr.x+6.*rr.y),8.);
        tint*=.58+.324*abs(rr.y)+.786*streak+.08*wave(uv*vec2(12.,670.));
        sheen=.61;
      }
      if(p.z<5.08&&p.x<9.67&&p.y<1.97) {
        light*=.81+.127*norm.y;
        shadow*=1.-.368*exp(-9.*abs(p.y-1.014));
      }
      if(p.z>11.38){
        float under=exp(-2.6*min(abs(p.z-15.31),abs(p.x-9.48))-1.964*abs(p.y-2.12));
        light+=vec3(.92,.54,.151)*under;
        if(p.y>1.02&&p.y<2.31&&(p.z>15.39||p.x>9.59&&p.x<9.67)){
          vec2 joint=abs(fract(uv/.115)-.5);
          tint*=1.-.143*smoothstep(.467,.5,max(joint.x,joint.y));
        }
      }
      if(norm.y>.67&&p.y<.06&&p.x>10.7) {
        vec2 dd=vec2(mod(p.x-10.512,2.279)-1.1395,abs(p.z-6.5)-1.59);
        shadow*=1.-.48*ao*exp(-2.28*dot(dd,dd));
      }
    }
    if(outside){
      float vertical=abs(norm.y);
      vec2 surf=uv;
      if(m>8.5&&m<12.5){
        vec2 dim=m<9.5?vec2(.217,.078):m<10.5?vec2(.465,.226):m<11.5?vec2(1.54,1.53):vec2(.224,.112);
        vec2 q=surf/dim;
        q.x+=m>10.5&&m<11.5?0.:.5*mod(floor(q.y),2.);
        vec2 line=abs(fract(q+.5)-.5)*dim;
        float rim=1.-smoothstep(.0015,.005+min(pixel*.4,.006),min(line.x,line.y));
        float grain=hash(floor(q));
        float blur=1.-smoothstep(.015,.075,pixel);
        tint*=1.+(m<9.5?.36:.159)*(grain-.5)*blur+.16*fleck+.12*(wave(uv*33.)-.5);
        tint=mix(tint,m<9.5?vec3(.485,.343,.257):tint*.51,rim*blur*(m<9.5?.49:.78));
      }
      // Occlusion outside of the indoor light volume. Sun broken by the
      // measured street trees and a continuous blue-edged cantilever.
      vec2 w=p.xz+vec2(-.423,.226)*p.y;
      float d=min(min(length(w-vec2(8.23,-4.)),length(w-vec2(-8.01,-4.07))),min(length(w-vec2(16.67,-3.94)),length(w-vec2(25.24,-4.23))));
      d=min(d,min(length(w-vec2(32.9,4.29)),length(w-vec2(34.28,-4.37))));
      float skybreak=smoothstep(.4,.73,.31*wave(w*5.72)+.46*wave(w*1.68)+.23*wave(w*18.));
      float leaf=(1.-smoothstep(1.84,4.5,d))*(.54+.43*skybreak)*(1.-smoothstep(5.2,9.8,p.y));
      float eave=(1.-smoothstep(3.31,3.41,p.y))*smoothstep(-1.98,-1.59,p.z-.16*p.y)* (1.-smoothstep(28.31,29.71,p.x));
      float sun=clamp(dot(norm,normalize(vec3(.45,.82,-.46))),0.,1.);
      float direct=(1.-.84*eave)*(1.-leaf)*sun;
      light=vec3(.042,.06,.115)+day*(vec3(.495,.548,.63)*(.91+.24*norm.y)+vec3(.991,.84,.637)*direct);
      float lamps=exp(-.62*abs(p.z-.6))*(.34+.66*pow(.5+.5*cos((p.x-.05)*1.504),3.));
      lamps+=exp(-.71*abs(p.x-27.45))*(.45+.55*pow(.5+.5*cos(p.z*1.693),3.));
      light+=(.127+.753*dark)*vec3(1.,.82,.56)*lamps*(1.-smoothstep(3.41,4.17,p.y));
      shadow=1.-.27*ao*eave;
      if(m>13.5) {
        vec2 tr=p.xy+.73*p.zy+vec2(.23,-.49)*p.z;
        float fine=wave(tr*16.3);
        float splat=wave(tr*4.38);
        float grain=wave(tr*32.83);
        if(.46*fine+.35*splat+.19*grain<.342)discard;
        tint*=.45+.65*fine+.45*grain+.38*splat;
        light=(vec3(.53,.68,.76)+max(norm.y,0.)*vec3(.77,.656,.42))*(.13+.87*day)*(.56+.55*smoothstep(2.,10.,p.y));
        shadow=.853+.331*(splat-.5);
      }
      if(m>10.5&&m<12.5) {
        float patches=.5*wave(p.xz*3.)+.32*wave(p.xz*11.04)+.18*wave(p.xz*29.3);
        shadow*=1.-day*(1.-smoothstep(3.2,5.41,d))*.455*smoothstep(.345,.596,patches);
      }
      if(p.y<.32&&norm.y>.57){
        float base=min(abs(p.z-2.28),abs(p.x-25.3)+max(0.,abs(p.z-6.2)-4.));
        float contact=min(min(abs(p.x-4.03)+abs(p.z+.78),abs(p.x+4.16)+abs(p.z+2.43)),base);
        float seats=min(length(vec2(mod(p.x-5.87,2.312)-1.156,p.z-.78))+max(0.,abs(p.x-15.723)-9.63),length(vec2(p.x-26.66,mod(p.z-1.19,2.65)-1.325))+max(0.,abs(p.z-5.2)-3.12));
                  float dX=abs(abs(p.x-38.365)-2.08);
          float dZ=abs(mod(p.z+.375,3.793)-1.8965);
          if(p.z>-.25&&p.z<22.2){
            seats=min(seats,length(vec2(dX,dZ)));
            shadow*=1.-day*.31*(1.-smoothstep(1.21,1.56,length(vec2(dX-.22,dZ+.15))));
          }
float rail=min(abs(p.x),abs(abs(p.x)-2.94))+max(0.,abs(p.z+5.178)-.678);
        float back=min(length(vec2(p.x-27.,p.z-.41)),length(vec2(p.x-27.72,p.z+.32)));
        float flower=min(abs(p.z+2.8)+max(0.,abs(p.x-16.54)-9.53),abs(p.z+6.27)+max(0.,abs(p.x-16.54)-10.35));
        shadow*=1.-ao*min(.74,.54*exp(-contact*4.)+.53*exp(-1.73*seats*seats)+.39*exp(-4.31*rail)+.52*exp(-1.51*back*back)+.46*exp(-6.1*flower));
        float bars=min(abs(p.x-.237),abs(abs(p.x-.237)-2.942))+max(0.,abs(p.z+5.41)-.645);
        shadow*=1.-.31*exp(-30.*bars);
        if(p.x>30.&&p.z> -1.68)shadow*=.68+.26*skybreak;
      }
      if(m>12.5&&m<13.5){
        float b=wave(vec2(uv.x*.59,p.y*.64))+wave(uv*.126);
        tint=mix(vec3(.034,.066,.082),vec3(.263,.461,.63),.5*b);
        light=vec3(.128+.843*day);sheen=.31;
      }
      if(abs(m-5.)<.28&&length(v-vec3(.3864,.4564,.521))<.009&&pixel<.006){
        if(length(fract(uv*79.)-.5)<.278)tint*=.20;
      }
    }
   }else if(hubStudy>.5){
     float center=1.-smoothstep(5.,12.,abs(p.x+.16*p.z));
     float dapple=max(.0,min(1.,.62+.24*sin(.44*p.x+.12*p.z)+.16*cos(.37*p.z)));
     float glazing=exp(-.21*abs(p.z+12.2-.32*p.x));
     float diffuse=(.26+.43*center+.19*dapple+.41*glazing)*(.89+.22*norm.y+.16*norm.x-.11*norm.z);
     light=vec3(.19,.176,.145)+vec3(.86,.936,1.)*diffuse*(1.-.91*dark);
     if(p.y<=.018){
       float grain=hash(floor(p.xz*156.));
       tint*=.95+.115*grain+.037*fleck;
       light+=vec3(.22,.194,.148)*smoothstep(.08,.13,sin(p.x*1.87+p.z*.76))*smoothstep(.13,.25,sin(p.x*.26-p.z*1.69))*center*dapple*(1.-dark);
       sheen=.187;
     }
     if(p.x>17.18||p.z>26.46){
       vec2 uvh=mat2(${g.concourse?.basis[2]||1},${-(g.concourse?.basis[3]||0)},${g.concourse?.basis[3]||0},${g.concourse?.basis[2]||1})*(p.xz-vec2(${g.concourse?.basis[0]||0},${g.concourse?.basis[1]||0}));
       float atr=(1.-smoothstep(2.,9.,abs(uvh.x)))*smoothstep(-25.,-17.,uvh.y);
       float glow=exp(-.27*abs(uvh.y))+.34*atr;
       light=(.25+.75*(1.-dark))*(.856+.183*norm.y+.097*norm.x)*vec3(.912,.895,.884)+vec3(.5,.66,.75)*glow*(1.-dark);
       if(norm.y>.75&&(p.y<.26||abs(p.y-4.12)<.01)){
        vec2 tile=mat2(.707107,.707107,-.707107,.707107)*uvh/.61;
        vec2 joint=abs(fract(tile)-.5);
        float rim=smoothstep(.48,.5,max(joint.x,joint.y));
        vec2 mt=mod(floor(tile),vec2(5.));
        tint*=(.97+.093*hash(floor(tile))-.17*rim)*(mt.x<.1&&mt.y<.1?.49:1.);
        light+=.156*atr;
        sheen=.242;
        if(abs(uvh.x)<5.9&&uvh.y> -19.){
          shadow*=1.-.38*exp(-3.*length(vec2(max(0.,abs(abs(uvh.x)-4.5)-.35),max(0.,abs(uvh.y+8.34)-3.1))))*ao;
        }
       }
     }
     if(p.z< -8.&&p.y<4.)light*=.79;
     if(abs(m-1.)<.3)light*=vec3(1.18,1.03,.89);
     if(abs(m-5.)<.3)light*=.86+.22*abs(norm.y);
   }else if(coffee>.5){
     // Pools below the two rows of downlights, plus the recessed edge of the service counter.
     float dx=min(min(abs(p.x+5.89),abs(p.x+3.83)),min(abs(p.x+1.05),min(abs(p.x-.54),min(abs(p.x-1.76),abs(p.x-5.69)))));
     float dz=mod(p.z+10.82+.575,1.15)-.575;
     float pool=exp(-1.35*(dx*dx+dz*dz));
     float spotY=max(.05,norm.y)+.25;
     light+=vec3(.51,.406,.282)*spotY*pool*(1.-dark*.31);
     float bar=max(abs(p.z+.88)-5.54,0.),a=length(vec2(p.x-1.251,bar));
     float b=length(vec2(p.z-4.693,max(abs(p.x-3.62)-2.31,0.)));
     float edgeD=min(a,b);
     light+=vec3(1.,.59,.25)*2.9*exp(-3.77*edgeD-3.06*abs(p.y-.918))*step(p.y,.982);
     light+=vec3(1.,.745,.42)*1.96*exp(-2.1*abs(p.x+6.23)-1.85*abs(p.y-2.71));
     if(p.y<.02)light+=.15*vec3(1.,.94,.92)*wave(p.xz*vec2(8.,1.7));
   }else if(east>.5){
      light*=.91;
      light+=vec3(.75,.78,.87)*spot(vec3(.0,2.042,.33),norm)*.77*(1.-.73*dark);
      light+=vec3(.36,.405,.52)*exp(-1.14*abs(p.z+2.17))*max(0.,-norm.z+.3)*(1.-dark);
   }else{
      light+=vec3(1.,.746,.381)*(1.77*spot(vec3(.248,1.408,12.45),norm)+1.43*spot(vec3(1.35,.957,9.196),norm));
      light+=vec3(.86,.805,.61)*1.16*spot(vec3(5.416,2.26,10.711),norm);
      light+=vec3(.82,.77,.624)*.71*spot(vec3(4.32,2.12,8.61),norm);
   }
   // Warm light behind the upper glazing. Daylight washes across the
   // plaster between the panes, restrained at night.
   if(hubStudy>1.5&&p.y>3.32&&p.x>6.&&p.x<11.73&&p.z>2.54&&p.z<10.44){
     if(p.x<9.71&&p.y>4.)light*=vec3(.67,.524,.389);
     if(norm.x>.45&&m<.5&&p.x>9.87){
       float stripe=1.-smoothstep(.14,.24,abs(fract((p.z-.43*p.y)*.88)-.5));
       float pane=1.-smoothstep(.31,.48,abs(fract((p.y-.17*p.z)*1.97)-.5));
       light+=vec3(.45,.33,.14)*stripe*pane*max(0.,1.-abs(p.y-4.08)*1.85)*(1.-dark);
     }
   }
   vec3 c=tint*light*shadow;
   c=c/(1.+.23*max(c-.43,vec3(.0)));
   vec3 reflected=reflect(-eye,norm);
   float glint=pow(max(0.,dot(reflected,normalize(vec3(-.3,.89,.28)))),28.);
   float edge=pow(1.-clamp(dot(norm,eye),0.,1.),3.);
   c+=sheen*shadow*vec3(1.,.938,.846)*(.72*glint*(1.-.41*dark)+edge*(.28+.28*sky));
   if(abs(m-3.)<.3)c=v*1.22;
   if(abs(m-4.)<.3){
     vec3 day=v*mix(.90,1.39,smoothstep(.55,2.55,p.y));
     c=mix(day,vec3(.029,.058,.104)+.075*v*edge,dark);
   }
   // Only the coffee bank. Broad window reflections interrupted by the dark
   // mullions, warm worktop and strip lights. Cheap approximation, no ray pass.
   if(hubStudy>1.5 && p.x>4.75 && p.x<8.16 && p.y>.976 && p.y<1.92 && p.z>4.55 && p.z<5.28){
     vec3 R=reflect(-eye,norm);
     float mtl=1.-step(.25,abs(m-5.));
     float trim=(1.-step(.022,max(v.r,max(v.g,v.b))))*(1.-mtl);
     if(mtl+trim>.1){
       vec2 st=vec2(.54*p.x+1.77*R.x+.43*R.z,.57*p.y+1.25*R.y+.06*R.x);
       float brushed=(wave(st*vec2(19.,257.)+uv*vec2(3.,387.))-.5)*.22;
       float curve=st.x+.035*sin(st.y*18.+p.x*5.5)+.023*brushed;
       float w=1.-smoothstep(.02,.15,abs(fract(curve*1.07)-.34));
       float white=pow(.5+.5*cos((st.y-.14*curve)*13.),9.);
       float amber=smoothstep(.1,.84,.5+.5*sin(curve*8.47+st.y*2.6));
       float post=1.-smoothstep(.02,.1,abs(fract(curve*.93+.22)-.5));
       float luster=.14+.38*amber+.095*brushed+.15*edge+.23*white;
       vec3 envColor=vec3(1.,.942,.863)*luster+vec3(.6,.82,1.)*(.52*w-.11*post);
       float gain=1.-dark*.84;
       if(mtl>.5)c=.30*c+gain*(.89*v+.065)*max(vec3(.04),envColor)*(.65+.35*shadow);
       else c+=gain*(.014*white+.026*w+.044*edge)*vec3(.92,.96,1.);
       if(p.x<7.04&&p.y<1.144&&p.y<1.047&&norm.y>.7){
          vec2 q=vec2(mod(p.x-5.148,.47)-.235,p.z-4.843);
          float platform=length(max(abs(q)-vec2(.219,.228),0.));
          c*=1.-.62*exp(-21.*platform);
       }
       if(p.x>5.14&&p.x<7.04&&p.y>1.74&&norm.x<-.8){
         float reflection=sin(31.*p.z+8.*p.y+.72*sin(38.*p.y+37.*p.z));
         c+=gain*vec3(.09,.14,.16)*reflection*smoothstep(1.74,1.86,p.y);
       }
       if(p.x<7.04&&p.y>1.558&&p.y<1.71)c*=1.-.48*smoothstep(1.658,1.715,p.y);
       if(p.x>5.14&&p.x<7.04&&p.y>1.13&&p.y<1.51&&p.z>4.76){
          vec2 ur=vec2(mod(p.x-5.148,.47)-.235,p.z-5.0795);
          float u=ur.x-sign(ur.x)*.1125;
          float lum=1.-.31*smoothstep(.076,.108,abs(u))-.07*cos(42.*ur.y);
          if(mtl>.5&&p.z<5.084)c*=lum;
          if(p.z>5.093&&p.z<5.116)c=c*.65+vec3(.13,.14,.155)*gain*(.16+1.4*w+.34*white);
       }
       if(p.x<7.04&&p.y>1.142&&p.y<1.51)c*=1.-.32*smoothstep(1.442,1.50,p.y);
     }
     if(p.x<7.04&&p.y>=1.20&&p.y<=1.46&&p.z>5.06&&p.z<5.083&&mtl+trim<.5){
        float xx=mod(p.x-5.148,.47)-.235;
        xx=xx-sign(xx)*.1125;
        float shape=1.-.48*smoothstep(.065,.11,abs(xx));
        float key=.5+.5*sin(29.*p.y-14.*p.x+7.*R.x);
        c=c*shape*(.82+.28*key)+vec3(.029,.033,.048)*(.25+.74*key)*shape*(1.-dark*.85);
     }
   }

   float alpha=1.;
   if(abs(m-8.)<.3){
     c=mix(v,vec3(.47,.57,.63),.39)+vec3(.42)*edge;alpha=.24+.31*edge;
     if(hubStudy>1.5&&(p.z<2.31||p.x>25.21)){
       vec2 ray=reflected.xy*vec2(4.7,3.4)+p.xy*.087;
       float tree=smoothstep(.33,.695,.72*wave(ray*2.)+.28*wave(ray*11.));
       vec3 cover=mix(vec3(.027,.065,.078),vec3(.29,.478,.627),smoothstep(-.12,.5,reflected.y+.176*tree));
       c=mix(cover,vec3(.033,.068,.125),dark)+.135*edge;
       alpha=(.191+.193*tree+.135*edge)*(1.-.52*dark);
     }
   }
   gl_FragColor=vec4(c,alpha);
   #include <colorspace_fragment>
 }
 `
 if(g.shell&&g.shell.upper)fragmentShader=fragmentShader.replace('vec3 norm=normalize(n);','vec3 vHP=p; if(p.y>7.8&&p.x<18.&&p.z<28.&&!'+hcMask(g.shell.outer)+')discard; vec3 norm=normalize(n);')
 const shader=new T.ShaderMaterial({vertexShader,fragmentShader,uniforms,side:T.DoubleSide})
 function attach(sets,target,pivot){
 for(let i=0;i<2;i++){
    const q=sets[i];if(!q.indices.length)continue
    const geo=new T.BufferGeometry()
    for(const k of ['position','normal','tone','surface'])geo.setAttribute(k,new T.Float32BufferAttribute(q[k],k==='surface'?1:3))
    geo.setIndex(q.indices)
    const a=new T.Mesh(geo,i?new T.ShaderMaterial({vertexShader,fragmentShader,uniforms,transparent:true,side:T.DoubleSide,depthWrite:false}):shader)
    if(pivot)a.position.set(-pivot[0],0,-pivot[1])
    target.add(a)
 }
 }
 attach(fixed,env,null)
 const hinges=panels.map((set,i)=>{
   const leaf=g.westDoors[i],node=new T.Group()
   node.position.set(leaf[0],0,leaf[1])
   node.name='Patio door '+(i+1)
   attach(set,node,leaf);env.add(node);return node
 })
 env.background=new T.Color('#b5cccf')
 addRoomSigns(g,env)
 return {env,shader,hinges}
}
function housingEntry(id){
 // Representative portals where mapped public walks meet the residence footprints.
 const east=id===418
 const [x,z,t,w,view,name,code]=east?[365.31,-918.23,2.199,2.02,'eastDouble','East Halls · Double','Pennypacker Hall']:[652.86,-639.44,-2.489,1.94,'garden','Nittany · Garden','Nittany Apartments']
 const y=terrain(x,z)
 frame(x,y,z,t)
 // Short landings bridge the setback between the mapped walks and the walls.
 const landing=(u,v,h=.168)=>{let q=world(u,0,v);q[1]=terrain(q[0],q[2])+h;return q}
 const stepW=east?2.01:3.28,stepD=east?2.76:4.29
 for(let j=0;j<4;j++)for(let k=0;k<3;k++){
   const l=(j-2)*stepW/2,r=l+stepW/2,a=k*stepD/3,b=a+stepD/3
   face(landing(l,b),landing(r,b),landing(r,a),landing(l,a),(k+j)%2?'ada99f':'b2ada3','concrete')
   if(!j)face(landing(l,b,-.01),landing(l,b),landing(l,a),landing(l,a,-.01),'a79786','concrete')
   if(j===3)face(landing(r,a,-.01),landing(r,a),landing(r,b),landing(r,b,-.01),'a79786','concrete')
   if(k===2)face(landing(l,b,-.01),landing(r,b,-.01),landing(r,b),landing(l,b),'a79786','concrete')
 }
 frame(x,y+.135,z,t)
 if(!east){
    // LiveOn garden example, one green door flanked by an infill panel
    // under the shallow canopy. No speculative apartment number.
    box(0,1.41,.157,5.1,2.95,.54,'985c42','brick')
    box(0,2.45,.455,2.98,.46,.085,'d3c7b0','stone')
    box(-.04,1.11,.476,1.14,2.24,.11,'322b25')
    box(-.04,1.1,.546,1.016,2.158,.065,'295547','wood')
    box(.31,1.07,.613,.08,.225,.083,'b79e71')
    box(.225,1.1,.672,.208,.035,.05,'d1c9b1')
    for(let i of [-1,1]){
      box(i*1.45,1.63,.451,1.22,1.2,.077,'392e28')
      box(i*1.45,1.63,.505,1.114,1.08,.04,'686457','glass')
      box(i*1.45,1.014,.467,1.26,.078,.19,'846146','stone')
    }
    for(let j=0;j<7;j++)box(0,2.91-j*.057,.4+j*.168,3.58,.094,.21,'453e39','stone')
    board(0,2.376,.546,2.12,.234,code,'322e29')
 }else{
 box(0,1.21,.21,w+.38,2.51,.439,'595457','stone')
 for(const i of [-1,1]){
    box(i*w*.25,1.13,.462,w*.49,2.23,.05,east?'314552':'72503a',east?'glass':'wood')
    box(i*w*.25,1.44,.504,w*.395,1.18,.022,'485962','glass')
    box(i*.11,1.05,.55,.035,.42,.085,'e7cb91')
    for(let j of [.25,.77,2.08])box(i*w*.25,j,.52,w*.475,.055,.042,'b6a485')
 }
 box(0,2.63,.85,w+1.69,.135,1.87,'bdb8aa','stone')
 box(0,2.579,1.792,w+1.7,.094,.06,'3f4a50')
 for(const i of [-1,1])box(i*1.112,1.297,.49,.18,2.59,.235,'b7b7ad','stone')
 board(0,2.32,.54,w+.16,.31,code,'22384a')
 }
 frame()
 doors.push({x:x-Math.sin(t)*1.62,z:z+Math.cos(t)*1.62,t:t+Math.PI/2,name,view,kind:'hall'})
}
