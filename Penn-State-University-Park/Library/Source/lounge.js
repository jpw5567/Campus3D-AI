// Reading room lounge, in metres. Photo cues: Image-from-iOS-15.jpg and
// night-at-the-library-photostory-jack-anderson-jussen-11.jpg. The 2022 view
// chairRefs/seat22b.jpg shows the rolled ends and two apron rings. Sizes estimated.
// Forward is -Z. Return bare prototypes so all placements can share geometry.
function readingLounge(T,B) {
  const tau=2*Math.PI, group=name=>{const g=new T.Group();g.name=name;return g};
  const wood=B('956238',1), edge=B('6c4125',6), dark=B('3d291e',6), brass=B('ad9565',2);
  const add=(root,geo,m,x=0,y=0,z=0)=>{
    const o=new T.Mesh(geo,m);o.position.set(x,y,z);root.add(o);return o;
  };
  function surface(root,m,p,tri){
    const g=new T.BufferGeometry();
    g.setAttribute('position',new T.Float32BufferAttribute(p,3));
    g.setIndex(tri);g.computeVertexNormals();return add(root,g,m);
  }
  function rod(root,m,r1,r2,a,b,n=9){
    const v=new T.Vector3(...a), w=new T.Vector3(...b), d=w.clone().sub(v);
    const o=add(root,new T.CylinderGeometry(r2,r1,d.length(),n),m);
    o.position.addVectors(v,w).multiplyScalar(.5);
    o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.normalize());return o;
  }
  function lathe(root,m,r0,r1,y,h,n=28){
    return add(root,new T.CylinderGeometry(r1,r0,h,n),m,0,y+h*.5,0);
  }
  // Cross sections give the seat a crown, turned-under edges and inset seams.
  function cushion(root,m,cx,cz,w,d,sections,round=.33,arch=0,n=24){
    const p=[],tri=[],sp=v=>Math.abs(v)<1e-10?0:Math.sign(v)*Math.pow(Math.abs(v),round);
    for(let j=0;j<sections.length;j++){
      const [y,r,t,lean=0,bow=0,fold=0]=sections[j];
      for(let i=0;i<n;i++){
        const a=tau*i/n, x=sp(Math.cos(a)), z=sp(Math.sin(a));
        // Small tucks on the front of the backrest taper off before the crown.
        const tuck=fold && z<0 ? fold*Math.exp(-Math.pow((Math.abs(x)-.478)/.065,2)):0;
        p.push(cx+x*w*.5*r,y-arch*bow*x*x,cz+z*d*.5*t+lean+tuck);
        if(j){let h=(j-1)*n+i,k=(j-1)*n+(i+1)%n;tri.push(h,h+n,k,k,h+n,k+n)}
      }
    }
    const last=(sections.length-1)*n;
    for(let i=1;i<n-1;i++)tri.push(0,i,i+1,last,last+i+1,last+i);
    return surface(root,m,p,tri);
  }
  function feet(g,x,z){
    for(const sx of [-x,x])for(const sz of [-z,z])
      add(g,new T.BoxGeometry(.057,.063,.057),dark,sx,.0315,sz);
  }
  function chair(name,m,shadow){
    const g=group(name);feet(g,.36,.312);
    // The seat plinth stops between the side panels. Its ends form the two
    // visible vertical joints below the front corners of the loose cushion.
    cushion(g,shadow,0,.003,.635,.822,[
      [.041,.93,.93],[.052,.995,.994],[.077,1,1],
      [.231,1,1],[.254,.986,.982],[.262,.917,.936]],.235,0,20);
    cushion(g,m,0,-.106,.62,.64,[
      [.26,.86,.9],[.267,.957,.963],[.278,.982,.984],[.304,.997,.998],
      [.35,1,1],[.385,.994,.995],[.395,.981,.985],
      [.398,.988,.992],[.402,.984,.987],[.404,.972,.975],
      [.415,.921,.928],[.424,.778,.774],[.426,.49,.52]],.293);
    // The yoke narrows at the shoulders into a continuous soft arch.
    cushion(g,m,0,.296,.741,.22,[
      [.24,.89,.88,-.018],[.281,.974,.991,-.018],
      [.422,.993,1,-.015,0,.003],[.516,1,1,-.011,0,.014],
      [.621,.997,.996,.002,.19,.019],[.702,.963,.965,.01,.5,.016],
      [.765,.897,.926,.016,.85,.007],[.822,.748,.82,.02,.93,.002],
      [.861,.516,.631,.022,.83],[.881,.303,.373,.022,.41],
      [.887,.087,.144,.022,.1]],.843,.074,44);
    for (const s of [-1,1]) {
      cushion(g,m,s*.379,.002,.139,.824,[
        [.041,.86,.93],[.05,.944,.98],[.077,.99,.995],[.382,1,1],
        [.433,.974,.997],[.508,.922,.987],[.523,.86,.942]],.25,0,16);
      // Cross-section along the roll, including the lip and recessed front cap.
      const roll=cushion(g,m,s*.378,0,.177,.203,[
        [-.425,.57,.6],[-.422,.794,.808],[-.417,.877,.887],
        [-.412,.91,.92],[-.408,.945,.955],[-.404,.937,.948],
        [-.393,.976,.977],[-.371,.993,.995],[-.2,1,1],[.13,.997,1],
        [.353,.975,.98],[.39,.925,.933],[.407,.773,.815],[.4175965,.52,.6]],.88,0,20);
      roll.rotation.x=Math.PI/2;
      roll.position.y=.542;
    }
    return g;
  }
  function foot(name,m,shadow){
    const g=group(name);feet(g,.273,.226);
    cushion(g,shadow,0,0,.726,.615,[
      [.04,.921,.914],[.049,.971,.968],[.07,.99,.989],[.217,1,1],
      [.24,.991,.991],[.25,.968,.967],[.255,.896,.89]],.263);
    cushion(g,m,0,0,.73,.62,[
      [.254,.843,.858],[.258,.923,.933],[.264,.951,.959],
      [.273,.976,.978],[.287,.993,.992],[.322,1,1],
      [.354,.996,.998],[.376,.981,.981],[.381,.975,.974],
      [.384,.982,.981],[.388,.978,.976],[.39,.964,.963],
      [.399,.923,.921],[.408,.844,.844],[.415,.535,.545]],.341,0,32);
    return g;
  }
  function table(){
    const g=group('Lounge occasional table');
    // The inset lip is directly under the thin top. The two wooden apron bands
    // below the lip are open right through, with a small spacer in each bay.
    function band(m,ri,ro,y,h) {
      const p=[[ri,y],[ro-.003,y],[ro,y+.003],[ro,y+h-.002],
        [ro-.002,y+h],[ri,y+h],[ri,y]];
      add(g,new T.LatheGeometry(p.map(([r,h])=>new T.Vector2(r,h)),28),m);
    }
    lathe(g,edge,.293,.293,.53,.01,32);
    add(g,new T.LatheGeometry([[.293,.54],[.296,.54],[.302,.544],
      [.304,.558],[.301,.56],[0,.56]].map(([r,h])=>new T.Vector2(r,h)),32),wood);
    band(wood,.272,.303,.522,.008);
    band(wood,.252,.29,.48,.042);
    band(wood,.253,.29,.425,.024);
    for(let i=0;i<4;i++){
      const a=tau*(i+.5)/4,x=.273*Math.cos(a),z=.273*Math.sin(a);
      const u=.27*Math.cos(a+tau/8),v=.27*Math.sin(a+tau/8);
      rod(g,brass,.008,.008,[u,.449,v],[u,.48,v],8);
      // Square upper leg, then narrow toward the floor below the low ring.
      const upper=add(g,new T.BoxGeometry(.046,.097,.046),wood,x,.4735,z);
      upper.rotation.y=-a;
      const leg=add(g,new T.CylinderGeometry(.046/Math.SQRT2,.016/Math.SQRT2,.425,4),
        wood,x,.2125,z);
      leg.rotation.y=-a+Math.PI/4;
    }
    return g;
  }
  const leaves=['24442b','375b31','234e33','3f622f','2a522e'].map(c=>B(c,0));
  const stem=B('53492a',1),planter=B('742c2e',0),rim=B('502122',0),soil=B('2b231e',0);
  function plant(big){
    const g=group(big?'Cane plant':'Rubber plant'),h=big?.345:.277,r=big?.17:.152;
    lathe(g,rim,.84*r,.86*r,0,.028);
    lathe(g,planter,.86*r,r,.028,h-.056);
    lathe(g,rim,r*1.025,r*1.025,h-.028,.028);
    lathe(g,soil,.933*r,.933*r,h,.005);
    // Cupped leaves have a raised midrib and separate lower faces. Use
    // explicit faces so the shared scene materials can remain single-sided.
    const trays=leaves.map(()=>[[],[]]);
    function blade(a,x,y,z,len,width,lift,drop,col) {
      const [p,t]=trays[col], c=Math.cos(a), s=Math.sin(a),n=5;
      for (let side=0;side<2;side++){
        const start=p.length/3;
        for(let i=0;i<=n;i++){
          const q=i/n, scale=i===n?.017:Math.pow(Math.sin(Math.PI*(.08+.92*q)),big?.78:.52);
          const w=width*scale, d=len*q, v=y+lift*q-drop*q*q;
          for(let j=-1;j<=1;j++)p.push(x+c*d-s*j*w,v-(j?scale*width*.27:0),z+s*d+c*j*w);
          if(i)for(let j=0;j<2;j++){
            let b=start+(i-1)*3+j;
            if(side)t.push(b,b+3,b+1,b+1,b+3,b+4);
            else t.push(b,b+1,b+3,b+1,b+4,b+3);
          }
        }
      }
    }
    for(let j=0;j<3;j++){
      const a=j*2.1,x=Math.cos(a)*.081,z=Math.sin(a)*.081;
      const top=(big?[1.968,1.51,1.052]:[1.221,.944,.735])[j];
      rod(g,stem,.023,.011,[x*.54,h,z*.54],[x,top,z]);
      const count=big?19:12;
      for(let i=0;i<count;i++){
        const t=i/(count-1),alpha=i*2.39996+a;
        const len=.144+.144*t+.041*Math.sin(i*1.7)**2;
        blade(alpha,x,top-t*(big?.42:.39),z,len,big?.028:.068,
              (big?.362:.177)-.15*t,(big?.082:.04)+(big?.472:.18)*t,
              (j+3*i)%leaves.length);
      }
    }
    trays.forEach(([p,t],i)=>surface(g,leaves[i],p,t));
    return g;
  }
  const blue=B('304f7e',5), navy=B('293f65',5), terra=B('af5736',5),rust=B('914225',5);
  return {blue:chair('Blue lounge chair',blue,navy),orange:chair('Orange lounge chair',terra,rust),
          blueFoot:foot('Blue ottoman',blue,navy),orangeFoot:foot('Orange ottoman',terra,rust),
          round:table(),tall:plant(true),short:plant(false)};
}
