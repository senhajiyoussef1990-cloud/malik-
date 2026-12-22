/* STYLE3 OUTILS3 */
['chantier','rétrécir','ralentir','clignotants','pluie','brouillard'].forEach(w=>RED_W.add(w));
['signalisation','réduis','anticipe','vigilance','espace','allure'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour']);
const CONES=(x,o={})=>({pas:5,n:16,x,d:cone3,...o});
const CH={...AUT,chant:true};
const auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,o)});
const cam=(x,z,f=1)=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>camion3(c,X,y,s,{fleche:f})});
const SCENES=[
// 1. accroche
plans3([[0,auVolant({who:'heros',retro:false,vit:.86,monde:t=>({...AUT,v:38,objets:[fixe(4.9,t,2.4,3,30,panneau('travaux',{temp:1})),auto(-3.7,()=>9+t*4,'gris'),cam(3.7,()=>46-t*11)],repete:[CONES(2.1,{z0:20})]})})],
 [2.0,cabine({v:34,monde:AUT,yc:1640,persos:[{who:'heros',x:540,u:315,haut:690,ex:'choc'}],cam:[{z:1},{x:540,y:960,z:1.06}]})]],
 (c,t)=>accroche3(c,t,['tu arrivais trop vite','sur un chantier ?'])),
// 2. autoroute, panneaux de chantier
plans3([[0,auVolant({who:'heros',vit:.62,monde:t=>({...AUT,v:30,objets:[auto(0,()=>22,'bleu',{feux:1}),auto(-3.7,()=>30-t*6,'blanc')]})})],
 [K('panneaux',1.6,-.25),auVolant({who:'heros',vit:.62,cam:[{x:540,y:960,z:1.02},{x:640,y:860,z:1.16}],monde:t=>({...AUT,v:20,objets:[fixe(5.6,t,2.6,6.4,16,panneau('travaux',{temp:1})),fixe(-6.4,t,3.3,6.4,16,panneau('travaux',{temp:1})),auto(0,()=>24,'bleu',{feux:1})]})})]],
 tags([['SUR L’AUTOROUTE','info',.25,K('panneaux',1.6,-.25)],['PANNEAUX : CHANTIER','alerte',K('chantier',2.5,-.4)]])),
// 3. voies rétrécies, véhicules qui ralentissent
plans3([[0,dessus3({v:0,L:[-5.4,5.4],voies:[],cam:[{z:1},{x:540,y:900,z:1.06}],sol:(c,t,M,E)=>{for(const g of [-1,1]){c.fillStyle='#ffc21f';c.beginPath();c.moveTo(...M(g*3.7,11));c.lineTo(...M(g*3.7,3));c.lineTo(...M(g*1.9,-3));c.lineTo(...M(g*1.9,-12));c.lineTo(...M(g*2.05,-12));c.lineTo(...M(g*2.05,-3));c.lineTo(...M(g*3.86,3));c.lineTo(...M(g*3.86,11));c.fill();}},d:(c,t,M,E)=>{for(const g of [-1,1])for(let i=0;i<11;i++){const y=7-i*1.7,x=y>3?4.4:y>-3?lerp(2.6,4.4,(y+3)/6):2.6,[X,Y]=M(g*x,y);c.fillStyle='rgba(20,10,30,.3)';c.beginPath();c.arc(X+8,Y+10,30,0,TAU);c.fill();c.fillStyle='#ff7a2a';c.beginPath();c.arc(X,Y,28,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(X,Y,18,0,TAU);c.fill();c.fillStyle='#ff7a2a';c.beginPath();c.arc(X,Y,10,0,TAU);c.fill();}for(const [y0,k] of [[10.5,'orange'],[3.5,'bleu'],[-3.5,'blanc']])autoDe3(c,...M(0,y0-t*2.6),E*.94,0,k);}})],
 [K('ralentir',2.2,-.45),auVolant({who:'heros',vit:t=>.55-.12*t,monde:t=>({...CH,v:14,objets:[auto(0,()=>Math.max(6.5,17-t*7),'bleu',{stop:t>.15}),auto(3.7,()=>13-t*3,'gris',{stop:1}),auto(-3.7,()=>15-t*3,'rouge',{stop:1})]})})]],
 tags([['LES VOIES SE RÉTRÉCISSENT','alerte',K('retrecir',.9,-.2),K('ralentir',2.2,-.45)],['LES VÉHICULES RALENTISSENT','alerte',K('ralentir',2.2,-.3)]])),
// 4. observer la signalisation
plans3([[0,signal([{k:'retrecit',temp:1,x:320,y:800,s:330},{k:'limite',n:90,temp:1,x:770,y:800,s:340,t:.3}])],
 [K('comprendre',1.9,-.2),auVolant({who:'heros',vit:.5,monde:t=>({...CH,v:16,courbe:-1.6,repete:[CONES(2.1)],objets:[fixe(3.4,t,3.2,7,14,panneau('fleches',{sens:-1,mat:1.4})),fixe(3.4,t,4.4,7,14,panneau('fleches',{sens:-1,mat:1.4}))]}),volant:t=>-.22*ease(clamp(t/1.2))})]],
 tags([['OBSERVE LA SIGNALISATION','oui',K('signalisation',.8,-.4)]])),
// 5. réduire tôt
plans3([[0,ralentir({de:.88,a:.5,lim:.6,dur:1.4,sur:(c,t)=>signe3(c,540,1262,150,'limite',{n:90,temp:1,mat:0,x:0})})],
 [K('suffisamment',1.0,-.2),poursuite({z:5.4,monde:t=>({...AUT,v:16,objets:[cam(3.7,()=>40-t*4),fixe(6.6,t,3,8,10,panneau('travaux',{temp:1}))]}),etat:{stop:1}})]],
 tags([['RÉDUIS TA VITESSE','oui',.1,K('suffisamment',1.0,-.2)],['SUFFISAMMENT TÔT','oui',K('suffisamment',1.0,-.1)]])),
// 6. anticiper les changements de voie
plans3([[0,dessus3({v:0,voies:[0],L:[-3.9,3.9],ech:120,d:(c,t,M,E)=>{for(let i=0;i<7;i++){const [X,Y]=M(3.3-i*.5,-4.4-i*.55);c.fillStyle='#ff7a2a';c.beginPath();c.arc(X,Y,34,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(X,Y,21,0,TAU);c.fill();c.fillStyle='#ff7a2a';c.beginPath();c.arc(X,Y,11,0,TAU);c.fill();}const q=ease(clamp((t-.3)/1.3));autoDe3(c,...M(lerp(1.85,-1.85,q),6-t*2.2),E*.9,-.34*Math.sin(q*Math.PI),'orange',{cligno:q<.97?-1:0});}})],
 [K('dernier',2.4,-.7),dessus3({v:0,voies:[0],L:[-3.9,3.9],ech:120,cam:[{x:540,y:860,z:1.04},{x:560,y:820,z:1.14}],d:(c,t,M,E)=>{for(let i=0;i<7;i++){const [X,Y]=M(3.3-i*.5,-3.2-i*.55);c.fillStyle='#ff7a2a';c.beginPath();c.arc(X,Y,34,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(X,Y,21,0,TAU);c.fill();c.fillStyle='#ff7a2a';c.beginPath();c.arc(X,Y,11,0,TAU);c.fill();}autoDe3(c,...M(-1.85,1.6-t*.5),E*.9,0,'bleu');autoDe3(c,...M(1.85-.5*ease(clamp(t/.6)),lerp(2.6,.6,eout(clamp(t/.7)))),E*.9,-.22*ease(clamp(t/.6)),'orange',{cligno:-1,stop:1});},hud:(c,t)=>tampon3(c,820,520,140,'non',t-.3)})]],
 tags([['ANTICIPE LES CHANGEMENTS DE VOIE','oui',.1,K('dernier',2.4,-.7)],['PAS AU DERNIER MOMENT','non',K('dernier',2.4,-.55)]])),
// 7. feux clignotants
plans3([[0,cabine({who:'heros',v:16,ex:'ferme',monde:AUT,cam:[{z:1.04},{x:540,y:880,z:1.2}],sur:(c,t)=>{const k=Math.sin(TNOW*8);if(k>0)eclat3(c,120,520,620,.35*k,'255,180,50');}})],
 [K('vehicules',1.5,-.25),auVolant({who:'heros',vit:.42,cam:[{x:540,y:940,z:1.02},{x:640,y:840,z:1.16}],monde:t=>({...CH,v:12,objets:[cam(2.9,()=>Math.max(8.5,17-t*3.6)),auto(-3.7,()=>18,'gris',{feux:1})],repete:[CONES(1.7,{z0:12})]})})]],
 tags([['REDOUBLE DE VIGILANCE','oui',K('vigilance',.9,-.4),K('clignotants',3.0,-.5)],['FEUX CLIGNOTANTS','alerte',K('clignotants',3.0,-.4)]])),
// 8. espace avec la voiture devant
plans3([[0,dessus3({v:9,d:(c,t,M,E)=>{const q=ease(clamp((t-.5)/1.3)),y0=lerp(-1.6,-5.6,q);autoDe3(c,...M(0,y0),E,0,'bleu');autoDe3(c,...M(0,4.2),E,0,'orange');autoDe3(c,...M(-3.5,-1+t*.3),E,0,'gris');if(t>.6)cote3(c,M(0,0)[0],M(0,1.8)[1],M(0,y0+2.5)[1],1,'#4ade80');}})],
 [K('voiture',2.0,-.25),auVolant({who:'heros',vit:.42,monde:t=>({...CH,v:15,repete:[CONES(2.1)],objets:[auto(0,()=>11+t*2.6,'bleu',{feux:1})]})})]],
 tags([['LAISSE DE L’ESPACE','oui',K('espace',1.0,-.35),K('voiture',2.0,-.25)],['AVEC LA VOITURE DEVANT','oui',K('voiture',2.0,-.15)]])),
// 9. pluie, brouillard
plans3([[0,auVolant({who:'heros',vit:.38,monde:t=>({...CH,temps:'pluie',v:14,repete:[CONES(2.1)],objets:[auto(0,()=>13,'bleu',{feux:1})]})})],
 [K('brouillard',1.2,-.25),auVolant({who:'heros',vit:.32,monde:t=>({...CH,temps:'brouillard',v:11,vis:20,repete:[CONES(2.1)],objets:[auto(0,()=>13,'bleu',{feux:1})]})})],
 [K('augmente',2.0,-.15),cabine({who:'heros',v:12,ex:'ferme',temps:'brouillard',monde:AUT,cam:[{z:1.04},{x:540,y:900,z:1.18}]})]],
 tags([['PLUIE OU BROUILLARD ?','alerte',.2,K('augmente',2.0,-.15)],['ENCORE PLUS DE VIGILANCE','oui',K('augmente',2.0)]])),
// 10. allure adaptée jusqu'au bout
plans3([[0,ralentir({de:.46,a:.42,lim:.55,monde:CH})],
 [K('jusqua',1.6,-.15),poursuite({z:5.2,monde:t=>({...CH,v:15,repete:[CONES(2.1,{n:9})],objets:[cam(4.2,()=>27-t*6)]}),etat:{feux:1}})]],
 tags([['ALLURE ADAPTÉE','oui',K('allure',.7,-.3),K('jusqua',1.6,-.15)],['JUSQU’À LA FIN DES TRAVAUX','oui',K('jusqua',1.6)]])),
// 11. ouvriers à quelques mètres
plans3([[0,signal([{k:'limite',n:90,temp:1,x:540,y:800,s:520}],{v:16,monde:CH})],
 [K('xouvriers',2.4,-.35),profil({sol:1190,ech:185,cam:[{z:1},{x:540,y:1000,z:1.05}],d:(c,t,Y,E)=>{for(const [x0,col,v] of [[-700,'bleu',560],[-1500,'gris',560],[-2300,'rouge',560]])autoPr3(c,MD(x0+t*v+900,2400)-500,Y+18,E,col,{rot:ROT(6)});for(let i=0;i<5;i++)cone3(c,60+i*250,Y+150,190);}})],
 [K('metres',4.2,-.7),plan3({fond:(c,t)=>{flou3(c,3,f=>monde3(f,TNOW,{...CH,H:700,v:0,cx:-2.5,objets:[{x:-3,z:()=>5+MD(t*11,34),d:(c,x,y,s)=>autoAr3(c,x,y,s,'bleu',{feux:1})},{x:.4,z:()=>4+MD(t*11+16,34),d:(c,x,y,s)=>autoAr3(c,x,y,s,'gris',{feux:1})}],repete:[CONES(2.2)]}));},lum:'jour',cam:[{z:1},{x:600,y:1000,z:1.07}],persos:[(t)=>PE('ouvrier',690,250,640,{turn:-.35,ex:'neutre',R:{to:[.5,1.3],hand:'rest',ang:-2.4},L:{to:[-.6,1.2],hand:'grip',ang:.0,objet:(c,p,an,u)=>{c.save();c.translate(p[0],p[1]);c.rotate(.1);dr(c,-.05*u,-1.6*u,.1*u,3.9*u,'#a8703c');const k=new Path2D();k.moveTo(-.26*u,2.2*u);k.lineTo(.26*u,2.2*u);k.lineTo(.2*u,2.85*u);k.quadraticCurveTo(0,3.05*u,-.2*u,2.85*u);k.closePath();forme(c,k,'#97a3b2','#4c5667',.03*u);c.restore();}}})],
   devant:(c)=>{cone3(c,180,1660,420);cone3(c,980,1700,440);}})]],
 tags([['RESPECTE LES LIMITATIONS','oui',.15,K('xouvriers',2.4,-.35)],['DES OUVRIERS À QUELQUES MÈTRES','alerte',K('xouvriers',2.4,-.2)]])),
// 12. ne pas se laisser distraire
plans3([[0,cabine({who:'heros',v:16,monde:CH,persos:[t=>({who:'heros',x:540,u:360,haut:560,ex:'doute',turn:.75*ease(clamp(t/.7)),gaze:[.9*ease(clamp(t/.5)),.05]})],cam:[{z:1.02},{x:560,y:880,z:1.16}]})],
 [K('engins',1.4,-.2),auVolant({who:'heros',vit:.45,cam:[{x:640,y:860,z:1.2},{x:800,y:760,z:1.5}],monde:t=>({...CH,v:12,repete:[CONES(2.1)],objets:[cam(3.6,()=>Math.max(9,16-t*3))]}),hud:(c,t)=>tampon3(c,250,640,140,'non',t-.35)})],
 [K('garde',2.9,-.2),cabine({who:'heros',v:16,monde:CH,persos:[t=>({who:'heros',x:540,u:360,haut:560,ex:'ferme',turn:.5*(1-ease(clamp(t/.35))),gaze:[0,0]})],cam:[{z:1.04},{x:540,y:860,z:1.24}],hud:(c,t)=>tampon3(c,850,620,130,'oui',t-.4)})]],
 tags([['NE TE LAISSE PAS DISTRAIRE','non',K('xdistraire',.85,-.4),K('garde',2.9,-.2)],['LES YEUX SUR LA ROUTE','oui',K('garde',2.9,-.05)]])),
// 13. chacun son tour
plans3([[0,dessus3({v:0,voies:[],L:[-4.2,4.2],ech:112,cam:[{z:1},{x:540,y:900,z:1.05}],sol:(c,t,M,E)=>{c.fillStyle='#fff';for(let i=0;i<4;i++)c.fillRect(M(-.07,0)[0],M(0,1.6+i*2.2)[1],16,130);},
   d:(c,t,M,E)=>{for(const g of [-1,1])for(let i=0;i<9;i++){const y=1.5-i*1.25,x=y>-3.4?lerp(1.95,3.9,clamp((y+3.4)/4.9)):1.95,[X,Y]=M(g*x,y);c.fillStyle='rgba(20,10,30,.3)';c.beginPath();c.arc(X+7,Y+9,29,0,TAU);c.fill();c.fillStyle='#ff7a2a';c.beginPath();c.arc(X,Y,27,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(X,Y,17,0,TAU);c.fill();c.fillStyle='#ff7a2a';c.beginPath();c.arc(X,Y,9,0,TAU);c.fill();}
    [['bleu',-1],['orange',1],['gris',-1],['rouge',1],['blanc',-1],['vert',1]].forEach(([k,g],i)=>{const y=-3.2+i*3.4-t*2.5,X=q=>g*2.05*ease(clamp((q+2.6)/4.4)),dx=X(y-.3)-X(y+.3);autoDe3(c,...M(X(y),y),E*.72,Math.atan2(dx,.6),k,{cligno:y<3.6&&y>-2?-g:0});});}})]],
 tags([['DEUX VOIES SE REJOIGNENT','info',.15,K('chacun',2.3,-.3)],['CHACUN SON TOUR, SANS FORCER','oui',K('chacun',2.3,-.2)]])),
// 14. fin
fin3('heros',{fond:'routejour',lum:'jour'},[['Lis la signalisation temporaire','oui'],['Ralentis tôt, change de voie tôt','oui'],['Gyrophares : vigilance maximale','alerte'],['Distances et allure jusqu’au bout','oui']]),
];
