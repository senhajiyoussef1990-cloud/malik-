CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['tique','lyme','écraser','creuse','plaque','fièvre','douleurs','fatigue'].forEach(w=>RED_W.add(w));
['retire-la','tire-tique','crochet','traction','rotation','désinfecte','lave','surveille','consulte','professionnel'].forEach(w=>GREEN_W.add(w));
function sentier(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sentier',T);return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.6)'}],'#c4c4c8');
// promeneur qui regarde sa jambe
function promeneur(b,T,x,y,u,k=1,o={}){const R=acteur(b,'heros',x,y,u,{lean:0.18*k,look:0.95,tilt:0.25*k,ex:{eye:0.9,brow:0.6*k,mouth:0.2*k},near:o.near||{to:[x+0.5*u,y+2.6*u],hand:'point',ang:1.6},far:{to:[x+0.1*u,y+2.2*u],bend:-1},walk:o.walk});
  const tx=x+0.22*u,ty=y+3.55*u;b.save();b.translate(tx,ty);b.scale(0.16*u/100,0.16*u/100);ICO.tique(b);b.restore();return [tx,ty];}
// gros plan peau + tique + tire-tique : a = approche (0..1), r = rotation/traction (0..1)
function grosPlan(c,t,a,r,o={}){darkBg(c);c.save();c.fillStyle=lg(c,0,700,0,1300,[[0,'#d8a888'],[1,'#c08a6a']]);c.beginPath();c.roundRect(-40,760,W+80,460,60);c.fill();
  c.fillStyle='rgba(120,70,50,0.12)';for(let i=0;i<40;i++){const r2=mulberry(i);c.beginPath();c.arc(r2()*W,780+r2()*420,3,0,TAU);c.fill();}
  const lift=r*120;c.save();c.translate(W/2,900-lift);c.rotate(r*Math.PI*1.2);c.scale(1.5,1.5);ICO.tique(c);c.restore();
  if(a>0){const x=lerp(W+300,W/2+40,ease(a));c.save();c.translate(x,940-lift);c.rotate(r*Math.PI*1.2*0.5);c.scale(-2.2,2.2);ICO.tireTique(c);c.restore();}
  if(r>0){c.strokeStyle=PAL.vert;c.lineWidth=10;c.lineCap='round';c.beginPath();c.arc(W/2,900-lift,190,-0.6,-0.6+r*4.5);c.stroke();}c.restore();}
// promeneur vu de face : la tique est sur le tibia de sa jambe droite
const SOLT=1640,UT=140;
const tibia=(P)=>[P.x+0.32*P.U,SOLT-1.25*P.U];
function marcheur(b,T,k=0,o={}){const P=heros2(b,T,o.x??620,k,{U:UT,sol:SOLT,...o});if(o.tique!==false){const q=tibia(P);b.save();b.translate(q[0],q[1]);b.scale(0.2,0.2);ICO.tique(b);b.restore();}return P;}
const montreJambe=(x,y,U)=>({to:[x+0.55*U,y+3.6*U],hand:'point',ang:1.7});
const SCENES=[
// 0 : il s'arrête, regarde sa jambe : une tique !
(c,t,d)=>{const [B,b]=sentier(t);const a=ease(seg(t,0.4,1.2));const P=marcheur(b,t,0.35*a,{look:0.3,tilt:0.25*a,ex:{eye:1,brow:0.9*a,mouth:0.5*a},near:(x,y,U)=>mix2(G2.reposN(x,y,U),montreJambe(x,y,U),a)});JOUR(b);
  accroche(c,t,d,B,camAt(t,d,{x:760,y:1100,z:1.0},{x:760,y:1120,z:1.08}),['une tique','s’accrochait à ta peau ?']);},
// 1 : gros plan sur la tique fixée au tibia
(c,t,d)=>{const [B,b]=sentier(t);const P=marcheur(b,t,0.35,{look:0.3,tilt:0.25,ex:{eye:1,brow:0.8,mouth:0.3},near:montreJambe});JOUR(b);const q=tibia(P);const zm=ease(seg(t,0.4,1.6));
  vue2(c,B,camAt(zm,1,{x:760,y:1120,z:1.08},{x:q[0],y:q[1]-80,z:2.6},ease),()=>{cible2(c,q[0],q[1],60,clamp((t-C('tique',2.5)+0.3)/0.3),t);});tag(c,'APRÈS UNE PROMENADE',T1,clamp((t-0.2)/0.3),'sombre',40);tag(c,'UNE TIQUE SUR TA JAMBE',T2,clamp((t-C('jambe',3.3)-0.2)/0.3),'rouge',40);},
// 2 : il sort son tire-tique : il faut la retirer vite
(c,t,d)=>{const [B,b]=sentier(t);const k=ease(seg(t,0,0.8));marcheur(b,t,0,{ex:{eye:1,brow:0.5,mouth:0.2},look:0.5,near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+0.9*U,y+0.9*U],hand:'grip',ang:-1.2},k),tenir:k>0.5?{nom:'tireTique',s:0.006,ang:-0.6}:null});JOUR(b);
  vue2(c,B,{x:760,y:1060,z:1.15});bulle2(c,'tique',W-210,760,0.75,clamp((t-C('lyme',4.0)+0.3)/0.3),'','maladie de Lyme');tag(c,'RETIRE-LA RAPIDEMENT',T1,clamp((t-C('retire',0.3))/0.3),'vert',42);},
// 3 : pas de produit sur la tique (il repousse le flacon)
(c,t,d)=>{const [B,b]=sentier(t);const s=ease(seg(t,C('produit',1.0)-0.4,C('produit',1.0)));marcheur(b,t,0,{ex:{eye:1,brow:0.6,mouth:0.2},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.stop(x,y,U),s)});JOUR(b);
  vue2(c,B,{x:760,y:1060,z:1.15});bulle2(c,'flacon',W-230,900,0.95,s,'non','aucun produit');tag(c,'N’APPLIQUE AUCUN PRODUIT',T1,clamp((t-C('produit',1.0))/0.3),'rouge',40);tag(c,'AVANT DE LA RETIRER',T2,clamp((t-1.8)/0.3),'rouge',42);},
(c,t,d)=>{grosPlan(c,t,seg(t,C('crochet',1.8)-0.6,C('crochet',1.8)+0.6),0);grade(c,t,{vig:0.45});kicker(c,'UTILISE UN TIRE-TIQUE',300,1);
  tag(c,'CROCHET SOUS LA TIQUE, PRÈS DE LA PEAU',420,clamp((t-C('crochet',1.8))/0.3),'vert',34);tag(c,'SANS L’ÉCRASER',510,clamp((t-C('ecraser',4.0))/0.3),'rouge',42);},
(c,t,d)=>{grosPlan(c,t,1,ease(seg(t,C('traction',1.4)-0.2,d-0.3)));grade(c,t,{vig:0.45});kicker(c,'DOUCEMENT',300,1);
  tag(c,'TRACTION',420,clamp((t-C('traction',1.4))/0.3),'vert',44);tag(c,'+ ROTATION',510,clamp((t-C('rotation',2.4))/0.3),'vert',44);},
// 6 : il en reste un morceau : il ne creuse pas, demande conseil
(c,t,d)=>{const [B,b]=sentier(t);const s=ease(seg(t,C('creuse',2.2)-0.5,C('creuse',2.2)));marcheur(b,t,0,{tique:false,ex:{eye:1,brow:0.6,mouth:0.2},look:0.4,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.stop(x,y,U),s)});JOUR(b);
  vue2(c,B,{x:760,y:1060,z:1.15});bulle2(c,'medecin',W-210,800,0.8,clamp((t-C('professionnel',4.1))/0.3),'oui','un professionnel');tag(c,'UNE PARTIE RESTE DANS LA PEAU ?',T1,clamp((t-0.2)/0.3),'sombre',36);tag(c,'NE CREUSE PAS',T2,clamp((t-C('creuse',2.2))/0.3),'rouge',46);},
// 7 : il désinfecte la peau, puis se lave les mains
(c,t,d)=>{const [B,b]=sentier(t);const lav=t>C('mains',2.2)-0.3;const fr=Math.sin(t*10)*0.12;const P=marcheur(b,t,lav?0:0.35,{tique:false,ex:{eye:0.9,brow:0.3,mouth:0.1},look:0.3,tilt:lav?0.1:0.25,near:lav?(x,y,U)=>({to:[x+0.2*U+fr*U,y+1.5*U],hand:'open',ang:-2.6}):montreJambe,far:lav?(x,y,U)=>({to:[x-0.1*U-fr*U,y+1.5*U],hand:'open',ang:-0.4,bend:-1}):G2.reposF,tenir:lav?null:{nom:'antiseptique',s:0.0055,ang:0.6}});JOUR(b);
  vue2(c,B,{x:760,y:1080,z:1.15});bulle2(c,'savon',W-210,800,0.75,lav?1:0,'','lave tes mains');tag(c,'DÉSINFECTE LA PEAU',T1,clamp((t-C('desinfecte',0.3))/0.3),'vert',42);tag(c,'PUIS LAVE TES MAINS',T2,clamp((t-C('mains',2.2))/0.3),'vert',42);},
// 8 : pendant un mois, il surveille la zone : une plaque rouge qui s'étend -> consulter
(c,t,d)=>{const [B,b]=sentier(t);const P=marcheur(b,t,0.35,{tique:false,look:0.3,tilt:0.25,ex:{eye:1,brow:0.6,mouth:0.2},near:montreJambe});const q=tibia(P);const r=ease(seg(t,C('plaque',2.5)-0.3,d));if(r>0){b.fillStyle='rgba(220,50,50,0.35)';b.beginPath();b.arc(q[0],q[1],20+60*r,0,TAU);b.fill();b.strokeStyle='rgba(220,50,50,0.8)';b.lineWidth=6;b.beginPath();b.arc(q[0],q[1],20+60*r,0,TAU);b.stroke();}JOUR(b);
  vue2(c,B,{x:q[0],y:q[1]-200,z:1.9});bulle2(c,'calendrier',W-200,650,0.7,clamp((t-C('mois',1.6))/0.3),'','1 mois');tag(c,'SURVEILLE LA ZONE PENDANT UN MOIS',T1,clamp((t-C('mois',1.6)-0.3)/0.3),'vert',34);tag(c,'PLAQUE ROUGE QUI S’ÉTEND : CONSULTE',T2,clamp((t-C('plaque',2.5))/0.3),'rouge',34);},
// 9 : fièvre, douleurs, fatigue : il se sent mal et consulte
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',t,{nuit:false});heros2(b,t,620,0,{ex:{eye:0.5,brow:0.7,mouth:0.15},tilt:0.12,near:(x,y,U)=>({to:[x+0.2*U,y-1.0*U],hand:'open',ang:-2.4}),far:(x,y,U)=>({to:[x-0.5*U,y+2.0*U],hand:'rest',ang:1.6,bend:-1})});ambiance(b,[LAMPE(700,300,1.0)],'#8a8e96');
  vue2(c,B,{x:760,y:1060,z:1.15});bulle2(c,'thermo',W-210,680,0.6,clamp((t-C('fievre',1.4))/0.3),'','fièvre');bulle2(c,'choc',W-210,960,0.6,clamp((t-C('fievre',1.4)-0.6)/0.3),'','douleurs');bulle2(c,'repos',W-210,1240,0.6,clamp((t-C('fatigue',3.0))/0.3),'','fatigue');tag(c,'CONSULTE AUSSI',T1,clamp((t-0.3)/0.3),'vert',44);},
// + : avant la promenade : vêtements longs, couvrants et clairs
(c,t,d)=>{const [B,b]=sentier(t);heros2(b,t,620,0,{U:UT,sol:SOLT,who:{...HEROS2,shirt:[236,228,210],shirtD:[190,182,164],pants:[214,204,180]},ex:{eye:0.9,brow:0.1,mouth:0.35},look:0.5});JOUR(b);
  vue2(c,B,{x:760,y:1080,z:1.05});bulle2(c,'vetementClair',W-200,800,0.8,clamp((t-C('longs',2.0))/0.3),'oui','longs et clairs');tag(c,'AVANT UNE PROMENADE EN NATURE',T1,clamp((t-0.2)/0.3),'sombre',36);tag(c,'VÊTEMENTS LONGS, COUVRANTS, CLAIRS',T2,clamp((t-C('longs',2.0))/0.3),'vert',34);},
// + : au retour, il inspecte tout son corps
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',t,{nuit:false});const ph=seg(t,0.4,d-0.4);const a=ph<0.5?ease(ph*2):1-ease((ph-0.5)*2);const P=heros2(b,t,620,0,{ex:{eye:1,brow:0.4,mouth:0.1},look:ph<0.5?0.8:0.2,tilt:0.15,near:(x,y,U)=>mix2({to:[x+1.3*U,y+0.6*U],hand:'open',ang:-0.3},{to:[x+0.3*U,y-1.1*U],hand:'open',ang:-2.4},ph<0.5?0:1),far:(x,y,U)=>({to:[x-0.2*U,y+1.2*U],hand:'point',ang:-0.2,bend:-1})});ambiance(b,[LAMPE(700,300,1.1)],'#8a8e96');
  vue2(c,B,{x:760,y:1000,z:1.2},()=>{if(ph<0.5)cible2(c,P.x+1.0*P.U,P.yNeck+0.7*P.U,90,clamp((t-C('inspecte',0.6))/0.3),t);else cible2(c,P.x,P.yNeck-1.0*P.U,90,1,t);});tag(c,'AU RETOUR, INSPECTE TOUT TON CORPS',T1,clamp((t-C('inspecte',0.6))/0.3),'vert',34);tag(c,'PLIS DE LA PEAU, CUIR CHEVELU',T2,clamp((t-2.6)/0.3),'vert',38);},
(c,t,d)=>fin(c,t,d,[['Retire-la vite, au tire-tique',PAL.vert],['Aucun produit, ne l’écrase pas',PAL.rouge],['Désinfecte, lave tes mains',PAL.vert],['Plaque rouge ou fièvre : consulte',PAL.rouge]]),
];
