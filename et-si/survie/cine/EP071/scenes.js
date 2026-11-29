['chaleur','chaud','intenses','soif'].forEach(w=>RED_W.add(w));['frais','bois','eau','légers','rafraîchis','ombragées','emporte'].forEach(w=>GREEN_W.add(w));
function chambre(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});return [B,b];}
const CHAUD=b=>ambiance(b,[{x:300,y:500,r:1500,c:'rgba(255,170,90,0.75)'}],'#b07a5a');
function scene(b,T,k){role(b,'heros',560,1000,180,{lean:0.05,look:0.9,eye:lerp(0.8,0.55,k),brow:0.6*k,mouth:0.35*k,tilt:0.1*k,near:{to:[560+0.8*180,1000-0.5*180+Math.sin(T*9)*20],hand:'open',ang:-1.2}});}
const SCENES=[
(c,t,d)=>{const [B,b]=chambre(t);const k=ease(seg(t,0.2,1));scene(b,t,k);CHAUD(b);const cam=camAt(t,d,{x:760,y:1000,z:1.05},{x:760,y:1010,z:1.12});accroche(c,t,d,B,cam,['une vague de chaleur','rendait ton logement','étouffant ?']);c.save();camXf(c,cam);sueur(c,560+0.75*180,1000-0.9*180,t,k);c.restore();},
(c,t,d)=>{const [B,b]=chambre(t);scene(b,t,1);CHAUD(b);const cam=camAt(t,d,{x:760,y:1010,z:1.12},{x:700,y:900,z:1.35});show(c,B,cam);grade(c,t);c.save();camXf(c,cam);sueur(c,560+0.75*180,1000-0.9*180,t,1);c.restore();tag(c,'LA CHALEUR DEVIENT INSUPPORTABLE',T1,clamp((t-C('chaleur',0.4))/0.3),'rouge',36);tag(c,'CHERCHE UN LIEU PLUS FRAIS',T2,clamp((t-C('frais',4.4))/0.3),'vert',40);},
(c,t,d)=>planche(c,t,t,[['eauVerre','oui',C('bois',0.3)-0.1,'bois régulièrement']],{kicker:'SANS ATTENDRE LA SOIF',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['soleil','non',C('intenses',1.6)-0.3,'pas d’effort aux heures chaudes']],{kicker:'ÉVITE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['vetementClair','oui',C('legers',1.0)-0.3,'vêtements légers'],['frais','oui',C('cou',3.6)-0.3,'front et cou']],{kicker:'RAFRAÎCHIS-TOI',y:860}),
(c,t,d)=>planche(c,t,t,[['ombre','oui',C('ombragees',1.6)-0.3,'zones à l’ombre']],{kicker:'SI TU DOIS SORTIR',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['eauVerre','oui',C('emporte',0.2)-0.1,'emporte de l’eau']],{kicker:'LONG DÉPLACEMENT',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Trop chaud chez toi : va au frais',PAL.vert],['Bois sans attendre la soif',PAL.vert],['Pas d’effort aux heures chaudes',PAL.rouge],['Vêtements légers, ombre, eau',PAL.vert]]),
];
