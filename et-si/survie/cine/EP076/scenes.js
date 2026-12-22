/* STYLE3 OUTILS3 */
['évacué','danger','retarde'].forEach(w=>RED_W.add(w));['indications','éteints','fenêtres','instructions','retour'].forEach(w=>GREEN_W.add(w));
fonds3(['salon','quartier','cuisine','piece','jardingris','jardin']);
const EF=(o={})=>PE('femme',540,310,690,o),SAC=(x,y,s)=>c=>sacD3(c,x,y,s,'#e5484d');
// >>> ajouts
[].forEach(w=>RED_W.add(w));["papiers", "médicaments", "chargeur", "chauds", "préviens"].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,gEcran('salon',ecranAlerte())],[2.3,plan3({fond:'salon',flou:7,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>EF({ex:'peur',gaze:[.3,-.2]})]})]],
 (c,t)=>accroche3(c,t,['les autorités te demandaient','d’évacuer ton logement ?'])),
// 2. quartier à évacuer ; le temps de se préparer
plans3([[0,plan3({fond:'quartier',flou:1,lum:'aube',cam:[{z:1},{z:1.06}],persos:[t=>PE('pompier',540,215,800,{ex:'ferme',R:{to:[.95,.15],hand:'open',ang:-1.35},L:{to:[-.35,1.4],hand:'rest'}})],derriere:c=>halo3b(c,Math.sin(TNOW*12)>0?160:920,760,360,'95,180,255',.55)})],
 [K('simulation2',3.55,-.3),plan3({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>EF({u:280,ex:'neutre',gaze:[0,.8],R:{to:[.3,1.12],hand:'grip',ang:-2.7},L:{to:[-.3,1.12],hand:'grip',ang:-.44}})],devant:(c,t)=>{dr(c,-100,1440,1300,800,'#a56e44');dr(c,-100,1440,1300,34,'#c98d5e');sacD3(c,540,1450,.95,'#e5484d');},hud:(c,t)=>tampon3(c,860,600,105,'oui',t-1.9)})]],
 tags([['TON QUARTIER DOIT ÊTRE ÉVACUÉ','alerte',.35,K('simulation2',3.55,-.3)],['TU AS LE TEMPS DE TE PRÉPARER','oui',K('temps',5.3,-.4)]])),
// 3. indications ; fer à repasser éteint
plans3([[0,plan3({fond:'quartier',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('pompier',330,255,730,{ex:'neutre',gaze:[.6,0],turn:.2,R:{to:[.75,.5],hand:'open',ang:-.9}}),t=>PE('femme',780,250,740,{ex:'neutre',gaze:[-.6,0],turn:-.2})]})],
 [K('circonstances3',2.6,-.2),gros({fond:'piece',flou:7,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{dr(c,-100,1290,1300,60,'#e8eef5',10);dr(c,-100,1350,1300,900,'#7a8bb0');const on=t<Kv('fer',5.87,.55)-Kv('circonstances3',2.6,-.2);fer3(c,470,1160,1.15,on?1:0);prise3(c,900,800,.7,on?1:clamp(1-(t-(Kv('fer',5.87,.55)-Kv('circonstances3',2.6,-.2)))/.4));if(!on)tampon3(c,250,640,115,'oui',t-(Kv('fer',5.87,.55)-Kv('circonstances3',2.6,-.2))-.4);})]],
 tags([['SI C’EST POSSIBLE','info',K('circonstances3',2.6,-.1)]])),
// 4. frigo branché ; fermer
plans3([[0,gros({fond:'cuisine',flou:7,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{c.strokeStyle='#3a4558';c.lineWidth=14;c.beginPath();c.moveTo(560,1330);c.bezierCurveTo(700,1480,800,1300,850,1170);c.stroke();frigo3(c,390,1420,1.0);prise3(c,850,1000,.62,1);tampon3(c,850,700,115,'oui',t-1.9);})],
 [K('ferme4',4.9,-.15),maisonC3({ferm:t=>clamp((t-.7)/.9),persos:[t=>({who:'femme',x:lerp(640,470,ease(clamp(t/1.4))),sol:1374,...(t<1.4?{turn:-.6,walk:(TNOW*1.5)%1}:{})})],hud:(c,t)=>tampon3(c,870,560,105,'oui',t-2.3)})]],
 tags([['SELON LE CENTRE DE CRISE','info',.3,K('ferme4',4.9,-.15)]])),
// 5. danger immédiat : partir
plans3([[0,plan3({fond:'salon',flou:4,lum:'chaud',cam:[{z:1},{z:1.06}],derriere:c=>fumee3(c,540,420,1.05,{w:1000,h:320,n:26,col:['#4a4652','#6a6672','#8a8692']}),persos:[t=>EF({u:285,ex:'peur',gaze:[.4,-.6]})],hud:(c,t)=>tampon3(c,860,900,110,'non',t-.9)})],
 [K('danger',3.49,-.75),plan3({fond:'jardingris',flou:1,lum:'aube',cam:[{z:1},{z:1.07}],persos:[t=>EF({u:235,haut:770,walk:(TNOW*2.3)%1,ex:'peur'})],derriere:c=>fumee3(c,120,560,.8,{w:460,h:520,n:22,col:['#4a4652','#6a6672','#8a8692']}),hud:(c,t)=>tampon3(c,860,620,110,'oui',t-1.0)})],
 [K('respecte5',5.6,-.1),plan3({fond:'quartier',flou:3,lum:'aube',cam:[{z:1},{z:1.06}],persos:[t=>PE('pompier',330,255,730,{ex:'ferme',gaze:[.6,0],turn:.2,R:{to:[.75,.5],hand:'open',ang:-.9}}),t=>PE('femme',780,250,740,{ex:'inquiet',gaze:[-.6,0],turn:-.2})]})]],
 tags([['DANGER IMMÉDIAT ?','alerte',.3,K('danger',3.49,-.75)],['NE RETARDE JAMAIS TA SORTIE','oui',K('danger',3.49,-.7)]])),
// 6. ne pas revenir avant l'annonce
plans3([[0,plan3({fond:'quartier',flou:1,lum:'jour',cam:[{x:540,y:1000,z:1.02},{x:540,y:1000,z:1.08}],devant:c=>barriere3(c,540,1500,400),hud:(c,t)=>tampon3(c,540,860,140,'non',t-1.4)})],
 [K('annonce6',3.6,-.3),gEcran('jardin',ecranAlerte('#1fb45c'),{lum:'jour',plus:(c,t)=>tampon3(c,850,560,100,'oui',t-1.0)})]],
 tags([['UNE FOIS PARTI','info',.25]])),
// >>> ajouts
// ce qu'il faut emporter
plans3([[0,gros({fond:'salon',flou:9,lum:'jour',cam:[{z:1},{z:1.05}]},(c,t)=>{const P=(t0,x,y,f)=>{const k=eout(clamp((t-t0)/.35));if(k<=0)return;c.save();c.translate(x,y+(1-k)*-160);c.globalAlpha=k;f();c.restore();};P(.15,290,800,()=>docs3(c,0,0,1.0,-.06));P(Kv('b1',1.2,-.1),760,790,()=>plaquette3(c,0,0,.78,.08));P(Kv('b2',2.2,-.1),370,1240,()=>chargeur3(c,0,0,.95,0));P(Kv('b3',3.1,-.1),770,1230,()=>pull3(c,0,0,.95));if(t>Kv('b3',3.1,.8))tampon3(c,540,1010,100,'oui',t-Kv('b3',3.1,.8));})]],
 tags([['EMPORTE','oui',.25]])),
// prévenir un proche
plans3([[0,plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>EF({u:300,ex:'neutre',R:{to:[.46,-.3],hand:'grip',ang:-1.85,av:.4,objet:(c,p,an,u)=>tel3(c,p[0]-.03*u,p[1]-.05*u,.95*u,.1,()=>{})},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.femme,1);}})]})],
 [K('b4',1.2,-.15),gEcran('salon',(e)=>{e.shadowColor='transparent';e.save();e.scale(.001,.001);e.fillStyle='#e9eedd';e.fillRect(-200,-400,400,800);e.strokeStyle='#fff';e.lineWidth=36;for(const [a,b,c2,d] of [[-200,-160,200,-60],[-200,180,200,90],[-90,-400,-20,400],[120,-400,90,400]]){e.beginPath();e.moveTo(a,b);e.lineTo(c2,d);e.stroke();}for(const [X,Y] of [[-150,-270],[40,-250],[-150,20],[30,20],[150,-20],[-140,280],[40,260]])dr(e,X-34,Y-34,68,68,'#c9d2de',10);const b=Math.abs(Math.sin(TNOW*4))*16;picto3(e,'lieu',36,-30-b,104,'#e8373d');e.restore();},{lum:'jour',plus:(c,t)=>tampon3(c,850,560,100,'oui',t-.8)})]],
 tags([['PRÉVIENS UN PROCHE','oui',.25]])),
// <<< ajouts
// 7. fin
fin3('femme',{fond:'quartier',lum:'jour'},[['Suis les indications des secours','oui'],['Si possible : appareils éteints, fenêtres fermées','oui'],['Danger immédiat : pars sans attendre','alerte'],['Ne reviens pas avant l’autorisation','non']]),
];
