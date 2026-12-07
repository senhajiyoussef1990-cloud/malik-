CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['tard','suppose','intersections'].forEach(w=>RED_W.add(w));['contrastent','réfléchissants','anticipe'].forEach(w=>GREEN_W.add(w));
function route(T){const B=buf('w',WB,H),b=B.getContext('2d');autorouteCote(b,T,{});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
function scene(b,T,k){voiture(b,lerp(1250,1050,k),1500,0.9,'#3a7ad0',{flip:true});grand(b,'moto',lerp(150,420,k),1520,2.2);}
function casqueSur(b,P,fele){b.save();b.translate(P.x,P.yNeck-0.78*P.U);b.scale(0.0075*P.U,0.0075*P.U);b.beginPath();b.rect(-300,-300,600,280);b.clip();ICO[fele?'casqueFele':'casque'](b);b.restore();}
const MOT2={...PERSOS.heros,shirt:[40,40,46],shirtD:[20,20,24]};const VIS={...MOT2,shirt:[230,240,60],shirtD:[160,170,30]};
const R=o=>Object.assign({env:T=>{const [B,b]=route(T);grand(b,'moto',1080,1600,2.6);return [B,b];},amb:JOUR,x:560,who:MOT2,look:0.6,cam:{x:780,y:1150,z:1.05}},o);
const SC=o=>Object.assign({sans:true,x:760,yNeck:1200,env:T=>{const [B,b]=route(T);scene(b,T,ease(seg(T,0,4)));return [B,b];},amb:JOUR,cam:{x:760,y:1250,z:1.15}},o);
const SCENES=[
sc2(SC({hook:['un automobiliste','ne te voyait pas','à moto ?']})),
sc2(SC({tags:[['À L’APPROCHE D’UN CARREFOUR','sombre','carrefour',1.4],['UNE VOITURE VA TOURNER','rouge','tourner',3.2]]})),
sc2(R({g:'stop',at:['suppose',0.4],ex:'concentre',bul:[['angleMort','non','il ne t’a peut-être pas vu','suppose',0.6]],tags:[['NE SUPPOSE PAS','rouge','suppose',0.4],['QU’IL T’A REMARQUÉ','rouge','suppose',1.6]]})),
sc2(R({g:'pointe',ex:'inquiet',bul:[['carrefour','','intersections','intersections',1.6]],tags:[['LES DEUX-ROUES SONT VUS TARD','rouge','tard',1.0],['SURTOUT AUX INTERSECTIONS','rouge','intersections',1.6]]})),
sc2(R({who:VIS,g:'poitrine',ex:'rassure',bul:[['vetementClair','oui','couleurs contrastées','contrastent',0.8]],tags:[['DES VÊTEMENTS QUI CONTRASTENT','vert','contrastent',0.6]]})),
sc2(R({who:VIS,g:'poitrine',ex:'rassure',bul:[['reflechissant','oui','réfléchissants','reflechissants',0.6]],tags:[['DES ÉLÉMENTS RÉFLÉCHISSANTS','vert','reflechissants',0.6]]})),
sc2(R({g:'pointe',ex:'concentre',look:1,tags:[['ANTICIPE','vert','anticipe',0.2],['ILS NE T’ONT PEUT-ÊTRE PAS VU','rouge','anticipe',1.6]]})),
sc2(R({g:'pointe',ex:'calme',bul:[['phare','oui','feux allumés','xfeux',0.6]],tags:[['ALLUME TES FEUX','vert','xfeux',0.4],['MÊME EN PLEIN JOUR','vert','xfeux',1.2]]})),
sc2(R({g:'stop',at:['xangle',0.6],ex:'concentre',bul:[['angleMort','non','angle mort','xangle',0.6]],tags:[['ÉVITE LES ANGLES MORTS','rouge','xangle',0.4],['VOITURES ET CAMIONS','rouge','xangle',1.8]]})),
sc2(SC({bul:[['carrefour','','carrefour','xfreiner',0.6]],tags:[['À L’APPROCHE D’UN CARREFOUR','sombre','xfreiner',0.2],['RALENTIS, PRÊT À FREINER','vert','xfreiner',1.6]]})),
sc2(R({g:'pointe',ex:'concentre',bul:[['yeux','oui','visible dans ses rétros','xretroviseurs',1.4]],tags:[['PLACE-TOI POUR ÊTRE VU','vert','xretroviseurs',0.6],['DANS SES RÉTROVISEURS','vert','xretroviseurs',2.2]]})),
sc2(R({ex:'concentre',look:1,bul:[['yeux','oui','son regard','xregard',0.6]],tags:[['CHERCHE LE REGARD DES CONDUCTEURS','vert','xregard',0.4],['SANS SUPPOSER QU’ILS T’ONT VU','rouge','xregard',2.4]]})),
(c,t,d)=>fin(c,t,d,[['Ne suppose pas qu’on t’a vu',PAL.rouge],['Danger aux intersections',PAL.rouge],['Tenue contrastée et réfléchissante',PAL.vert],['Anticipe les erreurs des autres',PAL.vert]]),
];
