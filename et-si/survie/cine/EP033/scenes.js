CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['secousses','involontaires','dangereux','retenir','objet','doigt','boire','dépasse','recommence'].forEach(w=>RED_W.add(w));
['écarte','protège','vêtement','note','heure','reste','112','respiration','instructions','côté'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});b.fillStyle='#3a2e26';b.fillRect(0,1300,WB,H);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(400,1300,0.6,900)],'#5e5e66');
// personne au sol (u=150) ; sec = intensité des secousses, cote = sur le côté, tete = vêtement sous la tête
function victime(b,T,o={}){const x=330,y=1500,u=150,s=o.sec||0;painted(b,f=>{f.save();f.translate(x+Math.sin(T*31)*6*s,y+Math.cos(T*27)*5*s);f.rotate(-Math.PI/2);
  figure(f,0,0,u,{look:0.3,calme:false,ex:{eye:o.cote?0.1:0.05+0.4*s,brow:0,mouth:0.15},legs:true,near:o.cote?{to:[-0.6*u,-0.2*u],hand:'open',ang:3.0}:{to:[0.3*u+Math.sin(T*23)*0.3*u*s,2.3*u],hand:'rest'},far:o.cote?{to:[0.9*u,1.0*u],bend:-1}:{to:[-0.3*u+Math.cos(T*19)*0.3*u*s,2.2*u],bend:-1}},VICT);f.restore();},LT(u,0.7));
  if(o.tete){b.save();b.translate(x-60,y+70);b.scale(0.9,0.6);b.fillStyle='#7a5aa0';b.beginPath();b.roundRect(-90,-30,180,60,24);b.fill();b.restore();}return [x+0.9*u,y-0.1*u];}
function aidant(b,T,o={}){const x=o.x??930,y=o.y??1130,u=150;return acteur(b,'heros',x,y,u,{lean:o.lean??-0.25,look:1,ex:o.ex||{eye:0.8,brow:0.5,mouth:0.2},near:o.near||{},far:{bend:-1},legs:false,walk:o.walk},{mirror:true,after:o.after});}
function table(b,x){b.fillStyle='#6a4a32';b.fillRect(x-120,1360,240,22);b.fillRect(x-110,1382,16,120);b.fillRect(x+94,1382,16,120);b.fillStyle='#d8d4cc';b.beginPath();b.arc(x+40,1340,20,0,TAU);b.fill();}
function souffle(c,x,y,a,T){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle='rgba(150,210,255,0.9)';c.lineWidth=6;c.lineCap='round';const ph=(T*0.8)%1;for(let i=0;i<3;i++){c.beginPath();c.moveTo(x+10+ph*40,y-20+i*20);c.lineTo(x+50+ph*40,y-20+i*20);c.stroke();}c.restore();}
const VICT={...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]};
const E=T=>salon(T),A=b=>AMB(b);
const R=o=>Object.assign({env:E,amb:A,x:900,k:1,sol:1650,U:150,turn:0.7,look:-0.9,pre:(b,T)=>victime(b,T,{sec:o.sec??0})},o);
const versV=(px,py)=>(x,y,U)=>({to:[px,py],hand:'open',ang:2.6,bend:-1});
const SCENES=[
sc2(R({sec:1,hook:['quelqu’un faisait','une crise convulsive','devant toi ?'],k:0,turn:1,g:'visage',at:['saurais',0.5],ex:'peur',cam:{x:700,y:1150,z:1.0}})),
sc2(R({sec:1,k:0,turn:1,x:1000,g:'pointeF',at:['ecarte',2.4],ex:'inquiet',pre:(b,T)=>{victime(b,T,{sec:1});table(b,lerp(620,1250,ease(seg(T,2.6,3.6))));},cam:{x:720,y:1150,z:1.0},tags:[['SECOUSSES INVOLONTAIRES','rouge','secousses',0.6],['ÉCARTE LES OBJETS DANGEREUX','vert','ecarte',2.4]]})),
sc2(R({sec:1,gF:versV(300,1460),ex:'concentre',post:(b,T)=>{b.save();b.translate(240,1490);b.scale(0.5,0.5);ICO.coussin(b);b.restore();},cam:{x:600,y:1250,z:1.25},cible:[[260,1480],'vetement',1.2,110],tags:[['PROTÈGE SA TÊTE','vert','protege',0.4],['SANS BLOQUER SES MOUVEMENTS','jaune','vetement',2.0]]})),
sc2(R({sec:1,g:'stop',gF:'stopF',ex:'calme',cam:{x:640,y:1220,z:1.1},bul:[['retenir','non','ne le retiens pas','retenir',0.6]],tags:[['NE RETIENS PAS SES BRAS','rouge','retenir',0.6],['NI SES JAMBES','rouge','retenir',1.6]]})),
sc2(R({sec:1,g:'stop',ex:'calme',cam:{x:640,y:1220,z:1.1},bul:[['bouche','non','rien dans la bouche','objet',0.8]],tags:[['AUCUN OBJET, AUCUN DOIGT','rouge','objet',0.8],['DANS SA BOUCHE','rouge','doigt',1.8]]})),
sc2(R({sec:1,g:'stop',ex:'calme',cam:{x:640,y:1220,z:1.1},bul:[['gorgee','non','rien à boire','boire',0.8]],tags:[['RIEN À BOIRE PENDANT LA CRISE','rouge','boire',0.8]]})),
sc2(R({sec:1,g:(x,y,U)=>({to:[x+0.6*U,y+0.4*U],hand:'grip',ang:-1.6}),gF:(x,y,U)=>({to:[x+0.45*U,y+0.55*U],hand:'point',ang:-0.2,bend:-1}),ex:'concentre',look:0.2,cam:{x:700,y:1200,z:1.15},bul:[['horloge','oui','note l’heure','heure',0.6]],tags:[['NOTE L’HEURE DU DÉBUT','vert','heure',0.6],['RESTE AUPRÈS DE LA PERSONNE','vert','reste',2.4]]})),
sc2(R({sec:1,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'inquiet',cam:{x:680,y:1200,z:1.1},big:['5 min',PAL.rouge,'cinq',1.6,110],tags:[['PLUS DE 5 MINUTES OU ÇA RECOMMENCE','rouge','cinq',1.4],['APPELLE LE 112, ET EN CAS DE DOUTE','vert','doute',4.0]]})),
sc2(R({sec:0,gF:versV(470,1430),g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'concentre',cam:{x:600,y:1260,z:1.25},over:(c,t)=>souffle(c,180,1430,1,t),tags:[['APRÈS : CONTRÔLE SA RESPIRATION','vert','respiration',0.6],['SUIS LES INSTRUCTIONS','vert','instructions',2.6]]})),
sc2(R({sec:0,gF:versV(500,1400),g:(x,y,U)=>({to:[x-0.5*U,y+1.9*U],hand:'grip',ang:2.8}),ex:'concentre',cam:{x:640,y:1220,z:1.1},bul:[['cote','oui','sur le côté','cote',2.0]],tags:[['ELLE RESPIRE NORMALEMENT ?','sombre','saurais',0.2],['LES SECOURS TE GUIDENT : SUR LE CÔTÉ','vert','cote',2.0]]})),
sc2(R({sec:0,gF:versV(400,1440),ex:'concentre',cam:{x:520,y:1300,z:1.5},cible:[[360,1450],'xdesserre',0.4,90],tags:[['DESSERRE CE QUI GÊNE','vert','xdesserre',0.4],['AUTOUR DU COU','vert','xdesserre',1.6]]})),
sc2(R({sec:0,pre:(b,T)=>{},post:(b,T)=>acteur(b,VICT,420,1060,160,{lean:0.1,look:0.6,ex:{eye:0.4,brow:0.6,mouth:0.1},near:{to:[420+0.9*160,1060+2.2*160],hand:'rest'},legs:false}),gF:versV(600,1220),ex:'rassure',parle:true,cam:{x:660,y:1180,z:1.1},tags:[['ELLE PEUT ÊTRE CONFUSE','sombre','xconfuse',0.6],['PARLE-LUI CALMEMENT, RASSURE-LA','vert','xconfuse',2.0]]})),
(c,t,d)=>fin(c,t,d,[['Écarte les objets, protège sa tête',PAL.vert],['Ne la retiens pas, rien dans la bouche',PAL.rouge],['Note l’heure, reste avec elle',PAL.vert],['Plus de 5 min ou doute : 112',PAL.rouge]]),
];
