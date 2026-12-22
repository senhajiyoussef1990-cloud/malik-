/* STYLE3 OUTILS3 */
['fumée','feu','filmer','danger'].forEach(w=>RED_W.add(w));['éloigne-toi','perpendiculairement','route','112','repères','aide'].forEach(w=>GREEN_W.add(w));
fonds3(['foret','foretfeu','quartier','routejour']);
const R3=(o={})=>PE('rando',540,310,690,o),COLF=(c,x,y,s,o={})=>fumee3(c,x,y,s,{w:300,h:900,n:36,col:['#5b5f66','#7d828a','#a3a8b0'],...o});
const marche=(v=1.6)=>({walk:(TNOW*v)%1});
// lisière : la colonne de fumée au-dessus des arbres
const LIS=(o={})=>plan3({par:1,vig:.3,flou:o.flou,cam:o.cam||[{x:540,y:900,z:1.02},{x:540,y:880,z:1.1}],fond:(c,t)=>{c.save();if(o.fl)c.filter=`blur(${o.fl}px)`;c.fillStyle=lg(c,0,0,0,1300,[[0,'#6fb4e6'],[1,'#dff0f2']]);c.fillRect(-200,-200,1500,2400);halo3b(c,640,1010,420,'255,120,40',.55);COLF(c,640,560,1.12);c.fillStyle=lg(c,0,1300,0,1950,[[0,'#6fae5c'],[1,'#3c7a42']]);c.fillRect(-200,1250,1500,1000);plg3(c,[[500,1260],[600,1260],[1000,2100],[60,2100]],'#dcc18a');for(const [k,y,r] of [['#5f9f6c',1090,86],['#3f8452',1180,104],['#2c6a42',1270,100]])for(let i=-1;i<10;i++){const s=mulberry(i+y);boule3(c,i*132+s()*50,y+s()*50,r+s()*30,k,c3mel(k,1.18));}c.restore();},persos:o.persos,hud:o.hud,devant:o.devant});
// >>> ajouts
["risque", "incendie"].forEach(w=>RED_W.add(w));["tissu", "sol", "renseigne-toi"].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,LIS()],[2.3,LIS({fl:7,persos:[t=>R3({ex:'peur',gaze:[.6,-.7]})],cam:[{z:1},{z:1.07}]})]],
 (c,t)=>accroche3(c,t,['un feu de forêt te','surprenait en randonnée ?'])),
// 2. colonne de fumée ; ne pas filmer
plans3([[0,LIS({cam:[{x:600,y:760,z:1.12},{x:620,y:720,z:1.25}]})],
 [K('promenade2',3.6,-.6),LIS({fl:4,persos:[t=>R3({ex:'inquiet',gaze:[.6,-.6]})],cam:[{z:1},{z:1.05}]})],
 [K('filmer',5.77,-.45),plan3({fond:'foret',flou:12,lum:'jour',cam:[{z:1},{z:1.05}],hud:(c,t)=>{tel3(c,540,940,1180,-.05,ecranFilm);tampon3(c,860,560,130,'non',t-.7);}})]],
 tags([['UNE COLONNE DE FUMÉE','alerte',.4,K('promenade2',3.6,-.6)],['NE FILME PAS, PARS','non',K('filmer',5.77,-.3)]])),
// 3. chemins existants ; perpendiculaire au vent
plans3([[0,plan3({fond:'foret',cam:[{x:540,y:1000,z:1.02},{x:540,y:980,z:1.1}],derriere:c=>halo3b(c,540,900,500,'255,120,40',.35),persos:[t=>R3({u:lerp(170,235,clamp(t/4)),haut:lerp(860,760,clamp(t/4)),...marche(1.9),ex:'inquiet'})],hud:(c,t)=>tampon3(c,870,600,105,'oui',t-2.9)})],
 [K('possible3',4.5,-.2),plan3({fond:'foret',flou:12,lum:'jour',cam:[{z:1},{z:1.05}],hud:(c,t)=>{carteFeu3(c,540,960,1.02,1);for(let i=0;i<3;i++){const q=(TNOW*.7+i/3)%1;c.save();c.globalAlpha=Math.sin(q*Math.PI);fleche3(c,[[330+i*150,lerp(720,860,q)],[330+i*150,lerp(820,960,q)]],'#fff',18,1);c.restore();}const k=ease(clamp((t-.9)/1.3));if(k>0)fleche3(c,[[230,1082],[450,1086],[680,1096],[lerp(300,905,k),1084]].slice(0,k<.3?2:k<.65?3:4),VERT3,30,1);tampon3(c,850,1290,85,'oui',t-2.2);}})]],
 tags([['PAR LES CHEMINS EXISTANTS','oui',.3,K('possible3',4.5,-.2)]])),
// 4. rejoindre une route, zone habitée ; ne pas retourner
plans3([[0,plan3({fond:'routejour',lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>R3({u:200,haut:900,x:lerp(180,480,ease(clamp(t/2))),...(t<2?{...marche(1.7),turn:.65}:{}),ex:'neutre'})]})],
 [K('zone4',3.3,-.5),plan3({fond:'quartier',lum:'jour',flou:1,cam:[{z:1},{z:1.06}],persos:[t=>R3({u:230,haut:790,...marche(1.6),ex:'sourire'})],hud:(c,t)=>tampon3(c,870,600,105,'oui',t-.5)})],
 [K('retourne',4.58,-.3),plan3({fond:'foretfeu',cam:[{x:540,y:1000,z:1.04},{x:540,y:980,z:1.12}],devant:(c,t)=>fumee3(c,540,640,1,{w:1000,h:240,n:22,col:['#4a3a36','#6b5148','#8a6a5a'],al:.6}),hud:(c,t)=>tampon3(c,540,980,170,'non',t-.35)})]],
 tags([['REJOINS','oui',.25,K('retourne',4.58,-.3)]])),
// 5. appeler le 112, donner des repères
plans3([[0,gTel('foret','112',{lum:'jour'})],
 [K('decris5',2.6,-.15),plan3({fond:'foret',flou:2,lum:'jour',cam:[{z:1},{z:1.06}],devant:(c)=>pancarte3(c,800,1160,1.0,'f'),persos:[t=>R3({x:400,u:270,haut:720,ex:'ferme',gaze:[.6,-.1],R:{to:[.46,-.3],hand:'grip',ang:-1.85,av:.4,objet:(c,p,an,u)=>tel3(c,p[0]-.03*u,p[1]-.05*u,.95*u,.1,()=>{})},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.rando,1);}})]})],
 [K('parkings5',3.7,-.2),gros({fond:'foret',flou:4,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{pancarte3(c,330,1190,1.25,'P');autoPr3(c,760,1500,120,'bleu',{});})],
 [K('localiser5',7.0,-.7),gEcran('foret',(e)=>{e.shadowColor='transparent';e.save();e.scale(.001,.001);e.fillStyle='#8fc48a';e.fillRect(-200,-400,400,800);for(let i=0;i<24;i++){const r=mulberry(i+9);boule3(e,-180+r()*360,-330+r()*660,22+r()*14,'#4a9558','#6fb573');}e.strokeStyle='#e6cf9c';e.lineWidth=26;e.beginPath();e.moveTo(-190,200);e.bezierCurveTo(-60,120,20,40,190,-120);e.stroke();const q=Math.abs(Math.sin(TNOW*4))*16;e.translate(10,40-q);e.fillStyle='#e8373d';e.beginPath();e.arc(0,-74,46,Math.PI*.85,Math.PI*2.15);e.lineTo(0,10);e.closePath();e.fill();e.fillStyle='#fff';e.beginPath();e.arc(0,-74,18,0,TAU);e.fill();e.restore();},{lum:'jour'})]],
 tags([['DÈS QUE TU PEUX','oui',.35,K('decris5',2.6,-.15)]])),
// 6. pas de réseau
plans3([[0,gEcran('foret',ecranReseau,{lum:'jour'})],
 [K('continue6',2.0,-.1),plan3({fond:'foret',lum:'jour',cam:[{z:1.02},{z:1.08}],persos:[t=>R3({u:240,haut:750,...marche(1.9),ex:'inquiet'})]})],
 [K('aide',3.45,-.35),plan3({fond:'foret',flou:2,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>R3({x:320,u:250,haut:740,ex:'inquiet',gaze:[.7,0],turn:.25,R:{to:[.6,.3],hand:'open',ang:-1.1}}),t=>PE('randoF',780,245,750,{ex:'neutre',gaze:[-.7,0],turn:-.25})]})],
 [K('retourne6',5.5,-.2),plan3({fond:'foret',flou:1,lum:'jour',cam:[{z:1.02},{z:1.08}],devant:(c)=>{barriere3(c,540,1440,330);},derriere:c=>COLF(c,560,420,.7,{h:500,w:420}),hud:(c,t)=>tampon3(c,860,620,120,'non',t-.4)})]],
 tags([['PLUS DE RÉSEAU ?','alerte',.3,K('continue6',2.0,-.1)]])),
// >>> ajouts
// nez et bouche couverts, près du sol
plans3([[0,plan3({fond:'foret',flou:4,lum:'chaud',cam:[{z:1},{z:1.06}],derriere:c=>fumee3(c,540,520,1.1,{w:1000,h:420,n:30,col:['#5b5f66','#7d828a','#a3a8b0'],al:.85}),persos:[t=>R3({ex:'tousse',gaze:[.3,-.3],R:leve(t,Kv('b1',2.4,-1.3),{to:[.1,-.1],hand:'rest',ang:-2.55,av:.45,objet:(c,p,an,u)=>ob3(c,p[0]-.1*u,p[1]-.06*u,.0025*u,.05,()=>{const q=P2('M-130 -76 Q0 -110 130 -76 L112 70 Q0 118 -112 70 Z');forme(c,q,'#dff2fb','#5ba3c4',10);c.strokeStyle='#9fd2e8';c.lineWidth=8;for(const Y of [-30,14]){c.beginPath();c.moveTo(-96,Y);c.quadraticCurveTo(0,Y-22,96,Y);c.stroke();}})},false,.45),apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'rest',P3.rando,1);}})],hud:(c,t)=>{c.fillStyle='rgba(150,150,150,.16)';c.fillRect(0,0,1080,1920);}})],
 [K('b2',3.1,-.1),plan3({fond:'foret',flou:3,lum:'chaud',cam:[{z:1},{z:1.05}],persos:[t=>accroupi3('rando',540,1560,215,{ex:'inquiet',gaze:[.4*Math.sin(t*3),.2],L:{to:[-.5,1.0],hand:'rest',ang:-.6},R:{to:[.1,-.1],hand:'rest',ang:-2.55,av:.45,objet:(c,p,an,u)=>ob3(c,p[0]-.1*u,p[1]-.06*u,.0025*u,.05,()=>{const q=P2('M-130 -76 Q0 -110 130 -76 L112 70 Q0 118 -112 70 Z');forme(c,q,'#dff2fb','#5ba3c4',10);})},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'rest',P3.rando,1);}})],devant:c=>fumee3(c,540,560,1.15,{w:1050,h:420,n:32,col:['#5b5f66','#7d828a','#a3a8b0']}),hud:(c,t)=>tampon3(c,860,1010,105,'oui',t-.6)})]],
 tags([['COUVRE TON NEZ ET TA BOUCHE','oui',.25,K('b2',3.1,-.1)],['RESTE PRÈS DU SOL','oui',K('b2',3.1,0)]])),
// le risque d'incendie du jour
plans3([[0,plan3({fond:'quartier',flou:4,lum:'jour',cam:[{z:1},{z:1.06}],derriere:c=>sacD3(c,540,1330,.95,'#2f8fe0'),persos:[t=>R3({ex:'sourire',gaze:[.2,.5]})]})],
 [K('b3',1.4,-.15),gEcran('foret',ecranRisque(t=>lerp(.1,.82,ease(clamp((t-.3)/1.1)))+.012*Math.sin(TNOW*5)),{lum:'jour'})]],
 tags([['AVANT DE PARTIR EN RANDONNÉE','oui',.25,K('b3',1.4,-.15)],['LE RISQUE D’INCENDIE DU JOUR','alerte',K('b3',1.4,-.05)]])),
// <<< ajouts
// 7. fin
fin3('rando',{fond:'quartier',lum:'jour'},[['Ne filme pas : pars','non'],['Éloigne-toi, perpendiculaire au vent','oui'],['Vise une route ou une zone habitée','oui'],['112 avec des repères précis','oui']]),
];
