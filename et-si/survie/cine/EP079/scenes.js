['malade','intoxication','confonds'].forEach(w=>RED_W.add(w));['médecin','antipoisons','espèces','quantité','symptômes','070','112'].forEach(w=>GREEN_W.add(w));
function cuisine(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'cuisine',T,{plaques:false});b.fillStyle='#7a5434';b.fillRect(820,1240,560,26);b.fillRect(850,1266,20,340);b.fillRect(1330,1266,20,340);b.save();b.translate(1090,1220);b.scale(1.3,1.3);ICO.assiette(b);b.restore();return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(735,500,1.1)],'#6a6a72');
function scene(b,T,k){role(b,'heros',520,1000,180,{lean:0.15*k,look:0.9,eye:lerp(0.8,0.5,k),brow:0.8*k,mouth:0.3*k,tilt:0.15*k,near:k>0.3?{to:[520+0.55*180,1000+1.3*180],hand:'open',ang:1.2}:{}});}
const SCENES=[
(c,t,d)=>{const [B,b]=cuisine(t);scene(b,t,ease(seg(t,0.4,1)));AMB(b);accroche(c,t,d,B,camAt(t,d,{x:780,y:1050,z:1.0},{x:780,y:1060,z:1.08}),['ton repas','de champignons sauvages','te rendait malade ?']);},
(c,t,d)=>{const [B,b]=cuisine(t);scene(b,t,1);AMB(b);show(c,B,camAt(t,d,{x:780,y:1060,z:1.08},{x:720,y:1150,z:1.35}));grade(c,t);tag(c,'APRÈS UNE CUEILLETTE',T1,clamp((t-C('cueillette',0.8))/0.3),'sombre',42);tag(c,'QUELQU’UN SE SENT MALADE',T2,clamp((t-C('malade',4.0))/0.3),'rouge',40);},
(c,t,d)=>planche(c,t,t,[['medecin','oui',C('medecin',2.8)-0.3,'médecin'],['antipoison','oui',C('antipoisons',3.8)-0.3,'Antipoisons']],{kicker:'CONTACTE IMMÉDIATEMENT',y:860}),
(c,t,d)=>{planche(c,t,t,[['champignon','',C('especes',1.4)-0.3,'espèces'],['balance','',C('quantite',2.4)-0.3,'quantité'],['adresses','',3.4,'lieu de récolte']],{kicker:'PRÉPARE CES INFOS',cols:3,s:0.95,y:880});},
(c,t,d)=>planche(c,t,t,[['horloge','',C('symptomes',0.6)-0.2,'symptômes, délai'],['voisins','',C('convives',4.2)-0.3,'autres convives']],{kicker:'INDIQUE AUSSI',y:860}),
(c,t,d)=>{planche(c,t,t,[['antipoison','oui',C('070',2.4)-0.3,'Antipoisons'],['secours','oui',C('urgence',4.2)-0.3,'danger vital']],{kicker:'EN BELGIQUE',y:860});c.save();c.font='900 56px M';c.textAlign='center';c.globalAlpha=clamp((t-C('070',2.4))/0.3);c.fillStyle=PAL.vert;c.fillText('070 245 245',W/2-225,1270);c.globalAlpha=clamp((t-C('urgence',4.2))/0.3);c.fillStyle=PAL.rouge;c.fillText('112',W/2+225,1270);c.restore();},
(c,t,d)=>{planche(c,t,t,[['loupe','non',C('identification',1.2)-0.3,'reconnaître ≠ diagnostiquer']],{kicker:'NE CONFONDS PAS',y:820,s:1.8});tag(c,'CETTE VIDÉO N’EST PAS UN GUIDE DE RECONNAISSANCE',1250,clamp((t-3.2)/0.3),'jaune',28);},
(c,t,d)=>fin(c,t,d,[['Malade après des champignons : appelle',PAL.rouge],['Centre Antipoisons : 070 245 245',PAL.vert],['Espèces, quantité, lieu, symptômes',PAL.vert],['Danger vital : 112',PAL.vert]]),
];
