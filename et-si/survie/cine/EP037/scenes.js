CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['intense','soudaine','rigide','douloureux','chute','violente','mal','grossesse','inhabituelle'].forEach(w=>RED_W.add(w));
['urgents','112','secours','consulte','journée','évaluée'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(300,600,0.5)],'#6a6a72');
function plie(b,T,x,y,u,k){const V=[x+0.55*u,y+1.55*u];acteur(b,'heros',x,y,u,{lean:0.3*k,look:0.7,tilt:0.15*k,ex:{eye:lerp(0.8,0.25,k),brow:0.95*k,mouth:0.5*k},near:{to:[V[0]+0.15*u,V[1]],hand:'open',ang:-2.8},far:{to:[V[0]-0.05*u,V[1]+0.15*u],hand:'open',bend:-1}});return V;}
function pulse(c,x,y,a,T){if(a<=0)return;for(let i=0;i<3;i++){const ph=(T*1.4+i/3)%1;c.strokeStyle=`rgba(229,57,53,${a*(1-ph)})`;c.lineWidth=8;c.beginPath();c.arc(x,y,30+ph*110,0,TAU);c.stroke();}}
const E=T=>salon(T),A=b=>AMB(b);const R=o=>Object.assign({env:E,amb:A},o);
const ventre=(x,y,U)=>({to:[x+0.3*U,y+2.0*U],hand:'open',ang:-2.4}),ventreF=(x,y,U)=>({to:[x-0.1*U,y+2.1*U],hand:'open',ang:-0.6,bend:-1});
const SCENES=[
sc2(R({hook:['une douleur brutale','te traversait le ventre ?'],k:t=>ease(seg(t,0.4,1.1))*0.4,g:ventre,gF:ventreF,at:['saurais',0.5],ex:'douleur',tr:0.3,cam:{x:760,y:1080,z:1.0},over:(c,t,P)=>pulse(c,P.x+0.2*P.U,P.yNeck+2.1*P.U,clamp((t-0.5)/0.5),t)})),
sc2(R({k:0.4,g:ventre,gF:ventreF,ex:'douleur',tr:0.3,cam:'torse',over:(c,t,P)=>pulse(c,P.x+0.2*P.U,P.yNeck+2.1*P.U,1,t),tags:[['UNE DOULEUR TRÈS INTENSE','rouge','intense',0.6],['SANS PRÉVENIR','rouge','intense',1.6]]})),
sc2(R({k:0.4,g:ventre,gF:ventreF,ex:'douleur',tags:[['PAS TOUJOURS BÉNIN','rouge','benignes',0.8],['CERTAINES DOULEURS SONT URGENTES','rouge','urgents',3.0]]})),
sc2(R({k:0.4,g:'tel',at:['appelle',1.6],tenir:{nom:'smartphone',s:0.006,ang:-0.3},gF:ventreF,ex:'douleur',big:['112',PAL.vert,'appelle',1.6,120],tags:[['SOUDAINE ET INTENSE ?','rouge','soudaine',0.6],['APPELLE LE 112','vert','appelle',1.6]]})),
sc2(R({k:0.4,g:ventre,gF:ventreF,ex:'douleur',bul:[['ventreDur','','ventre rigide','rigide',1.0]],tags:[['VENTRE RIGIDE ET DOULOUREUX','rouge','rigide',1.0],['SIGNAL D’URGENCE','rouge','rigide',2.2]]})),
sc2(R({k:0.4,g:ventre,gF:ventreF,ex:'douleur',bul:[['chute','','après une chute','chute',1.0]],tags:[['APRÈS UNE CHUTE VIOLENTE','rouge','chute',1.0],['PRISE EN CHARGE RAPIDE','vert','chute',2.4]]})),
sc2(R({k:0.4,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},gF:ventreF,ex:{eye:1,brow:1,mouth:0.7},tr:0.3,bul:[['poumons','','mal à respirer','respirer',0.8]],tags:[['DU MAL À RESPIRER EN PLUS ?','rouge','respirer',0.8],['CONTACTE LES SECOURS','vert','secours',2.4]]})),
sc2(R({who:PERSOS.femme,k:0.3,g:ventre,gF:ventreF,ex:'douleur',bul:[['grossesse','','pendant une grossesse','grossesse',1.4]],tags:[['ENCEINTE ?','sombre','grossesse',1.0],['ÉVALUATION EN URGENCE','rouge','grossesse',2.4]]})),
sc2(R({g:ventre,ex:'malade',bul:[['medecin','oui','consulte dans la journée','journee',2.4]],tags:[['NOUVELLE, PERSISTANTE, SANS SIGNE GRAVE ?','sombre','persistante',0.6],['CONSULTE DANS LA JOURNÉE','vert','journee',2.4]]})),
sc2(R({g:'stop',at:['cause',1.0],ex:'calme',bul:[['video','non','pas de diagnostic « vidéo »','cause',1.0]],tags:[['CETTE VIDÉO NE DONNE PAS LA CAUSE','jaune','cause',1.0]]})),
sc2(R({k:0.4,g:'stop',at:['xmange',0.4],gF:ventreF,ex:'douleur',bul:[['cuillere','non','ne mange pas','xmange',0.4],['verre','non','ne bois pas','xmange',1.4]],tags:[['EN ATTENDANT L’AVIS MÉDICAL','sombre','xmange',0.2],['NI MANGER NI BOIRE','rouge','xmange',1.2]]})),
sc2(R({k:0.4,g:'stop',at:['xantidouleur',0.6],gF:ventreF,ex:'douleur',bul:[['pilule','non','pas d’antidouleur seul','xantidouleur',0.6]],tags:[['PAS D’ANTIDOULEUR DE TOI-MÊME','rouge','xantidouleur',0.6],['IL POURRAIT MASQUER LES SIGNES','jaune','xantidouleur',2.4]]})),
(c,t,d)=>fin(c,t,d,[['Soudaine et intense : 112',PAL.rouge],['Ventre rigide, chute, mal à respirer : 112',PAL.rouge],['Grossesse : évaluation en urgence',PAL.rouge],['Persistante sans signe grave : dans la journée',PAL.vert]]),
];
