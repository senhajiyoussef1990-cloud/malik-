CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['accident','impact','violent','aspect'].forEach(w=>RED_W.add(w));
['remplacement','homologué','morphologie','ajustement','jugulaire','intégral','protection'].forEach(w=>GREEN_W.add(w));
function route(T){const B=buf('w',WB,H),b=B.getContext('2d');autorouteCote(b,T,{});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
const MOTARD={...PERSOS.heros,shirt:[40,40,46],shirtD:[20,20,24]};
function motard(b,T,x,y,u,o={}){const P=[x+0.95*u,y+0.9*u];acteur(b,MOTARD,x,y,u,{look:0.95,tilt:0.25,ex:{eye:0.8,brow:0.5,mouth:0.15},near:{to:P,hand:'grip',ang:-0.4},far:{to:[P[0]-0.1*u,P[1]+0.1*u],hand:'grip',bend:-1}},{after:f=>{f.save();f.translate(P[0]+0.25*u,P[1]-0.1*u);f.scale(0.008*u,0.008*u);ICO[o.fele?'casqueFele':'casque'](f);f.restore();}});}
function casqueSur(b,P,fele){b.save();b.translate(P.x,P.yNeck-0.78*P.U);b.scale(0.0075*P.U,0.0075*P.U);b.beginPath();b.rect(-300,-300,600,280);b.clip();ICO[fele?'casqueFele':'casque'](b);b.restore();}
const MOT2={...PERSOS.heros,shirt:[40,40,46],shirtD:[20,20,24]};const R=o=>Object.assign({env:T=>{const [B,b]=route(T);grand(b,'moto',1080,1600,2.6);return [B,b];},amb:JOUR,x:560,who:MOT2,look:0.6,cam:{x:780,y:1150,z:1.05}},o);
const TIENT=(fele)=>({g:'poitrine',tenir:{nom:fele?'casqueFele':'casque',s:0.007}});const PORTE=(b,T,P)=>casqueSur(b,P,false);
const SCENES=[
sc2(R({hook:['ton casque de moto','avait subi un choc violent ?'],...TIENT(true),ex:'inquiet'})),
sc2(R({...TIENT(true),ex:'concentre',tilt:0.12,cam:'main',zoom:[0.3,1.4],tags:[['APRÈS UN ACCIDENT','sombre','casque',0.6],['L’ASPECT NE SUFFIT PAS','rouge','aspect',3.0]]})),
sc2(R({...TIENT(true),ex:'calme',bul:[['casqueFele','non','après un impact','remplacement',0.8],['casque','oui','casque neuf','remplacement',1.8]],tags:[['APRÈS UN IMPACT VIOLENT','rouge','saurais',0.3],['REMPLACE-LE','vert','remplacement',1.8]]})),
sc2(R({...TIENT(false),ex:'concentre',bul:[['homologue','oui','homologué','homologue',1.0],['casque','oui','à ta taille','homologue',2.4]],tags:[['UN MODÈLE HOMOLOGUÉ','vert','homologue',1.0],['ADAPTÉ À TA MORPHOLOGIE','vert','homologue',2.4]]})),
sc2(R({post:PORTE,g:'menton',ex:'concentre',cam:{x:640,y:900,z:1.6},bul:[['jugulaire','oui','jugulaire fermée','jugulaire',1.2]],tags:[['VÉRIFIE L’AJUSTEMENT','vert','saurais',0.4],['FERME LA JUGULAIRE','vert','jugulaire',1.2]]})),
sc2(R({post:PORTE,ex:'calme',bul:[['casque','oui','intégral','integral',0.6]],tags:[['UN CASQUE INTÉGRAL','vert','integral',0.6],['PROTÈGE AUSSI LE BAS DU VISAGE','vert','integral',1.8]]})),
sc2(R({post:PORTE,g:'pointe',ex:'rassure',tags:[['LA PROTECTION COMMENCE','vert','saurais',0.3],['AVANT DE DÉMARRER','vert','moteur',1.6]]})),
sc2(R({...TIENT(false),ex:'inquiet',bul:[['casqueFele','','chute du casque','xchute',0.6]],tags:[['UNE CHUTE IMPORTANTE DU CASQUE','rouge','xchute',0.4],['DES DÉGÂTS INVISIBLES','rouge','xchute',2.4]]})),
sc2(R({g:'stop',at:['xoccasion',0.8],ex:'calme',bul:[['casque','non','d’occasion','xoccasion',0.8]],tags:[['ÉVITE L’OCCASION','rouge','xoccasion',0.6],['TU NE CONNAIS PAS SON HISTOIRE','rouge','xoccasion',2.0]]})),
sc2(R({...TIENT(false),ex:'concentre',bul:[['calendrier','oui','durée d’utilisation','xfabricant',1.2]],tags:[['RESPECTE LA DURÉE D’UTILISATION','vert','xfabricant',0.6],['INDIQUÉE PAR LE FABRICANT','vert','xfabricant',1.8]]})),
sc2(R({g:(x,y,U)=>({to:[x+0.6*U+Math.sin(TNOW*6)*0.15*U,y+1.1*U],hand:'grip',ang:-0.6}),gF:(x,y,U)=>({to:[x+0.2*U,y+1.3*U],hand:'grip',ang:-0.3,bend:-1}),tenir:{nom:'gant',s:0.004},ex:'concentre',tilt:0.1,post:(b,T,P)=>{b.save();b.translate(P.x+0.2*P.U,P.yNeck+1.25*P.U);b.scale(0.007*P.U,0.007*P.U);ICO.casque(b);b.restore();},bul:[['casque','oui','visière propre','xvisiere',0.8]],tags:[['GARDE LA VISIÈRE PROPRE','vert','xvisiere',0.6],['RAYÉE ? REMPLACE-LA','vert','xvisiere',2.0]]})),
(c,t,d)=>fin(c,t,d,[['Choc violent : casque à remplacer',PAL.rouge],['Même s’il a l’air intact',PAL.rouge],['Homologué, à ta taille',PAL.vert],['Jugulaire fermée avant de partir',PAL.vert]]),
];
