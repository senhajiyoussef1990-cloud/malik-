CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['chantier','rétrécir','ralentir','clignotants','pluie','brouillard'].forEach(w=>RED_W.add(w));
['signalisation','réduis','anticipe','vigilance','espace','allure'].forEach(w=>GREEN_W.add(w));
function vue(c,t,o,cam){const [B]=vueConducteur(t,o);show(c,B,cam||{x:WB/2,y:H/2,z:1});grade(c,t);return B;}

// ---- bibliothèque route, style 2 ----
const VICT2={...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]};
const VOL_N=(x,y,U)=>({to:[x+230,1370],hand:'grip',ang:-0.4}),VOL_F=(x,y,U)=>({to:[x-230,1370],hand:'grip',ang:Math.PI+0.4,bend:-1});
const BOUTON=(x,y,U)=>({to:[x+330,1250],hand:'point',ang:-0.2});
// conducteur vu de face à travers le pare-brise. o : g/gF (geste), a (0..1), ex, look, tilt, tenir, parle, nuit, gris, pluie, brouillard, essuie, arret, givre, passager (who), pAtt
function cock2(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');const nuit=o.nuit,ci=nuit?['#0a0e18','#141a26']:o.gris||o.pluie||o.brouillard?['#56606c','#8a949e']:['#78b8e8','#d4ecf8'];
  b.fillStyle=lg(b,0,0,0,H,[[0,ci[0]],[1,ci[1]]]);b.fillRect(0,0,WB,H);
  b.fillStyle=nuit?'#1c212c':'#3a404c';b.fillRect(200,560,1100,1000);
  const x=o.x??620,U=150,a=o.a??1;
  // siège conducteur + passager
  b.fillStyle=nuit?'#262c38':'#2a303c';b.beginPath();b.roundRect(x-150,700,300,760,50);b.roundRect(1060,700,300,760,50);b.fill();
  if(o.passager){heros2(b,T,1210,0,{U:130,sol:1450+4.5*130,ombre:false,who:o.passager,look:o.pLook??-0.6,ex:o.pEx||{eye:0.85,brow:0.2,mouth:0.2},near:o.pNear,far:o.pFar||(()=>({to:[1210-0.4*130,1430],hand:'rest',bend:-1}))});
    if(o.pAtt){b.strokeStyle='#15171b';b.lineWidth=26;b.lineCap='round';b.beginPath();b.moveTo(1290,1040);b.lineTo(1150,1400);b.stroke();}}
  const gN=o.g?geste2(o.g):null,gF=o.gF?geste2(o.gF):null;
  const ex=typeof o.ex==='string'?EX2[o.ex]:(o.ex||{eye:0.85,brow:0.2,mouth:0.1});
  const P=heros2(b,T,x,0,{U,sol:1450+4.5*U,ombre:false,who:o.who,tilt:o.tilt||0,look:o.look??0,leanF:o.leanF||0,ex:o.parle?{...ex,mouth:0.3+0.25*Math.sin(T*9)}:ex,tr:o.tr||0,
    near:gN?(xx,y,UU)=>mix2(VOL_N(xx,y,UU),gN(xx,y,UU),a):VOL_N,far:gF?(xx,y,UU)=>mix2(VOL_F(xx,y,UU),gF(xx,y,UU),a):VOL_F,tenir:o.tenir&&a>0.5?o.tenir:null});
  if(o.att!==false){b.strokeStyle='#15171b';b.lineWidth=30;b.lineCap='round';b.beginPath();b.moveTo(x+110,P.yNeck+40);b.lineTo(x-90,1420);b.stroke();}
  const rot=o.volant||0;b.save();b.translate(x,1430);b.rotate(rot);b.strokeStyle='#0c0d10';b.lineWidth=34;b.beginPath();b.ellipse(0,0,270,90,0,0,TAU);b.stroke();b.restore();b.fillStyle='#0c0d10';b.fillRect(x-30,1430,60,200);
  b.fillStyle=lg(b,0,1460,0,H,[[0,'#23262c'],[1,'#0d0f12']]);b.fillRect(0,1460,WB,H-1460);
  if(!o.arret){b.save();b.globalCompositeOperation='lighter';for(let i=0;i<4;i++){const ph=(T*0.6+i/4)%1;b.fillStyle=`rgba(255,240,200,${0.07*(1-ph)})`;b.fillRect(200+ph*1100,400,60,1060);}b.restore();}
  if(o.givre){b.fillStyle=`rgba(225,238,248,${0.85*o.givre})`;b.fillRect(190,330,WB-380,1130);}
  if(o.pluie){b.save();for(let i=0;i<160;i++){const r=mulberry(i*5+2);const px=200+r()*1120,py=340+((r()*1120+T*(80+r()*200))%1120);b.fillStyle='rgba(210,225,240,0.45)';b.beginPath();b.ellipse(px,py,4+r()*5,7+r()*10,0,0,TAU);b.fill();}b.restore();b.fillStyle='rgba(90,105,125,0.25)';b.fillRect(190,330,WB-380,1130);}
  if(o.brouillard){b.fillStyle=`rgba(215,220,226,${0.45*o.brouillard})`;b.fillRect(0,0,WB,H);}
  if(o.essuie){const ang=-0.2-1.2*Math.abs(Math.sin(T*2.4));for(const px of [420,900]){b.save();b.translate(px,1460);b.rotate(ang);b.fillStyle='#0b0c0e';b.fillRect(0,-8,520,16);b.restore();}}
  b.fillStyle='#05070a';b.fillRect(0,0,WB,330);b.fillRect(0,0,190,H);b.fillRect(WB-190,0,190,H);
  ambiance(b,[{x:760,y:900,r:1100,c:nuit?'rgba(170,190,240,0.8)':'rgba(255,245,225,0.9)'},LAMPE(760,1500,0.6,800)],nuit?'#6a7288':'#9aa2b0');return [B,b];}
// scène cockpit pilotée par données : o.ck = options cock2 (+ at:[cle,def] pour le geste) ; reste = options sc2 (tags, bul, big, cible, croix, cam…)
function scC(o){const ck0=typeof o.ck==='function'?{}:(o.ck||{});return sc2(Object.assign({sans:true,x:ck0.x??620,yNeck:940,U:150,cam:{x:760,y:1120,z:1.5},
  env:T=>{const ck=typeof o.ck==='function'?o.ck(T):(o.ck||{});const a=ck.at?ease(clamp((T-(C(ck.at[0],ck.at[1])-0.5))/0.5)):1;return cock2(T,{...ck,a});}},o));}
// vue conducteur (route devant)
function scP(o){return sc2(Object.assign({sans:true,x:760,yNeck:900,cam:{x:WB/2,y:H/2,z:1},env:T=>vueConducteur(T,typeof o.v==='function'?o.v(T):(o.v||{}))},o));}
// vue de côté : autoroute + voiture + conducteur visible
function cote2(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');autorouteCote(b,T,{vitesse:o.v??900});
  if(o.trafic)voiture(b,(T*900)%(WB+800)-400,1230,0.7,'#8a8e94',{});const cx=o.cx??760,cy=o.cy??1530;
  voiture(b,cx,cy,0.95,o.col||'#3c8fd0',{warning:o.warn,T,phares:o.phares});dansVoiture(b,T,cx,cy,0.95,{ex:o.ex,look:o.look});
  if(o.post)o.post(b,T);ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');return [B,b];}
function scS(o){return sc2(Object.assign({sans:true,x:760,yNeck:1300,cam:{x:760,y:1380,z:1.3},env:T=>cote2(T,typeof o.cv==='function'?o.cv(T):(o.cv||{}))},o));}
// garage / allée : voiture garée, personnage debout à côté
function garage2(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'jardin',T,{fleurs:false});b.fillStyle='#8a8e94';b.fillRect(0,1500,WB,420);
  voiture(b,o.cx??1000,1500,1.1,o.col||'#3c8fd0',{flip:o.flip});if(o.post)o.post(b,T);return [B,b];}
const JOUR2=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');

const OUV={...PERSOS.ami,shirt:[255,190,0],shirtD:[190,130,0]};
function ouvrier(b,T,a=1){if(a<=0)return;const z=0.45,y=VY+(H-VY)*z*z,x=VX+(y-VY)*1.25*1.25;heros2(b,T,x,0,{U:16,sol:y,who:OUV,look:-0.7,ombre:false,near:(xx,yy,U)=>({to:[xx+0.9*U,yy+0.4*U+Math.sin(T*4)*0.3*U],hand:'grip',ang:-0.8})});}
// fermeture éclair vue du dessus
function tirette(T,k){const B=buf('w',WB,H),b=B.getContext('2d');b.fillStyle='#5f8f45';b.fillRect(0,0,WB,H);
  b.fillStyle='#4a4c52';b.beginPath();b.moveTo(430,H);b.lineTo(1090,H);b.lineTo(1090,1000);b.lineTo(930,700);b.lineTo(930,0);b.lineTo(590,0);b.lineTo(590,700);b.lineTo(430,1000);b.closePath();b.fill();
  b.strokeStyle='#e8e4d8';b.lineWidth=10;b.setLineDash([60,50]);b.beginPath();b.moveTo(760,H);b.lineTo(760,960);b.stroke();b.setLineDash([]);
  for(let i=0;i<5;i++){b.fillStyle='#f07020';b.beginPath();b.arc(1090-i*40,1000-i*75,16,0,TAU);b.fill();}
  const car=(x,y,col)=>{b.fillStyle='rgba(0,0,0,0.3)';b.beginPath();b.roundRect(x-62,y-102,130,214,30);b.fill();b.fillStyle=col;b.beginPath();b.roundRect(x-65,y-110,130,210,30);b.fill();b.fillStyle='rgba(30,40,55,0.85)';b.beginPath();b.roundRect(x-50,y-70,100,60,12);b.fill();};
  const ph=k*6;for(let i=0;i<7;i++){const s=i%2,p=ph-i;const y=p<0?1500-p*-0:1500-p*260;const lx=s?600:920;
    let x=lx,yy=1500-(ph-i*0.5)*230;if(yy<900){const m=clamp((900-yy)/220);x=lerp(lx,760,ease(m));}
    if(yy>-200&&yy<H+200)car(x,yy,i===3?'#ff8c1e':['#3c8fd0','#8a8e94','#c84a3a','#6a8a4a'][i%4]);}
  return [B,b];}
const SCENES=[
scC({hook:['tu arrivais trop vite','sur un chantier','autoroutier ?'],ck:{ex:'inquiet',look:0.1},tr:0.3,cam:{x:760,y:1080,z:1.35}}),
scP({v:{chantier:true,gyro:true,kmh:130,vitesse:2},cam:{x:WB/2+60,y:880,z:1.15},tags:[['SUR L’AUTOROUTE','sombre','saurais',0.2],['PANNEAUX : CHANTIER','jaune','chantier',2.6]]}),
scP({v:T=>({chantier:true,devant:lerp(0.3,0.55,seg(T,0.4,3)),frein:T>C('ralentir',2.4)-0.3,kmh:130,vitesse:2}),tags:[['LES VOIES SE RÉTRÉCISSENT','rouge','retrecir',1.4],['LES VÉHICULES RALENTISSENT','rouge','ralentir',2.4]]}),
scC({ck:{ex:'concentre',look:0.25,tilt:0.05,g:'pointe',at:['signalisation',1.2]},bul:[['panneauTravaux','oui','panneaux temporaires','signalisation',1.2],['coneChantier','oui','trajet balisé','signalisation',2.0]],tags:[['OBSERVE LA SIGNALISATION','vert','signalisation',1.0]]}),
scP({v:T=>{const k=ease(seg(T,C('reduis',0.2),C('reduis',0.2)+2.2));return {chantier:true,devant:0.45,kmh:Math.round(lerp(130,80,k)),vitesse:lerp(2,1,k)};},cam:{x:WB/2,y:1100,z:1.1},tags:[['RÉDUIS TA VITESSE','vert','reduis',0.2],['SUFFISAMMENT TÔT','vert','reduis',1.0]]}),
scC({ck:T=>({ex:'concentre',look:-0.35,volant:-0.18*Math.sin(clamp(T/3)*Math.PI)}),bul:[['clignotant','oui','clignotant tôt','anticipe',0.6]],tags:[['ANTICIPE LES CHANGEMENTS DE VOIE','vert','anticipe',0.2],['PAS AU DERNIER MOMENT','rouge','anticipe',1.8]]}),
scP({v:{chantier:true,gyro:true,devant:0.35,kmh:80},tags:[['FEUX CLIGNOTANTS','jaune','clignotants',2.6],['REDOUBLE DE VIGILANCE','vert','saurais',0.4]]}),
scC({ck:{ex:'calme',look:0},bul:[['distance','oui','garde tes distances','espace',1.0]],tags:[['LAISSE DE L’ESPACE','vert','espace',1.0],['AVEC LA VOITURE DEVANT','vert','espace',1.8]]}),
scC({ck:{ex:'concentre',pluie:true,essuie:true,gris:true,look:0},tags:[['PLUIE OU BROUILLARD ?','rouge','pluie',0.6],['ENCORE PLUS DE VIGILANCE','vert','pluie',2.0]]}),
scP({v:{chantier:true,devant:0.4,kmh:80},tags:[['ALLURE ADAPTÉE','vert','allure',1.4],['JUSQU’À LA FIN DES TRAVAUX','vert','allure',2.6]]}),
scP({v:{chantier:true,kmh:70,vitesse:1},pre:(b,T)=>ouvrier(b,T),cam:{x:WB/2+220,y:1000,z:1.35},cible:[[VX+(0.45*0.45*(H-VY))*1.25*1.25,VY+(H-VY)*0.2025-50],'xouvriers',0.6,60],tags:[['RESPECTE LES LIMITATIONS','vert','xouvriers',0.2],['DES OUVRIERS À QUELQUES MÈTRES','rouge','xouvriers',1.4]]}),
scC({ck:T=>({ex:'concentre',look:T<C('xdistraire',1.0)+0.6?0.9:0}),tags:[['NE TE LAISSE PAS DISTRAIRE','rouge','xdistraire',0.4],['LES YEUX SUR LA ROUTE','vert','xdistraire',2.6]]}),
sc2({sans:true,env:T=>tirette(T,clamp(T/6)),cam:{x:760,y:1000,z:1.0},tags:[['DEUX VOIES SE REJOIGNENT','sombre','xtour',0.2],['CHACUN SON TOUR, SANS FORCER','vert','xtour',1.6]]}),
(c,t,d)=>fin(c,t,d,[['Lis la signalisation temporaire',PAL.vert],['Ralentis tôt, change de voie tôt',PAL.vert],['Gyrophares : vigilance maximale',PAL.rouge],['Distances et allure jusqu’au bout',PAL.vert]]),
];
