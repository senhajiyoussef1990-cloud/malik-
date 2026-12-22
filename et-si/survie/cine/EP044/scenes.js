/* STYLE3 OUTILS3 */
['douleur','douloureuse','malaise','brûlure','graves'].forEach(w=>RED_W.add(w));
['aide','poste','chaude','désinfection','consulte','112','protège','vaccination','traînant'].forEach(w=>GREEN_W.add(w));
fonds3(['plage','mer','fondmarin','poste','sable','cabinet']);
const J='jour',BA=(x,u,haut,o={})=>PE('pecheur',x,u,haut,o),SA=(x,u,haut,o={})=>PE('sauveteuse',x,u,haut,o),DO=(x,u,haut,o={})=>PE('docteure',x,u,haut,o),COL=P3.pecheur;
const DOUL={brow:.1,ang:.85,eye:.35,low:.5,curve:-.7,open:.35,wide:.2};
// fond de sable sous l'eau, vive enfouie (k = enfouie 0…1)
const fondV=(k,x=560,s=1.35)=>(c,t)=>{const y=1290;dune3(c,540,y+70,900,420);vive3(c,x,y+lerp(-40,46,k),s,{});dune3(c,x+60,y+lerp(150,92,k),520,300);dune3(c,540,y+330,900,420);};
const pq=(o={})=>gPlante({col:COL,pts:()=>[],rouge:1,...o});
const SCENES=[
// 1. accroche
plans3([[0,plan3({fond:'fondmarin',lum:J,cam:[{x:540,y:1000,z:1},{x:560,y:1080,z:1.16}],devant:(c,t)=>{const q=Math.pow(clamp(t/1.15),2);dune3(c,540,1360,900,420);vive3(c,600,1336,1.35);peint3(c,f=>pied3(f,470,lerp(560,1100,q),1.4,COL),LUM3.jour,500);dune3(c,660,1390,560,300);dune3(c,540,1620,900,420);if(t>1.1)onde3(c,470,1160,t,1.6);}})],
 [1.65,plan3({fond:'mer',flou:9,lum:J,cam:[{z:1.02},{x:540,y:1000,z:1.1}],persos:[(t)=>BA(540,430,770,{turn:-.1,ex:t<.8?mixEx('choc',DOUL,seg(t,.3,.7)):DOUL,tilt:.05*Math.sin(t*6),R:leve(t,0,{to:[.95,.25],hand:'open',ang:-1.1},false,.35),L:leve(t,.05,{to:[-.95,.35],hand:'open',ang:-2.1},true,.35)})]})]],
 (c,t)=>accroche3(c,t,['une vive te piquait','le pied ?'])),
// 2. douleur intense en eau peu profonde
plans3([[0,plan3({fond:'plage',flou:1,lum:J,cam:[{z:1},{x:560,y:1000,z:1.08}],persos:[(t)=>BA(lerp(430,540,clamp(t/2)),255,770,{turn:.55,walk:t*.8,ex:'sourire'})],devant:(c)=>voileEau(c,TNOW,1700,.62)})],
 [K('douleur',2.2,-.3),plan3({fond:'mer',flou:8,lum:J,cam:[{z:1},{x:540,y:1040,z:1.1}],persos:[(t)=>BA(540,380,650,{turn:.1,ex:mixEx('choc',DOUL,seg(t,.3,.7)),tilt:.05*Math.sin(t*6),R:leve(t,0,{to:[.95,.2],hand:'open',ang:-1.1},false,.35),L:leve(t,.05,{to:[-.95,.3],hand:'open',ang:-2.1},true,.35)})],devant:(c)=>voileEau(c,TNOW,1560,.6)})],
 [K('pied',4.0,-.35),pq({fond:'fondmarin',sur:(c,t)=>onde3(c,...PLT(8,-116),t,1.9)})]],
 tags([['DANS L’EAU PEU PROFONDE','info',.2,K('douleur',2.2,-.3)],['UNE DOULEUR INTENSE','alerte',K('douleur',2.2)]])),
// 3. cachée dans le sable
plans3([[0,plan3({fond:'fondmarin',lum:J,cam:[{x:540,y:1040,z:1.02},{x:560,y:1130,z:1.18}],devant:(c,t,d)=>fondV(ease(clamp((t-.6)/1.6)))(c,t)})],
 [K('piqure',3.2,-.3),plan3({fond:'fondmarin',flou:4,lum:J,cam:[{x:480,y:1120,z:1.35},{x:440,y:1130,z:1.6}],devant:(c,t)=>{fondV(.55)(c,t);onde3(c,430,1170,t,.9);}})]],
 tags([['CACHÉE DANS LE SABLE','alerte',K('sable',2.0,-.8),K('piqure',3.2,-.3)],['PIQÛRE TRÈS DOULOUREUSE','alerte',K('piqure',3.2)]])),
// 4. malaise, demander de l'aide
plans3([[0,plan3({fond:'plage',flou:9,lum:J,cam:[{z:1},{x:540,y:1000,z:1.1}],persos:[(t)=>BA(540,410,640,{turn:0,ex:{...EX3.inquiet,eye:.6},tilt:.11*Math.sin(t*2.2),lean:.045*Math.sin(t*2.2),R:leve(t,.2,{to:[.6,.12],hand:'open',ang:-2.0})})]})],
 [K('demande4',3.0),plan3({fond:'plage',flou:3,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>PE('baigneuse',800,275,730,{turn:-.5,ex:'inquiet',L:leve(t,.7,{to:[-.95,.7],hand:'open',ang:-2.7},true)}),(t)=>BA(300,275,745,{turn:.45,ex:DOUL,talk:1.1,R:leve(t,.05,{to:[.95,-.35+.1*Math.sin(t*8)],hand:'paume',ang:-1.1},false,.45)})]})]],
 tags([['RISQUE DE MALAISE','alerte',K('malaise',2.4,-.8),K('demande4',3.0)],['DEMANDE DE L’AIDE','oui',K('demande4',3.0,.1)]])),
// 5. poste de secours
plans3([[0,plan3({fond:'poste',flou:0,lum:J,cam:[{x:540,y:940,z:1},{x:580,y:920,z:1.09}],persos:[(t)=>PE('baigneuse',430,190,950,{turn:.45,walk:t*.7,ex:'inquiet'}),(t)=>BA(230,190,950,{turn:.45,walk:t*.7+.5,ex:DOUL,lean:.06,R:{to:[.75,.75],hand:'open',ang:-.4}})]})],
 [K('explique',2.3),plan3({fond:'poste',flou:4,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>SA(830,280,720,{turn:-.5,ex:'inquiet',gaze:[-.6,.2]}),(t)=>BA(265,280,730,{turn:.5,ex:'inquiet',talk:1.2,R:leve(t,.15,{to:[.85,1.0+.06*Math.sin(t*6)],hand:'point',ang:.5})})]})]],
 tags([['REJOINS LE POSTE DE SECOURS','oui',K('poste',.7,-.3),K('explique',2.3)],['EXPLIQUE CE QUI S’EST PASSÉ','oui',K('explique',2.3,.1)]])),
// 6. eau chaude
plans3([[0,plan3({fond:'poste',flou:7,lum:J,cam:[{z:1},{x:540,y:1000,z:1.07}],persos:[(t)=>SA(540,395,640,{turn:.1,ex:'neutre',talk:1,R:leve(t,.2,{to:[.88,.72],hand:'open',ang:-.7})})]})],
 [K('zone6',2.5,-.3),gros({fond:'poste',flou:12,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.1}],ech:700,sur:vapeur(540,900,.9)},(c,t)=>bassine3(c,540,1020,1.4,TNOW,q=>pied3(q,-10,lerp(-190,66,ease(clamp(t/.9))),.85,COL,{rouge:.8}))) ]],
 tags([['RECOMMANDATION CROIX-ROUGE','info',.3,K('chaude',3.8,-.5)],['LA ZONE DANS L’EAU CHAUDE','oui',K('chaude',3.8,-.4)]])),
// 7. attention à la température
plans3([[0,gros({fond:'poste',flou:12,lum:J,cam:[{z:1},{z:1.07}]},(c,t)=>{bassine3(c,540,1120,1.35,TNOW,q=>{});thermo3(c,540,790,1.05,.38+.06*Math.sin(t*2),.12);})],
 [K('brulure',3.5,-1.3),gros({fond:'poste',flou:12,lum:J,voile:'rgba(120,10,10,.2)',cam:[{x:540,y:960,z:1.03},{x:540,y:960,z:1.14}],marque:'non',mx:810,my:640,tm:.45,sur:vapeur(500,960,1.5)},(c,t)=>{bassine3(c,540,1120,1.35,TNOW,q=>pied3(q,-60,60,.8,COL,{rouge:1,zone:[60,-20,190]}));thermo3(c,790,900,.8,lerp(.5,1,clamp(t/.8)),.16);})]],
 tags([['ATTENTION À LA TEMPÉRATURE','alerte',K('temperature',.9,-.4),K('brulure',3.5,-1.3)],['PAS DE BRÛLURE EN PLUS','non',K('brulure',3.5,-1.1)]])),
// 8. désinfecter la plaie
plans3([[0,gros({fond:'poste',flou:14,lum:J,cam:[{z:1},{z:1.08}]},(c,t)=>flacon3(c,540,900+(1-eout(clamp(t/.35)))*300,1.75))],
 [K('plaie',1.4,-.1),pq({fond:'poste',rouge:.6,sur:(c,t)=>{const [x,y]=PLT(5+18*Math.cos(t*5),-112+14*Math.sin(t*5));compresse3(c,x+30,y+10,.85,.3);mainG3(c,x+230,y+130,-2.5,600,'rest',P3.sauveteuse);}})]],
 tags([['DÉSINFECTE LA PLAIE','oui',K('desinfection',.5,-.2)]])),
// 9. consulter ; 112
plans3([[0,plan3({fond:'cabinet',flou:3,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>DO(790,285,720,{turn:-.5,ex:'sourire',talk:1}),(t)=>PE({...P3.pecheur},285,280,745,{turn:.5,ex:'inquiet'})]})],
 [K('encas',2.0),plan3({fond:'plage',flou:7,lum:J,cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>PE('baigneuse',540,390,640,{turn:.1,ex:'ferme',talk:1.2,R:{to:[.62,.3],hand:'grip',ang:-1.9,...TEL(null,-.25)}})]})],
 [K('appelle',4.4,-.4),gTel('plage','112')]],
 tags([['CONSULTE RAPIDEMENT','oui',K('consulte',.3,.05),K('encas',2.0)],['SYMPTÔMES GRAVES : 112','alerte',K('encas',2.0,.15)]])),
// 10. protéger ses pieds
plans3([[0,gros({fond:'plage',flou:10,lum:J,cam:[{z:1},{z:1.1}],marque:'oui',mx:800,my:620,tm:1.0},(c,t)=>{const y=(1-eout(clamp(t/.4)))*260;chausson3(c,440,880+y,1.35,'#2f6fb5');chausson3(c,560,1090+y,1.5,'#3f8fe0');})],
 [K('marches',3.0,-.3),plan3({fond:'plage',flou:1,lum:J,cam:[{x:540,y:1000,z:1.02},{x:560,y:1040,z:1.12}],devant:(c,t)=>{peint3(c,f=>marcheEau(f,TNOW,540,1370,1.15,COL,{chausse:'#3f8fe0'}),LUM3.jour,420);voileEau(c,TNOW,1220,.34);}})]],
 tags([['POUR RÉDUIRE LE RISQUE','info',.2,K('protege',1.7,-.1)],['PROTÈGE TES PIEDS','oui',K('protege',1.7)]])),
// 11. tétanos
plans3([[0,gros({fond:'cabinet',flou:10,lum:J,cam:[{z:1},{z:1.08}]},(c,t)=>carnet3(c,540,880+(1-eout(clamp(t/.4)))*300,1.75,-.04,clamp((t-.3)/1.4)))],
 [K('xtetanos',2.3,-.5),plan3({fond:'cabinet',flou:5,lum:J,cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>DO(540,395,640,{turn:.1,ex:'sourire',R:{to:[.8,.6],hand:'grip',ang:-1.3,objet:(c,p,a,u)=>seringue3(c,p[0]+.02*u,p[1]-.12*u,u*.0021,2.9,.2)}})]})]],
 tags([['ET LE TÉTANOS ?','info',.2,K('vaccination',1.3,-.1)],['VÉRIFIE TA VACCINATION','oui',K('vaccination',1.3)]])),
// 12. traîner les pieds
plans3([[0,plan3({fond:'plage',flou:1,lum:J,cam:[{z:1},{x:560,y:1000,z:1.07}],persos:[(t)=>BA(lerp(430,520,clamp(t/2)),255,770,{turn:.55,walk:t*.6,ex:'sourire'})],devant:(c)=>voileEau(c,TNOW,1680,.6)})],
 [K('xtrainant',1.5,-.2),plan3({fond:'fondmarin',lum:J,cam:[{x:540,y:1040,z:1.04},{x:580,y:1060,z:1.12}],devant:(c,t,d)=>{dune3(c,540,1360,900,420);peint3(c,f=>marcheEau(f,TNOW*.8,380,1330,1.2,COL,{traine:true}),LUM3.jour,420);for(let i=0;i<14;i++){const r=mulberry(i+4),q=(TNOW*.7+r())%1;c.fillStyle=`rgba(243,212,154,${.55*(1-q)})`;c.beginPath();c.arc(520+q*170+r()*60,1360-q*90*r(),14+q*50,0,TAU);c.fill();}dune3(c,540,1600,900,420);}})],
 [K('laisser',3.6,-.2),plan3({fond:'fondmarin',lum:J,cam:[{x:540,y:1000,z:1.02},{x:620,y:980,z:1.1}],devant:(c,t)=>{dune3(c,540,1360,900,420);dune3(c,540,1600,900,420);const q=clamp(t/2.2),x=lerp(330,1250,q*q);c.save();c.translate(x,1190-q*220);c.scale(-1,1);vive3(c,0,Math.sin(t*9)*8,1.15,{a:.08*Math.sin(t*9)});c.restore();for(let i=0;i<8;i++){const r=mulberry(i+9);c.fillStyle=`rgba(243,212,154,${.6*(1-q)})`;c.beginPath();c.arc(330+r()*260+q*120,1300-r()*90*q,20+q*60*r(),0,TAU);c.fill();}}})]],
 tags([['SUR LA PLAGE','info',.2,K('xtrainant',1.5,-.2)],['TRAÎNE LES PIEDS DANS LE SABLE','oui',K('xtrainant',1.5)]])),
// 13. fin
fin3('pecheur',{fond:'plage',lum:J},[['Douleur intense : demande de l’aide','alerte'],['Poste de secours, explique','oui'],['Eau chaude sans te brûler, désinfecte','oui'],['Consulte vite ; signes graves : 112','alerte']]),
];
