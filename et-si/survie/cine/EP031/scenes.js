CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['diarrhée','danger','perte','vomit','réveiller','vite','dégrade','graves'].forEach(w=>RED_W.add(w));
['avis','solution','réhydratation','pharmacie','notice','souvent','petites','allaitement','conseil','surveille','112'].forEach(w=>GREEN_W.add(w));
function chambre(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'chambre',T);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.2),LAMPE(1200,700,0.6)],'#6a6e7a');
// parent qui porte le bébé contre lui
function parent(b,T,x,y,u,k,o={}){const P=[x+0.85*u,y+0.95*u];acteur(b,'femme',x,y,u,{lean:0.04,look:o.look??0.6,tilt:0.15,ex:o.ex||{eye:0.8,brow:0.8*k,mouth:0.2},near:o.near||{to:[P[0]+0.1*u,P[1]+0.25*u],hand:'open',ang:-0.4},far:{to:[P[0]-0.1*u,P[1]-0.25*u],hand:'open',bend:-1}},{after:f=>{f.save();f.translate(P[0],P[1]);f.scale(0.0072*u,0.0072*u);f.rotate(-0.3);ICO[o.ko?'bebeKO':'bebe'](f);f.restore();}});return P;}
const E=T=>chambre(T),A=b=>AMB(b);
const bercer=(x,y,U)=>({to:[x+0.5*U,y+1.5*U],hand:'grip',ang:-0.3}),bercerF=(x,y,U)=>({to:[x-0.3*U,y+1.7*U],hand:'grip',ang:-0.2,bend:-1});
function bebeBras(b,T,P){b.save();b.translate(P.x+0.1*P.U,P.yNeck+1.45*P.U+Math.sin(T*1.5)*4);b.scale(0.0065*P.U,0.0065*P.U);ICO.bebe(b);b.restore();}
const R=o=>Object.assign({env:E,amb:A,g:bercer,gF:bercerF,post:(b,T,P)=>bebeBras(b,T,P)},o);
const SCENES=[
sc2(R({hook:['ton bébé avait','une diarrhée importante ?'],ex:'inquiet',look:0,tilt:0.15,cam:{x:760,y:1060,z:1.0}})),
sc2(R({ex:'inquiet',look:0,tilt:0.12,bul:[['bebe','','moins de 2 ans','deux',0.6],['medecin','oui','avis médical rapide','avis',2.6]],tags:[['DIARRHÉE AIGUË','rouge','saurais',0.2],['AVIS MÉDICAL RAPIDE','vert','avis',2.6]]})),
sc2(R({ex:'inquiet',look:0,tilt:0.12,bul:[['goutte','','perte d’eau','eau',0.8],['sro','','et de sels minéraux','sels',2.0]],tags:[['LE DANGER PRINCIPAL','sombre','saurais',0.2],['LA DÉSHYDRATATION','rouge','eau',0.8]]})),
sc2(R({g:'poitrine',gF:'poitrineF',tenir:{nom:'sro',s:0.0055},tenirF:{nom:'notice',s:0.0045},post:null,ex:'concentre',look:0,tilt:0.12,cam:{x:740,y:1000,z:1.25},bul:[['pharmacien','oui','en pharmacie','pharmacie',1.4]],tags:[['SOLUTION DE RÉHYDRATATION','vert','solution',0.6],['PRÉPARÉE SELON LA NOTICE','vert','notice',2.6]]})),
sc2(R({g:(x,y,U)=>({to:[x+0.45*U,y+1.25*U],hand:'grip',ang:-0.8}),tenir:{nom:'cuillere',s:0.004},ex:'rassure',look:0,tilt:0.15,cam:{x:740,y:1000,z:1.3},tags:[['SOUVENT, EN PETITES QUANTITÉS','vert','souvent',0.6],['SURTOUT S’IL VOMIT','jaune','vomit',2.4]]})),
sc2(R({ex:'rassure',look:0,tilt:0.15,bul:[['allaitement','oui','continue l’allaitement','allaitement',0.8],['medecin','oui','conseil pour le reste','conseil',2.6]],tags:[['ALIMENTATION','sombre','saurais',0.2]]})),
sc2(R({ex:'concentre',look:0,tilt:0.15,bul:[['biberon','','boissons','boissons',0.4],['couche','','selles','selles',1.2],['vomir','','vomissements','selles',2.0]],tags:[['SURVEILLE','vert','boissons',0.3],['ET SON COMPORTEMENT','vert','comportement',3.0]]})),
sc2(R({ex:'peur',look:0,tilt:0.15,bul:[['bebeKO','','difficile à réveiller','reveiller',0.6],['biberon','non','ne boit plus','boit',1.8],['poumons','','respire vite','respire',2.8]],tags:[['SIGNES D’ALERTE','rouge','reveiller',0.4],['ÉVALUATION URGENTE','rouge','respire',3.2]]})),
sc2(R({g:'tel',at:['appelle',2.6],tenir:{nom:'smartphone',s:0.006,ang:-0.3},post:(b,T,P)=>{b.save();b.translate(P.x-0.3*P.U,P.yNeck+1.5*P.U);b.scale(0.0065*P.U,0.0065*P.U);ICO.bebe(b);b.restore();},ex:'peur',look:0.3,big:['112',PAL.vert,'appelle',2.6,120],tags:[['SON ÉTAT SE DÉGRADE ?','rouge','degrade',0.6],['SIGNES GRAVES : 112','vert','appelle',2.6]]})),
sc2(R({g:'stop',at:['xmedicament',0.6],ex:'calme',look:0.3,bul:[['pilule','non','pas de médicament','xmedicament',0.6]],tags:[['PAS DE MÉDICAMENT ANTIDIARRHÉIQUE','rouge','xmedicament',0.6],['SANS AVIS MÉDICAL','jaune','xmedicament',2.4]]})),
sc2(R({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sdb',T,{eau:true,eauY:1030});return [B,b];},amb:b=>ambiance(b,[LAMPE(760,300,1.1)],'#6a6e74'),post:null,U:150,sol:1700,g:()=>({to:[800+Math.sin(TNOW*6)*40,1060],hand:'open',ang:0.4}),gF:()=>({to:[770-Math.sin(TNOW*6)*40,1080],hand:'open',ang:0.2,bend:-1}),ex:'calme',look:0.4,tilt:0.12,cam:{x:700,y:1000,z:1.15},bul:[['savon','oui','après chaque change','xchange',1.2]],tags:[['LAVE-TOI LES MAINS','vert','xchange',0.4],['APRÈS CHAQUE CHANGE','vert','xchange',1.2]]})),
(c,t,d)=>fin(c,t,d,[['Moins de 2 ans : avis médical rapide',PAL.vert],['Solution de réhydratation, souvent, un peu',PAL.vert],['Continue l’allaitement',PAL.vert],['Endormi, ne boit plus, respire vite : 112',PAL.rouge]]),
];
