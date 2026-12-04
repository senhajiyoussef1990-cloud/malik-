CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['brûlent','courir','collés','feu'].forEach(w=>RED_W.add(w));
['étouffe','couverture','anti-feu','naturel','112','appelle'].forEach(w=>GREEN_W.add(w));
function jardin(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'dehors',T,{});b.fillStyle='#1e3a1e';b.fillRect(0,1500,WB,H-1500);
  // barbecue
  b.fillStyle='#222';b.beginPath();b.ellipse(1150,1340,150,40,0,0,TAU);b.fill();b.fillRect(1000,1330,300,70);b.fillRect(1060,1400,16,180);b.fillRect(1230,1400,16,180);flames(b,1150,1320,200,160,T,0.5,6);return [B,b];}
const AMB=b=>ambiance(b,[{x:1150,y:1200,r:1100,c:'rgba(255,150,70,0.75)'},LUNE(400,400),LAMPE(600,900,0.6,900)],'#3a3e4a');
function enFeu(b,T,x,y,u,k,o={}){const R=acteur(b,'ami',x,y,u,{lean:o.lean||0,look:1,ex:{eye:1,brow:1,mouth:0.6},near:o.near||{to:[x+1.2*u,y+0.2*u],hand:'open',ang:-1.2},far:o.far||{to:[x-0.6*u,y+0.4*u],hand:'open',bend:1},legs:true},{light:LT(u,1.2,'rgba(255,140,60,1)')});
  if(k>0)flames(b,x+0.1*u,y+2.6*u,1.0*u,1.6*u*k,T,k,8);return R;}
function couverture(b,x,y,w,h,a=1,ang=0){b.save();b.globalAlpha=a;b.translate(x,y);b.rotate(ang);b.fillStyle=lg(b,-w/2,0,w/2,0,[[0,'#a82a2a'],[0.5,'#d84a3a'],[1,'#a82a2a']]);b.beginPath();b.roundRect(-w/2,-h/2,w,h,30);b.fill();
  b.strokeStyle='rgba(0,0,0,0.2)';b.lineWidth=6;for(let i=1;i<4;i++){b.beginPath();b.moveTo(-w/2+i*w/4,-h/2);b.quadraticCurveTo(-w/2+i*w/4+20,0,-w/2+i*w/4,h/2);b.stroke();}b.restore();}
const SOLJ=1640;
// victime (vue de face) avec flammes sur le buste ; f = intensité du feu, k = accroupie
function victime(b,T,x,f,k=0,o={}){const P=heros2(b,T,x,k,{who:{...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]},U:130,sol:SOLJ,tr:o.tr??(f>0?0.6:0),walk:o.walk,walkAmp:o.walkAmp,turn:o.turn,ex:o.ex||{eye:1,brow:1.1*f,mouth:0.8*f},near:o.near||(f>0.2?(x,y,U)=>({to:[x+1.3*U,y-0.3*U],hand:'open',ang:-1.3}):null),far:o.far||(f>0.2?(x,y,U)=>({to:[x-1.3*U,y-0.3*U],hand:'open',ang:-1.8,bend:-1}):null)});
  if(f>0)flames(b,x,P.yNeck+2.8*P.U,1.5*P.U,2.4*P.U*f,T,f,8);return P;}
const SCENES=[
// 0 : ses vêtements prennent feu près du barbecue
(c,t,d)=>{const [B,b]=jardin(t);victime(b,t,600,ease(seg(t,0.2,0.8)));AMB(b);accroche(c,t,d,B,secoue2(camAt(t,d,{x:740,y:1060,z:1.0},{x:740,y:1040,z:1.1}),t,3),['tes vêtements','prenaient feu ?']);},
// 1 : il veut courir, l'aidant l'arrête (bras tendus, « stop »)
(c,t,d)=>{const [B,b]=jardin(t);const r=ease(seg(t,0.2,C('courir',2.6)-0.5));const xv=lerp(620,480,r)+Math.sin(t*7)*6*r;victime(b,t,xv,1,0,{walk:r>0&&r<1?pas2(xv,620,130):null,walkAmp:0.7,turn:0.4});
  const ka=ease(seg(t,C('courir',2.6)-0.8,C('courir',2.6)));heros2(b,t,lerp(1080,900,ka),0,{U:130,sol:SOLJ,ex:{eye:1,brow:0.9,mouth:0.6},look:-1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.stopF(x,y,U),ka),far:(x,y,U)=>mix2(G2.reposF(x,y,U),{to:[x-1.2*U,y+0.1*U],hand:'open',ang:-1.6,bend:-1},ka)});AMB(b);
  vue2(c,B,{x:760,y:1060,z:1.05},()=>{fleche2(c,420,1500,140,1500,seg(t,0.3,0.9),PAL.rouge);croix2(c,200,1500,70,seg(t,C('courir',2.6)-0.3,C('courir',2.6)+0.2));});
  bubble(c,W/2+160,560,'NE COURS PAS !',clamp((t-C('courir',2.6))/0.3));tag(c,'EMPÊCHE-LA DE COURIR',T1,clamp((t-C('courir',2.6))/0.3),'rouge',42);},
// 2 : il étouffe les flammes avec une couverture anti-feu ; la victime s'accroupit
(c,t,d)=>{const [B,b]=jardin(t);const k=ease(seg(t,C('etouffe',0.3),C('etouffe',0.3)+1.4));const P=victime(b,t,620,1-k,0.6*k,{ex:{eye:1,brow:1,mouth:0.5}});
  heros2(b,t,lerp(980,880,k),0.25*k,{U:130,sol:SOLJ,ex:{eye:0.9,brow:0.8,mouth:0.3},look:-1,near:(x,y,U)=>({to:[lerp(x+0.6*U,620+0.9*130,k),lerp(y+0.6*U,P.yNeck+0.4*130,k)],hand:'grip',ang:-1.2}),far:(x,y,U)=>({to:[lerp(x-0.6*U,620-0.9*130,k),lerp(y+0.6*U,P.yNeck+0.4*130,k)],hand:'grip',ang:-1.9,bend:-1})});
  couverture(b,lerp(980,620,k),lerp(P.yNeck+260,P.yNeck+280,k),lerp(300,330,k),lerp(380,520,k),1,lerp(0.25,0,k));AMB(b);
  vue2(c,B,{x:760,y:1060,z:1.05},()=>{cible2(c,620,P.yNeck+300,220,clamp((t-C('couverture',1.4))/0.3),t);});
  tag(c,'ÉTOUFFE LES FLAMMES',T1,clamp((t-C('etouffe',0.3))/0.3),'vert',44);tag(c,'COUVERTURE ANTI-FEU OU TISSU NATUREL',T2,clamp((t-C('couverture',1.4))/0.3),'vert',32);},
// 3 : feu éteint, il appelle le 112, une main sur l'épaule de la victime
(c,t,d)=>{const [B,b]=jardin(t);const P=victime(b,t,600,0,0.6,{ex:{eye:0.7,brow:0.8,mouth:0.3}});couverture(b,600,P.yNeck+280,330,520,1,0);
  const kp=ease(seg(t,0,0.6));heros2(b,t,900,0,{U:130,sol:SOLJ,ex:{eye:1,brow:0.6,mouth:0.4},look:-0.3,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.tel(x,y,U),kp),tenir:kp>0.5?{nom:'smartphone',s:0.006,ang:-0.3}:null,far:()=>({to:[600+0.8*130,P.yNeck+0.1*130],hand:'open',ang:3.0,bend:-1})});AMB(b);
  vue2(c,B,{x:760,y:1060,z:1.05});gros2(c,'112',1250,clamp((t-0.2)/0.3),PAL.vert,120);tag(c,'APPELLE LE 112',T1,clamp((t-0.1)/0.3),'vert',50);},
// 4 : il s'accroupit, retient sa main : ne retire pas les vêtements collés
(c,t,d)=>{const [B,b]=jardin(t);const P=victime(b,t,600,0,0.6,{ex:{eye:0.7,brow:0.8,mouth:0.3},near:(x,y,U)=>({to:[x+0.6*U,y+1.6*U],hand:'grip',ang:-0.3})});couverture(b,560,P.yNeck+300,260,480,1,0.1);
  const k=ease(seg(t,0,0.8));heros2(b,t,900,0.7*k,{U:130,sol:SOLJ,ex:{eye:1,brow:0.6,mouth:0.3},look:-0.6,far:(x,y,U)=>mix2(G2.reposF(x,y,U),{to:[600+0.75*130,P.yNeck+1.55*130],hand:'open',ang:3.0,bend:-1},k)});AMB(b);
  vue2(c,B,{x:740,y:1150,z:1.25},()=>{cible2(c,690,P.yNeck+1.6*130,110,clamp((t-C('colles',1.5)-0.1)/0.3),t);croix2(c,690,P.yNeck+1.6*130,60,clamp((t-C('colles',1.5)+0.3)/0.3));});
  tag(c,'NE DÉTACHE PAS LES VÊTEMENTS',T1,clamp((t-C('detache',0.5))/0.3),'rouge',40);tag(c,'COLLÉS À LA PEAU',T2,clamp((t-C('colles',1.5))/0.3),'rouge',44);},
(c,t,d)=>fin(c,t,d,[['Empêche la personne de courir',PAL.rouge],['Étouffe avec une couverture anti-feu',PAL.vert],['Appelle le 112',PAL.vert],['Ne détache pas ce qui colle à la peau',PAL.rouge]]),
];
ICO.main=c=>{c.fillStyle=rgb(PERSOS.heros.skin);c.beginPath();c.ellipse(0,20,50,60,0,0,TAU);c.fill();for(let i=0;i<4;i++){c.beginPath();c.roundRect(-46+i*24,-80,20,80,10);c.fill();}c.beginPath();c.ellipse(-60,20,16,40,-0.5,0,TAU);c.fill();};
