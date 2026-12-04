CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['profonds','beaucoup','visage','cou','profonde','main','articulation','rougeur','gonflement','fièvre','tétanos','rage'].forEach(w=>RED_W.add(w));
['lave','savon','rince','sèche','protège','pansement','pression','112','consulte','note','identifie'].forEach(w=>GREEN_W.add(w));
function jardin(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'jardin',T);return [B,b];}
const SOLEIL=b=>ambiance(b,[{x:1300,y:200,r:1800,c:'rgba(255,240,210,0.65)'}],'#c4c4c8');
function chien(b,x,y,s,T,aboie=0){b.save();b.translate(x,y);b.scale(-s,s);b.rotate(aboie*0.05*Math.sin(T*14));ICO.chien(b);b.restore();}
// blessé qui tient sa main mordue contre lui
function blesse(b,T,x,y,u,k=1,o={}){return acteur(b,'heros',x,y,u,{lean:0.04*k,look:o.look??0.7,ex:o.ex||{eye:lerp(0.6,1,k),brow:0.9*k,mouth:0.5*k},near:o.near||{to:[x+0.75*u,y+1.05*u],hand:'open',ang:-2.2},far:o.far||{to:[x+0.6*u,y+1.15*u],hand:'grip',bend:-1},walk:o.walk});}
function sdb(T,eau){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sdb',T,{eau,eauY:1030});return [B,b];}
const LAMPE_SDB=b=>ambiance(b,[LAMPE(760,300,1.1),LAMPE(500,1000,0.5,900)],'#6a6e74');
// main blessée tenue devant soi (vue de face) ; MB = position de la main mordue
const mainBlessee=(x,y,U)=>({to:[x+0.55*U,y+1.25*U],hand:'open',ang:-0.4}),tientPoignet=(x,y,U)=>({to:[x+0.25*U,y+1.45*U],hand:'grip',ang:-0.2,bend:-1});
function plaie(b,P,a=1,r=26){if(a<=0)return;b.fillStyle=`rgba(190,30,30,${0.9*a})`;b.beginPath();b.ellipse(P[0],P[1],r,r*0.6,0.3,0,TAU);b.fill();}
const SCENES=[
// 0 : le chien se jette sur lui, il recule en tenant sa main
(c,t,d)=>{const [B,b]=jardin(t);const k=ease(seg(t,0.2,0.9));chien(b,lerp(1100,1000,k),1480,1.5,t,1-k);const P=heros2(b,t,560,0,{tr:0.4*k,ex:{eye:1,brow:1.1*k,mouth:0.8*k},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),mainBlessee(x,y,U),k),far:(x,y,U)=>mix2(G2.reposF(x,y,U),tientPoignet(x,y,U),k)});if(P.main)plaie(b,P.main,k);SOLEIL(b);
  accroche(c,t,d,B,camAt(t,d,{x:800,y:1150,z:1.0},{x:780,y:1100,z:1.1}),['un chien','te mordait ?']);},
// 1 : il examine la morsure : petite en surface, mais peut-être profonde (gros plan)
(c,t,d)=>{const [B,b]=jardin(t);const P=heros2(b,t,620,0,{ex:{eye:1,brow:0.7,mouth:0.2},look:0,tilt:0.15,near:mainBlessee,far:tientPoignet});if(P.main)plaie(b,P.main,1,20);SOLEIL(b);const zm=ease(seg(t,0.8,2.0));
  vue2(c,B,camAt(zm,1,{x:760,y:1050,z:1.1},{x:P.main?P.main[0]:760,y:P.main?P.main[1]:1000,z:2.4},ease),()=>{if(P.main)cible2(c,P.main[0],P.main[1],70,clamp((t-C('profonds',3.1)+0.3)/0.3),t);});
  tag(c,'UNE MORSURE QUI SEMBLE PETITE…',T1,clamp((t-0.3)/0.3),'sombre',38);tag(c,'PEUT ATTEINDRE LES TISSUS PROFONDS',T2,clamp((t-C('profonds',3.1))/0.3),'rouge',34);},
// 2 : saigne peu : il lave à l'eau et au savon
(c,t,d)=>{const [B,b]=sdb(t,t>C('lave',1.9)-0.5);const s=Math.sin(t*6)*0.15;heros2(b,t,560,0,{U:150,sol:1700,ex:{eye:0.9,brow:0.4,mouth:0.1},look:0.4,tilt:0.15,near:(x,y,U)=>({to:[800+s*60,1060],hand:'open',ang:0.4}),far:(x,y,U)=>({to:[770-s*60,1080],hand:'grip',ang:0.2,bend:-1}),tenirF:t>C('savon',3.3)-0.5?{nom:'savon',s:0.005}:null});LAMPE_SDB(b);
  vue2(c,B,{x:700,y:1000,z:1.15});tag(c,'PLAIE QUI SAIGNE PEU',T1,clamp((t-0.1)/0.3),'sombre',40);tag(c,'EAU + SAVON, RAPIDEMENT',T2,clamp((t-C('savon',3.3))/0.3),'vert',40);},
// 3 : rince, sèche, puis colle un pansement stérile
(c,t,d)=>{const [B,b]=sdb(t,t<C('seche',1.8)-0.2);const ph=t<C('seche',1.8)?0:t<C('protege',2.2)?1:2;heros2(b,t,560,0,{U:150,sol:1700,ex:{eye:0.9,brow:0.3,mouth:0.1},look:0.3,tilt:0.12,near:ph===0?()=>({to:[800,1060],hand:'open',ang:0.4}):mainBlessee,far:ph===0?()=>({to:[770,1080],hand:'open',ang:0.2,bend:-1}):(x,y,U)=>({to:[x+0.5*U,y+1.05*U],hand:'grip',ang:-0.4,bend:-1}),tenirF:ph===1?{nom:'linge',s:0.005}:ph===2?{nom:'pansement',s:0.0045}:null});LAMPE_SDB(b);
  vue2(c,B,{x:700,y:1000,z:1.15});tag(c,'RINCE · SÈCHE',T1,clamp((t-C('rince',0.3))/0.3),'vert',42);tag(c,'PANSEMENT STÉRILE',T2,clamp((t-C('protege',2.2))/0.3),'vert',42);},
// 4 : ça saigne beaucoup : il appuie avec un linge propre, puis appelle le 112
(c,t,d)=>{const [B,b]=jardin(t);const ap=ease(seg(t,C('appelle',3.8)-0.6,C('appelle',3.8)));const P=heros2(b,t,620,0,{ex:{eye:1,brow:0.9,mouth:0.3},near:mainBlessee,far:(x,y,U)=>mix2({to:[x+0.55*U,y+1.15*U],hand:'grip',ang:-1.6,bend:-1},{to:[x-0.45*U,y-0.45*U],hand:'grip',ang:-0.9,bend:-1},ap),tenirF:ap>0.5?{nom:'smartphone',s:0.006,ang:0.3}:null});
  if(P.main&&ap<0.5){b.save();b.translate(P.main[0]+10,P.main[1]-10);b.scale(0.55,0.55);ICO.linge(b);b.restore();}SOLEIL(b);
  vue2(c,B,{x:740,y:1050,z:1.2});gros2(c,'112',1270,ap,PAL.vert,110);tag(c,'ÇA SAIGNE BEAUCOUP ?',T1,clamp((t-C('beaucoup',0.9))/0.3),'rouge',42);tag(c,'APPUIE AVEC UN LINGE PROPRE',T2,clamp((t-C('pression',2.0))/0.3),'vert',38);},
// 5 : au visage ou au cou : il montre ces zones, aide urgente
(c,t,d)=>{const [B,b]=jardin(t);const v=ease(seg(t,C('visage',0.9)-0.4,C('visage',0.9))),u=ease(seg(t,C('cou',1.5)-0.3,C('cou',1.5)));const P=heros2(b,t,620,0,{ex:{eye:1,brow:0.7,mouth:0.2},near:(x,y,U)=>mix2(mix2(G2.reposN(x,y,U),{to:[x+0.45*U,y-0.75*U],hand:'point',ang:-2.4},v),{to:[x+0.35*U,y+0.05*U],hand:'point',ang:-2.6},u)});SOLEIL(b);
  vue2(c,B,{x:700,y:940,z:1.4},()=>{cible2(c,P.x,P.yNeck-0.7*P.U,95,v*(1-u*0.5),t);cible2(c,P.x,P.yNeck+0.05*P.U,75,u,t);});tag(c,'MORSURE AU VISAGE OU AU COU',T1,clamp((t-C('visage',0.9))/0.3),'rouge',38);tag(c,'AIDE URGENTE : 112',T2,clamp((t-C('cou',1.5)+0.3)/0.3),'vert',46);},
// 6 : profonde, à la main, près d'une articulation : il consulte
(c,t,d)=>{const [B,b]=jardin(t);const P=heros2(b,t,620,0,{ex:{eye:0.9,brow:0.6,mouth:0.2},near:mainBlessee,far:(x,y,U)=>mix2(G2.reposF(x,y,U),{to:[x+0.4*U,y+1.6*U],hand:'point',ang:-0.6,bend:-1},seg(t,C('articulation',3.7)-0.5,C('articulation',3.7)))});if(P.main)plaie(b,P.main,1,20);SOLEIL(b);
  vue2(c,B,{x:740,y:1050,z:1.2},()=>{if(P.main)cible2(c,P.main[0],P.main[1],80,clamp((t-C('main',3.0))/0.3),t);});bulle2(c,'medecin',W-200,760,0.75,clamp((t-C('consulte',0.3))/0.3),'oui','consulte vite');
  tag(c,'MORSURE PROFONDE',T1,clamp((t-C('consulte',0.3))/0.3),'rouge',42);tag(c,'À LA MAIN, PRÈS D’UNE ARTICULATION',T2,clamp((t-C('main',3.0))/0.3),'rouge',34);},
// 7 : chez le médecin : tétanos et rage (il réfléchit)
(c,t,d)=>{const [B,b]=jardin(t);heros2(b,t,560,0,{ex:{eye:0.9,brow:0.5,mouth:0.1},look:0.6,near:G2.menton,far:tientPoignet});SOLEIL(b);
  vue2(c,B,{x:740,y:1050,z:1.2});bulle2(c,'vaccin',W-210,700,0.75,clamp((t-C('tetanos',2.4)+0.2)/0.3),'','tétanos');bulle2(c,'rage',W-210,1080,0.75,clamp((t-C('rage',3.2)+0.2)/0.3),'','rage');tag(c,'LE MÉDECIN ÉVALUERA LES RISQUES',T1,clamp((t-0.2)/0.3),'vert',34);},
// 8 : il note les circonstances sur son téléphone, le chien à distance derrière la clôture
(c,t,d)=>{const [B,b]=jardin(t);chien(b,1250,1180,0.9,t,0.5);const k=ease(seg(t,0.2,0.8));heros2(b,t,560,0,{ex:{eye:0.9,brow:0.3,mouth:0.1},look:t>C('identifie',2.5)-0.3?1:0,tilt:0.1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.telDevant(x,y,U),k),tenir:k>0.5?{nom:'smartphone',s:0.006,ang:-0.2}:null,far:tientPoignet});SOLEIL(b);
  vue2(c,B,{x:800,y:1050,z:1.05},()=>{cible2(c,1250,1150,140,clamp((t-C('identifie',2.5))/0.3),t);});tag(c,'NOTE LES CIRCONSTANCES',T1,clamp((t-C('note',1.4))/0.3),'vert',40);tag(c,'IDENTIFIE L’ANIMAL, SANS DANGER',T2,clamp((t-C('identifie',2.5))/0.3),'jaune',36);},
// 9 : quelques jours plus tard : rougeur, gonflement, fièvre -> avis médical
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',t,{nuit:true});const f=ease(seg(t,C('fievre',2.7)-0.6,C('fievre',2.7)));const P=heros2(b,t,620,0,{ex:{eye:0.6,brow:0.7,mouth:0.2},near:mainBlessee,far:(x,y,U)=>mix2(tientPoignet(x,y,U),{to:[x+0.1*U,y-1.0*U],hand:'open',ang:-2.4,bend:-1},f)});
  if(P.main){b.fillStyle='rgba(220,40,40,0.35)';b.beginPath();b.arc(P.main[0],P.main[1],70*(1+0.05*Math.sin(t*4)),0,TAU);b.fill();}ambiance(b,[LAMPE(700,300,1.0)],'#6a6e7a');
  vue2(c,B,{x:740,y:1050,z:1.2});bulle2(c,'thermo',W-210,820,0.75,f,'','fièvre');tag(c,'ROUGEUR, GONFLEMENT, FIÈVRE ?',T1,clamp((t-C('rougeur',0.5))/0.3),'rouge',36);tag(c,'DEMANDE UN AVIS MÉDICAL',T2,clamp((t-C('fievre',2.7)+0.6)/0.3),'vert',40);},
// + : deux chiens se battent : il garde les mains loin
(c,t,d)=>{const [B,b]=jardin(t);chien(b,1000,1480,1.2,t,1);b.save();b.translate(1300,1480);b.scale(1.2,1.2);b.rotate(0.05*Math.sin(t*14));ICO.chien(b);b.restore();heros2(b,t,520,0,{ex:{eye:1,brow:0.8,mouth:0.4},look:1,near:(x,y,U)=>({to:[x+0.5*U,y+0.4*U],hand:'open',ang:-1.9}),far:(x,y,U)=>({to:[x-0.5*U,y+0.4*U],hand:'open',ang:-1.2,bend:-1})});SOLEIL(b);
  vue2(c,B,{x:820,y:1120,z:1.0},()=>{croix2(c,1150,1420,120,clamp((t-C('separer',1.0))/0.3));});tag(c,'DEUX CHIENS SE BATTENT ?',T1,clamp((t-0.2)/0.3),'rouge',40);tag(c,'NE LES SÉPARE PAS À MAINS NUES',T2,clamp((t-C('separer',1.0))/0.3),'rouge',36);},
// + : chien menaçant : il reste calme, ne court pas, ne le fixe pas
(c,t,d)=>{const [B,b]=jardin(t);chien(b,1150,1480,1.4,t,1);heros2(b,t,520,0,{ex:{eye:0.6,brow:0.2,mouth:0.05},look:-0.5,tilt:0.08,near:G2.reposN,far:G2.reposF});SOLEIL(b);
  vue2(c,B,{x:800,y:1120,z:1.0});tag(c,'RESTE CALME, NE COURS PAS',T1,clamp((t-C('calme',1.6))/0.3),'vert',40);tag(c,'ÉVITE DE LE FIXER DANS LES YEUX',T2,clamp((t-3.2)/0.3),'vert',36);},
(c,t,d)=>fin(c,t,d,[['Eau et savon, puis pansement stérile',PAL.vert],['Saigne beaucoup : appuie et 112',PAL.vert],['Visage, cou : aide urgente',PAL.rouge],['Profonde, main, articulation : consulte',PAL.rouge]]),
];
