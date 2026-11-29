['dangereux','fumée','toxique'].forEach(w=>RED_W.add(w));['abri','bâtiment','ferme','arrête','centrale','messages'].forEach(w=>GREEN_W.add(w));
function quartier(T,k){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'jardin',T,{fleurs:false});fumee(b,1150,1050,1.5,T,'rgba(90,90,60,',1.8*k);assombrir(b,0.25*k,'60,60,30');return [B,b];}
function scene(b,T,k){role(b,'heros',520,1000,170,{look:0.95,eye:1,brow:0.6*k,mouth:0.3*k,near:{to:[520+0.9*170,1000+0.5*170],hand:'grip'},after:tenir('smartphone',0.006)});}
const SCENES=[
(c,t,d)=>{const k=ease(seg(t,0,d));const [B,b]=quartier(t,k);scene(b,t,k);accroche(c,t,d,B,camAt(t,d,{x:740,y:1100,z:1.0},{x:760,y:1110,z:1.08}),['un nuage de fumée','toxique approchait','de ton quartier ?']);},
(c,t,d)=>{const [B,b]=quartier(t,1);scene(b,t,1);show(c,B,camAt(t,d,{x:760,y:1110,z:1.08},{x:700,y:1200,z:1.3}));grade(c,t);tag(c,'DÉGAGEMENT DE FUMÉE DANGEREUX',T1,clamp((t-C('fumee',2.6))/0.3),'rouge',36);tag(c,'METS-TOI À L’ABRI',T2,clamp((t-C('abri',5.0))/0.3),'vert',42);},
(c,t,d)=>planche(c,t,t,[['batiment','oui',C('batiment',1.6)-0.3,'le plus proche']],{kicker:'REJOINS UN BÂTIMENT',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['fenetre','oui',C('fenetres',1.4)-0.3,'portes et fenêtres fermées']],{kicker:'BLOQUE L’AIR EXTÉRIEUR',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['ventilation','non',C('ventilation',0.8)-0.3,'ventilation coupée']],{kicker:'ARRÊTE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['pieceCentrale','oui',C('centrale',2.0)-0.3,'pièce centrale']],{kicker:'LOIN DES OUVERTURES',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['radio','oui',C('messages',0.8)-0.3,'messages officiels']],{kicker:'RESTE ATTENTIF',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Rejoins vite un bâtiment',PAL.vert],['Ferme portes et fenêtres',PAL.vert],['Coupe la ventilation',PAL.vert],['Attends les consignes pour sortir',PAL.vert]]),
];
