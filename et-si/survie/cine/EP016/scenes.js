CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['paupières','lourdes','bâillements','picotent','vigilance','somnolent','coûte'].forEach(w=>RED_W.add(w));
['arrête-toi','repos','vingt','minutes','pauses','pause','anticipe','vérifie'].forEach(w=>GREEN_W.add(w));
// conducteur vu de profil dans l'habitacle, route de nuit derrière
function habitacle(T,k=0,o={}){const B=buf('w',WB,H),b=B.getContext('2d');route(b,T,{vitesse:o.arret?0:900,pluie:false});
  b.fillStyle='rgba(8,10,16,0.92)';b.fillRect(0,0,WB,320);b.fillRect(0,1480,WB,H-1480);b.fillRect(0,0,180,H);b.fillRect(WB-160,0,160,H);
  b.fillStyle='rgba(120,160,210,0.12)';b.fillRect(180,320,WB-340,1160);
  const x=620,y=900,u=220,nod=k*0.5*Math.max(0,Math.sin(T*1.6));
  acteur(b,'heros',x,y,u,{lean:0.05+0.08*nod,tilt:0.18*nod,look:0.8,ex:{eye:o.dort?0.05:lerp(0.7,0.25,k)-0.2*nod,brow:0,mouth:o.baille?0.8*Math.max(0,Math.sin(T*2)):0},near:o.near||{to:[x+1.35*u,y+1.0*u],hand:'grip',ang:-0.6},far:{to:[x+1.0*u,y+1.15*u],hand:'grip',bend:1}},{light:LT(u,0.6,'rgba(150,180,230,1)')});
  b.strokeStyle='#1a1a1a';b.lineWidth=26;b.beginPath();b.ellipse(x+1.35*u,y+1.2*u,40,150,0.2,0,TAU);b.stroke();
  ambiance(b,[{x:900,y:900,r:1100,c:'rgba(150,170,220,0.55)'},LAMPE(700,1100,0.35,700)],'#3a4050');return B;}
function aire(T){const B=buf('w',WB,H),b=B.getContext('2d');route(b,T,{vitesse:0});b.fillStyle='#2a6fd0';b.beginPath();b.roundRect(1100,700,170,170,20);b.fill();b.font='900 130px M';b.fillStyle='#fff';b.textAlign='center';b.textBaseline='middle';b.fillText('P',1185,792);b.fillStyle='#888';b.fillRect(1178,870,14,260);
  voiture(b,620,1360,0.95,'#3c8fd0',{});ambiance(b,[{x:1185,y:700,r:900,c:'rgba(255,230,180,0.8)'},LUNE(400,400)],'#3a4050');return B;}
// conducteur vu de face à travers le pare-brise, route de nuit en reflet ; k = somnolence, o.baille, o.frotte, o.dort, o.non (secoue la tête)
function cockpit2(T,k=0,o={}){const B=buf('w',WB,H),b=B.getContext('2d');b.fillStyle=lg(b,0,0,0,H,[[0,'#0a0e18'],[1,'#141a26']]);b.fillRect(0,0,WB,H);
  b.fillStyle='#1c212c';b.fillRect(200,560,1100,1000);b.fillStyle='#262c38';b.beginPath();b.roundRect(330,700,240,700,40);b.roundRect(940,700,240,700,40);b.fill();
  const x=760,U=150,nod=k*0.5*Math.max(0,Math.sin(T*1.6));const W0=[x,1430];
  heros2(b,T,x,0,{U,sol:1450+4.5*U,ombre:false,tilt:0.22*nod+(o.non?Math.sin(T*9)*0.12:0)+(o.dort?0.3:0),look:o.non?Math.sin(T*9):0,leanF:0.04*nod,
    ex:{eye:o.dort?0.05:lerp(0.8,0.2,k)-0.25*nod,brow:o.non?0.6:0,mouth:o.baille?0.9*Math.max(0,Math.sin(T*2.2)):0.1},
    near:o.frotte?(xx,y,UU)=>({to:[xx+0.3*UU,y-0.65*UU],hand:'grip',ang:-2.2}):()=>({to:[W0[0]+230,W0[1]-60],hand:'grip',ang:-0.4}),far:()=>({to:[W0[0]-230,W0[1]-60],hand:'grip',ang:Math.PI+0.4,bend:-1})});
  b.strokeStyle='#0c0d10';b.lineWidth=34;b.beginPath();b.ellipse(W0[0],W0[1],270,90,0,0,TAU);b.stroke();b.fillStyle='#0c0d10';b.fillRect(W0[0]-30,W0[1],60,200);
  b.fillStyle=lg(b,0,1460,0,H,[[0,'#23262c'],[1,'#0d0f12']]);b.fillRect(0,1460,WB,H-1460);
  // reflets de route et cadre du pare-brise
  if(!o.arret){b.save();b.globalCompositeOperation='lighter';for(let i=0;i<4;i++){const ph=(T*0.6+i/4)%1;b.fillStyle=`rgba(255,220,150,${0.10*(1-ph)})`;b.fillRect(200+ph*1100,400,60,1060);}b.restore();}
  b.fillStyle='#05070a';b.fillRect(0,0,WB,330);b.fillRect(0,0,190,H);b.fillRect(WB-190,0,190,H);
  ambiance(b,[{x:760,y:900,r:1100,c:'rgba(170,190,240,0.85)'},LAMPE(760,1500,0.6,800)],'#6a7288');return [B,b];}
const NUIT=b=>ambiance(b,[{x:1185,y:700,r:900,c:'rgba(255,230,180,0.8)'},LUNE(400,400)],'#4a5060');
function aire2(T,o={}){const B=aire(T),b=B.getContext('2d');return [B,b];}
const SCENES=[
(c,t,d)=>{const [B,b]=cockpit2(t,ease(seg(t,0.2,1.6)));accroche(c,t,d,B,camAt(t,d,{x:760,y:1000,z:1.1},{x:760,y:960,z:1.25}),['tu commençais à','t’endormir au volant ?']);},
(c,t,d)=>{const [B,b]=cockpit2(t,0.5+0.4*seg(t,0,d));vue2(c,B,{x:760,y:900,z:1.45});tag(c,'TES PAUPIÈRES DEVIENNENT LOURDES',T1,clamp((t-C('paupieres',1.4))/0.3),'rouge',36);},
(c,t,d)=>{const fr=t>C('picotent',1.4)-0.3;const [B,b]=cockpit2(t,0.5,{baille:!fr,frotte:fr});vue2(c,B,{x:760,y:880,z:1.6});tag(c,'BÂILLEMENTS',T1,clamp((t-C('baillements',0.4))/0.3),'rouge',44);tag(c,'YEUX QUI PICOTENT',T2,clamp((t-C('picotent',1.4))/0.3),'rouge',42);tag(c,'TA VIGILANCE BAISSE',1250,clamp((t-C('vigilance',3.0))/0.3),'rouge',40);},
(c,t,d)=>{const [B,b]=cockpit2(t,0.3,{non:true});vue2(c,B,{x:760,y:960,z:1.35});tag(c,'NE FORCE PAS POUR FINIR LE TRAJET',T1,clamp((t-0.3)/0.3),'rouge',36);},
// il se gare sur l'aire, descend et s'étire
(c,t,d)=>{const [B,b]=aire2(t);const k=ease(seg(t,0.3,1.4));const s=ease(seg(t,1.6,2.6));heros2(b,t,lerp(900,1010,k),0,{U:105,sol:1520,walk:k>0&&k<1?pas2(lerp(900,1010,k),900,105):null,ex:{eye:0.6,brow:0.2,mouth:0.3*s},near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+0.55*U,y-1.6*U],hand:'open',ang:-1.6},s),far:(x,y,U)=>mix2(G2.reposF(x,y,U),{to:[x-0.55*U,y-1.6*U],hand:'open',ang:-1.6,bend:-1},s)});
  vue2(c,B,{x:840,y:1080,z:1.05},()=>{cible2(c,1185,785,120,clamp((t-C('autorise',1.3))/0.3),t);});tag(c,'ARRÊTE-TOI DÈS LES PREMIERS SIGNES',T1,clamp((t-C('arrete',0.3))/0.3),'vert',36);tag(c,'DANS UN ENDROIT AUTORISÉ ET SÛR',T2,clamp((t-C('autorise',1.3))/0.3),'vert',36);},
(c,t,d)=>{const [B,b]=cockpit2(t,0,{dort:true,arret:true});vue2(c,B,{x:760,y:1000,z:1.2});
  const k=seg(t,0.3,d);c.save();c.translate(W/2+280,1220);c.fillStyle='rgba(8,11,16,0.85)';c.beginPath();c.arc(0,0,120,0,TAU);c.fill();c.strokeStyle=PAL.vert;c.lineWidth=14;c.beginPath();c.arc(0,0,100,-Math.PI/2,-Math.PI/2+TAU*k);c.stroke();
  c.font='900 54px M';c.fillStyle=PAL.blanc;c.textAlign='center';c.textBaseline='middle';c.fillText('20',0,-8);c.font='800 26px M';c.fillText('MIN',0,34);c.restore();tag(c,'AU MOINS 20 MINUTES DE REPOS',T1,clamp((t-C('vingt',1.3))/0.3),'vert',40);},
// toujours somnolent : il bâille près de la voiture et refuse de repartir (stop)
(c,t,d)=>{const [B,b]=aire2(t);const s=ease(seg(t,C('reprends',2.0)-0.6,C('reprends',2.0)));heros2(b,t,1010,0,{U:105,sol:1520,ex:{eye:0.4,brow:0.2,mouth:0.8*Math.max(0,Math.sin(t*2))},look:-1,far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.stopF(x,y,U),s)});
  vue2(c,B,{x:840,y:1080,z:1.05},()=>{croix2(c,620,1330,120,s);});tag(c,'TOUJOURS SOMNOLENT ?',T1,clamp((t-0.2)/0.3),'rouge',42);tag(c,'NE REPRENDS PAS LE VOLANT',T2,clamp((t-C('reprends',2.0))/0.3),'rouge',40);},
// avant de partir : il prépare son trajet sur le téléphone
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',t,{nuit:false});const k=ease(seg(t,0.2,0.9));heros2(b,t,620,0,{ex:{eye:0.9,brow:0.3,mouth:0.1},look:0.3,tilt:0.1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.telDevant(x,y,U),k),tenir:k>0.5?{nom:'gps',s:0.006,ang:-0.2}:null});ambiance(b,[LAMPE(700,300,1.1)],'#8a8e96');
  vue2(c,B,{x:760,y:1000,z:1.15});bulle2(c,'cafe',W-210,860,0.8,clamp((t-C('longs',1.6))/0.3),'oui','pauses prévues');tag(c,'PRÉVOIS TES PAUSES',T1,clamp((t-0.2)/0.3),'vert',42);tag(c,'AVANT LES LONGS TRAJETS',T2,clamp((t-C('longs',1.6))/0.3),'vert',40);},
// pause toutes les 2 h : il s'étire sur l'aire
(c,t,d)=>{const [B,b]=aire2(t);const s=0.5+0.5*Math.sin(t*2.5);heros2(b,t,1010,0,{U:105,sol:1520,ex:{eye:0.9,brow:0.1,mouth:0.2},near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+0.55*U,y-1.6*U],hand:'open',ang:-1.6},s),far:(x,y,U)=>mix2(G2.reposF(x,y,U),{to:[x-0.55*U,y-1.6*U],hand:'open',ang:-1.6,bend:-1},s)});
  vue2(c,B,{x:840,y:1080,z:1.05});gros2(c,'toutes les 2 h',1270,clamp((t-C('deux',1.9))/0.3),PAL.etsi,96);tag(c,'UNE PAUSE AU MINIMUM',T1,clamp((t-0.2)/0.3),'vert',42);},
// trajets de nuit, médicaments : il lit la notice de sa boîte
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',t,{nuit:true});const k=ease(seg(t,C('medicaments',3.6)-1.2,C('medicaments',3.6)-0.3));heros2(b,t,620,0,{ex:{eye:0.8,brow:0.6,mouth:0.1},look:0.3,tilt:0.1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.poitrine(x,y,U),k),far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.poitrineF(x,y,U),k),tenir:k>0.5?{nom:'notice',s:0.0075,dx:-0.3,dy:-0.4}:null});ambiance(b,[LAMPE(700,300,1.0)],'#5a5e6a');
  vue2(c,B,{x:760,y:1000,z:1.15});bulle2(c,'horloge',W-210,760,0.75,clamp((t-0.4)/0.3),'','trajets de nuit');bulle2(c,'pilule',W-210,1120,0.75,clamp((t-C('medicaments',3.6))/0.3),'','médicaments ?');tag(c,'ANTICIPE AUSSI',T1,clamp((t-0.2)/0.3),'vert',44);},
// + : baisser la vitre, monter la radio : ce n'est pas une pause
(c,t,d)=>{const [B,b]=cockpit2(t,0.5);vue2(c,B,{x:760,y:960,z:1.35});bulle2(c,'fenetre',W-200,760,0.7,clamp((t-C('vitre',0.6))/0.3),'non','vitre ouverte');bulle2(c,'radio',W-200,1100,0.7,clamp((t-C('vitre',0.6)+0.8)/0.3),'non','radio forte');tag(c,'ÇA NE REMPLACE PAS UNE VRAIE PAUSE',T1,clamp((t-2.6)/0.3),'rouge',34);},
// + : à deux, ils se relaient : il tend les clés
(c,t,d)=>{const [B,b]=aire2(t);const k=ease(seg(t,C('relayez',1.6)-0.4,C('relayez',1.6)+0.4));heros2(b,t,820,0,{U:105,sol:1520,ex:{eye:0.6,brow:0.2,mouth:0.25},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+1.2*U,y+1.5*U],hand:'grip',ang:-0.3},k),tenir:{nom:'cles',s:0.0045}});heros2(b,t,1110,0,{U:100,sol:1520,who:PERSOS.femme,turn:0.6,look:-1,ex:{eye:1,brow:0.1,mouth:0.3},near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x-1.1*U,y+1.5*U],hand:'open',ang:-0.3},k)});
  vue2(c,B,{x:900,y:1080,z:1.1});tag(c,'TU VOYAGES ACCOMPAGNÉ ?',T1,clamp((t-0.2)/0.3),'sombre',40);tag(c,'RELAYEZ-VOUS AU VOLANT',T2,clamp((t-C('relayez',1.6))/0.3),'vert',42);},
// + : la veille du départ : une bonne nuit de sommeil
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'chambre',t);const k=ease(seg(t,0.3,1.0));heros2(b,t,560,0,{ex:{eye:0.5,brow:0,mouth:0.3},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.pointe(x,y,U),k)});ambiance(b,[LUNE(400,400),LAMPE(760,500,0.6)],'#4a5060');
  vue2(c,B,{x:760,y:1050,z:1.1});bulle2(c,'repos',W-200,800,0.8,clamp((t-C('dormir',2.2))/0.3),'oui','bien dormir');tag(c,'AVANT UN LONG TRAJET',T1,clamp((t-0.2)/0.3),'sombre',40);tag(c,'DORS BIEN LA VEILLE',T2,clamp((t-C('dormir',2.2))/0.3),'vert',42);},
(c,t,d)=>fin(c,t,d,[['Bâillements, yeux lourds : danger',PAL.rouge],['Arrête-toi dans un endroit sûr',PAL.vert],['Au moins 20 minutes de repos',PAL.vert],['Une pause toutes les 2 heures',PAL.vert]]),
];
