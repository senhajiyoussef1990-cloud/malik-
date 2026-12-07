CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['vibre','quitte','obstacle','soixante-dix','détourner'].forEach(w=>RED_W.add(w));
['mode','conduite','range','passager','pause','stationnement'].forEach(w=>GREEN_W.add(w));
function vue(c,t,o,cam){const [B]=vueConducteur(t,o);show(c,B,cam||{x:WB/2,y:H/2,z:1});grade(c,t);}
function regardTel(c,a){if(a<=0)return;c.save();c.globalAlpha=a*0.55;c.fillStyle='#000';c.fillRect(0,0,W,H);c.restore();}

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
const telG=(x,y,U)=>({to:[x+0.4*U,y+1.35*U],hand:'grip',ang:-0.9});
const SCENES=[
scC({hook:['un SMS te faisait','manquer un obstacle ?'],ck:{ex:{eye:0.4,brow:0.3,mouth:0.1},look:0.1,tilt:0.25,g:telG,tenir:{nom:'smartphone',s:0.006,ang:-0.2}},cam:{x:760,y:1080,z:1.35}}),
scC({ck:T=>{const a=ease(seg(T,C('chaussee',2.6)-0.5,C('chaussee',2.6)));return {ex:{eye:lerp(0.85,0.4,a),brow:0.2,mouth:0.1},tilt:0.25*a,look:0.1*a,g:telG,a,tenir:{nom:'smartphone',s:0.006,ang:-0.2}};},bul:[['smartphone','','ça vibre','vibre',0.6]],tags:[['TON TÉLÉPHONE VIBRE','rouge','vibre',0.6],['TON REGARD QUITTE LA ROUTE','rouge','chaussee',2.6]]}),
scP({v:{kmh:50,tel:'notif',devant:0.3},hud:(c,t)=>regardTel(c,0.5),big:['70 m',PAL.rouge,'soixantedix',3.0,130],tags:[['À 50 KM/H','sombre','saurais',0.2],['5 SECONDES SANS REGARDER','rouge','cinq',1.6]]}),
scP({v:T=>({kmh:50,devant:lerp(0.3,0.75,seg(T,0.4,2.6)),frein:true}),tags:[['UN OBSTACLE APPARAÎT','rouge','obstacle',0.6],['TU NE LE VOIS PAS','rouge','obstacle',2.0]]}),
scC({ck:{ex:'parle',parle:true},bul:[['mainsLibres','non','mains libres','libres',1.0]],tags:[['MÊME EN MAINS LIBRES','jaune','libres',0.8],['TON ATTENTION EST DÉTOURNÉE','rouge','libres',2.0]]}),
sc2({env:T=>garage2(T,{}),amb:JOUR2,x:520,g:'telDevant',tenir:{nom:'smartphone',s:0.006,ang:-0.2},ex:'concentre',tilt:0.1,cam:{x:760,y:1150,z:1.1},bul:[['modeConduite','oui','mode conduite','conduite',1.0]],tags:[['AVANT DE DÉMARRER','sombre','saurais',0.2],['ACTIVE LE MODE CONDUITE','vert','conduite',1.0]]}),
scC({ck:{ex:'calme',passager:VICT2,pNear:(x,y,U)=>({to:[x-0.2*U,y+1.3*U],hand:'grip',ang:-0.9}),g:'pointe',at:['passager',2.4]},cam:{x:860,y:1100,z:1.3},bul:[['smartphone','oui','hors de portée','range',0.6],['groupe','oui','confié au passager','passager',2.4]],tags:[['RANGE TON TÉLÉPHONE','vert','range',0.4]]}),
scS({cv:T=>({v:lerp(600,0,ease(seg(T,0.2,2.0))),cy:1560,ex:{eye:0.6,brow:0.1,mouth:0.1},look:0.3}),bul:[['parking','oui','stationnement sûr','pause',0.8]],tags:[['POUR LIRE TES MESSAGES','sombre','saurais',0.2],['ATTENDS UNE PAUSE À L’ARRÊT','vert','pause',0.8]]}),
scC({ck:{ex:{eye:0.4,brow:0.3,mouth:0.1},tilt:0.25,g:telG,tenir:{nom:'smartphone',s:0.006,ang:-0.2}},over:(c,t)=>croix2(c,700,1300,110,clamp((t-C('xinterdit',0.6))/0.3)),tags:[['TÉLÉPHONE EN MAIN : INTERDIT','rouge','xinterdit',0.4],['MÊME QUAND ÇA NE ROULE PAS','rouge','xinterdit',2.6]]}),
scC({ck:{ex:'concentre',arret:true,g:BOUTON,at:['xgps',0.6]},bul:[['gps','oui','GPS réglé','xgps',0.6]],tags:[['PROGRAMME GPS ET MUSIQUE','vert','xgps',0.4],['AVANT DE PARTIR','vert','xgps',1.6]]}),
scC({ck:{ex:'calme',passager:VICT2,pNear:(x,y,U)=>({to:[x-0.2*U,y+1.3*U],hand:'grip',ang:-0.9}),pLook:0.2},cam:{x:860,y:1100,z:1.3},bul:[['groupe','oui','le passager répond','xurgent',1.4]],tags:[['UN MESSAGE URGENT ?','sombre','xurgent',0.4],['DEMANDE AU PASSAGER','vert','xurgent',1.6]]}),
scC({ck:{ex:'rassure'},tags:[['AUCUN MESSAGE','rouge','xaucun',0.2],['NE VAUT UN ACCIDENT','rouge','xaucun',1.0]]}),
(c,t,d)=>fin(c,t,d,[['5 s sans regarder = 70 m à l’aveugle',PAL.rouge],['Même le mains libres distrait',PAL.rouge],['Mode conduite, téléphone rangé',PAL.vert],['Messages : seulement à l’arrêt',PAL.vert]]),
];
