['trembler','bloquer','câbles'].forEach(w=>RED_W.add(w));['arrêter','demeure','radio','attends','secours'].forEach(w=>GREEN_W.add(w));
excCouleur('ne sors pas','sors');
function route(T,o={}){return vueConducteur(T,{vitesse:o.v??1,mains:true,kmh:o.kmh});}
function secoue(t,a){const s=shake(t,a);return {x:W*0.7+s.x,y:H/2+s.y,z:1.0};}
const SCENES=[
(c,t,d)=>{const [B,b]=route(t,{v:1,kmh:70});accroche(c,t,d,B,secoue(t,16*ease(seg(t,0.4,0.9))),['un séisme','te surprenait','au volant ?']);},
(c,t,d)=>{const k=seg(t,1.6,d);const [B,b]=route(t,{v:1-k,kmh:Math.round(70*(1-k))});show(c,B,secoue(t,14*(1-k*0.7)));grade(c,t);tag(c,'LE SOL TREMBLE',T1,clamp((t-C('trembler',1.2))/0.3),'rouge',44);tag(c,'ARRÊTE-TOI SANS DANGER',T2,clamp((t-C('arreter',3.2))/0.3),'vert',42);},
(c,t,d)=>planche(c,t,t,[['secours','oui',C('circulation',1.6)-0.3,'laisse passer les secours']],{kicker:'NE BLOQUE PAS LA ROUTE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['voiture','oui',C('demeure',0.8)-0.3,'reste dans ta voiture']],{kicker:'UNE FOIS ARRÊTÉ',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['radio','oui',C('radio',2.0)-0.3,'infos officielles']],{kicker:'ÉCOUTE LA RADIO',y:820,s:1.8}),
(c,t,d)=>{planche(c,t,t,[['cable','non',C('cables',1.0)-0.3,'ne sors pas']],{kicker:'CÂBLES SUR LA VOITURE ?',y:820,s:1.8});},
(c,t,d)=>planche(c,t,t,[['secours','oui',C('secours',2.0)-0.3,'attends les secours']],{kicker:'DANS CETTE SITUATION',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Arrête-toi sans danger',PAL.vert],['Ne bloque pas la circulation',PAL.vert],['Reste dans le véhicule, écoute la radio',PAL.vert],['Câbles sur la voiture : ne sors pas',PAL.rouge]]),
];
