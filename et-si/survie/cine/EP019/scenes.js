CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['effondre','inconsciente','halètements','irréguliers','anormale','cesse','traumatisme'].forEach(w=>RED_W.add(w));
['112','haut-parleur','côté','surveille','respire','rassure','réanimation','parle-lui'].forEach(w=>GREEN_W.add(w));
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(400,1300,0.6,900)],'#55555e');
function piece(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});b.fillStyle='#3a2e26';b.fillRect(0,1300,WB,H);return [B,b];}
// victime allongée sur le dos (u=150), sur le côté si cote>0
function victime(b,T,cote=0,resp=0){const x=330,y=1500,u=150;painted(b,f=>{f.save();f.translate(x,y);f.rotate(-Math.PI/2+cote*0.0);
  const br=resp?Math.sin(T*2.4)*0.03:0;f.scale(1,1+br);figure(f,0,0,u,{look:0.3,ex:{eye:0.05,brow:0,mouth:0.1},legs:true,near:cote?{to:[-0.6*u,-0.2*u],hand:'open',ang:3.0}:{to:[0.3*u,2.3*u],hand:'rest'},far:cote?{to:[0.9*u,1.0*u],bend:-1}:{to:[-0.3*u,2.2*u],bend:-1}},VICT);f.restore();},LT(u,0.7));return [x+0.9*u,y-0.1*u];}
function aidant(b,T,o={}){const x=o.x??900,y=o.y??1130,u=150;return acteur(b,'heros',x,y,u,{lean:o.lean??-0.25,look:1,ex:o.ex||{eye:0.8,brow:0.5,mouth:0.2},near:o.near||{},far:{bend:-1},legs:false},{mirror:true,after:o.after});}
function haut(c,x,y,a,T){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle=PAL.vert;c.lineWidth=7;c.lineCap='round';for(let i=0;i<3;i++){const r=30+i*26+((T*60)%26);c.globalAlpha=a*(1-i/3);c.beginPath();c.arc(x,y,r,-0.7,0.7);c.stroke();}c.restore();}
function souffle(c,x,y,a,T,ok=true){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle=ok?'rgba(150,210,255,0.9)':PAL.rouge;c.lineWidth=6;c.lineCap='round';const ph=(T*0.8)%1;for(let i=0;i<3;i++){c.beginPath();c.moveTo(x+10+ph*40,y-20+i*20);c.lineTo(x+50+ph*40,y-20+i*20);c.stroke();}c.restore();}
// aidant à genoux à côté de la victime (de face, tourné vers elle)
const SOLA=1650,UA=150;
const VICT={...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]};
function aide(b,T,x,k,o={}){return heros2(b,T,x,k,{U:UA,sol:SOLA,turn:o.turn??0.7,look:o.look??-0.9,...o});}
const versVictime=(px,py)=>(x,y,U)=>({to:[px,py],hand:'open',ang:2.6,bend:-1});
const SCENES=[
// 0 : une personne au sol, il arrive, choqué
(c,t,d)=>{const [B,b]=piece(t);victime(b,t,0,1);const a=ease(seg(t,0.3,1.0));aide(b,t,980,0,{turn:1,look:-0.6,ex:{eye:1,brow:1.1*a,mouth:0.8*a},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.visage(x,y,U),a)});AMB(b);
  accroche(c,t,d,B,camAt(t,d,{x:680,y:1150,z:1.0},{x:680,y:1150,z:1.08}),['quelqu’un perdait','connaissance','mais respirait ?']);},
// 1 : il regarde autour (danger ?) puis s'approche
(c,t,d)=>{const [B,b]=piece(t);victime(b,t,0,1);const w=ease(seg(t,C('danger',4.0)-0.4,d));const xx=lerp(1250,980,w);aide(b,t,xx,0,{turn:w>0&&w<1?0.3:1,mirror:w>0&&w<1,walk:w>0&&w<1?pas2(1250,xx,UA):null,look:t<C('danger',4.0)-0.4?Math.sin(t*1.8):-0.7,ex:{eye:1,brow:0.8,mouth:0.3}});AMB(b);
  vue2(c,B,{x:650,y:1150,z:1.0});tag(c,'UNE PERSONNE S’EFFONDRE',T1,clamp((t-C('effondre',0.9))/0.3),'rouge',40);tag(c,'APPROCHE SEULEMENT SANS DANGER',T2,clamp((t-C('danger',4.0)-0.6)/0.3),'jaune',36);},
// 2 : à genoux, main sur l'épaule, il lui parle ; pas de réaction -> il appelle
(c,t,d)=>{const [B,b]=piece(t);victime(b,t,0,1);const k=ease(seg(t,0,0.6)),ap=ease(seg(t,C('appelle',2.7)-0.4,C('appelle',2.7)+0.2));aide(b,t,900,k,{ex:{eye:0.9,brow:0.6,mouth:0.5+0.2*Math.sin(t*8)},far:(x,y,U)=>mix2(G2.reposF(x,y,U),versVictime(470,1420)(x,y,U),k),near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.tel(x,y,U),ap),tenir:ap>0.5?{nom:'smartphone',s:0.006,ang:-0.3}:null});AMB(b);
  vue2(c,B,{x:590,y:1180,z:1.1});bubble(c,W/2+140,640,'TU M’ENTENDS ?',clamp((t-C('parle',0.3))/0.3)*(1-ap));tag(c,'PARLE-LUI : RÉAGIT-ELLE ?',T1,clamp((t-C('parle',0.3))/0.3),'vert',40);tag(c,'TOUJOURS INCONSCIENTE : APPELLE LES SECOURS',T2,clamp((t-C('appelle',2.7))/0.3),'vert',30);},
// 3 : il se penche pour regarder et écouter la respiration (gros plan)
(c,t,d)=>{const [B,b]=piece(t);const n=victime(b,t,0,1);aide(b,t,820,1,{lean:0.2,leanF:-0.25,tilt:-0.3,ex:{eye:0.9,brow:0.6,mouth:0.1},far:versVictime(470,1430)});AMB(b);const cam={x:560,y:1330,z:1.55};
  vue2(c,B,cam,()=>{souffle(c,n[0]-260,n[1]-60,clamp((t-0.3)/0.3),t,true);cible2(c,n[0]-240,n[1]-40,110,clamp((t-0.5)/0.3),t);});
  tag(c,'RESPIRE-T-ELLE NORMALEMENT ?',T1,clamp((t-0.1)/0.3),'vert',40);tag(c,'DES HALÈTEMENTS : CE N’EST PAS NORMAL',T2,clamp((t-C('haletements',2.7))/0.3),'rouge',34);},
// 4 : 112 sur haut-parleur, téléphone posé au sol, mains libres
(c,t,d)=>{const [B,b]=piece(t);victime(b,t,0,1);const p=ease(seg(t,C('haut',2.2)-0.6,C('haut',2.2)));aide(b,t,900,1,{ex:{eye:0.9,brow:0.5,mouth:0.3},near:(x,y,U)=>mix2(G2.telDevant(x,y,U),{to:[1020,1600],hand:'open',ang:1.4},p),tenir:p<0.5?{nom:'smartphone',s:0.006}:null,far:versVictime(470,1420)});if(p>=0.5)phone(b,1060,1610,1.45,t,0.9);AMB(b);
  vue2(c,B,{x:630,y:1220,z:1.1},()=>{haut(c,1060,1560,clamp((t-C('haut',2.2))/0.3),t);});tag(c,'COMPOSE LE 112',T1,clamp((t-C('compose',0.3))/0.3),'vert',46);tag(c,'ACTIVE LE HAUT-PARLEUR',T2,clamp((t-C('haut',2.2))/0.3),'vert',42);},
// 5 : guidé par l'opérateur, il la met sur le côté
(c,t,d)=>{const [B,b]=piece(t);const r=ease(seg(t,C('cote',3.7)-0.4,C('cote',3.7)+0.8));victime(b,t,r,1);aide(b,t,860,1,{lean:0.1,ex:{eye:0.9,brow:0.5,mouth:0.2},far:versVictime(lerp(520,470,r),lerp(1420,1380,r)),near:(x,y,U)=>({to:[x-0.5*U,y+1.9*U],hand:'grip',ang:2.8})});phone(b,1060,1610,1.45,t,0.9);AMB(b);
  vue2(c,B,{x:610,y:1220,z:1.1},()=>{haut(c,1060,1560,1,t);});tag(c,'ELLE RESPIRE NORMALEMENT',T1,clamp((t-0.1)/0.3),'vert',40);tag(c,'L’OPÉRATEUR TE GUIDE : SUR LE CÔTÉ',T2,clamp((t-C('cote',3.7))/0.3),'vert',34);},
// 6 : traumatisme violent : il le signale avant tout, la main levée (ne pas bouger)
(c,t,d)=>{const [B,b]=piece(t);victime(b,t,0,1);aide(b,t,900,1,{ex:{eye:1,brow:0.8,mouth:0.4+0.2*Math.sin(t*8)},near:G2.tel,tenir:{nom:'smartphone',s:0.006,ang:-0.3},far:(x,y,U)=>({to:[x-1.2*U,y+0.6*U],hand:'open',ang:-1.57,bend:-1})});AMB(b);
  vue2(c,B,{x:610,y:1180,z:1.1});bulle2(c,'choc',W-200,700,0.75,clamp((t-0.3)/0.3),'','chute, choc violent');tag(c,'TRAUMATISME VIOLENT ?',T1,clamp((t-0.1)/0.3),'jaune',40);tag(c,'SIGNALE-LE AVANT DE LA DÉPLACER',T2,clamp((t-C('deplacer',3.0))/0.3),'jaune',36);},
// 7 : il surveille sa respiration sans arrêt
(c,t,d)=>{const [B,b]=piece(t);const n=victime(b,t,1,1);aide(b,t,860,1,{ex:{eye:0.9,brow:0.4,mouth:0.1},look:-1,tilt:-0.15,far:versVictime(500,1380)});phone(b,1060,1610,1.45,t,0.9);AMB(b);
  vue2(c,B,{x:550,y:1280,z:1.3},()=>{souffle(c,n[0]-260,n[1]-60,1,t,true);});tag(c,'SURVEILLE SA RESPIRATION',T1,clamp((t-C('surveille',0.3))/0.3),'vert',42);tag(c,'SANS ARRÊT, JUSQU’AUX SECOURS',T2,clamp((t-C('arrivee',2.9))/0.3),'vert',38);},
// 8 : respiration anormale : il prévient aussitôt l'opérateur
(c,t,d)=>{const [B,b]=piece(t);const n=victime(b,t,1,0);const p=ease(seg(t,C('avertis',2.9)-0.5,C('avertis',2.9)));aide(b,t,860,1,{tr:0.2,ex:{eye:1,brow:1.0,mouth:0.6},near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[1020,1600],hand:'open',ang:1.3},p),far:versVictime(500,1380)});phone(b,1060,1610,1.45,t,0.9);AMB(b);
  vue2(c,B,{x:570,y:1260,z:1.2},()=>{souffle(c,n[0]-260,n[1]-60,1,t,false);haut(c,1060,1560,p,t);});tag(c,'RESPIRATION ANORMALE ?',T1,clamp((t-0.2)/0.3),'rouge',40);tag(c,'AVERTIS L’OPÉRATEUR, SUIS SES INSTRUCTIONS',T2,clamp((t-C('avertis',2.9))/0.3),'vert',32);},
// 9 : elle reprend connaissance, il la rassure
(c,t,d)=>{const [B,b]=piece(t);acteur(b,VICT,420,1060,160,{lean:0.1,look:0.6,ex:{eye:0.4,brow:0.2,mouth:0.1},near:{to:[420+0.9*160,1060+2.2*160],hand:'rest'},legs:false});aide(b,t,880,1,{ex:{eye:0.8,brow:0,mouth:0.35},far:versVictime(600,1220)});AMB(b);
  vue2(c,B,{x:590,y:1180,z:1.1});tag(c,'ELLE REPREND CONNAISSANCE',T1,clamp((t-0.1)/0.3),'sombre',40);tag(c,'RASSURE-LA · DIS LA DURÉE DU MALAISE',T2,clamp((t-C('duree',3.5))/0.3),'vert',34);},
(c,t,d)=>fin(c,t,d,[['Parle-lui, vérifie sa respiration',PAL.vert],['112 sur haut-parleur',PAL.vert],['Respire : sur le côté, guidé par l’opérateur',PAL.vert],['Respiration anormale : avertis tout de suite',PAL.rouge]]),
];
ICO.souffleKO=c=>{c.fillStyle=rgb(PERSOS.ami.skin);c.beginPath();c.arc(0,0,72,0,TAU);c.fill();c.fillStyle=PERSOS.ami.hair;c.beginPath();c.arc(0,-24,74,Math.PI,0);c.fill();c.strokeStyle='#222';c.lineWidth=6;for(const x of [-24,24]){c.beginPath();c.moveTo(x-10,4);c.lineTo(x+10,4);c.stroke();}c.strokeStyle=PAL.rouge;c.lineWidth=6;c.beginPath();c.moveTo(80,0);c.lineTo(100,-14);c.lineTo(114,10);c.lineTo(130,-6);c.stroke();};
