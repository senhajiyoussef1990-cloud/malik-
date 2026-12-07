CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['fatigue','manquer','sèches','vertiges','rares','confus','faible','grave','inconsciente'].forEach(w=>RED_W.add(w));
['repose-toi','frais','rafraîchis','linge','hydrate-toi','bouillon','112','vigilant'].forEach(w=>GREEN_W.add(w));
function sentier(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sentier',T);b.save();b.translate(1280,200);b.scale(1.2,1.2);ICO.soleil(b);b.restore();return [B,b];}
const JOUR=b=>ambiance(b,[{x:1280,y:200,r:2000,c:'rgba(255,230,170,0.7)'}],'#d4d0c8');
function epuise(b,T,x,y,u,k,o={}){return acteur(b,'heros',x,y,u,{lean:0.14*k,look:0.7,tilt:0.2*k,ex:{eye:lerp(0.8,0.35,k),brow:0.6*k,mouth:0.3*k},near:o.near||{to:[x+0.85*u,y-0.75*u],hand:'open',ang:-2.8},far:{bend:-1},walk:o.walk});}
function sueur(c,x,y,a,T){if(a<=0)return;c.save();c.globalAlpha=a;for(let i=0;i<3;i++){const ph=(T*0.7+i/3)%1;c.fillStyle='rgba(140,200,255,0.9)';c.beginPath();c.arc(x+i*26,y+ph*60,7,0,TAU);c.fill();}c.restore();}
function parasol(b,x,y,s){b.save();b.translate(x,y);b.scale(s,s);ICO.ombre(b);b.restore();}
const E=T=>sentier(T),A=b=>JOUR(b);const R=o=>Object.assign({env:E,amb:A},o);
const SCENES=[
sc2(R({hook:['tu te déshydratais','gravement ?'],g:(x,y,U)=>({to:[x+0.1*U,y-1.0*U],hand:'open',ang:-2.4}),at:['saurais',0.5],ex:'malade',tilt:0.12,cam:{x:760,y:1060,z:1.0},over:(c,t,P)=>sueur(c,P.x+60,P.yNeck-120,1,t)})),
sc2(R({walk:[500,640,0.2,1.8],ex:'malade',tilt:0.1,tags:[['APRÈS DES EFFORTS PROLONGÉS','sombre','saurais',0.2],['UNE FATIGUE INHABITUELLE','rouge','fatigue',2.0]]})),
sc2(R({ex:'malade',bul:[['goutte','','manque d’eau','eau',0.6],['sro','','et de sels minéraux','sels',1.8]],tags:[['TON CORPS MANQUE D’EAU','rouge','eau',0.6]]})),
sc2(R({ex:'malade',g:(x,y,U)=>({to:[x+0.1*U,y-1.0*U],hand:'open',ang:-2.4}),bul:[['levresSeches','','lèvres sèches','levres',0.4],['vertige','','vertiges','vertiges',1.4],['goutte','','urines rares','urines',2.6]],tags:[['SOIS ATTENTIF À CES SIGNES','rouge','levres',0.3]]})),
sc2(R({pre:(b,T)=>parasol(b,1150,1050,1),k:0.55,x:900,ex:'calme',cam:{x:860,y:1150,z:1.1},bul:[['ombre','oui','endroit frais','frais',1.4]],tags:[['SYMPTÔMES MODÉRÉS ?','sombre','saurais',0.2],['REPOSE-TOI AU FRAIS','vert','frais',1.4]]})),
sc2(R({pre:(b,T)=>parasol(b,1150,1050,1),k:0.55,x:900,g:(x,y,U)=>({to:[x+0.3*U,y-0.4*U+Math.sin(TNOW*3)*0.1*U],hand:'grip',ang:-2.2}),tenir:{nom:'linge',s:0.0045},ex:'rassure',cam:{x:860,y:1100,z:1.2},tags:[['RAFRAÎCHIS TA PEAU','vert','linge',0.6],['AVEC UN LINGE HUMIDE','vert','linge',1.4]]})),
sc2(R({pre:(b,T)=>parasol(b,1150,1050,1),k:0.55,x:900,g:(x,y,U)=>({to:[x+0.25*U,y-0.2*U],hand:'grip',ang:-2.2}),tenir:{nom:'bouillon',s:0.0045},ex:'calme',cam:{x:860,y:1100,z:1.2},bul:[['bouillon','oui','bouillon salé','bouillon',3.0]],tags:[['TU BOIS NORMALEMENT ?','sombre','saurais',0.2],['HYDRATE-TOI RÉGULIÈREMENT','vert','bouillon',1.6]]})),
sc2(R({k:0.6,ex:{eye:0.3,brow:0.6,mouth:0.3},tilt:0.25,tr:0.2,bul:[['confusion','','confus','confus',0.6],['vertige','','très faible','faible',1.6]],tags:[['CONFUS OU TRÈS FAIBLE ?','rouge','confus',0.6],['ÇA PEUT ÊTRE GRAVE','rouge','faible',1.8]]})),
sc2(R({g:'tel',at:['appelle',0.4],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'inquiet',post:(b,T)=>{b.save();b.translate(1150,1500);b.scale(1.2,1.2);ICO.allonge(b);b.restore();},big:['112',PAL.vert,'appelle',0.6,120],bul:[['gorgee','non','pas à boire si inconscient','inconsciente',3.0]],tags:[['SIGNES GRAVES : 112','vert','appelle',0.4],['NE FORCE PAS À BOIRE','rouge','inconsciente',3.0]]})),
sc2(R({post:(b,T)=>{heros2(b,T,1060,0,{who:{...PERSOS.ami,hair:'#d8d8d8'},U:125,turn:0.5,look:-0.8,ex:EX2.calme});heros2(b,T,1300,0,{who:PERSOS.enfant,U:75,turn:0.5,look:-0.8,ex:EX2.calme});},g:'poitrine',tenir:{nom:'verre',s:0.0045},ex:'rassure',cam:{x:900,y:1080,z:1.0},tags:[['SOIS VIGILANT','vert','agees',0.2],['PERSONNES ÂGÉES, JEUNES ENFANTS','vert','agees',1.4]]})),
sc2(R({g:(x,y,U)=>({to:[x+0.25*U,y-0.2*U],hand:'grip',ang:-2.2}),tenir:{nom:'verre',s:0.0045},ex:'calme',bul:[['gorgee','oui','petites gorgées','xgorgees',0.6]],tags:[['BOIS PAR PETITES GORGÉES','vert','xgorgees',0.4],['PLUTÔT QUE TOUT D’UN COUP','jaune','xgorgees',1.8]]})),
sc2(R({g:'stop',at:['xalcool',0.4],ex:'calme',bul:[['verreBiere','non','pas d’alcool','xalcool',0.4]],tags:[['ÉVITE L’ALCOOL','rouge','xalcool',0.4],['IL ACCENTUE LA PERTE D’EAU','rouge','xalcool',1.4]]})),
sc2(R({walk:[500,700,0.2,2.4],tenirF:{nom:'eauVerre',s:0.0045},gF:'poitrineF',ex:'rassure',look:1,bul:[['eauVerre','oui','prévois de l’eau','xpauses',0.8],['ombre','oui','pauses à l’ombre','xpauses',2.0]],tags:[['EFFORT PAR FORTE CHALEUR','sombre','xpauses',0.2],['EAU ET PAUSES À L’OMBRE','vert','xpauses',1.6]]})),
(c,t,d)=>fin(c,t,d,[['Lèvres sèches, vertiges, urines rares',PAL.rouge],['Au frais, peau rafraîchie',PAL.vert],['Bois souvent, bouillon salé',PAL.vert],['Confus, très faible : 112',PAL.rouge]]),
];
