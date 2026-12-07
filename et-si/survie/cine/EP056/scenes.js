CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['brusquement','vite','colle'].forEach(w=>RED_W.add(w));
['deux','secondes','écart','adapte'].forEach(w=>GREEN_W.add(w));
function vue(c,t,o,cam){const [B]=vueConducteur(t,o);show(c,B,cam||{x:WB/2,y:H/2,z:1});grade(c,t);}
function bandeDist(c,t,a,r,f,lab){darkBg(c);kicker(c,lab,300,1);const x0=120,x1=960,y=900;c.save();c.font='800 34px M';c.textAlign='center';c.fillStyle='#22C55E';
  c.fillRect(x0,y,(x1-x0)*r*a,60);c.fillStyle='#E53935';c.fillRect(x0+(x1-x0)*r*a,y,(x1-x0)*f*clamp(a*2-1),60);c.fillStyle='#fff';if(a>0.2)c.fillText('réaction',x0+(x1-x0)*r/2,y+110);if(a>0.7)c.fillText('freinage',x0+(x1-x0)*(r+f/2),y+110);
  c.save();c.translate(x0-40,y+30);c.scale(0.25,0.25);voiture(c,0,0,1,'#3c8fd0');c.restore();c.restore();grade(c,t,{vig:0.45});}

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

const SCENES=[
scC({hook:['la voiture devant toi','freinait brutalement ?'],ck:{ex:'peur'},tr:0.3,cam:{x:760,y:1080,z:1.35}}),
scP({v:T=>({devant:lerp(0.45,0.7,ease(seg(T,C('freinage',2.0),C('freinage',2.0)+1.5))),frein:T>C('freinage',2.0)-0.2,kmh:90}),tags:[['SES FEUX STOP S’ALLUMENT','rouge','freinage',2.0]]}),
scC({ck:T=>({ex:T>1.2?'peur':'calme',leanF:T>1.2?0.05:0}),bul:[['horloge','','temps de réaction','reaction',1.4]],tags:[['AVANT MÊME DE FREINER','rouge','saurais',0.4],['TU AVANCES ENCORE','rouge','reaction',2.4]]}),
(c,t,d)=>{bandeDist(c,t,1,0.35,0.45*ease(clamp(t/2)),'PUIS LA DISTANCE DE FREINAGE');},
(c,t,d)=>{const s=1+0.5*ease(clamp(t/2.5));bandeDist(c,t,1,0.3*s*0.6,0.4*s*s*0.6,'PLUS TU ROULES VITE');tag(c,'PLUS IL FAUT DE DISTANCE',1250,clamp((t-C('vite',1.6))/0.3),'rouge',40);},
scP({v:{devant:0.3,kmh:90},big:['2 s',PAL.vert,'deux',1.0,120],tags:[['AU MOINS 2 SECONDES D’ÉCART','vert','deux',1.0]]}),
scC({ck:{ex:'concentre',pluie:true,essuie:true,gris:true},tags:[['ADAPTE TA VITESSE','vert','saurais',0.3],['À LA CHAUSSÉE ET À LA MÉTÉO','vert','meteorologiques',2.6]]}),
scP({v:{devant:0.78,kmh:110},over:(c,t)=>croix2(c,WB/2,1150,130,clamp((t-C('colle',0.4))/0.3)),tags:[['NE COLLE JAMAIS','rouge','colle',0.4],['POUR GAGNER DU TEMPS','rouge','colle',1.8]]}),
scC({ck:{ex:'concentre',tilt:-0.06},bul:[['yeux','oui','regarde loin','xregard',0.6]],tags:[['PORTE TON REGARD LOIN DEVANT','vert','xregard',0.4],['REPÈRE LES RALENTISSEMENTS','vert','xregard',2.2]]}),
scP({v:{devant:0.25,pluie:true,kmh:70},tags:[['SOUS LA PLUIE','sombre','xpluie',0.2],['ENCORE PLUS DE DISTANCE','vert','xpluie',1.2]]}),
scC({ck:T=>({ex:'concentre',look:T<2.4?0.6:0,tilt:T<2.4?-0.08:0}),tags:[['ON TE SUIT DE TROP PRÈS ?','rouge','xdouceur',0.4],['GARDE PLUS D’ESPACE DEVANT','vert','xdouceur',2.4]]}),
scC({ck:{ex:{eye:0.35,brow:0,mouth:0.3}},bul:[['pause','','fatigue','xfatigue',0.6],['smartphone','','distractions','xfatigue',1.6]],tags:[['FATIGUE ET DISTRACTIONS','rouge','xfatigue',0.6],['TU RÉAGIS PLUS LENTEMENT','rouge','xfatigue',2.4]]}),
(c,t,d)=>fin(c,t,d,[['Réaction + freinage = distance d’arrêt',PAL.rouge],['Plus vite = beaucoup plus long',PAL.rouge],['Au moins 2 secondes d’écart',PAL.vert],['Vitesse adaptée à la météo',PAL.vert]]),
];
