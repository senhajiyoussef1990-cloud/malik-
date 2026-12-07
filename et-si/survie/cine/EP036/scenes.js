CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['sang','remèdes','thoracique','nausées','choc','tête','diagnostic'].forEach(w=>RED_W.add(w));
['rapide','contacte','112','explique','décris','communication','instructions','évaluation'].forEach(w=>GREEN_W.add(w));
function sdb(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sdb',T,{});b.fillStyle='rgba(180,30,30,0.7)';b.beginPath();b.ellipse(770,1030,60,14,0,0,TAU);b.fill();return [B,b];}
const LUM=b=>ambiance(b,[LAMPE(760,300,1.1),LAMPE(500,1000,0.5,900)],'#70747a');
function malade(b,T,x,y,u,k,o={}){return acteur(b,'heros',x,y,u,{lean:0.25*k-(o.tel?0.2:0),look:o.tel?0.8:0.95,tilt:0.2*k,ex:o.ex||{eye:1,brow:0.9*k,mouth:0.4*k},near:o.tel?{to:[x+1.45*u,y+0.6*u],hand:'grip',ang:-1.3}:{to:[x+1.6*u,y+1.35*u],hand:'open',ang:0.4},far:o.tel?{bend:-1}:{to:[x+1.2*u,y+1.45*u],hand:'open',bend:-1}},{after:o.tel?f=>phone(f,x+1.45*u+Math.cos(-1.3)*0.34*u,y+0.6*u+Math.sin(-1.3)*0.34*u,-0.12,T,1.0):null});}
const TEL=(t,ex)=>({tel:true,ex:ex||{eye:0.8,brow:0.6,mouth:0.4+0.2*Math.sin(t*8)}});
const E=T=>sdb(T),A=b=>LUM(b);const R=o=>Object.assign({env:E,amb:A,U:150,sol:1700},o);
const SCENES=[
sc2(R({hook:['tu vomissais','du sang ?'],k:t=>ease(seg(t,0.3,1.0))*0.3,g:(x,y,U)=>({to:[x+0.25*U,y-0.1*U],hand:'grip',ang:-2.4}),at:['saurais',0.5],ex:'peur',tr:0.3,cam:{x:740,y:1000,z:1.0}})),
sc2(R({k:0.3,g:(x,y,U)=>({to:[x+0.25*U,y-0.1*U],hand:'grip',ang:-2.4}),ex:'peur',tags:[['DU SANG DANS LES VOMISSEMENTS','rouge','sang',1.4],['RÉAGIS RAPIDEMENT','vert','rapide',3.0]]})),
sc2(R({g:'stop',at:['remedes',1.6],ex:'calme',bul:[['remede','non','pas de remède maison','remedes',1.6]],tags:[['PAS UNE SITUATION À SOIGNER SEUL','rouge','remedes',1.2]]})),
sc2(R({g:'tel',at:['contacte',0.5],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'inquiet',big:['112',PAL.vert,'appelle',2.6,120],tags:[['CONTACTE IMMÉDIATEMENT','vert','contacte',0.5],['LE 112','vert','appelle',2.6]]})),
sc2(R({g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,tags:[['DIS QUE TU AS VOMI DU SANG','vert','explique',0.4],['DÉCRIS LES AUTRES SYMPTÔMES','vert','symptomes',2.4]]})),
sc2(R({g:(x,y,U)=>({to:[x+0.2*U,y+1.1*U],hand:'open',ang:-2.6}),ex:'douleur',bul:[['thorax','','douleur thoracique','thoracique',0.8],['vomir','','+ nausées','thoracique',2.0]],tags:[['AUSSI UNE URGENCE','rouge','thoracique',0.6]]})),
sc2(R({g:(x,y,U)=>({to:[x+0.2*U,y-1.1*U],hand:'open',ang:-2.4}),ex:'douleur',bul:[['choc','','choc à la tête','tete',1.0],['vomir','','puis vomissements','tete',2.2]],tags:[['APRÈS UN CHOC À LA TÊTE','rouge','tete',1.0],['AIDE URGENTE','vert','tete',2.4]]})),
sc2(R({g:'stop',at:['diagnostic',1.0],ex:'calme',bul:[['video','non','pas de diagnostic « vidéo »','diagnostic',1.0]],tags:[['NE TE FAIS PAS TON DIAGNOSTIC','rouge','diagnostic',0.8]]})),
sc2(R({g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'calme',tags:[['RESTE EN COMMUNICATION','vert','communication',0.6],['SUIS LEURS INSTRUCTIONS','vert','instructions',2.4]]})),
sc2(R({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'hopital',T);return [B,b];},amb:b=>ambiance(b,[LAMPE(760,300,1.2)],'#a8b0b8'),U:undefined,sol:undefined,ex:'calme',bul:[['hopital','oui','évaluation rapide','evaluation',0.6],['loupe','oui','cause et traitement','cause',2.4]],tags:[['UNE ÉVALUATION MÉDICALE RAPIDE','vert','evaluation',0.6]]})),
sc2(R({g:'stop',at:['xmange',0.4],ex:'calme',bul:[['cuillere','non','ne mange pas','xmange',0.4],['verre','non','ne bois pas','xmange',1.4]],tags:[['EN ATTENDANT LES SECOURS','sombre','xmange',0.2],['NI MANGER NI BOIRE','rouge','xmange',1.2]]})),
sc2(R({g:'telDevant',tenir:{nom:'notice',s:0.005},ex:'concentre',tilt:0.1,bul:[['loupe','oui','aspect, quantité','xaspect',0.8]],tags:[['NOTE L’ASPECT ET LA QUANTITÉ','vert','xaspect',0.6],['POUR LE DIRE AUX SECOURS','vert','xaspect',2.2]]})),
(c,t,d)=>fin(c,t,d,[['Du sang en vomissant : urgence',PAL.rouge],['Appelle le 112, explique',PAL.vert],['Pas de remède maison, pas d’autodiagnostic',PAL.rouge],['Reste en ligne, suis leurs instructions',PAL.vert]]),
];
