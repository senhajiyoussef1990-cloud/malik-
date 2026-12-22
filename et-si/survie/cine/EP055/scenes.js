CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['alcool','bu','altérer','pression'].forEach(w=>RED_W.add(w));
['monte','organise','boira','sobre','retour','préparation'].forEach(w=>GREEN_W.add(w));
excCouleur('Ne monte pas','monte');
function soiree(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'dehors',T);return [B,b];}
const NUIT=b=>ambiance(b,[{x:1220,y:700,r:900,c:'rgba(255,220,160,0.8)'},{x:600,y:900,r:1200,c:'rgba(160,180,230,0.35)'}],'#3a3e4a');
function ami(b,T,x,y,u,o={}){acteur(b,'ami',x,y,u,{lean:0.05+Math.sin(T*1.5)*0.03,look:0.9,ex:{eye:0.55,brow:0,mouth:0.4},near:o.near||{to:[x+1.0*u,y+0.3*u],hand:'grip',ang:-1.4},far:{bend:-1}},{after:o.cles?f=>{f.save();f.translate(x+1.1*u,y+0.2*u);f.scale(0.35,0.35);ICO.cles(f);f.restore();}:null});}
function toi(b,T,x,y,u,o={}){acteur(b,'heros',x,y,u,{look:1,ex:o.ex||{eye:0.9,brow:0.6,mouth:0.2},near:o.near||{},far:{bend:-1}},{mirror:true,after:o.after});}
function salon2(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});return [B,b];}const SAL=b=>ambiance(b,[LAMPE(700,300,1.1)],'#8a8e96');const VICT2={...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]};const SOB={...PERSOS.femme,shirt:[60,160,90],shirtD:[30,100,50]};
const AMI=(o={})=>(b,T)=>heros2(b,T,o.x??1060,0,{who:VICT2,mirror:true,look:-0.9,tilt:Math.sin(T*1.5)*0.08,ex:{eye:0.55,brow:0,mouth:o.parle?0.3+0.25*Math.sin(T*9):0.4},near:o.cles?(x,y,U)=>({to:[x-0.9*U,y+0.6*U],hand:'grip',ang:-1.4}):null,tenir:o.cles?{nom:'cles',s:0.0045}:null});
const R=o=>Object.assign({env:soiree,amb:NUIT,x:600,look:0.9,cam:{x:820,y:1100,z:1.05}},o);
const SCENES=[
sc2(R({hook:['ton conducteur','avait bu ?'],post:AMI({cles:true}),ex:'inquiet'})),
sc2(R({post:AMI({cles:true,parle:true}),ex:'inquiet',bul:[['verreBiere','','il a bu','alcool',2.6]],tags:[['IL PROPOSE DE TE RAMENER','sombre','saurais',0.3],['MAIS IL A CONSOMMÉ DE L’ALCOOL','rouge','alcool',2.6]]})),
sc2(R({post:AMI({cles:true}),ex:'inquiet',bul:[['alcool','','réflexes altérés','reflexes',1.6]],tags:[['MÊME EN PETITE QUANTITÉ','rouge','saurais',0.3],['RÉFLEXES ET COORDINATION ALTÉRÉS','rouge','reflexes',1.6]]})),
sc2(R({post:AMI({cles:true}),g:'stop',at:['monte',0.6],ex:'calme',bul:[['cles','non','je ne monte pas','monte',0.6],['taxi','oui','autre retour','monte',2.2]],tags:[['NE MONTE PAS DANS SA VOITURE','rouge','monte',0.6],['ORGANISE UN AUTRE RETOUR','vert','monte',2.2]]})),
sc2({env:salon2,amb:SAL,g:'telDevant',tenir:{nom:'smartphone',s:0.006,ang:-0.2},ex:'concentre',tilt:0.1,bul:[['sobre','oui','conducteur sobre','boira',1.6]],tags:[['AVANT LA SOIRÉE','sombre','saurais',0.2],['PRÉVOIS QUI NE BOIRA PAS','vert','boira',1.6]]}),
sc2(R({g:(x,y,U)=>({to:[x+1.5*U,y+0.9*U],hand:'grip',ang:-0.6}),at:['sobre',2.0],tenir:{nom:'cles',s:0.0045},ex:'calme',post:(b,T)=>heros2(b,T,1060,0,{who:SOB,mirror:true,look:-0.9,ex:EX2.rassure}),bul:[['sobre','oui','une personne sobre','sobre',2.0]],tags:[['TU AS BU TOI-MÊME ?','sombre','saurais',0.2],['LAISSE LE VOLANT','vert','sobre',2.0]]})),
sc2(R({g:'stop',at:['pression',1.0],ex:'calme',post:(b,T)=>{AMI({cles:true})(b,T);heros2(b,T,1300,0,{who:SOB,mirror:true,look:-0.9,ex:EX2.parle});},bul:[['groupe','non','pression du groupe','pression',1.0]],tags:[['LA PRESSION DU GROUPE','rouge','pression',0.8],['C’EST TOI QUI DÉCIDES','vert','pression',2.2]]})),
sc2(R({g:'telDevant',tenir:{nom:'smartphone',s:0.006,ang:-0.2},ex:'concentre',tilt:0.1,tags:[['LE TRAJET RETOUR','sombre','retour',0.6],['SE PRÉPARE AUSSI','vert','retour',1.6]]})),
sc2(R({post:AMI({}),g:'stop',at:['xcafe',0.6],ex:'calme',bul:[['cafe','non','café','xcafe',0.6],['douche','non','douche froide','xcafe',1.4]],tags:[['ÇA NE FAIT PAS BAISSER L’ALCOOL','rouge','xcafe',1.0]]})),
sc2(R({post:AMI({}),ex:'calme',g:'pointe',bul:[['sablier','oui','seul le temps','xtemps',0.4]],tags:[['SEUL LE TEMPS','vert','xtemps',0.4],['ÉLIMINE L’ALCOOL','vert','xtemps',1.4]]})),
sc2(R({post:AMI({}),g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,bul:[['taxi','oui','taxi, transports','xtaxi',0.8],['maison','oui','dormir sur place','xtaxi',2.6]],tags:[['D’AUTRES SOLUTIONS','vert','xtaxi',0.6]]})),
sc2(R({post:AMI({cles:true,x:980}),g:(x,y,U)=>({to:[x+1.75*U,y+0.75*U],hand:'open',ang:-0.3}),at:['xcles',1.4],ex:'rassure',parle:true,tags:[['IL INSISTE POUR CONDUIRE ?','rouge','xcles',0.3],['RÉCUPÈRE SES CLÉS, CALMEMENT','vert','xcles',1.6]]})),
(c,t,d)=>fin(c,t,d,[['Il a bu : ne monte pas',PAL.rouge],['Même un peu d’alcool altère les réflexes',PAL.rouge],['Prévois un conducteur sobre',PAL.vert],['Le retour se prépare avant la soirée',PAL.vert]]),
];
