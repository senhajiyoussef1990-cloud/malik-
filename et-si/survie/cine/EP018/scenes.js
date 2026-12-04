CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['torrent','débris','submergée','danger','mort'].forEach(w=>RED_W.add(w));
['limite','éloigné','évacuation','suis','indications','1722.be','112'].forEach(w=>GREEN_W.add(w));
const AMB=b=>ambiance(b,[{x:1220,y:760,r:900,c:'rgba(255,220,160,0.6)'},LUNE(400,400),LAMPE(600,900,0.5,1000)],'#6a7080');
function rue(T,k,o={}){const B=buf('w',WB,H),b=B.getContext('2d');rueInondee(b,T,k);if(o.pluie!==false){b.strokeStyle='rgba(180,200,230,0.55)';b.lineWidth=3;for(let i=0;i<180;i++){const r=mulberry(i+9);const x=(r()*WB+T*200)%WB,y=(r()*H+T*1400*(0.8+r()*0.4))%H;b.beginPath();b.moveTo(x,y);b.lineTo(x-14,y+40);b.stroke();}}
  if(o.car){const y=1600-380*k;voiture(b,o.car,y+10,0.8,'#d0d4d8',{phares:true});b.save();b.globalAlpha=0.55;b.fillStyle='rgba(120,100,70,1)';b.fillRect(0,y+30,WB,H);b.restore();}
  if(o.fenetre){b.fillStyle='#e6c78a';b.fillRect(470,720,180,180);b.save();b.beginPath();b.rect(470,720,180,180);b.clip();acteur(b,'heros',555,800,70,{look:0.5,ex:{eye:0.7,brow:0.4,mouth:0.1}});b.restore();}
  AMB(b);return B;}
ICO.fenetreAbri=c=>{ICO.maison(c);c.fillStyle='#e6c78a';c.fillRect(-46,-20,30,30);c.fillRect(16,-20,30,30);};
ICO.site=c=>{c.fillStyle='#1a1e26';c.beginPath();c.roundRect(-96,-70,192,140,14);c.fill();c.fillStyle='#2a6fd0';c.fillRect(-84,-58,168,30);c.font='900 34px M';c.fillStyle=PAL.blanc;c.textAlign='center';c.textBaseline='middle';c.fillText('1722.be',0,18);};
// perron surélevé devant la porte : le personnage y est à l'abri de l'eau
const SOLR=1250,UR=100;
function rue2(T,k,o={}){const B=buf('w',WB,H),b=B.getContext('2d');rueInondee(b,T,0);b.fillStyle='#6a6c70';b.fillRect(380,SOLR,460,H-SOLR);b.fillStyle='#86888c';b.fillRect(380,SOLR,460,18);for(let i=1;i<4;i++){b.fillStyle='#5a5c60';b.fillRect(380,SOLR+i*90,460,8);}
  if(o.hero)o.hero(b);const y=1600-380*k;b.save();b.globalAlpha=0.9;b.fillStyle=lg(b,0,y,0,H,[[0,'rgba(150,125,85,0.95)'],[1,'rgba(90,75,50,1)']]);b.fillRect(0,y,WB,H-y);b.restore();
  b.strokeStyle='rgba(220,210,180,0.45)';b.lineWidth=5;for(let i=0;i<8;i++){b.beginPath();for(let x=0;x<=WB;x+=40){const yy=y+20+i*36+Math.sin(x*0.015+T*4+i)*10;x?b.lineTo(x,yy):b.moveTo(x,yy);}b.stroke();}
  for(let i=0;i<5;i++){const r=mulberry(i+70);const x=((r()*WB)+T*260)%(WB+200)-100;b.fillStyle=['#5a3a20','#3a3a3a','#6a4a2a'][i%3];b.save();b.translate(x,y+40+r()*120);b.rotate(T+i);b.fillRect(-50,-10,100,20);b.restore();}
  if(o.car!=null){const yc=y+10;voiture(b,o.car,yc,0.8,'#d0d4d8',{phares:true});b.save();b.globalAlpha=0.55;b.fillStyle='rgba(120,100,70,1)';b.fillRect(0,yc+30,WB,H);b.restore();}
  if(o.pluie!==false){b.strokeStyle='rgba(180,200,230,0.5)';b.lineWidth=3;for(let i=0;i<160;i++){const r=mulberry(i+9);const xx=(r()*WB+T*200)%WB,yy=(r()*H+T*1400*(0.8+r()*0.4))%H;b.beginPath();b.moveTo(xx,yy);b.lineTo(xx-8,yy+40);b.stroke();}}
  AMB(b);return B;}
const H2=(T,o)=>b=>heros2(b,T,o.x??610,o.k??0,{U:UR,sol:SOLR,...o});
const SCENES=[
// 0 : l'eau monte dans la rue, il recule sur le perron, choqué
(c,t,d)=>{const k=ease(seg(t,0,d));const a=ease(seg(t,0.4,1.2));const B=rue2(t,0.75*k,{hero:H2(t,{tr:0.4*a,ex:{eye:1,brow:1.1*a,mouth:0.8*a},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.visage(x,y,U),a)})});
  accroche(c,t,d,B,secoue2(camAt(t,d,{x:640,y:820,z:1.0},{x:640,y:830,z:1.08}),t,2),['une crue éclair','traversait ton quartier ?']);},
// 1 : la rue devient un torrent qui charrie des débris ; il montre l'eau
(c,t,d)=>{const k=0.6+0.15*ease(seg(t,0,d));const p=ease(seg(t,C('debris',4.4)-0.8,C('debris',4.4)));const B=rue2(t,k,{hero:H2(t,{ex:{eye:1,brow:1,mouth:0.6},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+1.8*U,y+1.6*U],hand:'point',ang:0.5},p)})});
  vue2(c,B,{x:700,y:880,z:1.0},()=>{cible2(c,1150,1400,150,p,t);});tag(c,'LA RUE DEVIENT UN TORRENT',T1,clamp((t-C('torrent',2.3))/0.3),'rouge',40);tag(c,'L’EAU TRANSPORTE DES DÉBRIS',T2,clamp((t-C('debris',4.4))/0.3),'rouge',38);},
// 2 : il recule vers la porte, geste stop : il ne s'aventure pas
(c,t,d)=>{const r=ease(seg(t,0.3,1.4));const xx=lerp(640,560,r);const B=rue2(t,0.75,{hero:H2(t,{x:xx,walk:r>0&&r<1?pas2(xx,640,UR):null,walkAmp:0.6,ex:{eye:0.9,brow:0.8,mouth:0.2},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.stop(x,y,U),seg(t,C('eloigne',2.1)-0.5,C('eloigne',2.1)))})});
  vue2(c,B,{x:680,y:850,z:1.1},()=>{croix2(c,1050,1450,110,clamp((t-C('eloigne',2.1))/0.3));});tag(c,'LIMITE TES DÉPLACEMENTS',T1,clamp((t-C('limite',0.3))/0.3),'vert',42);tag(c,'RESTE LOIN DES ZONES DANGEREUSES',T2,clamp((t-C('eloigne',2.1))/0.3),'vert',36);},
// 3 : une voiture s'engage dans l'eau : il lui fait signe de s'arrêter
(c,t,d)=>{const k=ease(seg(t,0.2,d));const s=ease(seg(t,C('traverser',1.0)-0.4,C('traverser',1.0)+0.2));const B=rue2(t,0.6,{car:lerp(1700,1100,k),hero:H2(t,{x:560,ex:{eye:1,brow:1,mouth:0.7},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.stop(x,y,U),s),far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.appel(x,y,U),s*0)})});
  vue2(c,B,{x:800,y:900,z:1.0},()=>{croix2(c,lerp(1700,1100,k),1300,120,seg(t,C('traverser',1.0),C('traverser',1.0)+0.4));});tag(c,'NE TRAVERSE PAS UNE ROUTE INONDÉE',T1,clamp((t-C('traverser',1.0))/0.3),'rouge',36);tag(c,'EN VOITURE',T2,clamp((t-C('voiture',2.4))/0.3),'rouge',46);},
// 4 : évacuation : il part avec son sac dans la direction indiquée
(c,t,d)=>{const w=ease(seg(t,C('suis',2.4)-0.4,d));const xx=lerp(560,760,w);const B=rue2(t,0.55,{hero:H2(t,{x:xx,walk:w>0&&w<1?pas2(xx,560,UR):null,ex:{eye:0.9,brow:0.5,mouth:0.2},look:1,tenirF:{nom:'kitUrgence',s:0.005,dy:0.1},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.pointe(x,y,U),seg(t,0.3,1.0)*(1-w))})});
  vue2(c,B,{x:700,y:850,z:1.05},()=>{fleche2(c,860,800,1250,800,seg(t,C('suis',2.4)-0.2,C('suis',2.4)+0.5),PAL.vert);});bulle2(c,'porteVoix',W-200,700,0.7,clamp((t-0.3)/0.3),'','les secours');
  tag(c,'ÉVACUATION DEMANDÉE ?',T1,clamp((t-0.2)/0.3),'sombre',40);tag(c,'SUIS LES INDICATIONS DES SECOURS',T2,clamp((t-C('suis',2.4))/0.3),'vert',36);},
// 5 : non urgent : il remplit la demande sur 1722.be
(c,t,d)=>{const kp=ease(seg(t,0.2,0.9));const B=rue2(t,0.35,{hero:H2(t,{ex:{eye:0.8,brow:0.3,mouth:0.1},look:0.2,tilt:0.1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.telDevant(x,y,U),kp),tenir:kp>0.5?{nom:'site',s:0.0045,ang:-0.2}:null})});
  vue2(c,B,{x:660,y:780,z:1.2});gros2(c,'1722.be',1270,clamp((t-C('site',3.4))/0.3),PAL.vert,96);tag(c,'EN BELGIQUE, NON URGENT',T1,clamp((t-0.2)/0.3),'sombre',40);tag(c,'DEMANDE AUX POMPIERS',T2,clamp((t-C('site',3.4)-0.4)/0.3),'vert',42);},
// 6 : quelqu'un est en danger : il appelle le 112
(c,t,d)=>{const kp=ease(seg(t,0.4,1.1));const B=rue2(t,0.75,{hero:H2(t,{ex:{eye:1,brow:1,mouth:0.5},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.tel(x,y,U),kp),tenir:kp>0.5?{nom:'smartphone',s:0.006,ang:-0.3}:null,far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.pointeF(x,y,U),0)})});
  vue2(c,B,{x:660,y:820,z:1.1});gros2(c,'112',1270,clamp((t-C('numero',3.4))/0.3),PAL.vert,120);tag(c,'QUELQU’UN EST EN DANGER DE MORT ?',T1,clamp((t-0.2)/0.3),'rouge',34);tag(c,'APPELLE LE 112',T2,clamp((t-C('numero',3.4))/0.3),'vert',46);},
// + : il ne descend pas dans l'eau qui coule : 15 cm suffisent
(c,t,d)=>{const s=ease(seg(t,0.8,1.4));const B=rue2(t,0.75,{hero:H2(t,{x:700,ex:{eye:1,brow:0.8,mouth:0.3},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.stop(x,y,U),s)})});
  vue2(c,B,{x:700,y:850,z:1.05},()=>{croix2(c,1000,1420,110,clamp((t-1.2)/0.3));});gros2(c,'15 cm',1300,clamp((t-C('quinze',2.6))/0.3),PAL.rouge,110);tag(c,'NE MARCHE PAS DANS L’EAU QUI COULE',T1,clamp((t-0.2)/0.3),'rouge',34);tag(c,'ELLE PEUT TE FAIRE TOMBER',T2,clamp((t-C('quinze',2.6))/0.3),'rouge',40);},
// + : sous l'eau : trous, égouts ouverts, câbles
(c,t,d)=>{const B=rue2(t,0.6,{hero:H2(t,{x:560,ex:{eye:1,brow:0.8,mouth:0.3},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+1.8*U,y+1.7*U],hand:'point',ang:0.5},seg(t,0.4,1.0))})});
  vue2(c,B,{x:760,y:880,z:1.0},()=>{cible2(c,1000,1500,90,clamp((t-C('trous',1.0))/0.3),t);cible2(c,1250,1450,90,clamp((t-C('trous',1.0)-0.8)/0.3),t);cible2(c,1150,1600,90,clamp((t-C('trous',1.0)-1.6)/0.3),t);});
  bulle2(c,'cable',W-190,640,0.6,clamp((t-C('trous',1.0)-1.6)/0.3),'','câbles');tag(c,'L’EAU CACHE DES DANGERS',T1,clamp((t-0.3)/0.3),'rouge',40);tag(c,'TROUS, ÉGOUTS OUVERTS, CÂBLES',T2,clamp((t-C('trous',1.0))/0.3),'rouge',36);},
// + : l'eau entre : il monte à l'étage, sans toucher l'électricité
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',t,{nuit:true});for(let i=0;i<7;i++){b.fillStyle=i%2?'#6a4a32':'#7a5a3c';b.fillRect(1000+i*70,1600-i*120,500,40);b.fillStyle='#4a3424';b.fillRect(1000+i*70,1640-i*120,500,80);}
  const w=ease(seg(t,0.6,d-0.3));const xx=lerp(900,1250,w),so=lerp(1640,1640-5*120*0.85,w);heros2(b,t,xx,0,{U:120,sol:so,walk:w>0&&w<1?pas2(xx,900,120):null,ex:{eye:1,brow:0.7,mouth:0.3},look:1});eauMonte(b,lerp(1700,1560,ease(seg(t,0,d))),t,'rgba(120,100,70,0.85)');ambiance(b,[LAMPE(700,300,0.9)],'#5a5e6a');
  vue2(c,B,{x:900,y:1050,z:1.0});bulle2(c,'interrupteur',W-200,760,0.7,clamp((t-3.4)/0.3),'non','électricité mouillée');tag(c,'L’EAU ENTRE CHEZ TOI ?',T1,clamp((t-0.2)/0.3),'rouge',40);tag(c,'MONTE À L’ÉTAGE',T2,clamp((t-C('etage',2.2))/0.3),'vert',44);},
// + : il suit la situation sur BE-Alert et le site de la commune
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'chambre',t);const k=ease(seg(t,0.2,0.9));heros2(b,t,620,0,{ex:{eye:0.9,brow:0.4,mouth:0.1},look:0.3,tilt:0.1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.telDevant(x,y,U),k),tenir:k>0.5?{nom:'beAlert',s:0.0065,ang:-0.2}:null});ambiance(b,[LAMPE(760,500,1.0)],'#6a6e7a');
  vue2(c,B,{x:760,y:1050,z:1.15});bulle2(c,'beAlert',W-200,720,0.7,clamp((t-C('alert',3.4))/0.3),'oui','BE-Alert');bulle2(c,'commune',W-200,1060,0.7,clamp((t-C('alert',3.4)-0.6)/0.3),'oui','ta commune');tag(c,'SUIS LA SITUATION',T1,clamp((t-0.2)/0.3),'vert',44);tag(c,'PAR LES CANAUX OFFICIELS',T2,clamp((t-1.6)/0.3),'vert',42);},
(c,t,d)=>fin(c,t,d,[['Limite tes déplacements',PAL.vert],['Jamais en voiture dans l’eau',PAL.rouge],['Évacuation : suis les secours',PAL.vert],['Non urgent 1722.be · danger de mort 112',PAL.vert]]),
];
