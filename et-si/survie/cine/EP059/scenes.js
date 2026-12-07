CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['refuse','collision'].forEach(w=>RED_W.add(w));
['ceinture','propre','dispositif','attachés','correctement'].forEach(w=>GREEN_W.add(w));
function interieur(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');b.fillStyle=lg(b,0,0,0,H,[[0,'#2a2e36'],[1,'#14161a']]);b.fillRect(0,0,WB,H);
  b.fillStyle='rgba(160,200,230,0.45)';b.beginPath();b.roundRect(200,420,1100,420,40);b.fill();b.fillStyle='#3a3c42';for(const x of [380,1100]){b.beginPath();b.roundRect(x-150,780,300,700,40);b.fill();}b.fillStyle='#2a2c30';b.fillRect(0,1450,WB,470);return [B,b];}
function passager(b,T,x,y,u,att,who='ami',o={}){acteur(b,who,x,y,u,{look:o.look??0.5,turn:0.7,ex:o.ex||{eye:0.8,brow:0,mouth:0.3},near:o.near||{to:[x+0.6*u,y+1.9*u],hand:'rest'},far:{bend:-1},legs:false});if(att){b.strokeStyle='#1a1a1a';b.lineWidth=0.22*u;b.lineCap='round';b.beginPath();b.moveTo(x-0.6*u,y+0.3*u);b.lineTo(x+0.6*u,y+2.0*u);b.stroke();b.fillStyle='#c8ccd2';b.fillRect(x+0.5*u,y+1.9*u,0.3*u,0.2*u);}}
const VICT2={...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]};function assis2(b,T,x,who,o={}){const U=190;const P=heros2(b,T,x,0,{U,sol:1450+4.6*U,ombre:false,who,look:o.look??0,leanF:o.lean||0,ex:o.parle?{...(o.ex||EX2.parle),mouth:0.3+0.25*Math.sin(T*9)}:o.ex,near:o.near,far:o.far});
  b.fillStyle='#2a2c30';b.fillRect(x-260,1450,520,470);if(o.att){b.strokeStyle='#15171b';b.lineWidth=28;b.lineCap='round';b.beginPath();b.moveTo(x+0.75*U,P.yNeck+0.1*U);b.lineTo(x-0.6*U,1440);b.stroke();}return P;}
const BRAS=(x,y,U)=>({to:[x-0.2*U,y+1.3*U],hand:'grip',ang:-0.3}),BRASF=(x,y,U)=>({to:[x+0.2*U,y+1.25*U],hand:'grip',ang:-0.3,bend:-1});
const I=(o)=>Object.assign({sans:true,x:760,yNeck:900,cam:{x:760,y:1150,z:1.0},env:T=>{const [B,b]=interieur(T);const p=typeof o.p==='function'?o.p(T):(o.p||{});
  assis2(b,T,380,HEROS2,{att:true,look:p.hLook??0.5,ex:p.hEx||EX2.calme,parle:p.hParle,near:p.hNear});
  assis2(b,T,1100,VICT2,{att:p.att,look:p.aLook??-0.4,ex:p.aEx||EX2.calme,parle:p.aParle,near:p.croise?BRAS:p.aNear,far:p.croise?BRASF:undefined,lean:p.lean});return [B,b];}},o);
const SCENES=[
sc2(I({hook:['un passager','refusait sa ceinture ?'],p:{croise:true,aEx:{eye:0.8,brow:-0.3,mouth:0.3},hEx:EX2.inquiet,hLook:0.7}})),
sc2(I({p:{croise:true,aParle:true,aEx:{eye:0.8,brow:-0.3,mouth:0.3},hEx:EX2.inquiet,hLook:0.7},cam:{x:1000,y:1150,z:1.2},tags:[['UN TRAJET TRÈS COURT…','sombre','saurais',0.3],['IL REFUSE DE S’ATTACHER','rouge','refuse',1.6]]})),
sc2(I({p:{croise:true,hParle:true,hEx:EX2.parle,hLook:0.7},bul:[['maison','','près de chez toi','collision',0.6],['choc','','collision possible','collision',1.4]],tags:[['MÊME À DEUX PAS DE CHEZ TOI','rouge','collision',0.6]]})),
sc2(I({p:{att:true,aEx:EX2.rassure},tags:[['UNE PLACE, UNE CEINTURE','vert','ceinture',2.0],['POUR CHAQUE OCCUPANT','vert','saurais',0.6]]})),
sc2(I({p:{att:true},bul:[['siegeEnfant','oui','dispositif adapté','enfants',0.8]],tags:[['POUR LES ENFANTS','sombre','enfants',0.4],['UN SIÈGE ADAPTÉ À LEUR TAILLE','vert','enfants',1.6]]})),
sc2(I({p:{croise:true,hLook:0.9,hNear:(x,y,U)=>({to:[x+1.9*U,y+0.8*U],hand:'point',ang:0})},bul:[['ceinture','oui','tous attachés','attaches',1.2]],tags:[['VÉRIFIE QUE TOUS SONT ATTACHÉS','vert','attaches',1.0],['AVANT DE DÉMARRER','vert','attaches',2.2]]})),
sc2(I({p:{croise:true,hParle:true,hEx:EX2.parle,hLook:0.7},bul:[['airbag','','airbag','airbag',0.8],['ceinture','oui','ceinture quand même','airbag',2.0]],tags:[['L’AIRBAG NE SUFFIT PAS','rouge','airbag',0.8]]})),
sc2(I({p:{croise:true,hEx:EX2.calme,hLook:0.7,hNear:(x,y,U)=>({to:[x+1.0*U,y+0.55*U],hand:'open',ang:-1.57})},tags:[['ON NE DÉMARRE PAS','rouge','trajet',0.8],['TANT QUE CHACUN N’EST PAS ATTACHÉ','vert','trajet',2.0]]})),
sc2(I({p:T=>({croise:false,lean:0.25*ease(seg(T,C('xprojete',1.2),C('xprojete',1.2)+0.3)),aEx:EX2.peur}),hud:(c,t)=>{},bul:[['choc','','projeté vers l’avant','xprojete',1.2]],tags:[['SANS CEINTURE À L’ARRIÈRE','rouge','xprojete',0.3],['IL PEUT BLESSER CEUX DEVANT','rouge','xprojete',2.6]]})),
sc2(I({p:{att:true,aEx:EX2.rassure},cam:{x:1050,y:1100,z:1.3},cible:[[1150,1080],'xepaule',0.6,110],tags:[['SUR L’ÉPAULE ET LE BASSIN','vert','xepaule',0.4],['JAMAIS SOUS LE BRAS NI DANS LE DOS','rouge','xepaule',2.2]]})),
sc2(I({p:{att:true},bul:[['siegeEnfant','non','pas sur les genoux','xgenoux',0.6]],tags:[['UN ENFANT SUR LES GENOUX ?','rouge','xgenoux',0.4],['JAMAIS','rouge','xgenoux',1.4]]})),
sc2(I({p:T=>({att:T>C('xregle',1.2)+2.6,croise:T<C('xregle',1.2)+2.0,hParle:true,hEx:EX2.parle,hLook:0.7,aEx:EX2.calme}),tags:[['RAPPELLE LA RÈGLE, CALMEMENT','vert','xregle',0.4],['PAS ATTACHÉ ? ON NE PART PAS','vert','xregle',2.2]]})),
(c,t,d)=>fin(c,t,d,[['Même un trajet court',PAL.rouge],['Une place, une ceinture chacun',PAL.vert],['Enfants : dispositif adapté',PAL.vert],['Tout le monde attaché avant de démarrer',PAL.vert]]),
];
