CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['vertiges','nausées','confusion','chaude','sèche','température','conscience','urgence','soif'].forEach(w=>RED_W.add(w));
['112','décris','refroidissement','consignes','évite'].forEach(w=>GREEN_W.add(w));
function jardin(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'jardin',T);b.save();b.translate(1250,230);b.scale(1.4,1.4);ICO.soleil(b);b.restore();return [B,b];}
const SOLEIL=b=>ambiance(b,[{x:1250,y:230,r:2000,c:'rgba(255,230,170,0.75)'}],'#c8c4bc');
function victime(b,T,x,y,u,k){return acteur(b,'ami',x,y,u,{lean:0.08*k+Math.sin(T*1.3)*0.04*k,look:0.5,tilt:0.25*k,ex:{eye:lerp(0.8,0.35,k),brow:0.3,mouth:0.3*k},near:{to:[x+0.85*u,y-0.6*u],hand:'open',ang:-2.6},far:{bend:-1},walk:k<0.5?T*1.2:null});}
function chaleur(c,x,y,a,T){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle='rgba(255,140,80,0.8)';c.lineWidth=6;for(let i=0;i<3;i++){const ph=(T*0.8+i/3)%1;c.beginPath();c.moveTo(x-40+i*40,y-ph*80);c.quadraticCurveTo(x-24+i*40,y-30-ph*80,x-40+i*40,y-60-ph*80);c.stroke();}c.restore();}
function temoin(b,T,x,y,u,o={}){return acteur(b,'heros',x,y,u,{look:1,ex:o.ex||{eye:1,brow:0.8,mouth:0.3},near:o.near||{},far:{bend:-1}},{mirror:true,after:o.after});}
const TEL=(x,y,u,T)=>({near:{to:[x+1.45*u,y+0.6*u],hand:'grip',ang:-1.3},after:f=>phone(f,x+1.45*u+Math.cos(-1.3)*0.34*u,y+0.6*u+Math.sin(-1.3)*0.34*u,-0.12,T,1.0),ex:{eye:0.8,brow:0.6,mouth:0.4+0.2*Math.sin(T*8)}});
const E=T=>jardin(T),A=b=>SOLEIL(b);const R=o=>Object.assign({env:E,amb:A,x:560},o);
const VICT={...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]};
const vic=(k=0,o={})=>(b,T)=>heros2(b,T,o.x??1020,k,{who:VICT,U:132,turn:0.6,look:-0.4,tilt:0.15+Math.sin(T*1.3)*0.05,ex:o.ex||{eye:0.4,brow:0.3,mouth:0.3},near:o.near,ombre:true});
const SCENES=[
sc2(R({hook:['quelqu’un faisait','un coup de chaleur','devant toi ?'],g:'visage',at:['saurais',0.6],ex:'peur',look:1,pre:vic(),cam:{x:800,y:1060,z:1.0},over:(c,t)=>chaleur(c,1020,600,1,t)})),
sc2(R({g:'stopF',ex:'inquiet',look:1,pre:vic(),cam:{x:800,y:1060,z:1.0},tags:[['UNE JOURNÉE TRÈS CHAUDE','sombre','chaude',0.4],['IL SE COMPORTE BIZARREMENT','rouge','bizarrement',2.6]]})),
sc2(R({ex:'inquiet',look:1,pre:vic(),cam:{x:800,y:1060,z:1.0},bul:[['vertige','','vertiges','vertiges',0.4],['vomir','','nausées','nausees',1.2],['confusion','','confusion','confusion',2.2]],tags:[['ÇA PEUT ANNONCER UN COUP DE CHALEUR','rouge','confusion',2.6,32]]})),
sc2(R({g:(x,y,U)=>({to:[1020-0.1*132,1640-6.35*132-0.7*132],hand:'open',ang:-0.4}),ex:'concentre',look:1,pre:vic(),cam:{x:880,y:900,z:1.3},bul:[['thermo','','peau chaude','chaude',0.4],['goutte','','sèche ou humide','seche',1.4]],tags:[['SA PEAU PEUT ÊTRE','sombre','chaude',0.3]]})),
sc2(R({ex:'inquiet',look:1,pre:vic(0.5,{ex:{eye:0.2,brow:0.2,mouth:0.2}}),cam:{x:800,y:1100,z:1.0},bul:[['thermo','','température très élevée','temperature',1.0],['confusion','','troubles de la conscience','conscience',2.6]],tags:[['TRÈS ALARMANT','rouge','temperature',1.0]]})),
sc2(R({g:'tel',at:['appelle',1.8],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'peur',look:1,pre:vic(0.5),big:['112',PAL.vert,'appelle',1.8,120],tags:[['URGENCE MÉDICALE','rouge','urgence',0.6],['APPELLE LE 112 SANS ATTENDRE','vert','appelle',1.8]]})),
sc2(R({g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,look:1,pre:vic(0.5),tags:[['DÉCRIS LES SYMPTÔMES','vert','decris',0.4],['ET L’EXPOSITION À LA CHALEUR','vert','decris',1.8]]})),
sc2(R({g:'stop',at:['soif',1.0],ex:'calme',look:1,pre:vic(0.5),bul:[['verre','non','pas juste la soif','soif',1.0]],tags:[['CE N’EST PAS UNE SIMPLE SOIF','rouge','soif',1.0]]})),
sc2(R({g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'concentre',look:1,pre:vic(0.5),bul:[['froid','oui','refroidissement','refroidissement',1.6]],tags:[['SUIS LES CONSIGNES DE REFROIDISSEMENT','vert','refroidissement',1.6]]})),
sc2(R({who:{...HEROS2,shirt:[236,228,210],shirtD:[190,182,164]},ex:'rassure',bul:[['soleil','non','évite les fortes chaleurs','evite',0.8]],tags:[['POUR PRÉVENIR','sombre','evite',0.2],['ÉVITE LES LONGUES EXPOSITIONS','vert','evite',0.8]]})),
sc2(R({x:560,k:0.6,turn:0.7,look:1,g:(x,y,U)=>({to:[1000,1300],hand:'open',ang:-0.3}),ex:'concentre',pre:(b,T)=>{b.save();b.translate(1050,1020);b.scale(1.3,1.3);ICO.ombre(b);b.restore();heros2(b,T,1020,1,{who:VICT,U:132,turn:0.6,look:-0.4,ex:{eye:0.4,brow:0.3,mouth:0.3}});},cam:{x:800,y:1120,z:1.05},tags:[['EN ATTENDANT LES SECOURS','sombre','xombre',0.2],['À L’OMBRE OU AU FRAIS','vert','xombre',1.0]]})),
sc2(R({x:640,k:0.6,turn:0.7,look:1,g:(x,y,U)=>({to:[1000,1180+Math.sin(TNOW*3)*30],hand:'grip',ang:-0.3}),tenir:{nom:'linge',s:0.0045},ex:'concentre',pre:(b,T)=>heros2(b,T,1020,1,{who:VICT,U:132,turn:0.6,look:-0.4,ex:{eye:0.5,brow:0.2,mouth:0.2}}),cam:{x:820,y:1120,z:1.1},tags:[['RETIRE LES VÊTEMENTS SUPERFLUS','vert','xhumidifie',0.4],['HUMIDIFIE SA PEAU','vert','xhumidifie',1.8]]})),
(c,t,d)=>fin(c,t,d,[['Vertiges, confusion, peau brûlante',PAL.rouge],['Urgence : 112 sans attendre',PAL.vert],['Décris les symptômes et la chaleur',PAL.vert],['Suis les consignes de refroidissement',PAL.vert]]),
];
ICO.nausee2=ICO.nausee2||(c=>{_tete(c);c.fillStyle='#222';c.beginPath();c.arc(-24,4,7,0,TAU);c.arc(24,4,7,0,TAU);c.fill();c.strokeStyle='#5a9a3a';c.lineWidth=7;c.beginPath();c.moveTo(-26,36);c.quadraticCurveTo(-13,26,0,36);c.quadraticCurveTo(13,46,26,36);c.stroke();c.fillStyle='rgba(120,180,90,0.35)';c.beginPath();c.arc(0,10,72,0,TAU);c.fill();});
