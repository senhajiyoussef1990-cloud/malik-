['nucléaire','spontanément','jamais','initiative'].forEach(w=>RED_W.add(w));['instructions','bâtiment','rester','ferme','arrête','annonces','iode'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(700,300,1.0)],'#7a7e88');
function scene(b,T,k){role(b,'heros',560,1000,180,{look:0.9,eye:lerp(0.8,1,k),brow:0.7*k,mouth:0.3*k,near:{to:[560+0.9*180,1000+0.4*180],hand:'grip'},after:tenir('beAlert',0.0065)});}
const SCENES=[
(c,t,d)=>{const [B,b]=salon(t);const k=ease(seg(t,0.3,1));scene(b,t,k);AMB(b);accroche(c,t,d,B,camAt(t,d,{x:760,y:1000,z:1.05},{x:760,y:1010,z:1.12}),['une alerte nucléaire','arrivait sur','ton téléphone ?']);},
(c,t,d)=>{const [B,b]=salon(t);scene(b,t,1);AMB(b);show(c,B,camAt(t,d,{x:760,y:1010,z:1.12},{x:860,y:1100,z:1.5}));grade(c,t);tag(c,'UNE ALERTE OFFICIELLE',T1,clamp((t-C('alerte',1.0))/0.3),'rouge',42);tag(c,'LIS D’ABORD LES INSTRUCTIONS',T2,clamp((t-C('instructions',6.0))/0.3),'vert',38);},
(c,t,d)=>planche(c,t,t,[['batiment','oui',C('batiment',1.6)-0.3,'reste à l’abri'],['voiture','non',C('voiture',4.6)-0.3,'pas en voiture']],{kicker:'LA PRIORITÉ',y:860}),
(c,t,d)=>planche(c,t,t,[['fenetre','oui',C('ouvertures',0.6)-0.2,'ferme tout'],['ventilation','non',2.0,'coupe la ventilation']],{kicker:'MISE À L’ABRI',y:860}),
(c,t,d)=>{planche(c,t,t,[['iode','non',C('jamais',4.0)-0.3,'jamais de ta propre initiative']],{kicker:'COMPRIMÉS D’IODE EN PHARMACIE',y:820,s:1.8});tag(c,'SEULEMENT SUR CONSIGNE',1250,clamp((t-C('jamais',4.0))/0.3),'rouge',42);},
(c,t,d)=>planche(c,t,t,[['radio','oui',C('annonces',1.0)-0.3,'annonces'],['carrefour','oui',3.6,'zones à risque']],{kicker:'SUIS ET PRÉPARE-TOI',y:860}),
(c,t,d)=>fin(c,t,d,[['Lis d’abord les instructions',PAL.vert],['Entre dans un bâtiment et restes-y',PAL.vert],['Ne pars pas en voiture spontanément',PAL.rouge],['Iode : jamais sans consigne',PAL.rouge]]),
];
