CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['problème'].forEach(w=>RED_W.add(w));
['vérifié','sécurité','usure','pression','constructeur','réglage','contrôle','entretien'].forEach(w=>GREEN_W.add(w));
function allee(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'jardin',T,{fleurs:false});b.fillStyle='#8a8e94';b.fillRect(0,1500,WB,420);voiture(b,820,1460,1.1,'#3c8fd0',{});
  for(const [x,y,w,h,col] of [[1180,1480,110,90,'#8a5a3a'],[1300,1450,80,120,'#3a6ab0']]){b.fillStyle=col;b.beginPath();b.roundRect(x,y,w,h,10);b.fill();}return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
function salon2(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});return [B,b];}const SAL=b=>ambiance(b,[LAMPE(700,300,1.1)],'#8a8e96');const R=o=>Object.assign({env:T=>allee(T),amb:JOUR,x:330,look:0.9,cam:{x:700,y:1150,z:1.0}},o);
const ROUE=o=>R(Object.assign({x:420,k:0.75,g:'sol',tenir:{nom:'manometre',s:0.005},ex:'concentre',look:0.7,tilt:0.15,cam:{x:640,y:1300,z:1.25}},o));
const SCENES=[
sc2(ROUE({hook:['tes pneus étaient','mal gonflés ?'],ex:'inquiet',cam:{x:700,y:1200,z:1.0}})),
sc2(R({g:'pointe',at:['pneus',3.0],ex:'inquiet',bul:[['bagages','','voiture chargée','saurais',0.6],['pneu','','tes pneus ?','pneus',3.0]],tags:[['DÉPART EN VACANCES','sombre','saurais',0.2],['AS-TU VÉRIFIÉ TES PNEUS ?','jaune','pneus',3.0]]})),
sc2(R({g:'pointe',ex:'calme',bul:[['pneu','oui','pneus entretenus','securite',1.2]],tags:[['LEUR ENTRETIEN','sombre','saurais',0.2],['C’EST TA SÉCURITÉ','vert','securite',1.2]]})),
sc2(ROUE({tenir:null,g:(x,y,U)=>({to:[x+1.4*U,y+2.4*U],hand:'open',ang:0.8}),bul:[['pneuUse','','usure','usure',1.4]],tags:[['VÉRIFIE LEUR ÉTAT','vert','saurais',0.4],['ET LEUR USURE','vert','usure',1.4]]})),
sc2(R({g:'poitrine',tenir:{nom:'notice',s:0.005},ex:'concentre',tilt:0.1,bul:[['notice','oui','recommandations','pression',1.6],['manometre','oui','pression adaptée','pression',2.6]],tags:[['CONSULTE LE CONSTRUCTEUR','vert','saurais',0.4],['POUR LA BONNE PRESSION','vert','pression',2.6]]})),
sc2(ROUE({bul:[['bagages','','gros chargement','chargement',0.6],['manometre','oui','réglage différent','chargement',2.0]],tags:[['VOITURE TRÈS CHARGÉE ?','jaune','chargement',0.6],['LA PRESSION PEUT CHANGER','vert','chargement',2.0]]})),
sc2(ROUE({bul:[['calendrier','oui','avant le départ','controle',0.6]],tags:[['AVANT UN LONG TRAJET','sombre','saurais',0.2],['CONTRÔLE TOUT ÇA','vert','controle',0.4]]})),
sc2(R({g:'stop',at:['entretien',1.6],ex:'calme',bul:[['pneuUse','non','découvrir le problème en route','entretien',1.6]],tags:[['UN ENTRETIEN RÉGULIER','vert','saurais',0.3],['PLUTÔT QU’UNE MAUVAISE SURPRISE','rouge','entretien',2.4]]})),
sc2(ROUE({bul:[['thermo','oui','pneus froids','xfroid',0.8]],tags:[['MESURE LA PRESSION À FROID','vert','xfroid',0.4],['AVANT DE ROULER','vert','xfroid',2.0]]})),
sc2(R({x:420,g:'pointe',at:['xetiquette',1.2],ex:'concentre',bul:[['etiquette','oui','étiquette des pressions','xetiquette',1.2]],tags:[['LES VALEURS ?','sombre','xetiquette',0.2],['PORTIÈRE OU TRAPPE À CARBURANT','vert','xetiquette',2.0]]})),
sc2(ROUE({tenir:null,g:(x,y,U)=>({to:[x+1.4*U,y+2.4*U],hand:'point',ang:0.6}),bul:[['pneuUse','','témoins d’usure','xrainures',1.0]],tags:[['CONTRÔLE LES RAINURES','vert','xrainures',0.6],['GRÂCE AUX TÉMOINS D’USURE','vert','xrainures',1.8]]})),
sc2(ROUE({tenir:null,g:(x,y,U)=>({to:[x+1.4*U,y+2.4*U],hand:'point',ang:0.6}),ex:'inquiet',bul:[['pneu','','bosse, coupure','xflanc',0.8],['loupe','oui','à faire vérifier','xflanc',2.6]],tags:[['UN FLANC ABÎMÉ ?','rouge','xflanc',0.6],['FAIS-LE VÉRIFIER PAR UN PRO','vert','xflanc',2.6]]})),
sc2(R({x:420,g:'pointe',ex:'calme',bul:[['pneu','oui','roue de secours','xroue',1.0]],tags:[['ET LA ROUE DE SECOURS','vert','xroue',0.6],['SI TA VOITURE EN A UNE','sombre','xroue',1.8]]})),
(c,t,d)=>fin(c,t,d,[['Vérifie état et usure des pneus',PAL.vert],['Pression du constructeur',PAL.vert],['Chargé : réglage adapté',PAL.vert],['Contrôle avant chaque long trajet',PAL.vert]]),
];
