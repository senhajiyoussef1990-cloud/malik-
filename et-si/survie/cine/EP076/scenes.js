['évacué','danger','retarde'].forEach(w=>RED_W.add(w));['indications','éteints','fenêtres','instructions','retour'].forEach(w=>GREEN_W.add(w));
function couloir(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'couloir',T);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(700,300,1.0)],'#7a7e88');
function scene(b,T){role(b,'heros',560,1000,180,{look:0.95,eye:1,brow:0.5,mouth:0.2,near:{to:[560+0.9*180,1000+1.6*180],hand:'grip'},after:tenir('kitUrgence',0.0055)});}
const SCENES=[
(c,t,d)=>{const [B,b]=couloir(t);scene(b,t);AMB(b);accroche(c,t,d,B,camAt(t,d,{x:760,y:1000,z:1.05},{x:760,y:1010,z:1.12}),['les autorités','te demandaient','d’évacuer ton logement ?']);},
(c,t,d)=>{const [B,b]=couloir(t);scene(b,t);AMB(b);show(c,B,camAt(t,d,{x:760,y:1010,z:1.12},{x:760,y:1150,z:1.3}));grade(c,t);tag(c,'TON QUARTIER DOIT ÊTRE ÉVACUÉ',T1,clamp((t-C('evacue',2.0))/0.3),'rouge',36);tag(c,'TU AS LE TEMPS DE TE PRÉPARER',T2,clamp((t-C('temps',5.6))/0.3),'jaune',36);},
(c,t,d)=>planche(c,t,t,[['secours','oui',C('indications',0.6)-0.2,'suis les secours'],['ferRepasser','non',C('fer',4.4)-0.3,'appareils éteints']],{kicker:'SI C’EST POSSIBLE',y:860}),
(c,t,d)=>planche(c,t,t,[['frigo','oui',C('refrigerateur',0.6)-0.2,'frigo branché'],['fenetre','oui',C('fenetres',5.4)-0.3,'ferme tout']],{kicker:'SELON LE CENTRE DE CRISE',y:860}),
(c,t,d)=>{planche(c,t,t,[['evacuer','oui',C('retarde',0.6)-0.2,'pars sans attendre']],{kicker:'DANGER IMMÉDIAT ?',y:820,s:1.8});tag(c,'NE RETARDE JAMAIS TA SORTIE',1250,clamp((t-C('retarde',0.6))/0.3),'rouge',40);},
(c,t,d)=>planche(c,t,t,[['retour','non',C('revenir',1.0)-0.3,'attends l’autorisation']],{kicker:'UNE FOIS PARTI',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Suis les indications des secours',PAL.vert],['Si possible : appareils éteints, fenêtres fermées',PAL.vert],['Danger immédiat : pars sans attendre',PAL.rouge],['Ne reviens pas avant l’autorisation',PAL.rouge]]),
];
