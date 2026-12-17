// Sky dome only. Retain the campus shader's input uniforms, wind clock,
// weather particles and vertex shader. Palettes below are sRGB swatches.
function installRenderSky(){
 const material=sky.material,u=material.uniforms
 if(u.skyLook)return
 Object.assign(u,{
  skyLook:{value:0},skyTime:{value:0},skyStorm:{value:0},
  skyTop:{value:new T.Color()},skyMiddle:{value:new T.Color()},
  skyLow:{value:new T.Color()},skyPearl:{value:new T.Color()}
 })
 material.fragmentShader=`
 varying vec3 ray;
 uniform vec3 zen,hor,lightDir,skyTop,skyMiddle,skyLow,skyPearl;
 uniform float cloud,phase,light,skyLook,skyTime,skyStorm;

 float seedAt(vec2 p){
   vec3 a=fract(p.xyx*vec3(.1031,.103,.0973));
   a+=dot(a,a.yzx+33.33);
   return fract((a.x+a.y)*a.z);
 }
 float washAt(vec2 p){
   vec2 cell=floor(p),u=fract(p);
   u=u*u*(3.-2.*u);
   return mix(mix(seedAt(cell),seedAt(cell+vec2(1.,0.)),u.x),
              mix(seedAt(cell+vec2(0.,1.)),seedAt(cell+1.),u.x),u.y);
 }
 float billow(vec2 p,float x,float y,float r){
   return r-length((p-vec2(x,y))*vec2(.90,1.));
 }
 // Two asymmetric banks, with small detached scuds. The space between
 // them frames the clock at the initial lawn viewpoint.
 float banks(vec2 p){
   float a=billow(p,-.574,.315,.176);
   a=max(a,billow(p,-.405,.272,.104));
   a=max(a,billow(p,-.325,.249,.062));
   a=max(a,billow(p,-.247,.221,.035));
   a=max(a,billow(p,-.740,.246,.110));
   a=max(a,billow(p,-.842,.235,.058));
   float b=billow(p,.506,.202,.120);
   b=max(b,billow(p,.383,.185,.070));
   b=max(b,billow(p,.296,.165,.038));
   b=max(b,billow(p,.638,.211,.105));
   b=max(b,billow(p,.727,.176,.073));
   float c=billow(p,.695,.542,.135);
   c=max(c,billow(p,.572,.486,.083));
   c=max(c,billow(p,.483,.458,.045));
   c=max(c,billow(p,.807,.496,.089));
   float low=max(min(a,p.y-.193),min(b,p.y-.147));
   return max(low,min(c,p.y-.432));
 }
 void main(){
   vec3 d=normalize(ray),s=normalize(lightDir);
   float h=max(d.y,0.);
   float cinema=1.-step(.5,abs(skyLook-1.));
   float paint=1.-step(.5,abs(skyLook-2.));
   float cel=step(2.5,skyLook);
   float day=1.-step(.5,skyTime);
   float night=step(3.5,skyTime);
   float storm=skyStorm*smoothstep(.02,.32,cloud);
   float sunDot=clamp(dot(s,d),0.,1.);
   float glow=pow(sunDot,8.);
   vec3 low=mix(hor,skyLow,.85*day);
   vec3 mid=mix(mix(hor,zen,.65),skyMiddle,day);
   vec3 top=mix(zen,skyTop,day);
   if(day<.5){
     // Preserve the five campus times, tinting dawn and dusk with the
     // same pigment families used by each daytime treatment.
     top*=mix(vec3(1.),vec3(.46,1.04,.98),cinema);
     top*=mix(vec3(1.),vec3(.43,.82,1.24),cel);
     mid=mix(mid,mid*vec3(.72,1.04,.98),cinema);
     top=mix(top,mid,.31*paint);
     low*=vec3(1.+.13*paint,1.-.08*cinema,1.-.07*cinema);
   }
   vec3 col=mix(low,mid,smoothstep(.038,.345,h));
   col=mix(col,top,smoothstep(.192,.87-.19*cel,h));
   if(h>.001){
     vec2 fwd=vec2(-.69936,-.71477),right=vec2(.71477,-.69936);
     vec2 q=vec2(dot(d.xz,right),dot(d.xz,fwd));
     float az=atan(q.x,q.y+.000001);
     vec2 flow=q/(.35+h)+phase*vec2(-.195,.066);
     float wide=washAt(flow*3.72+1.41);
     float soft=washAt(flow*8.28);
     float fine=washAt(flow*20.65);
     float grain=washAt(flow*53.56);
     float air=wide*.49+soft*.29+fine*.15+grain*.07;
     float topFade=smoothstep(.066,.34,h);
     vec3 sunlit=mix(skyPearl*light,hor,.38*(1.-day));
     vec3 shade=mix(hor*vec3(.61,.69,.83),mid,.26);
     vec3 halo=mix(vec3(1.,.77,.51),vec3(.65,.78,1.),night);
     col+=halo*(1.-storm)*light*
          ((.186+.146*cinema)*glow+.56*pow(sunDot,112.)+
           1.23*pow(sunDot,490.)+smoothstep(.99935,.99961,sunDot));
     if(night>.5 && storm<.2){
       vec2 tile=q/(1.+h)*175.;
       float star=smoothstep(.986,1.,seedAt(floor(tile)))*
                     (1.-smoothstep(.018,.119,length(fract(tile)-.5)));
       col+=vec3(.38,.46,.62)*star*topFade;
     }
     // Wind projected in world space. One octave of long thin strokes
     // makes bright high cirrus, with a second wash in the painted look.
     vec2 streak=flow*vec2(4.3,24.)+vec2(soft,wide*1.73);
     float silk=.71*washAt(streak)+.29*washAt(streak*2.29);
     col=mix(col,sunlit,smoothstep(.55,.86,silk)*topFade*
                     (.14+.23*paint-.105*cel)*(1.-night*.9));
     vec2 p=vec2(mod(az+1.04719755-.143*phase,2.0943951)-1.04719755,h);
     p.x+=(wide-.5)*.096;
     p.y+=(soft-.5)*.056+(wide-.5)*.113;
     float edge=banks(p);
     float fade=smoothstep(.043,.202,h)*(1.-smoothstep(.69,.85,h));
     float mask=0.;
     vec3 mass;
     if(skyLook<1.5){
       // Natural and Cinema. Break contours at several scales and carry
       // some of the sun colour into the thin, translucent cloud edges.
       float small=washAt(flow*114.8)*.020+washAt(flow*198.4)*.012;
       float cloudlet=edge+(air-.50)*.213+(fine-.5)*.067+(grain-.5)*.038+small-.028;
       float cloudLight=clamp(.26+(h-.195)*1.37+(soft-.5)*.6+
                              (fine-.5)*.31+(grain-.5)*.14+glow*.28,0.,1.);
       float thin=1.-smoothstep(.006,.067,cloudlet);
       shade*=mix(vec3(1.),vec3(.62,.83,.84),cinema);
       mass=mix(shade,sunlit,clamp(cloudLight+.23*thin,0.,1.));
       float wisps=smoothstep(.59,.798,air)*.53*topFade;
       col=mix(col,mix(shade,sunlit,.78),wisps);
       mask=smoothstep(-.027,.049,cloudlet)*(.89+.10*soft);
     }else if(paint>.5){
       // Gouache. Broken dry edges, a translucent underpainting and
       // overlapping strokes kept in sky coordinates as the camera turns.
       float drag=washAt(streak*vec2(2.8,4.1));
       float pigment=.61*silk+.26*drag+.13*grain;
       float contour=edge+.103*(pigment-.5)+.046*(fine-.5);
       vec3 pastel=mix(sunlit,low,.66);
       col=mix(col,pastel,.48*fade*smoothstep(-.115,.041,contour));
       col*=.959+.082*drag;
       float depth=smoothstep(.31,.74,pigment+.48*(h-.25));
       mass=mix(mix(shade,pastel,.45),sunlit,depth);
       float rim=smoothstep(-.026,-.003,contour)*(1.-smoothstep(.001,.021,contour));
       mass=mix(mass,pastel,.73*rim);
       mask=smoothstep(-.021,.012,contour)*(.66+.31*drag);
     }else{
       // Cel. Hard-edged white crowns and two offset, flat shadow tones.
       float shape=edge+.005*(grain-.5);
       vec2 sunSide=vec2(dot(s.xz,right*cos(az)-fwd*sin(az)),s.y);
       float inner=banks(p+sunSide*.055+vec2(0.,.024));
       float band=inner+.048*(soft-.5)-.52*(h-.23);
       vec3 blue=mix(shade,vec3(.27,.54,.95),day*.90);
       mass=mix(sunlit,mix(blue,sunlit,.58),smoothstep(.030,.036,band));
       mass=mix(mass,blue,smoothstep(.078,.084,band));
       mask=smoothstep(-.0025,.0025,shape);
     }
     col=mix(col,mass,fade*mask*(1.-.82*night));
     if(storm>.0){
       float density=mix(air,silk,.26*paint);
       density=mix(density,.34+.13*floor(3.6*density),.81*cel);
       vec3 blanket=mix(zen*(.90-.36*storm),hor*1.04,smoothstep(.19,.89,density));
       col=mix(col,blanket,storm*smoothstep(.0,.125,h));
     }
   }
   gl_FragColor=vec4(mix(hor,col,smoothstep(.0,.112,h)),1.);
   #include <colorspace_fragment>
 }`
 material.needsUpdate=true
}

function syncRenderSky(){
 const u=sky.material.uniforms
 const i=lookIndex
 u.skyLook.value=i
 u.skyTime.value=time
 u.skyStorm.value=[0,.73,.86,.985,.88,.99][weather]
 // Zenith / middle sky / haze / direct cloud light.
 const palette=[
  [0x1d569f,0x5ea0d9,0xd1e7ef,0xfffdf7],
  [0x164358,0x528f9f,0xffdeaf,0xffefd6],
  [0x718fc8,0xa8c5e2,0xffc5a6,0xffefe0],
  [0x094cc7,0x1a9afa,0xb0ebff,0xffffff]
 ][i]
 ;[u.skyTop,u.skyMiddle,u.skyLow,u.skyPearl].forEach((slot,j)=>slot.value.setHex(palette[j]))
}
