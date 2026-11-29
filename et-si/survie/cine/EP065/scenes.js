['vent','tempête','câbles','tombés'].forEach(w=>RED_W.add(w));['fixe','rentre','alertes','intérieur','ferme','1722.be','112'].forEach(w=>GREEN_W.add(w));
function jardin(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'jardin',T);return [B,b];}
function scene(b,T,k){const sw=Math.sin(T*3)*0.08*k;grand(b,'maison',1150,1050,2.6);b.save();b.translate(560,1500);b.rotate(sw*2+k*0.3);b.fillStyle='#e8e2d6';b.fillRect(-70,-90,140,16);b.fillRect(-70,-90,16,160);b.fillRect(54,-90,16,160);b.fillRect(-70,0,140,14);b.restore();role(b,'heros',430,1000,170,{lean:-0.1*k,look:0.95,eye:lerp(0.8,1,k),brow:0.7*k,mouth:0.3*k});assombrir(b,0.35*k);}
const SCENES=[
(c,t,d)=>{const [B,b]=jardin(t);const k=ease(seg(t,0.2,1));scene(b,t,k);accroche(c,t,d,B,camAt(t,d,{x:720,y:1100,z:1.0},{x:720,y:1120,z:1.08}),['une tempête','frappait ta maison ?']);ventLignes(c,t,k);},
(c,t,d)=>{const [B,b]=jardin(t);scene(b,t,1);show(c,B,camAt(t,d,{x:720,y:1120,z:1.08},{x:640,y:1250,z:1.3}));grade(c,t);ventLignes(c,t,1);tag(c,'LE VENT SE RENFORCE',T1,clamp((t-C('vent',0.3))/0.3),'rouge',42);tag(c,'RENTRE OU FIXE LES OBJETS',T2,clamp((t-C('fixe',4.4))/0.3),'vert',40);},
(c,t,d)=>planche(c,t,t,[['meteoAlerte','oui',C('alertes',0.8)-0.3,'alertes météo'],['chien','oui',C('animaux',2.6)-0.3,'animaux à l’abri']],{kicker:'AVANT LA TEMPÊTE',y:860}),
(c,t,d)=>planche(c,t,t,[['maison','oui',C('interieur',1.4)-0.3,'à l’intérieur'],['fenetre','oui',C('ferme',2.4)-0.3,'ferme tout']],{kicker:'PENDANT LA TEMPÊTE',y:860}),
(c,t,d)=>planche(c,t,t,[['arbreIco','non',C('arbres',1.6)-0.3,'pas d’arbres'],['route','non',C('routes',2.6)-0.3,'routes inondées']],{kicker:'SI TU DOIS SORTIR',y:860}),
(c,t,d)=>{planche(c,t,t,[['cable','non',C('cables',2.2)-0.3,'reste à distance']],{kicker:'APRÈS LE VENT',y:820,s:1.8});tag(c,'CÂBLES ÉLECTRIQUES TOMBÉS',1250,clamp((t-C('cables',2.2))/0.3),'rouge',40);},
(c,t,d)=>{planche(c,t,t,[['maison','oui',0.3,'non urgent'],['secours','oui',C('appelle',4.6)-0.3,'vie menacée']],{kicker:'EN BELGIQUE',y:860});c.save();c.font='900 64px M';c.textAlign='center';c.fillStyle=PAL.vert;c.globalAlpha=clamp((t-C('1722',1.4))/0.3);c.fillText('1722.be',W/2-225,1270);c.globalAlpha=clamp((t-C('appelle',4.6))/0.3);c.fillStyle=PAL.rouge;c.fillText('112',W/2+225,1270);c.restore();},
(c,t,d)=>fin(c,t,d,[['Avant : rentre ou fixe les objets',PAL.vert],['Pendant : reste à l’intérieur, ferme tout',PAL.vert],['Loin des arbres et des câbles tombés',PAL.rouge],['1722.be non urgent · 112 si vie menacée',PAL.vert]]),
];
