CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['étouffés','baisse','sifflements','vertiges','bouchée','définitives'].forEach(w=>RED_W.add(w));
['consulte','ORL','urgence','urgences','précoce'].forEach(w=>GREEN_W.add(w));
function chambre(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'chambre',T);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.2),{x:1200,y:600,r:900,c:'rgba(200,220,255,0.5)'}],'#6a6e7a');
function sourd(b,T,x,y,u,k){const O=[x+0.6*u,y-0.5*u];acteur(b,'heros',x,y,u,{lean:0.03,look:0.8,tilt:-0.15*k,ex:{eye:0.9,brow:0.7*k,mouth:0.15*k},near:k>0.3?{to:O,hand:'open',ang:-2.2}:{},far:{bend:-1}});return O;}
function ondes(c,x,y,a,T,etouffe){if(a<=0)return;c.save();for(let i=0;i<3;i++){const ph=(T*0.9+i/3)%1;c.globalAlpha=a*(1-ph)*(etouffe?0.35:1);c.strokeStyle=etouffe?'rgba(150,150,160,1)':'rgba(255,210,120,1)';c.lineWidth=etouffe?4:7;c.setLineDash(etouffe?[8,10]:[]);c.beginPath();c.arc(x,y,40+ph*200,-0.9,0.9);c.stroke();}c.restore();}
const E=T=>chambre(T),A=b=>AMB(b);const R=o=>Object.assign({env:E,amb:A},o);
const oreille=(x,y,U)=>({to:[x+0.72*U,y-0.7*U],hand:'open',ang:-2.0});
const SCENES=[
sc2(R({hook:['tu perdais soudainement','l’audition ?'],g:oreille,at:['saurais',0.6],ex:'inquiet',tilt:-0.12,cam:{x:760,y:1060,z:1.0},over:(c,t,P)=>ondes(c,P.x+300,P.yNeck-60,1,t,t>0.8)})),
sc2(R({g:oreille,ex:'inquiet',tilt:-0.12,cam:'tete',zoom:[0.4,1.5],over:(c,t,P)=>ondes(c,P.x+260,P.yNeck-60,1,t,t>C('etouffes',2.0)-0.3),tags:[['AU RÉVEIL','sombre','saurais',0.2],['DES SONS ÉTOUFFÉS D’UN CÔTÉ','rouge','etouffes',2.0]]})),
sc2(R({g:oreille,gF:(x,y,U)=>({to:[x-0.72*U,y-0.7*U],hand:'open',ang:-1.1,bend:-1}),at:['deux',2.6],ex:'inquiet',bul:[['oreille','','une oreille','oreille',1.6],['oreilleBouchee','','ou les deux','deux',2.6]],tags:[['UNE BAISSE RAPIDE DE L’AUDITION','rouge','saurais',0.3]]})),
sc2(R({g:oreille,ex:'inquiet',bul:[['calendrier','','en moins de 24 h','moins',1.2]],tags:[['ÇA PEUT ARRIVER EN MOINS DE 24 H','rouge','moins',1.2]]})),
sc2(R({g:oreille,ex:{eye:0.6,brow:0.9,mouth:0.3},tr:0.2,bul:[['sifflementO','','sifflements','sifflements',0.4],['vertige','','vertiges','vertiges',1.4]],tags:[['PARFOIS AVEC','rouge','sifflements',0.3]]})),
sc2(R({g:oreille,ex:'concentre',bul:[['oreilleBouchee','','oreille « bouchée »','bouchee',2.0]],tags:[['OU JUSTE UNE OREILLE « BOUCHÉE »','jaune','bouchee',2.0]]})),
sc2(R({g:'stop',at:['attends',0.4],ex:'calme',bul:[['sablier','non','n’attends pas','attends',0.4]],tags:[['N’ATTENDS PAS','rouge','attends',0.4],['QUE ÇA REVIENNE TOUT SEUL','rouge','attends',1.4]]})),
sc2(R({g:'tel',at:['orl',1.0],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,bul:[['orl','oui','spécialiste ORL','orl',1.2]],tags:[['CONSULTE UN ORL','vert','orl',1.0],['EN URGENCE','vert','urgence',1.8]]})),
sc2(R({walk:[560,840,0.6,2.6],g:'pointe',at:['urgences',2.2],ex:'inquiet',look:1,bul:[['hopital','oui','urgences','urgences',2.4]],tags:[['PAS D’ORL DISPONIBLE VITE ?','sombre','saurais',0.2],['RENDS-TOI AUX URGENCES','vert','urgences',2.4]]})),
sc2(R({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'hopital',T);return [B,b];},amb:b=>ambiance(b,[LAMPE(760,300,1.2)],'#a8b0b8'),g:oreille,ex:'calme',bul:[['horloge','oui','prise en charge précoce','precoce',1.4]],tags:[['AGIR TÔT EST IMPORTANT','vert','precoce',1.4],['CERTAINES PERTES DEVIENNENT DÉFINITIVES','rouge','definitives',4.0]]})),
sc2(R({g:'stop',at:['xcotontige',0.6],ex:'calme',bul:[['oreille','non','rien dans l’oreille','xcotontige',0.6]],tags:[['RIEN DANS TON OREILLE','rouge','xcotontige',0.6],['PAS MÊME UN COTON-TIGE','rouge','xcotontige',1.8]]})),
sc2(R({g:'stop',at:['xgouttes',0.6],ex:'calme',bul:[['goutte','non','pas de gouttes','xgouttes',0.6]],tags:[['PAS DE GOUTTES DANS L’OREILLE','rouge','xgouttes',0.6],['SANS AVIS MÉDICAL','jaune','xgouttes',1.8]]})),
sc2(R({g:oreille,gF:(x,y,U)=>({to:[x-0.72*U,y-0.7*U],hand:'open',ang:-1.1,bend:-1}),ex:'calme',bul:[['sifflementO','non','évite le bruit','xbruyants',1.0]],tags:[['EN ATTENDANT LA CONSULTATION','sombre','xbruyants',0.2],['ÉVITE LES ENDROITS BRUYANTS','vert','xbruyants',1.4]]})),
sc2(R({g:'telDevant',tenir:{nom:'smartphone',s:0.006,ang:-0.2},ex:'concentre',tilt:0.1,bul:[['horloge','oui','note l’heure','xheure',0.6]],tags:[['NOTE L’HEURE DU DÉBUT','vert','xheure',0.6],['POUR LE MÉDECIN','vert','xheure',2.0]]})),
(c,t,d)=>fin(c,t,d,[['Sons étouffés, oreille bouchée',PAL.rouge],['Sifflements, vertiges possibles',PAL.rouge],['N’attends pas : ORL en urgence',PAL.vert],['Sinon : urgences',PAL.vert]]),
];
