['rouges','clignotent','barrières','referment','train','coincée'].forEach(w=>RED_W.add(w));
CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['libre','avance','sortir','éloignez-vous','alerte','sécurité','attends'].forEach(w=>GREEN_W.add(w));
const LUM=b=>ambiance(b,[{x:760,y:900,r:1300,c:'rgba(200,210,240,0.55)'},LAMPE(700,1300,0.6,900)],'#4a5060');
function pn(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');passageNiveau(b,T,o);if(o.car!=null)voiture(b,o.car,o.carY??1450,0.85,'#3c8fd0',{phares:true,warning:o.warn,T});
  if(o.car2!=null)voiture(b,o.car2,1590,0.85,'#8a8e94',{});LUM(b);if(o.feux){b.save();b.globalCompositeOperation='lighter';const on=Math.sin(T*7)>0;b.fillStyle=rg(b,on?152:208,990,0,160,[[0,'rgba(255,60,40,0.6)'],[1,'rgba(255,60,40,0)']]);b.fillRect(0,820,420,340);b.restore();}return B;}
ICO.panneauSNCF=c=>{c.fillStyle='#f4f6f8';c.beginPath();c.roundRect(-80,-90,160,180,14);c.fill();c.fillStyle='#1a4aa0';c.fillRect(-80,-90,160,50);c.font='900 26px M';c.fillStyle='#fff';c.textAlign='center';c.textBaseline='middle';c.fillText('APPEL',0,-64);c.save();c.translate(0,24);c.scale(0.5,0.5);c.fillStyle='#1a1e26';c.beginPath();c.moveTo(-60,-50);c.quadraticCurveTo(-80,40,30,80);c.lineTo(60,50);c.lineTo(20,20);c.lineTo(0,34);c.quadraticCurveTo(-30,10,-26,-16);c.lineTo(-6,-30);c.lineTo(-30,-70);c.closePath();c.fill();c.restore();};
// voiture + conducteur derrière la vitre
function pnV(T,o={}){const B=pn(T,o),b=B.getContext('2d');if(o.car!=null&&o.chauffeur!==false)dansVoiture(b,T,o.car,o.carY??1450,0.85,{ex:o.ex,look:o.look});return [B,b];}
const SCENES=[
// 0 : la voiture est coincée, il en est sorti et panique
(c,t,d)=>{const k=ease(seg(t,0.2,0.8));const [B,b]=pnV(t,{feux:true,barriere:1,car:760,warn:true,chauffeur:false});
  heros2(b,t,1180,0,{U:84,sol:1610,tr:0.7*k,ex:{eye:1,brow:1.2*k,mouth:0.9*k},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.visage(x,y,U),k),far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.stopF(x,y,U),k)});
  accroche(c,t,d,B,camAt(t,d,{x:900,y:1250,z:1.15},{x:960,y:1260,z:1.28}),['ta voiture restait','coincée sur des rails ?']);},
// 1 : bouchon devant les rails, il fronce les sourcils
(c,t,d)=>{const k=ease(seg(t,0.2,d));const cx=lerp(-200,320,k);const [B,b]=pnV(t,{car:cx,carY:1600,car2:lerp(700,820,k),ex:{eye:1,brow:0.6,mouth:0.2}});
  vue2(c,B,{x:700,y:1300,z:1.0});tag(c,'UN BOUCHON SE FORME',T1,clamp((t-C('bouchon',0.6))/0.3),'sombre');tag(c,'JUSTE AVANT LES RAILS',T2,clamp((t-C('rails',2.0))/0.3),'rouge',40);},
// 2 : il vérifie que la sortie est libre (regard + flèche)
(c,t,d)=>{const [B,b]=pnV(t,{car:-150,carY:1600,car2:1250,look:1,ex:{eye:1,brow:0.3,mouth:0.1}});
  vue2(c,B,{x:600,y:1350,z:1.15},()=>{fleche2(c,200,1420,1000,1420,seg(t,0.4,1.4),PAL.vert);cible2(c,1000,1420,120,clamp((t-C('libre',1.6))/0.3),t);});
  tag(c,'AVANT DE TRAVERSER',T1,clamp((t-0.1)/0.3),'sombre');tag(c,'VÉRIFIE QUE LA SORTIE EST LIBRE',T2,clamp((t-C('libre',1.6))/0.3),'vert',38);},
// 3 : feux rouges, il reste avant (geste stop vers nous)
(c,t,d)=>{const on=t>C('clignotent',1.0)-0.3;const [B,b]=pnV(t,{feux:on,car:-150,carY:1600,barriere:0,look:0.5,ex:{eye:1,brow:0.7,mouth:0.1}});
  vue2(c,B,{x:420,y:1250,z:1.3},()=>{cible2(c,180,990,90,clamp((t-C('clignotent',1.0))/0.3),t);});
  tag(c,'FEUX ROUGES CLIGNOTANTS',T1,clamp((t-C('clignotent',1.0))/0.3),'rouge',40);tag(c,'RESTE AVANT LE PASSAGE',T2,clamp((t-C('reste',1.9))/0.3),'vert',42);},
// 4 : les barrières se referment autour de lui, il est inquiet
(c,t,d)=>{const k=ease(seg(t,C('referment',1.1)-0.4,C('referment',1.1)+0.6));const [B,b]=pnV(t,{feux:true,barriere:k,car:760,warn:true,ex:{eye:1,brow:1.1*k,mouth:0.6*k},look:-0.5});
  const zm=ease(seg(t,0.2,1.4));vue2(c,B,secoue2(camAt(zm,1,{x:780,y:1330,z:1.2},{x:824,y:1395,z:3.0},ease),t,3*k));tag(c,'LES BARRIÈRES SE REFERMENT',T1,clamp((t-C('referment',1.1))/0.3),'rouge',40);tag(c,'DÉGAGE LES RAILS IMMÉDIATEMENT',T2,clamp((t-C('degager',3.0))/0.3),'vert',38);},
// 5 : la voiture roule encore, il franchit la barrière
(c,t,d)=>{const k=ease(seg(t,0.4,d-0.2));const [B,b]=pnV(t,{feux:true,barriere:1,car:lerp(760,1380,k),warn:true,ex:{eye:1,brow:0.8,mouth:0.3}});
  vue2(c,B,{x:950,y:1300,z:1.05},()=>{fleche2(c,900,1700,1400,1700,seg(t,0.2,0.9),PAL.vert);});
  tag(c,'TA VOITURE ROULE ENCORE ?',T1,clamp((t-0.1)/0.3),'sombre');tag(c,'FRANCHIS LA BARRIÈRE',T2,clamp((t-C('franchis',2.1))/0.3),'vert',42);},
// 6 : bloquée : il fait sortir sa famille et l'éloigne des voies en montrant la direction
(c,t,d)=>{const k=ease(seg(t,C('sortir',2.3)-0.6,d));const [B,b]=pnV(t,{feux:true,barriere:1,car:760,warn:true,chauffeur:false});
  for(const [who,dx,s0,u] of [['femme',-60,0.12,80],['enfant',40,0.22,58]]){const kk=ease(clamp((k-s0)/0.75));const x=lerp(700+dx,1260+dx,kk);acteur(b,who,x,1690-6.35*u,u,{walk:kk>0&&kk<1?pas2(x,700+dx,u):null,legs:true,lean:0.08,look:1,ex:{eye:0.9,brow:0.7,mouth:0.3}});}
  const kh=ease(seg(t,0.2,1.2));const xh=lerp(860,1380,ease(clamp((k-0.05)/0.9)));heros2(b,t,xh,0,{U:86,sol:1700,walk:k>0.05&&k<0.95?pas2(xh,860,86):null,ex:{eye:1,brow:0.8,mouth:0.5},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.pointe(x,y,U),kh),look:1});
  vue2(c,B,{x:980,y:1350,z:1.05},()=>{fleche2(c,900,1780,1450,1780,clamp((t-C('sortir',2.3))/0.6),PAL.vert);});
  tag(c,'LA VOITURE NE BOUGE PLUS ?',T1,clamp((t-0.1)/0.3),'rouge',38);tag(c,'TOUT LE MONDE SORT ET S’ÉLOIGNE',T2,clamp((t-C('sortir',2.3))/0.3),'vert',36);},
// 7 : à l'abri, il appelle le numéro affiché sur le panneau
(c,t,d)=>{const [B,b]=pnV(t,{feux:true,barriere:1,car:400,warn:true,chauffeur:false});b.save();b.translate(1340,1180);b.scale(0.9,0.9);ICO.panneauSNCF(b);b.restore();b.fillStyle='#444';b.fillRect(1334,1260,12,380);
  const kp=ease(seg(t,0.3,1.2));const P=heros2(b,t,1080,0,{U:105,sol:1760,ex:{eye:1,brow:0.5,mouth:0.25},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.tel(x,y,U),kp),tenir:kp>0.5?{nom:'smartphone',s:0.006,ang:-0.3}:null,far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.pointeF(x,y,U),0)});
  vue2(c,B,{x:1060,y:1300,z:1.25},()=>{cible2(c,1340,1180,110,clamp((t-C('alerte',1.8)+0.2)/0.3),t);});
  tag(c,'UNE FOIS EN SÉCURITÉ',T1,clamp((t-0.1)/0.3),'sombre',40);tag(c,'APPELLE LE NUMÉRO AFFICHÉ',T2,clamp((t-C('alerte',1.8))/0.3),'vert',40);},
// 8 : le train arrive, il regarde de loin, bras écartés pour retenir
(c,t,d)=>{const B=pn(t,{feux:true,barriere:1,train:seg(t,0.2,d+1.5)}),b=B.getContext('2d');heros2(b,t,1250,0,{U:95,sol:1840,ex:{eye:1,brow:1,mouth:0.6},look:-0.8,near:G2.stop,far:G2.stopF,tr:0.3});
  vue2(c,B,secoue2({x:820,y:1300,z:1.05},t,5));tag(c,'UN TRAIN NE PEUT PAS S’ARRÊTER VITE',T1,clamp((t-0.2)/0.3),'rouge',36);tag(c,'IL LUI FAUT UNE DISTANCE ÉNORME',T2,clamp((t-C('distance',1.5))/0.3),'rouge',36);},
// 9 : il attend devant le passage (geste stop), repart quand tout est ouvert et éteint
(c,t,d)=>{const op=ease(seg(t,C('extinction',3.5),C('extinction',3.5)+1.0));const B=pn(t,{feux:op<0.5,barriere:1-op}),b=B.getContext('2d');
  heros2(b,t,620,0,{U:100,sol:1800,ex:{eye:1,brow:lerp(0.6,0.1,op),mouth:lerp(0.1,0.35,op)},look:-0.6,near:(x,y,U)=>mix2(G2.stop(x,y,U),G2.reposN(x,y,U),op)});
  vue2(c,B,{x:560,y:1300,z:1.2},()=>{cible2(c,180,990,90,clamp((t-C('extinction',3.5)+0.4)/0.3)*(1-op*0.5),t);});
  tag(c,'MÊME APRÈS LE PASSAGE DU TRAIN',T1,clamp((t-0.1)/0.3),'sombre',38);tag(c,'ATTENDS : BARRIÈRES OUVERTES, FEUX ÉTEINTS',T2,clamp((t-C('attends',2.0))/0.3),'vert',32);},
// + : il ne retourne pas chercher un objet dans la voiture
(c,t,d)=>{const [B,b]=pnV(t,{feux:true,barriere:1,car:760,warn:true,chauffeur:false});const w=ease(seg(t,0.3,1.3)),s=ease(seg(t,C('objet',1.6)-0.3,C('objet',1.6)+0.3));const xx=lerp(1300,1180,w*(1-s));
  heros2(b,t,xx,0,{U:86,sol:1700,turn:s>0.5?1:0.3,mirror:s<0.5,walk:w>0&&w<1&&s<0.5?pas2(1300,xx,86):null,ex:{eye:1,brow:0.8,mouth:0.3},look:-1,far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.stopF(x,y,U),s)});
  vue2(c,B,{x:960,y:1350,z:1.05},()=>{croix2(c,760,1380,150,clamp((t-C('objet',1.6))/0.3));});tag(c,'NE RETOURNE JAMAIS DANS LA VOITURE',T1,clamp((t-0.3)/0.3),'rouge',36);tag(c,'MÊME POUR UN OBJET',T2,clamp((t-C('objet',1.6))/0.3),'rouge',42);},
// + : il tient l'enfant par la main en s'éloignant
(c,t,d)=>{const [B,b]=pnV(t,{feux:true,barriere:1,car:760,warn:true,chauffeur:false});const w=ease(seg(t,0.2,d));const xh=lerp(900,1300,w),xe=xh+120;
  acteur(b,'enfant',xe,1700-6.35*58,58,{walk:w>0&&w<1?pas2(xe,1020,58):null,legs:true,look:-0.5,turn:0.5,ex:{eye:0.9,brow:0.6,mouth:0.2},far:{to:[xh+0.95*86,1700-6.35*86+2.3*86],hand:'grip'}});
  heros2(b,t,xh,0,{U:86,sol:1700,walk:w>0&&w<1?pas2(xh,900,86):null,ex:{eye:1,brow:0.6,mouth:0.3},look:0.6,near:(x,y,U)=>({to:[xe-0.3*58,1700-6.35*58+2.2*58],hand:'grip',ang:0.4})});
  vue2(c,B,{x:1050,y:1380,z:1.15},()=>{cible2(c,xh+90,1700-6.35*86+2.4*86,70,clamp((t-C('enfants',0.3)-0.5)/0.3),t);});tag(c,'GARDE LES ENFANTS PRÈS DE TOI',T1,clamp((t-C('enfants',0.3))/0.3),'vert',38);tag(c,'TIENS-LES PAR LA MAIN',T2,clamp((t-2.2)/0.3),'vert',42);},
(c,t,d)=>fin(c,t,d,[['Sortie libre avant de traverser',PAL.vert],['Feux rouges : reste avant',PAL.rouge],['Coincé : avance ou sors et éloigne-toi',PAL.vert],['En sécurité : alerte le numéro affiché',PAL.vert]]),
];
