CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['brûlure','douleur','démangeaisons','frictionner','gratter','alcool','graves','respirer','morte','nombreuses'].forEach(w=>RED_W.add(w));
['reviens','rivage','rince','mer','secours','observe','112','renonce'].forEach(w=>GREEN_W.add(w));
function mer(T){const B=buf('w',WB,H),b=B.getContext('2d');plage(b,T,{});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.6)'}],'#c8c8cc');
const BAIN={...PERSOS.heros,shirt:[40,150,190],shirtD:[20,90,120]};
function nageur(b,T,x,y,u,k,o={}){const P=[x+0.75*u,y+0.7*u];acteur(b,BAIN,x,y,u,{lean:0.05,look:0.9,tilt:0.15*k,ex:{eye:lerp(0.8,1,k),brow:0.9*k,mouth:0.5*k},near:{to:[P[0]+0.2*u,P[1]+0.1*u],hand:'open',ang:-0.4},far:{to:P,hand:'grip',bend:-1},walk:o.walk});return P;}
function meduses(c,T,a){if(a<=0)return;c.save();c.globalAlpha=a;for(const [x,y,s] of [[300,1080,0.5],[900,1000,0.4],[1150,1110,0.45]]){c.save();c.translate(x+Math.sin(T+x)*14,y+Math.cos(T*1.3+x)*8);c.scale(s,s);ICO.meduse(c);c.restore();}c.restore();}
function brule(c,x,y,a,T){if(a<=0)return;for(let i=0;i<3;i++){const ph=(T*1.4+i/3)%1;c.strokeStyle=`rgba(229,57,53,${a*(1-ph)})`;c.lineWidth=6;c.beginPath();c.arc(x,y,20+ph*80,0,TAU);c.stroke();}}
const E=T=>mer(T),A=b=>JOUR(b);const R=o=>Object.assign({env:E,amb:A,who:BAIN},o);
const bras=(x,y,U)=>({to:[x+0.9*U,y+0.9*U],hand:'open',ang:-0.4}),tientB=(x,y,U)=>({to:[x+0.6*U,y+0.85*U],hand:'grip',ang:-0.2,bend:-1});
const SCENES=[
sc2(R({hook:['une méduse te piquait','pendant une baignade ?'],g:bras,gF:tientB,at:['saurais',0.5],ex:'douleur',tr:0.4,cam:{x:760,y:1060,z:1.0},over:(c,t,P)=>{meduses(c,t,1);if(P.main)brule(c,P.main[0],P.main[1],1,t);}})),
sc2(R({walk:[900,620,0.6,2.4],mirror:true,g:bras,gF:tientB,ex:'douleur',look:-1,cam:{x:760,y:1060,z:1.0},tags:[['UNE BRÛLURE SOUDAINE','rouge','brulure',0.6],['REVIENS VERS LE RIVAGE','vert','rivage',2.6]]})),
sc2(R({g:bras,gF:tientB,ex:'douleur',cam:'main',zoom:[0.3,1.3],cible:['main','filaments',1.0,80],tags:[['LES FILAMENTS D’UNE MÉDUSE','rouge','filaments',1.0],['DOULEUR VIVE, DÉMANGEAISONS','rouge','douleur',2.6]]})),
sc2(R({k:0.4,g:bras,gF:(x,y,U)=>({to:[x+0.9*U,y+0.85*U],hand:'grip',ang:-0.4,bend:-1}),tenirF:{nom:'eauMer',s:0.005},ex:'concentre',cam:'main',bul:[['piedBlesse','non','sans frictionner','frictionner',2.4]],tags:[['RINCE À L’EAU DE MER','vert','rince',0.6],['SANS FRICTIONNER','rouge','frictionner',2.4]]})),
sc2(R({x:520,g:bras,ex:'calme',pre:(b,T)=>heros2(b,T,1020,0,{who:{...PERSOS.ami,shirt:[220,40,40],shirtD:[150,20,20]},U:136,turn:0.6,look:-0.8,ex:EX2.calme,near:(x,y,U)=>({to:[620+0.9*140,1640-6.35*140+0.9*140],hand:'grip',ang:3.0})}),cam:{x:780,y:1060,z:1.05},bul:[['secours','oui','poste de secours','secours',1.0]],tags:[['DEMANDE AU POSTE DE SECOURS','vert','secours',1.0],['DE RETIRER LES FILAMENTS','vert','filaments',2.6]]})),
sc2(R({g:'stop',at:['gratter',0.6],gF:tientB,ex:'calme',bul:[['piedBlesse','non','ne gratte pas','gratter',0.6],['alcool','non','pas d’alcool','alcool',2.0]],tags:[['NE GRATTE PAS','rouge','gratter',0.6],['PAS D’ALCOOL','rouge','alcool',2.0]]})),
sc2(R({g:bras,gF:tientB,ex:'concentre',look:0.2,cam:'main',bul:[['loupe','oui','observe l’évolution','observe',0.4]],tags:[['OBSERVE LA RÉACTION','vert','observe',0.4],['CERTAINES ESPÈCES SONT DANGEREUSES','rouge','graves',2.6]]})),
sc2(R({g:'tel',at:['appelle',3.6],tenir:{nom:'smartphone',s:0.006,ang:-0.3},gF:(x,y,U)=>({to:[x-0.2*U,y+0.3*U],hand:'grip',ang:-0.8,bend:-1}),ex:'peur',tr:0.3,big:['112',PAL.vert,'appelle',3.6,120],tags:[['DU MAL À RESPIRER ?','rouge','respirer',0.6],['APPELLE LES SECOURS · 112 EN EUROPE','vert','appelle',3.6,32]]})),
sc2(R({g:'pointe',at:['morte',1.2],ex:'inquiet',look:1,pre:(b,T)=>{b.save();b.translate(1180,1600);b.scale(0.8,0.5);ICO.meduse(b);b.restore();},cam:{x:860,y:1100,z:1.05},croix:[1180,1600,'morte',1.6,90],tags:[['MÊME SUR LE SABLE','sombre','saurais',0.2],['UNE MÉDUSE MORTE PIQUE ENCORE','rouge','morte',1.2]]})),
sc2(R({g:'stop',at:['renonce',1.4],ex:'calme',over:(c,t)=>meduses(c,t,1),bul:[['nageur','non','pas de baignade','renonce',1.4]],tags:[['MÉDUSES NOMBREUSES ?','rouge','saurais',0.2],['RENONCE À LA BAIGNADE','vert','renonce',1.4]]})),
sc2(R({x:520,g:'menton',ex:'parle',parle:true,pre:(b,T)=>heros2(b,T,1020,0,{who:{...PERSOS.ami,shirt:[220,40,40],shirtD:[150,20,20]},U:136,turn:0.6,look:-0.8,ex:EX2.calme}),cam:{x:780,y:1060,z:1.05},bul:[['meduse','','des méduses aujourd’hui ?','xsauveteurs',1.4]],tags:[['PLAGE SURVEILLÉE ?','sombre','xsauveteurs',0.2],['DEMANDE AUX SAUVETEURS','vert','xsauveteurs',1.4]]})),
(c,t,d)=>fin(c,t,d,[['Sors de l’eau, rince à l’eau de mer',PAL.vert],['Poste de secours pour les filaments',PAL.vert],['Ni grattage, ni alcool',PAL.rouge],['Mal à respirer : 112',PAL.rouge]]),
];
