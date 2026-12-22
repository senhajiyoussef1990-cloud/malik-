/* STYLE3 OUTILS3 */
['dangereux','choc','gênent'].forEach(w=>RED_W.add(w));
['répartis','lourds','fabricant','pression','pneus','feux','essuie-glaces','sécurité'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour','quartier']);
const COL='bleu';
const VR=(c,x,y,s,a)=>valise3(c,x,y,s,'#e5484d','#9c2229',a),VV=(c,x,y,s,a)=>valise3(c,x,y,s,'#3fae7a','#1f6f4a',a),SJ=(c,x,y,s,a)=>sac3(c,x,y,s,'#ffc533','#b27f0a',a),SV=(c,x,y,s,a)=>sac3(c,x,y,s,'#8a63d2','#563a92',a);
// un objet qui tombe à sa place à l'instant t0
const pose=(t,t0,h=520)=>-(1-eout(clamp((t-t0)/.35)))*h;
// intérieur en coupe : siège arrière, plage arrière, lunette
const plageAr=(o={})=>gros({fond:'routejour',flou:14,lum:'jour',cam:[{z:1},{x:560,y:920,z:1.08}],...o},(c,t,d)=>{const [a,b]=CAR3[COL];// carrosserie arrière ouverte en coupe
  const p=P2('M-200 1500 L-200 520 Q-190 420 -80 420 L700 420 Q800 424 850 500 L1010 860 Q1060 900 1066 980 L1080 1400 L1080 1500 Z');forme(c,p,lg(c,0,420,0,1500,[[0,a],[1,b]]),b,18);const i=P2('M-200 1420 L-200 540 Q-190 490 -110 490 L680 490 Q750 494 790 560 L930 880 L930 1420 Z');forme(c,i,'#d8dde6','#7f8a9a',12);const v=P2('M745 500 L790 560 L930 880 L868 880 L720 560 Z');forme(c,v,'rgba(150,205,240,.8)','#35506f',10);
  const s=P2('M150 1420 L200 800 Q214 730 290 740 Q352 748 348 820 L330 1420 Z');forme(c,s,'#59648a','#333b52',14);const h=P2('M206 720 Q196 590 262 586 Q340 584 340 660 L330 728 Z');forme(c,h,'#69759c','#333b52',14);dr(c,330,872,610,40,'#39425a',12);dr(c,330,912,610,14,'#232a3c');
  if(o.d)o.d(c,t,d);});
const SCENES=[
// 1. accroche
plans3([[0,malle3({col:COL,d:(c,t)=>{VR(c,300,960,.7,0);VV(c,610,965,.68);SJ(c,520,720,.85,.04);SV(c,800,1020,.5,-.1);}})],
 [2.0,plageAr({d:(c,t)=>{const q=clamp((t-.55)/.35),k=q*q;c.save();if(t>.5)c.translate(Math.sin(t*60)*6*clamp(1-(t-.5)*1.6),0);sac3(c,620-430*k,790-90*Math.sin(q*Math.PI)+k*20,.62,'#ffc533','#b27f0a',-.7*k);c.restore();}})]],
 (c,t)=>accroche3(c,t,['tes bagages devenaient','dangereux au freinage ?'])),
// 2. départ en vacances
plans3([[0,plan3({fond:'quartier',flou:4,lum:'jour',cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>PE('heros',330,240,700,{ex:'sourire',turn:.25,R:{to:[.45,1.75],hand:'grip',ang:1.6,objetApres:(c,p,an,u)=>VR(c,p[0],p[1]+.98*u,.0036*u,0)}}),(t)=>PE('femme',780,232,725,{ex:'sourire',turn:-.25,talk:.7}),(t)=>PE('enfant',560,185,1010,{ex:'rire',turn:.1,tilt:.04*Math.sin(t*4),L:{to:[-.8,-.5],hand:'open',ang:-1.9}})]})],
 [K('bagages',2.68,-1.0),malle3({col:COL,d:(c,t)=>{VR(c,300,960+pose(t,.05),.7);VV(c,610,965+pose(t,.25),.68);SJ(c,520,720+pose(t,.45),.85,.04);SV(c,820,1020+pose(t,.6),.5,-.1);}})]],
 tags([['DÉPART EN VACANCES','info',.2,K('bagages',2.68,-1.0)],['LA VOITURE EST PLEINE','alerte',K('bagages',2.68,-.6)]])),
// 3. un objet sur la plage arrière
plans3([[0,plageAr({d:(c,t)=>{sac3(c,630,790+pose(t,.5,380),.62,'#ffc533','#b27f0a');}})],
 [K('devenir',2.2,-.2),plageAr({cam:[{x:540,y:940,z:1.02},{x:440,y:860,z:1.2}],d:(c,t)=>{const q=clamp((t-.75)/.3),k=q*q;sac3(c,630-470*k,790-110*Math.sin(q*Math.PI)-k*70,.62,'#ffc533','#b27f0a',-1.1*k);if(t>.75)for(let i=0;i<6;i++){c.strokeStyle=`rgba(255,255,255,${.7*(1-clamp((t-.75)/.5))})`;c.lineWidth=12;c.lineCap='round';c.beginPath();c.moveTo(740,690+i*36);c.lineTo(740-330*k,680+i*36);c.stroke();}if(q>=1)onde3(c,190,690,t,1.6);}})]],
 tags([['UN OBJET SUR LA PLAGE ARRIÈRE','alerte',K('plage',1.35,-.6),K('devenir',2.2,-.2)],['DANGEREUX EN CAS DE CHOC','alerte',K('devenir',2.2,.3)]])),
// 4. visibilité gênée
plans3([[0,plan3({par:1,cam:[{x:540,y:960,z:1.02},{x:540,y:900,z:1.16}],fond:(c,t)=>monde3(c,TNOW,{H:760,hc:1.7}),lum:'jour',devant:(c,t)=>{peint3(c,f=>{autoAr3(f,540,1330,440,COL,{});f.save();f.translate(540,1330);f.scale(440,440);f.beginPath();f.moveTo(-.6,-1.07);f.lineTo(-.5,-1.4);f.lineTo(.5,-1.4);f.lineTo(.6,-1.07);f.closePath();f.clip();f.scale(1/440,1/440);valise3(f,-150,-530,.46,'#e5484d','#9c2229');sac3(f,90,-520,.6,'#ffc533','#b27f0a');f.restore();},{...LUM3.jour,rk:.35},420);},hud:(c,t)=>tampon3(c,840,600,140,'non',t-.5)})],
 [K('visibilite',2.48,-1.0),auVolant({who:'heros',vit:.4,cam:[{x:540,y:760,z:1.3},{x:540,y:560,z:1.8}],monde:{},retroCiel:'#23283a',retroD:(c)=>{c.save();c.scale(.52,.52);valise3(c,-150,10,.62,'#e5484d','#9c2229');sac3(c,60,20,.8,'#ffc533','#b27f0a');sac3(c,250,30,.6,'#8a63d2','#563a92');c.restore();}})]],
 tags([['ÇA GÊNE AUSSI LA VISIBILITÉ','alerte',K('visibilite',2.48,-1.0)]])),
// 5. répartir, le lourd en bas
plans3([[0,malle3({col:COL,d:(c,t)=>{VR(c,300,960+pose(t,.35),.7);VV(c,620,960+pose(t,.8),.7);}})],
 [K('lourds',3.06,-.7),malle3({col:COL,cam:[{z:1.02},{x:540,y:900,z:1.1}],marque:'oui',mx:860,my:560,tm:.9,d:(c,t)=>{VR(c,300,960,.7);VV(c,620,960,.7);SJ(c,430,735+pose(t,.15),.55);SV(c,690,745+pose(t,.35),.5);if(t>.5)fleche3(c,[0,1,2,3,4].map(i=>[850,760+i*60]),'#1fb45c',26,ease(clamp((t-.5)/.4)));}})]],
 tags([['RÉPARTIS LES CHARGES','oui',.2,K('lourds',3.06,-.7)],['LE PLUS LOURD EN BAS','oui',K('lourds',3.06,-.5)]])),
// 6. coffre de toit
plans3([[0,profil({sol:1210,ech:215,v:0,glissiere:false,d:(c,t,Y,E)=>{const k=eout(clamp((t-.4)/.5));autoPr3(c,540,Y+60,E,COL,{});c.save();c.translate(0,-(1-k)*420);const b=new Path2D();b.roundRect(540-1.4*E,Y+60-1.88*E,1.6*E,.32*E,.13*E);forme(c,b,lg(c,0,Y-1.7*E,0,Y-1.2*E,[[0,'#69759c'],[1,'#3a435c']]),'#242a38',9);for(const q of [-1.2,-.1])dr(c,540+q*E,Y+60-1.58*E,.07*E,.1*E,'#242a38');c.restore();}})],
 [K('respecte6',2.0,-.2),gros({fond:'quartier',flou:10,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>notice3(c,540,880+(1-eout(clamp(t/.35)))*260,1.55,()=>autoPr3(c,-155,70,60,COL,{coffre:1})))]],
 tags([['COFFRE DE TOIT ?','info',K('toit',1.5,-.6),K('respecte6',2.0,-.2)],['RESPECTE LA NOTICE DU FABRICANT','oui',K('respecte6',2.0,-.05)]])),
// 7. porte-vélos, remorque
plans3([[0,profil({sol:1210,ech:170,v:0,glissiere:false,d:(c,t,Y,E)=>{autoPr3(c,700,Y+60,E,COL,{});c.strokeStyle='#2b3140';c.lineWidth=14;c.lineCap='round';c.beginPath();c.moveTo(700-2.1*E,Y+60-.62*E);c.lineTo(700-2.55*E,Y+60-.62*E);c.stroke();velo3(c,700-2.75*E,Y+60-.55*E,E*.98,'#e5484d');}})],
 [K('remorque',1.75,-.35),profil({sol:1210,ech:150,v:0,glissiere:false,d:(c,t,Y,E)=>{autoPr3(c,760,Y+60,E,COL,{});const x=760-3.75*E,y=Y+60;c.strokeStyle='#5b6576';c.lineWidth=14;c.beginPath();c.moveTo(760-2.1*E,y-.42*E);c.lineTo(x+1.2*E,y-.42*E);c.stroke();const r=new Path2D();r.roundRect(x-1.3*E,y-1.15*E,2.6*E,.75*E,14);forme(c,r,lg(c,0,y-1.15*E,0,y-.4*E,[[0,'#c9d1db'],[1,'#8a95a4']]),'#4c5667',9);sac3(c,x-.4*E,y-1.4*E,.36,'#ffc533','#b27f0a');valise3(c,x+.6*E,y-1.42*E,.3,'#e5484d','#9c2229');pneu3(c,x,y-.33*E,.33*E,0);ok3p(c,860,680,120,t-.45);}})]],
 tags([['PORTE-VÉLOS OU REMORQUE','info',K('velos',1.16,-.7),K('remorque',1.75,-.35)],['MÊME RÈGLE : LA NOTICE','oui',K('remorque',1.75,-.2)]])),
// 8. pneus
plans3([[0,plan3({fond:'quartier',flou:4,lum:'jour',cam:[{z:1},{x:540,y:1000,z:1.07}],persos:[(t)=>PE('heros',540,320,580,{ex:'neutre',turn:.2,gaze:[.4,.8]})],hud:null})],
 [K('controle8',1.0,-.2),gros({fond:'quartier',flou:12,lum:'jour',marque:'oui',mx:860,my:560,tm:1.6,cam:[{z:1},{z:1.08}]},(c,t)=>{dr(c,-100,1190,1300,800,'#5d6472');pneu3(c,440,850,350,.3);c.strokeStyle='#232a38';c.lineWidth=24;c.lineCap='round';c.beginPath();c.moveTo(560,1010);c.bezierCurveTo(640,1160,760,1200,810,1080);c.stroke();dr(c,546,985,30,44,'#c9a23c',8);compteur3(c,820,980,150,lerp(.1,.55,ease(clamp((t-.4)/1))),{lim:.72});})]],
 tags([['AVANT DE PARTIR','info',.15,K('controle8',1.0,-.2)],['CONTRÔLE TES PNEUS','oui',K('controle8',1.0,-.05)]])),
// 9. feux et essuie-glaces
plans3([[0,plan3({par:1,cam:[{x:540,y:960,z:1},{x:540,y:980,z:1.1}],lum:'aube',fond:(c,t)=>monde3(c,0,{temps:'soir',H:760,hc:1.7,v:0}),devant:(c,t)=>peint3(c,f=>autoAv3(f,540,1330,440,COL,{phares:.9*clamp((t-.35)/.12)}),{...LUM3.aube,rk:.4},420)})],
 [K('essuieglaces',1.3,-.2),plan3({par:1,cam:[{x:540,y:900,z:1.05},{x:540,y:900,z:1.12}],lum:'aube',fond:(c,t)=>monde3(c,0,{temps:'pluie',H:760,hc:1.7,v:0}),devant:(c,t)=>{peint3(c,f=>{autoAv3(f,540,1560,640,COL,{phares:.6});const a=-1.25+1.25*(.5-.5*Math.cos(t*4.6));for(const x of [330,560]){f.save();f.translate(x,1560-.98*640);f.rotate(a+.05);f.strokeStyle='#12151e';f.lineWidth=15;f.lineCap='round';f.beginPath();f.moveTo(0,0);f.lineTo(0,-235);f.stroke();f.restore();}},{...LUM3.aube,rk:.35},420);pluie3(80,1)(c,t);},hud:(c,t)=>tampon3(c,870,520,115,'oui',t-1)})]],
 tags([['VÉRIFIE FEUX ET ESSUIE-GLACES','oui',.25]])),
// 10. préparer, c'est déjà de la sécurité
plans3([[0,plan3({fond:'quartier',flou:3,lum:'jour',cam:[{z:1},{x:540,y:1000,z:1.06}],derriere:(c)=>peint3(c,f=>autoPr3(f,560,1420,260,COL,{coffre:1}),LUM3.jour,420),persos:[(t)=>PE('femme',540,250,700,{ex:'sourire',talk:.6,R:{to:[.35,1.1],hand:'grip',ang:-2.4},L:{to:[-.3,1.15],hand:'grip',ang:-.75},avant:(c,R)=>{const u=R.u,[x,y]=R.cou;c.save();c.translate(x,y+1.05*u);const p=new Path2D();p.roundRect(-.42*u,-.5*u,.84*u,1.1*u,.08*u);forme(c,p,'#f4b73c','#a4640c',.03*u);dr(c,-.35*u,-.4*u,.7*u,.93*u,'#fff',.04*u);dr(c,-.15*u,-.56*u,.3*u,.14*u,'#8a95a8',.03*u);for(let i=0;i<3;i++){const on=t>.5+i*.4;dr(c,-.02*u,(-.24+i*.27)*u,.3*u,.06*u,'#c9bfae',.03*u);c.fillStyle=on?'#1fb45c':'#dfe5ec';c.beginPath();c.arc(-.2*u,(-.21+i*.27)*u,.09*u,0,TAU);c.fill();if(on){c.strokeStyle='#fff';coche3(c,-.2*u,(-.21+i*.27)*u,.09*u,.025*u);}}c.restore();}})]})],
 [K('securite',2.58,-.9),poursuite({col:COL,monde:{temps:'jour'},etat:{},z:4.8})]],
 tags([['PRÉPARER SA VOITURE','oui',.2,K('securite',2.58,-.9)],['C’EST DÉJÀ DE LA SÉCURITÉ','oui',K('securite',2.58,-.75)]])),
// 11. ne pas surcharger
plans3([[0,profil({sol:1210,ech:215,v:0,glissiere:false,d:(c,t,Y,E)=>{const n=[.2,.45,.7,.95].filter(q=>t>q+.25).length,y=Y+60+n*5;for(const q of [-1.3,1.28])pneu3(c,540+q*E,Y+60-.33*E,.34*E,0);autoPr3(c,540,y,E,COL,{});VR(c,300,y-1.86*E+pose(t,.2),.62);VV(c,500,y-1.86*E+pose(t,.45),.6);SJ(c,400,y-2.62*E+pose(t,.7),.7);SV(c,560,y-2.5*E+pose(t,.95),.5,.1);},hud:(c,t)=>tampon3(c,860,620,140,'non',t-1.2)})],
 [K('poids',2.4,-.7),gros({fond:'quartier',flou:12,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>notice3(c,540,880+(1-eout(clamp(t/.35)))*260,1.55,()=>{const k=P2('M-215 90 L-95 90 L-120 -30 L-190 -30 Z');forme(c,k,'#59648a','#333b52',9);c.strokeStyle='#333b52';c.lineWidth=14;c.beginPath();c.arc(-155,-46,22,0,TAU);c.stroke();c.fillStyle='#fff';c.font='900 40px M';c.textAlign='center';c.textBaseline='middle';c.fillText('kg',-155,36);}))]],
 tags([['NE SURCHARGE PAS LA VOITURE','non',K('xsurcharge',.36,-.1),K('poids',2.4,-.7)],['RESPECTE LE POIDS MAXIMAL','oui',K('poids',2.4,-.5)]])),
// 12. objets lourds calés contre les sièges
plans3([[0,malle3({col:COL,d:(c,t)=>{VR(c,320,955+pose(t,.5),.74);VV(c,650,955+pose(t,.95),.74);}})],
 [K('cales',2.2,-.3),plageAr({d:(c,t)=>{const q=eout(clamp((t-.15)/.5));valise3(c,lerp(740,470,q),1190,.95,'#e5484d','#9c2229');valise3(c,lerp(1050,800,q),1220,.78,'#3fae7a','#1f6f4a');fleche3(c,[0,1,2,3,4].map(i=>[860-i*70,1010]),'#1fb45c',28,ease(clamp((t-.3)/.4)));},hud:null})]],
 tags([['LES OBJETS LOURDS DANS LE COFFRE','oui',K('xcoffre',1.44,-.9),K('cales',2.2,-.3)],['CALÉS CONTRE LES SIÈGES','oui',K('cales',2.2,-.15)]])),
// 13. filet ou grille
plans3([[0,malle3({col:COL,grille:1,tg:.35,d:(c,t)=>{VR(c,320,965,.68);VV(c,640,965,.68);}})],
 [K('retenir',2.1,-.3),plageAr({d:(c,t)=>{c.strokeStyle='#39404f';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(372,500);c.lineTo(372,1400);c.stroke();c.lineWidth=7;for(let i=0;i<13;i++){c.beginPath();c.moveTo(356,530+i*68);c.lineTo(388,530+i*68);c.stroke();}const q=clamp((t-.6)/.25),b=t>.85?18*Math.exp(-(t-.85)*6)*Math.cos((t-.85)*22):0;valise3(c,lerp(740,590,q*q)+b,1180,.95,'#e5484d','#9c2229');sac3(c,lerp(680,560,q*q)+b,790,.6,'#ffc533','#b27f0a');},hud:(c,t)=>tampon3(c,850,620,130,'oui',t-1.1)})]],
 tags([['UN FILET OU UNE GRILLE','oui',K('xfilet',.35,-.1),K('retenir',2.1,-.3)],['RETIENT LES BAGAGES','oui',K('retenir',2.1,-.15)]])),
// 14. fin
fin3('heros',{fond:'quartier',lum:'jour'},[['Rien sur la plage arrière','non'],['Lourd en bas, charge répartie','oui'],['Coffre de toit, vélos : notice','oui'],['Pneus, feux, essuie-glaces vérifiés','oui']]),
];
