CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['chute','chaussée','carrosserie'].forEach(w=>RED_W.add(w));['blouson','gants','pantalon','chaussures','airbag','protectrices'].forEach(w=>GREEN_W.add(w));
function route(T){const B=buf('w',WB,H),b=B.getContext('2d');autorouteCote(b,T,{});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
const TSHIRT={...PERSOS.heros,shirt:[90,140,190],shirtD:[50,80,120]};
function scene(b,T,k){grand(b,'moto',980,1380,3.2);role(b,TSHIRT,600,1000,170,{look:0.95,eye:lerp(0.8,1,k),brow:0.7*k,mouth:0.3*k,near:{to:[600+0.9*170,1000+1.1*170],hand:'open',ang:-0.6}});}
function casqueSur(b,P,fele){b.save();b.translate(P.x,P.yNeck-0.78*P.U);b.scale(0.0075*P.U,0.0075*P.U);b.beginPath();b.rect(-300,-300,600,280);b.clip();ICO[fele?'casqueFele':'casque'](b);b.restore();}
const MOT2={...PERSOS.heros,shirt:[40,40,46],shirtD:[20,20,24]};const VICT2={...PERSOS.ami,shirt:[70,120,180],shirtD:[34,64,108]};const R=o=>Object.assign({env:T=>{const [B,b]=route(T);grand(b,'moto',1080,1600,2.6);return [B,b];},amb:JOUR,x:560,who:TSHIRT,look:0.6,cam:{x:780,y:1150,z:1.05}},o);
const EQ=o=>R(Object.assign({who:MOT2},o));
const SCENES=[
sc2(R({hook:['tu tombais à moto','sans vêtements','de protection ?'],ex:'inquiet',g:'poitrine'})),
sc2(R({ex:'inquiet',g:'pointe',tags:[['AUCUNE CARROSSERIE','rouge','carrosserie',1.0],['TON CORPS FACE À LA CHAUSSÉE','rouge','chaussee',3.0]]})),
sc2(EQ({g:'poitrine',ex:'calme',bul:[['blouson','oui','une barrière','barriere',2.8]],tags:[['EN CAS DE CHUTE','sombre','chute',0.6],['DES VÊTEMENTS ADAPTÉS','vert','barriere',2.8]]})),
sc2(EQ({g:'poitrine',gF:'poitrineF',ex:'concentre',bul:[['blouson','oui','blouson','blouson',0.8],['gant','oui','gants','gants',2.0]],tags:[['UN BLOUSON DE PROTECTION','vert','blouson',0.8],['DES GANTS ADAPTÉS','vert','gants',2.0]]})),
sc2(EQ({g:'sol',k:0.3,ex:'concentre',bul:[['pantalon','oui','pantalon moto','pantalon',0.8]],tags:[['UN PANTALON CONÇU POUR LA MOTO','vert','pantalon',0.8]]})),
sc2(EQ({g:'sol',k:0.45,ex:'concentre',cam:{x:700,y:1350,z:1.3},bul:[['bottes','oui','chaussures protectrices','chaussures',0.6]],tags:[['DES CHAUSSURES PROTECTRICES','vert','chaussures',0.6]]})),
sc2(EQ({g:'poitrine',ex:'calme',bul:[['airbag','oui','airbag moto','airbag',1.6]],tags:[['PROTECTIONS SUPPLÉMENTAIRES','vert','saurais',0.4],['COMME UN AIRBAG MOTO','vert','airbag',1.6]]})),
sc2(EQ({g:'pointe',ex:'calme',bul:[['homologue','oui','équipement certifié','xcertifies',0.8]],tags:[['CHOISIS DES ÉQUIPEMENTS CERTIFIÉS','vert','xcertifies',0.6]]})),
sc2(EQ({g:(x,y,U)=>({to:[x-0.7*U,y+0.9*U],hand:'open',ang:-2.4}),ex:'concentre',bul:[['blouson','oui','coudes, épaules, dos','xcoudes',0.8],['pantalon','oui','genoux','xcoudes',2.4]],tags:[['AVEC DES PROTECTIONS','vert','xcoudes',0.6]]})),
sc2(EQ({g:(x,y,U)=>({to:[x+0.6*U+Math.sin(TNOW*3)*0.2*U,y+1.6*U],hand:'grip',ang:-0.4}),ex:'inquiet',bul:[['blouson','non','trop grand','xgrand',0.8]],tags:[['UN ÉQUIPEMENT TROP GRAND','rouge','xgrand',0.6],['IL PROTÈGE MOINS BIEN','rouge','xgrand',2.0]]})),
sc2(EQ({x:500,g:'pointe',ex:'rassure',post:(b,T,P)=>{const Q=heros2(b,T,820,0,{who:{...VICT2,shirt:[40,40,46],shirtD:[20,20,24]},mirror:true,look:-0.8,ex:EX2.calme});},bul:[['groupe','oui','passager protégé','xpassager',0.8]],tags:[['TON PASSAGER AUSSI','vert','xpassager',0.4],['MÊME NIVEAU DE PROTECTION','vert','xpassager',1.6]]})),
sc2(R({g:'stop',at:['xchaleur',1.0],ex:'calme',bul:[['soleil','','forte chaleur','xchaleur',0.6]],tags:[['MÊME PAR FORTE CHALEUR','rouge','xchaleur',0.6],['PAS DE TEE-SHIRT NI DE SHORT','rouge','xchaleur',2.0]]})),
(c,t,d)=>fin(c,t,d,[['Pas de carrosserie pour te protéger',PAL.rouge],['Blouson et gants de moto',PAL.vert],['Pantalon et chaussures de protection',PAL.vert],['Pense à l’airbag pour motard',PAL.vert]]),
];
