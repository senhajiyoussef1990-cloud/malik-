/* STYLE3 OUTILS3 */
['problème'].forEach(w=>RED_W.add(w));
['vérifié','sécurité','usure','pression','constructeur','réglage','contrôle','entretien'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour','quartier','garage']);
const COL='rouge';
const pose=(t,t0,h=520)=>-(1-eout(clamp((t-t0)/.35)))*h;
const FE=(o={})=>({who:'femme',x:540,u:350,haut:575,...o});
// gros plan de pneu dans la rue
const GP=(dessin,o={})=>gros({fond:'quartier',flou:14,lum:'jour',cam:[{z:1},{z:1.08}],...o},(c,t,d)=>{dr(c,-200,1180,1500,1000,'#646c7c');dr(c,-200,1180,1500,16,'#7d8696');dessin(c,t,d);});
const aile=(c,y=0)=>{const [a,b]=CAR3[COL],p=P2(`M-200 ${300+y} L1300 ${300+y} L1300 ${1010+y} L1010 ${1010+y} C1000 ${680+y} 800 ${520+y} 540 ${520+y} C280 ${520+y} 80 ${680+y} 70 ${1010+y} L-200 ${1010+y} Z`);c.fillStyle='#10131c';c.beginPath();c.arc(540,860+y,440,0,TAU);c.fill();forme(c,p,lg(c,0,300+y,0,1010+y,[[0,a],[1,b]]),b,16);c.fillStyle='rgba(255,255,255,.25)';c.fillRect(-200,330+y,1500,16);};
// manomètre relié à la valve
const mano=(c,k,lim=.72,x=820,y=960)=>{c.strokeStyle='#232a38';c.lineWidth=24;c.lineCap='round';c.beginPath();c.moveTo(560,1010);c.bezierCurveTo(640,1160,760,1200,x-10,y+100);c.stroke();dr(c,546,985,30,44,'#c9a23c',8);compteur3(c,x,y,165,k,{lim});};
const VR=(c,x,y,s,a)=>valise3(c,x,y,s,'#e5484d','#9c2229',a),VV=(c,x,y,s,a)=>valise3(c,x,y,s,'#3fae7a','#1f6f4a',a),SJ=(c,x,y,s,a)=>sac3(c,x,y,s,'#ffc533','#b27f0a',a),SV=(c,x,y,s,a)=>sac3(c,x,y,s,'#8a63d2','#563a92',a);
const trad=(k,tem,o={})=>gros({fond:'garage',flou:12,lum:'jour',cam:[{z:1},{z:1.07}],...o},(c,t,d)=>{bande3(c,540,880,620,1240,typeof k==='function'?k(t):k,typeof tem==='function'?tem(t):tem||0,0);if(o.plus)o.plus(c,t,d);});
const SCENES=[
// 1. accroche
plans3([[0,GP((c,t)=>{const k=lerp(.8,.1,ease(clamp(t/1.4)));aile(c,60*(1-k)-30);pneuSol3(c,540,1230,370,k,.3);})],
 [1.75,cabine({v:16,col:COL,yc:1640,persos:[FE({u:315,haut:690,ex:'inquiet'})],cam:[{x:540,y:960,z:1},{x:540,y:1000,z:1.07}]})]],
 (c,t)=>accroche3(c,t,['tes pneus étaient','mal gonflés ?'])),
// 2. départ en vacances, voiture chargée
plans3([[0,malle3({col:COL,fond:'quartier',d:(c,t)=>{VR(c,300,960,.7,0);VV(c,610,965,.68);SJ(c,520,720,.85,.04);SV(c,800,1020+pose(t,.3),.5,-.1);}})],
 [K('astu',2.6,-.2),GP((c,t)=>{aile(c,10);pneuSol3(c,540,1230,370,.45,.3);},{cam:[{z:1},{x:540,y:940,z:1.14}]})]],
 tags([['DÉPART EN VACANCES','info',.2,K('astu',2.6,-.2)],['AS-TU VÉRIFIÉ TES PNEUS ?','alerte',K('astu',2.6,-.05)]])),
// 3. leur entretien, ta sécurité
plans3([[0,GP((c,t)=>{aile(c,-20);pneuSol3(c,540,1230,370,1,.3);mano(c,lerp(.1,.58,ease(clamp((t-.2)/.8))));},{})],
 [K('securite',2.1,-.25),poursuite({col:COL,z:4.6,monde:{v:20},etat:{}})]],
 tags([['LEUR ENTRETIEN','info',.2,K('securite',2.1,-.25)],['C’EST TA SÉCURITÉ','oui',K('securite',2.1,-.1)]])),
// 4. état et usure
plans3([[0,GP((c,t)=>{aile(c,-20);pneuSol3(c,540,1230,370,1,.3);},{sur:(c,t)=>{const x=lerp(260,560,ease(clamp(t/1.2)));loupe3(c,x,820,190);}})],
 [K('usure',1.94,-.25),trad(t=>lerp(1,.35,ease(clamp((t-.1)/.6))),0)]],
 tags([['VÉRIFIE LEUR ÉTAT','oui',.1,K('usure',1.94,-.25)],['ET LEUR USURE','oui',K('usure',1.94,-.1)]])),
// 5. recommandations du constructeur
plans3([[0,gros({fond:'quartier',flou:14,lum:'jour',cam:[{z:1},{z:1.08}]},(c,t)=>{const k=1-eout(clamp(t/.4));notice3(c,540,900+k*600,1.55,()=>{c.save();c.translate(-150,-20);pneu3(c,0,0,96,.2);c.restore();});})],
 [K('pression',3.02,-.55),GP((c,t)=>{aile(c,-20);pneuSol3(c,540,1230,370,1,.3);mano(c,lerp(.2,.58,ease(clamp((t-.1)/.8))));},{marque:'oui',mx:860,my:560,tm:.9})]],
 tags([['CONSULTE LE CONSTRUCTEUR','oui',.2,K('pression',3.02,-.55)],['POUR LA BONNE PRESSION','oui',K('pression',3.02,-.4)]])),
// 6. chargement important, autre réglage
plans3([[0,profil({sol:1210,ech:215,v:0,glissiere:false,d:(c,t,Y,E)=>{const n=[.1,.35,.6].filter(q=>t>q+.25).length,y=Y+60+n*6;for(const q of [-1.3,1.28])pneu3(c,540+q*E,Y+60-.33*E,.34*E,0);autoPr3(c,540,y,E,COL,{});VR(c,300,y-1.86*E+pose(t,.1),.62);VV(c,500,y-1.86*E+pose(t,.35),.6);SJ(c,400,y-2.62*E+pose(t,.6),.7);}})],
 [K('reglage',2.75,-.6),GP((c,t)=>{aile(c,0);pneuSol3(c,540,1230,370,lerp(.7,1,ease(clamp((t-.2)/.7))),.3);mano(c,lerp(.46,.66,ease(clamp((t-.2)/.7))),.8);},{})]],
 tags([['VOITURE TRÈS CHARGÉE ?','alerte',.2,K('reglage',2.75,-.6)],['LA PRESSION PEUT CHANGER','oui',K('reglage',2.75,-.45)]])),
// 7. avant un long déplacement
plans3([[0,profil({sol:1200,ech:205,v:0,glissiere:false,d:(c,t,Y,E)=>{autoPr3(c,540,Y+60,E,COL,{});for(const [i,q] of [[0,-1.3],[1,1.28]])ok3p(c,540+q*E,Y-60-.33*E-150,78,t-.35-i*.35);}})],
 [K('avant7',1.35,-.2),auVolant({who:'femme',vit:.45,monde:{v:22,objets:[{x:-3.7,z:()=>26,d:(c,x,y,s)=>autoAr3(c,x,y,s,'blanc')}]}})]],
 tags([['AVANT UN LONG TRAJET','info',.15,K('avant7',1.35,-.2)],['CONTRÔLE TOUT ÇA','oui',K('avant7',1.35,-.05)]])),
// 8. entretien régulier plutôt que panne
plans3([[0,plan3({fond:'garage',flou:5,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('meca',560,270,640,{ex:'sourire',turn:-.2,gaze:[-.3,.6],R:{to:[.5,1.12],hand:'grip',ang:-2.4},L:{to:[-.5,1.12],hand:'grip',ang:-.74},apres:(c,R)=>{const [x,y]=R.cou;pneu3(c,x,y+1.35*R.u,.62*R.u,t*.5);}})]})],
 [K('decouverte',2.5,-.35),profil({sol:1190,ech:200,v:t=>-2*Math.pow(1-clamp(t/.8),2),d:(c,t,Y,E,d,D)=>{autoPr3(c,540,Y+64,E,COL,{warn:1,rot:-D/.345});c.fillStyle='#1d212c';c.beginPath();c.ellipse(540+1.28*E,Y+58,.44*E,.09*E,0,0,TAU);c.fill();},hud:(c,t)=>tampon3(c,850,620,130,'non',t-.5)})]],
 tags([['UN ENTRETIEN RÉGULIER','oui',.2,K('decouverte',2.5,-.35)],['PLUTÔT QU’UNE MAUVAISE SURPRISE','alerte',K('decouverte',2.5,-.2)]])),
// 9. mesurer à froid
plans3([[0,GP((c,t)=>{aile(c,-20);pneuSol3(c,540,1230,370,1,.3);mano(c,lerp(.1,.58,ease(clamp((t-.2)/.8))));flocon3(c,250,560,96,t*.3);},{})],
 [K('avant9',1.6,-.15),profil({sol:1200,ech:205,v:0,glissiere:false,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,COL,{}),hud:(c,t)=>tampon3(c,540,640,130,'oui',t-.3)})]],
 tags([['MESURE LA PRESSION À FROID','oui',.15,K('avant9',1.6,-.15)],['AVANT DE ROULER','oui',K('avant9',1.6)]])),
// 10. l'étiquette : portière ou trappe
plans3([[0,gros({fond:'quartier',flou:14,lum:'jour',cam:[{z:1},{x:560,y:920,z:1.14}]},(c,t)=>{const [a,b]=CAR3[COL];dr(c,-200,-200,1500,2400,'#232a3c');dr(c,-200,1180,560,900,'#3a4560',60);const q=P2('M330 -200 L760 -200 L820 2200 L330 2200 Z');forme(c,q,lg(c,330,0,820,0,[[0,b],[.3,a],[1,a]]),b,16);dr(c,372,-200,16,2400,'rgba(255,255,255,.28)');for(const y of [470,1240]){dr(c,560,y,120,120,'#c9d1db',20);dr(c,594,y+26,52,68,'#5b6576',12);}etiquette3(c,574,860,.98);const p=P2('M900 -200 L1300 -200 L1300 2200 L960 2200 Z');forme(c,p,'#8f2027','#5e1014',14);})],
 [K('trappe',3.75,-.4),gros({fond:'quartier',flou:14,lum:'jour',cam:[{z:1},{z:1.08}]},(c,t)=>{const [a,b]=CAR3[COL];c.fillStyle=lg(c,0,0,0,1900,[[0,a],[1,b]]);c.fillRect(-200,-200,1500,2400);dr(c,-200,360,1500,18,'rgba(255,255,255,.28)');const p=new Path2D();p.roundRect(250,560,480,560,60);forme(c,p,'#1a1f2b','#0d1018',16);c.fillStyle='#39425a';c.beginPath();c.arc(490,840,170,0,TAU);c.fill();c.fillStyle='#1d212c';c.beginPath();c.arc(490,840,140,0,TAU);c.fill();dr(c,400,812,180,56,'#5b6576',20);const k=eout(clamp((t-.05)/.4)),q=P2(`M730 580 L${730+300*k} 540 L${730+300*k} 1150 L730 1100 Z`);forme(c,q,b,'#5e1014',14);if(k>.6){c.save();c.translate(880,840);c.scale(.62,.8);etiquette3(c,0,0,1);c.restore();}})]],
 tags([['LES VALEURS ?','info',.2,K('portiere',2.7,-1.0)],['PORTIÈRE OU TRAPPE À CARBURANT','oui',K('portiere',2.7,-.85)]])),
// 11. rainures et témoins d'usure
plans3([[0,trad(1,0,{plus:(c,t)=>{const y=lerp(560,1000,ease(clamp(t/1.6)));for(const q of [-.27,0,.27]){c.strokeStyle='#4ade80';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(540+q*620,540);c.lineTo(540+q*620,540+(y-460)*clamp((t-.3)/.8));c.stroke();}}})],
 [K('temoins',2.1,-.2),trad(.4,t=>.6+.4*Math.sin(TNOW*7),{cam:[{x:540,y:900,z:1.12},{x:540,y:940,z:1.24}],sur:(c,t)=>{const y=880+.145*1240;c.save();c.strokeStyle='#ffd35a';c.lineWidth=14;c.globalAlpha=clamp((t-.15)/.2);for(const q of [-.27,0,.27]){c.beginPath();c.arc(540+q*620,y,64+4*Math.sin(TNOW*7),0,TAU);c.stroke();}c.restore();}})]],
 tags([['CONTRÔLE LES RAINURES','oui',.2,K('temoins',2.1,-.2)],['GRÂCE AUX TÉMOINS D’USURE','oui',K('temoins',2.1,-.05)]])),
// 12. flanc abîmé
plans3([[0,GP((c,t)=>{const k=ease(clamp((t-.25)/.4));aile(c,-20);pneuSol3(c,540,1230,370,1,.3,{sur:(c,x,y,r)=>{c.save();c.translate(x+Math.cos(-.5)*r*.86,y+Math.sin(-.5)*r*.86);c.scale(k,k);const p=new Path2D();p.ellipse(0,0,86,66,-.5,0,TAU);forme(c,p,'#333a4b','#0c0f16',10);c.fillStyle='rgba(255,255,255,.25)';c.beginPath();c.ellipse(-22,-22,26,14,-.5,0,TAU);c.fill();c.restore();}});},{})],
 [K('coupure',.85,-.1),GP((c,t)=>{const k=clamp((t-.1)/.4);aile(c,-20);pneuSol3(c,540,1230,370,1,.3,{sur:(c,x,y,r)=>{c.strokeStyle='#e8373d';c.lineWidth=20;c.lineCap=c.lineJoin='round';c.beginPath();const P=[[.62,-.52],[.72,-.42],[.7,-.3],[.82,-.22],[.8,-.1]].slice(0,2+Math.round(3*k));P.forEach(([a,b],i)=>i?c.lineTo(x+a*r,y+b*r):c.moveTo(x+a*r,y+b*r));c.stroke();}});},{cam:[{x:600,y:900,z:1.1},{x:640,y:880,z:1.2}]})],
 [K('verifiee',3.75,-.75),plan3({fond:'garage',flou:5,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('meca',540,280,630,{ex:'ferme',tilt:.06,gaze:[.1,.8],R:{to:[.52,1.12],hand:'grip',ang:-2.4},L:{to:[-.52,1.12],hand:'grip',ang:-.74},apres:(c,R)=>{const [x,y]=R.cou;pneu3(c,x,y+1.4*R.u,.66*R.u,t*.8);}})],hud:(c,t)=>tampon3(c,850,620,120,'oui',t-.5)})]],
 tags([['UN FLANC ABÎMÉ ?','alerte',.2,K('verifiee',3.75,-.75)],['FAIS-LE VÉRIFIER PAR UN PRO','oui',K('verifiee',3.75,-.6)]])),
// 13. roue de secours
plans3([[0,malle3({col:COL,fond:'quartier',d:(c,t)=>{c.save();c.translate(0,190*(1-eout(clamp(t/.4))));dr(c,250,1000,580,120,'#2b3348',40);pneu3(c,540,860,235,.4+t*.15);c.restore();},marque:'oui',mx:850,my:560,tm:.9})],
 [K('sita',1.9,-.2),GP((c,t)=>{pneuSol3(c,540,1230,350,1,.3);mano(c,lerp(.1,.58,ease(clamp((t-.1)/.7))));},{})]],
 tags([['ET LA ROUE DE SECOURS','oui',.2,K('sita',1.9,-.2)],['SI TA VOITURE EN A UNE','info',K('sita',1.9,-.05)]])),
// 14. fin
fin3('femme',{fond:'quartier',lum:'jour'},[['Vérifie état et usure des pneus','oui'],['Pression du constructeur','oui'],['Chargé : réglage adapté','oui'],['Contrôle avant chaque long trajet','oui']]),
];
