CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['choc','expulse','racine','frotter','forcer','jamais','sécher','glace','violent','connaissance','vomissements'].forEach(w=>RED_W.add(w));
['dentiste','visible','rince-la','replacée','doucement','lait','sérum','physiologique','pars','112'].forEach(w=>GREEN_W.add(w));
excCouleur('une dent de lait','lait');
function terrain(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'terrain',T);return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.6)'}],'#c4c4c8');
const SPORT={...PERSOS.heros,shirt:[210,60,60],shirtD:[140,30,30]};
function joueur(b,T,x,y,u,k){const M=[x+0.95*u,y-0.22*u];acteur(b,SPORT,x,y,u,{lean:-0.08*k,look:0.8,ex:{eye:lerp(0.9,0.4,k),brow:0.9*k,mouth:0.6*k},near:k>0.3?{to:M,hand:'open',ang:-2.6}:{},far:{bend:-1}});return M;}
function dentVole(c,M,a,T){if(a<=0||a>=1)return;const x=M[0]+lerp(30,320,a),y=M[1]-Math.sin(a*Math.PI)*220+a*300;c.save();c.translate(x,y);c.rotate(a*8);c.scale(0.35,0.35);ICO.dent(c);c.restore();}
const E=T=>terrain(T),A=b=>JOUR(b);
const bouche=(x,y,U)=>({to:[x+0.25*U,y-0.25*U],hand:'grip',ang:-2.4});
const SCENES=[
sc2({env:E,amb:A,hook:['tu perdais','une dent définitive','après un choc ?'],g:bouche,at:['saurais',0.5],ex:'douleur',tr:0.5,cam:{x:760,y:1060,z:1.0}}),
sc2({env:E,amb:A,g:'tel',at:['dentiste',1.6],tenir:{nom:'smartphone',s:0.006,ang:-0.3},gF:(x,y,U)=>({to:[x-0.05*U,y-0.25*U],hand:'grip',ang:-0.6,bend:-1}),ex:'douleur',bul:[['dentiste','oui','dentiste','dentiste',1.6]],tags:[['UN CHOC EXPULSE UNE DENT','rouge','expulse',0.6],['CONTACTE IMMÉDIATEMENT UN DENTISTE','vert','dentiste',1.6]]}),
sc2({env:E,amb:A,k:t=>ease(seg(t,0.2,1.0))*0.8,g:(x,y,U)=>({to:[x+0.9*U,y+1.4*U],hand:'grip',ang:-1.0}),tenir:{nom:'dent',s:0.003},ex:'concentre',cam:'main',zoom:[1.2,2.2],cible:['main','visible',1.4,70],bul:[['racine','non','jamais par la racine','racine',3.0]],tags:[['PRENDS-LA PAR LA COURONNE','vert','visible',1.4],['JAMAIS PAR LA RACINE','rouge','racine',3.0]]}),
sc2({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sdb',T,{eau:true,eauY:1030});return [B,b];},amb:b=>ambiance(b,[LAMPE(760,300,1.1)],'#6a6e74'),U:150,sol:1700,g:()=>({to:[800,1060],hand:'grip',ang:0.4}),tenir:{nom:'dent',s:0.003},ex:'concentre',look:0.4,tilt:0.12,cam:{x:700,y:1000,z:1.2},tags:[['ELLE EST SALE ?','sombre','saurais',0.2],['RINCE BRIÈVEMENT, SANS FROTTER','vert','rince',0.6]]}),
sc2({env:E,amb:A,g:bouche,tenir:{nom:'dent',s:0.003},ex:'concentre',cam:'tete',zoom:[0.2,1.2],tags:[['DENT DÉFINITIVE','sombre','saurais',0.2],['REPLACE-LA DOUCEMENT, SANS FORCER','vert','replacee',1.6]]}),
sc2({env:E,amb:A,g:'stop',at:['lait',0.8],ex:'calme',bul:[['dent','non','dent de lait','lait',0.8],['loupe','non','type inconnu','ignores',2.0]],tags:[['NE REPLACE JAMAIS','rouge','lait',0.6]]}),
sc2({env:E,amb:A,g:'poitrine',tenir:{nom:'verreLait',s:0.005},ex:'concentre',bul:[['verreLait','oui','lait','lait',1.6],['serum','oui','sérum physiologique','serum',2.6]],tags:[['IMPOSSIBLE À REPLACER ?','sombre','saurais',0.2],['CONSERVE-LA DANS DU LAIT OU DU SÉRUM','vert','lait',1.6]]}),
sc2({env:E,amb:A,walk:[560,900,1.2,3.6],g:'poitrine',tenir:{nom:'verreLait',s:0.005},ex:'inquiet',look:1,bul:[['glace','non','ni sec, ni glace','glace',1.0],['dentiste','oui','chez le dentiste','pars',3.0]],tags:[['NE LA LAISSE PAS SÉCHER','rouge','secher',0.4],['PARS CHEZ LE DENTISTE','vert','pars',3.0]]}),
sc2({env:E,amb:A,g:'tel',at:['appelle',3.4],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'peur',tr:0.3,bul:[['choc','','choc à la tête','tete',0.6],['bebeKO','','perte de connaissance','tete',1.6],['vomir','','vomissements','tete',2.6]],big:['112',PAL.vert,'appelle',3.4,120],tags:[['CHOC VIOLENT À LA TÊTE ?','rouge','tete',0.6]]}),
sc2({env:E,amb:A,g:bouche,tenir:{nom:'linge',s:0.004},ex:{eye:0.8,brow:0.3,mouth:0.05},cam:'tete',zoom:[0.2,1.0],tags:[['DENT REPLACÉE ?','sombre','xcompresse',0.2],['MORDS DANS UNE COMPRESSE PROPRE','vert','xcompresse',1.2]]}),
sc2({env:E,amb:A,walk:[520,900,0.2,2.4],g:'pointe',at:['xvite',1.0],ex:'inquiet',look:1,bul:[['horloge','oui','idéalement dans l’heure','xvite',2.4]],tags:[['AGIS VITE','vert','xvite',0.4],['IDÉALEMENT DANS L’HEURE','vert','xvite',2.4]]}),
sc2({env:E,amb:A,g:'poitrine',tenir:{nom:'couronne',s:0.004},ex:'rassure',post:(b,T,P)=>{b.fillStyle='rgba(120,180,255,0.75)';b.beginPath();b.roundRect(P.x-0.18*P.U,P.yNeck-0.58*P.U,0.36*P.U,0.12*P.U,0.05*P.U);b.fill();},cam:'tete',zoom:[0.3,1.2],tags:[['SPORTS DE CONTACT','sombre','xprotegedents',0.2],['PORTE UN PROTÈGE-DENTS','vert','xprotegedents',0.8]]}),
(c,t,d)=>fin(c,t,d,[['Dentiste immédiatement',PAL.vert],['Par la couronne, jamais la racine',PAL.rouge],['Dans du lait ou du sérum, jamais à sec',PAL.vert],['Choc à la tête, inconscience : 112',PAL.rouge]]),
];
