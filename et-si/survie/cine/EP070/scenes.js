/* STYLE3 OUTILS3 */
['dangereux','fumée','toxique'].forEach(w=>RED_W.add(w));['abri','bâtiment','ferme','arrête','centrale','messages'].forEach(w=>GREEN_W.add(w));
fonds3(['quartier','salon','piece','cuisine']);
const TOX=['#5f6650','#7d8462','#a3a878'],marche=()=>({walk:(TNOW*1.6)%1});
const nuage3=(c,x,y,s,o={})=>fumee3(c,x,y,s,{col:TOX,w:1000,h:420,n:34,...o});
const SCENES=[
// 1. accroche
plans3([[0,plan3({fond:'quartier',cam:[{x:540,y:900,z:1.02},{x:540,y:880,z:1.1}],devant:(c,t)=>{nuage3(c,lerp(-420,80,clamp(t/2.8)),560,1.05);}})],
 [2.7,plan3({fond:'quartier',flou:7,lum:'jour',cam:[{z:1},{z:1.07}],derriere:c=>nuage3(c,120,560,1),persos:[t=>PE('ami',560,330,690,{ex:'peur',gaze:[-.8,-.5],turn:-.35})]})]],
 (c,t)=>accroche3(c,t,['un nuage de fumée toxique','approchait de ton quartier ?'])),
// 2. alerte et mise à l'abri
plans3([[0,gEcran('salon',ecranAlerte())],
 [K('fumee',2.4,-.35),plan3({fond:'quartier',cam:[{x:540,y:900,z:1.02},{x:540,y:900,z:1.08}],devant:(c,t)=>{nuage3(c,lerp(-160,160,clamp(t/2)),540,1.15);}})],
 [K('elles2',3.85,-.1),maisonC3({ciel:(c)=>nuage3(c,120,420,1.1),persos:[t=>({who:'ami',x:lerp(-40,430,ease(clamp((t-.2)/1.5))),sol:1374,turn:t<1.7?.6:0,...(t<1.7?marche():{}),ex:t<1.7?'inquiet':'neutre'})],hud:(c,t)=>tampon3(c,870,560,105,'oui',t-1.8)})]],
 tags([['DÉGAGEMENT DE FUMÉE DANGEREUX','alerte',.4,K('elles2',3.85,-.1)],['METS-TOI À L’ABRI','oui',K('abri',5.17,-.8)]])),
// 3. le bâtiment le plus proche
plans3([[0,plan3({fond:'quartier',flou:1,lum:'jour',cam:[{x:540,y:1000,z:1.05},{x:540,y:980,z:1.12}],derriere:c=>nuage3(c,60,560,.95),persos:[t=>PE('ami',lerp(250,560,clamp(t/1.6)),200,910,{...marche(),turn:.7,ex:'inquiet'})]})],
 [K('accessible3',1.6,-.1),gros({fond:'quartier',flou:7,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:850,my:560,tm:1.2},(c,t)=>{const k=ease(clamp((t-.3)/.6));dr(c,250,480,580,1000,'#fff',10);dr(c,290,520,500,960,'#ffe0a8');c.save();c.translate(290,0);const w=lerp(120,500,k);const p=P2(`M0 520 L${w} ${520-(1-k)*50} L${w} ${1480+(1-k)*60} L0 1480 Z`);forme(c,p,'#3c8f8a','#1f5652',12);dr(c,w*.1,600,w*.8,300,'rgba(255,255,255,.14)',10);dr(c,w*.1,980,w*.8,400,'rgba(255,255,255,.14)',10);c.fillStyle='#ffd35c';c.beginPath();c.arc(w*.87,1000,20*Math.max(.4,k),0,TAU);c.fill();c.restore();})]],
 tags([['METS-TOI À L’ABRI','oui',.2]])),
// 4. fermer portes et fenêtres
plans3([[0,gros({fond:'salon',flou:6,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{fenetre3(c,540,860,1.3,{k:ease(clamp((t-.5)/.6)),ciel:[[0,'#8fa0a0'],[1,'#c9cfae']],dehors:f=>nuage3(f,-60+40*Math.sin(TNOW),20,.62)});})],
 [K('limiter4',2.05,-.1),gros({fond:'salon',flou:6,lum:'jour',cam:[{z:1.06},{z:1.12}],marque:'oui',mx:870,my:560,tm:1.2},(c,t)=>{fenetre3(c,540,860,1.3,{k:1,ciel:[[0,'#8fa0a0'],[1,'#c9cfae']],dehors:f=>nuage3(f,-20+40*Math.sin(TNOW),0,.7)});for(const [y,i] of [[700,0],[900,1],[1080,2]]){const q=(TNOW*1.1+i*.3)%1;c.save();c.globalAlpha=1-q;fleche3(c,[[-20,y],[120+40*q,y],[190,y],[240,y]],ROUGE3,16,Math.min(1,q*2));c.restore();}})]],
 tags([['BLOQUE L’AIR EXTÉRIEUR','oui',.3]])),
// 5. arrêter la ventilation
plans3([[0,gros({fond:'cuisine',flou:9,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>{ventil3(c,540,860,1.3,1);})],
 [K('ventilation',1.22,.15),gros({fond:'cuisine',flou:9,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:870,my:560,tm:1.25},(c,t)=>{const k=clamp((t-.6)/.7),a=9*(t<.6?t:.6+(k-k*k/2)*.7);ventil3(c,350,820,.95,{a});interr3(c,800,900,.9,t<.6?1:0);mainB3(c,830+(1-eout(clamp(t/.4)))*200,lerp(1500,1010,eout(clamp((t-.05)/.4))),-1.9,420,'point',P3.ami,{manche:P3.ami.top,L:1000,cote:1});})]],
 tags([['ARRÊTE','oui',K('ventilation',1.22,-.5)]])),
// 6. pièce centrale, loin des ouvertures
plans3([[0,maisonC3({ciel:(c)=>nuage3(c,140,420,1.1),ferm:1,persos:[t=>({who:'ami',x:lerp(260,520,ease(clamp((t-.3)/1.4))),sol:1374,turn:t>.3&&t<1.7?.6:0,...(t>.3&&t<1.7?marche():{})})],hud:(c,t)=>{}})],
 [K('piece6',1.95,-.1),plan3({fond:'piece',flou:2,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('ami',540,280,690,{ex:'neutre'})],hud:(c,t)=>tampon3(c,850,600,105,'oui',t-.6)})]],
 tags([['LOIN DES OUVERTURES','oui',.25]])),
// 7. rester attentif aux messages
plans3([[0,plan3({fond:'piece',flou:4,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('ami',560,290,660,{ex:'neutre',gaze:[-.6,.6],turn:-.3})],devant:(c,t)=>peint3(c,f=>{dr(f,-100,1430,800,40,'#8a5a3a');dr(f,-100,1470,800,700,'#a56e44');radio3(f,280,1290,.75);},LUM3.jour,400)})],
 [K('indiqueront7',2.6,-.15),gEcran('piece',ecranAlerte('#1fb45c'),{lum:'jour'})],
 [K('sortir7',3.75,-.2),plan3({fond:'quartier',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('ami',540,250,730,{...marche(),ex:'sourire'})]})]],
 tags([['RESTE ATTENTIF','oui',.25]])),
// 8. fin
fin3('ami',{fond:'piece',lum:'jour'},[['Rejoins vite un bâtiment','oui'],['Ferme portes et fenêtres','oui'],['Coupe la ventilation','oui'],['Attends les consignes pour sortir','oui']]),
];
