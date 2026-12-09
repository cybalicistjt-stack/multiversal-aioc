/* MMET-05 original illustrated Canvas2D renderer and multi-pointer input. No HTML. */
function createRenderer(canvas,engine,options={}){
 const c=canvas.getContext("2d"),W=960,H=540, C={ink:"#050710",cyan:"#00D4FF",pink:"#FF3EB5",gold:"#FFC44D",green:"#00E0A6",violet:"#9B5CFF",red:"#FF3864"};
 canvas.width=W;canvas.height=H;
 const {s,level}=engine;
 const path=(points,fill,stroke="#070a14",width=2)=>{c.beginPath();points.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.closePath();if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=width;c.stroke()}};
 const ellipse=(x,y,rx,ry,fill,stroke="#070a14",w=2)=>{c.beginPath();c.ellipse(x,y,rx,ry,0,0,Math.PI*2);c.fillStyle=fill;c.fill();if(stroke){c.strokeStyle=stroke;c.lineWidth=w;c.stroke()}};
 const line=(pts,color,w=2)=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.strokeStyle=color;c.lineWidth=w;c.lineCap="round";c.lineJoin="round";c.stroke()};
 const grad=(x,y,x2,y2,stops)=>{let g=c.createLinearGradient(x,y,x2,y2);stops.forEach(([p,v])=>g.addColorStop(p,v));return g};
 const seed=n=>{let v=Math.sin(n*12.9898+78.233)*43758.5453;return v-Math.floor(v)};
 function skyline(){
 c.fillStyle=grad(0,0,0,H,[[0,"#070a1d"],[.45,"#17274b"],[.77,"#39224e"],[1,"#0a1328"]]);c.fillRect(0,0,W,H);
 let halo=c.createRadialGradient(760,110,6,760,110,250);halo.addColorStop(0,"#b38bd3aa");halo.addColorStop(.2,"#6c4e9d50");halo.addColorStop(1,"#20173e00");c.fillStyle=halo;c.fillRect(0,0,W,H);
 ellipse(760,110,44,44,"#c2afd5",null);ellipse(777,101,41,41,"#222d51",null);
 for(let layer=0;layer<3;layer++){
 const depth=[.12,.32,.55][layer],base=[345,418,490][layer],step=[94,126,162][layer],off=s.camX*depth,first=Math.floor(off/step)-1;
 for(let i=first;i<first+Math.ceil(W/step)+3;i++){let x=i*step-off,w=step*(.65+seed(i+layer*100)*.25),h=100+seed(i*5+layer*23)*[170,215,240][layer],y=base-h-s.camY*.16*layer;
 const color=["#1b2444","#19223b","#111b30"][layer];
 path([[x,y+24],[x+w*.16,y+24],[x+w*.16,y],[x+w*.76,y],[x+w*.76,y+14],[x+w,y+14],[x+w,base],[x,base]],color,["#303d60","#283653","#222f48"][layer],1);
 c.fillStyle=grad(x,y,x+w,y,[[0,"#b99aca15"],[.4,"#00000000"],[1,"#00000065"]]);c.fillRect(x,y+24,w,h);
 for(let row=0;row<Math.floor(h/19)-2;row++)for(let col=0;col<Math.floor(w/15)-1;col++){if(seed(i*79+row*11+col*7+layer)>.63){c.fillStyle=layer===0?"#677bae66":seed(i+col)>.5?"#48a9bc66":"#bc6b9c77";c.fillRect(x+9+col*15,y+37+row*19,4,10)}}
 if(layer>0){line([[x+w*.18,y],[x+w*.18,y-25]],"#53627c",2);ellipse(x+w*.18,y-25,2,2,C.red,null);line([[x+5,y+30],[x+w-7,y+30]],"#6b6c9633",2)}
 if(layer===2&&seed(i)>.45){c.fillStyle="#050b16";c.fillRect(x+12,y+65,w-24,28);c.fillStyle=i%2?C.cyan:C.pink;c.font="bold 12px sans-serif";c.fillText(["GAUNTLET","MYTHTAG","VERTIGON","RUN FREE"][((i%4)+4)%4],x+18,y+83)}
 }
 }
 for(let i=0;i<5;i++){let y=112+i*57;line([[-80,y+26],[W+80,y-45]],"#9284ae14",1)}
 let mist=c.createLinearGradient(0,280,0,H);mist.addColorStop(0,"#3f448400");mist.addColorStop(1,"#59337040");c.fillStyle=mist;c.fillRect(0,280,W,H-280);
 }
 function tile(o){
 const [x,y,w,h]=o.rect;if(x+w<s.camX-50||x>s.camX+W+50)return;
 if(o.id==="relay-gate"&&s.flags.has("relay-used"))return;
 const conduit=o.id==="collapsed-conduit",gate=o.id==="relay-gate";
 c.fillStyle=grad(x,y,x+w,y+h,[[0,"#37425f"],[.25,"#222c49"],[.8,"#141a31"],[1,"#0a1020"]]);c.fillRect(x,y,w,h);c.strokeStyle="#090f20";c.lineWidth=3;c.strokeRect(x,y,w,h);
 if(gate){for(let i=0;i<h;i+=32){path([[x+2,y+i],[x+w-2,y+i+12],[x+w-2,y+i+24],[x+2,y+i+12]],"#333149","#16192b",1)}line([[x+4,y],[x+4,y+h]],C.violet,3);return}
 for(let yy=y+10;yy<y+h-5;yy+=36){for(let xx=x+3;xx<x+w-3;xx+=70){let tw=Math.min(65,x+w-xx-3);if(tw<8)continue;let th=Math.min(30,y+h-yy-3);if(th<4)continue;path([[xx+4,yy],[xx+tw-4,yy],[xx+tw,yy+4],[xx+tw,yy+th],[xx,yy+th],[xx,yy+4]],grad(xx,yy,xx,yy+th,[[0,"#495877"],[.25,"#303b58"],[1,"#191f35"]]),"#10182a",1);if(th>12){line([[xx+5,yy+4],[xx+tw-5,yy+4]],"#69728a",1);ellipse(xx+6,yy+th-5,1.6,1.6,"#91a0b4","#0a1321",1);ellipse(xx+tw-6,yy+th-5,1.6,1.6,"#91a0b4","#0a1321",1)}}}
 if(conduit){let bottom=y+h;line([[x,bottom-2],[x+w,bottom-2]],C.gold,3);for(let i=0;i<w;i+=24)line([[x+i,bottom-8],[x+Math.min(w,i+10),bottom-2]],"#0b1020",4);c.fillStyle="#b1bac8";c.font="bold 17px sans-serif";c.fillText("SERVICE CONDUIT",x+33,bottom-46);c.fillStyle=C.gold;c.font="bold 12px sans-serif";c.fillText("LOW CLEARANCE  •  SHIFT",x+36,bottom-25);}
 else {c.fillStyle=grad(x,y,x,y+10,[[0,"#aab5d0"],[.25,"#627c9d"],[.7,"#253b60"],[1,"#15243f"]]);c.fillRect(x,y,w,9);line([[x+2,y+1],[x+w-2,y+1]],C.cyan,1.5);for(let i=x+10;i<x+w-5;i+=47)line([[i,y+3],[i-4,y+8]],"#0a1426",1.2)}
 }
 function glyph(x,y,color,kind){c.save();c.translate(x,y);const bob=options.reducedMotion?0:Math.sin(s.time*3+x)*3;c.translate(0,bob);c.shadowColor=color;c.shadowBlur=12;path([[0,-12],[10,0],[0,12],[-10,0]],"#19233a",color,2);c.shadowBlur=0;line([[-5,0],[0,-5],[5,0],[0,5],[-5,0]],color,1.5);if(kind==="signal")ellipse(0,0,2,2,"#fff",null);c.restore()}
 function checkpoint(cp,i){const [x,y]=cp.at;let col=i<=s.checkpoint?C.green:"#6d7f99";c.save();c.translate(x,y);path([[-19,0],[-13,-8],[13,-8],[19,0]],"#273653",col,1);line([[0,-8],[0,-59]],"#7c90af",4);path([[-17,-56],[0,-70],[17,-56],[0,-42]],"#101b30",col,2);line([[-6,-56],[0,-61],[6,-56],[0,-51],[-6,-56]],col,2);c.restore()}
 function limb(points,thick,color){line(points,"#080c18",thick+3);line(points,color,thick);line(points.map(([x,y])=>[x-1,y-1]),"#d5ab8066",Math.max(1,thick*.2))}
 function character(form,x,y,alpha=1){
 c.save();c.translate(x,y);c.scale(s.face,1);c.globalAlpha=alpha;const isHuman=form==="humanoid",cat=form==="big-cat",phase=s.time*(isHuman?11:15),run=Math.min(1,Math.abs(s.vx)/180),stride=options.reducedMotion?0:Math.sin(phase)*run,bob=s.ground?Math.abs(stride)*2:0;
 c.translate(0,-bob);if(s.inv>0&&!options.reducedMotion&&Math.floor(s.time*15)%2)c.globalAlpha*=.48;
 const fur=grad(-15,-60,15,0,[[0,"#d9ad83"],[.43,"#98644f"],[1,"#553b3d"]]);const dark="#60444a",light="#d6ae88",ink=C.pink;
 ellipse(0,1,isHuman?17:26,4,"#040712a0",null);
 if(isHuman){
 line([[-9,-30],[-22,-20],[-27,-9],[-33,-12]],"#0a0c18",10);line([[-9,-30],[-22,-20],[-27,-9],[-33,-12]],dark,7);
 for(let i of [-1,1]){let a=stride*i;limb([[i*6,-28],[i*5+a*10,-16],[i*5-a*8,-7],[i*5+a*9+5,0]],8,i===-1?"#6a4c49":"#976652")}
 path([[-13,-48],[-7,-54],[7,-53],[15,-40],[9,-27],[-10,-27],[-16,-39]],grad(-12,-52,12,-25,[[0,"#53647c"],[.45,"#2e354c"],[1,"#1c2034"]]),"#090e1b",2);
 path([[-12,-47],[9,-43],[10,-37],[-9,-40]],"#4f435e","#151a2a",1);line([[-9,-42],[-2,-38],[7,-42]],ink,2);
 const arm=s.attack>0?16:stride*8;limb([[-11,-43],[-16-arm*.4,-31],[-10-arm,-23]],6,dark);limb([[10,-43],[15+arm*.5,-32],[18+arm,-27]],7,"#ab795c");
 ellipse(0,-57,12,13,fur);path([[-10,-65],[-12,-77],[-3,-67]],dark);path([[2,-67],[8,-78],[11,-63]],fur);path([[3,-60],[15,-59],[21,-54],[13,-49],[1,-51]],light);ellipse(20,-55,3,2,"#181621",null);line([[6,-62],[12,-61]],"#ffcf65",2);line([[-7,-58],[-3,-55],[-8,-51]],ink,1.5);
 path([[-14,-31],[-5,-28],[-7,-23],[-15,-24]],"#37475f",null);line([[8,-28],[12,-23]],C.cyan,1.5);
 }else{
 const bodyY=cat?-19:-21;
 line([[-19,bodyY],[-32,bodyY-7],[-38,bodyY-2+stride*4]],"#090d18",cat?8:11);line([[-19,bodyY],[-32,bodyY-7],[-38,bodyY-2+stride*4]],dark,cat?5:8);
 for(let i of [-1,1])for(let j of [-1,1]){let xx=i*13+(j<0?-3:3),a=stride*i*j;limb([[xx,bodyY+5],[xx+a*7,-8],[xx-a*8+4,0]],6,j<0?"#5c4245":"#b18164")}
 ellipse(-3,bodyY,cat?23:21,cat?11:14,fur);path([[9,bodyY-10],[19,bodyY-16],[26,bodyY-9],[27,bodyY+4],[15,bodyY+8]],fur);
 path([[14,bodyY-11],[cat?12:14,bodyY-(cat?20:28)],[21,bodyY-15]],dark);path([[20,bodyY-13],[25,bodyY-(cat?21:29)],[29,bodyY-10]],fur);
 path([[23,bodyY-5],[cat?33:36,bodyY-4],[cat?35:39,bodyY+1],[29,bodyY+6],[22,bodyY+4]],light);ellipse(cat?34:38,bodyY,3,2,"#181621",null);line([[21,bodyY-8],[25,bodyY-7]],"#ffcf65",2);
 for(let k=0;k<4;k++){line([[-16+k*7,bodyY-7],[-12+k*7,bodyY-2]],cat?"#634349":"#b99475",2)}
 line([[-7,bodyY-4],[0,bodyY],[8,bodyY-5],[2,bodyY+5]],ink,2.5);
 }
 if(s.attack>0){c.globalAlpha*=s.attack/.19;c.beginPath();c.arc(isHuman?16:22,isHuman?-35:-20,31,-1.1,1.15);c.strokeStyle=C.cyan;c.lineWidth=5;c.stroke();c.strokeStyle="#e8fbff";c.lineWidth=1.5;c.stroke()}
 c.restore();
 }
 function enemy(e){if(e.hp<=0)return;c.save();c.translate(e.x,e.y);c.scale(e.dir,1);let col=e.mode==="tell"?C.red:C.cyan;ellipse(0,-3,24,4,"#040712aa",null);for(let i of [-1,1])limb([[i*13,-19],[i*20,-9],[i*22,0]],5,"#53627e");path([[-26,-27],[-16,-41],[12,-43],[26,-28],[21,-13],[-20,-13]],grad(-20,-45,20,-12,[[0,"#7887a0"],[.4,"#394862"],[1,"#171f34"]]),"#080c18",2.5);path([[6,-34],[25,-29],[26,-23],[6,-23]],"#070f1e",col,1.5);ellipse(17,-28,4,3,col,null);path([[-17,-36],[-6,-41],[0,-34],[-9,-29]],"#30364a","#9aabc2",1);for(let k=0;k<e.hp;k++){c.fillStyle=C.red;c.fillRect(-12+k*8,-53,6,3)}if(e.mode==="tell"){c.strokeStyle=C.red;c.lineWidth=2;c.setLineDash([5,4]);c.strokeRect(26,-38,84,34);c.setLineDash([]);c.fillStyle="#fff";c.font="bold 18px sans-serif";c.fillText("!",-3,-62)}c.restore()}
 function render(){
 skyline();c.save();c.translate(-s.camX,-s.camY);for(let o of level.solids)tile(o);
 for(let i=0;i<level.checkpoints.length;i++)checkpoint(level.checkpoints[i],i);
 for(let p of level.pickups)if(!s.collected.has(p.id))glyph(...p.at,p.id==="signal"?C.green:C.gold,p.kind);
 c.save();c.translate(2860,560);path([[-18,0],[-18,-48],[-9,-61],[13,-61],[21,-46],[21,0]],"#263653","#73849c");c.fillStyle=s.flags.has("relay-used")?C.green:C.violet;c.fillRect(-10,-43,23,15);line([[-8,-35],[11,-35]],"#dcecff",2);c.restore();
 for(let e of s.enemies)enemy(e);
 if(s.shift&&!options.reducedMotion){let t=Math.min(1,s.shift.t/s.shift.total);character(s.form,s.x,s.y,1-t*.8);character(s.shift.target,s.x,s.y,t*.8);c.strokeStyle=C.violet;c.lineWidth=2;c.beginPath();c.ellipse(s.x,s.y-25,22+18*Math.sin(t*Math.PI),33,0,0,Math.PI*2);c.stroke()}
 else character(s.form,s.x,s.y);
 c.restore();
 c.fillStyle="#080e1de6";c.fillRect(0,0,W,54);line([[0,54],[W,54]],"#506181",1);
 c.font="bold 14px sans-serif";c.fillStyle=C.cyan;c.fillText("MYTHRAGARA  /  METAMORPHOSIS",16,19);c.fillStyle="#dae4f7";c.font="12px sans-serif";c.fillText("01  •  RUN THE SKYLINE",16,37);
 for(let i=0;i<5;i++){let x=330+i*22;path([[x,17],[x+9,12],[x+18,17],[x+18,31],[x+9,37],[x,31]],i<s.hp?"#fa647d":"#283449","#a8acc2",1)}
 c.fillStyle="#e5e9fc";c.font="bold 14px sans-serif";c.fillText(s.form.toUpperCase(),470,24);c.font="11px sans-serif";c.fillStyle=s.shift?C.violet:"#a7b8d6";c.fillText(s.shift?"TRANSFORMING":s.fatigue>0?"RECOVERING":s.shiftCd>0?"RECHARGING":"SHIFT READY",470,39);
 c.fillStyle=C.gold;c.font="bold 14px sans-serif";c.fillText("GLYPHS "+[...s.collected].filter(x=>x!=="signal").length+"/3",730,21);c.fillStyle="#c4d6e8";c.font="12px sans-serif";c.fillText(s.completed?"STAGE COMPLETE":s.flags.has("relay-used")?"Reach the exit":s.flags.has("signal-recovered")?"Restore the relay":"Find the runner signal",730,39);
 if(s.noticeTime>0){c.fillStyle="#080e1ee8";c.fillRect(20,H-77,W-40,57);c.strokeStyle=C.violet;c.strokeRect(20,H-77,W-40,57);c.font="14px sans-serif";c.fillStyle="#e5e9fc";let words=s.notice.split(" "),lineText="",yy=H-54;for(let word of words){if(c.measureText(lineText+" "+word).width>W-80){c.fillText(lineText,35,yy);yy+=18;lineText=word}else lineText+=(lineText?" ":"")+word}c.fillText(lineText,35,yy)}
 }
 return {render};
}
function bindInput(surface,buttons,engine){
 const keys={ArrowLeft:"left",KeyA:"left",ArrowRight:"right",KeyD:"right",Space:"jump",ArrowUp:"jump",KeyW:"jump",KeyJ:"attack",KeyK:"shift",KeyE:"interact"};
 const keyboard=new Set(),pointers=new Map(),held=()=>{let result={};for(let k of keyboard)if(keys[k])result[keys[k]]=true;for(let k of pointers.values())result[k]=true;return result};
 const clear=()=>{keyboard.clear();pointers.clear();engine.release()};
 function down(e){if(keys[e.code]&&!e.ctrlKey&&!e.metaKey&&!e.altKey){e.preventDefault();keyboard.add(e.code)}}
 function up(e){keyboard.delete(e.code)}
 window.addEventListener("keydown",down);window.addEventListener("keyup",up);window.addEventListener("blur",clear);document.addEventListener("visibilitychange",clear);
 for(let el of [surface,...buttons]){el.style.touchAction="none";el.style.userSelect="none";el.style.webkitUserSelect="none";el.style.webkitTouchCallout="none";el.addEventListener("contextmenu",e=>e.preventDefault())}
 for(let b of buttons){b.addEventListener("pointerdown",e=>{e.preventDefault();pointers.set(e.pointerId,b.dataset.action);b.setPointerCapture(e.pointerId)});for(let event of ["pointerup","pointercancel","lostpointercapture"])b.addEventListener(event,e=>pointers.delete(e.pointerId))}
 return {held,clear};
}
if(typeof module!=="undefined")module.exports={createRenderer,bindInput};
