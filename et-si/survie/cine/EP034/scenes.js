CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['tremblements','palpitations','floue','hypoglycémie','basse','connaissance','rien'].forEach(w=>RED_W.add(w));
['arrête','mesure','protocole','sucre','rapide','repose-toi','renouvelle','112','plan'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(300,600,0.5)],'#6a6a72');
function tremble(b,T,x,y,u,k){const s=k*0.06*u,H=[x+0.95*u+Math.sin(T*40)*s,y+0.7*u+Math.cos(T*37)*s];acteur(b,'heros',x,y,u,{lean:0.05,look:0.95,tilt:0.15*k,ex:{eye:lerp(0.8,0.6,k),brow:0.8*k,mouth:0.3*k},near:{to:H,hand:'open',ang:-1.2},far:{bend:-1}});return H;}
function vibr(c,x,y,a){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle='rgba(255,255,255,0.75)';c.lineWidth=5;for(const s of [-1,1])for(let i=0;i<2;i++){c.beginPath();c.arc(x,y,60+i*24,s>0?-0.5:Math.PI-0.5,s>0?0.5:Math.PI+0.5);c.stroke();}c.restore();}
const E=T=>salon(T),A=b=>AMB(b);const R=o=>Object.assign({env:E,amb:A},o);
const SCENES=[
sc2(R({hook:['ton taux de sucre','chutait brutalement ?'],g:'visage',at:['saurais',0.6],ex:'malade',tr:0.6,cam:{x:760,y:1060,z:1.0}})),
sc2(R({tr:0.6,ex:'malade',g:(x,y,U)=>({to:[x+0.6*U,y+1.2*U+Math.sin(TNOW*20)*0.04*U],hand:'open',ang:-0.4}),cam:'main',zoom:[0.4,1.4],tags:[['TU ES DIABÉTIQUE','sombre','saurais',0.2],['TU TREMBLES SOUDAIN','rouge','tremblements',1.4]]})),
sc2(R({tr:0.4,ex:'malade',g:(x,y,U)=>({to:[x+0.2*U,y+1.1*U],hand:'open',ang:-2.6}),bul:[['coeur','','palpitations','palpitations',0.4],['oeil','','vision floue','floue',1.4]],tags:[['ÇA PEUT ÊTRE UNE HYPOGLYCÉMIE','rouge','floue',2.0]]})),
sc2(R({k:t=>ease(seg(t,0.2,1.2))*0.55,g:'telDevant',tenir:{nom:'glucometre',s:0.006},ex:'concentre',cam:{x:760,y:1120,z:1.15},tags:[['ARRÊTE TON ACTIVITÉ','vert','arrete',0.3],['MESURE TA GLYCÉMIE','vert','mesure',1.6]]})),
sc2(R({k:0.55,g:'telDevant',tenir:{nom:'glucometre',s:0.006},gF:'poitrineF',tenirF:{nom:'planEcrit',s:0.0045},ex:'concentre',cam:{x:740,y:1060,z:1.25},big:['< 70 mg/dl',PAL.rouge,'seuil',1.2,92],tags:[['SOUS 70 MG/DL ?','rouge','seuil',1.2],['SUIS TON PROTOCOLE','vert','protocole',2.8]]})),
sc2(R({k:0.55,g:(x,y,U)=>({to:[x+0.25*U,y-0.2*U],hand:'grip',ang:-2.2}),at:['sucre',2.8],tenir:{nom:'sucre',s:0.004},ex:'concentre',cam:{x:740,y:1060,z:1.25},big:['15 g',PAL.vert,'quinze',2.4,110],tags:[['CONSCIENT ET TU AVALES BIEN ?','sombre','conscient',0.6],['15 G DE SUCRE RAPIDE','vert','quinze',2.4]]})),
sc2(R({k:0.55,ex:'calme',bul:[['minuterie','oui','15 minutes','repose',0.6],['glucometre','oui','nouvelle mesure','mesure',2.4]],tags:[['REPOSE-TOI 15 MINUTES','vert','repose',0.6],['PUIS MESURE À NOUVEAU','vert','mesure',2.4]]})),
sc2(R({k:0.55,g:(x,y,U)=>({to:[x+0.25*U,y-0.2*U],hand:'grip',ang:-2.2}),at:['renouvelle',1.6],tenir:{nom:'sucre',s:0.004},ex:'concentre',tags:[['TOUJOURS TROP BAS ?','rouge','saurais',0.3],['RENOUVELLE LE RESUCRAGE','vert','renouvelle',1.6]]})),
sc2(R({g:'tel',at:['appelle',3.6],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'peur',post:(b,T)=>{b.save();b.translate(1150,1500);b.scale(1.2,1.2);ICO.allonge(b);b.restore();},bul:[['sucre','non','rien par la bouche','rien',2.0]],big:['112',PAL.vert,'appelle',3.6,120],tags:[['IL PERD CONNAISSANCE ?','rouge','connaissance',0.6],['RIEN PAR LA BOUCHE, APPELLE LE 112','vert','appelle',3.4]]})),
sc2(R({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'hopital',T);return [B,b];},amb:b=>ambiance(b,[LAMPE(760,300,1.2)],'#a8b0b8'),g:'poitrine',gF:'poitrineF',tenir:{nom:'planEcrit',s:0.006},ex:'rassure',bul:[['medecin','oui','avec ton médecin','plan',1.0]],tags:[['PRÉPARE UN PLAN ADAPTÉ','vert','plan',1.0]]})),
sc2(R({k:0.55,g:'poitrine',tenir:{nom:'verre',s:0.0045},ex:'concentre',bul:[['verre','','jus de fruits','xjus',0.6],['sucre','','sucre en morceaux','xjus',1.8],['pilule','','comprimés de glucose','xjus',3.2]],tags:[['DU SUCRE RAPIDE','vert','xjus',0.4]]})),
sc2(R({k:0.55,g:(x,y,U)=>({to:[x+0.25*U,y-0.2*U],hand:'grip',ang:-2.2}),tenir:{nom:'beurre',s:0.004},ex:'rassure',bul:[['horloge','','repas encore loin ?','xcollation',1.0]],tags:[['GLYCÉMIE REMONTÉE ?','sombre','saurais',0.2],['PRENDS UNE COLLATION','vert','xcollation',1.0]]})),
sc2(R({g:'poitrine',tenir:{nom:'sucre',s:0.004},post:(b,T)=>heros2(b,T,1060,0,{who:PERSOS.femme,turn:0.5,look:-0.8,ex:EX2.calme}),ex:'parle',parle:true,cam:{x:840,y:1060,z:1.05},tags:[['DU SUCRE RAPIDE TOUJOURS SUR TOI','vert','xproches',0.2],['TES PROCHES CONNAISSENT LES SIGNES','vert','xproches',2.4]]})),
(c,t,d)=>fin(c,t,d,[['Tremblements, palpitations : arrête-toi',PAL.rouge],['Mesure, puis 15 g de sucre rapide',PAL.vert],['15 min, nouvelle mesure, ton protocole',PAL.vert],['Inconscient : rien en bouche, 112',PAL.rouge]]),
];
