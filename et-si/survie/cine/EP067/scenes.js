['monte','crue','dangereuses','contrebas'].forEach(w=>RED_W.add(w));['documents','hauteur','réduis','évacuation','instructions','recommandations'].forEach(w=>GREEN_W.add(w));
function quartier(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'jardin',T,{fleurs:false});assombrir(b,0.3,'40,50,70');return [B,b];}
function scene(b,T,lv){grand(b,'maison',1120,1080,2.6);role(b,'heros',420,1000,170,{look:0.95,eye:1,brow:0.6,mouth:0.25});eauMonte(b,lerp(1700,1380,lv),T);}
const SCENES=[
(c,t,d)=>{const [B,b]=quartier(t);scene(b,t,ease(seg(t,0,d)));accroche(c,t,d,B,camAt(t,d,{x:740,y:1120,z:1.0},{x:740,y:1140,z:1.08}),['une rivière débordait','près de chez toi ?']);pluieLignes(c,t,0.8);},
(c,t,d)=>{const [B,b]=quartier(t);scene(b,t,1);show(c,B,camAt(t,d,{x:740,y:1140,z:1.08},{x:760,y:1300,z:1.3}));grade(c,t);pluieLignes(c,t,0.8);tag(c,'LA RIVIÈRE MONTE',T1,clamp((t-C('riviere',0.3))/0.3),'rouge',42);tag(c,'LES QUARTIERS BAS EXPOSÉS',T2,clamp((t-C('contrebas',3.6))/0.3),'rouge',40);},
(c,t,d)=>planche(c,t,t,[['crue','',C('secteurs',1.2)-0.3,'zones exposées'],['documents','oui',C('documents',3.0)-0.3,'papiers en haut']],{kicker:'AVANT LA CRUE',y:860}),
(c,t,d)=>planche(c,t,t,[['route','non',C('deplacements',1.6)-0.3,'moins de trajets']],{kicker:'QUAND LES EAUX MONTENT',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['enHauteur','oui',C('precieux',2.0)-0.3,'objets à l’étage']],{kicker:'SI C’EST SANS DANGER',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['evacuer','oui',C('evacuation',1.6)-0.3,'suis les consignes']],{kicker:'ÉVACUATION ORDONNÉE ?',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['robinet','',C('robinet',2.4)-0.4,'eau du robinet ?']],{kicker:'APRÈS LA CRUE',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Avant : documents en hauteur',PAL.vert],['Eaux qui montent : limite tes trajets',PAL.rouge],['Évacuation : suis les autorités',PAL.vert],['Après : consignes sur l’eau du robinet',PAL.vert]]),
];
