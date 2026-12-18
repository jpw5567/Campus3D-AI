// Pattee reading room. Metres, Y up. Reference views: Onward State, March 2024,
// night-at-the-library-photostory-jack-anderson-jussen-11 and -12, plus
// Buchart Horn's daytime reading room view for the pierced splat and wood trim.
// The furniture dimensions and details hidden below the desks are estimates.
function readingFurniture(T, B) {
  const table = new T.Group(), chair = new T.Group(), lamp = new T.Group();
  table.name = 'Eight-place reading table';
  chair.name = 'Hoop-back Windsor armchair';
  const V = (x,y,z) => new T.Vector3(x,y,z);
  const oak = B('956338',1), edge = B('774c26',1), rail = B('704326',1);
  const walnut = B('4f301a',6), bow = B('644122',6), seat = B('58351c',6);
  const splatWood = B('5f381a',6), bead = B('4c2a18',6);
  const gold = B('937344',2), lightGold = B('b99b5b',2), bronze = B('60482a',2);
  const shade = B('168448',3), rim = B('132c1e',0), light = B('fff1b4',4);
  const dark = B('2d2926',0), slot = B('070709',0), red = B('a5341b',0);
  function part(group,geo,mat,x=0,y=0,z=0) {
    const obj = new T.Mesh(geo,mat);
    obj.position.set(x,y,z);
    group.add(obj);
    return obj;
  }
  const box = (g,m,x,y,z,w,h,d) => part(g,new T.BoxGeometry(w,h,d),m,x,y,z);
  const up = V(0,1,0);
  function lathe(g,m,x,y,z,p,n=8) {
    return part(g,new T.LatheGeometry(p.map(([h,r])=>new T.Vector2(r,h)),n),m,x,y,z);
  }
  function rod(g,m,a,b,r1,r2=r1,n=7) {
    const d=b.clone().sub(a), center=b.clone().add(a).multiplyScalar(.5);
    const o=part(g,new T.CylinderGeometry(r2,r1,d.length(),n,1,true),m,center.x,center.y,center.z);
    o.quaternion.setFromUnitVectors(up,d.normalize());
    return o;
  }
  function turned(g,m,a,b,p,n=8) {
    const delta=b.clone().sub(a);
    const h=delta.length();
    const o=lathe(g,m,a.x,a.y,a.z,p.map(([t,r])=>[t*h,r]),n);
    o.quaternion.setFromUnitVectors(up,delta.normalize());
    return o;
  }
  // Thin eased rim on the slab. Its underside meets the deeper inset apron.
  const outline=new T.Shape();
  outline.moveTo(-1.656,-.606);
  outline.lineTo(1.656,-.606);outline.lineTo(1.656,.606);
  outline.lineTo(-1.656,.606);outline.closePath();
  const top=part(table,new T.ExtrudeGeometry(outline,{depth:.031,bevelEnabled:true,
    bevelThickness:.004,bevelSize:.004,bevelSegments:2}),oak,0,.725,0);
  top.rotation.x=-Math.PI/2;
  box(table,edge,0,.715,0,3.303,.012,1.203);
  box(table,bead,0,.707,0,3.275,.004,1.175);
  box(table,rail,0,.701,0,3.25,.008,1.15);
  for (const s of [-1,1]) {
    box(table,rail,0,.673,s*.499,2.986,.048,.046);
    box(table,edge,0,.646,s*.499,2.986,.006,.052);
    box(table,rail,s*1.55,.666,0,.056,.062,.86);
    box(table,edge,s*1.55,.107,0,.050,.070,.904);
    box(table,oak,s*1.55,.145,0,.053,.006,.904);
    for (const side of [-1,1]) {
      const x=s*1.55,z=side*.487;
      box(table,edge,x,.644,z,.114,.106,.114);
      box(table,rail,x,.59,z,.116,.009,.116);
      lathe(table,edge,x,0,z,[
        [0,.038],[.014,.042],[.029,.044],[.045,.036],[.061,.037],
        [.067,.044],[.150,.044],[.159,.049],[.168,.047],[.176,.038],
        [.190,.034],[.220,.031],[.421,.044],[.462,.048],[.472,.042],
        [.482,.046],[.492,.046],[.501,.036],[.526,.044],[.55,.051],
        [.565,.049],[.578,.042],[.5855,.054]
      ],10);
    }
  }
  // One twin fixture. Its local origin is the centre of the tabletop mounting plate.
  // PSU Libraries (photo 3418536026) confirms a data port. The bezel is inferred.
  lamp.name = 'Double green reading light with power and data base';
  {
    const x=0;
    // Two-sided powered plinth, with the switch on an end face.
    box(lamp,bronze,x,.763,0,.217,.006,.174);
    box(lamp,lightGold,x,.769,0,.211,.006,.168);
    box(lamp,gold,x,.801,0,.196,.058,.154);
    box(lamp,bronze,x,.831,0,.199,.002,.156);
    box(lamp,lightGold,x,.835,0,.206,.006,.163);
    box(lamp,gold,x,.841,0,.19,.006,.147);
    for(const s of [-1,1]){
      for(const dx of [-.031,.031]){
        box(lamp,bronze,x+dx,.802,s*.078,.048,.044,.002);
        box(lamp,dark,x+dx,.802,s*.080,.041,.037,.002);
        for (const i of [-1,1]) box(lamp,slot,x+dx+i*.0065,.806,s*.0816,.0035,.012,.0012);
        box(lamp,slot,x+dx,.794,s*.0816,.005,.005,.0012);
      }
      box(lamp,bronze,x+s*.099,.803,0,.002,.042,.066);
      box(lamp,dark,x+s*.101,.803,0,.002,.036,.061);
      box(lamp,red,x+s*.104,.803,.013*s,.004,.024,.017);
      box(lamp,bronze,x+s*.103,.803,-.013*s,.003,.018,.018);
      box(lamp,slot,x+s*.105,.803,-.013*s,.0015,.011,.014);
      box(lamp,slot,x+s*.105,.809,-.013*s,.0015,.004,.007);
      for(let j=-3;j<=3;j++)box(lamp,gold,x+s*.1059,.799,-.013*s+j*.0015,.0005,.0026,.0006);
    }
    // The small dark control sits on the upper plate beside the stem.
    lathe(lamp,dark,x-.053,.844,-.017,[[0,.008],[.004,.008],[.006,.006],[.015,.006],[.016,0]],7);
    lathe(lamp,gold,x,0,0,[
      [.844,.038],[.851,.038],[.854,.026],[.861,.023],[.87,.016],
      [.879,.014],[.885,.011],[1.341,.011],[1.347,.018],[1.352,.018],
      [1.355,.021],[1.369,.021],[1.382,.016],[1.390,0]
    ],10);
    for(const s of [-1,1]){
      const cx=x+s*.256;
      rod(lamp,gold,V(x,1.365,0),V(cx,1.365,0),.007,.007,8);
      for(const loc of [.028,.231]) turned(lamp,lightGold,V(x+s*(loc-.007),1.365,0),
        V(x+s*(loc+.007),1.365,0),[[0,.007],[.2,.011],[.8,.011],[1,.007]],8);
      lathe(lamp,bronze,cx,0,0,[
        [1.264,.054],[1.28,.054],[1.289,.037],[1.305,.033],
        [1.318,.019],[1.322,.014],[1.352,.014],[1.355,.016],
        [1.372,.016],[1.379,.012],[1.382,0]
      ],10);
      lathe(lamp,lightGold,cx,0,0,[[1.267,.053],[1.268,.057],[1.275,.057],[1.276,.053]],12);
      // Each lamp is one brass post carrying two opaque-topped, flared shades.
      lathe(lamp,shade,cx,0,0,[
        [1.155,.126],[1.166,.122],[1.256,.063],[1.265,.055],[1.267,.049]
      ],18);
      lathe(lamp,rim,cx,0,0,[[1.158,.121],[1.15,.122],[1.15,.126],[1.153,.128],[1.158,.128],[1.16,.124]],18);
      part(lamp,new T.CylinderGeometry(.1215,.1215,.003,18),light,cx,1.157,0);
    }
  }
  for(const part of lamp.children)part.position.y-=.760;
  lamp.updateMatrixWorld(true);
  // Pattee, April 2022, foreground of the 4032 px Onward State desk view.
  // Two bent bands with eased rectangular edges, not tubular bent rods.
  function band(pts,steps,halfWidth,halfDepth,upward){
    const path=new T.CatmullRomCurve3(pts),p=[],idx=[];
    const r=.0034, w=halfWidth,d=halfDepth;
    const ring=[[-w+r,-d],[w-r,-d],[w,-d+r],[w,d-r],[w-r,d],[-w+r,d],[-w,d-r],[-w,-d+r]];
    for(let j=0;j<=steps;j++){
      const c=path.getPointAt(j/steps),t=path.getTangentAt(j/steps);
      const thin=V(...(upward?[0,-.18,1]:[0,1,0]));
      const wide=V(0,0,0).crossVectors(thin,t).normalize();
      thin.crossVectors(t,wide).normalize();
      const flare=upward?1-.15*Math.sin(j*Math.PI/steps):1+.14*Math.pow(Math.abs(2*j/steps-1),7);
      for(const [a,b] of ring) p.push(...c.clone().addScaledVector(wide,a*flare).addScaledVector(thin,b).toArray());
      if(j>0)for(let i=0;i<8;i++){
        const k=8*(j-1)+i,l=8*(j-1)+(i+1)%8;
        idx.push(k,l,k+8,l,l+8,k+8);
      }
    }
    const base=8*steps;
    for(let i=1;i<7;i++)idx.push(0,i+1,i,base,base+i,base+i+1);
    const g=new T.BufferGeometry();
    g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(idx);g.computeVertexNormals();
    part(chair,g,bow);
  }
  const plank=lathe(chair,seat,0,0,-.02,[
    [.398,0],[.398,.239],[.402,.254],[.410,.261],[.437,.261],
    [.445,.253],[.445,.223],[.436,.148],[.431,0]
  ],32);
  plank.scale.z=.895;
  // Slightly broaden the saddle toward the front. Keep its back curved.
  const pos=plank.geometry.attributes.position;
  for(let i=0;i<pos.count;i++){
    const z=pos.getZ(i),x=pos.getX(i);
    pos.setX(i,x*(1+.086*Math.max(0,-z/.26)));
    if(z<0)pos.setZ(i,z*(1+.34*Math.pow(x/.261,2)));
  }
  plank.geometry.computeVertexNormals();
  const leg=[[0,0],[0,.014],[.014,.014],[.02,.013],[.159,.018],[.17,.0175],[.18,.019],
    [.30,.023],[.323,.020],[.343,.024],[.366,.026],[.38,.022],[.406,.019],
    [.419,.022],[.43,.021],[.45,.023],[.495,.025],[.56,.022],[.698,.015],
    [.736,.015],[.754,.019],[.781,.021],[.804,.018],[.827,.023],[.85,.024],[1,.025]];
  const railProfile=[[0,.011],[.22,.014],[.366,.015],[.37,.0138],[.385,.015],
    [.615,.015],[.63,.0138],[.634,.015],[.78,.014],[1,.011]];
  for(const s of [-1,1]){
    for(const f of [-1,1]){
      const foot=turned(chair,walnut,V(.211*s,.0052,.2575*f-.0005),V(.153*s,.407,.124*f-.021),leg,9);
      const vertices=foot.geometry.attributes.position;
      const q=foot.quaternion, inv=q.clone().invert();
      for(let i=0;i<vertices.count;i++){
        const point=V().fromBufferAttribute(vertices,i);
        if(point.y>1e-6) continue;
        point.applyQuaternion(q).setY(-foot.position.y).applyQuaternion(inv);
        vertices.setXYZ(i,point.x,point.y,point.z);
      }
      foot.geometry.computeVertexNormals();
    }
    turned(chair,walnut,V(s*.194,.12,-.225),V(s*.194,.12,.214),railProfile,8);
    // The photograph resolves one broad fore support, with no turned vase.
    turned(chair,bow,V(.208*s,.421,-.108),V(.256*s,.617,-.142),[[0,.018],[.24,.017],[.60,.014],[1,.016]],8);
    rod(chair,bow,V(.182*s,.424,.121),V(.191*s,.631,.153),.009);
    for(const dx of [.080,.151]){
      const phi=Math.asin(dx/.236);
      const z=.13+.113*Math.cos(phi);
      const y=.677+.237*Math.cos(phi);
      const ab=V(dx*s,.636,.21*Math.sqrt(1-Math.pow(dx/.272,2)));
      rod(chair,walnut,V(dx*s*.91,.43,.17-1.34*dx*dx),ab,.009,.008);
      rod(chair,bow,ab,V(dx*s,y,z),.0085,.007);
    }
  }
  // Two transverse rails at the same height join the side stretchers.
  // A third, higher rail runs directly between the two rear legs.
  for(const z of [-.095,.08])turned(chair,walnut,V(-.194,.12,z),V(.194,.12,z),railProfile,8);
  turned(chair,walnut,V(-.183,.198,.183),V(.183,.198,.183),railProfile,8);
  const arms=[V(-.258,.621,-.174),V(-.272,.620,-.061)];
  for(let i=0;i<=14;i++){
    const t=i*Math.PI/14;
    arms.push(V(-.272*Math.cos(t),.622+.014*Math.sin(t),.21*Math.sin(t)));
  }
  arms.push(V(.272,.620,-.061),V(.258,.621,-.174));
  band(arms,30,.021,.0115,false);
  for(const s of [-1,1])part(chair,new T.SphereGeometry(.023,8,5),bow,s*.258,.621,-.174).scale.set(1,.497,.74);
  const arch=[V(-.217,.421,.074),V(-.236,.616,.114)];
  for(let i=0;i<=16;i++){
    const t=i*Math.PI/16;
    arch.push(V(-.236*Math.cos(t),.677+.237*Math.sin(t),.13+.113*Math.sin(t)));
  }
  arch.push(V(.236,.616,.114),V(.217,.421,.074));
  band(arch,32,.013,.020,true);
  // The center board is divided at the arm bow. Only the upper part is pierced.
  function splat(profile,y,z,a,carved){
    const outline=new T.Shape();
    outline.moveTo(-profile[0][1],0);
    for(const [h,r] of profile)outline.lineTo(r,h);
    for(const [h,r] of profile.slice().reverse())outline.lineTo(-r,h);
    outline.closePath();
    if(carved){
      const hole=new T.Path();
      hole.moveTo(0,.018);
      for(const [u,v] of [[-.008,.048],[-.014,.082],[-.017,.105],[-.014,.119],[-.012,.124],[-.015,.13],[-.015,.14],[-.010,.148],[0,.178],
                 [.010,.148],[.015,.14],[.015,.13],[.012,.124],[.014,.119],[.017,.105],[.014,.082],[.008,.048]])hole.lineTo(u,v);
      hole.closePath();outline.holes.push(hole);
    }
    const m=part(chair,new T.ExtrudeGeometry(outline,{depth:.017,bevelEnabled:true,bevelThickness:.0016,bevelSize:.001,bevelSegments:1}),splatWood,0,y,z);
    m.rotation.x=a;
  }
  splat([[0,.047],[.018,.046],[.03,.036],[.067,.029],[.123,.028],[.163,.034],[.186,.043],[.199,.043]],.431,.166,.193,false);
  splat([[0,.045],[.012,.045],[.022,.039],[.049,.038],[.101,.048],[.126,.049],[.151,.044],
       [.178,.033],[.192,.029],[.205,.032],[.226,.044],[.243,.046],[.262,.046]],.644,.2,.135,true);

  table.updateMatrixWorld(true);
  chair.updateMatrixWorld(true);
  return {table,chair,lamp};
}
