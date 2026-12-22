/* STYLE3 OUTILS3 */
['maladroite','somnolente','difficilement','grave','cesser','ralentir','mouillés','bouillotte','chauffante','masse','brusques'].forEach(w=>RED_W.add(w));
['112','lieu','protège','secs','couverture','contact','opérateur','réanimation','surveille'].forEach(w=>GREEN_W.add(w));
excCouleur('de couverture chauffante','couverture');
fonds3(['hiver','refuge']);
const J='jour',A='aube',N=neige3(80),N2=neige3(130,1.7);
// la victime (amie) et l'aidant
const VI=(x,u,haut,o={})=>PE('femmeHiver',x,u,haut,o),HE=(x,u,haut,o={})=>PE('hiver',x,u,haut,o);
const FROID={who:{...P3.femmeHiver,skin:[128,92,82],skinD:[84,58,60]}};
const SOMN={brow:.1,ang:.45,eye:.42,low:.1,curve:-.25,open:.12,wide:-.1};
const ROUGE=[222,84,72],ROUGED=[150,40,40];
// victime allongée sur un tapis isolant, couverte ou non
const couchee=(o={})=>(c,t)=>{const y=o.y||1220;c.fillStyle='rgba(40,20,20,.35)';c.beginPath();c.ellipse(550,y+130,560,90,0,0,TAU);c.fill();const m=new Path2D();m.roundRect(24,y-60,1040,190,40);forme(c,m,'#4f8f86','#265048',10);couche3(c,556,y,172,FROID.who,{ex:{...EX3.dort,curve:-.1},apres:o.couv?couv3(ROUGE,ROUGED,{y0:-1.62}):null,tilt:.02},1,o.lum||J);};
const SOL={fy:-240,fz:1.25};
const SCENES=[
// 1. accroche
plans3([[0,plan3({fond:'hiver',lum:A,voile:'rgba(24,44,100,.3)',cam:[{z:1},{x:540,y:1000,z:1.1}],persos:[(t)=>VI(540,235,850,{...FROID,ex:SOMN,turn:-.15,tilt:.09*Math.sin(t*1.8),lean:.06*Math.sin(t*1.8),walk:t*.35,R:{to:[.35,.8],hand:'rest',ang:-2.6},L:{to:[-.35,.95],hand:'rest',ang:-.6}})],devant:N2})],
 [1.9,plan3({fond:'hiver',flou:9,lum:A,voile:'rgba(24,44,100,.24)',cam:[{z:1.02},{x:540,y:1000,z:1.1}],persos:[(t)=>VI(540,435,790,{...FROID,ex:SOMN,tilt:.1+.03*Math.sin(t*20),R:{to:[.35,.85],hand:'grip',ang:-2.5},L:{to:[-.35,1.0],hand:'grip',ang:-.7}})],devant:N2})]],
 (c,t)=>accroche3(c,t,['quelqu’un souffrait','d’hypothermie grave ?'])),
// 2. maladroite, somnolente, parle difficilement
plans3([[0,plan3({fond:'hiver',lum:A,voile:'rgba(24,44,100,.22)',cam:[{z:1},{x:540,y:1000,z:1.06}],persos:[(t)=>VI(lerp(420,520,clamp(t/2)),225,870,{...FROID,ex:'inquiet',turn:.45,walk:t*.5,tilt:.04*Math.sin(t*20),R:{to:[.35,.8],hand:'rest',ang:-2.6},L:{to:[-.35,.95],hand:'rest',ang:-.6}})],devant:N2})],
 [K('maladroite',2.9,-.2),plan3({fond:'hiver',flou:4,lum:A,cam:[{z:1},{x:540,y:1020,z:1.08}],persos:[(t)=>VI(540,330,740,{...FROID,ex:SOMN,turn:.1,lean:.11*Math.sin(t*2.6),tilt:.12*Math.sin(t*2.6+.4),R:{to:[.95,.75+.15*Math.sin(t*5)],hand:'open',ang:-.3},L:{to:[-.95,.95-.15*Math.sin(t*5)],hand:'open',ang:-2.8}})],devant:N})],
 [K('somnolente',3.9,-.2),plan3({fond:'hiver',flou:10,lum:A,cam:[{z:1},{x:540,y:980,z:1.12}],persos:[(t)=>VI(540,440,660,{...FROID,ex:{...SOMN,eye:t<.5?.42:.42-.3*Math.sin((t-.5)*2)**2,open:.12+.2*Math.abs(Math.sin(t*2.4))},tilt:.16*seg(t,.2,1.2)})],devant:N})]],
 tags([['MALADROITE, SOMNOLENTE','alerte',K('maladroite',2.9,-.05),K('parle',4.6,-.1)],['ELLE PARLE DIFFICILEMENT','alerte',K('parle',4.6)]])),
// 3. refroidissement grave : elle ne tremble plus, respire lentement
plans3([[0,plan3({fond:'hiver',flou:6,lum:A,voile:'rgba(24,44,100,.26)',cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>{const f=1-clamp((t-C('tremblements',2.2))/.9);return VI(540+Math.sin(t*46)*7*f,380,690,{...FROID,ex:SOMN,tilt:.05*Math.sin(t*38)*f+.12*(1-f),R:{to:[.35,.85],hand:'grip',ang:-2.5},L:{to:[-.35,1.0],hand:'grip',ang:-.7}});}],devant:N})],
 [K('respiration',3.9,-.35),plan3({fond:'hiver',flou:11,lum:A,voile:'rgba(24,44,100,.26)',cam:[{x:560,y:960,z:1},{x:580,y:940,z:1.1}],persos:[(t)=>VI(480,450,660,{...FROID,ex:{...SOMN,eye:.2,open:.18},turn:.3,tilt:.14})],devant:(c,t)=>{N(c,t);const q=(t*.42)%1;c.save();c.filter='blur(12px)';for(let i=0;i<6;i++){const r=mulberry(i+2);c.fillStyle=`rgba(255,255,255,${.5*(1-q)*clamp(q*6)})`;c.beginPath();c.arc(620+q*260+r()*70*q,955-q*70+(r()-.5)*90*q,16+q*62*r()+q*24,0,TAU);c.fill();}c.restore();}})]],
 tags([['REFROIDISSEMENT GRAVE','alerte',K('refroidissement',.6,-.1)]])),
// 4. 112 : lieu et symptômes
plans3([[0,plan3({fond:'hiver',flou:4,lum:J,cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>HE(540,380,690,{ex:'ferme',talk:1.1,turn:.1,R:{to:[.62,.3],hand:'grip',ang:-1.9,...TEL(null,-.25)}})],devant:N})],
 [K('precise',1.6),gTel('hiver','112',{ecran:(e,t)=>{e.shadowColor='transparent';e.fillStyle='#16203a';e.fillRect(-.2,-.4,.4,.8);e.save();e.scale(.001,.001);e.textAlign='center';e.textBaseline='middle';e.fillStyle='#fff';e.font='900 74px M';e.fillText('112',0,-222);[['lieu',.15],['froid',.75]].forEach(([s,t0],i)=>{const on=clamp((t-t0)/.2),y=-70+i*176;e.fillStyle=`rgba(255,255,255,${.1+.12*on})`;e.beginPath();e.roundRect(-124,y-72,248,144,30);e.fill();if(s==='lieu')picto3(e,'lieu',-52,y,42,'#ff8a5c');else{e.save();e.translate(-52,y);flocon3(e,0,0,46,t*.4);e.restore();}e.fillStyle=on?'#1fb45c':'#55607c';e.beginPath();e.arc(58,y,38,0,TAU);e.fill();if(on){e.strokeStyle='#fff';coche3(e,58,y,40,11);}});e.restore();}})]],
 tags([['APPELLE LE 112','oui',K('appelle',.6,-.3),K('precise',1.6)],['LIEU + SYMPTÔMES','oui',K('precise',1.6,.05)]])),
// 5. à l'abri, isolée du sol
plans3([[0,plan3({fond:'refuge',flou:2,lum:'chaud',cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>VI(770,250,850,{...FROID,ex:SOMN,turn:-.1,tilt:.08,lean:-.03}),(t)=>HE(300,255,820,{turn:.45,ex:'inquiet',R:{to:[1.05,.42],hand:'open',ang:.1}})]})],
 [K('sol',3.0,-.6),plan3({fond:'refuge',lum:J,...SOL,cam:[{x:540,y:1080,z:1},{x:540,y:1120,z:1.05}],devant:couchee({})})]],
 tags([['À L’ABRI DU VENT ET DU FROID','oui',K('vent',1.4,-.4),K('sol',3.0,-.6)],['ISOLÉE DU SOL, SANS GESTE BRUSQUE','oui',K('sol',3.0,-.4)]])),
// 6. habits mouillés → secs
plans3([[0,gros({fond:'refuge',flou:12,lum:J,marque:'non',mx:820,my:600,tm:K('mouilles',1.8,-.1),cam:[{z:1},{z:1.07}]},(c,t)=>habit3(c,540,900,1.6,[84,120,176],[42,70,120],{mouille:true,a:.04*Math.sin(t*2)}))],
 [K('vetements',2.5,-.2),gros({fond:'refuge',flou:12,lum:'chaud',marque:'oui',mx:820,my:600,tm:.5,cam:[{z:1},{z:1.07}]},(c,t)=>habit3(c,540,900+(1-eout(clamp(t/.35)))*260,1.6,[240,150,60],[180,92,20],{}))]],
 tags([['DÉLICATEMENT','info',K('delicatement',.8,-.2)]])),
// 7. couverture sèche, tête comprise
plans3([[0,gros({fond:'refuge',flou:12,lum:'chaud',cam:[{z:1},{z:1.08}]},(c,t)=>couvPliee3(c,540,930+(1-eout(clamp(t/.35)))*260,1.7))],
 [K('seche7',1.7,-.05),plan3({fond:'refuge',flou:3,lum:'chaud',cam:[{z:1},{x:540,y:980,z:1.1}],persos:[(t)=>VI(540,390,690,{...FROID,ex:mixEx(SOMN,'neutre',seg(t,.8,1.8)),apres:chale3(ROUGE,ROUGED),R:{to:[.3,1.3],hand:'rest',ang:-2.6},L:{to:[-.3,1.3],hand:'rest',ang:-.5}})]})]],
 tags([['UNE COUVERTURE SÈCHE','oui',K('couverture',1.0),K('tete',3.2,-.3)],['TÊTE COMPRISE','oui',K('tete',3.2,-.2)]])),
// 8. pas de chaleur directe
plans3([[0,gros({fond:'refuge',flou:12,lum:J,marque:'non',mx:820,my:600,tm:.5,cam:[{z:1},{z:1.08}]},(c,t)=>bouillotte3(c,540,930,1.65))],
 [K('chauffante',2.3,-.7),gros({fond:'refuge',flou:12,lum:J,marque:'non',mx:830,my:640,tm:.35,cam:[{z:1},{z:1.08}]},(c,t)=>{couvPliee3(c,540,960,1.6,[250,150,90],[176,80,30]);c.strokeStyle='#2b3448';c.lineWidth=22;c.lineCap='round';c.beginPath();c.moveTo(880,1010);c.bezierCurveTo(1000,1040,940,1180,1140,1160);c.stroke();for(let i=0;i<4;i++){const q=(TNOW*.7+i/4)%1;c.strokeStyle=`rgba(255,90,40,${.8*(1-q)})`;c.lineWidth=20;c.beginPath();for(let k=0;k<=12;k++){const X=330+i*140+Math.sin(k*.7+TNOW*5+i)*16,Y=720-q*150-k*10;k?c.lineTo(X,Y):c.moveTo(X,Y);}c.stroke();}})],
 [K('source',3.4,-.2),gros({fond:'refuge',flou:12,lum:J,marque:'non',mx:830,my:640,tm:.35,cam:[{z:1},{z:1.08}]},(c,t)=>radiateur3(c,540,1010,1.45,TNOW))]],
 tags([['N’UTILISE PAS','non',.3]])),
// 9. ne pas masser, rester en contact
plans3([[0,gros({fond:'refuge',flou:13,lum:J,ech:720,marque:'non',mx:820,my:560,tm:K('masse',.6,.1),cam:[{z:1},{z:1.07}]},(c,t)=>{const f=avantBras(c,{...P3.femme,skin:[142,104,92],skinD:[96,66,66]},{E:[-190,1330],P:[690,930],u:740,main:'rest'});const q=.42+.12*Math.sin(t*11),p=f(q,-.2);mainB3(c,p[0]+170,p[1]-250,2.2,720,'rest',P3.heros,{manche:[206,58,52],cote:-1});})],
 [K('reste',2.0,-.1),plan3({fond:'refuge',flou:4,lum:'chaud',cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>HE(540,390,690,{who:'hiverNu',ex:'inquiet',talk:.9,gaze:[-.5,.6],turn:-.15,R:{to:[.62,.3],hand:'grip',ang:-1.9,...TEL(null,-.25)}})]})]],
 tags([['NE MASSE PAS SA PEAU','non',K('masse',.6,-.2),K('reste',2.0,-.1)],['RESTE EN CONTACT AVEC LES SECOURS','oui',K('reste',2.0,.05)]])),
// 10. suivre l'opérateur, ne pas raccrocher
plans3([[0,plan3({fond:'refuge',flou:7,lum:'chaud',cam:[{z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>HE(540,405,680,{who:'hiverNu',ex:'neutre',tilt:.05*Math.sin(clamp((t-.6)/1.2)*Math.PI*3),turn:.1,R:{to:[.62,.3],hand:'grip',ang:-1.9,...TEL(null,-.25)}})]})],
 [K('raccroche',2.6,-.5),gTel('refuge','112',{ecran:(e,t)=>{ecran112('112')(e);e.save();e.scale(.001,.001);e.fillStyle='#e8373d';e.beginPath();e.arc(0,110,58,0,TAU);e.fill();e.save();e.translate(0,114);e.fillStyle='#fff';e.beginPath();e.moveTo(-34,-6);e.quadraticCurveTo(0,-30,34,-6);e.quadraticCurveTo(38,8,30,13);e.lineTo(16,11);e.quadraticCurveTo(13,3,14,-3);e.quadraticCurveTo(0,-11,-14,-3);e.quadraticCurveTo(-13,3,-16,11);e.lineTo(-30,13);e.quadraticCurveTo(-38,8,-34,-6);e.fill();e.restore();e.restore();},plus:(c,t)=>tampon3(c,800,1010,140,'non',t-.4)})]],
 tags([['SUIS L’OPÉRATEUR','oui',K('operateur',1.4,-.4),K('raccroche',2.6,-.5)],['NE RACCROCHE PAS','non',K('raccroche',2.6,-.35)]])),
// 11. réanimation
plans3([[0,plan3({fond:'refuge',lum:J,...SOL,cam:[{x:540,y:1080,z:1},{x:400,y:1160,z:1.22}],devant:couchee({})})],
 [K('commence',3.0,-.1),plan3({fond:'refuge',flou:7,lum:'chaud',...SOL,cam:[{x:540,y:1000,z:1},{x:540,y:1040,z:1.08}],persos:[rcp3('hiverNu','femmeHiver',{u:268,haut:500})]})]],
 tags([['ELLE NE RÉAGIT PLUS ?','alerte',.25,K('commence',3.0,-.1)],['COMMENCE LA RÉANIMATION','oui',K('commence',3.0)]])),
// 12. rester, surveiller
plans3([[0,plan3({fond:'refuge',lum:'chaud',...SOL,cam:[{x:540,y:1040,z:1},{x:540,y:1060,z:1.05}],persos:[(t)=>HE(430,215,620,{who:'hiverNu',ex:'inquiet',turn:-.25,gaze:[-.5,.9],sansJambes:true})],devant:couchee({couv:true,lum:'chaud'})})],
 [K('jusqua',2.6,-.1),plan3({fond:'refuge',flou:8,lum:'chaud',cam:[{z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>HE(540,400,680,{who:'hiverNu',ex:'sourire',turn:-.1,gaze:[-.3,.4]})],devant:(c,t)=>{c.save();c.globalCompositeOperation='screen';for(const [x,s] of [[120,0],[980,Math.PI]]){const k=.5+.5*Math.sin(t*9+s);c.fillStyle=rg(c,x,560,10,520,[[0,`rgba(60,120,255,${.55*k})`],[1,'rgba(60,120,255,0)']]);c.fillRect(0,0,1080,1300);}c.restore();}})]],
 tags([['RESTE PRÈS D’ELLE','oui',.25,K('jusqua',2.6,-.1)],['JUSQU’À L’ARRIVÉE DES SECOURS','oui',K('jusqua',2.6)]])),
// 13. fin
fin3('hiver',{fond:'hiver',lum:J},[['Somnolente, ne tremble plus : 112','alerte'],['À l’abri, isolée du sol, sans brusquer','oui'],['Habits secs, couverture, tête couverte','oui'],['Pas de bouillotte, pas de massage','non']]),
];
