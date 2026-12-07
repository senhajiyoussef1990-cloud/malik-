CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['douleur','douloureuse','malaise','brûlure','graves'].forEach(w=>RED_W.add(w));
['aide','poste','chaude','désinfection','consulte','112','protège'].forEach(w=>GREEN_W.add(w));
function mer(T){const B=buf('w',WB,H),b=B.getContext('2d');plage(b,T,{});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.6)'}],'#c8c8cc');
const BAIN={...PERSOS.ami,shirt:[230,120,40],shirtD:[160,70,20]};
function pique(b,T,x,y,u,k,o={}){acteur(b,BAIN,x,y,u,{lean:0.18*k,look:0.95,tilt:0.25*k,ex:{eye:lerp(0.8,0.2,k),brow:0.95*k,mouth:0.6*k},near:k>0.4?{to:[x+0.5*u,y+2.6*u],hand:'open',ang:1.6}:{},far:{bend:-1},walk:o.walk});return [x+0.3*u,y+5.5*u];}
function aie(c,x,y,a,T){if(a<=0)return;for(let i=0;i<3;i++){const ph=(T*1.4+i/3)%1;c.strokeStyle=`rgba(229,57,53,${a*(1-ph)})`;c.lineWidth=7;c.beginPath();c.arc(x,y,24+ph*90,0,TAU);c.stroke();}}
function salon2(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});return [B,b];}const SAL=b=>ambiance(b,[LAMPE(700,300,1.1)],'#8a8e96');const auPied=(x,y,U)=>({to:[x+0.9*U,y+2.6*U],hand:'grip',ang:1.2}),auPiedF=(x,y,U)=>({to:[x+0.5*U,y+2.7*U],hand:'open',ang:1.4,bend:-1});const E=T=>mer(T);const R=o=>Object.assign({env:E,amb:JOUR},o);
const SAUV={...PERSOS.femme,shirt:[220,60,60],shirtD:[150,30,30]};
const aieP=(c,t,P,a=1)=>aie(c,P.x+0.6*P.U,1620,a,t);
const bassine=(b,P)=>{b.save();b.translate(P.x+1.2*P.U,1610);b.scale(0.55,0.55);ICO.bassine(b);b.restore();};
const SCENES=[
sc2(R({hook:['une vive','te piquait le pied ?'],k:0.55,g:auPied,gF:auPiedF,ex:'douleur',tr:0.4,over:(c,t,P)=>aieP(c,t,P),cam:{x:760,y:1100,z:1.0}})),
sc2(R({walk:[380,640,0.2,C('douleur',2.6)-0.3],k:t=>0.55*ease(seg(t,C('douleur',2.6)-0.3,C('douleur',2.6)+0.3)),g:auPied,gF:auPiedF,at:['douleur',2.6],ex:'peur',over:(c,t,P)=>aieP(c,t,P,clamp((t-C('douleur',2.6))/0.3)),tags:[['DANS L’EAU PEU PROFONDE','sombre','saurais',0.2],['UNE DOULEUR INTENSE','rouge','douleur',2.6]]})),
sc2(R({k:0.55,g:auPied,gF:auPiedF,ex:'douleur',cam:{x:720,y:1360,z:1.45},zoom:[0.2,1.2],bul:[['vive','','la vive','sable',1.2]],tags:[['CACHÉE DANS LE SABLE','rouge','sable',1.2],['PIQÛRE TRÈS DOULOUREUSE','rouge','douloureuse',3.0]]})),
sc2(R({k:0.3,g:'appel',at:['aide',3.2],ex:'malade',tr:0.15,post:(b,T)=>heros2(b,T,lerp(1500,1120,ease(seg(T,C('aide',3.2),C('aide',3.2)+1.5))),0,{who:SAUV,mirror:true,look:-0.8,walk:T>C('aide',3.2)&&T<C('aide',3.2)+1.5?T*1.6:null}),tags:[['RISQUE DE MALAISE','rouge','malaise',1.6],['DEMANDE DE L’AIDE','vert','aide',3.2]]})),
sc2(R({x:520,walk:[420,620,0.3,2.6],ex:'parle',parle:true,look:1,g:'pointe',post:(b,T)=>heros2(b,T,1060,0,{who:SAUV,mirror:true,look:-0.9,ex:EX2.rassure}),tags:[['REJOINS LE POSTE DE SECOURS','vert','poste',0.8],['EXPLIQUE CE QUI S’EST PASSÉ','vert','poste',2.4]]})),
sc2(R({k:0.7,g:(x,y,U)=>({to:[x+1.2*U,y+2.8*U],hand:'open',ang:1.4}),gF:auPiedF,ex:'calme',look:0.4,post:(b,T,P)=>bassine(b,P),bul:[['bassine','oui','eau chaude si possible','chaude',3.0]],tags:[['RECOMMANDATION CROIX-ROUGE','sombre','saurais',0.4],['LA ZONE DANS L’EAU CHAUDE','vert','chaude',3.0]]})),
sc2(R({k:0.7,g:(x,y,U)=>({to:[x+1.2*U,y+2.8*U],hand:'open',ang:1.4}),gF:auPiedF,ex:'concentre',look:0.4,post:(b,T,P)=>bassine(b,P),cam:{x:820,y:1300,z:1.3},bul:[['thermo','','pas trop chaude','temperature',0.6]],tags:[['ATTENTION À LA TEMPÉRATURE','jaune','temperature',0.6],['PAS DE BRÛLURE EN PLUS','rouge','brulure',2.4]]})),
sc2(R({k:0.6,g:(x,y,U)=>({to:[x+1.0*U,y+2.5*U],hand:'grip',ang:1.0}),gF:auPiedF,tenir:{nom:'antiseptique',s:0.004},ex:'concentre',look:0.3,tilt:0.15,cam:{x:720,y:1360,z:1.45},zoom:[0,1.0],bul:[['antiseptique','oui','désinfecte la plaie','desinfection',0.4]],tags:[['DÉSINFECTE LA PLAIE','vert','desinfection',0.4]]})),
sc2(R({g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,bul:[['medecin','oui','consulte vite','consulte',0.4]],big:['112',PAL.vert,'appelle',2.4,120],tags:[['CONSULTE RAPIDEMENT','vert','consulte',0.4],['SYMPTÔMES GRAVES : 112','rouge','appelle',2.4]]})),
sc2(R({g:'pointe',at:['protege',1.6],ex:'calme',look:0.6,post:(b,T,P)=>{for(const dx of [-0.35,0.35]){b.fillStyle='#2a6fd0';b.beginPath();b.roundRect(P.x+dx*P.U-0.32*P.U,1615,0.64*P.U,0.25*P.U,0.1*P.U);b.fill();}},bul:[['sandales','oui','protège tes pieds','protege',1.6]],tags:[['POUR RÉDUIRE LE RISQUE','sombre','saurais',0.2],['PROTÈGE TES PIEDS','vert','protege',1.6]]})),
sc2({env:salon2,amb:SAL,g:'poitrine',tenir:{nom:'documents',s:0.005},ex:'calme',look:0.4,tilt:0.1,bul:[['vaccin','oui','tétanos à jour','xtetanos',1.0]],tags:[['ET LE TÉTANOS ?','sombre','xtetanos',0.2],['VÉRIFIE TA VACCINATION','vert','xtetanos',1.2]]}),
sc2(R({walk:[380,980,0.3,5.0],ex:'calme',look:0.3,over:(c,t,P)=>{c.fillStyle='rgba(230,210,170,0.7)';for(let i=0;i<5;i++){const ph=(t*2+i/5)%1;c.beginPath();c.ellipse(P.x-40-ph*120,1625,30*(1-ph),8,0,0,TAU);c.fill();}},bul:[['vive','','elle s’éloigne','xtrainant',2.4]],tags:[['SUR LA PLAGE','sombre','saurais',0.2],['TRAÎNE LES PIEDS DANS LE SABLE','vert','xtrainant',1.0]]})),
(c,t,d)=>fin(c,t,d,[['Douleur intense : demande de l’aide',PAL.rouge],['Poste de secours, explique',PAL.vert],['Eau chaude sans te brûler, désinfecte',PAL.vert],['Consulte vite ; signes graves : 112',PAL.vert]]),
];
