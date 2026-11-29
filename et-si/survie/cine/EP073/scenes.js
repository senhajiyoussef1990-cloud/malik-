['urgence','perturbe','risques'].forEach(w=>RED_W.add(w));['identifie','plan','kit','eau','nourriture','consignes','voisins'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:true});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(700,300,1.0)],'#6a6e7a');
function scene(b,T){role(b,'heros',560,1000,180,{look:0.9,eye:1,brow:0.5,mouth:0.2,near:{to:[560+0.9*180,1000+0.5*180],hand:'grip'},after:tenir('meteoAlerte',0.006)});}
const SCENES=[
(c,t,d)=>{const [B,b]=salon(t);scene(b,t);AMB(b);accroche(c,t,d,B,camAt(t,d,{x:760,y:1000,z:1.05},{x:760,y:1010,z:1.12}),['une urgence','t’obligeait à rester','chez toi ?']);},
(c,t,d)=>{const [B,b]=salon(t);scene(b,t);AMB(b);show(c,B,camAt(t,d,{x:760,y:1010,z:1.12},{x:740,y:1100,z:1.35}));grade(c,t);tag(c,'TON QUARTIER EST PERTURBÉ',T1,clamp((t-C('quartier',1.6))/0.3),'rouge',40);tag(c,'AS-TU PRÉPARÉ L’ESSENTIEL ?',T2,clamp((t-C('prepare',3.4))/0.3),'jaune',40);},
(c,t,d)=>planche(c,t,t,[['fissure','',C('risques',1.2)-0.3,'risques'],['radio','oui',C('canaux',3.4)-0.3,'infos officielles']],{kicker:'IDENTIFIE À L’AVANCE',y:860}),
(c,t,d)=>planche(c,t,t,[['planEcrit','oui',C('plan',1.0)-0.3,'plan d’urgence en famille']],{kicker:'ÉLABORE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['kitUrgence','oui',C('kit',1.0)-0.3,'kit d’urgence'],['eauVerre','oui',C('eau',2.4)-0.3,'eau, nourriture']],{kicker:'PRÉPARE',y:860}),
(c,t,d)=>planche(c,t,t,[['maison','oui',C('abri',1.8)-0.3,'mise à l’abri'],['evacuer','oui',C('evacuation',2.6)-0.3,'évacuation']],{kicker:'CONNAIS LES CONSIGNES',y:860}),
(c,t,d)=>planche(c,t,t,[['voisins','oui',C('voisins',2.0)-0.3,'proches et voisins']],{kicker:'PENSE AUSSI À EUX',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Connais les risques et les canaux officiels',PAL.vert],['Fais un plan d’urgence en famille',PAL.vert],['Kit : eau et nourriture',PAL.vert],['Pense aux voisins fragiles',PAL.vert]]),
];
