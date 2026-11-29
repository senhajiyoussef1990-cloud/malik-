['collés','tirer','brutalement','chaleur','brûler'].forEach(w=>RED_W.add(w));['trempage','tiède','vaisselle','avis','070'].forEach(w=>GREEN_W.add(w));
function atelier(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'atelier',T);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,300,1.2)],'#7a7a82');
function scene(b,T,k){const P=[520+0.8*180,1000+0.6*180];role(b,'heros',520,1000,180,{look:0.95,eye:lerp(0.8,1,k),brow:0.7*k,mouth:0.3*k,near:{to:P,hand:'grip',ang:-0.5},far:{to:[P[0]-0.1*180,P[1]+0.1*180],hand:'grip',bend:-1}});b.save();b.translate(P[0]+60,P[1]+120);b.scale(1.3,1.3);ICO.colle(b);b.restore();}
const SCENES=[
(c,t,d)=>{const [B,b]=atelier(t);scene(b,t,ease(seg(t,0.4,1)));AMB(b);accroche(c,t,d,B,camAt(t,d,{x:760,y:1000,z:1.05},{x:780,y:1010,z:1.12}),['tes doigts restaient','collés par une colle','instantanée ?']);},
(c,t,d)=>{const [B,b]=atelier(t);scene(b,t,1);AMB(b);show(c,B,camAt(t,d,{x:780,y:1010,z:1.12},{x:760,y:1120,z:1.5}));grade(c,t);tag(c,'DEUX DOIGTS COLLÉS',T1,clamp((t-C('bricolage',1.0))/0.3),'rouge',42);tag(c,'LE RÉFLEXE : TIRER',T2,clamp((t-C('tirer',4.4))/0.3),'rouge',42);},
(c,t,d)=>planche(c,t,t,[['doigtsColles','non',0.3,'ne tire pas'],['trempage','oui',C('trempage',5.0)-0.3,'eau tiède savonneuse']],{kicker:'NE LES ÉCARTE PAS BRUTALEMENT',y:860}),
(c,t,d)=>planche(c,t,t,[['medecin','oui',C('avis',0.6)-0.2,'avis spécialisé']],{kicker:'ÇA NE SE DÉCOLLE PAS ?',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['calendrier','',C('residus',0.6)-0.2,'résidus : quelques jours']],{kicker:'PAS DE PANIQUE',y:820,s:1.8}),
(c,t,d)=>{planche(c,t,t,[['coton','non',C('coton',1.8)-0.3,'colle + coton'],['flamme','',C('chaleur',3.0)-0.3,'brûlure']],{kicker:'ATTENTION',y:860});},
(c,t,d)=>{planche(c,t,t,[['antipoison','oui',C('070',3.0)-0.4,'Antipoisons']],{kicker:'EXPOSITION INQUIÉTANTE ?',y:820,s:1.8});c.save();c.font='900 72px M';c.textAlign='center';c.fillStyle=PAL.vert;c.globalAlpha=clamp((t-C('070',3.0))/0.3);c.fillText('070 245 245',W/2,1270);c.restore();},
(c,t,d)=>fin(c,t,d,[['Ne tire pas sur les doigts collés',PAL.rouge],['Trempe dans l’eau tiède savonneuse',PAL.vert],['Pas décollé : demande un avis',PAL.vert],['Colle + coton : risque de brûlure',PAL.rouge]]),
];
