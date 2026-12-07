CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['serpent','mord','capturer','garrot','compressif','coupe','aspirer','venin','glace'].forEach(w=>RED_W.add(w));
['écarte-toi','112','allongé','limite','retire','bijoux','reste','instructions'].forEach(w=>GREEN_W.add(w));
function sentier(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sentier',T);return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.6)'}],'#c8c8cc');
function serpent(b,x,y,s,T,mord=0){b.save();b.translate(x,y);b.scale(-s,s);b.rotate(-0.2*mord+Math.sin(T*3)*0.03);ICO.serpent(b);b.restore();}
function randonneur(b,T,x,y,u,k,o={}){return acteur(b,'heros',x,y,u,{lean:-0.12*k,look:o.look??0.95,tilt:0.2*k,ex:{eye:lerp(0.8,1,k),brow:0.9*k,mouth:0.5*k},near:o.near||{to:[x+0.9*u,y+0.4*u],hand:'open',ang:-0.8},far:{bend:-1},walk:o.walk},o.mirror?{mirror:true}:{});}
const E=T=>sentier(T),A=b=>JOUR(b);const R=o=>Object.assign({env:E,amb:A},o);
const VICT={...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]};
const cheville=(x,y,U)=>({to:[x+0.3*U,y+5.2*U],hand:'open',ang:1.5});
const SCENES=[
sc2(R({hook:['un serpent te mordait','pendant une randonnée ?'],k:t=>ease(seg(t,0.5,1.1))*0.4,g:cheville,at:['saurais',0.6],ex:'peur',tr:0.4,pre:(b,T)=>serpent(b,1000,1640,0.9,T,ease(seg(T,0.3,0.7))),cam:{x:760,y:1100,z:1.0}})),
sc2(R({k:0.4,g:cheville,ex:'douleur',tr:0.3,pre:(b,T)=>serpent(b,1000,1640,0.9,T,0),cam:'jambe',zoom:[0.6,1.8],cible:['jambe','mord',2.0,80],tags:[['SUR UN SENTIER EUROPÉEN','sombre','saurais',0.2],['UNE MORSURE À LA CHEVILLE','rouge','mord',2.0]]})),
sc2(R({walk:[700,420,0.2,2.0],mirror:true,ex:'inquiet',look:-1,pre:(b,T)=>serpent(b,1100,1640,0.9,T,0),cam:{x:760,y:1060,z:1.0},bul:[['serpent','non','ne le capture pas','capturer',1.8]],tags:[['ÉCARTE-TOI DE L’ANIMAL','vert','ecarte',0.3],['N’ESSAIE PAS DE LE CAPTURER','rouge','capturer',1.8]]})),
sc2(R({k:0.6,g:'tel',at:['appelle',2.4],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'inquiet',big:['112',PAL.vert,'appelle',2.4,120],tags:[['MÊME SI ÇA FAIT PEU MAL','sombre','faible',0.6],['APPELLE LE 112 IMMÉDIATEMENT','vert','appelle',2.4]]})),
sc2(R({k:1,ex:'calme',bul:[['allonge','oui','reste allongé','allonge',0.6]],tags:[['RESTE ALLONGÉ','vert','allonge',0.6],['LIMITE LES MOUVEMENTS DU MEMBRE','vert','limite',1.6]]})),
sc2(R({k:1,g:(x,y,U)=>({to:[x+0.6*U,y+1.2*U],hand:'open',ang:-0.4}),gF:(x,y,U)=>({to:[x+0.6*U+Math.sin(TNOW*4)*0.08*U,y+1.25*U],hand:'grip',ang:-0.1,bend:-1}),ex:'concentre',bul:[['bague','oui','bijoux retirés','bijoux',0.6]],tags:[['SI LA ZONE GONFLE','sombre','saurais',0.2],['RETIRE BIJOUX ET LIENS','vert','bijoux',0.6]]})),
sc2(R({k:1,g:'stop',at:['garrot',0.8],ex:'calme',bul:[['garrot','non','pas de garrot','garrot',0.8],['bande','non','pas de compression','compressif',2.0]],tags:[['JAMAIS','rouge','garrot',0.6]]})),
sc2(R({k:1,g:'stop',at:['coupe',0.4],ex:'calme',bul:[['couteau','non','ne coupe pas','coupe',0.4],['aspirer','non','n’aspire pas','aspirer',2.0]],tags:[['PAS DE GESTES DE FILM','rouge','coupe',0.4]]})),
sc2(R({k:1,g:'stop',at:['glace',1.0],ex:'calme',bul:[['glace','non','pas de glace','glace',1.0]],tags:[['PAS DE GLACE SUR LA MORSURE','rouge','glace',1.0]]})),
sc2(R({x:900,k:0.8,turn:0.7,look:-0.9,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},gF:(x,y,U)=>({to:[600,1300],hand:'open',ang:2.8,bend:-1}),ex:'calme',pre:(b,T)=>heros2(b,T,500,1,{who:VICT,U:130,turn:0.6,look:0.6,ex:EX2.inquiet}),cam:{x:700,y:1150,z:1.05},tags:[['RESTE AVEC LA VICTIME','vert','reste',0.2],['SUIS LES SECOURS JUSQU’À LEUR ARRIVÉE','vert','instructions',2.2]]})),
sc2(R({k:0.6,g:'telDevant',tenir:{nom:'smartphone',s:0.006,ang:-0.2},ex:'concentre',look:1,pre:(b,T)=>serpent(b,1250,1640,0.7,T,0),bul:[['horloge','oui','heure de la morsure','xheure',0.6],['serpent','oui','son aspect, de loin','xheure',2.0]],tags:[['NOTE L’HEURE ET L’ASPECT DU SERPENT','vert','xheure',0.4],['SANS T’EN APPROCHER','jaune','xheure',2.4]]})),
sc2(R({x:900,k:0.8,turn:0.7,look:-0.9,g:'stop',at:['xalcool',0.6],ex:'calme',pre:(b,T)=>heros2(b,T,500,1,{who:VICT,U:130,turn:0.6,look:0.6,ex:EX2.inquiet}),cam:{x:700,y:1150,z:1.05},bul:[['alcool','non','pas d’alcool','xalcool',0.6],['pilule','non','pas de médicament','xalcool',1.6]],tags:[['NI ALCOOL NI MÉDICAMENT','rouge','xalcool',0.6],['SANS L’AVIS DES SECOURS','jaune','xalcool',2.2]]})),
sc2(R({x:900,k:0.8,turn:0.7,look:-0.9,gF:(x,y,U)=>({to:[600,1250],hand:'open',ang:2.8,bend:-1}),ex:'rassure',parle:true,pre:(b,T)=>heros2(b,T,500,1,{who:VICT,U:130,turn:0.6,look:0.6,ex:EX2.calme}),cam:{x:700,y:1150,z:1.05},tags:[['RASSURE LA VICTIME','vert','xrassure',0.4],['AIDE-LA À RESTER CALME ET IMMOBILE','vert','xrassure',1.6]]})),
sc2(R({walk:[480,760,0.3,3.0],ex:'rassure',look:0.4,bul:[['bottes','oui','chaussures montantes','xchaussures',0.8],['yeux','oui','regarde où tu poses','xchaussures',2.4]],tags:[['EN RANDONNÉE','sombre','xchaussures',0.2],['CHAUSSURES MONTANTES, REGARDE OÙ TU MARCHES','vert','xchaussures',1.4,30]]})),
(c,t,d)=>fin(c,t,d,[['Écarte-toi, ne capture pas le serpent',PAL.vert],['112 même si ça fait peu mal',PAL.vert],['Allongé, membre immobile, bijoux retirés',PAL.vert],['Ni garrot, ni coupure, ni aspiration, ni glace',PAL.rouge]]),
];
