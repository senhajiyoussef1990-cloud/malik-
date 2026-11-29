['usure','usés'].forEach(w=>RED_W.add(w));['vérifier','remplacer','clignotants','feux','entretien'].forEach(w=>GREEN_W.add(w));
function garage(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'atelier',T);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,300,1.2)],'#7a7a82');
function scene(b,T,k){grand(b,'moto',820,1420,3.4);role(b,'heros',380,1000,170,{lean:0.18*k,look:0.95,brow:0.4,near:{to:[380+1.0*170,1000+1.7*170],hand:'open',ang:0.6}});}
const SCENES=[
(c,t,d)=>{const [B,b]=garage(t);scene(b,t,ease(seg(t,0.3,1)));AMB(b);accroche(c,t,d,B,camAt(t,d,{x:700,y:1100,z:1.0},{x:720,y:1120,z:1.1}),['tes pneus de moto','étaient trop usés ?']);},
(c,t,d)=>{const [B,b]=garage(t);scene(b,t,1);AMB(b);show(c,B,camAt(t,d,{x:720,y:1120,z:1.1},{x:900,y:1350,z:1.5}));grade(c,t);tag(c,'AVANT UNE BALADE',T1,clamp((t-0.3)/0.3),'sombre',42);tag(c,'REGARDE L’ÉTAT DE TA MOTO',T2,clamp((t-C('etat',2.6))/0.3),'vert',40);},
(c,t,d)=>planche(c,t,t,[['pneuUse','',C('usure',0.4)-0.2,'usure des pneus']],{kicker:'À VÉRIFIER RÉGULIÈREMENT',y:820,s:1.8}),
(c,t,d)=>{planche(c,t,t,[['pneuUse','non',C('indicateurs',0.8)-0.2,'témoins atteints'],['pneu','oui',C('remplacer',2.6)-0.3,'remplace-les']],{kicker:'INDICATEURS D’USURE',y:860});},
(c,t,d)=>planche(c,t,t,[['pneu','oui',0.3,'roue avant'],['pneu','oui',C('avant',2.0),'roue arrière']],{kicker:'LES DEUX ROUES',y:860}),
(c,t,d)=>planche(c,t,t,[['clignotant','oui',C('clignotants',2.4)-0.3,'clignotants'],['phare','oui',C('feux',3.4)-0.3,'feux']],{kicker:'PROFITES-EN POUR CONTRÔLER',y:860}),
(c,t,d)=>planche(c,t,t,[['outil'in ICO?'outil':'moto','oui',C('entretien',0.6)-0.2,'entretien suivi']],{kicker:'POUR TA SÉCURITÉ',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Vérifie l’usure avant chaque balade',PAL.vert],['Témoins atteints : remplace',PAL.rouge],['Les deux roues, pas que l’avant',PAL.vert],['Clignotants et feux aussi',PAL.vert]]),
];
