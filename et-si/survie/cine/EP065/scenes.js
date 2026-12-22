/* STYLE3 OUTILS3 */
['vent','tempête','câbles','tombés'].forEach(w=>RED_W.add(w));['fixe','rentre','alertes','intérieur','ferme','1722.be','112'].forEach(w=>GREEN_W.add(w));
fonds3(['jardingris','jardin','salon','routejour']);
const J=(dessin,o={})=>gros({fond:'jardingris',flou:3,lum:'aube',cam:[{z:1},{z:1.07}],...o},dessin);
const vit=(c,t)=>{c.fillStyle='#dfe8f2';};
const SCENES=[
// 1. accroche
plans3([[0,maisonC3({temps:'orage',persos:[t=>({who:'heros',x:430,sol:1374,ex:'inquiet'}),t=>({who:'femme',x:640,sol:974,ex:'inquiet'})],ciel:orage3(1.3),hud:vent3(1.4)})],
 [2.0,plan3({fond:'salon',flou:8,lum:'aube',cam:[{z:1},{x:540,y:1000,z:1.07}],persos:[t=>PE('heros',540,330,690,{ex:'peur',gaze:[-.8,-.3],turn:-.3})],hud:(c,t)=>{const q=Math.max(0,Math.sin(t*9)*Math.exp(-((t-.6)%1.2)*4));c.fillStyle=`rgba(214,228,255,${.3*q})`;c.fillRect(0,0,1080,1920);}})]],
 (c,t)=>accroche3(c,t,['une tempête','frappait ta maison ?'])),
// 2. les meubles bougent ; rentrer ou fixer
plans3([[0,J((c,t)=>{const a=Math.sin(t*9)*.05*clamp(t),x=60*ease(clamp((t-1)/2));chaiseJ3(c,270+x,1290,1.15,a);tableJ3(c,720+x*.4,1300,1.1,-a*.6);pot3(c,900,1330,.7,a*.5);},{hud:vent3(1)})],
 [2.2,J((c,t)=>{const k=clamp((t-.2)/1.3);parasolJ3(c,540+k*k*700,1330-k*620,1.05,.15+k*2.4+.05*Math.sin(t*20),1);chaiseJ3(c,240+50*k,1330,1.05,.5*ease(clamp((t-.3)/.5)));},{hud:vent3(1.5)})],
 [K('avant2',3.9,-.1),plan3({fond:'jardin',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('heros',540,250,700,{ex:'sourire',walk:(TNOW*1.4)%1,turn:-.35,R:{to:[.5,1.1],hand:'grip',ang:-2.75},L:{to:[-.5,1.1],hand:'grip',ang:-.39},apres:(c,R)=>{chaiseJ3(c,R.cou[0]+.05*R.u,R.cou[1]+2.0*R.u,.0036*R.u,.05*Math.sin(TNOW*6));for(const [g,A] of [[1,'R'],[-1,'L']]){const h=R[A];if(h)main3(c,h.W[0],h.W[1],h.ang,R.u*1.1,'grip',P3.heros,g);}}})]})],
 [K('fixe',4.8,.05),gros({fond:'jardin',flou:4,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:860,my:640,tm:1.5},(c,t)=>{tableJ3(c,540,1260,1.7);chaiseJ3(c,440,890,1.0,1.57);dr(c,150,1230,26,90,'#5b6576',8);dr(c,900,1230,26,90,'#5b6576',8);const k=ease(clamp((t-.3)/.8));sangle3(c,[[163,1230],[330,850],[700,800],[912,1230]],k*1.6);})]],
 tags([['LE VENT SE RENFORCE','alerte',.3,K('avant2',3.9,-.1)],['RENTRE OU FIXE LES OBJETS','oui',K('fixe',4.8,-.2)]])),
// 3. alertes météo, animaux à l'intérieur
plans3([[0,gEcran('salon',ecranMeteo)],
 [K('animaux',2.4,-.75),(c,t,d)=>plan3({fond:'jardin',flou:2,lum:'jour',cam:[{x:540,y:1000,z:1.05},{x:500,y:1000,z:1.1}],persos:[]
   ,devant:(c)=>peint3(c,f=>{perso3(f,{...PE('heros',330,190,900),sol:900+5.05*190,ex:'sourire',turn:.5,gaze:[.6,.6],R:{to:[1.05,.75],hand:'open',ang:.1}});chien3(f,lerp(1180,740,ease(clamp(t/1.4))),1840,1.0,{w:(TNOW*1.8)%1,miroir:1});},LUM3.jour,400)})(c,t,d)]],
 tags([['AVANT LA TEMPÊTE','oui',.2]])),
// 4. rester à l'intérieur, fermer
plans3([[0,maisonC3({temps:'orage',ciel:orage3(1.6),persos:[t=>({who:'heros',x:430,sol:1374}),t=>({who:'femme',x:560,sol:1374})],sur:(c,t)=>chien3(c,300,1374,.28),hud:vent3(1.3)})],
 [K('ferme',2.65,-.15),gros({fond:'salon',flou:6,lum:'aube',cam:[{z:1},{z:1.06}],marque:'oui',mx:870,my:560,tm:1.5},(c,t)=>fenetre3(c,540,860,1.25,{k:ease(clamp((t-.15)/.45)),v:ease(clamp((t-.75)/.6)),dehors:f=>{f.save();f.scale(.42,.42);f.translate(-540,-900);vent3(1)(f,t);f.restore();arbreV3(f,60,330,.55,.3+.1*Math.sin(TNOW*6));}}))]],
 tags([['PENDANT LA TEMPÊTE','alerte',.2,K('interieur',2.08,-.2)],['PENDANT LA TEMPÊTE','oui',K('interieur',2.08,-.2)]])),
// 5. éviter les arbres et les routes inondées
plans3([[0,plan3({fond:'jardingris',flou:5,lum:'aube',cam:[{z:1},{z:1.05}],persos:[t=>PE('heros',540,300,660,{ex:'inquiet',walk:(TNOW*1.4)%1,lean:-.06})],hud:vent3(1.2)})],
 [K('arbres',2.1,-.35),J((c,t)=>{const k=clamp((t-.35)/.35);arbreV3(c,540,1360,1.5,.22+.08*Math.sin(TNOW*7));ob3(c,lerp(700,860,k),lerp(700,1340,k*k),1,.3+k*1.2,()=>{dr(c,-150,-14,300,28,'#6b4430',12);boule3(c,120,-20,80);});},{hud:(c,t)=>{vent3(1.4)(c,t);tampon3(c,250,640,115,'non',t-.35);}})],
 [K('routes',2.67,.35),profil({temps:'orage',sol:1200,v:0,ech:210,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,'orange',{}),hud:(c,t)=>{inonde3(c,1205);tampon3(c,850,640,115,'non',t-.3);}})]],
 tags([['SI TU DOIS SORTIR','alerte',.3]])),
// 6. câbles tombés
plans3([[0,plan3({fond:'jardingris',flou:4,lum:'aube',cam:[{z:1},{z:1.05}],persos:[t=>PE('heros',540,300,660,{ex:'neutre',walk:(TNOW*1.2)%1})]})],
 [K('distances6',1.55,-.1),plan3({fond:'jardingris',flou:3,lum:'aube',cam:[{z:1},{z:1.05}],persos:[t=>PE('heros',235,190,880,{ex:'peur',turn:.45,gaze:[.8,.4],R:{to:[.62,.35],hand:'open',ang:-1.35},L:{to:[-.62,.35],hand:'open',ang:-1.79}})],devant:(c,t)=>{peint3(c,f=>cable3(f,560,1420,.82,t),LUM3.aube,380);const k=ease(clamp((t-.8)/.5));cote3h(c,350,980,1470,k);},hud:(c,t)=>tampon3(c,850,1010,100,'non',t-.6)})]],
 tags([['APRÈS LE VENT','alerte',.2]])),
// 7. Belgique : 1722.be / 112
plans3([[0,gros({fond:'jardingris',flou:3,lum:'aube',cam:[{z:1},{z:1.05}]},(c,t)=>{ob3(c,540,1330,1.4,0,()=>{});arbreV3(c,250,1400,1.35,1.25);})],
 [K('1722',1.6,-.4),gEcran('salon',ecran112('1722.be'))],
 [K('vie7',5.4,-.25),maisonC3({temps:'orage',cam:[{x:540,y:1100,z:1.25},{x:480,y:1200,z:1.5}],persos:[t=>({who:'heros',x:560,sol:1374,ex:'peur',L:{to:[-.8,.7],hand:'open',ang:-2.5}})],sur:(c,t)=>{c.save();c.translate(330,1354);c.rotate(-Math.PI/2);perso3(c,{who:'ainee',x:0,sol:120,u:52,ex:'mal'});c.restore();},escalier:true,hud:vent3(.8)})],
 [K('appelle',7.16,-.2),gEcran('salon',ecran112('112'))]],
 tags([['EN BELGIQUE','info',.2,K('vie7',5.4,-.25)]])),
// 8. fin
fin3('heros',{fond:'salon',lum:'chaud'},[['Avant : rentre ou fixe les objets','oui'],['Pendant : reste à l’intérieur, ferme tout','oui'],['Loin des arbres et des câbles tombés','alerte'],['1722.be non urgent · 112 si vie menacée','oui']]),
];
