/* STYLE3 OUTILS3 */
['trembler','bloquer','câbles'].forEach(w=>RED_W.add(w));['arrêter','demeure','radio','attends','secours'].forEach(w=>GREEN_W.add(w));
excCouleur('ne sors pas','sors');
fonds3(['routejour','quartier']);
const CO=(o={})=>({who:'femme',x:540,u:350,haut:575,...o}),ECH={ech:104,L:[-5,4.4],voies:[-1.3],v:0};
const CAB=(o,p)=>cabine({v:0,col:'vert',persos:[t=>CO(typeof p==='function'?p(t):p)],...o});
const ROUT=(o={})=>auVolant({who:'femme',vit:o.vit??.35,monde:t=>({ville:1,v:o.v??9,objets:o.objets||[]}),...o.plus});
// bandes blanches de l'accotement + fissures de la chaussée
const crevasse=(c,M)=>{for(const [x,y,a,s] of [[-2.6,-3,.3,.7],[.6,2.5,-.5,.8],[2.4,-6,.2,.6]])fissure3(c,...M(x,y),s,a,1);};
// >>> ajouts
["bâtiments", "arbres", "lignes", "pont", "tunnel", "abîmée", "répliques"].forEach(w=>RED_W.add(w));["distance", "attends", "lentement"].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,tremble(ROUT({v:8}),t=>1.2*clamp(t/.4))],
 [2.2,tremble(CAB({v:3,cam:[{z:1},{x:540,y:960,z:1.06}],yc:1640},()=>({u:315,haut:690,ex:'peur',gaze:[.7*Math.sin(TNOW*5),0]})),1)]],
 (c,t)=>accroche3(c,t,['un séisme te surprenait','au volant ?'])),
// 2. le sol tremble ; s'arrêter sans danger
plans3([[0,tremble(ROUT({v:9}),t=>1.2*clamp((t-1.2)/.5))],
 [2.55,tremble(CAB({v:3,cam:[{z:1.02},{x:540,y:880,z:1.12}]},()=>({ex:'peur',gaze:[.6*Math.sin(TNOW*5),0]})),1)],
 [K('arreter',3.49,-.2),tremble(dessus3({...ECH,v:0,d:(c,t,M,E)=>{crevasse(c,M);const q=ease(clamp((t-.2)/1.7));autoDe3(c,...M(lerp(.6,3.35,q),lerp(6,-1.5,q)),E*.94,.34*Math.sin(q*Math.PI),'vert',{clig:1,stop:q>.6,warn:q>.95});autoDe3(c,...M(-3.1,-4),E*.94,Math.PI,'gris',{stop:1});if(q>.97)tampon3(c,...M(3.0,-4.6),90,'oui',t-1.85);}}),.6)]],
 tags([['LE SOL TREMBLE','alerte',K('trembler',1.78,-.5),K('arreter',3.49,-.2)],['ARRÊTE-TOI SANS DANGER','oui',K('arreter',3.49,-.05)]])),
// 3. laisser passer les secours
plans3([[0,dessus3({...ECH,d:(c,t,M,E)=>{crevasse(c,M);autoDe3(c,...M(.6,-2),E*.94,.5,'vert',{});camDe3(c,...M(.6,6.2),E*.94,0,'#e5484d');gyroDe3(c,...M(.6,4.2),E);},hud:(c,t)=>tampon3(c,250,640,115,'non',t-.8)})],
 [K('laisser3',2.4,-.15),dessus3({...ECH,d:(c,t,M,E)=>{crevasse(c,M);autoDe3(c,...M(3.35,-.6),E*.94,0,'vert',{warn:1});const y=lerp(9,-11,clamp(t/2.0));camDe3(c,...M(.3,y),E*.94,0,'#e5484d');gyroDe3(c,...M(.3,y-2),E);},hud:(c,t)=>tampon3(c,250,640,115,'oui',t-.9)})]],
 tags([['NE BLOQUE PAS LA ROUTE','alerte',.2]])),
// 4. rester dans le véhicule
plans3([[0,tremble(CAB({cam:[{z:1.02},{x:540,y:900,z:1.14}],hud:(c,t)=>tampon3(c,860,620,110,'oui',t-1.4)},t=>({ex:mixEx('inquiet','neutre',seg(t,.8,1.6)),gaze:[.3*Math.sin(t*2),-.1]})),t=>.7*(1-clamp(t/1.6)))]],
 tags([['UNE FOIS ARRÊTÉ','info',.2]])),
// 5. la radio
plans3([[0,CAB({cam:[{z:1.02},{z:1.07}]},t=>({ex:'neutre',gaze:[.5,.7],turn:.2}))],
 [K('informations5',.9,-.1),gros({fond:'routejour',flou:14,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>{dr(c,-200,1140,1500,1000,'#232a3c');dr(c,-200,1120,1500,30,'#39435c');autoradio3(c,540,980,1.15);for(let i=0;i<3;i++){const q=(TNOW*.9+i/3)%1;c.strokeStyle=`rgba(255,255,255,${.85*(1-q)})`;c.lineWidth=15;c.beginPath();c.arc(540,780,90+260*q,-Math.PI*.78,-Math.PI*.22);c.stroke();}mainB3(c,820,1090+(1-eout(clamp(t/.4)))*500,-2.2,430,'point',P3.femme,{manche:P3.femme.top,L:900,cote:1});})]],
 tags([['ÉCOUTE LA RADIO','oui',K('informations5',.9,0)]])),
// 6. câbles sur la voiture
plans3([[0,profil({sol:1190,ech:215,v:0,glissiere:false,cam:[{x:540,y:1000,z:1},{x:540,y:1040,z:1.07}],d:(c,t,Y,E)=>{autoPr3(c,540,Y+55,E,'vert',{});const k=ease(clamp((t-.1)/.35));c.save();c.strokeStyle='#14181f';c.lineWidth=15;c.lineCap='round';c.beginPath();c.moveTo(1000,-100);c.bezierCurveTo(960,lerp(200,500,k),lerp(900,760,k),lerp(300,Y-300,k),lerp(860,600,k),lerp(500,Y-250,k));if(k>.9)c.bezierCurveTo(480,Y-262,400,Y-250,300,Y-130);c.stroke();if(k>.9)for(let i=0;i<9;i++){const r=mulberry(i+Math.floor(TNOW*14)*9),A=r()*TAU,L=40+r()*80;c.strokeStyle=i%2?'#ffe07a':'#fff';c.lineWidth=8;c.beginPath();c.moveTo(300,Y-130);c.lineTo(300+Math.cos(A)*L,Y-130+Math.sin(A)*L*.8);c.stroke();}c.restore();}})],
 [K('sors6',2.35,-.2),CAB({cam:[{z:1.02},{x:540,y:880,z:1.12}],hud:(c,t)=>tampon3(c,860,620,120,'non',t-.3)},t=>({ex:'peur',gaze:[-.8,.2],turn:-.4}))]],
 tags([])),
// 7. attendre les secours
plans3([[0,CAB({cam:[{z:1.02},{x:540,y:900,z:1.1}]},t=>({ex:'inquiet',gaze:[.6*Math.sin(t*1.8),0]}))],
 [K('secours',2.95,-.9),plan3({fond:'quartier',flou:3,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('pompier',540,250,720,{walk:(TNOW*1.5)%1,ex:'neutre'})],derriere:(c)=>{const on=Math.sin(TNOW*14)>0;halo3b(c,on?180:900,700,380,'95,180,255',.5);}})]],
 tags([['DANS CETTE SITUATION','alerte',.2,K('secours',2.95,-.9)],['DANS CETTE SITUATION','oui',K('secours',2.95,-.9)]])),
// >>> ajouts
// à distance des bâtiments, arbres et lignes
plans3([[0,profil({sol:1210,ech:110,v:0,glissiere:false,cam:[{x:540,y:1000,z:1},{x:540,y:1000,z:1.05}],d:(c,t,Y,E)=>{const b=(x,w,h,k)=>{dr(c,x,Y-60-h,w,h,k);for(let i=0;i<Math.floor(h/90);i++)for(let j=0;j<Math.floor(w/60);j++)dr(c,x+18+j*60,Y-40-h+i*90,34,50,'#bfe0f5');};b(-40,190,560,'#c98d6e');b(160,130,400,'#a9b4c4');arbreV3(c,350,Y-40,.62,.05*Math.sin(TNOW*3));autoPr3(c,790,Y+60,E,'vert',{warn:1});const k=ease(clamp((t-.9)/.5));cote3h(c,360,560,Y+130,k);}})],
 [K('b1',3.0,-.1),profil({sol:1210,ech:110,v:0,glissiere:false,cam:[{x:540,y:1000,z:1.05},{x:540,y:1000,z:1.09}],d:(c,t,Y,E)=>{pylone3(c,150,Y-30,1.05);c.strokeStyle='#2b3140';c.lineWidth=7;for(const g of [0,60]){c.beginPath();c.moveTo(-200,Y-560+g);c.quadraticCurveTo(60,Y-470+g,150,Y-600+g);c.stroke();}autoPr3(c,790,Y+60,E,'vert',{warn:1});cote3h(c,330,560,Y+130,ease(clamp((t-.1)/.4)));},hud:(c,t)=>tampon3(c,850,680,105,'oui',t-.6)})]],
 tags([['ARRÊTE-TOI À DISTANCE','oui',.25]])),
// ni sur un pont, ni dessous, ni dans un tunnel
plans3([[0,plan3({par:1,vig:.3,cam:[{z:1},{z:1.05}],fond:c=>{const w=TEMPS3.jour;c.fillStyle=lg(c,0,0,0,1200,[[0,w.ciel[0]],[1,w.ciel[1]]]);c.fillRect(-200,-200,1500,2400);},devant:(c,t)=>{pontC3(c,1010);autoPr3(c,540,1000,96,'vert',{warn:1});},hud:(c,t)=>tampon3(c,850,680,110,'non',t-.45)})],
 [K('b2',2.0,-.15),plan3({par:1,vig:.3,cam:[{z:1},{z:1.05}],fond:c=>{const w=TEMPS3.jour;c.fillStyle=lg(c,0,0,0,1200,[[0,w.ciel[0]],[1,w.ciel[1]]]);c.fillRect(-200,-200,1500,2400);dr(c,-200,1240,1500,900,'#5d6472');dr(c,-200,1180,1500,64,'#7dbb5c');},devant:(c,t)=>{for(const X of [150,930]){dr(c,X-46,820,92,440,'#a9aeb8',6);}dr(c,-200,740,1500,96,'#8f95a2');dr(c,-200,722,1500,24,'#454b5b');autoPr3(c,540,1330,128,'vert',{warn:1});},hud:(c,t)=>tampon3(c,850,640,110,'non',t-.3)})],
 [K('b3',2.9,-.3),plan3({par:1,vig:.3,cam:[{z:1},{z:1.08}],fond:c=>{const w=TEMPS3.jour;c.fillStyle=lg(c,0,0,0,1200,[[0,w.ciel[0]],[1,w.ciel[1]]]);c.fillRect(-200,-200,1500,2400);dr(c,-200,1240,1500,1000,'#7dbb5c');},devant:(c,t)=>{tunnel3(c,540,1290,1.0);plg3(c,[[260,1290],[820,1290],[1180,2100],[-100,2100]],'#5d6472');for(let i=0;i<3;i++)dr(c,528-i*4,1360+i*150,24+i*8,70+i*20,'#fff');autoAr3(c,670,1330,120,'vert',{stop:1});},hud:(c,t)=>tampon3(c,850,640,110,'non',t-.3)})]],
 tags([['NI SUR UN PONT, NI DESSOUS','non',.2,K('b3',2.9,-.3)],['NI DANS UN TUNNEL','non',K('b3',2.9,-.2)]])),
// attendre la fin des secousses
plans3([[0,tremble(CAB({cam:[{z:1.02},{x:540,y:900,z:1.1}]},t=>({ex:mixEx('peur','neutre',seg(t,1.0,1.7)),gaze:[.5*Math.sin(t*4),0]})),t=>1.2*(1-clamp((t-.4)/1.2)))],
 [K('b4',1.7,.1),profil({sol:1200,ech:190,v:0,glissiere:false,cam:[{z:1},{z:1.04}],d:(c,t,Y,E)=>{autoPr3(c,470,Y+40,E,'vert',{warn:1});perso3(c,{who:'femme',x:890,sol:Y+130,u:112,ex:'neutre',gaze:[.6*Math.sin(t*2.4),-.2],turn:.2*Math.sin(t*2.4)});},hud:(c,t)=>tampon3(c,240,640,105,'oui',t-.6)})]],
 tags([['ATTENDS LA FIN DES SECOUSSES','oui',.25]])),
// repartir lentement
plans3([[0,auVolant({who:'femme',vit:.13,monde:t=>({ville:1,v:3})})],
 [K('b5',1.7,-.15),tremble(dessus3({...ECH,v:0,d:(c,t,M,E)=>{crevasse(c,M);for(const [x,y,a,s] of [[-.4,-1.4,.8,1.0],[.2,-3.6,-.4,.9]])fissure3(c,...M(x,y),s,a,1);const q=clamp(t/3.4);autoDe3(c,...M(1.0+1.35*Math.sin(clamp(q*1.3)*Math.PI*.5),lerp(7,1.2,q)),E*.94,.2*Math.sin(q*Math.PI*1.4),'vert',{});}}),t=>t>1.7?.9:0)]],
 tags([['REPARS LENTEMENT','oui',.25,K('b5',1.7,-.15)],['LA CHAUSSÉE PEUT ÊTRE ABÎMÉE','alerte',K('b5',1.7,0)]])),
// <<< ajouts
// 8. fin
fin3('femme',{fond:'routejour',lum:'jour'},[['Arrête-toi sans danger','oui'],['Ne bloque pas la circulation','oui'],['Reste dans le véhicule, écoute la radio','oui'],['Câbles sur la voiture : ne sors pas','alerte']]),
];
