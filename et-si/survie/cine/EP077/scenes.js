['inquiétant','prétend','bancaires'].forEach(w=>RED_W.add(w));['BE-Alert','1789','gratuite','officiels','commune','adresses'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:true});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(700,300,1.0)],'#6a6e7a');
function scene(b,T,k){role(b,'heros',560,1000,180,{look:0.9,eye:1,brow:0.7*k,mouth:0.2,near:{to:[560+0.9*180,1000+0.4*180],hand:'grip'},after:tenir('meteoAlerte',0.0065)});}
const SCENES=[
(c,t,d)=>{const [B,b]=salon(t);const k=ease(seg(t,0.3,1));scene(b,t,k);AMB(b);accroche(c,t,d,B,camAt(t,d,{x:760,y:1000,z:1.05},{x:760,y:1010,z:1.12}),['tu recevais','une fausse alerte','d’urgence ?']);},
(c,t,d)=>{const [B,b]=salon(t);scene(b,t,1);AMB(b);show(c,B,camAt(t,d,{x:760,y:1010,z:1.12},{x:860,y:1100,z:1.5}));grade(c,t);tag(c,'UN MESSAGE INQUIÉTANT',T1,clamp((t-C('message',1.0))/0.3),'rouge',42);tag(c,'EST-CE UNE VRAIE ALERTE ?',T2,clamp((t-C('bealert',5.4))/0.3),'jaune',40);},
(c,t,d)=>{planche(c,t,t,[['beAlert','oui',C('nom',1.6)-0.3,'commence par « BE-Alert »']],{kicker:'UNE VRAIE ALERTE',y:820,s:1.8});c.save();c.font='900 52px M';c.textAlign='center';c.fillStyle=PAL.vert;c.globalAlpha=clamp((t-C('1789',4.2))/0.3);c.fillText('1789 · 0477 77 77 55',W/2,1270);c.restore();},
(c,t,d)=>planche(c,t,t,[['gratuit','oui',C('gratuite',1.0)-0.3,'gratuite'],['carteBancaire','non',C('bancaires',3.6)-0.3,'pas de banque']],{kicker:'UNE ALERTE AUTHENTIQUE',y:860}),
(c,t,d)=>planche(c,t,t,[['commune','oui',C('commune',2.4)-0.3,'canaux de ta commune']],{kicker:'VÉRIFIE AUSSI',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['adresses','oui',C('adresses',1.6)-0.3,'plusieurs adresses']],{kicker:'INSCRIS-TOI AVANT',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Vraie alerte : commence par « BE-Alert »',PAL.vert],['Numéros : 1789 et 0477 77 77 55',PAL.vert],['Gratuite, jamais de données bancaires',PAL.rouge],['Vérifie sur les canaux de ta commune',PAL.vert]]),
];
