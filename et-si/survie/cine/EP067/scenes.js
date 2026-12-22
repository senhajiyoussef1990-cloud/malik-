/* STYLE3 OUTILS3 */
['monte','crue','dangereuses','contrebas'].forEach(w=>RED_W.add(w));['documents','hauteur','réduis','évacuation','instructions','recommandations'].forEach(w=>GREEN_W.add(w));
fonds3(['riviere','salon','jardingris','cuisine','quartier']);
const marche=()=>({walk:(TNOW*1.4)%1});
// coteau : maisons en haut au sec, maisons du bas près de l'eau
const PENTE=(eau,o={})=>plan3({par:1,vig:.3,cam:[{z:1},{z:1.05}],fond:c=>{const w=TEMPS3.pluie;c.fillStyle=lg(c,0,0,0,1300,[[0,w.ciel[0]],[1,w.ciel[1]]]);c.fillRect(-200,-200,1500,2400);},devant:(c,t,d)=>{const M=(x,y,s,col,toit)=>ob3(c,x,y,s,0,()=>{dr(c,-110,-170,220,190,col);plg3(c,[[-140,-166],[0,-290],[140,-166]],toit);dr(c,-84,-130,64,60,'#8cc7e8');dr(c,24,-130,64,60,'#8cc7e8');dr(c,-24,-80,48,100,'#6b4430');});c.fillStyle=lg(c,0,700,0,1900,[[0,'#6f9a68'],[1,'#3f6349']]);c.beginPath();c.moveTo(-200,720);c.bezierCurveTo(200,740,300,1180,660,1250);c.bezierCurveTo(900,1290,1000,1420,1300,1430);c.lineTo(1300,2300);c.lineTo(-200,2300);c.fill();M(120,770,1.0,'#ffe3bd','#c9604a');M(330,1010,.95,'#e3ded6','#8a5a8c');M(620,1240,.95,'#f6d0c4','#c9604a');M(860,1310,.95,'#ffe3bd','#3c8f8a');inonde3(c,eau(t));if(o.sur)o.sur(c,t,d);},hud:(c,t)=>{pluie3(60)(c,t);if(o.hud)o.hud(c,t);}});
// >>> ajouts
["inondée", "courant", "emporter", "berges", "égout", "cave"].forEach(w=>RED_W.add(w));[].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,plan3({fond:'riviere',flou:1,cam:[{x:540,y:900,z:1.02},{x:540,y:860,z:1.1}],devant:(c,t)=>inonde3(c,lerp(1290,1130,ease(clamp(t/2.4)))),hud:pluie3(70)})],
 [2.3,plan3({fond:'riviere',flou:9,lum:'aube',cam:[{z:1},{z:1.07}],persos:[t=>PE('femme',540,330,690,{ex:'peur',gaze:[-.7,.3],turn:-.25})],hud:pluie3(60)})]],
 (c,t)=>accroche3(c,t,['une rivière débordait','près de chez toi ?'])),
// 2. la rivière monte ; quartiers bas
plans3([[0,plan3({fond:'riviere',cam:[{x:540,y:1000,z:1},{x:540,y:1000,z:1.06}],devant:(c,t)=>{inonde3(c,lerp(1330,1215,clamp(t/3.2)));},hud:pluie3(80)})],
 [K('contrebas',3.66,-.6),PENTE(t=>lerp(1420,1245,ease(clamp((t-.2)/1.6))),{sur:(c,t)=>{const k=clamp((t-.6)/.25);c.save();c.globalAlpha=k;c.strokeStyle=ROUGE3;c.lineWidth=16;c.beginPath();c.ellipse(745,1190,280+8*Math.sin(TNOW*7),190,0,0,TAU);c.stroke();c.restore();}})]],
 tags([['LA RIVIÈRE MONTE','alerte',.3,K('contrebas',3.66,-.6)],['LES QUARTIERS BAS EXPOSÉS','alerte',K('contrebas',3.66,-.45)]])),
// 3. avant la crue
plans3([[0,gEcran('salon',ecranCarte(()=>clamp((TNOW%6)-.4)))],
 [K('protege3',2.75,-.15),gros({fond:'salon',flou:6,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:870,my:560,tm:1.7},(c,t)=>{dr(c,300,560,520,1500,'#a56e44',10);for(const y of [590,900,1210,1520])dr(c,330,y,460,286,'#7a4a2c');const q=ease(clamp((t-.5)/.9));for(const [x,h,col] of [[390,180,'#36b3a8'],[470,150,'#e5484d'],[700,120,'#ffd35c']])dr(c,x-28,1186-h,56,h,col,8);docs3(c,560,lerp(1690,780,q),.62,.04*Math.sin(TNOW*3)*(1-q));if(q<1)fleche3(c,[[880,1500],[880,1250],[880,1000],[880,760]],VERT3,22,ease(clamp((t-.3)/.7)));})]],
 tags([['AVANT LA CRUE','info',.25]])),
// 4. réduire ses déplacements
plans3([[0,PENTE(()=>1235)],
 [K('deplacements',1.92,-.35),profil({temps:'pluie',sol:1200,v:0,ech:200,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,'bleu',{}),hud:(c,t)=>{inonde3(c,1210);tampon3(c,850,640,115,'non',t-.35);}})],
 [K('zones4',3.35,-.1),plan3({fond:'riviere',flou:3,lum:'aube',cam:[{z:1},{z:1.06}],persos:[t=>PE('femme',540,250,730,{ex:'inquiet',R:{to:[.72,.25],hand:'open',ang:-1.5},L:{to:[-.72,.25],hand:'open',ang:-1.64}})],hud:pluie3(60)})]],
 tags([['QUAND LES EAUX MONTENT','alerte',.25]])),
// 5. déplacer les objets précieux
plans3([[0,plan3({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('femme',540,270,700,{ex:'neutre',R:{to:[.5,1.15],hand:'grip',ang:-2.7},L:{to:[-.5,1.15],hand:'grip',ang:-.44},apres:(c,R)=>{cadre3(c,R.cou[0]-.1*R.u,R.cou[1]+.75*R.u,.0022*R.u,-.1);boiteC3(c,R.cou[0],R.cou[1]+1.75*R.u,.0032*R.u);for(const [g,A] of [[1,'R'],[-1,'L']]){const h=R[A];if(h)main3(c,h.W[0],h.W[1],h.ang,R.u*1.1,'grip',P3.femme,g);}}})]})],
 [K('precieux',2.85,-.25),maisonC3({temps:'pluie',eau:t=>lerp(1410,1330,clamp(t/2.4)),persos:[t=>{const q=ease(clamp(t/1.5));return {who:'femme',x:lerp(560,800,q)-(t>1.5?ease(clamp((t-1.5)/.8))*170:0),sol:lerp(1374,974,q),walk:t<2.3?(TNOW*1.6)%1:undefined,turn:t<1.5?.6:t<2.3?-.6:0,apres:(c,R)=>boiteC3(c,R.cou[0]+(t<1.5?.35:t<2.3?-.35:0)*R.u,R.cou[1]+1.5*R.u,.0025*R.u)};}],hud:(c,t)=>{pluie3(50)(c,t);tampon3(c,870,540,105,'oui',t-1.7);}})]],
 tags([['SI C’EST SANS DANGER','info',.25,K('precieux',2.85,.5)]])),
// 6. évacuation ordonnée
plans3([[0,gEcran('salon',ecranAlerte())],
 [K('evacuation',1.55,.45),plan3({fond:'jardingris',flou:2,lum:'aube',cam:[{z:1},{z:1.07}],persos:[t=>PE('heros',300,205,790,{...marche(),ex:'neutre'}),t=>PE('femme',790,205,790,{walk:(TNOW*1.4+.5)%1,ex:'neutre'}),t=>PE('enfant',545,150,1080,{walk:(TNOW*1.7+.2)%1,ex:'inquiet'})],derriere:(c)=>{sacD3(c,300,1370,.62,'#e5484d');sacD3(c,790,1370,.62,'#2f8fe0');},hud:pluie3(50)})]],
 tags([['ÉVACUATION ORDONNÉE ?','alerte',.25,K('respecte6',3.0,-.1)],['ÉVACUATION ORDONNÉE ?','oui',K('respecte6',3.0,-.1)]])),
// 7. après la crue : l'eau du robinet
plans3([[0,plan3({fond:'quartier',flou:2,lum:'jour',cam:[{z:1},{z:1.06}],devant:(c,t)=>{c.save();c.globalAlpha=.8;inonde3(c,lerp(1420,1690,clamp(t/1.3)));c.restore();}})],
 [K('verifie7',1.05,.1),gEcran('cuisine',ecranAlerte('#2f8fe0'),{lum:'jour'})],
 [K('robinet',3.59,-.6),gros({fond:'cuisine',flou:8,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{robinet3(c,400,760,1.15,1);verre3(c,572,1330,1.0,clamp(.15+t*.45));},)]],
 tags([['APRÈS LA CRUE','info',.25]])),
// >>> ajouts
// jamais de route inondée
plans3([[0,plan3({fond:'riviere',flou:2,lum:'aube',cam:[{z:1},{z:1.05}],persos:[t=>PE('femme',540,235,790,{ex:'peur',...marche(),R:{to:[.8,.5],hand:'open',ang:-.9},L:{to:[-.8,.5],hand:'open',ang:-2.24}})],devant:(c,t)=>inonde3(c,1400),hud:(c,t)=>{pluie3(70)(c,t);tampon3(c,850,620,120,'non',t-.6);}})],
 [K('b1',2.7,-.25),profil({temps:'pluie',sol:1200,v:0,ech:205,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,'bleu',{}),hud:(c,t)=>{inonde3(c,1200);tampon3(c,850,620,120,'non',t-.35);}})],
 [K('b2',3.6,-.1),profil({temps:'pluie',sol:1200,v:0,ech:205,d:(c,t,Y,E)=>{c.save();c.translate(540+t*t*110,Y+34+16*Math.sin(TNOW*4));c.rotate(.07*Math.sin(TNOW*3)-.05);autoPr3(c,0,0,E,'bleu',{});c.restore();},hud:(c,t)=>{inonde3(c,1130);for(let i=0;i<3;i++){const q=(TNOW*.9+i/3)%1;c.save();c.globalAlpha=Math.sin(q*Math.PI);fleche3(c,[[120+q*500,1330+i*90],[230+q*500,1330+i*90],[330+q*500,1330+i*90]],'#fff',20,1);c.restore();}}})]],
 tags([['NE TRAVERSE JAMAIS UNE ROUTE INONDÉE','non',.25,K('b2',3.6,-.1)],['LE COURANT PEUT T’EMPORTER','alerte',K('b2',3.6,0)]])),
// enfants loin des berges et des bouches d'égout
plans3([[0,plan3({fond:'riviere',flou:2,lum:'aube',cam:[{z:1},{z:1.05}],persos:[t=>PE('femme',360,235,740,{ex:'inquiet',gaze:[.6,.5],turn:.2,...marche(),R:{to:[.72,1.62],hand:'rest',ang:1.2}}),t=>PE('enfant',700,170,980,{ex:'inquiet',walk:(TNOW*1.6+.3)%1,L:{to:[-.95,.95],hand:'rest',ang:-2.4}})],hud:pluie3(50)})],
 [K('b3',1.7,-.15),plan3({par:1,vig:.34,cam:[{z:1},{z:1.08}],fond:c=>{dr(c,-200,-200,1500,2400,'#4a5364');dr(c,-200,-200,1500,760,'#8f95a2');dr(c,-200,540,1500,50,'#c3c8d2');for(let i=0;i<8;i++){dr(c,-120+i*180,-200,8,740,'#7d8390');}},devant:(c,t)=>{c.save();c.fillStyle='rgba(112,94,74,.72)';c.fillRect(-200,640,1500,1500);c.restore();egout3(c,540,1060,1.5);},hud:(c,t)=>{pluie3(70)(c,t);tampon3(c,850,620,120,'non',t-.4);}})]],
 tags([['GARDE LES ENFANTS LOIN DES BERGES','alerte',.25,K('b3',1.7,-.15)],['ET DES BOUCHES D’ÉGOUT','alerte',K('b3',1.7,0)]])),
// pas à la cave
plans3([[0,plan3({par:1,vig:.4,cam:[{x:540,y:960,z:1},{x:540,y:1000,z:1.1}],fond:(c,t)=>cave3(c,ease(clamp(t/2.6))),hud:(c,t)=>tampon3(c,540,800,150,'non',t-.8)})]],
 tags([['NE DESCENDS PAS À LA CAVE','non',.25]])),
// <<< ajouts
// 8. fin
fin3('femme',{fond:'quartier',lum:'jour'},[['Avant : documents en hauteur','oui'],['Eaux qui montent : limite tes trajets','alerte'],['Évacuation : suis les autorités','oui'],['Après : consignes sur l’eau du robinet','oui']]),
];
