CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['airbag','danger','doute','ignores'].forEach(w=>RED_W.add(w));
['désactiver','notices','vérifier','instructions'].forEach(w=>GREEN_W.add(w));
function allee(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'jardin',T,{fleurs:false});b.fillStyle='#8a8e94';b.fillRect(0,1500,WB,420);voiture(b,820,1460,1.1,'#3c8fd0',{});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
// habitacle vu de côté : siège passager, siège bébé dos à la route, tableau de bord
function interieur(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');b.fillStyle=lg(b,0,0,0,H,[[0,'#4a5260'],[1,'#22262e']]);b.fillRect(0,0,WB,H);
  b.fillStyle='rgba(160,200,230,0.5)';b.beginPath();b.moveTo(900,300);b.quadraticCurveTo(1300,380,1450,900);b.lineTo(1450,300);b.fill();b.fillStyle='#1a1c20';b.beginPath();b.moveTo(1000,900);b.lineTo(1512,820);b.lineTo(1512,1200);b.lineTo(1000,1150);b.fill();
  b.fillStyle='#3a3c42';b.beginPath();b.roundRect(300,700,180,700,40);b.fill();b.beginPath();b.roundRect(300,1300,620,170,40);b.fill();
  b.save();b.translate(660,1180);b.scale(-2.6,2.6);ICO.siegeBebe(b);b.restore();
  if(o.airbag){const k=o.airbag;b.save();b.globalAlpha=0.95;b.fillStyle='#f4f4f0';b.beginPath();b.ellipse(1020-120*k,1000,60+160*k,50+150*k,0,0,TAU);b.fill();b.restore();}
  if(o.off){b.save();b.translate(1150,760);b.scale(0.9,0.9);ICO.airbagOff(b);b.restore();}else{b.fillStyle='#e53935';b.font='900 40px M';b.textAlign='center';b.fillText('AIRBAG',1120,1000);}
  return [B,b];}
function salon2(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});return [B,b];}const SAL=b=>ambiance(b,[LAMPE(700,300,1.1)],'#8a8e96');const R=o=>Object.assign({env:T=>allee(T),amb:JOUR,x:330,look:0.9,cam:{x:700,y:1150,z:1.0}},o);
const I=o=>Object.assign({sans:true,x:820,yNeck:900,cam:{x:820,y:1100,z:1.1}},o);
const SCENES=[
sc2(R({hook:['ton bébé voyageait','devant un airbag actif ?'],g:'poitrine',tenir:{nom:'siegeBebe',s:0.006},ex:'inquiet'})),
sc2(I({env:T=>interieur(T),tags:[['SIÈGE DOS À LA ROUTE','sombre','dos',1.0],['SUR LE SIÈGE PASSAGER AVANT','jaune','dos',2.2]]})),
sc2(I({env:T=>interieur(T,{airbag:ease(seg(T,C('airbag',0.8),C('airbag',0.8)+0.25))}),tags:[['UN AIRBAG FRONTAL ACTIF','rouge','airbag',0.8],['DANGER GRAVE POUR L’ENFANT','rouge','danger',2.4]]})),
sc2(I({env:T=>interieur(T,{off:T>C('desactiver',0.6)}),cam:{x:900,y:1000,z:1.2},tags:[['DÉSACTIVE L’AIRBAG','vert','desactiver',0.6],['AVANT D’INSTALLER LE SIÈGE','vert','desactiver',2.2]]})),
sc2(R({g:'poitrine',tenir:{nom:'notice',s:0.005},ex:'concentre',tilt:0.1,bul:[['notice','oui','notice de la voiture','notices',0.8],['siegeBebe','oui','notice du siège','notices',1.8]],tags:[['LIS LES DEUX NOTICES','vert','notices',0.6]]})),
sc2(R({g:'pointe',ex:'concentre',bul:[['loupe','oui','montage vérifié','verifier',0.8]],tags:[['UN DOUTE ?','sombre','saurais',0.2],['FAIS VÉRIFIER LE MONTAGE','vert','verifier',0.8]]})),
sc2(R({g:'stop',at:['lance',0.4],ex:'calme',bul:[['siegeBebe','non','configuration incertaine','lance',0.6]],tags:[['TU N’ES PAS SÛR ?','rouge','lance',0.4],['NE PARS PAS','rouge','lance',1.6]]})),
sc2(R({g:'poitrine',tenir:{nom:'notice',s:0.005},ex:'calme',tilt:0.1,bul:[['airbag','oui','airbag','instructions',1.0],['siegeBebe','oui','siège','instructions',2.0]],tags:[['RESPECTE LES INSTRUCTIONS','vert','instructions',1.0]]})),
sc2(R({x:420,g:'pointe',tenir:{nom:'siegeBebe',s:0.006},ex:'calme',bul:[['siegeBebe','oui','à l’arrière','xarriere',0.8]],tags:[['QUAND C’EST POSSIBLE','sombre','xarriere',0.2],['LE SIÈGE À L’ARRIÈRE','vert','xarriere',0.8]]})),
sc2(I({env:T=>interieur(T,{off:true}),cam:{x:1000,y:1000,z:1.35},cible:[[1150,760],'xtemoin',1.0,110],tags:[['AVANT CHAQUE TRAJET','sombre','xtemoin',0.2],['VÉRIFIE LE TÉMOIN AIRBAG','vert','xtemoin',1.0]]})),
sc2(R({g:'pointe',ex:'rassure',post:(b,T)=>heros2(b,T,1250,0,{who:{...PERSOS.femme,shirt:[60,160,90],shirtD:[30,100,50]},mirror:true,look:-0.9,ex:EX2.calme}),bul:[['airbag','oui','airbag réactivé','xreactiver',0.8]],tags:[['UN ADULTE REPREND LA PLACE ?','sombre','xreactiver',0.2],['RÉACTIVE L’AIRBAG','vert','xreactiver',0.8]]})),
sc2(R({k:0.5,g:'sol',ex:'concentre',post:(b,T,P)=>{b.save();b.translate(P.x+1.5*P.U,1560);b.scale(0.9,0.9);ICO.siegeBebe(b);b.restore();},bul:[['siegeEnfant','oui','harnais ajusté','xharnais',0.6]],tags:[['ATTACHE BIEN LE HARNAIS','vert','xharnais',0.4],['SANS JEU, MÊME POUR UN COURT TRAJET','vert','xharnais',2.0]]})),
(c,t,d)=>fin(c,t,d,[['Dos à la route + airbag actif : danger',PAL.rouge],['Désactive l’airbag avant',PAL.vert],['Lis les deux notices',PAL.vert],['Un doute : fais vérifier, ne pars pas',PAL.vert]]),
];
