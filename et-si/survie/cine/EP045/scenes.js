/* STYLE3 OUTILS3 */
['blanchissent','picotements','sensibilité','endommager','cloques','frictionne','masse','sèche-cheveux','radiateur','empirent','geler','alcool','lésions'].forEach(w=>RED_W.add(w));
['protège-toi','urgences','bagues','réchauffer','aisselles','protège','consulte','abri','boisson'].forEach(w=>GREEN_W.add(w));
fonds3(['hiver','refuge','cabinet']);
const J='jour',FR=[206,58,52],HI=(x,u,haut,o={})=>PE('hiverNu',x,u,haut,o),HG=(x,u,haut,o={})=>PE('hiver',x,u,haut,o),DO=(x,u,haut,o={})=>PE('medecin',x,u,haut,o),COL=P3.hiverNu,N=neige3(70);
const GEL=[214,224,240];
// les deux mains en gros plan, k(t) = gel
const mains=(o={})=>gros({fond:o.fond||'hiver',flou:14,lum:J,ech:720,cam:o.cam||[{x:540,y:960,z:1},{x:540,y:940,z:1.09}],marque:o.marque,mx:o.mx,my:o.my,tm:o.tm,sur:(c,t,d)=>{if(o.sur)o.sur(c,t,d);if(!o.fond)N(c,t);}},(c,t,d)=>{const k=typeof o.k==='function'?o.k(t):o.k??0,j=o.tremble?Math.sin(t*26)*4:0;grandeMain3(c,330+j,1180,900,COL,k,{a:-1.42,manche:FR,cote:1,cloques:o.cloques,bague:null});grandeMain3(c,770-j,1180,900,COL,k,{a:-1.72,manche:FR,cote:-1,cloques:o.cloques2,bague:o.bague?o.bague(t):null});});
const CL=[[.3,-.085,.03],[.27,.03,.026],[.34,.035,.02],[.29,.11,.024]],CL2=[[.32,-.03,.028],[.26,-.09,.022],[.3,.095,.03]];
const picots=(c,t)=>{for(let i=0;i<18;i++){const r=mulberry(i+3),x=(i%2?600:180)+r()*300,y=560+r()*330,q=(t*2.4+r())%1;c.strokeStyle=`rgba(255,96,70,${1-q})`;c.lineWidth=9;c.lineCap='round';for(let k=0;k<4;k++){const a=k*TAU/4+r();c.beginPath();c.moveTo(x+Math.cos(a)*(10+q*14),y+Math.sin(a)*(10+q*14));c.lineTo(x+Math.cos(a)*(24+q*24),y+Math.sin(a)*(24+q*24));c.stroke();}}};
const SCENES=[
// 1. accroche
plans3([[0,mains({k:t=>clamp((t-.3)/1.4),tremble:true})],
 [1.75,plan3({fond:'hiver',flou:9,lum:J,cam:[{z:1.02},{x:540,y:1000,z:1.1}],persos:[(t)=>HI(540,430,790,{turn:.05,ex:'inquiet',gaze:[.3,.9],tilt:.03*Math.sin(t*18),R:{to:[.6,.85],hand:'open',ang:-1.2,teinte:GEL},L:{to:[-.6,.85],hand:'open',ang:-1.94,teinte:GEL}})],devant:N})]],
 (c,t)=>accroche3(c,t,['tes doigts','commençaient à geler ?'])),
// 2. doigts blancs, picotements
plans3([[0,plan3({fond:'hiver',lum:J,cam:[{z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>HI(lerp(500,560,clamp(t/2)),225,860,{turn:.45,walk:t*.8,ex:'sourire'})],devant:N})],
 [K('blanchissent',2.2,-.6),mains({k:t=>clamp(t/1.0)})],
 [K('picotements',3.8,-.35),mains({k:.75,sur:picots})],
 [K('puis',4.8,-.1),plan3({fond:'hiver',flou:10,lum:J,cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>HI(540,405,680,{turn:0,ex:'inquiet',gaze:[.2,.9],R:{to:[.55,.9],hand:'open',ang:-1.2,teinte:GEL},L:{to:[-.55,.9],hand:'open',ang:-1.94,teinte:GEL}})],devant:N})]],
 tags([['TES DOIGTS BLANCHISSENT','alerte',K('blanchissent',2.2,-.3),K('picotements',3.8,-.35)],['PICOTEMENTS… PUIS PLUS RIEN','alerte',K('picotements',3.8,-.2)]])),
// 3. avertissement, se protéger
plans3([[0,mains({k:1,cam:[{x:560,y:900,z:1.1},{x:560,y:860,z:1.22}],sur:(c,t)=>{const q=Math.sin(clamp((t-.3)/1.4)*Math.PI*3);mainB3(c,560+q*14,640-Math.abs(q)*20,2.2,620,'point',P3.hiver,{manche:FR,cote:-1});}})],
 [K('protege',3.9),plan3({fond:'hiver',flou:4,lum:J,cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>HG(540,360,740,{turn:.1,ex:'ferme',R:leve(t,.1,{to:[.42,.8],hand:'grip',ang:-2.3}),L:leve(t,.2,{to:[-.42,.95],hand:'grip',ang:-.85},true)})],devant:N})]],
 tags([['C’EST UN AVERTISSEMENT','alerte',K('avertissement',1.6,-.2),K('protege',3.9)],['PROTÈGE-TOI DU FROID','oui',K('protege',3.9,.05)]])),
// 4. exposition prolongée
plans3([[0,plan3({fond:'hiver',lum:'aube',voile:'rgba(30,50,110,.3)',cam:[{z:1},{x:540,y:1000,z:1.07}],persos:[(t)=>HI(540,230,850,{turn:-.2,ex:'inquiet',tilt:.03*Math.sin(t*20),R:{to:[.35,.75],hand:'rest',ang:-2.6,teinte:GEL},L:{to:[-.35,.9],hand:'rest',ang:-.6,teinte:GEL}})],devant:neige3(120,1.6)})],
 [K('tissus',2.3,-.5),mains({k:1,sur:(c,t)=>{const k=clamp(t/1.6);for(const x of [330,770]){c.fillStyle=rg(c,x,1010,30,260,[[0,`rgba(60,70,150,${.5*k})`],[1,'rgba(60,70,150,0)']]);c.fillRect(x-300,710,600,600);}}})]],
 tags([['EXPOSITION PROLONGÉE','info',.2,K('tissus',2.3,-.5)],['PARFOIS EN PROFONDEUR','alerte',K('parfois',3.0,-.2)]])),
// 5. cloques : urgences
plans3([[0,mains({k:.35,cloques:CL,cloques2:CL2,fond:'refuge',cam:[{x:540,y:880,z:1.05},{x:540,y:820,z:1.2}]})],
 [K('rends',1.7,-.05),plan3({fond:'cabinet',flou:3,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>DO(800,285,720,{turn:-.5,ex:'ferme',gaze:[-.5,.6],talk:.9,L:leve(t,.2,{to:[-.9,.9],hand:'open',ang:-2.8},true)}),(t)=>HI(285,280,760,{turn:.5,ex:'inquiet',R:{to:[.8,.75],hand:'open',ang:-.9}})]})]],
 tags([['DES CLOQUES ?','alerte',K('cloques',.6,-.1),K('rends',1.7)],['DIRECTEMENT AUX URGENCES','oui',K('rends',1.7,.05)]])),
// 6. bagues, réchauffer progressivement
plans3([[0,mains({k:.3,fond:'refuge',bague:t=>{const q=ease(clamp((t-1.2)/1.0));return q*.2;}})],
 [K('rechauffer',3.4,-.3),plan3({fond:'refuge',flou:4,lum:'chaud',cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>HI(470,380,680,{turn:.2,ex:'sourire',gaze:[.2,.7],R:{to:[.35,.95],hand:'grip',ang:-2.5},L:{to:[-.35,1.05],hand:'grip',ang:-.7}})]})]],
 tags([['ATTEINTE SUPERFICIELLE','info',.2,K('rechauffer',3.4,-.3)],['RÉCHAUFFE PROGRESSIVEMENT','oui',K('rechauffer',3.4,-.15)]])),
// 7. sous les aisselles, ni friction ni massage
plans3([[0,plan3({fond:'refuge',flou:4,lum:'chaud',cam:[{z:1},{x:540,y:1020,z:1.12}],persos:[(t)=>HI(520,390,650,{turn:0,ex:'neutre',R:leve(t,.1,{to:[-.18,.62],hand:'rest',ang:-2.9,back:false}),L:leve(t,.2,{to:[.18,.78],hand:'rest',ang:-.2},true),tilt:.02})]})],
 [K('frictionne',2.6,-.55),gros({fond:'refuge',flou:14,lum:J,ech:720,marque:'non',mx:820,my:560,tm:.35,cam:[{z:1},{z:1.08}]},(c,t)=>{const q=Math.sin(t*15)*55;mainB3(c,330,1030+q*.5,-.55,820,'rest',COL,{manche:FR,cote:1});mainB3(c,760,930-q*.5,-2.65,820,'rest',COL,{manche:FR,cote:-1});for(const s of [-1,1]){c.strokeStyle='rgba(232,55,61,.8)';c.lineWidth=12;c.lineCap='round';for(let i=0;i<3;i++){c.beginPath();c.arc(540+s*(250+i*34),700,60,s>0?-.7:2.44,s>0?.7:3.84);c.stroke();}}})]],
 tags([['SOUS TES AISSELLES','oui',K('aisselles',1.2,-.2),K('frictionne',2.6,-.55)],['NI FRICTION, NI MASSAGE','non',K('frictionne',2.6,-.4)]])),
// 8. pas de sèche-cheveux ni de radiateur soufflant
plans3([[0,gros({fond:'refuge',flou:13,lum:J,marque:'non',mx:800,my:560,tm:.5,cam:[{z:1},{z:1.08}]},(c,t)=>seche3(c,620,900,1.5,.05,TNOW))],
 [K('radiateur',1.8,-.2),gros({fond:'refuge',flou:13,lum:J,marque:'non',mx:830,my:640,tm:.35,cam:[{z:1},{z:1.08}]},(c,t)=>radiateur3(c,540,1010,1.45,TNOW))],
 [K('aggraver',3.4,-.2),mains({k:.2,fond:'refuge',cloques:CL,cloques2:CL2,sur:(c,t)=>{for(const x of [330,770]){c.fillStyle=rg(c,x,1010,20,240,[[0,`rgba(230,50,30,${.35+.2*Math.sin(t*6)})`],[1,'rgba(230,50,30,0)']]);c.fillRect(x-280,730,560,560);}}})]],
 tags([['ÉVITE LES SOURCES DE CHALEUR','non',.25,K('aggraver',3.4,-.2)],['ELLES AGGRAVENT LES LÉSIONS','alerte',K('aggraver',3.4,-.1)]])),
// 9. protéger d'un nouveau gel
plans3([[0,plan3({fond:'refuge',flou:4,lum:'chaud',cam:[{z:1},{x:540,y:1000,z:1.06}],persos:[(t)=>HI(500,380,680,{turn:.15,ex:'sourire',gaze:[.2,.8],R:{to:[.62,.85],hand:'open',ang:-1.2},L:{to:[-.62,.85],hand:'open',ang:-1.94}})]})],
 [K('protege9',1.7,-.1),plan3({fond:'hiver',flou:4,lum:J,cam:[{z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>HG(540,370,730,{turn:0,ex:'sourire',R:leve(t,.05,{to:[.85,.5],hand:'paume',ang:-1.5}),L:leve(t,.15,{to:[-.85,.5],hand:'paume',ang:-1.64},true)})],devant:N})]],
 tags([['UNE FOIS RÉCHAUFFÉES','info',.2,K('protege9',1.7,-.1)],['PROTÈGE TES MAINS DU GEL','oui',K('protege9',1.7)]])),
// 10. ça empire : urgence
plans3([[0,mains({k:t=>.3+.5*clamp(t/1.6),fond:'refuge',cloques:CL,cam:[{x:540,y:880,z:1.03},{x:540,y:840,z:1.14}]})],
 [K('consulte10',2.8,-.3),plan3({fond:'cabinet',flou:3,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>PE('docteure',800,280,730,{turn:-.5,ex:'ferme',gaze:[-.5,.5],talk:1}),(t)=>HI(285,280,760,{turn:.5,ex:'inquiet',R:{to:[.8,.75],hand:'open',ang:-.9}})]})]],
 tags([['APRÈS LE RÉCHAUFFEMENT','info',.2,K('empirent',1.0,-.1)],['ÇA EMPIRE ? CONSULTE EN URGENCE','oui',K('empirent',1.0,.1)]])),
// 11. risque de regel : attendre l'abri
plans3([[0,plan3({fond:'hiver',lum:'aube',flou:2,voile:'rgba(30,50,110,.2)',cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>HI(470,300,770,{turn:0,ex:'inquiet',tilt:.03*Math.sin(t*18),R:{to:[.45,.8],hand:'grip',ang:-2.3,teinte:GEL},L:{to:[-.45,.95],hand:'grip',ang:-.85,teinte:GEL}})],devant:neige3(130,1.8),hud:(c,t)=>tampon3(c,820,640,145,'non',t-C('xgeler',2.2)+.4)})],
 [K('avant',3.2,-.15),plan3({fond:'refuge',flou:1,lum:'chaud',cam:[{x:540,y:960,z:1},{x:600,y:980,z:1.1}],persos:[(t)=>HI(330,265,800,{turn:.5,ex:'sourire',walk:t<1?t*.8:null})]})]],
 tags([['RISQUE DE REGEL ?','alerte',K('risquent',1.4,-.2),K('avant',3.2,-.15)],['ATTENDS D’ÊTRE À L’ABRI','oui',K('avant',3.2)]])),
// 12. boisson chaude, jamais d'alcool
plans3([[0,gros({fond:'refuge',flou:12,lum:'chaud',marque:'oui',mx:820,my:640,tm:.8,cam:[{z:1},{z:1.08}],sur:vapeur(520,800,1.1)},(c,t)=>tasse3(c,500,980,1.5))],
 [K('mais',2.4,-.1),gros({fond:'refuge',flou:12,lum:'chaud',marque:'non',mx:800,my:620,tm:.4,cam:[{z:1},{z:1.08}]},(c,t)=>bouteille3(c,540,930+(1-eout(clamp(t/.35)))*300,1.65))]],
 tags([['UNE BOISSON CHAUDE','oui',K('xboisson',.4),K('mais',2.4,-.1)],['JAMAIS D’ALCOOL','non',K('mais',2.4,.1)]])),
// 13. fin
fin3('hiver',{fond:'hiver',lum:J},[['Doigts blancs, insensibles : alerte','alerte'],['Cloques : urgences directement','alerte'],['Bagues retirées, sous les aisselles','oui'],['Ni friction, ni sèche-cheveux','non']]),
];
