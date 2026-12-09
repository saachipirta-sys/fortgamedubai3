import streamlit as st

st.set_page_config(page_title="Sands of Al Fahidi", page_icon="🏰", layout="wide")

game = r"""
<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Aladin&family=Aref+Ruqaa&family=Amiri:ital@0;1&display=swap" rel="stylesheet">
<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"></script>
<style>
*{box-sizing:border-box;-webkit-user-select:none;user-select:none}
body{margin:0;font:17px Amiri,serif;color:#3a2414;background:#e9d3a6}
#app{display:flex;height:780px;border:6px double #8a5a24;position:relative;overflow:hidden}
#view{flex:1;position:relative;min-width:0}
canvas{display:block;touch-action:none}
#side{width:280px;overflow-y:auto;scrollbar-gutter:stable;padding:8px 10px;background:#f4e3bd;border-left:4px double #8a5a24}
h1,h2,h3{font-family:Aladin,cursive;color:#8c2f1b;margin:8px 0 3px;font-weight:400}
h3 small{font:14px Amiri,serif;color:#12615f}
button{font:16px Amiri,serif;background:#fff4d8;color:#3a2414;border:2px solid #a8732f;border-radius:16px 16px 6px 6px;padding:4px 10px;margin:2px;cursor:pointer;min-height:36px}
button.on{background:#12615f;color:#fff4d8}
#tray{background:#ecd6a2;border:2px solid #a8732f;border-radius:10px;overflow:hidden}
#tray canvas{cursor:grab}
.hint{font-size:14px;margin:3px 0}
.float{position:absolute;left:8px;background:#f4e3bdee;border:2px solid #a8732f;border-radius:10px;padding:4px 10px;font-size:15px}
.screen{position:absolute;inset:0;background:radial-gradient(#f8eac6,#d9b878);display:flex;align-items:center;justify-content:center;z-index:5;padding:10px}
.card{max-width:560px;max-height:100%;overflow:auto;text-align:center;border:8px double #8c2f1b;border-radius:200px 200px 14px 14px;padding:56px 26px 18px;background:#fff4d8}
.card h1{font-size:42px}.card li{text-align:left;margin:6px 0}
[hidden]{display:none!important}
@media(max-width:700px){
 #app{flex-direction:column}#view{flex:none;height:360px}
 #side{width:100%;flex:1;border-left:0;border-top:4px double #8a5a24}
 button{min-height:42px}.card{padding:48px 16px 14px;font-size:16px}.card h1{font-size:34px}}
</style></head><body>
<div id="app">
 <div id="view">
  <div class="float" style="top:8px"><b id="wname"></b> · <span id="count"></span></div>
  <div class="float" id="sel" style="top:50px" hidden><button id="del">↩ Put back in tray</button></div>
  <div class="float" id="tip" style="bottom:8px;right:8px;left:auto"></div>
 </div>
 <div id="side">
  <h3>1. Pick up a piece <small id="left"></small></h3>
  <div id="tray"></div>
  <div class="hint">Touch a piece and drag it onto the sand. Drag it back here to put it away.</div>
  <h3>2. Dress your stones</h3><div id="mats"></div>
  <h3>3. Travel through time</h3><div id="ages"></div>
  <h3>4. Call the weather</h3><div id="weathers"></div>
  <h3>Look around</h3><button id="zin">＋ Closer</button><button id="zout">－ Farther</button><button id="spin">⟳ Spin</button><button id="music">♫ Music on</button>
  <h3>When you are ready</h3><button id="finish">📜 Hear the fort's tale</button><button id="clear">Fresh sand</button>
 </div>
 <div class="screen" id="welcome"><div class="card">
  <div style="font:32px 'Aref Ruqaa',serif">أهلاً وسهلاً</div><h1>Sands of Al Fahidi</h1>
  <p>Welcome, traveller. It is 1787, the creek glitters, and the sand is waiting for a builder. Will it be you?</p>
  <button id="next">Show me how ➜</button></div></div>
 <div class="screen" id="help" hidden><div class="card"><h2>How to build your dream</h2><ul>
  <li><b>Pick up</b> a piece from the tray (on the right, or below the view on a phone) and <b>drag it onto the sand</b>. You have 1 gate, 2 towers, 4 living blocks, 2 palms and 3 oases.</li>
  <li><b>Place them close</b> and walls grow between them by themselves. Too far apart and they stay separate.</li>
  <li><b>Move</b> a piece by dragging it. To put one away, tap it and press <b>Put back</b>, or drag it back to the tray.</li>
  <li><b>Look around</b> by dragging empty sand. Scroll or pinch to zoom.</li>
  <li><b>A true fort</b> joins a gate, 2 towers and 2 living blocks, with an oasis and a palm.</li></ul>
  <button id="start">✨ Start building</button></div></div>
 <div class="screen" id="tale" hidden><div class="card"><h2>The tale of Al Fahidi Fort</h2>
  <p>Raised from 1787 with coral stone and gypsum, it is Dubai's oldest standing building. It guarded the town by the Creek, served as the seat of government, became Dubai's first museum in 1971 and reopened after restoration in November 2026.</p>
  <h3>Whispers about Dubai</h3><ul><li>Pearl divers and traders shaped the town long before oil.</li><li>Abra boats still ferry people across the Creek.</li><li>Wind towers cooled homes before air conditioning.</li><li>Burj Khalifa rises 828 metres.</li></ul>
  <p><i>Your materials, weather and far futures are imagination, not history.</i></p><button id="back">Back to my fort</button></div></div>
</div>
<script>
const $=id=>document.getElementById(id), T=THREE;
const scene=new T.Scene(), cam=new T.PerspectiveCamera(50,1,.1,600);
const ren=new T.WebGLRenderer({antialias:true}); ren.setPixelRatio(Math.min(devicePixelRatio,2)); $("view").prepend(ren.domElement);
const cv=ren.domElement;
const hemi=new T.HemisphereLight(0xffffff,0xb08850,.7), light=new T.DirectionalLight(0xfff0cc,.8);
light.position.set(30,40,20); scene.add(hemi,light);
const geo={box:new T.BoxGeometry(1,1,1),cyl:new T.CylinderGeometry(1,1,1,20),ball:new T.SphereGeometry(1,12,10)};
const cache={};
const paint=c=>cache[c]||(cache[c]=new T.MeshLambertMaterial({color:c}));
function mesh(g,c,sx,sy,sz,x,y,z,p){const m=new T.Mesh(geo[g],paint(c));m.scale.set(sx,sy,sz);m.position.set(x,y,z);p.add(m);return m;}
mesh("cyl",0xdcb878,60,1,60,0,-.5,0,scene);
for(let i=0;i<14;i++){const a=i*.45;mesh("ball",0xd2aa68,12,3+i%3,9,Math.cos(a)*55,-1,Math.sin(a)*55,scene);}

// 12 free pieces: 7 for the fort (1 gate, 2 towers, 4 living blocks), 2 palms, 3 oases
const SET=["gate","tower","tower","block","block","block","block","palm","palm","water","water","water"];
const MATS={Sandstone:0xd9a964,Marble:0xf2eee4,"Grey stone":0x8e908c,"Coral stone":0xd89a80};
const AGES=["Today","+400 years","+1000 years","+3000 years"];
let mat="Sandstone",age=0,chosen=null,drag=null,links=new T.Group();
const items=SET.map((type,i)=>({type,id:i+1,slot:i,placed:false,x:0,z:0,g:null,tg:null}));
scene.add(links);
const ring=new T.Mesh(new T.TorusGeometry(2.6,.12,8,40),new T.MeshBasicMaterial({color:0x12c4b8}));
ring.rotation.x=Math.PI/2; ring.visible=false; scene.add(ring);
const noise=n=>Math.abs(Math.sin(n*91.7))%1;
const stone=a=>new T.Color(MATS[mat]).lerp(new T.Color(0x4d4034),a*.2).getHex();

function body(p,g,w,h,d,x,z,s,a){
  if(a===3)h*=.25+noise(s)*.4; else if(a===2)h*=.75+noise(s)*.2;
  mesh(g,stone(a),w,h,d,x,h/2,z,p); return h;
}
function teeth(p,w,h,z,a){if(a<2)for(let x=-w/2+.3;x<w/2;x+=1)mesh("box",stone(a),.5,.5,.5,x,h+.25,z,p);}
function build(type,s,a){
  const g=new T.Group();
  if(type==="gate"){const h=body(g,"box",4.5,4.2,1.8,0,0,s,a);teeth(g,4.5,h,.5,a);
    const d=Math.min(2.2,h*.6);mesh("box",0x4a2a12,1.6,d,2,0,d/2,0,g);
    mesh("cyl",0x4a2a12,.8,2,.8,0,d,0,g).rotation.x=Math.PI/2;}
  if(type==="tower"){const h=body(g,"cyl",1.9,6.5,1.9,0,0,s,a);
    if(a<2){for(let i=0;i<10;i++)mesh("box",stone(a),.5,.6,.5,Math.cos(i*.628)*1.65,h+.3,Math.sin(i*.628)*1.65,g);
      mesh("box",0x555555,.1,2.5,.1,0,h+1.2,0,g);mesh("box",0xb3261e,1.2,.7,.08,.6,h+2.1,0,g);}}
  if(type==="block"){const h=body(g,"box",5,3.6,4,0,0,s,a);
    if(a<2){[2,-2].forEach(z=>mesh("box",stone(a),5.2,.35,.35,0,h+.17,z,g));
      [2.5,-2.5].forEach(x=>mesh("box",stone(a),.35,.35,4.2,x,h+.17,0,g));
      mesh("box",stone(a),1.4,.9,1.4,1.2,h+.45,-.6,g);}
    if(a<3)for(let i=-1;i<2;i++)[2.02,-2.02].forEach(z=>mesh("box",0x3d2a1a,.7,.9,.1,i*1.5,Math.min(2.3,h*.6),z,g));}
  if(type==="palm"){let x=0;for(let i=0;i<(a===3?3:7);i++){x=i*i*.02;mesh("cyl",0x7a5230,.28,.8,.28,x,.4+i*.75,0,g);}
    if(a<3)for(let i=0;i<8;i++){const p=new T.Group();p.position.set(x,5.2,0);p.rotation.y=i*.785;g.add(p);
      mesh("ball",[0x2f7d32,0x68803a,0x9a7b3c][a],1.7,.1,.4,1.4,-.3,0,p).rotation.z=-.35;}}
  if(type==="water"){const r=[3.2,2.8,2,2][a];
    mesh("cyl",0xb89055,r+.4,.1,r+.4,0,.03,0,g);
    mesh("cyl",[0x1fa5c0,0x4f929a,0x817c5a,0x8a6a45][a],r,.1,r,0,.08+(s%20)*.002,0,g);
    if(a<2)for(let i=0;i<6;i++)mesh("ball",0x3f8f3f,.5,.4,.5,Math.cos(i)*(r+.2),.2,Math.sin(i)*(r+.2),g);}
  if(a===3&&type!=="water")for(let i=0;i<5;i++)mesh("box",stone(a),.7,.4,.6,noise(s+i)*6-3,.2,noise(s+i+9)*4-2,g).rotation.y=i;
  return g;
}
function mk(it){const vis=it.g?it.g.visible:true;if(it.g)scene.remove(it.g);
  it.g=build(it.type,it.id,age);it.g.userData.item=it;it.g.position.set(it.x,0,it.z);it.g.visible=vis;scene.add(it.g);}

// The tray: real 3D pieces you can pick up
const tren=new T.WebGLRenderer({antialias:true,alpha:true}); tren.setPixelRatio(Math.min(devicePixelRatio,2));
$("tray").appendChild(tren.domElement);
const tcv=tren.domElement, tscene=new T.Scene(), CELL=4.4, pads=[];
tscene.add(new T.HemisphereLight(0xffffff,0xb08850,.9));
const tl=new T.DirectionalLight(0xfff0cc,.7);tl.position.set(5,10,6);tscene.add(tl);
const tcam=new T.OrthographicCamera(-1,1,1,-1,.1,100);tcam.position.set(0,18,12);tcam.lookAt(0,1,0);
let cols=4,rows=3,tw=0;
SET.forEach(()=>{pads.push(mesh("cyl",0xdcc088,1.9,.1,1.9,0,-.05,0,tscene));});
function slot(it){const x=(it.slot%cols-(cols-1)/2)*CELL,z=(Math.floor(it.slot/cols)-(rows-1)/2)*CELL;
  pads[it.slot].position.set(x,-.05,z);if(it.tg)it.tg.position.set(x,0,z);}
function mkTray(it){const vis=it.tg?it.tg.visible:true;if(it.tg)tscene.remove(it.tg);
  it.tg=build(it.type,it.id,0);it.tg.userData.item=it;it.tg.scale.setScalar(.55);it.tg.visible=vis;tscene.add(it.tg);slot(it);}
function sizeTray(){tw=$("tray").clientWidth;cols=tw>480?6:4;rows=Math.ceil(12/cols);
  const hw=cols*CELL/2,hh=rows*CELL*.83/2+1.8;tren.setSize(tw,Math.round(tw*hh/hw));
  Object.assign(tcam,{left:-hw,right:hw,top:hh,bottom:-hh});tcam.updateProjectionMatrix();items.forEach(slot);}

// Walls grow between pieces that stand close together
const LINK=13,isFort=t=>t==="gate"||t==="tower"||t==="block";
const dist=(a,b)=>Math.hypot(a.x-b.x,a.z-b.z);
const live=()=>items.filter(i=>i.placed&&i.g&&i.g.visible);
function connect(){
  scene.remove(links);links=new T.Group();scene.add(links);
  const F=live().filter(i=>isFort(i.type)),adj=new Map(F.map(i=>[i,[]])),h=[2.4,2.3,1.8,.6][age];
  F.forEach((a,i)=>F.slice(i+1).forEach(b=>{const d=dist(a,b);if(d>LINK)return;
    if(F.some(c=>c!==a&&c!==b&&dist(a,c)<d&&dist(b,c)<d))return;   // no walls across a courtyard
    adj.get(a).push(b);adj.get(b).push(a);
    mesh("box",stone(age),d,h,.7,(a.x+b.x)/2,h/2,(a.z+b.z)/2,links).rotation.y=-Math.atan2(b.z-a.z,b.x-a.x);}));
  const seen=new Set();let done=false;
  F.forEach(first=>{if(seen.has(first))return;const stack=[first],n={};seen.add(first);
    while(stack.length){const a=stack.pop();n[a.type]=(n[a.type]||0)+1;
      adj.get(a).forEach(b=>{if(!seen.has(b)){seen.add(b);stack.push(b);}});}
    if(n.gate>=1&&n.tower>=2&&n.block>=2)done=true;});
  const L=live();done=done&&L.some(i=>i.type==="water")&&L.some(i=>i.type==="palm");
  $("tip").textContent=done?"✨ Mashallah! Your fort and oasis are complete.":L.length?"Lovely! Keep pieces close so walls can join them.":"The sand awaits. Drag your first piece here.";
  $("left").textContent=items.filter(i=>!i.placed).length+" left";
}
function select(it){chosen=it;$("sel").hidden=!it;ring.visible=!!it;
  if(it){ring.position.set(it.x,.2,it.z);ring.scale.setScalar(it.type==="block"?1.5:it.type==="water"?1.3:1);}}
function ray(e,el,c){const r=el.getBoundingClientRect(),rc=new T.Raycaster();
  rc.setFromCamera({x:(e.clientX-r.left)/r.width*2-1,y:-(e.clientY-r.top)/r.height*2+1},c);return rc;}
function ground(e){const p=new T.Vector3();if(!ray(e,cv,cam).ray.intersectPlane(new T.Plane(new T.Vector3(0,1,0),0),p))return null;
  if(p.length()>40)p.setLength(40);return p;}
const itemOf=hit=>{let o=hit&&hit.object;while(o&&!o.userData.item)o=o.parent;return o&&o.userData.item;};
function putBack(it){if(it.g)scene.remove(it.g);it.g=null;it.placed=false;it.tg.visible=true;if(chosen===it)select(null);}
const overView=e=>{const r=cv.getBoundingClientRect();return e.clientX>=r.left&&e.clientX<=r.right&&e.clientY>=r.top&&e.clientY<=r.bottom;};
function moveDrag(e){if(!drag)return;const ok=overView(e);drag.g.visible=ok;if(!ok){select(null);connect();return;}
  const p=ground(e);if(p){drag.x=p.x;drag.z=p.z;drag.g.position.set(p.x,0,p.z);}select(drag);connect();}

// Pick a piece up from the tray
tcv.style.touchAction="none";
tcv.onpointerdown=e=>{const it=itemOf(ray(e,tcv,tcam).intersectObjects(items.filter(i=>!i.placed).map(i=>i.tg),true)[0]);
  if(!it)return;it.placed=true;mk(it);it.g.visible=false;it.tg.visible=false;drag=it;moveDrag(e);};
// Move a piece, look around, zoom
let th=.6,ph=1.05,dist2=38,auto=false;
const zoom=f=>dist2=Math.max(12,Math.min(90,dist2*f));
const pts=new Map();let pinch=0;
cv.onpointerdown=e=>{cv.setPointerCapture(e.pointerId);pts.set(e.pointerId,e);
  if(pts.size>1){drag=null;return;}
  const it=itemOf(ray(e,cv,cam).intersectObjects(live().map(i=>i.g),true)[0]);
  if(it){drag=it;select(it);}else select(null);};
cv.onpointermove=e=>{const old=pts.get(e.pointerId);if(!old)return;pts.set(e.pointerId,e);
  if(pts.size>1){const [a,b]=[...pts.values()],d=Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY);if(pinch)zoom(pinch/d);pinch=d;return;}
  if(drag)return;
  th-=(e.clientX-old.clientX)*.008;ph=Math.max(.2,Math.min(1.45,ph-(e.clientY-old.clientY)*.006));};
cv.onpointerup=cv.onpointercancel=e=>{pts.delete(e.pointerId);pinch=0;};
cv.addEventListener("wheel",e=>{e.preventDefault();zoom(e.deltaY>0?1.1:.9);},{passive:false});
addEventListener("pointermove",e=>moveDrag(e));
addEventListener("pointerup",e=>{if(!drag)return;const it=drag;drag=null;
  if(overView(e)&&it.g.visible)select(it);else putBack(it);connect();});
addEventListener("pointercancel",()=>{if(drag&&!drag.g.visible)putBack(drag);drag=null;connect();});

function choices(id,names,pick){names.forEach((n,i)=>{const b=document.createElement("button");b.textContent=n;if(!i)b.className="on";
  b.onclick=()=>{pick(i,n);mark(id,i);};$(id).appendChild(b);});}
const mark=(id,i)=>[...$(id).children].forEach((b,j)=>b.className=i===j?"on":"");
const redo=()=>{items.forEach(i=>{if(i.placed)mk(i);mkTray(i);});connect();};
choices("mats",Object.keys(MATS),(i,n)=>{mat=n;redo();});
choices("ages",AGES,i=>{age=i;redo();setWeather(weather);cv.style.filter=["none","sepia(.5)","contrast(1.2) saturate(.8)","sepia(.3) brightness(.85)"][i];});

// Weather: [name, sky, fog distance, sunlight, cloud colour, falling particles]
const W=[["☀️ Golden summer",0x8fd0f0,260,.85,0xffffff,null],["🌫️ Misty winter",0xb9c9d6,100,.45,0xe8edf2,null],
 ["🌧️ Rainy season",0x66788a,130,.3,0x7d8894,0xbfe0ff],["🌪️ Sandstorm",0xc99a5b,70,.4,0xd8b27a,0xf0cc88],["🌙 Desert night",0x141a3a,180,.2,0x4a5070,null]];
const sun=new T.Mesh(geo.ball,new T.MeshBasicMaterial({color:0xffd34d,fog:false}));sun.scale.setScalar(7);sun.position.set(-60,55,-110);scene.add(sun);
const cloudMat=new T.MeshLambertMaterial({color:0xffffff}),clouds=[];
for(let i=0;i<9;i++){const c=new T.Group();for(let j=0;j<5;j++){const m=new T.Mesh(geo.ball,cloudMat);m.scale.set(4,2.2,3);m.position.set(j*3-6,noise(i+j)*2,noise(j*7+i)*3);c.add(m);}
  c.position.set(noise(i)*160-80,28+noise(i+3)*10,noise(i+5)*160-80);clouds.push(c);scene.add(c);}
const drops=new Float32Array(4500);for(let i=0;i<4500;i+=3){drops[i]=Math.random()*80-40;drops[i+1]=Math.random()*35;drops[i+2]=Math.random()*80-40;}
const dg=new T.BufferGeometry();dg.setAttribute("position",new T.BufferAttribute(drops,3));
const rain=new T.Points(dg,new T.PointsMaterial({size:.25}));scene.add(rain);
let weather=0,left=60;
function setWeather(i){weather=i;const [name,sky,far,power,cc,fall]=W[i];
  const c=new T.Color(sky);if(age>1)c.lerp(new T.Color(0x7a3318),.4);
  scene.background=c;scene.fog=new T.Fog(c,30,far+40);light.intensity=power;hemi.intensity=power*.6+.2;
  cloudMat.color.set(cc);sun.material.color.set(i===4?0xeeeee0:age>1?0xe0602a:0xffd34d);sun.visible=i!==3;
  rain.visible=!!fall;if(fall)rain.material.color.set(fall);$("wname").textContent=name;mark("weathers",i);}
choices("weathers",W.map(w=>w[0]),i=>{left=60;setWeather(i);});
setInterval(()=>{if(--left<=0){left=60;setWeather((weather+1)%W.length);}$("count").textContent="changes in "+left+"s";},1000);

// Soft original oud-like melody made in the browser (Hijaz scale), very quiet
let audio,note=3;
function play(){audio=new AudioContext();const vol=audio.createGain();vol.gain.value=.05;vol.connect(audio.destination);
  const scale=[146.8,155.6,185,196,220,233.1,261.6,293.7];
  const pluck=(f,len,g)=>{const o=audio.createOscillator(),a=audio.createGain(),t=audio.currentTime;
    o.type="triangle";o.frequency.value=f;a.gain.setValueAtTime(g,t);a.gain.exponentialRampToValueAtTime(.001,t+len);o.connect(a);a.connect(vol);o.start(t);o.stop(t+len);};
  let beat=0;setInterval(()=>{if(audio.state!=="running")return;
    if(beat%8===0)pluck(73.4,4,.5);
    if(beat%8<6){note=Math.max(0,Math.min(7,note+Math.floor(Math.random()*5)-2));pluck(scale[note],1.4,.7);}beat++;},550);}

$("next").onclick=()=>{$("welcome").hidden=true;$("help").hidden=false;};
$("start").onclick=()=>{$("help").hidden=true;left=60;play();};
$("music").onclick=()=>{if(!audio)return;const on=audio.state==="running";on?audio.suspend():audio.resume();$("music").textContent=on?"♫ Music off":"♫ Music on";};
$("finish").onclick=()=>$("tale").hidden=false;$("back").onclick=()=>$("tale").hidden=true;
$("zin").onclick=()=>zoom(.8);$("zout").onclick=()=>zoom(1.25);$("spin").onclick=()=>auto=!auto;
$("del").onclick=()=>{if(chosen){putBack(chosen);connect();}};
$("clear").onclick=()=>{items.forEach(i=>{if(i.placed)putBack(i);});select(null);connect();};

let w=0,h=0;
function loop(){requestAnimationFrame(loop);
  const v=$("view");if(v.clientWidth!==w||v.clientHeight!==h){w=v.clientWidth;h=v.clientHeight;ren.setSize(w,h);cam.aspect=w/h;cam.updateProjectionMatrix();}
  if($("tray").clientWidth!==tw)sizeTray();
  if(auto)th+=.004;
  cam.position.set(dist2*Math.sin(ph)*Math.sin(th),dist2*Math.cos(ph),dist2*Math.sin(ph)*Math.cos(th));cam.lookAt(0,2,0);
  clouds.forEach(c=>{c.position.x+=.03;if(c.position.x>90)c.position.x=-90;});
  if(rain.visible){for(let i=0;i<4500;i+=3){
      if(weather===3){drops[i]+=.7;if(drops[i]>40)drops[i]=-40;}else{drops[i+1]-=.8;if(drops[i+1]<0)drops[i+1]=35;}}
    dg.attributes.position.needsUpdate=true;}
  items.forEach(i=>{if(i.tg.visible)i.tg.rotation.y+=.01;});
  ren.render(scene,cam);tren.render(tscene,tcam);}
items.forEach(mkTray);sizeTray();setWeather(0);connect();loop();
</script></body></html>
"""

st.iframe(game, height=800)
