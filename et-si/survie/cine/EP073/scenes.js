/* STYLE3 OUTILS3 */
['urgence','perturbe','risques'].forEach(w=>RED_W.add(w));['identifie','plan','kit','eau','nourriture','consignes','voisins'].forEach(w=>GREEN_W.add(w));RED_W.delete('eau');
fonds3(['salon','quartier','jardingris','piece','cuisine']);
const DEUX=(o1,o2,o={})=>plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('heros',300,250,740,typeof o1==='function'?o1(t):o1),t=>PE('femme',780,250,740,typeof o2==='function'?o2(t):o2)],...o});
// table basse au premier plan, vue de face
const TAB=(dessin)=>gros({fond:'cuisine',flou:9,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{dr(c,-100,1330,1300,900,'#a56e44');dr(c,-100,1330,1300,34,'#c98d5e');dessin(c,t);});
// >>> ajouts
["déchargé"].forEach(w=>RED_W.add(w));["lampe", "radio", "trousse", "batterie", "copie", "médicaments", "numéros", "papier"].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,maisonC3({temps:'orage',ferm:1,persos:[t=>({who:'heros',x:470,sol:1374,ex:'inquiet'}),t=>({who:'femme',x:610,sol:1374,ex:'inquiet'})],hud:pluie3(60)})],
 [2.3,DEUX({ex:'inquiet',gaze:[.5,-.2]},{ex:'peur',gaze:[-.5,-.2]})]],
 (c,t)=>accroche3(c,t,['une urgence t’obligeait','à rester chez toi ?'])),
// 2. quartier perturbé ; as-tu préparé
plans3([[0,plan3({fond:'quartier',lum:'nuit',cam:[{x:540,y:950,z:1.02},{x:540,y:950,z:1.08}],derriere:c=>{c.fillStyle='rgba(16,22,48,.62)';c.fillRect(-200,-200,1500,2400);},devant:(c,t)=>{autoPr3(c,540,1560,150,'rouge',{});halo3b(c,560,1300,330,'95,180,255',Math.sin(TNOW*12)>0?.75:.2);},hud:pluie3(60)})],
 [K('prepare',3.126,-.35),plan3({fond:'cuisine',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('heros',540,280,690,{ex:'doute',gaze:[.5,-.4],R:{to:[.62,.3],hand:'open',ang:-1.2},L:{to:[-.62,.3],hand:'open',ang:-1.94}})]})]],
 tags([['TON QUARTIER EST PERTURBÉ','alerte',.3,K('prepare',3.126,-.35)],['AS-TU PRÉPARÉ L’ESSENTIEL ?','info',K('prepare',3.126,-.3)]])),
// 3. risques et canaux officiels
plans3([[0,gEcran('salon',ecranCarte(()=>clamp((TNOW%6)-.4)))],
 [K('canaux',2.64,-.3),plan3({fond:'salon',flou:8,lum:'jour',cam:[{z:1},{z:1.06}],hud:(c,t)=>{radio3(c,330,1240,1.15);tel3(c,760,1010+(1-eout(clamp(t/.4)))*300,880,.07,ecranAlerte());}})]],
 tags([['IDENTIFIE À L’AVANCE','oui',.25]])),
// 4. plan d'urgence
plans3([[0,plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('heros',270,235,740,{ex:'neutre',gaze:[.4,.8]}),t=>PE('femme',810,235,740,{ex:'neutre',gaze:[-.4,.8]}),t=>PE('enfant',540,170,960,{ex:'neutre',gaze:[0,.8]})],devant:(c,t)=>peint3(c,f=>{dr(f,-100,1230,1300,1100,'#a56e44');dr(f,-100,1230,1300,34,'#c98d5e');},LUM3.jour,400),hud:(c,t)=>{ob3(c,540,1345,1,0,()=>{c.scale(1,.42);planU3(c,0,0,.55,0,1);});}})],
 [K('urgence4',.9,.35),gros({fond:'salon',flou:9,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:880,my:560,tm:1.7},(c,t)=>planU3(c,540,960,1.12,-.03,clamp(t/1.5)))]],
 tags([['ÉLABORE','oui',.25]])),
// 5. kit : eau et nourriture
plans3([[0,TAB((c,t)=>{sacD3(c,540,1340,1.9,'#e5484d');})],
 [K('kit',.68,.5),TAB((c,t)=>{const a=i=>eout(clamp((t-i*.35)/.35));const P=(i,x,y,f)=>{const k=a(i);if(k<=0)return;c.save();c.translate(x,y+(1-k)*-160);c.globalAlpha=k;f();c.restore();};P(0,235,1345,()=>eauB3(c,0,0,1.12,3));P(2,520,1345,()=>conserve3(c,0,0,1.0,'#e5484d'));P(3,668,1345,()=>conserve3(c,0,0,1.0,'#3f9a5c'));P(4,594,1163,()=>conserve3(c,0,0,1.0,'#ffb020'));P(5,890,1262,()=>secours3(c,0,0,.78));tampon3(c,540,700,120,'oui',t-2.5);})]],
 tags([['PRÉPARE','oui',.25]])),
// 6. mise à l'abri / évacuation
plans3([[0,plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>PE('heros',540,280,690,{ex:'neutre',gaze:[-.3,.8],L:{to:[-.24,1.02],hand:'grip',ang:-.5},R:{to:[.24,1.02],hand:'grip',ang:-2.64},apres:(c,R)=>{notice3(c,R.cou[0],R.cou[1]+.95*R.u,.0021*R.u,f=>{});for(const [g,A] of [[1,'R'],[-1,'L']]){const h=R[A];if(h)main3(c,h.W[0]+g*.22*R.u,h.W[1]+.02*R.u,h.ang,R.u*1.05,'grip',P3.heros,g);}}})]})],
 [K('abri',2.169,-.5),maisonC3({temps:'orage',ferm:t=>clamp((t-.1)/.5),persos:[t=>({who:'heros',x:470,sol:1374}),t=>({who:'femme',x:610,sol:1374})]})],
 [K('evacuation',2.594,.3),plan3({fond:'jardingris',flou:2,lum:'aube',cam:[{z:1},{z:1.05}],persos:[t=>PE('heros',320,215,790,{walk:(TNOW*1.5)%1,ex:'neutre'}),t=>PE('femme',760,215,790,{walk:(TNOW*1.5+.5)%1,ex:'neutre'})],derriere:c=>{sacD3(c,320,1390,.64,'#e5484d');sacD3(c,760,1390,.64,'#2f8fe0');}})]],
 tags([['CONNAIS LES CONSIGNES','oui',.25]])),
// 7. proches et voisins
plans3([[0,plan3({fond:'quartier',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('ainee',540,290,700,{ex:'inquiet'})]})],
 [K('assistance7',2.9,-.75),plan3({fond:'quartier',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('ainee',710,240,770,{ex:'sourire',gaze:[-.6,-.1]}),t=>PE('heros',370,255,730,{ex:'sourire',gaze:[.6,0],turn:.2})],apres:0,hud:(c,t)=>tampon3(c,880,600,100,'oui',t-.6)})]],
 tags([['PENSE AUSSI À EUX','oui',.25]])),
// >>> ajouts
// lampe, radio, trousse, batterie
plans3([[0,TAB((c,t)=>{const P=(t0,x,y,f)=>{const k=eout(clamp((t-t0)/.35));if(k<=0)return;c.save();c.translate(x,y+(1-k)*-160);c.globalAlpha=k;f();c.restore();};P(.15,300,1262,()=>lampe3(c,0,0,.95,0,0));P(Kv('b1',1.4,-.1),770,1206,()=>radio3(c,0,0,.95));P(Kv('b2',2.7,-.1),290,1010,()=>secours3(c,0,0,.95));P(Kv('b3',3.9,-.1),690,900,()=>batterie3(c,0,0,.78,0,3));P(Kv('b3',3.9,.35),890,890,()=>{c.strokeStyle='#dfe6ee';c.lineWidth=13;c.beginPath();c.moveTo(-190,-150);c.bezierCurveTo(-170,-260,-20,-260,0,-175);c.stroke();tel3(c,0,0,520,0,ecranBat(()=>clamp(.3+(t-Kv('b3',3.9))*.4)));});})]],
 tags([['AJOUTE','oui',.25]])),
// copie des papiers, médicaments
plans3([[0,TAB((c,t)=>{const k=ease(clamp((t-.5)/.6));docs3(c,lerp(540,350,k),1010,1.35,-.03);if(k>0)ob3(c,lerp(540,760,k),1010,1.35,.04,()=>{const p=new Path2D();p.roundRect(-150,-210,300,400,8);forme(c,p,'#fff','#8f97a8',10);for(let i=0;i<7;i++)dr(c,-108,-60+i*34,i%3===2?140:216,13,'#aab4c4',5);dr(c,-108,-170,90,86,'#cfd7e1',8);});})],
 [K('b4',2.6,-.2),TAB((c,t)=>{const k=eout(clamp(t/.35));flacon3(c,300,1050,1.18,{col:'#ff9a3c',trait:'#a4500e',etiq:c=>{dr(c,-60,-40,120,16,'#2f6fd0',6);dr(c,-60,-4,90,14,'#b9c4d2',6);dr(c,-60,30,110,14,'#b9c4d2',6);}});plaquette3(c,720,1110+(1-k)*-160,1.0,-.08);tampon3(c,850,700,105,'oui',t-.8);})]],
 tags([['UNE COPIE DE TES PAPIERS','oui',.25,K('b4',2.6,-.2)],['TES MÉDICAMENTS HABITUELS','oui',K('b4',2.6,-.1)]])),
// numéros sur papier
plans3([[0,gros({fond:'cuisine',flou:9,lum:'jour',cam:[{z:1},{z:1.05}]},(c,t)=>{const k=clamp((t-.2)/2);feuilleN3(c,540,960,1.18,-.03,[[c=>{c.fillStyle='#e8373d';c.beginPath();c.roundRect(-18,-56,36,112,8);c.roundRect(-56,-18,112,36,8);c.fill();},'112'],[c=>picto3(c,'maison',0,0,56,'#2f8fe0'),''],[c=>picto3(c,'amis',0,0,52,'#1fb45c'),''],[c=>picto3(c,'voiture',0,0,48,'#ff9a2e'),'']],k);const n=Math.min(3,Math.floor(k*4)),q=k*4-n;stylo3(c,lerp(450,830,clamp(q)),690+n*212+8*Math.sin(TNOW*20),1.0,.5);})],
 [K('b5',2.8,-.1),gEcran('cuisine',ecranBat(.05),{lum:'jour'})]],
 tags([['LES NUMÉROS UTILES SUR PAPIER','oui',.25,K('b5',2.8,-.1)],['TÉLÉPHONE DÉCHARGÉ','alerte',K('b5',2.8,0)]])),
// <<< ajouts
// 8. fin
fin3('heros',{fond:'salon',lum:'jour'},[['Connais les risques et les canaux officiels','oui'],['Fais un plan d’urgence en famille','oui'],['Kit : eau et nourriture','oui'],['Pense aux voisins fragiles','oui']]),
];
