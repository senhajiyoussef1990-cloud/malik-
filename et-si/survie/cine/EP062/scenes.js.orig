['tard','suppose','intersections'].forEach(w=>RED_W.add(w));['contrastent','réfléchissants','anticipe'].forEach(w=>GREEN_W.add(w));
function route(T){const B=buf('w',WB,H),b=B.getContext('2d');autorouteCote(b,T,{});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
function scene(b,T,k){voiture(b,lerp(1250,1050,k),1500,0.9,'#3a7ad0',{flip:true});grand(b,'moto',lerp(150,420,k),1520,2.2);}
const SCENES=[
(c,t,d)=>{const [B,b]=route(t);scene(b,t,ease(seg(t,0,d)));JOUR(b);accroche(c,t,d,B,camAt(t,d,{x:760,y:1150,z:1.0},{x:760,y:1200,z:1.1}),['un automobiliste','ne te voyait pas','à moto ?']);},
(c,t,d)=>{const [B,b]=route(t);scene(b,t,ease(seg(t,0,d)));JOUR(b);show(c,B,camAt(t,d,{x:760,y:1200,z:1.1},{x:760,y:1300,z:1.35}));grade(c,t);tag(c,'À L’APPROCHE D’UN CARREFOUR',T1,clamp((t-C('carrefour',1.4))/0.3),'sombre',38);tag(c,'UNE VOITURE VA TOURNER',T2,clamp((t-C('tourner',3.2))/0.3),'rouge',40);},
(c,t,d)=>{planche(c,t,t,[['angleMort','non',0.3,'il ne t’a peut-être pas vu']],{kicker:'NE SUPPOSE PAS',y:820,s:1.8});},
(c,t,d)=>{planche(c,t,t,[['carrefour','',C('intersections',3.0)-0.4,'aux intersections']],{kicker:'DEUX-ROUES REPÉRÉS TROP TARD',y:820,s:1.8});},
(c,t,d)=>planche(c,t,t,[['vetementClair','oui',C('contrastent',2.0)-0.3,'tenue contrastée']],{kicker:'SOIS VISIBLE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['reflechissant','oui',C('reflechissants',0.8)-0.3,'éléments réfléchissants']],{kicker:'EN PLUS',y:820,s:1.8}),
(c,t,d)=>{planche(c,t,t,[['yeux','oui',C('anticipe',0.3)-0.1,'anticipe']],{kicker:'TOUJOURS',y:820,s:1.8});tag(c,'ILS NE T’ONT PEUT-ÊTRE PAS VU',1250,clamp((t-2.0)/0.3),'jaune',38);},
(c,t,d)=>fin(c,t,d,[['Ne suppose pas qu’on t’a vu',PAL.rouge],['Danger aux intersections',PAL.rouge],['Tenue contrastée et réfléchissante',PAL.vert],['Anticipe les erreurs des autres',PAL.vert]]),
];
