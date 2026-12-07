CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['puissance','triangle','danger'].forEach(w=>RED_W.add(w));
['droite','détresse','gilet','opposées','glissière','abri','alerte','112','gilets'].forEach(w=>GREEN_W.add(w));
function bord(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');autorouteCote(b,T,{vitesse:o.v??0});const cx=o.x??900;if(o.trafic)voiture(b,(T*900)%(WB+800)-400,1230,0.7,'#8a8e94',{});voiture(b,cx,o.y??1530,0.85,'#3c8fd0',{warning:o.warn,T});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
const GILET={...PERSOS.heros,shirt:[216,240,32],shirtD:[150,170,20]};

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

const R51=o=>Object.assign({env:T=>bord(T,{warn:true,trafic:true}),amb:JOUR,U:62,sol:1610,who:GILET,cam:{x:840,y:1380,z:1.25}},o);
const DER=o=>Object.assign({env:T=>bord(T,{warn:true,trafic:true}),amb:JOUR,U:95,sol:1880,who:GILET,x:420,cam:{x:640,y:1500,z:1.1}},o);
const SCENES=[
scS({hook:['ta voiture tombait en panne','sur l’autoroute ?'],cv:T=>({v:lerp(900,300,seg(T,0.3,3)),cy:1450,ex:{eye:1,brow:1,mouth:0.6}}),cam:{x:760,y:1300,z:1.25}}),
scC({ck:{ex:'inquiet',tr:0.2},bul:[['moteurPanne','','le moteur faiblit','moteur',0.6]],tags:[['LE MOTEUR PERD SA PUISSANCE','rouge','moteur',0.6]]}),
scS({cv:T=>{const k=ease(seg(T,0.2,3.4));return {v:lerp(900,0,k),cy:lerp(1340,1560,k),cx:lerp(500,900,k),trafic:true};},cam:{x:760,y:1350,z:1.0},tags:[['HORS DES VOIES','vert','saurais',0.6],['LE PLUS À DROITE POSSIBLE','vert','droite',3.6]]}),
scC({ck:{ex:'concentre',arret:true,g:BOUTON,at:['detresse',1.2]},bul:[['detresse','oui','feux de détresse','detresse',1.2]],tags:[['ACTIVE LES FEUX DE DÉTRESSE','vert','detresse',1.0]]}),
scC({ck:T=>{const a=ease(seg(T,C('gilet',0.6)-0.4,C('gilet',0.6)+0.6));return {ex:'concentre',arret:true,who:a>0.5?GILET:undefined,g:'poitrine',gF:'poitrineF',a};},bul:[['gilet','oui','gilet réfléchissant','gilet',0.6]],tags:[['ENFILE TON GILET','vert','gilet',0.6],['AVANT DE QUITTER LA VOITURE','vert','gilet',1.8]]}),
sc2(R51({walk:[940,1080,C('opposees',2.4)-0.4,C('opposees',2.4)+1.6],x:940,g:'pointe',ex:'concentre',look:1,tags:[['SI C’EST POSSIBLE SANS DANGER','sombre','saurais',0.2],['SORS DU CÔTÉ OPPOSÉ AU TRAFIC','vert','opposees',2.4]]})),
sc2(DER({walk:[760,420,0.3,2.6],g:'stopF',ex:'concentre',look:-1,post:(b,T,P)=>heros2(b,T,P.x+150,0,{U:90,sol:1880,who:{...VICT2,shirt:[216,240,32],shirtD:[150,170,20]},look:-1,walk:T<2.6?pas2(P.x+150,910,90):null}),tags:[['DERRIÈRE LA GLISSIÈRE','vert','glissiere',2.0],['AVEC TES PASSAGERS','vert','glissiere',2.8]]})),
sc2(DER({g:'stop',at:['triangle',1.0],ex:'calme',look:0.6,bul:[['triangle','non','pas de triangle','triangle',1.0]],tags:[['EN FRANCE, SUR L’AUTOROUTE','sombre','saurais',0.2],['NE VA PAS POSER LE TRIANGLE','rouge','triangle',1.0]]})),
sc2(DER({g:'tel',at:['alerte',0.4],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,look:0.6,big:['112',PAL.vert,'appelle',3.6,120],tags:[['ALERTE DEPUIS UN ENDROIT SÛR','vert','alerte',0.4],['DANGER IMMÉDIAT : 112','rouge','appelle',3.6]]})),
sc2({env:T=>garage2(T,{}),amb:JOUR2,x:560,g:'pointe',at:['gilets',1.6],tenir:{nom:'gilet',s:0.005},ex:'calme',look:1,cam:{x:800,y:1150,z:1.1},bul:[['gilet','oui','gilets dans l’habitacle','gilets',1.8]],tags:[['AVANT TON PROCHAIN TRAJET','sombre','saurais',0.2],['GILETS À PORTÉE DE MAIN','vert','gilets',1.8]]}),
sc2(R51({x:1090,g:'pointeF',ex:'inquiet',look:-1,over:(c,t)=>croix2(c,900,1440,120,clamp((t-C('xattendre',1.4))/0.3)),tags:[['NE RESTE PAS DANS LA VOITURE','rouge','xattendre',0.4],['NI DEVANT ELLE','rouge','xattendre',1.4]]})),
sc2(DER({walk:[260,620,0.4,3.4],ex:'concentre',look:1,tags:[['MARCHE DERRIÈRE LA GLISSIÈRE','vert','xmarche',0.4],['JAMAIS SUR LA CHAUSSÉE','rouge','xmarche',2.4]]})),
(c,t,d)=>fin(c,t,d,[['Bande d’arrêt, le plus à droite',PAL.vert],['Warnings + gilet avant de sortir',PAL.vert],['Derrière la glissière, pas de triangle',PAL.vert],['Danger immédiat : 112',PAL.rouge]]),
];
