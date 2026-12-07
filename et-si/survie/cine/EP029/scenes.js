CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['rates','tourne','douleur','craquement','impossible','persistante','glace'].forEach(w=>RED_W.add(w));
['repos','froide','tissu','bande','surélève','consulter','rééducation'].forEach(w=>GREEN_W.add(w));
function escalier(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'couloir',T);
  for(let i=0;i<7;i++){const x=i*150,y=1700-i*120;b.fillStyle=lg(b,0,y,0,y+120,[[0,'#8a6a4a'],[1,'#5a4030']]);b.fillRect(x-400,y,WB,40);b.fillStyle='#3a2a20';b.fillRect(x-400,y+40,WB,80);}
  b.fillStyle='#c8b8a0';b.fillRect(0,880,WB,16);for(let x=40;x<WB;x+=120)b.fillRect(x,896,12,140);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(710,200,1.2),LAMPE(400,900,0.6,900)],'#8a8e96');
// pied tordu : appui sur une marche, main vers la cheville
function tordu(b,T,x,y,u,k){const A=[x+0.3*u,y+5.5*u];acteur(b,'heros',x,y,u,{lean:0.25*k,look:0.9,tilt:0.2*k,ex:{eye:lerp(0.8,0.3,k),brow:0.95*k,mouth:0.5*k},near:k>0.3?{to:[A[0]+0.25*u,A[1]-1.1*u],hand:'open',ang:1.6}:{},far:{bend:-1}});return A;}
function douleur(c,x,y,a,T){if(a<=0)return;for(let i=0;i<3;i++){const ph=(T*1.3+i/3)%1;c.strokeStyle=`rgba(229,57,53,${a*(1-ph)})`;c.lineWidth=7;c.beginPath();c.arc(x,y,24+ph*90,0,TAU);c.stroke();}}
const E=T=>escalier(T),A=b=>AMB(b);
const cheville=(x,y,U)=>({to:[x+0.3*U,y+5.2*U],hand:'open',ang:1.5});
const SCENES=[
sc2({env:E,amb:A,hook:['tu te tordais','la cheville ?'],k:t=>ease(seg(t,0.4,1.0))*0.5,g:cheville,at:['saurais',0.6],ex:'douleur',tr:0.3,cam:{x:740,y:1100,z:1.0},over:(c,t,P)=>douleur(c,P.x+0.3*P.U,S2.SOL-0.4*P.U,clamp((t-0.5)/0.5),t)}),
sc2({env:E,amb:A,k:t=>ease(seg(t,C('tourne',1.4)-0.2,C('tourne',1.4)+0.4))*0.5,g:cheville,at:['tourne',1.4],ex:'douleur',tr:0.3,cam:'jambe',zoom:[1.0,2.2],over:(c,t,P)=>douleur(c,P.x+0.3*P.U,S2.SOL-0.4*P.U,clamp((t-C('tourne',1.4))/0.4),t),tags:[['TU RATES UNE MARCHE','sombre','rates',0.4],['LE PIED TOURNE BRUSQUEMENT','rouge','tourne',1.4]]}),
sc2({env:E,amb:A,k:0.9,ex:'douleur',bul:[['repos','oui','cheville au repos','repos',3.0]],tags:[['NE CONTINUE PAS TON ACTIVITÉ','rouge','douleur',0.4],['METS LA CHEVILLE AU REPOS','vert','repos',3.0]]}),
sc2({env:E,amb:A,k:0.9,g:(x,y,U)=>({to:[x+0.5*U,y+3.0*U],hand:'grip',ang:1.2}),tenir:{nom:'poche',s:0.005},ex:'calme',cam:'jambe',zoom:[0.3,1.3],bul:[['minuterie','oui','environ 20 minutes','vingt',2.6]],tags:[['APPLIQUE DU FROID','vert','froide',0.6],['ENVIRON 20 MINUTES','vert','vingt',2.6]]}),
sc2({env:E,amb:A,k:0.9,g:(x,y,U)=>({to:[x+0.5*U,y+3.0*U],hand:'grip',ang:1.2}),tenir:{nom:'linge',s:0.005},ex:'calme',cam:'jambe',bul:[['glace','non','pas directement','glace',2.0]],tags:[['ENVELOPPÉE DANS UN TISSU','vert','tissu',0.6],['JAMAIS LA GLACE SUR LA PEAU','rouge','glace',2.0]]}),
sc2({env:E,amb:A,k:0.9,g:(x,y,U)=>({to:[x+0.5*U+Math.sin(TNOW*4)*0.1*U,y+3.0*U],hand:'grip',ang:1.2}),tenir:{nom:'bande',s:0.005},ex:'concentre',cam:'jambe',tags:[['UNE BANDE DE MAINTIEN','vert','bande',0.6],['SANS SERRER EXCESSIVEMENT','jaune','serrer',2.6]]}),
sc2({env:E,amb:A,k:1,ex:'rassure',bul:[['jambeHaut','oui','jambe surélevée','sureleve',0.4]],tags:[['SURÉLÈVE LA JAMBE','vert','sureleve',0.4],['LIMITE LE GONFLEMENT','vert','sureleve',1.8]]}),
sc2({env:E,amb:A,k:0.9,g:cheville,ex:'douleur',bul:[['choc','','forte douleur','craquement',0.4],['craque','','craquement','craquement',1.6],['cheville','','appui impossible','appui',2.6]],tags:[['SIGNES À SURVEILLER','rouge','craquement',0.3],['CONSULTE DANS LES 24 HEURES','vert','consulter',3.6]]}),
sc2({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'hopital',T);return [B,b];},amb:b=>ambiance(b,[LAMPE(760,300,1.2)],'#a8b0b8'),ex:'calme',bul:[['imagerie','oui','examen','reeducation',1.0],['cheville','oui','rééducation','reeducation',2.0]],tags:[['MÊME UNE ENTORSE','sombre','saurais',0.2],['NE NÉGLIGE PAS UNE DOULEUR QUI DURE','rouge','persistante',3.6]]}),
sc2({env:E,amb:A,walk:[560,700,0.3,3.0],ex:'concentre',g:'stop',at:['xforcer',1.0],bul:[['cheville','oui','limite la marche','xforcer',1.0]],tags:[['LES PREMIERS JOURS','sombre','xforcer',0.2],['NE FORCE PAS SUR TA CHEVILLE','vert','xforcer',1.0]]}),
sc2({env:E,amb:A,k:1,g:'stop',at:['xchaleur',0.6],ex:'calme',bul:[['bouillotte','non','pas de chaleur','xchaleur',0.6]],tags:[['PAS DE CHALEUR SUR LA ZONE','rouge','xchaleur',0.6],['LES PREMIERS JOURS','jaune','xchaleur',2.2]]}),
sc2({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'terrain',T);return [B,b];},amb:b=>ambiance(b,[{x:1300,y:200,r:1800,c:'rgba(255,240,210,0.65)'}],'#c4c4c8'),walk:[500,900,0.3,3.4],ex:'rassure',look:1,bul:[['horloge','oui','reprise progressive','xsport',1.6]],tags:[['AVANT DE REPRENDRE LE SPORT','sombre','xsport',0.2],['ATTENDS, PUIS REPRENDS PROGRESSIVEMENT','vert','xsport',1.6]]}),
(c,t,d)=>fin(c,t,d,[['Arrête-toi, cheville au repos',PAL.vert],['Froid dans un tissu, 20 min',PAL.vert],['Jambe surélevée, bande pas trop serrée',PAL.vert],['Craquement ou appui impossible : consulte',PAL.rouge]]),
];
