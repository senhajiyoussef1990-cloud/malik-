CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['douleur','épines','infection','généraux'].forEach(w=>RED_W.add(w));
['sors','pince','désinfecter','évaluation','chaussures','protection'].forEach(w=>GREEN_W.add(w));
function mer(T){const B=buf('w',WB,H),b=B.getContext('2d');plage(b,T,{rochers:true,poste:false});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.6)'}],'#c8c8cc');
const BAIN={...PERSOS.heros,shirt:[40,150,190],shirtD:[20,90,120]};
function marcheur(b,T,x,y,u,k,o={}){acteur(b,BAIN,x,y,u,{lean:0.15*k,look:0.95,tilt:0.25*k,ex:{eye:lerp(0.8,1,k),brow:0.9*k,mouth:0.5*k},near:k>0.4?{to:[x+0.5*u,y+2.6*u],hand:'open',ang:1.6}:{},far:{bend:-1},walk:o.walk});return [x+0.3*u,y+5.5*u];}
function aie(c,x,y,a,T){if(a<=0)return;for(let i=0;i<3;i++){const ph=(T*1.4+i/3)%1;c.strokeStyle=`rgba(229,57,53,${a*(1-ph)})`;c.lineWidth=7;c.beginPath();c.arc(x,y,24+ph*90,0,TAU);c.stroke();}}
function oursins(b){for(const [x,y,s] of [[1000,1620,0.5],[1120,1660,0.4],[560,1700,0.45]]){b.save();b.translate(x,y);b.scale(s,s);ICO.oursin(b);b.restore();}}
function salon2(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});return [B,b];}const SAL=b=>ambiance(b,[LAMPE(700,300,1.1)],'#8a8e96');const auPied=(x,y,U)=>({to:[x+0.9*U,y+2.6*U],hand:'grip',ang:1.2}),auPiedF=(x,y,U)=>({to:[x+0.5*U,y+2.7*U],hand:'open',ang:1.4,bend:-1});const E=T=>{const [B,b]=mer(T);oursins(b);return [B,b];};const R=o=>Object.assign({env:E,amb:JOUR},o);
const aieP=(c,t,P,a=1)=>aie(c,P.x+0.6*P.U,1620,a,t);
const SCENES=[
sc2(R({hook:['tu marchais','sur un oursin ?'],k:0.55,g:auPied,gF:auPiedF,ex:'douleur',tr:0.4,over:(c,t,P)=>aieP(c,t,P),cam:{x:760,y:1100,z:1.0}})),
sc2(R({walk:[380,640,0.2,C('douleur',2.6)-0.3],k:t=>0.55*ease(seg(t,C('douleur',2.6)-0.3,C('douleur',2.6)+0.3)),g:auPied,gF:auPiedF,at:['douleur',2.6],ex:'peur',over:(c,t,P)=>aieP(c,t,P,clamp((t-C('douleur',2.6))/0.3)),tags:[['PIEDS NUS ENTRE LES ROCHERS','sombre','pieds',0.6],['UNE DOULEUR AIGUË','rouge','douleur',2.6]]})),
sc2(R({k:0.55,g:auPied,gF:auPiedF,ex:'douleur',cam:{x:720,y:1360,z:1.45},zoom:[0.2,1.2],cible:['jambe','epines',1.4,90],bul:[['oursin','','épines d’oursin','epines',1.4]],tags:[['DES ÉPINES DANS LA PEAU','rouge','epines',1.4]]})),
sc2(R({walk:[900,520,0.3,3.0],mirror:true,ex:'concentre',look:-0.4,tags:[['SORS DE L’EAU','vert','sors',0.2],['EXAMINE LA ZONE EN SÉCURITÉ','vert','sors',1.6]]})),
sc2(R({k:0.55,g:auPied,gF:auPiedF,ex:'inquiet',bul:[['infection','','infection possible','infection',2.8]],tags:[['GÉNÉRALEMENT BÉNIN','jaune','saurais',0.3],['MAIS RISQUE D’INFECTION','rouge','infection',2.8]]})),
sc2(R({k:0.6,g:(x,y,U)=>({to:[x+1.0*U+Math.sin(TNOW*3)*0.05*U,y+2.5*U],hand:'grip',ang:1.0}),gF:auPiedF,tenir:{nom:'pince',s:0.004,ang:0.6},ex:'concentre',look:0.3,tilt:0.15,cam:{x:720,y:1360,z:1.45},zoom:[0.2,1.2],bul:[['pince','oui','pince à épiler','pince',3.0]],tags:[['ÉPINES ACCESSIBLES','sombre','saurais',0.3],['RETIRE-LES À LA PINCE','vert','pince',3.0]]})),
sc2(R({k:0.6,g:(x,y,U)=>({to:[x+1.0*U,y+2.5*U],hand:'grip',ang:1.0}),gF:auPiedF,tenir:{nom:'antiseptique',s:0.004},ex:'concentre',look:0.3,tilt:0.15,cam:{x:720,y:1360,z:1.45},zoom:[0,1.0],bul:[['antiseptique','oui','désinfecte','desinfecter',1.0]],tags:[['ENSUITE, DÉSINFECTE','vert','desinfecter',1.0]]})),
sc2(R({g:'tete',ex:'malade',tr:0.15,bul:[['vertige','','symptômes généraux','generaux',1.6],['hopital','oui','évaluation urgente','generaux',2.6]],tags:[['ÇA SE GÉNÉRALISE ?','rouge','generaux',1.4],['ÉVALUATION MÉDICALE URGENTE','vert','generaux',2.8]]})),
sc2(R({g:'pointe',at:['chaussures',1.6],ex:'calme',look:0.6,post:(b,T,P)=>{for(const dx of [-0.35,0.35]){b.fillStyle='#2a6fd0';b.beginPath();b.roundRect(P.x+dx*P.U-0.32*P.U,1615,0.64*P.U,0.25*P.U,0.1*P.U);b.fill();}},bul:[['sandales','oui','chaussures adaptées','chaussures',1.6]],tags:[['POUR TE PROTÉGER','sombre','saurais',0.2],['DES CHAUSSURES ADAPTÉES','vert','chaussures',1.6]]})),
sc2(R({g:'stop',at:['protection',1.6],ex:'calme',bul:[['piedBlesse','non','pas pieds nus','protection',1.6]],tags:[['ZONES ROCHEUSES','sombre','saurais',0.2],['PAS SANS PROTECTION','rouge','protection',1.6]]})),
sc2(R({k:0.55,g:'stop',gF:auPiedF,ex:'calme',bul:[['pince','non','pas les profondes','xprofondes',0.8],['medecin','oui','un médecin s’en charge','xprofondes',2.6]],tags:[['ÉPINES PROFONDES OU CASSÉES ?','rouge','xprofondes',0.6],['LAISSE FAIRE UN MÉDECIN','vert','xprofondes',2.6]]})),
sc2(R({k:0.55,g:auPied,gF:auPiedF,ex:'inquiet',over:(c,t,P)=>{c.fillStyle='rgba(230,80,70,0.45)';c.beginPath();c.arc(P.x+0.6*P.U,1610,40+8*Math.sin(t*4),0,TAU);c.fill();},bul:[['infection','','rouge, chaude, douloureuse','xchaude',0.8],['medecin','oui','consulte','xchaude',2.4]],tags:[['LES JOURS SUIVANTS','sombre','xchaude',0.2],['ÇA S’AGGRAVE ? CONSULTE','vert','xchaude',2.4]]})),
sc2({env:salon2,amb:SAL,g:'poitrine',tenir:{nom:'documents',s:0.005},ex:'calme',look:0.4,tilt:0.1,bul:[['vaccin','oui','tétanos à jour','xtetanos',1.0]],tags:[['ET LE TÉTANOS ?','sombre','xtetanos',0.2],['VÉRIFIE TA VACCINATION','vert','xtetanos',1.2]]}),
(c,t,d)=>fin(c,t,d,[['Sors de l’eau, examine la zone',PAL.vert],['Épines accessibles : pince à épiler',PAL.vert],['Désinfecte, surveille l’infection',PAL.vert],['Chaussures sur les rochers',PAL.vert]]),
];
