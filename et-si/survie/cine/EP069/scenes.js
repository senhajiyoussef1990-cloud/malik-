/* STYLE3 OUTILS3 */
['trembler','bloquer','câbles'].forEach(w=>RED_W.add(w));['arrêter','demeure','radio','attends','secours'].forEach(w=>GREEN_W.add(w));
excCouleur('ne sors pas','sors');
fonds3(['routejour','quartier']);
const CO=(o={})=>({who:'femme',x:540,u:350,haut:575,...o}),ECH={ech:104,L:[-5,4.4],voies:[-1.3],v:0};
const CAB=(o,p)=>cabine({v:0,col:'vert',persos:[t=>CO(typeof p==='function'?p(t):p)],...o});
const ROUT=(o={})=>auVolant({who:'femme',vit:o.vit??.35,monde:t=>({ville:1,v:o.v??9,objets:o.objets||[]}),...o.plus});
// bandes blanches de l'accotement + fissures de la chaussée
const crevasse=(c,M)=>{for(const [x,y,a,s] of [[-2.6,-3,.3,.7],[.6,2.5,-.5,.8],[2.4,-6,.2,.6]])fissure3(c,...M(x,y),s,a,1);};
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
// 8. fin
fin3('femme',{fond:'routejour',lum:'jour'},[['Arrête-toi sans danger','oui'],['Ne bloque pas la circulation','oui'],['Reste dans le véhicule, écoute la radio','oui'],['Câbles sur la voiture : ne sors pas','alerte']]),
];
