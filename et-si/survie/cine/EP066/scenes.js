['éclairs','orage','arbre','métalliques','foudre'].forEach(w=>RED_W.add(w));['alertes','bâtiment','sécurité','recommandations','attends','passé'].forEach(w=>GREEN_W.add(w));
function sentier(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sentier',T);assombrir(b,0.45);return [B,b];}
const ECL=[0.9,2.6,4.1];
function flashes(c,t){for(const e of ECL)flashEclair(c,t,e);}
function scene(b,T){role(b,'heros',640,1000,180,{look:0.95,eye:1,brow:0.6,mouth:0.3,turn:0.2});b.save();b.globalAlpha=ECL.some(e=>T-e>=0&&T-e<0.2)?1:0;_eclair(b,1150,500,2.2,'#f4f0ff');b.restore();}
const SCENES=[
(c,t,d)=>{const [B,b]=sentier(t);scene(b,t);accroche(c,t,d,B,camAt(t,d,{x:760,y:1000,z:1.0},{x:760,y:1020,z:1.1}),['un orage éclatait','pendant ta promenade ?']);flashes(c,t);},
(c,t,d)=>{const [B,b]=sentier(t);scene(b,t);show(c,B,camAt(t,d,{x:760,y:1020,z:1.1},{x:720,y:1100,z:1.35}));grade(c,t);flashes(c,t);tag(c,'DES ÉCLAIRS AU LOIN',T1,clamp((t-C('eclairs',0.8))/0.3),'rouge',42);tag(c,'ÇA PEUT ÉVOLUER VITE',T2,clamp((t-2.6)/0.3),'jaune',42);},
(c,t,d)=>planche(c,t,t,[['meteoAlerte','oui',C('alertes',1.4)-0.3,'alertes météo']],{kicker:'AVANT DE PARTIR',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['batiment','oui',C('batiment',0.8)-0.3,'abrite-toi dans un bâtiment']],{kicker:'PENDANT L’ORAGE',y:820,s:1.8}),
(c,t,d)=>{planche(c,t,t,[['arbreIco','non',C('arbre',1.4)-0.3,'jamais sous un arbre']],{kicker:'CONTRE LA FOUDRE',y:820,s:1.8});},
(c,t,d)=>planche(c,t,t,[['pylone','non',C('metalliques',1.4)-0.3,'loin du métal'],['meteoAlerte','oui',C('recommandations',3.0)-0.3,'consignes']],{kicker:'ÉLOIGNE-TOI',y:860}),
(c,t,d)=>planche(c,t,t,[['horloge','oui',C('passe',1.4)-0.3,'attends la fin du danger']],{kicker:'AVANT DE REPARTIR',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Consulte les alertes avant de partir',PAL.vert],['Abrite-toi dans un bâtiment',PAL.vert],['Jamais sous un arbre, loin du métal',PAL.rouge],['Attends que le danger soit passé',PAL.vert]]),
];
