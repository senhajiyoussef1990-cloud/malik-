/* STYLE3 OUTILS3 */
['brusquement','vite','colle'].forEach(w=>RED_W.add(w));
['deux','secondes','écart','adapte'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour']);
const COL='bleu',OR3='#ff9a2e',RO3='#ef4444';
const auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,typeof o==='function'?o():o)});
const AMI=(o={})=>({who:'ami',x:540,u:350,haut:575,...o});
const DE=(o)=>dessus3({v:0,voies:[0],L:[-3.9,3.9],ech:104,cam:[{z:1},{z:1.03}],...o});
const SCENES=[
// 1. accroche
plans3([[0,auVolant({who:'ami',retro:false,vit:.5,cam:[{x:540,y:960,z:1.0},{x:540,y:860,z:1.2}],monde:t=>({v:Math.max(6,22-t*8),objets:[auto(0,()=>Math.max(4.2,14-Math.max(0,t-.5)*7),'jaune',()=>({stop:t>.5}))]})})],
 [2.3,cabine({v:16,col:COL,persos:[AMI({u:315,haut:690,ex:'choc'})],cam:[{x:540,y:960,z:1},{x:540,y:1000,z:1.07}],yc:1640})]],
 (c,t)=>accroche3(c,t,['la voiture devant toi','freinait brutalement ?'])),
// 2. ses feux de freinage s'allument
plans3([[0,auVolant({who:'ami',vit:.45,monde:t=>({v:22,objets:[auto(0,()=>11,'jaune',()=>({stop:t>V3(K('freinage',1.75,-.25))}))]})})],
 [K('sallument',2.2,-.1),poursuite({col:'jaune',z:3.6,cam:[{x:540,y:1000,z:1},{x:540,y:1040,z:1.16}],monde:{v:8},etat:{stop:1}})]],
 tags([['SES FEUX STOP S’ALLUMENT','alerte',K('freinage',1.75,-.2)]])),
// 3. la distance de réaction
plans3([[0,cabine({v:20,col:COL,persos:[t=>AMI({ex:mixEx('neutre','choc',seg(t,.5,.7))})],cam:[{z:1.02},{x:540,y:860,z:1.16}],devant2:0,sur:(c,t)=>{if(t>.45){c.save();c.globalCompositeOperation='screen';c.fillStyle=rg(c,540,1500,60,1100,[[0,'rgba(255,50,40,.34)'],[1,'rgba(255,50,40,0)']]);c.fillRect(-100,0,1300,2000);c.restore();}}})],
 [K('parcours',1.6,-.2),DE({d:(c,t,M,E,d)=>{const y0=4.3,q=clamp(t/2.4)*6.2;ruban3(c,M(1.9,0)[0],M(0,y0+2.2)[1],M(0,y0+2.2-q)[1],120,OR3);autoDe3(c,...M(1.9,y0-q),E*.94,0,COL);autoDe3(c,...M(1.9,-6.6),E*.94,0,'jaune',{stop:1});},hud:(c,t)=>chrono3(c,250,700,120,clamp(t/2.4),'',OR3)})]],
 tags([['AVANT MÊME DE FREINER','alerte',.4,K('reaction',3.9,-1.3)],['TU AVANCES ENCORE','alerte',K('reaction',3.9,-1.2)]])),
// 4. + la distance de freinage
plans3([[0,pied({who:'ami',k:t=>.25+.75*ease(clamp((t-.2)/.3))})],
 [K('ensuite',1.6,-.2),DE({d:(c,t,M,E)=>{const y0=4.3,q=5.6,b=4.6*eout(clamp(t/1.6)),X=M(1.9,0)[0];ruban3(c,X,M(0,y0+2.2)[1],M(0,y0+2.2-q)[1],120,OR3);ruban3(c,X,M(0,y0+2.2-q)[1]-6,M(0,y0+2.2-q-b)[1],120,RO3);autoDe3(c,...M(1.9,y0-q-b),E*.94,0,COL,{stop:1});}})]],
 ()=>{}),
// 5. plus vite, plus long
plans3([[0,ralentir({de:.3,a:.85,lim:.5,dur:1.1})],
 [K('distance5',2.0,-.2),DE({d:(c,t,M,E)=>{const y0=4.4;for(const [x,k,r,f] of [[-1.9,'blanc',2.0,1.6],[1.9,COL,4.0,5.3]]){const q=eout(clamp(t/1.7))*(r+f),a=Math.min(q,r),b=Math.max(0,q-r),X=M(x,0)[0];ruban3(c,X,M(0,y0+2.2)[1],M(0,y0+2.2-a)[1],116,OR3);ruban3(c,X,M(0,y0+2.2-a)[1]-6,M(0,y0+2.2-a-b)[1],116,RO3);autoDe3(c,...M(x,y0-q),E*.94,0,k,{stop:1});}for(const [x,v] of [[-1.9,.28],[1.9,.75]])compteur3(c,M(x-1.22,0)[0],1290,92,v,{lim:.5});}})]],
 ()=>{}),
// 6. deux secondes d'écart
plans3([[0,DE({v:12,d:(c,t,M,E)=>{const q=ease(clamp((t-.5)/1.3)),y0=lerp(-.7,-5.6,q);autoDe3(c,...M(1.9,y0),E*.94,0,'jaune');autoDe3(c,...M(1.9,4.1),E*.94,0,COL);if(t>.5)cote3(c,M(1.9,0)[0],M(0,1.8)[1],M(0,y0+2.4)[1],1,'#4ade80');},hud:(c,t)=>chrono3(c,280,860,150,clamp((t-.5)/1.3),t>1.75?'2 s':t>1.1?'1 s':'0 s','#1fb45c')})],
 [K('ecart6',2.6,0),auVolant({who:'ami',vit:.4,monde:t=>({v:20,objets:[auto(0,()=>20,'jaune',{feux:1})]}),hud:(c,t)=>tampon3(c,540,560,120,'oui',t-.25)})]],
 tags([['AU MOINS 2 SECONDES D’ÉCART','oui',K('deux',1.06,-.2)]])),
// 7. adapter sa vitesse
plans3([[0,ralentir({de:.62,a:.36,lim:.45,dur:1.1})],
 [K('chaussee7',1.7,-.2),poursuite({col:COL,z:4.8,monde:{temps:'verglas',v:10},etat:{feux:1}})],
 [K('meteorologiques',2.73,-.25),poursuite({col:COL,z:4.8,monde:{temps:'pluie',v:12},etat:{feux:1}})],
 [3.6,poursuite({col:COL,z:4.4,monde:{temps:'brouillard',v:9},etat:{feux:1}})]],
 tags([['ADAPTE TA VITESSE','oui',.1,K('chaussee7',1.7,-.2)],['À LA CHAUSSÉE ET À LA MÉTÉO','oui',K('chaussee7',1.7,-.05)]])),
// 8. ne jamais coller
plans3([[0,auVolant({who:'ami',retro:false,vit:.6,monde:t=>({v:26,objets:[auto(0,()=>lerp(5.6,4.1,ease(clamp(t/1.2))),'jaune',{})]}),hud:(c,t)=>tampon3(c,850,560,130,'non',t-.4)})],
 [K('gagner',2.2,-.4),DE({v:16,d:(c,t,M,E)=>{autoDe3(c,...M(1.9,-1.2),E*.94,0,'jaune');autoDe3(c,...M(1.9,3.25+.25*Math.sin(t*3)),E*.94,0,COL);for(const [i,k] of [[0,'rouge'],[1,'gris']])autoDe3(c,...M(-1.9,-4+i*8+t*.5),E*.94,Math.PI,k);},hud:(c,t)=>tampon3(c,300,760,130,'non',t-.3)})]],
 tags([['NE COLLE JAMAIS','non',.1,K('gagner',2.2,-.4)],['POUR GAGNER DU TEMPS','non',K('gagner',2.2,-.25)]])),
// 9. porter son regard loin
plans3([[0,cabine({v:18,col:COL,persos:[AMI({ex:'ferme',gaze:[0,-.25]})],cam:[{z:1.05},{x:540,y:800,z:1.3}]})],
 [K('reperer',1.9,-.3),auVolant({who:'ami',vit:t=>.45-.05*t,monde:t=>({v:18-t*2,objets:[auto(0,()=>17-t,'jaune',{}),auto(0,()=>38-t*5,'rouge',{stop:1}),auto(-3.7,()=>42-t*5,'gris',{stop:1}),auto(3.7,()=>34-t*4,'noir',{stop:1})]}),hud:(c,t)=>{const k=ressort((t-.3)/.4);if(t<.3)return;const p=1+.05*Math.sin(TNOW*6);c.save();c.lineWidth=14;for(const [s,w] of [['rgba(14,8,34,.55)',26],['#4ade80',13]]){c.strokeStyle=s;c.lineWidth=w;c.beginPath();c.ellipse(540,815,330*k*p,96*k*p,0,0,TAU);c.stroke();}c.restore();}})]],
 tags([['PORTE TON REGARD LOIN DEVANT','oui',.15,K('reperer',1.9,-.3)],['REPÈRE LES RALENTISSEMENTS','oui',K('reperer',1.9,-.15)]])),
// 10. sous la pluie
plans3([[0,auVolant({who:'ami',vit:.38,monde:t=>({temps:'pluie',v:14,objets:[auto(0,()=>12+t*2,'jaune',{feux:1})]})})],
 [K('augmente',1.3,-.15),DE({temps:'pluie',v:9,d:(c,t,M,E)=>{const q=ease(clamp((t-.2)/1.3)),y0=lerp(-1.8,-6.6,q);autoDe3(c,...M(1.9,y0),E*.94,0,'jaune');autoDe3(c,...M(1.9,4.6),E*.94,0,COL);cote3(c,M(1.9,0)[0],M(0,2.3)[1],M(0,y0+2.4)[1],1,'#4ade80');}})]],
 tags([['SOUS LA PLUIE','info',.1,K('augmente',1.3,-.15)],['ENCORE PLUS DE DISTANCE','oui',K('augmente',1.3)]])),
// 11. on te suit de trop près
plans3([[0,auVolant({who:'ami',vit:.42,cam:[{x:540,y:760,z:1.3},{x:540,y:560,z:1.8}],monde:{},retroCiel:'#a9d8f2',retroD:(c,t)=>{autoAv3(c,0,64,72*(1+.12*Math.sin(TNOW*1.6)),'rouge',{phares:.6,conduit:'#d69c76'});}})],
 [K('laisse11',2.2,-.2),DE({v:12,d:(c,t,M,E)=>{const q=ease(clamp((t-.3)/1.3)),y0=lerp(-3,-6.4,q);autoDe3(c,...M(1.9,y0),E*.94,0,'jaune');autoDe3(c,...M(1.9,2.4),E*.94,0,COL);autoDe3(c,...M(1.9,6.9+.12*Math.sin(t*4)),E*.94,0,'rouge');cote3(c,M(1.9,0)[0],M(0,.1)[1],M(0,y0+2.4)[1],1,'#4ade80');}})],
 [K('xdouceur',4.1,-.4),pied({who:'ami',k:t=>.2+.35*ease(clamp(t/1.1)),marque:'oui',tm:.35})]],
 tags([['ON TE SUIT DE TROP PRÈS ?','alerte',.2,K('laisse11',2.2,-.2)],['GARDE PLUS D’ESPACE DEVANT','oui',K('laisse11',2.2,-.05)]])),
// 12. fatigue et distractions
plans3([[0,cabine({v:16,temps:'soir',col:COL,persos:[t=>AMI({ex:mixEx('neutre','dort',seg(t,.35,.75)),tilt:.12*seg(t,.4,1)})],cam:[{z:1.02},{x:540,y:860,z:1.16}]})],
 [K('distractions',.9,-.05),cabine({v:16,col:COL,persos:[AMI({turn:.25,tilt:.06,gaze:[.4,.95],R:{to:[.52,.75],hand:'grip',ang:-1.95,...TEL(null,-.1)}})],cam:[{z:1.02},{x:560,y:880,z:1.14}]})],
 [K('temps12',2.6,-.4),DE({d:(c,t,M,E)=>{const y0=4.3,q=clamp(t/1.2)*9;ruban3(c,M(1.9,0)[0],M(0,y0+2.2)[1],M(0,y0+2.2-q)[1],120,OR3);autoDe3(c,...M(1.9,y0-q),E*.94,0,COL);},hud:(c,t)=>chrono3(c,250,700,120,clamp(t/1.2),'',OR3)})]],
 tags([['FATIGUE ET DISTRACTIONS','alerte',.1,K('allongent',1.8,-.2)],['TU RÉAGIS PLUS LENTEMENT','alerte',K('allongent',1.8,-.05)]])),
// 13. fin
fin3('ami',{fond:'routejour',lum:'jour'},[['Réaction + freinage = distance d’arrêt','alerte'],['Plus vite = beaucoup plus long','alerte'],['Au moins 2 secondes d’écart','oui'],['Vitesse adaptée à la météo','oui']]),
];
