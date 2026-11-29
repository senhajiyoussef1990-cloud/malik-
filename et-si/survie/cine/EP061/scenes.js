['chute','chaussée','carrosserie'].forEach(w=>RED_W.add(w));['blouson','gants','pantalon','chaussures','airbag','protectrices'].forEach(w=>GREEN_W.add(w));
function route(T){const B=buf('w',WB,H),b=B.getContext('2d');autorouteCote(b,T,{});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
const TSHIRT={...PERSOS.heros,shirt:[90,140,190],shirtD:[50,80,120]};
function scene(b,T,k){grand(b,'moto',980,1380,3.2);role(b,TSHIRT,600,1000,170,{look:0.95,eye:lerp(0.8,1,k),brow:0.7*k,mouth:0.3*k,near:{to:[600+0.9*170,1000+1.1*170],hand:'open',ang:-0.6}});}
const SCENES=[
(c,t,d)=>{const [B,b]=route(t);scene(b,t,ease(seg(t,0.3,1)));JOUR(b);accroche(c,t,d,B,camAt(t,d,{x:760,y:1060,z:1.0},{x:780,y:1080,z:1.1}),['tu tombais à moto','sans vêtements','de protection ?']);},
(c,t,d)=>{const [B,b]=route(t);scene(b,t,1);JOUR(b);show(c,B,camAt(t,d,{x:780,y:1100,z:1.1},{x:820,y:1200,z:1.4}));grade(c,t);tag(c,'AUCUNE CARROSSERIE',T1,clamp((t-C('carrosserie',1.0))/0.3),'rouge',42);tag(c,'TON CORPS FACE À LA CHAUSSÉE',T2,clamp((t-C('chaussee',3.0))/0.3),'rouge',38);},
(c,t,d)=>{planche(c,t,t,[['blouson','oui',C('barriere',2.8)-0.3,'une barrière']],{kicker:'EN CAS DE CHUTE',y:820,s:1.8});tag(c,'DES VÊTEMENTS ADAPTÉS',1250,clamp((t-1.6)/0.3),'vert',42);},
(c,t,d)=>planche(c,t,t,[['blouson','oui',C('blouson',1.2)-0.3,'blouson'],['gant','oui',C('gants',2.4)-0.3,'gants moto']],{kicker:'PRÉPARE',y:860}),
(c,t,d)=>planche(c,t,t,[['pantalon','oui',C('pantalon',1.4)-0.3,'pantalon de protection']],{kicker:'COMPLÈTE LA TENUE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['bottes','oui',C('chaussures',0.4)-0.2,'chaussures protectrices']],{kicker:'AUX PIEDS',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['airbag','oui',C('airbag',2.6)-0.3,'airbag moto']],{kicker:'PROTECTIONS SUPPLÉMENTAIRES',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Pas de carrosserie pour te protéger',PAL.rouge],['Blouson et gants de moto',PAL.vert],['Pantalon et chaussures de protection',PAL.vert],['Pense à l’airbag pour motard',PAL.vert]]),
];
