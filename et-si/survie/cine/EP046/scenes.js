CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['maladroite','somnolente','difficilement','grave','cesser','ralentir','mouillés','bouillotte','chauffante','masse'].forEach(w=>RED_W.add(w));
['112','lieu','protège','secs','couverture','contact','opérateur'].forEach(w=>GREEN_W.add(w));
excCouleur('de couverture chauffante','couverture');
function hiver(T){const B=buf('w',WB,H),b=B.getContext('2d');neige(b,T);return [B,b];}
const FROID=b=>ambiance(b,[{x:900,y:300,r:1800,c:'rgba(220,235,255,0.6)'}],'#b8c0cc');
const ANORAK={...PERSOS.heros,shirt:[60,90,150],shirtD:[30,50,90]};
function victime(b,T,x,y,u,k){acteur(b,'ami',x,y,u,{lean:0.12*k+Math.sin(T*1.1)*0.05*k,look:0.4,tilt:0.3*k,ex:{eye:lerp(0.8,0.25,k),brow:0,mouth:0.2},near:{to:[x+0.6*u,y+1.6*u],hand:'rest'},far:{bend:-1}});}
function assise(b,T,o={}){const x=540,y=1560,u=150;painted(b,f=>{f.save();f.translate(x,y);f.rotate(-Math.PI/2);figure(f,0,0,u,{look:0.3,ex:{eye:0.2,brow:0,mouth:0.1},legs:true,near:{to:[0.3*u,2.3*u],hand:'rest'},far:{to:[-0.3*u,2.2*u],bend:-1}},PERSOS.ami);f.restore();},LT(u,0.7));
  if(o.isole){b.fillStyle='#3a5a8a';b.beginPath();b.roundRect(x-160,y+60,900,40,12);b.fill();}if(o.couv){b.fillStyle='rgba(106,127,168,0.95)';b.beginPath();b.roundRect(x-40,y-90,780,170,60);b.fill();b.strokeStyle='#8aa0c8';b.lineWidth=8;for(let k=0;k<6;k++){b.beginPath();b.moveTo(x+k*120,y-80);b.lineTo(x+k*120+20,y+70);b.stroke();}b.beginPath();b.fillStyle='#6a7fa8';b.arc(x-110,y-10,80,Math.PI*0.6,Math.PI*1.5);b.fill();}}
function aidant(b,T,o={}){const x=o.x??1080,y=o.y??1060,u=160;return acteur(b,ANORAK,x,y,u,{lean:o.lean??-0.2,look:1,ex:o.ex||{eye:0.8,brow:0.5,mouth:0.2},near:o.near||{},far:{bend:-1},legs:false},{mirror:true,after:o.after});}
const TEL=(t)=>{const x=1080,y=1060,u=160;return {near:{to:[x+1.45*u,y+0.6*u],hand:'grip',ang:-1.3},after:f=>phone(f,x+1.45*u+Math.cos(-1.3)*0.34*u,y+0.6*u+Math.sin(-1.3)*0.34*u,-0.12,t,1.0),ex:{eye:0.8,brow:0.6,mouth:0.4+0.2*Math.sin(t*8)}};};
const E=T=>hiver(T);const R=o=>Object.assign({env:E,amb:FROID,who:ANORAK,x:980,mirror:true,look:0.9,cam:{x:840,y:1250,z:1.1}},o);
const VIC=(b,T)=>victime(b,T,520,1000,170,1);
const SCENES=[
sc2(R({hook:['quelqu’un souffrait','d’hypothermie grave ?'],pre:(b,T)=>victime(b,T,520,1000,170,ease(seg(T,0.2,1.2))),ex:'inquiet',cam:{x:820,y:1080,z:1.0}})),
sc2(R({pre:VIC,ex:'inquiet',g:'stop',at:['maladroite',2.4],tags:[['MALADROITE, SOMNOLENTE','rouge','maladroite',2.4],['ELLE PARLE DIFFICILEMENT','rouge','somnolente',4.0]]})),
sc2(R({pre:VIC,ex:'inquiet',bul:[['tremble','non','plus de frissons','tremblements',2.6],['poumons','','souffle lent','respiration',3.6]],tags:[['REFROIDISSEMENT GRAVE','rouge','saurais',0.3]]})),
sc2(R({pre:(b,T)=>assise(b,T),k:0.3,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,big:['112',PAL.vert,'appelle',0.2,120],tags:[['APPELLE LE 112','vert','appelle',0.2],['LIEU + SYMPTÔMES','vert','lieu',1.6]]})),
sc2(R({pre:(b,T)=>assise(b,T,{isole:T>C('sol',3.0)-0.3}),k:0.6,g:'sol',ex:'concentre',tags:[['À L’ABRI DU VENT ET DU FROID','vert','vent',1.6],['ISOLÉE DU SOL, SANS GESTE BRUSQUE','vert','sol',3.0]]})),
sc2(R({pre:(b,T)=>assise(b,T,{isole:true}),k:0.6,g:'sol',tenir:{nom:'couverture2',s:0.004},ex:'concentre',bul:[['goutte','non','habits mouillés','mouilles',1.4],['couverture2','oui','vêtements secs','secs',2.6]],tags:[['DÉLICATEMENT','sombre','saurais',0.2]]})),
sc2(R({pre:(b,T)=>assise(b,T,{isole:true,couv:T>C('couverture',1.0)-0.2}),k:0.6,g:'sol',ex:'concentre',tags:[['UNE COUVERTURE SÈCHE','vert','couverture',1.0],['TÊTE COMPRISE','vert','tete',2.6]]})),
sc2(R({pre:(b,T)=>assise(b,T,{isole:true,couv:true}),g:'stop',at:['bouillotte',1.0],ex:'calme',bul:[['bouillotte','non','bouillotte','bouillotte',1.0],['chaudiere','non','chaleur directe','bouillotte',2.4]],tags:[['N’UTILISE PAS','rouge','bouillotte',0.8]]})),
sc2(R({pre:(b,T)=>assise(b,T,{isole:true,couv:true}),g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,bul:[['retenir','non','pas de massage','masse',0.4],['secours','oui','reste en contact','masse',2.0]],tags:[['NE MASSE PAS SA PEAU','rouge','masse',0.4],['RESTE EN CONTACT AVEC LES SECOURS','vert','masse',2.0]]})),
sc2(R({pre:(b,T)=>assise(b,T,{isole:true,couv:true}),k:0.3,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,tags:[['SUIS L’OPÉRATEUR','vert','saurais',0.4],['NE RACCROCHE PAS','rouge','raccroche',2.0]]})),
sc2(R({pre:(b,T)=>assise(b,T,{isole:true,couv:true}),k:0.8,g:'sol',gF:(x,y,U)=>({to:[x-1.1*U,y+2.6*U],hand:'open',ang:1.8,bend:-1}),ex:'concentre',bul:[['coeur','oui','réanimation','xreanimation',1.6],['secours','oui','consignes des secours','xreanimation',3.0]],tags:[['ELLE NE RÉAGIT PLUS ?','rouge','xreanimation',0.4],['COMMENCE LA RÉANIMATION','vert','xreanimation',1.6]]})),
sc2(R({pre:(b,T)=>assise(b,T,{isole:true,couv:true}),k:0.6,g:'sol',ex:'rassure',bul:[['poumons','oui','surveille sa respiration','xsurveille',0.8]],tags:[['RESTE PRÈS D’ELLE','vert','xsurveille',0.4],['JUSQU’À L’ARRIVÉE DES SECOURS','vert','xsurveille',2.4]]})),
(c,t,d)=>fin(c,t,d,[['Somnolente, ne tremble plus : 112',PAL.rouge],['À l’abri, isolée du sol, sans brusquer',PAL.vert],['Habits secs, couverture, tête couverte',PAL.vert],['Pas de bouillotte, pas de massage',PAL.rouge]]),
];
