/* STYLE3 OUTILS3 */
['tard','interdit','demi-tour','dangereuse'].forEach(w=>RED_W.add(w));
['poursuivre','recalculer','panneaux','voie','cède','itinéraire','kilomètres'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour','salon']);
const F2=(o={})=>({who:'femme',x:540,u:350,haut:575,...o});
const auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,o)});
const port=(k,o={})=>(c,x,y,s)=>portique3(c,x,y,s,k,o);
// autoroute vue du dessus avec sortie à droite ; y0 = pointe
const SORT=(y0,o={})=>dessus3({v:0,ech:96,L:[-5.4,3.6],voies:[-1.8,1.7],cam:[{z:1},{x:560,y:920,z:1.06}],...o,d:(c,t,M,E,d)=>{const f=bretelle3(c,M,E,y0,{x:1.8});o.d(c,t,M,E,f,d);}});
const VOIT='jaune';
const SCENES=[
// 1. accroche
plans3([[0,SORT(-1,{d:(c,t,M,E)=>{autoDe3(c,...M(-3.6,9-t*6),E*.92,0,'gris');autoDe3(c,...M(0,6.5-t*5.2),E*.92,0,VOIT);}})],
 [1.9,cabine({v:26,monde:AUT,col:VOIT,yc:1640,persos:[t=>({who:'femme',x:540,u:315,haut:690,ex:'choc',turn:-.55*ease(clamp(t/.4)),gaze:[-.8*ease(clamp(t/.3)),0]})],cam:[{z:1},{x:540,y:960,z:1.06}]})]],
 (c,t)=>accroche3(c,t,['tu ratais ta sortie','sur l’autoroute ?'])),
// 2. la sortie aperçue trop tard
plans3([[0,auVolant({who:'femme',vit:.62,cam:[{x:540,y:960,z:1.02},{x:620,y:880,z:1.18}],monde:t=>({...AUT,v:24,objets:[fixe(7.2,t,2.3,6.5,14,port('droite',{mat:2.2})),auto(-3.7,()=>14,'gris')]})})],
 [K('tard',1.8,-.2),cabine({v:26,monde:AUT,col:VOIT,persos:[t=>F2({ex:'choc',turn:-.6*(1-ease(clamp((t-.9)/.4))),gaze:[-.9*(1-ease(clamp((t-.9)/.4))),0]})],cam:[{z:1.04},{x:540,y:880,z:1.2}]})]],
 tags([['TA SORTIE','info',K('sortie',.93,-.3),K('tard',1.8,-.2)],['TU L’APERÇOIS TROP TARD','alerte',K('tard',1.8,-.05)]])),
// 3. reculer est interdit, même sur la bande d'arrêt
plans3([[0,SORT(3.2,{d:(c,t,M,E)=>{autoDe3(c,...M(-3.6,MD(9-t*15,30)-13),E*.92,0,'gris');const y=-3+clamp((t-.5)/2)*1.4;autoDe3(c,...M(0,y),E*.92,0,VOIT,{stop:1});const [x,Y]=M(0,y+2.7);fleche3(c,[0,1,2,3,4,5,6].map(i=>[x,Y+i*34]),'#e8373d',26,ease(clamp((t-.4)/.6)));},hud:(c,t)=>tampon3(c,800,560,150,'non',t-V3(K('interdit',2.19,-.2)))})],
 [K('meme',2.7,-.2),SORT(3.4,{L:[-5.4,3.6],cam:[{x:640,y:900,z:1.04},{x:680,y:880,z:1.14}],d:(c,t,M,E)=>{camDe3(c,...M(-3.6,MD(9-t*13,34)-15),E*.95);autoDe3(c,...M(0,MD(2-t*15,30)-13),E*.92,0,'bleu');const y=-3.4+clamp(t/2.4)*1.6;autoDe3(c,...M(2.75,y),E*.88,0,VOIT,{stop:1,warn:1});const [x,Y]=M(2.75,y+2.6);fleche3(c,[0,1,2,3,4].map(i=>[x,Y+i*34]),'#e8373d',24,ease(clamp((t-.2)/.5)));},hud:(c,t)=>tampon3(c,360,560,150,'non',t-.35)})]],
 tags([['REVENIR EN ARRIÈRE : INTERDIT','non',K('interdit',2.19,-.9),K('meme',2.7,-.2)],['MÊME SUR LA BANDE D’ARRÊT','non',K('meme',2.7,-.05)]])),
// 4. pas de demi-tour
plans3([[0,dessus3({v:0,ech:96,L:[-5.4,5.4],voies:[],cam:[{z:1},{x:540,y:900,z:1.06}],sol:(c,t,M,E)=>{c.fillStyle='#7dbb5c';for(const [a,b] of [[-12,-1.6],[2.4,14]]){const [x,y]=M(-.7,a);c.beginPath();c.roundRect(x,y,1.4*E,(b-a)*E,40);c.fill();c.fillStyle='#e3e8ee';for(const g of [-.72,.62])c.fillRect(M(g,0)[0],y,.1*E,(b-a)*E);c.fillStyle='#7dbb5c';}c.fillStyle='#fff';for(const x of [-3,3])for(let i=-1;i<9;i++)c.fillRect(M(x,0)[0],i*300,14,150);},
   d:(c,t,M,E)=>{autoDe3(c,...M(-4.2,MD(t*14,32)-15),E*.86,Math.PI,'rouge');autoDe3(c,...M(-1.9,MD(t*14+15,32)-15),E*.86,Math.PI,'gris');autoDe3(c,...M(1.9,5.6-1.6*eout(clamp(t/1.4))),E*.86,0,VOIT,{cligno:-1,stop:1});const P=[];for(let i=0;i<=22;i++){const a=i/22*Math.PI;P.push(M(1.9-1.9+1.9*Math.cos(a),1.2-1.7*Math.sin(a)));}for(let i=1;i<9;i++)P.push(M(-1.9,1.2+i*.35));fleche3(c,P,'#e8373d',28,ease(clamp((t-.4)/.9)));},hud:(c,t)=>tampon3(c,540,470,150,'non',t-1.2)})],
 [K('ouverture',3.0,-.3),cabine({v:18,monde:AUT,col:VOIT,persos:[t=>F2({ex:'ferme',turn:.55*(1-ease(clamp((t-.7)/.4))),gaze:[.8*(1-ease(clamp((t-.6)/.3))),0],tilt:.09*Math.sin((t-.9)*7)*clamp((t-.9)*4)*clamp((1.9-t)*4)})],cam:[{z:1.02},{x:540,y:900,z:1.14}]})]],
 tags([['NE FAIS PAS DEMI-TOUR','non',K('demitour',.71,-.4),K('ouverture',3.0,-.3)],['MÊME SI TU VOIS UNE OUVERTURE','non',K('ouverture',3.0,-.15)]])),
// 5. continuer, recalculer à la prochaine sortie
plans3([[0,poursuite({col:VOIT,z:5,monde:t=>({...AUT,v:22,objets:[auto(-3.7,()=>10+t*2,'gris')]}),etat:{}})],
 [K('recalculer',1.9,-.3),gTel('routejour','',{ecran:carteGPS({vieux:1,nouv:t=>ease(clamp((t-.4)/.9))})})],
 [K('prochaine',3.2,-.25),SORT(-1.5,{d:(c,t,M,E,f)=>{const q=ease(clamp((t-.1)/1.6))*.72,[x,y,a]=f(q);autoDe3(c,...M(x,y),E*.92,a,VOIT,{cligno:1});autoDe3(c,...M(-3.6,4-t*6),E*.92,0,'gris');}})]],
 tags([['POURSUIS TON TRAJET','oui',K('poursuivre',.66,-.3),K('prochaine',3.2,-.25)],['SORS À LA PROCHAINE','oui',K('prochaine',3.2,-.1)]])),
// 6. bifurcation : lire les panneaux tôt
plans3([[0,auVolant({who:'femme',vit:.58,monde:t=>({...AUT,v:22,objets:[fixe(6.6,t,3.4,7,12,port('deux',{mat:2.4})),auto(0,()=>26,'bleu')]})})],
 [K('panneaux',2.78,-.5),plan3({par:1,vig:.3,cam:[{z:1.02},{x:540,y:860,z:1.12}],fond:(c,t)=>{flou3(c,5,f=>monde3(f,TNOW,{...AUT,H:940,v:16}));},devant:(c,t)=>{const k=ressort(t/.5);portique3(c,540,1700+(1-k)*200,330,'deux',{mat:2.45});},hud:(c,t)=>tampon3(c,880,1060,110,'oui',t-.5)})]],
 tags([['UNE BIFURCATION ARRIVE','info',.2,K('panneaux',2.78,-.5)],['LIS LES PANNEAUX TÔT','oui',K('panneaux',2.78,-.35)]])),
// 7. se placer sur la bonne voie avant la séparation
plans3([[0,SORT(-4.4,{cam:[{z:1},{x:560,y:900,z:1.05}],d:(c,t,M,E,f)=>{const q=ease(clamp((t-.5)/1.4));if(t<2.3){autoDe3(c,...M(lerp(-1.75+1.75,1.8,q)-.0,5.5-t*2.1),E*.92,.3*Math.sin(q*Math.PI),VOIT,{cligno:1});}else{const [x,y,a]=f(clamp(.24+(t-2.3)*.17));const y1=5.5-2.3*2.1;autoDe3(c,...M(x,Math.min(y,y1)),E*.92,a,VOIT,{cligno:1});}autoDe3(c,...M(-3.6,2-t*2.4),E*.92,0,'gris');}})],
 [K('separation',3.2,-.3),auVolant({who:'femme',vit:.5,cam:[{x:540,y:960,z:1.02},{x:600,y:900,z:1.12}],volant:t=>.14*ease(clamp(t/.8)),monde:t=>({...AUT,v:17,courbe:lerp(0,2.2,clamp(t/1.2)),voies:[-1.85],bord:[-1.9,3.6],pleines:[-1.6,3.1],glissieres:[-2.3],objets:[fixe(4.6,t,1.9,6,14,port('haut',{mat:2.4,pieds:[0]}))].slice(1)})})]],
 tags([['PLACE-TOI SUR LA BONNE VOIE','oui',K('voie',.93,-.5),K('separation',3.2,-.3)],['AVANT LA SÉPARATION','oui',K('separation',3.2,-.15)]])),
// 8. entrer sur l'autoroute : céder le passage
plans3([[0,cabine({v:14,monde:AUT,col:VOIT,persos:[t=>F2({ex:'neutre',turn:.6*ease(clamp((t-.3)/.4)),gaze:[.8*ease(clamp((t-.2)/.3)),0]})],cam:[{z:1.02},{x:540,y:900,z:1.12}]})],
 [K('cede',1.9,-.35),SORT(-34,{L:[-5.4,3.6],d:(c,t,M,E)=>{const g=bretelle3(c,M,E,1.6,{x:1.8,entree:1});for(const [k,y0] of [['bleu',5.4],['gris',11]])autoDe3(c,...M(0,y0-t*6.4),E*.92,0,k);const q=lerp(.86,.52,eout(clamp(t/1.6)))-.5*ease(clamp((t-1.7)/1.2)),[x,y,a]=g(clamp(q));autoDe3(c,...M(x,y),E*.92,-Math.abs(a)*1.0,VOIT,{cligno:-1,stop:t<1.6});const [X,Y]=M(3.9,-1.6),k=ressort((t-.3)/.4);if(t>.3){c.save();c.translate(X,Y);c.scale(k*96,k*96);c.lineJoin='round';pol(c,[[0,.95],[-1,-.7],[1,-.7]],'#e02b33');c.strokeStyle='#e02b33';c.lineWidth=.24;c.beginPath();c.moveTo(0,.95);c.lineTo(-1,-.7);c.lineTo(1,-.7);c.closePath();c.stroke();pol(c,[[0,.6],[-.68,-.5],[.68,-.5]],'#fff');c.restore();}},sortSans:1})]],
 tags([['EN REJOIGNANT L’AUTOROUTE','info',.2,K('cede',1.9,-.35)],['CÈDE LE PASSAGE','oui',K('cede',1.9,-.2)]])),
// 9. préparer l'itinéraire avant
plans3([[0,gTel('salon','',{ecran:carteGPS({nouv:t=>ease(clamp((t-.35)/.7))})})],
 [K('avant9',1.35,-.1),plan3({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>PE('femme',540,335,560,{ex:'sourire',gaze:[.5,.6],turn:.12,R:{to:[.62,1.0],hand:'grip',ang:-2.35,...TEL(null,-.1)}})]})]],
 tags([['PRÉPARE TON ITINÉRAIRE','oui',K('itineraire',.77,-.5),K('avant9',1.35,-.1)],['AVANT DE PRENDRE LA ROUTE','oui',K('avant9',1.35)]])),
// 10. quelques kilomètres de plus plutôt qu'un danger
plans3([[0,cabine({v:18,monde:AUT,col:VOIT,persos:[F2({ex:'sourire'})],cam:[{z:1.02},{x:540,y:900,z:1.1}]})],
 [K('manoeuvre',2.3,-.35),dessus3({v:0,ech:100,L:[-5.4,3.6],voies:[-1.8,1.7],cam:[{z:1.02},{x:540,y:900,z:1.1}],d:(c,t,M,E)=>{const f=bretelle3(c,M,E,3,{x:1.8});const q=ease(clamp((t-.1)/.8));autoDe3(c,...M(-.3+q*1.6,-1.8+q*.5),E*.92,.95*q,VOIT,{stop:1});camDe3(c,...M(-.1,lerp(12,6.6,eout(clamp(t/1.2)))),E*.95);},hud:(c,t)=>tampon3(c,300,560,150,'non',t-.35)})]],
 tags([['QUELQUES KILOMÈTRES DE PLUS','oui',K('kilometres',.55,-.3),K('manoeuvre',2.3,-.35)],['PLUTÔT QU’UN DANGER','non',K('manoeuvre',2.3,-.2)]])),
// 11. pas de coup de frein, pas de ligne blanche franchie
plans3([[0,pied({who:'femme',k:t=>.2+.8*clamp((t-.3)/.18),marque:'non',tm:.5})],
 [K('franchis',1.6,-.2),SORT(1.2,{cam:[{x:600,y:920,z:1.04},{x:640,y:900,z:1.16}],d:(c,t,M,E)=>{c.fillStyle='rgba(255,255,255,.92)';for(let i=0;i<7;i++){const y=-2.4-i*1.1,w=.35+i*.35;c.save();c.translate(...M(3.55,y));c.transform(1,-.5,0,1,0,0);c.fillRect(-.1*E,0,w*E,.3*E);c.restore();}const q=ease(clamp((t-.2)/1.3));autoDe3(c,...M(lerp(0,3.4,q),1.6-t*2.4),E*.92,.62*Math.sin(clamp(q*.8)*Math.PI*.62),VOIT,{cligno:1});autoDe3(c,...M(-3.6,3-t*3),E*.92,0,'gris');},hud:(c,t)=>tampon3(c,320,560,150,'non',t-.7)})]],
 tags([['NE FREINE PAS BRUSQUEMENT','non',.3,K('franchis',1.6,-.2)],['NE FRANCHIS PAS LES LIGNES BLANCHES','non',K('franchis',1.6,-.05)]])),
// 12. ne jamais reculer
plans3([[0,SORT(3.2,{cam:[{x:600,y:940,z:1.06},{x:620,y:940,z:1.16}],d:(c,t,M,E)=>{const y=-2.6+clamp((t-.2)/2)*1.2;autoDe3(c,...M(1.8,y),E*.92,0,VOIT,{stop:1});const [x,Y]=M(1.8,y+2.6);fleche3(c,[0,1,2,3,4].map(i=>[x,Y+i*34]),'#e8373d',26,ease(clamp((t-.2)/.5)));autoDe3(c,...M(-1.8-1.8,MD(9-t*15,30)-13),E*.92,0,'bleu');},hud:(c,t)=>tampon3(c,320,560,150,'non',t-.45)})],
 [K('dangereux12',2.4,-.3),auVolant({who:'heros',vit:.62,cam:[{x:540,y:960,z:1.02},{x:540,y:880,z:1.2}],monde:t=>({...AUT,v:26,objets:[auto(0,()=>Math.max(4.4,26-t*17),VOIT,{stop:1})]}),hud:(c,t)=>{}})]],
 tags([['NE RECULE JAMAIS','non',K('xrecule',.36,-.1),K('meme12',1.1,-.1)],['MÊME DE QUELQUES MÈTRES','non',K('meme12',1.1)]])),
// 13. fin
fin3('femme',{fond:'routejour',lum:'jour'},[['Sortie ratée : continue','oui'],['Ni marche arrière, ni demi-tour','non'],['Panneaux tôt, bonne voie tôt','oui'],['Itinéraire préparé avant de partir','oui']]),
];
