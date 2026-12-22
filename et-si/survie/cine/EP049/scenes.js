/* STYLE3 OUTILS3 */
['brouillard','obstacle','accélérer'].forEach(w=>RED_W.add(w));
['ralentis','marge','anticipe','reporte','sûr'].forEach(w=>GREEN_W.add(w));
fonds3(['route','salon']);
const BR='brouillard',auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,o)});
const AM=(o={})=>({who:'ami',x:540,u:350,haut:575,...o});
// fondu d'un plan à l'autre
const fondu=(a,b,t0,dur)=>(c,t,d)=>{a(c,t,d);const k=ease(clamp((t-V3(t0))/dur));if(k>0){const F=buf('fondu3'),f=F.getContext('2d');f.save();b(f,t,d);f.restore();c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=k;c.drawImage(F,0,0);c.restore();}};
const lueurs3=(c,x,y,s,a=1)=>{for(const g of [-.7,.7])eclat3(c,x+g*s,y-.82*s,.62*s,.9*a,'255,60,50');};
const SCENES=[
// 1. accroche
plans3([[0,auVolant({who:'ami',retro:false,vit:.5,monde:t=>({temps:BR,v:20,vis:24})})],
 [1.7,cabine({temps:BR,col:'bleu',yc:1640,persos:[{who:'ami',x:540,u:315,haut:690,ex:'inquiet'}],cam:[{z:1},{x:540,y:960,z:1.06}]})]],
 (c,t)=>accroche3(c,t,['un brouillard épais','masquait la route ?'])),
// 2. la nappe engloutit le paysage
plans3([[0,cabine({temps:'jour',col:'bleu',v:18,persos:[AM({ex:'sourire'})],cam:[{z:1},{x:540,y:940,z:1.07}]})],
 [K('nappe',1.4,-.25),fondu(poursuite({col:'bleu',monde:{temps:'jour'}}),poursuite({col:'bleu',monde:{temps:BR,vis:16},etat:{feux:1}}),.2,1.7)]],
 tags([['TU ROULES NORMALEMENT','info',.2,K('nappe',1.4,-.25)],['UNE NAPPE DE BROUILLARD','alerte',K('brouillard',1.74,-.3)]])),
// 3. un obstacle peut surgir
plans3([[0,auVolant({who:'ami',vit:.45,monde:t=>({temps:BR,v:16,vis:lerp(40,14,clamp(t/1.4))})})],
 [K('obstacle',1.86,-.2),auVolant({who:'ami',vit:.45,cam:[{x:540,y:960,z:1.02},{x:540,y:860,z:1.2}],monde:t=>({temps:BR,v:Math.max(0,15-t*5),vis:13,objets:[auto(.2,()=>Math.max(4.6,30-t*15),'gris',{warn:1})]})})],
 [K('temps',4.0,-.3),cabine({temps:BR,col:'bleu',persos:[AM({ex:'choc'})],cam:[{z:1.04},{x:540,y:860,z:1.22}]})]],
 tags([['TA VISIBILITÉ DIMINUE','alerte',.2,K('obstacle',1.86,-.2)],['UN OBSTACLE PEUT SURGIR','alerte',K('obstacle',1.86,-.05)]])),
// 4. ralentir selon ce qu'on voit
plans3([[0,ralentir({temps:BR,monde:{},de:.62,a:.24,lim:.38,dur:1.2})],
 [K('distance',2.1,-.5),dessus3({temps:BR,v:4,voies:[0],L:[-3.9,3.9],ech:104,d:(c,t,M,E)=>{brumeDe(c,520);autoDe3(c,...M(1.9,3.2),E*.94,0,'bleu');const [x,y]=M(1.9,1.0);c.save();c.globalCompositeOperation='screen';c.fillStyle=lg(c,0,y,0,560,[[0,'rgba(255,246,205,.5)'],[1,'rgba(255,246,205,0)']]);c.filter='blur(12px)';c.beginPath();c.moveTo(x-70,y);c.lineTo(x-210,540);c.lineTo(x+210,540);c.lineTo(x+70,y);c.fill();c.restore();cote3(c,M(-.2,0)[0],y,560,ease(clamp((t-.15)/.7)),'#4ade80');}})]],
 tags([['RALENTIS','oui',.1,K('distance',2.1,-.5)],['SELON CE QUE TU VOIS RÉELLEMENT','oui',K('distance',2.1,-.35)]])),
// 5. ne pas se coller aux feux arrière
plans3([[0,auVolant({who:'ami',vit:.42,cam:[{x:540,y:940,z:1.02},{x:540,y:860,z:1.16}],monde:t=>({temps:BR,v:16,vis:30,objets:[{...auto(0,()=>Math.max(3.7,12-t*4),'gris',{feux:1}),d:(c,x,y,s)=>{autoAr3(c,x,y,s,'gris',{feux:1});lueurs3(c,x,y,s);}}]}),hud:(c,t)=>tampon3(c,250,640,140,'non',t-V3(K('feux',1.23,.2)))})],
 [K('guider',3.0,-.6),dessus3({temps:BR,v:9,voies:[0],L:[-3.9,3.9],ech:104,d:(c,t,M,E)=>{const p=1+.12*Math.sin(TNOW*8);autoDe3(c,...M(1.9,-2.2),E*.94,0,'gris');autoDe3(c,...M(1.9,2.75-.15*t),E*.94,0,'bleu');const [x,y]=M(1.9,.3);c.strokeStyle='#e8373d';c.lineWidth=14;c.beginPath();c.arc(x,y,120*p,0,TAU);c.stroke();brumeDe(c,330);},hud:(c,t)=>tampon3(c,270,760,130,'non',t-.2)})]],
 tags([['NE TE COLLE PAS AUX FEUX ARRIÈRE','non',K('feux',1.23,-.6)]])),
// 6. tout le monde accélère ensemble
plans3([[0,cabine({temps:BR,col:'bleu',v:22,persos:[AM({ex:'doute'})],cam:[{z:1.02},{x:540,y:900,z:1.14}]})],
 [K('entrainer',1.2,-.3),dessus3({temps:BR,v:14,voies:[0],L:[-3.9,3.9],ech:88,cam:[{z:1},{z:1.05}],d:(c,t,M,E)=>{const s=(i)=>.12*Math.sin(TNOW*5+i*1.4);['noir','gris','bleu','rouge'].forEach((k,i)=>autoDe3(c,...M(1.9,-6+i*4.55+s(i)),E*.94,0,k));brumeDe(c,200,.9);for(let i=0;i<7;i++){const q=MD(TNOW*1.6+i*.37,1),x=540+(mulberry(i+2)()*2-1)*330;c.strokeStyle=`rgba(255,255,255,${.5*(1-q)})`;c.lineWidth=7;c.beginPath();c.moveTo(x,500+q*1100);c.lineTo(x,640+q*1100);c.stroke();}}})],
 [K('manque',4.0,-.4),plan3({par:1,vig:.3,fond:(c,t)=>{flou3(c,8,f=>monde3(f,TNOW,{temps:BR,v:22,vis:16}));},devant:(c,t)=>peint3(c,f=>compteur3(f,540,800,330,lerp(.4,.86,ease(clamp(t/1.1))),{lim:.38}),{...LUM3.jour,rk:.2,ok:.12},420),hud:(c,t)=>tampon3(c,850,1080,120,'non',t-.5)})]],
 tags([['UN PIÈGE','alerte',.2,K('entrainer',1.2,-.3)],['TOUT LE MONDE ACCÉLÈRE ENSEMBLE','alerte',K('accelerer',2.7,-.6)]])),
// 7. garder une marge, anticiper
plans3([[0,dessus3({temps:BR,v:5,voies:[0],L:[-3.9,3.9],ech:100,d:(c,t,M,E)=>{const q=ease(clamp((t-.3)/1.3)),y0=lerp(-1.2,-4.8,q);autoDe3(c,...M(1.9,y0),E*.94,0,'gris');autoDe3(c,...M(1.9,4),E*.94,0,'bleu');brumeDe(c,280);if(t>.3)cote3(c,M(1.9,0)[0],M(0,1.75)[1],M(0,y0+2.3)[1],1,'#4ade80');}})],
 [K('anticipe7',2.0,-.25),auVolant({who:'ami',vit:t=>.3-.06*t,monde:t=>({temps:BR,v:9,vis:26,objets:[{...auto(0,()=>17-t*2,'gris',{}),d:(c,x,y,s)=>{autoAr3(c,x,y,s,'gris',{stop:t>.5,feux:1});lueurs3(c,x,y,s,t>.5?1:.4);}}]})})]],
 tags([['CONSERVE UNE MARGE DE SÉCURITÉ','oui',K('marge',.74,-.45),K('anticipe7',2.0,-.25)],['ANTICIPE','oui',K('anticipe7',2.0,-.1)]])),
// 8. reporter ou s'arrêter en sécurité
plans3([[0,cabine({temps:BR,col:'bleu',v:8,persos:[AM({ex:'inquiet'})],cam:[{z:1.02},{x:540,y:900,z:1.12}]})],
 [K('reporte',2.4,-.3),plan3({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>PE('ami',540,330,560,{ex:'neutre',turn:-.1,talk:.8,R:{to:[.62,.3],hand:'grip',ang:-1.9,...TEL(null,-.25)}})]})],
 [K('rejoins',3.8,-.2),profil({temps:BR,sol:1200,ech:205,v:t=>-2.4*Math.pow(1-clamp(t/1.1),2),glissiere:false,d:(c,t,Y,E,d,D)=>{for(let i=-1;i<4;i++){c.fillStyle='#fff';c.save();c.translate(90+i*900-D*E,Y+110);c.transform(1,0,-.5,1,0,0);c.fillRect(0,0,16,170);c.restore();}signe3(c,900-D*E,Y+10,190,'parking',{mat:2.7});autoPr3(c,470,Y+90,E,'bleu',{rot:-D/.345});}})]],
 tags([['CONDITIONS TROP MAUVAISES ?','alerte',.2,K('reporte',2.4,-.3)],['REPORTE OU ARRÊTE-TOI EN SÉCURITÉ','oui',K('reporte',2.4,-.15)]])),
// 9. feux de croisement, feux de brouillard avant
plans3([[0,face({col:'bleu',monde:{temps:BR,v:9,vis:22},etat:t=>({conduit:'#eebe9e',phares:clamp((t-C('xcroisement',.95)+.3)/.12)*.95})})],
 [K('avant',2.6,-.5),face({col:'bleu',z:3.3,monde:{temps:BR,v:9,vis:22,H:700},cam:[{x:540,y:1060,z:1.06},{x:540,y:1100,z:1.18}],etat:{conduit:'#eebe9e',phares:.7},sur:(c,t)=>{const k=clamp((t-.3)/.12),y=700+1.45*1.7*900/3.3-.36*900/3.3;for(const g of [-1,1]){const x=540+g*.66*900/3.3;c.fillStyle='#e8edf4';c.beginPath();c.ellipse(x,y,28,20,0,0,TAU);c.fill();c.strokeStyle='#39404f';c.lineWidth=6;c.stroke();if(k)eclat3(c,x,y,260,.95*k,'255,240,190');}}})]],
 tags([['ALLUME TES FEUX','oui',K('xcroisement',.95,-.4)]])),
// 10. feu de brouillard arrière
plans3([[0,poursuite({col:'bleu',z:3.6,monde:{temps:BR,v:9,vis:10,H:720},cam:[{x:540,y:1000,z:1},{x:480,y:1060,z:1.14}],etat:t=>({feux:1,brouillardAr:t>K('xarriere',1.03,-.1)()})})],
 [K('eteins',4.1,-.4),fondu(poursuite({col:'bleu',z:3.6,monde:{temps:BR,v:9,vis:26,H:720},etat:{feux:1,brouillardAr:1}}),poursuite({col:'bleu',z:3.6,monde:{temps:'jour',v:9,H:720},etat:{}}),.15,1.1)]],
 tags([['FEU ARRIÈRE : VISIBILITÉ TRÈS RÉDUITE','info',K('xarriere',1.03,-.4),K('eteins',4.1,-.4)],['ÉTEINS-LE DÈS QUE ÇA S’AMÉLIORE','oui',K('eteins',4.1,-.25)]])),
// 11. pas de feux de route
plans3([[0,face({col:'bleu',monde:{temps:BR,v:9,vis:20},etat:{conduit:'#eebe9e',phares:1.5},sur:(c,t)=>{for(const x of [410,670])eclat3(c,x,1120,620,.6,'235,242,255');},hud:(c,t)=>tampon3(c,840,620,140,'non',t-V3(K('xroute',.5,.1)))})],
 [K('reflete',2.2,-.3),auVolant({who:'ami',vit:.35,monde:{temps:BR,v:10,vis:16},sur:(c,t)=>{const k=clamp(t/.5)*(.9+.1*Math.sin(TNOW*6));eclat3(c,540,900,900,.85*k,'255,255,250');eclat3(c,540,900,460,.7*k,'255,255,250');}})],
 [K('xeblouit',3.9,-.25),cabine({temps:BR,col:'bleu',v:8,persos:[t=>AM({ex:{...EX3.inquiet,eye:.18,ang:.2,low:.6},tilt:.06,turn:.12*clamp(t*3)})],cam:[{z:1.04},{x:540,y:880,z:1.18}],sur:(c,t)=>{eclat3(c,540,700,900,.42,'255,255,250');}})]],
 tags([['PAS DE FEUX DE ROUTE','non',K('xroute',.5,-.2),K('xeblouit',3.9,-.25)],['ILS T’ÉBLOUISSENT','alerte',K('xeblouit',3.9,-.1)]])),
// 12. fin
fin3('ami',{fond:'route',lum:'nuit'},[['Ralentis selon la distance visible','oui'],['Ne suis pas les feux de devant','non'],['Garde une marge de sécurité','oui'],['Trop mauvais : reporte ou arrête-toi','oui']]),
];
