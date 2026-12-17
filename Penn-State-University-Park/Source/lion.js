// Campus sculpture in local metres. The long axis runs northeast (+x).
// The sculpture faces southwest (-x) with its muzzle turned toward +z.
// Proportions estimated from the OPP10 plinth and public reference views.
function nittanyLion(){
 const {sin,cos,PI,hypot}=Math
 const rock='d3bd9e',sun='ddc8ab',gold='cfb599',low='bb9f82',shade='a68a70'
 // Contoured plinth in stacked sandstone courses. The top surface of the
 // integral limestone bed inclines upward under the reaching paw.
 function bed(x0,x1,z0,z1,low,high,c,d=.055){
  function ring(f,top){
   const a=x0+f,b=x1-f,u=z0+f,v=z1-f
   return [[a+d,u],[b-d,u],[b,u+d],[b,v-d],[b-d,v],[a+d,v],[a,v-d],[a,u+d]].map(([x,z])=>[x,top?high(x):low(x),z])
  }
  const b=ring(0,false),t=ring(.008,true)
  for(let j=0;j<8;j++){
   const k=(j+1)%8
   quad(b[j],b[k],t[k],t[j],c,'stone')
   // The single limestone top has no mortar joints. Preserve the stone
   // texture on the vertical plinth faces without stretching it over the fan.
   if(j>0&&j<7)tri(t[0],t[j],t[k],c)
  }
 }
 const levels=[-1,.142,.271,.392,.536]
 const slope=x=>.891-.141*x
 const pad=x=>.516-.052*x
 // Recess a dark mortar bed under the bevels between stacked blocks.
 bed(-1.506,1.433,-.632,.632,x=>-1,x=>.501-.052*x,'877965',.04)
 for(let j=0;j<4;j++){
  const split=j%2?.04:-.273
  for(const [a,b]of [[-1.54,split],[split+.004,1.467]]){
   bed(a,b,-.661,.661,x=>levels[j]-.052*x,x=>levels[j+1]-.052*x-.006,['958773','b6a389','a69884','bcaa90'][j],.036)
  }
 }
 for(let s of [-1,1]){
  const a=s===1?-.624:-1.67
  bed(a+.035,a+.572,.627,.858,x=>-1,x=>.5-.04*x,'877965')
  for(let i=0;i<3;i++)bed(a,a+.607,.605,.883,x=>[-1,.207,.349][i]-.04*x,x=>[.204,.345,.531][i]-.04*x,['8e7d6e','ad9a85','a89980'][i])
 }
 bed(-1.475,1.367,-.546,.536,pad,x=>slope(x)-.042,'bca78d',.079)
 bed(-1.453,1.351,-.537,.523,x=>slope(x)-.043,slope,'d6c0a3',.102)
 // Swept oval sections. Keep the changing shoulder and flank silhouette
 // in the geometry. No billboard or transparent cutouts.
 function coat(rings,c){
  const n=rings[0].length
  for(let j=0;j<n;j++){
   const k=(j+1)%n
   for(let i=1;i<rings.length;i++){
    const a=rings[i-1],b=rings[i]
    tri(a[j],a[k],b[k],c);tri(b[k],b[j],a[j],c)
   }
   if(j>0&&j<n-1){
    const q=rings.at(-1)
    tri(rings[0][0],rings[0][k],rings[0][j],c)
    tri(q[0],q[j],q[k],c)
   }
  }
 }
 const circle=(n,f)=>Array.from({length:n},(_,j)=>f(cos(j*2*PI/n),sin(j*2*PI/n)))
 function body(profile,c,axis=(x,y,z)=>[x,y,z],n=12){
  coat(profile.map(([x,y,z,h,w])=>circle(n,(a,b)=>axis(x,y+h*a,z+w*b))),c)
 }
 function limb(profile,c=rock,n=9){
  coat(profile.map(([x,y,z,r,w],i)=>{
   const a=profile[Math.max(0,i-1)],b=profile[Math.min(profile.length-1,i+1)]
   let u=b[0]-a[0],v=b[1]-a[1],l=hypot(u,v)||1
   return circle(n,(f,g)=>[x-v/l*f*r,y+u/l*f*r,z+g*(w||r)])
  }),c)
 }
 body([[-1.065,1.526,.016,.168,.158],[-.93,1.572,.01,.258,.245],[-.731,1.552,-.011,.317,.296],[-.571,1.539,0,.359,.358],[-.386,1.522,.003,.352,.336],[-.11,1.487,-.011,.325,.289],[.258,1.423,-.012,.301,.267],[.517,1.369,-.018,.29,.254],[.737,1.292,-.009,.313,.302],[.854,1.273,-.032,.286,.257],[.982,1.276,-.031,.207,.177],[1.067,1.246,-.028,.106,.096]],rock)
 // Foreleg on the near side carries the chest high. Opposite leg reaches
 // forward to the near edge of the sloping slab.
 limb([[-.715,1.646,.169,.138],[-.553,1.537,.231,.194,.193],[-.424,1.475,.298,.175,.166],[-.349,1.403,.322,.129,.132],[-.318,1.228,.357,.102],[-.318,1.039,.365,.09],[-.379,.985,.387,.071]],rock)
 limb([[-.596,1.5,-.197,.15],[-.464,1.32,-.246,.172],[-.528,1.16,-.248,.133],[-.808,1.138,-.229,.113],[-1.124,1.15,-.214,.092],[-1.22,1.137,-.188,.092]],rock)
 function paw(x,z,s=1){
  const y=slope(x)
  oval(x+.046,y+.051,z,.146*s,.084*s,.135*s,rock,9,5)
  for(let i=0;i<4;i++){
   const u=x-(.063-.018*Math.abs(1.5-i))*s,v=z+(i-1.5)*.066*s
   oval(u,y+.033,v,.071*s,(.086-.008*Math.abs(1.5-i))*s,.044*s,sun,8,5)
  }
 }
 paw(-.415,.376);paw(-1.297,-.193,1.06)
 // Hind legs fold back along the plinth. The tail curves underneath.
 for(let s of [-1,1]){
  const d=s>0?0:-.179
  limb([[.803,1.483,.105*s,.158],[.744,1.341,.163*s,.216,.185],[.671,1.149,.191*s,.187,.167],[.725,1.053,.25*s,.162,.143],[.898,1.022,.292*s,.131],[1.015+d,1.023,.294*s,.1],[1.012+d,.938,.314*s,.081],[.976+d,.821-d*.14,.357*s,.075]],rock)
  paw(.904+d,.362*s,.944)
  body([[.197,1.308,.189*s,.08,.043],[.358,1.313,.226*s,.151,.054],[.526,1.266,.226*s,.173,.061],[.692,1.208,.191*s,.107,.067]],rock)
 }
 limb([[.791,1.446,-.051,.12],[.986,1.371,-.075,.121],[1.135,1.231,-.117,.111],[1.198,1.06,-.123,.095],[1.171,.853,-.077,.094],[1.039,.781,-.015,.086],[.772,.832,.028,.087],[.471,.882,.017,.079],[.293,.921,-.025,.075],[.202,.93,-.037,.042]],gold)
 // Slightly lowered, turned head. Build in the frame of the face.
 const theta=.722,u=cos(theta),v=sin(theta)
 function head(x,y,z){return [-.977+x*u+z*v,1.539+y,.048-x*v+z*u]}
 const facet=(x,y,z,a,b,d,c,n=10)=>oval(...head(x,y,z),a,b,d,c,n,6)
 body([[-.399,-.105,0,.036,.078],[-.349,-.079,0,.103,.131],[-.265,-.053,0,.153,.159],[-.204,-.005,0,.214,.217],[-.116,.012,0,.247,.252],[.004,.012,0,.26,.272],[.155,.007,0,.235,.246],[.235,.007,0,.167,.172]],rock,head,16)
 for(const s of [-1,1]){
  // Rounded ears with recessed triangular bowls. Eye socket, eyelid, brow.
  const a=head(-.076,.165,.16*s),b=head(-.099,.111,.27*s),d=head(.032,.192,.273*s),e=head(-.102,.275,.284*s),f=head(-.086,.289,.237*s),g=head(.029,.153,.141*s)
  tri(a,b,e,rock);tri(a,e,f,sun);tri(b,d,e,gold);tri(d,f,e,sun);tri(f,d,g,rock);tri(f,g,a,rock);tri(g,d,b,rock)
  tri(head(-.093,.162,.206*s),head(-.107,.131,.258*s),head(-.105,.255,.271*s),shade)
  facet(-.223,.045,.124*s,.061,.054,.066,'ad9170')
  facet(-.246,.042,.133*s,.043,.04,.041,sun)
  const q=[[-.261,.066,.066],[-.243,.095,.103],[-.213,.103,.149],[-.187,.082,.184],[-.161,.044,.196]]
  for(let j=0;j<q.length-1;j++){
   const pt=i=>head(q[i][0],q[i][1],q[i][2]*s)
   rod(pt(j),pt(j+1),j>1?.021:.023,sun,6)
  }
  facet(-.305,-.114,.059*s,.102,.081,.088,rock)
  facet(-.394,-.082,.042*s,.014,.009,.018,'9d866a')
  rod(head(-.392,-.149,.006*s),head(-.308,-.166,.095*s),.006,'957b60',5)
 }
 facet(-.279,-.181,0,.11,.067,.106,gold)
 tri(head(-.401,-.056,-.058),head(-.401,-.056,.058),head(-.411,-.101,0),'af9273')
 rod(head(-.404,-.105,0),head(-.394,-.157,0),.008,'9f8161',5)
}
