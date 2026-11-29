['montée','exposés','menacée'].forEach(w=>RED_W.add(w));['limite','quitter','directives','bottes','112','consignes'].forEach(w=>GREEN_W.add(w));
function cote(T){const B=buf('w',WB,H),b=B.getContext('2d');plage(b,T,{gris:true});return [B,b];}
function scene(b,T,lv){grand(b,'maison',1150,1150,2.2);role(b,'heros',480,1000,170,{look:0.95,eye:1,brow:0.6,mouth:0.25,near:{to:[480+0.9*170,1000+0.5*170],hand:'grip'},after:tenir('meteoAlerte',0.006)});eauMonte(b,lerp(1750,1450,lv),T,'rgba(60,100,140,0.85)');}
const SCENES=[
(c,t,d)=>{const [B,b]=cote(t);scene(b,t,ease(seg(t,0,d)));accroche(c,t,d,B,camAt(t,d,{x:760,y:1100,z:1.0},{x:760,y:1110,z:1.08}),['une submersion marine','menaçait ta résidence','de vacances ?']);ventLignes(c,t,0.6);},
(c,t,d)=>{const [B,b]=cote(t);scene(b,t,1);show(c,B,camAt(t,d,{x:760,y:1110,z:1.08},{x:720,y:1200,z:1.3}));grade(c,t);ventLignes(c,t,0.6);tag(c,'PRÈS DE LA CÔTE',T1,clamp((t-C('cote',1.2))/0.3),'sombre',42);tag(c,'ALERTE : LES EAUX MONTENT',T2,clamp((t-C('alerte',2.4))/0.3),'rouge',40);},
(c,t,d)=>planche(c,t,t,[['route','non',C('deplacements',0.8)-0.3,'moins de trajets'],['vague','non',C('deplacements',0.8)+1.0,'zones exposées']],{kicker:'PENDANT L’ALERTE',y:860}),
(c,t,d)=>planche(c,t,t,[['evacuer','oui',C('quitter',2.0)-0.3,'respecte les directives']],{kicker:'ON TE DEMANDE DE PARTIR ?',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['vetementClair','oui',C('bottes',1.6)-1.0,'rechange'],['bottes','oui',C('bottes',1.6)-0.3,'bottes']],{kicker:'POUR LE DÉPART',y:860}),
(c,t,d)=>{planche(c,t,t,[['secours','oui',C('112',2.0)-0.3,'quelqu’un est menacé']],{kicker:'IMMÉDIATEMENT',y:820,s:1.8});tag(c,'APPELLE LE 112',1250,clamp((t-C('112',2.0))/0.3),'vert',46);},
(c,t,d)=>planche(c,t,t,[['robinet','',C('eau',2.4)-0.4,'suis les consignes locales']],{kicker:'APRÈS L’ÉVÉNEMENT',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Limite tes déplacements',PAL.vert],['Évite les endroits exposés',PAL.rouge],['Départ demandé : suis les directives',PAL.vert],['Personne menacée : 112',PAL.vert]]),
];
