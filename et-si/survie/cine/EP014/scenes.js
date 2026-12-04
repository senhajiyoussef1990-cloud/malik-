CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['allergique','gonflement','langue','respiratoire','piqûre'].forEach(w=>RED_W.add(w));
['112','auto-injecteur','adrénaline','notice','surveillance','médecin','trousse','apprends','montre'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});b.fillStyle='#6a4a32';b.fillRect(300,1380,700,40);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(300,600,0.5)],'#55555e');
const visage=(c,f)=>{c.fillStyle=rgb(PERSOS.heros.skin);c.beginPath();c.arc(0,0,72,0,TAU);c.fill();c.fillStyle=PERSOS.heros.hair;c.beginPath();c.arc(0,-24,74,Math.PI,0);c.fill();c.fillStyle='#222';c.beginPath();c.arc(-24,4,7,0,TAU);c.arc(24,4,7,0,TAU);c.fill();f(c);};
ICO.langue=c=>visage(c,c=>{c.fillStyle='#3a1712';c.beginPath();c.ellipse(0,36,24,18,0,0,TAU);c.fill();c.fillStyle='#e05a6a';c.beginPath();c.ellipse(0,46,22,16,0,0,TAU);c.fill();c.fillStyle='rgba(229,57,53,0.25)';c.beginPath();c.arc(0,10,76,0,TAU);c.fill();});
ICO.souffle=c=>visage(c,c=>{c.fillStyle='#3a1712';c.beginPath();c.ellipse(0,38,14,18,0,0,TAU);c.fill();c.strokeStyle='rgba(200,220,255,0.9)';c.lineWidth=6;for(let i=0;i<3;i++){c.beginPath();c.moveTo(80,10+i*16);c.lineTo(110+i*6,10+i*16);c.stroke();}});
ICO.guepe=c=>{c.fillStyle='#f0c020';c.beginPath();c.ellipse(0,0,70,40,0,0,TAU);c.fill();c.fillStyle='#222';for(const x of [-30,0,30])c.fillRect(x-8,-38,16,76);c.fillStyle='rgba(220,235,255,0.8)';c.beginPath();c.ellipse(-10,-50,30,18,-0.4,0,TAU);c.ellipse(20,-50,30,18,0.4,0,TAU);c.fill();};
ICO.trousse=c=>{c.fillStyle='#d33';c.beginPath();c.roundRect(-90,-60,180,130,20);c.fill();c.fillStyle='#fff';c.fillRect(-14,-40,28,90);c.fillRect(-45,-9,90,28);c.fillStyle='#a22';c.fillRect(-30,-78,60,22);};
ICO.famille=c=>{for(const [x,s,w] of [[-50,1,'heros'],[50,0.95,'femme'],[0,0.7,'enfant']]){c.save();c.translate(x,w==='enfant'?30:0);c.scale(s,s);c.fillStyle=rgb(PERSOS[w].skin);c.beginPath();c.arc(0,-40,30,0,TAU);c.fill();c.fillStyle=rgb(PERSOS[w].shirt);c.beginPath();c.roundRect(-34,-6,68,80,24);c.fill();c.restore();}};
function malade(b,T,k,o={}){return acteur(b,'heros',640,880,210,{lean:0.04*k,look:0.6,ex:{eye:lerp(0.7,1,k),brow:0.9*k,mouth:0.6*k},near:o.near||{to:[640+0.75*210,880+0.1*210],hand:'grip',ang:-2.6},far:o.far||{bend:-1}});}
const gorge=(x,y,U)=>({to:[x+0.3*U,y+0.25*U],hand:'grip',ang:-2.4}),gorgeF=(x,y,U)=>({to:[x-0.2*U,y+0.3*U],hand:'grip',ang:-0.8,bend:-1});
const cuisse=(x,y,U)=>({to:[x+0.45*U,y+3.35*U],hand:'grip',ang:1.35});
function piece(T){const [B,b]=salon(T);b.fillStyle='#e8e2d6';b.beginPath();b.ellipse(1150,1370,90,22,0,0,TAU);b.fill();return [B,b];}
function femme(b,T,x,o={}){return heros2(b,T,x,0,{who:PERSOS.femme,turn:o.turn??0.5,mirror:o.mirror,ex:o.ex||{eye:0.9,brow:0.6,mouth:0.3},look:o.look??-0.8,near:o.near,far:o.far,tenir:o.tenir,ombre:true});}
const SCENES=[
// 0 : après le repas, la gorge se serre
(c,t,d)=>{const [B,b]=piece(t);const k=ease(seg(t,0.3,1.2));heros2(b,t,620,0,{tr:0.35*k,ex:{eye:1,brow:1.1*k,mouth:0.8*k},near:(x,y,U)=>mix2(G2.reposN(x,y,U),gorge(x,y,U),k),far:(x,y,U)=>mix2(G2.reposF(x,y,U),gorgeF(x,y,U),k)});AMB(b);
  accroche(c,t,d,B,camAt(t,d,{x:760,y:860,z:1.0},{x:740,y:800,z:1.12}),['tu faisais une réaction','allergique grave ?']);},
// 1 : repas ou piqûre : une guêpe passe, il la suit des yeux
(c,t,d)=>{const [B,b]=piece(t);const gx=lerp(1300,760,seg(t,C('piqure',1.2)-0.6,d)),gy=780+Math.sin(t*9)*30;heros2(b,t,620,0,{ex:{eye:1,brow:0.4,mouth:0.2},look:gx>700?1:0,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.stop(x,y,U),seg(t,C('piqure',1.2),C('piqure',1.2)+0.5))});
  b.save();b.translate(gx,gy);b.scale(0.35,0.35);ICO.guepe(b);b.restore();AMB(b);
  vue2(c,B,{x:800,y:1050,z:1.1},()=>{cible2(c,1150,1370,110,clamp((t-C('repas',0.7))/0.3)*(1-seg(t,1.0,1.4)),t);});
  tag(c,'APRÈS UN REPAS OU UNE PIQÛRE',T1,clamp((t-0.2)/0.3),'sombre',38);tag(c,'ÇA PEUT DEVENIR UNE URGENCE',T2,clamp((t-2.6)/0.3),'rouge',38);},
// 2 : langue qui gonfle, souffle court : mains à la gorge
(c,t,d)=>{const [B,b]=piece(t);const P=heros2(b,t,620,0,{tr:0.4,ex:{eye:1,brow:1.2,mouth:0.9},near:gorge,far:gorgeF,tilt:0.1});AMB(b);
  vue2(c,B,{x:700,y:900,z:1.35},()=>{cible2(c,P.x+0.05*P.U,P.yNeck-0.1*P.U,120,clamp((t-C('langue',1.1)+0.2)/0.3),t);});
  bulle2(c,'langue',W-220,760,0.85,clamp((t-C('langue',1.1))/0.3),'','langue qui gonfle');bulle2(c,'souffle',W-220,1150,0.85,clamp((t-C('respiratoire',2.3))/0.3),'','souffle court');
  tag(c,'DES SIGNES QUI DOIVENT ALERTER',T1,clamp((t-C('alerter',3.5)+0.4)/0.3),'rouge',38);},
// 3 : il appelle le 112, sa compagne arrive pour l'aider
(c,t,d)=>{const [B,b]=piece(t);const kp=ease(seg(t,0,0.6));heros2(b,t,560,0,{ex:{eye:1,brow:0.9,mouth:0.4},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.tel(x,y,U),kp),tenir:kp>0.5?{nom:'smartphone',s:0.006,ang:-0.3}:null,far:gorgeF});
  const kf=ease(seg(t,C('demande',2.3)-0.6,C('demande',2.3)+0.6));const xf=lerp(1500,1080,kf);femme(b,t,xf,{turn:kf<1?0.3:0.6,ex:{eye:1,brow:0.8,mouth:0.4},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.telDevant(x,y,U),kf),tenir:kf>0.6?{nom:'smartphone',s:0.006}:null});AMB(b);
  vue2(c,B,{x:800,y:1060,z:1.05});gros2(c,'112',1250,clamp((t-C('appelle',0.3))/0.3),PAL.vert,110);
  tag(c,'APPELLE IMMÉDIATEMENT LE 112',T1,clamp((t-C('appelle',0.3))/0.3),'vert',40);tag(c,'OU FAIS-LE FAIRE',T2,clamp((t-C('demande',2.3))/0.3),'vert',42);},
// 4 : auto-injecteur dans la cuisse (ralenti + gros plan)
(c,t,d)=>{const [B,b]=piece(t);const tt=ralenti2(t,1.4,3.0,0.5);const ki=ease(seg(tt,0.6,1.8));const P=heros2(b,t,620,0.25*ki,{ex:{eye:1,brow:0.8,mouth:0.3},look:0.2,near:(x,y,U)=>mix2(G2.poitrine(x,y,U),cuisse(x,y,U),ki),tenir:{nom:'stylo',s:0.0062,ang:1.0},far:(x,y,U)=>mix2(G2.reposF(x,y,U),gorgeF(x,y,U),0.3)});AMB(b);
  const zm=ease(seg(t,1.8,2.6));const cam=camAt(zm,1,{x:760,y:1100,z:1.05},{x:P.x+0.45*P.U,y:P.yNeck+3.2*P.U,z:2.0},ease);
  vue2(c,B,cam,()=>{cible2(c,P.x+0.45*P.U,P.yNeck+3.35*P.U,110,clamp((t-2.6)/0.3),t);});
  tag(c,'AUTO-INJECTEUR PRESCRIT ?',T1,clamp((t-C('auto',0.8))/0.3),'sombre',40);tag(c,'UTILISE-LE SANS ATTENDRE',T2,clamp((t-C('attendre',4.0)+0.4)/0.3),'vert',40);},
// 5 : il lit la notice
(c,t,d)=>{const [B,b]=piece(t);const kn=ease(seg(t,0.2,1.0));heros2(b,t,620,0,{ex:{eye:0.8,brow:0.6,mouth:0.1},look:0.3,tilt:0.12,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.poitrine(x,y,U),kn),far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.poitrineF(x,y,U),kn),tenir:kn>0.5?{nom:'notice',s:0.0075,ang:0,dx:-0.3,dy:-0.4}:null});AMB(b);
  vue2(c,B,{x:700,y:950,z:1.35});tag(c,'CHAQUE DISPOSITIF EST DIFFÉRENT',T1,clamp((t-0.3)/0.3),'sombre',38);tag(c,'SUIS LA NOTICE ET TA FORMATION',T2,clamp((t-C('notice',3.4))/0.3),'vert',38);},
// 6 : il va mieux, mais direction l'hôpital
(c,t,d)=>{const [B,b]=piece(t);heros2(b,t,620,0,{ex:{eye:0.9,brow:0.3,mouth:0.15},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.pointe(x,y,U),seg(t,C('surveillance',2.6)-0.5,C('surveillance',2.6)))});AMB(b);
  vue2(c,B,{x:800,y:1060,z:1.05});bulle2(c,'hopital',W-230,900,0.95,clamp((t-C('surveillance',2.6))/0.3),'oui','surveillance médicale');
  tag(c,'TU TE SENS MIEUX ?',T1,clamp((t-0.3)/0.3),'sombre',42);tag(c,'SURVEILLANCE MÉDICALE INDISPENSABLE',T2,clamp((t-C('indispensable',3.6))/0.3),'vert',34);},
// 7 : pas seul : sa compagne à côté, lui au téléphone avec l'opérateur
(c,t,d)=>{const [B,b]=piece(t);heros2(b,t,560,0,{ex:{eye:0.9,brow:0.5,mouth:0.3},near:G2.tel,tenir:{nom:'smartphone',s:0.006,ang:-0.3}});femme(b,t,960,{turn:0.6,ex:{eye:0.9,brow:0.6,mouth:0.15},near:(x,y,U)=>({to:[x-0.3*U,y+0.6*U],hand:'open',ang:3.0})});AMB(b);
  vue2(c,B,{x:760,y:1050,z:1.1});tag(c,'NE RESTE PAS SEUL',T1,clamp((t-0.1)/0.3),'vert',46);tag(c,'SUIS LES INSTRUCTIONS DE L’OPÉRATEUR',T2,clamp((t-C('suis',1.8))/0.3),'vert',34);},
// 8 : trousse d'urgence préparée avec le médecin
(c,t,d)=>{const [B,b]=piece(t);const kt=ease(seg(t,0.3,1.1));heros2(b,t,620,0,{ex:{eye:0.9,brow:0.2,mouth:0.35},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.poitrine(x,y,U),kt),far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.poitrineF(x,y,U),kt),tenir:kt>0.5?{nom:'trousse',s:0.0062,dx:-0.25,dy:-0.1}:null});AMB(b);
  vue2(c,B,{x:760,y:1000,z:1.2});bulle2(c,'medecin',W-210,820,0.8,clamp((t-0.6)/0.3),'oui','avec ton médecin');
  tag(c,'PRÉPARE TA TROUSSE D’URGENCE',T1,clamp((t-C('trousse',1.8)+0.3)/0.3),'vert',38);},
// 9 : il montre à ses proches comment utiliser l'auto-injecteur
(c,t,d)=>{const [B,b]=piece(t);const km=ease(seg(t,C('montre',2.3)-0.5,C('montre',2.3)+0.3));heros2(b,t,520,0,{ex:{eye:0.9,brow:0.3,mouth:0.4},look:1,near:(x,y,U)=>mix2(G2.poitrine(x,y,U),{to:[x+1.5*U,y+1.2*U],hand:'grip',ang:-0.3},km),tenir:{nom:'stylo',s:0.0062,ang:0.4}});
  femme(b,t,980,{turn:0.6,look:-1,ex:{eye:1,brow:0.4,mouth:0.2}});heros2(b,t,1220,0,{who:PERSOS.enfant,U:95,turn:0.6,look:-1,ex:{eye:1,brow:0.3,mouth:0.2}});AMB(b);
  vue2(c,B,{x:840,y:1080,z:1.05});tag(c,'APPRENDS À UTILISER TON DISPOSITIF',T1,clamp((t-0.2)/0.3),'vert',36);tag(c,'ET MONTRE-LE À TES PROCHES',T2,clamp((t-C('montre',2.3))/0.3),'vert',38);},
// + : il s'assoit au sol (respiration difficile) ; sinon on s'allonge
(c,t,d)=>{const [B,b]=piece(t);const k=ease(seg(t,0.3,1.4));heros2(b,t,620,k,{ex:{eye:1,brow:0.8,mouth:0.6},near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+0.2*U,y+1.2*U],hand:'open',ang:-2.6},k),far:(x,y,U)=>mix2(G2.reposF(x,y,U),{to:[x-0.9*U,y+3.0*U],hand:'open',ang:1.8,bend:-1},k)});AMB(b);
  vue2(c,B,{x:760,y:1150,z:1.1});bulle2(c,'allonge',W-210,820,0.8,clamp((t-C('assis',1.8)-1.4)/0.3),'oui','sinon, allongé');tag(c,'DU MAL À RESPIRER ? RESTE ASSIS',T1,clamp((t-C('assis',1.8))/0.3),'vert',36);tag(c,'NE TE LÈVE PAS BRUSQUEMENT',T2,clamp((t-3.6)/0.3),'rouge',38);},
// + : les symptômes reviennent : au téléphone, son 2e auto-injecteur en main
(c,t,d)=>{const [B,b]=piece(t);heros2(b,t,620,0.6,{ex:{eye:1,brow:0.8,mouth:0.4},near:G2.tel,tenir:{nom:'smartphone',s:0.006,ang:-0.3},far:(x,y,U)=>({to:[x-0.7*U,y+1.3*U],hand:'grip',ang:-2.6,bend:-1}),tenirF:{nom:'stylo',s:0.0062,ang:-0.4}});AMB(b);
  vue2(c,B,{x:760,y:1100,z:1.15});bulle2(c,'stylo',W-210,820,0.8,clamp((t-C('deuxieme',3.0))/0.3),'','2e auto-injecteur');tag(c,'LES SYMPTÔMES REVIENNENT ?',T1,clamp((t-0.3)/0.3),'rouge',38);tag(c,'L’OPÉRATEUR TE GUIDE',T2,clamp((t-C('deuxieme',3.0)+0.8)/0.3),'vert',42);},
(c,t,d)=>fin(c,t,d,[['Langue qui gonfle, mal à respirer',PAL.rouge],['112 tout de suite',PAL.vert],['Auto-injecteur prescrit : sans attendre',PAL.vert],['Surveillance médicale même si ça va',PAL.vert]]),
];
