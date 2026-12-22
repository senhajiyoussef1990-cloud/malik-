/* STYLE3 OUTILS3 */
['brûlure','douleur','démangeaisons','frictionner','gratter','alcool','graves','respirer','morte','nombreuses'].forEach(w=>RED_W.add(w));
['reviens','rivage','rince','mer','secours','observe','112','renonce'].forEach(w=>GREEN_W.add(w));
fonds3(['plage','mer','fondmarin','poste','sable']);
const BA=(x,u,haut,o={})=>PE('baigneur',x,u,haut,o),SA=(x,u,haut,o={})=>PE('sauveteuse',x,u,haut,o),SO=(x,u,haut,o={})=>PE('sauveteur',x,u,haut,o);
const PB=P3.baigneur,J='jour';
// il se tient le bras piqué : l'autre main entoure l'avant-bras
const BRAS={R:{to:[.95,.75],hand:'open',ang:-1.1},L:{to:[.45,1.12],hand:'grip',ang:-.2}};
const mal=(x,u,haut,o={})=>BA(x,u,haut,{ex:'inquiet',gaze:[.5,.5],...BRAS,...o});
const DOUL={brow:.1,ang:.85,eye:.35,low:.5,curve:-.7,open:.35,wide:.2};
const nuee=(L)=>(c,t)=>L.forEach(([x,y,s,ph,v=1],i)=>meduse3(c,x+Math.sin(t*.6*v+ph)*22,y-t*26*v,s,t+ph,{ph,a:.92,...(i%3===1?{col:'190,170,255',col2:'90,90,210'}:{})}));
// eau transparente au premier plan avec la méduse visible dedans
const flot=(y,L)=>(c,t)=>{eau3(c,TNOW,y);L.forEach(([x,yy,s,ph,x1])=>{const q=ease(clamp(t/2));meduse3(c,lerp(x,x1??x,q),yy+Math.sin(t*1.4+ph)*12,s,TNOW,{ph,a:.86,long:1.5});});c.save();c.globalAlpha=.32;eau3(c,TNOW+2,y+150);c.restore();};
const loupe=(c,x,y,r)=>{c.save();c.translate(x,y);c.lineCap='round';c.strokeStyle='#8a5836';c.lineWidth=46;c.beginPath();c.moveTo(r*.78,r*.78);c.lineTo(r*1.5,r*1.5);c.stroke();c.strokeStyle='#2b2f3c';c.lineWidth=30;c.beginPath();c.arc(0,0,r,0,TAU);c.stroke();c.strokeStyle='#dfe6ee';c.lineWidth=12;c.stroke();c.fillStyle='rgba(210,240,255,.2)';c.beginPath();c.arc(0,0,r-14,0,TAU);c.fill();c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=12;c.beginPath();c.arc(0,0,r*.74,3.5,4.4);c.stroke();c.restore();};
const alcool3=(c,x,y,s)=>{c.save();c.translate(x,y);c.scale(s,s);const b=new Path2D();b.moveTo(-90,-150);b.quadraticCurveTo(-90,-205,-42,-225);b.lineTo(-42,-265);b.lineTo(42,-265);b.lineTo(42,-225);b.quadraticCurveTo(90,-205,90,-150);b.lineTo(90,190);b.quadraticCurveTo(90,215,65,215);b.lineTo(-65,215);b.quadraticCurveTo(-90,215,-90,190);b.closePath();forme(c,b,'#e9f4f8','#7a95a8',9);c.fillStyle='rgba(120,200,230,.55)';c.beginPath();c.roundRect(-81,-90,162,296,18);c.fill();const k=new Path2D();k.roundRect(-52,-330,104,74,14);forme(c,k,'#e8373d','#9a1d25',9);c.fillStyle='#fff';c.beginPath();c.roundRect(-81,-50,162,150,6);c.fill();c.fillStyle='#e8373d';c.beginPath();c.moveTo(0,-32);c.bezierCurveTo(26,4,40,22,40,44);c.arc(0,44,40,0,Math.PI);c.bezierCurveTo(-40,22,-26,4,0,-32);c.fill();c.fillStyle='rgba(255,255,255,.6)';c.beginPath();c.roundRect(-66,-140,16,320,8);c.fill();c.restore();};
// gros plan de l'avant-bras piqué, sur la plage floue
const gBras=(o={})=>gros({fond:'plage',flou:16,lum:J,ech:760,cam:o.cam||[{x:520,y:980,z:1.0},{x:500,y:1000,z:1.1}],marque:o.marque,mx:o.mx,my:o.my,tm:o.tm,sur:o.sur},(c,t,d)=>{const f=avantBras(c,PB,{E:[-190,1330],P:[690,930],u:740,main:'open'});stries(c,f,o.k?o.k(t):1,17,o.rouge??1);if(o.dessus)o.dessus(c,t,d,f);});
const SCENES=[
// 1. accroche : une méduse approche dans l'eau
plans3([[0,plan3({fond:'mer',flou:3,lum:J,cam:[{z:1},{x:600,y:1010,z:1.08}],persos:[(t)=>BA(430,265,720,{turn:.2,ex:mixEx('sourire','choc',seg(t,1.0,1.25)),gaze:[.4,t>1?.8:0],R:t>1.05?leve(t,1.05,{to:[1.05,.2],hand:'open',ang:-1.0},false,.3):{to:[1.0,1.45],hand:'rest',ang:.9},L:{to:[-1.0,1.45],hand:'rest',ang:2.2}})],devant:flot(1290,[[1120,1420,150,0,800],[230,1650,95,2,250]])})],
 [2.0,plan3({fond:'mer',flou:12,lum:J,cam:[{z:1.02},{x:560,y:1000,z:1.1}],persos:[(t)=>mal(530,440,770,{turn:.15,ex:DOUL,tilt:.06})]})]],
 (c,t)=>accroche3(c,t,['une méduse te piquait','pendant une baignade ?'])),
// 2. la brûlure, puis retour au rivage
plans3([[0,plan3({fond:'mer',flou:4,lum:J,cam:[{z:1},{x:540,y:1000,z:1.07}],persos:[(t)=>BA(540,290,690,{turn:.25*Math.sin(t*1.4),ex:'rire',R:{to:[1.05,-.1+.16*Math.sin(t*5)],hand:'open',ang:-1.1},L:{to:[-1.05,.1+.16*Math.sin(t*5+2)],hand:'open',ang:-2.1}})],devant:flot(1330,[])})],
 [K('brulure',1.7,-.3),gros({fond:'fondmarin',flou:8,lum:J,ech:760,cam:[{x:560,y:980,z:1.04},{x:560,y:960,z:1.16}],sur:(c,t)=>{meduse3(c,lerp(900,760,ease(clamp(t/.5))),lerp(560,640,ease(clamp(t/.5))),230,TNOW,{long:2.0});onde3(c,600,990,t,1.2);}},(c,t)=>{const f=avantBras(c,PB,{E:[-190,1330],P:[690,930],u:740,main:'open'});stries(c,f,seg(t,.3,.9),17);})],
 [K('reviens',4.3),plan3({fond:'plage',flou:2,lum:J,miroir:true,cam:[{x:540,y:980,z:1},{x:540,y:1010,z:1.1}],persos:[(t)=>mal(lerp(640,520,clamp(t/2)),225,790,{turn:-.5,walk:t*1.0,ex:'inquiet',gaze:[-.5,0]})]})]],
 tags([['UNE BRÛLURE SOUDAINE','alerte',K('brulure',1.7),K('reviens',4.3)],['REVIENS VERS LE RIVAGE','oui',K('reviens',4.3,.05)]])),
// 3. les filaments
plans3([[0,plan3({fond:'fondmarin',flou:0,lum:J,cam:[{x:540,y:900,z:1.02},{x:540,y:1000,z:1.2}],devant:(c,t)=>{nuee([[190,620,70,1],[930,1180,60,3]])(c,t);meduse3(c,540,760+Math.sin(t)*14,290,TNOW,{long:2.3});}})],
 [K('douleur',2.7,-.3),gBras({sur:(c,t)=>onde3(c,420,1060,t,1.5)})],
 [K('demang',4.2,-.2),plan3({fond:'plage',flou:10,lum:J,cam:[{z:1},{x:540,y:1010,z:1.08}],persos:[(t)=>mal(530,420,650,{turn:.15,ex:DOUL,tilt:.05*Math.sin(t*5)})]})]],
 tags([['LES FILAMENTS D’UNE MÉDUSE','info',K('filaments',1.0,-.2),K('douleur',2.7,-.3)],['DOULEUR VIVE, DÉMANGEAISONS','alerte',K('douleur',2.7)]])),
// 4. rincer à l'eau de mer, sans frictionner
plans3([[0,gBras({rouge:.8,sur:(c,t)=>{c.save();c.translate(590,560);c.rotate(-1.05);const b=new Path2D();b.moveTo(-150,-150);b.lineTo(150,-150);b.lineTo(118,150);b.lineTo(-118,150);b.closePath();forme(c,b,'#ff8a3c','#b4501a',10);c.fillStyle='#ffb27a';c.fillRect(-150,-168,300,34);c.fillStyle='rgba(255,255,255,.35)';c.beginPath();c.roundRect(-112,-110,26,230,13);c.fill();c.restore();verse3(c,TNOW,455,680,400,1010,120);}})],
 [K('sans',2.2,-.1),gBras({marque:'non',mx:800,my:560,tm:.35,dessus:(c,t,d,f)=>{const q=.36+.1*Math.sin(t*9),p=f(q,-.1);main3(c,p[0]+250,p[1]-250,2.35,700,'rest',PB,-1);}})]],
 tags([['RINCE À L’EAU DE MER','oui',K('rince',.3)],].concat([]).map(a=>[a[0],a[1],a[2],K('sans',2.2,-.1)]).concat([['SANS FRICTIONNER','non',K('sans',2.2)]]))),
// 5. le poste de secours retire les filaments
plans3([[0,plan3({fond:'poste',flou:1,lum:J,cam:[{x:540,y:960,z:1},{x:500,y:1010,z:1.1}],persos:[(t)=>SA(800,235,800,{turn:-.5,ex:'inquiet',gaze:[-.6,.5],L:leve(t,.5,{to:[-.95,.95],hand:'open',ang:-2.8},true)}),(t)=>mal(320,235,800,{turn:.5,ex:'inquiet',talk:1,gaze:[.6,0]})]})],
 [K('aider',2.0,-.2),gBras({cam:[{x:540,y:980,z:1.08},{x:500,y:1000,z:1.2}],rouge:.7,sur:(c,t)=>{const q=ease(clamp((t-.5)/1.4)),x=lerp(430,560,q),y=lerp(1010,690,q);c.strokeStyle='rgba(255,170,220,.95)';c.lineCap='round';c.lineWidth=13;c.beginPath();c.moveTo(x,y);c.bezierCurveTo(x-60,y+90,x-10+20*Math.sin(t*3),y+170,x-90,y+250);c.stroke();c.strokeStyle='rgba(255,255,255,.7)';c.lineWidth=4;c.stroke();c.save();c.translate(x,y);c.rotate(.72);for(const s of [-1,1]){c.strokeStyle='#5f6b7c';c.lineWidth=22;c.beginPath();c.moveTo(4,0);c.quadraticCurveTo(150,s*44,330,s*16);c.stroke();c.strokeStyle='#dfe6ee';c.lineWidth=12;c.stroke();}c.restore();const g={...PB,skin:[96,190,214],skinD:[44,120,150]};main3(c,x+330,y+290,-2.42,640,'grip',g,1);c.strokeStyle='#4fa6c0';c.lineWidth=150;c.lineCap='butt';c.beginPath();c.moveTo(x+345,y+303);c.lineTo(x+430,y+378);c.stroke();c.strokeStyle=c3(P3.sauveteuse.skin);c.lineWidth=128;c.beginPath();c.moveTo(x+428,y+376);c.lineTo(x+1100,y+968);c.stroke();}})]],
 tags([['DEMANDE AU POSTE DE SECOURS','oui',K('secours',1.0),K('aider',2.0,-.2)],['DE RETIRER LES FILAMENTS','oui',K('filamentsb',3.0,-.3)]])),
// 6. ni grattage, ni alcool
plans3([[0,gBras({marque:'non',mx:800,my:560,tm:.45,dessus:(c,t,d,f)=>{const q=.34+.05*Math.sin(t*16),p=f(q,-.2);main3(c,p[0]+190,p[1]-260,2.2,700,'open',PB,-1);}})],
 [K('applique',2.0,-.1),gros({fond:'plage',flou:16,lum:J,marque:'non',mx:790,my:620,tm:.55},(c,t)=>alcool3(c,540,960+(1-eout(clamp(t/.35)))*300,1.7))]],
 tags([['NE GRATTE PAS','non',K('gratter',.5),K('applique',2.0,-.1)],['PAS D’ALCOOL','non',K('alcool',2.6,-.25)]])),
// 7. observer la réaction
plans3([[0,gBras({sur:(c,t)=>{const x=lerp(250,560,ease(clamp(t/2))),y=lerp(1130,980,ease(clamp(t/2)));loupe(c,x,y,190);}})],
 [K('certaines',2.2),plan3({fond:'fondmarin',flou:3,lum:J,voile:'rgba(60,6,40,.35)',cam:[{x:540,y:900,z:1.05},{x:540,y:960,z:1.25}],devant:(c,t)=>meduse3(c,540,760,330,TNOW,{long:2.3,col:'255,110,90',col2:'150,20,60'})})],
 [K('graves',4.4,-.55),plan3({fond:'plage',flou:12,lum:J,cam:[{z:1},{x:540,y:1000,z:1.1}],persos:[(t)=>BA(540,420,640,{turn:0,ex:{...EX3.inquiet,eye:.75},tilt:.09*Math.sin(t*2),lean:.03*Math.sin(t*2),R:leve(t,.1,{to:[.3,1.15],hand:'open',ang:-2.7}),L:{to:[-.75,1.85],hand:'rest',ang:1.6}})]})]],
 tags([['OBSERVE LA RÉACTION','oui',K('observe',.3),K('certaines',2.2)],['CERTAINES ESPÈCES SONT DANGEREUSES','alerte',K('certaines',2.2,.3)]])),
// 8. mal à respirer : 112
plans3([[0,plan3({fond:'plage',flou:9,lum:J,cam:[{z:1},{x:540,y:1000,z:1.12}],persos:[(t)=>BA(540,410,640,{turn:0,ex:{...EX3.choc,ang:.9,open:.45+.25*Math.sin(t*6)},tilt:.03*Math.sin(t*3),dip:.03*Math.sin(t*6),R:leve(t,.05,{to:[.25,1.0],hand:'open',ang:-2.75}),L:leve(t,.15,{to:[-.3,1.15],hand:'open',ang:-.4},true)})]})],
 [K('demande',1.9),plan3({fond:'poste',flou:6,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>SA(560,370,640,{turn:.15,ex:'ferme',talk:1.1,R:{to:[.62,.3],hand:'grip',ang:-1.9,...TEL(null,-.25)}})]})],
 [K('appelle',5.0,-.35),gros({fond:'poste',flou:18,lum:J,cam:[{z:1},{z:1.07}],sur:(c,t)=>{const y=(1-eout(clamp(t/.35)))*400;c.save();c.shadowColor='rgba(20,10,40,.45)';c.shadowBlur=50;c.shadowOffsetY=24;tel3(c,540,900+y,1250,-.05,e=>{e.shadowColor='transparent';e.fillStyle='#16203a';e.fillRect(-.2,-.4,.4,.8);e.save();e.scale(.001,.001);e.textAlign='center';e.textBaseline='middle';e.fillStyle='#fff';e.font='900 120px M';e.fillText('112',0,-150);for(let i=0;i<3;i++){const q=(t*1.1+i/3)%1;e.strokeStyle=`rgba(31,180,92,${.8*(1-q)})`;e.lineWidth=7;e.beginPath();e.arc(0,110,56+q*70,0,TAU);e.stroke();}e.fillStyle='#1fb45c';e.beginPath();e.arc(0,110,56,0,TAU);e.fill();e.strokeStyle='#fff';e.lineWidth=17;e.lineCap='round';e.beginPath();e.arc(24,86,46,2.0,2.75);e.stroke();e.lineWidth=22;e.beginPath();e.moveTo(-24,104);e.lineTo(-20,92);e.moveTo(6,134);e.lineTo(18,130);e.stroke();e.restore();});c.restore();}},()=>{})]],
 tags([['DU MAL À RESPIRER ?','alerte',K('respirer',.9,-.3),K('demande',1.9)],['APPELLE LES SECOURS · 112 EN EUROPE','oui',K('demande',1.9,.3)]])),
// 9. une méduse morte pique encore
plans3([[0,plan3({fond:'sable',flou:0,lum:J,par:1,cam:[{x:540,y:1000,z:1.02},{x:540,y:1040,z:1.16}],devant:(c,t)=>{c.save();c.translate(540,1060);c.fillStyle='rgba(90,50,30,.35)';c.beginPath();c.ellipse(20,60,330,110,0,0,TAU);c.fill();c.scale(1,.62);meduse3(c,0,0,300,.4,{long:.9,a:.95});c.restore();}})],
 [K('peut',2.0,-.1),plan3({fond:'sable',flou:3,lum:J,par:1,cam:[{x:540,y:1000,z:1.1},{x:540,y:1040,z:1.2}],devant:(c,t)=>{c.save();c.translate(600,1130);c.fillStyle='rgba(90,50,30,.35)';c.beginPath();c.ellipse(20,60,330,110,0,0,TAU);c.fill();c.scale(1,.62);meduse3(c,0,0,300,.4,{long:.9,a:.95});c.restore();const q=ease(clamp(t/.7)),x=lerp(60,330,q),y=lerp(560,860,q);peint3(c,f=>{const pts=[];for(let i=0;i<=20;i++){const k=i/20;pts.push([lerp(x-620,x-30,k),lerp(y-560,y-30,k),(.32-.12*k)*640]);}trace3(f,pts,c3(PB.skinD,.82),20);main3(f,x,y,.76,640,'point',PB,1);trace3(f,pts,c3(PB.skin),0);},LUM3.jour,640);if(t>.6)onde3(c,470,985,t,1.3);},hud:(c,t)=>tampon3(c,800,640,140,'non',t-.7)})]],
 tags([['MÊME SUR LE SABLE','info',.25,K('morte',1.6,-.2)],['UNE MÉDUSE MORTE PIQUE ENCORE','alerte',K('morte',1.6)]])),
// 10. méduses nombreuses : pas de baignade
plans3([[0,plan3({fond:'plage',flou:2,lum:J,cam:[{x:540,y:980,z:1},{x:560,y:980,z:1.08}],persos:[(t)=>BA(470,250,780,{turn:.3,ex:mixEx('sourire','doute',seg(t,.8,1.2)),gaze:[.6,.1],R:{to:[.8,1.75],hand:'rest',ang:1.4}})]})],
 [K('renonce',2.0),plan3({fond:'plage',flou:9,lum:J,cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>BA(500,420,640,{turn:0,ex:'ferme',tilt:.05*Math.sin(clamp((t-.2)/1.2)*Math.PI*4),R:leve(t,.05,{to:[.78,.45],hand:'paume',ang:-1.5})})]})],
 [K('meduses',3.6,-.2),plan3({fond:'fondmarin',lum:J,cam:[{x:540,y:960,z:1},{x:540,y:940,z:1.12}],devant:nuee([[250,560,120,0],[720,480,150,2,.8],[480,900,190,4,1.2],[860,980,130,1],[180,1160,110,3,.9],[660,1330,120,5]])})]],
 tags([['RENONCE À LA BAIGNADE','oui',K('renonce',2.0,.1),K('meduses',3.6,-.2)],['MÉDUSES NOMBREUSES','alerte',K('meduses',3.6)]])),
// 11. demander aux sauveteurs
plans3([[0,plan3({fond:'poste',flou:0,lum:J,cam:[{x:560,y:900,z:1.0},{x:640,y:860,z:1.16}],persos:[(t)=>SO(250,190,960,{turn:.4,ex:'neutre',gaze:[.4,0]})]})],
 [K('xdemande',1.6),plan3({fond:'poste',flou:3,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>SO(835,270,730,{turn:-.5,ex:'sourire',talk:t>1.3?1:0,L:leve(t,1.3,{to:[-1.0,.5],hand:'open',ang:-2.4},true)}),(t)=>BA(255,270,740,{turn:.5,ex:'neutre',talk:t<1.4?1:0,R:leve(t,.15,{to:[.95,.8],hand:'open',ang:-.5})})]})],
 [K('avant',3.6,-.1),plan3({fond:'poste',flou:8,lum:J,cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>BA(540,410,640,{turn:.15,ex:'sourire',R:leve(t,.1,{to:[.95,.75],hand:'pouce',ang:-.2})})]})]],
 tags([['PLAGE SURVEILLÉE ?','info',.25,K('xdemande',1.6)],['DEMANDE AUX SAUVETEURS','oui',K('xdemande',1.6,.15)]])),
// 12. fin
fin3('baigneur',{fond:'plage',lum:J},[['Sors de l’eau, rince à l’eau de mer','oui'],['Poste de secours pour les filaments','oui'],['Ni grattage, ni alcool','non'],['Mal à respirer : 112','alerte']]),
];
