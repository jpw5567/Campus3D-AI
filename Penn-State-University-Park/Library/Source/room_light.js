function readingMaterial(T,g){
 const oc=document.createElement("canvas");oc.width=512;oc.height=3072
 const ctx=oc.getContext('2d')
 ctx.fillStyle='white';ctx.fillRect(0,0,oc.width,oc.height)
 ctx.setTransform(512/12,0,0,-3072/72,256,1536)
 function shadow(x,z,w,d,a){
   ctx.save();ctx.translate(x,z);ctx.scale(w,d)
   const f=ctx.createRadialGradient(0,0,0,0,0,1)
   f.addColorStop(0,'rgba(0,0,0,'+a+')');f.addColorStop(.6,'rgba(0,0,0,'+a*.55+')');f.addColorStop(1,'rgba(0,0,0,0)')
   ctx.fillStyle=f;ctx.fillRect(-1,-1,2,2);ctx.restore()
 }
 for(const [k,list] of Object.entries(g.layout))for(const [x,y,z,t] of list){
   if(k==='lamp')continue
   if(k==='table'){
     shadow(x,z,2.30,1.31,.67)
     for(let s of [-1,1])for(let j of [-1,1])shadow(x+1.54*s,z+.53*j,.235,.22,.83)
   }else if(k==='chair'){
     shadow(x,z,.507,.448,.63)
     for(let s of [-1,1])for(let j of [-1,1])shadow(x+s*.20,z+j*.20,.092,.096,.95)
   }else {
     shadow(x,z,.85,.89,.78)
     if(k!=='tall'&&k!=='short'&&k!=='round'){
        const w=k.endsWith('Foot')?.30:.40
        ctx.fillStyle='rgba(0,0,0,.47)';ctx.fillRect(x-w,z-w,w*2,w*2)
     }
   }
 }
 for(let x of [-3.89,3.89])for(let z of [-8.77,8.77])shadow(x,z,1.26,1.23,.77)
 const floorTex=new T.CanvasTexture(oc)
 const border=document.createElement('canvas');border.width=512;border.height=256
 const q=border.getContext('2d');q.fillStyle='#d9aa67';q.fillRect(0,0,512,256)
 q.fillStyle='#8b3d24';q.fillRect(0,0,512,12);q.fillRect(0,244,512,12)
 q.strokeStyle='#80341e';q.lineWidth=13;q.lineJoin='miter'
 for(let i=0;i<2;i++){
   q.save();if(i===1){q.translate(512,256);q.rotate(Math.PI)}
   q.beginPath();q.moveTo(0,33);q.lineTo(295,33);q.lineTo(295,152);q.lineTo(160,152);q.lineTo(160,77);q.lineTo(245,77);q.lineTo(245,112);q.lineTo(208,112);q.stroke()
   q.strokeRect(18,64,93,89);q.fillRect(58,68,12,86);q.fillRect(19,103,89,12);q.restore()
 }
 const meander=new T.CanvasTexture(border);meander.wrapS=T.RepeatWrapping
 const uniforms={dark:{value:0},ao:{value:1},contacts:{value:floorTex},frieze:{value:meander}}
 const vert=`
 attribute vec3 tone;
 attribute float kind;
 varying vec3 p,n,v;
 varying float k;
 void main(){
   p=(instanceMatrix*vec4(position,1.)).xyz;
   n=mat3(instanceMatrix)*normal;v=tone;k=kind;
   gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
 }`
 const frag=`
 uniform sampler2D contacts,frieze;
 uniform float dark,ao;
 varying vec3 p,n,v;
 varying float k;
 float hash(vec2 x){return fract(52.982*sin(dot(x,vec2(73.156,91.24))));}
 float S(float a){return clamp(a,0.,1.);}
 void main(){
   vec3 N=normalize(n);if(!gl_FrontFacing)N=-N;
   vec3 eye=normalize(cameraPosition-p);
   float d=length(cameraPosition-p);
   float x=p.x,y=p.y,z=p.z,az=abs(z),ax=abs(x);
   float daylight=1.-dark;
   vec2 st=abs(N.y)>.7?p.xz:vec2(abs(N.x)>.65?z:x,y);
   float rough=hash(floor(st*280.));
   vec3 tex=v;
   float lam=mod(az-12.84+1.555,3.11)-1.555;
   float dx=abs(ax-2.69);
   // The two cones share a switch. Only the fixture ID determines light state.
   float lit=step(.48,hash(vec2(floor(az/3.11+.33),floor(x/2.69)+8.*sign(z))));
   float table=float(az>11.32&&az<33.05&&dx<1.75);
   float dry=1.-.52*dark;
   bool reading=(y>-.003&&ax<5.86&&az<34.45);
   if(k>.5&&k<2.5||abs(k-6.)<.1){
     float a=st.y+sin(st.x*3.3+st.y*6.)*.012+sin(st.x*.87+st.y*29.)*.002;
     tex*=1.+(.081*sin(167.*a)+.052*sin(352.*a)+.12*sin(st.x*.71+84.*a))*(1.-smoothstep(.004,.025,fwidth(a)));
   }
   if(abs(k-7.)<.1){
     vec2 u=p.xz/.61;
     float rng=hash(floor(u));
     vec2 c=fract(u);if(rng>.52)c=c.yx;
     float t=hash(floor(c*vec2(5.,4.))+rng);
     float thread=.074*sin(183.*c.x)*(1.-smoothstep(.002,.025,fwidth(c.x)));
     tex*=vec3(.93,1.,1.)*(.86+.24*rng+.241*(t-.5)+thread);
     if(abs(az-8.77)<.54)tex*=.63;
   }
   if(abs(k-10.)<.1){
     tex=pow(texture2D(frieze,vec2(st.x/.64,(y-5.094)/.302)).rgb,vec3(2.2));
   }
   float sky=dot(N,normalize(vec3(-.72,1.,-.18)))*.22+.83;
   float edge=1.;vec3 light=vec3(.903,.871,.813)*dry;
   float window=0.;
   if(reading){
     float col=az<8.6?5.08:5.92;
     float bay=az<8.6?0.:17.04;
     float hz=mod(abs(z+.40*(x+5.5))-bay+col*.5,col)-col*.5;
     float sunMask=1.-smoothstep(.85,1.09,abs(hz));
     float munt=smoothstep(.017,.04,abs(fract((hz+.84)*2.38)-.5));
     window=exp(-.28*max(x+5.4,0.));
     vec3 tint=vec3(1.,.957,.908);
     float wall=exp(-1.58*abs(5.15-ax))+exp(-1.58*abs(33.75-az));
     float up=wall*exp(-1.22*abs(y-2.99))*smoothstep(2.60,2.93,y);
     float pool=exp(-.33*dx*dx-.28*lam*lam);
     float focus=exp(-6.2*lam*lam-8.7*pow(abs(abs(dx-.86)-.256),2.))*table;
     float ray=sunMask*(.68+.32*munt)*smoothstep(.23,.43,(x+5.5)*.49+y)*(1.-smoothstep(4.6,4.94,(x+5.5)*.49+y));
     light=tint*(.305+.096*pool+.062*y/5.9)*mix(1.,.32,dark);
     light+=vec3(1.,.914,.732)*(.18+.115*pool+.83*up)*mix(1.,.56,dark);
     light+=vec3(.87,.944,1.065)*(.133+window*.43+.21*exp(-.44*(34.1+z)))*daylight;
     light+=vec3(1.0,.914,.77)*daylight*ray*(.28+1.76*max(N.y,0.))*(.49+.54*window)*smoothstep(-.3,.35,dot(N,vec3(-1.,.62,.3)));
     light+=vec3(1.,.885,.65)*focus*lit*1.31*exp(-4.7*abs(y-.775));
     light+=vec3(.91,.87,.78)*smoothstep(3.8,5.7,y)*(.065+.32*dark);
     light*=1.-.44*dark*(1.-smoothstep(1.5,3.1,y));
     light+=vec3(.18,.195,.224)*pow(max(0.,-N.y),2.)*(.35+daylight*.65);
     if(abs(y-.76)<.035&&table>.5){
        vec2 base=vec2(dx-.86,lam);
        edge*=1.-.53*exp(-7.*max(0.,length(base)-.08));
        edge*=1.-.19*exp(-18.*abs(lam))*exp(-2.*abs(dx-.86));
     }
     if(y<.035)edge*=texture2D(contacts,vec2(x/12.,z/72.)+.5).r;
     if(y<.68)edge*=.6+.4*smoothstep(.01,.48,y);
     edge*=1.-.25*exp(-4.*abs(5.04-ax))*(1.-smoothstep(0.,.53,y));
     edge*=1.-.29*exp(-5.*abs(5.63-y));
     edge*=1.-.29*exp(-2.9*abs(az-8.77))*smoothstep(3.2,3.8,ax);
     edge*=1.-.276*exp(-4.8*abs(y-2.35))*smoothstep(4.8,5.05,ax);
     if(k>4.85&&k<5.15)edge*=.86+.14*N.y-.18*exp(-35.*abs(y-.442));
     if(abs(k-12.)<.2)edge*=.79+.16*smoothstep(.012,.14,fract((y-.16)/.421));
   }else{
     float level=y< -4.8?-8.42:y<-.07?-4.68:0.;
     float h=y-level;
     float pool=.5+.25*cos(x*1.65)+.25*cos(z*1.46);
     light=(vec3(.805,.832,.849)*(.575+.34*pool)+vec3(.22,.146,.08))*dry;
     edge*=.72+.28*smoothstep(0.,.24,h+abs(N.y));
     if(abs(N.y)>.95&&h<.024)tex*=.96+.086*hash(floor(st*1.6));
   }
   vec3 c=tex*light*sky*mix(1.,edge,ao);
   if(abs(k-2.)<.1||abs(k-6.)<.1||abs(k-1.)<.1){
      float spec=pow(max(dot(reflect(-eye,N),normalize(vec3(-.75,.63,.1))),0.),26.);
      c+=vec3(1.,.9,.73)*spec*(k>1.5&&k<2.5?.57:.094)*dry;
   }
   if(abs(k-3.)<.2){
     float glow=smoothstep(1.15,1.198,y)*(1.-smoothstep(1.23,1.27,y));
     c=tex*(.118+.15*daylight)*vec3(.43,.74,.55)+lit*vec3(.018,.51,.038)*(.74+.36*glow);
     c+=vec3(.29,.39,.31)*pow(max(0.,dot(N,normalize(eye+vec3(-1.,.8,.02)))),28.);
     c+=vec3(.62,.76,.72)*pow(max(0.,dot(N,normalize(eye+vec3(.73,.46,.35)))),94.)*daylight;
   }
   if(abs(k-4.)<.2)c=v*(y<2.&&reading?mix(.16,1.93,lit):1.27-.34*dark);
   if(abs(k-11.)<.1)c=vec3(.11,.68,.36);
   if(abs(k-8.)<.1||abs(k-13.)<.1){
      vec3 pane=mix(vec3(1.,.966,.81),vec3(.79,.926,1.15),smoothstep(1.,4.8,y));
      if(k>12.&&x>-.17)pane=vec3(.807,.735,.613)*(.94+.06*sin(y*47.));
      c=mix(pane,vec3(.038,.058,.095),dark);
   }
   if(abs(k-9.)<.2)c=vec3(.116,.129,.139)*(.71+.25*cos(st.x*6.1)+.19*sin(y*3.3))*dry;
   c*=1.+(rough-.5)*(abs(k-7.)<.2||abs(k-5.)<.2?.147:.048);
   c=mix(c,vec3(.62,.64,.67)*dry,min(.05,d*.00076));
   gl_FragColor=vec4(c,1.);
   #include <colorspace_fragment>
 }`
 return new T.ShaderMaterial({uniforms,vertexShader:vert,fragmentShader:frag,side:T.DoubleSide})
}
