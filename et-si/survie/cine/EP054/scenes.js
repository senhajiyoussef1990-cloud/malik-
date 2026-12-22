/* STYLE3 OUTILS3 */
['vibre','quitte','obstacle','soixante-dix','détourner'].forEach(w=>RED_W.add(w));
['mode','conduite','range','passager','pause','stationnement'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour','quartier']);
const COL='violet';
const auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,o)});
const DR=(o={})=>({who:'heros',x:540,u:350,haut:575,...o});
// écrans de téléphone (repère ±180 × ±380)
const ECR=(fond,fn)=>(e,t)=>{e.shadowColor='transparent';e.fillStyle=fond;e.fillRect(-.2,-.4,.4,.8);e.save();e.scale(.001,.001);e.lineCap=e.lineJoin='round';fn(e,t??TNOW);e.restore();};
const bulle=(e,x,y,w,h,col,g)=>{e.fillStyle=col;e.beginPath();e.roundRect(x,y,w,h,24);e.fill();pol(e,g?[[x+30,y+h-4],[x+16,y+h+26],[x+64,y+h-4]]:[[x+w-30,y+h-4],[x+w-16,y+h+26],[x+w-64,y+h-4]],col);};
const eMsg=ECR('#1d2547',(e,t)=>{const k=ressort(MD(t,1.6)/.4);e.save();e.translate(0,-190);e.scale(.7+.3*k,.7+.3*k);bulle(e,-130,-60,260,110,'#fff',1);e.fillStyle='#c0c6d8';for(const [y,w] of [[-30,180],[0,130]]){e.beginPath();e.roundRect(-100,y,w,16,8);e.fill();}e.restore();e.fillStyle='#e8373d';e.beginPath();e.arc(118,-256,30,0,TAU);e.fill();e.fillStyle='#fff';e.font='900 40px M';e.textAlign='center';e.textBaseline='middle';e.fillText('1',118,-253);for(let i=0;i<8;i++){e.fillStyle=['#4b8df0','#36b37e','#f5a623','#e5588e'][i%4];e.beginPath();e.roundRect(-140+(i%4)*76,140+(i/4|0)*90,54,54,14);e.fill();}});
const eConv=ECR('#eef1f8',(e)=>{bulle(e,-150,-300,210,84,'#fff',1);bulle(e,-50,-170,200,84,'#3f8cf3');bulle(e,-150,-40,230,110,'#fff',1);e.fillStyle='#c5cbdb';for(const [x,y,w] of [[-126,-268,150],[-126,-8,180],[-126,22,120]]){e.beginPath();e.roundRect(x,y,w,14,7);e.fill();}e.fillStyle='rgba(255,255,255,.8)';e.beginPath();e.roundRect(-26,-138,150,14,7);e.fill();e.fillStyle='#fff';e.beginPath();e.roundRect(-150,270,240,60,30);e.fill();e.fillStyle='#3f8cf3';e.beginPath();e.arc(126,300,30,0,TAU);e.fill();});
const eMode=(t0=.6)=>ECR('#14305c',(e,t)=>{const k=ease(clamp((t-t0)/.25));e.fillStyle='rgba(255,255,255,.12)';e.beginPath();e.roundRect(-140,-280,280,560,40);e.fill();autoAv3(e,0,-20,112,'violet',{});const x=0,y=130;e.fillStyle=k>.5?'#1fb45c':'#6a7694';e.beginPath();e.roundRect(-84,y-44,168,88,44);e.fill();e.fillStyle='#fff';e.beginPath();e.arc(lerp(-42,42,k),y,35,0,TAU);e.fill();if(k>.5){e.strokeStyle='#1fb45c';coche3(e,42,y,32,8);}});
const eAppel=ECR('#133a34',(e,t)=>{for(let i=0;i<3;i++){const q=MD(t*.7+i/3,1);e.strokeStyle=`rgba(90,230,160,${.7*(1-q)})`;e.lineWidth=9;e.beginPath();e.arc(0,-110,70+q*90,0,TAU);e.stroke();}e.fillStyle='#fff';e.beginPath();e.arc(0,-110,70,0,TAU);e.fill();e.fillStyle='#133a34';e.beginPath();e.arc(0,-130,24,0,TAU);e.fill();e.beginPath();e.arc(0,-66,40,Math.PI,0);e.fill();e.fillStyle='#1fb45c';for(let i=0;i<9;i++){const h=20+46*Math.abs(Math.sin(t*7+i*1.3));e.beginPath();e.roundRect(-116+i*27,110-h/2,14,h,7);e.fill();}});
const tel=(c,x,y,s,a,e,t)=>{c.save();c.shadowColor='rgba(20,10,40,.45)';c.shadowBlur=40;c.shadowOffsetY=18;tel3(c,x,y,s,a,q=>e(q,t));c.restore();};
// téléphone posé dans l'habitacle, sur son support
const support=(e,o={})=>gros({fond:'routejour',flou:14,lum:'jour',cam:[{z:1},{z:1.08}],...o,sur:(c,t)=>{const v=o.vibre?Math.sin(t*70)*7*(MD(t,1.6)<.7?1:0):0;tel(c,540+v,880,1180,(o.vibre?v*.003:0)-.02,e,t);if(o.vibre&&MD(t,1.6)<.7)for(const g of [-1,1])for(let i=0;i<2;i++){c.strokeStyle='#fff';c.lineWidth=13;c.lineCap='round';c.beginPath();c.arc(540+g*(190+i*46),700,90,g>0?-.7:Math.PI-.7,g>0?.7:Math.PI+.7);c.stroke();}if(o.plus)o.plus(c,t);}},(c)=>{const p=new Path2D();p.roundRect(-240,980,1560,1300,60);forme(c,p,lg(c,0,980,0,1700,[[0,'#4a5470'],[1,'#232a3c']]),'#141925',14);dr(c,500,1240,80,190,'#141925',20);const q=new Path2D();q.roundRect(360,1220,360,90,34);forme(c,q,'#2b3348','#141925',10);});
const SCENES=[
// 1. accroche
plans3([[0,support(eMsg,{vibre:1})],
 [1.6,auVolant({who:'heros',retro:false,vit:.45,cam:[{x:540,y:960,z:1.02},{x:540,y:880,z:1.18}],monde:t=>({v:18,objets:[auto(0,()=>Math.max(4.4,24-t*13),'gris',{stop:1})]})})]],
 (c,t)=>accroche3(c,t,['un SMS te faisait','manquer un obstacle ?'])),
// 2. il vibre, la circulation ralentit, le regard quitte la route
plans3([[0,support(eMsg,{vibre:1})],
 [K('circulation',2.4,-.3),auVolant({who:'heros',vit:.45,monde:t=>({v:16-t*2,objets:[auto(0,()=>Math.max(7,17-t*5),'gris',{stop:t>.2}),auto(0,()=>30-t*6,'rouge',{stop:1})]})})],
 [K('regard',4.2,-.25),cabine({v:16,col:COL,persos:[t=>{const k=ease(clamp((t-.35)/.4));return DR({ex:'neutre',turn:.3*k,tilt:.06*k,gaze:[.55*k,.95*k]});}],cam:[{z:1.02},{x:540,y:880,z:1.18}]})]],
 tags([['TON TÉLÉPHONE VIBRE','alerte',K('vibre',.79,-.3),K('circulation',2.4,-.3)],['TON REGARD QUITTE LA ROUTE','non',K('regard',4.2)]])),
// 3. à 50 km/h, 5 secondes = 70 mètres
plans3([[0,plan3({par:1,vig:.3,cam:[{z:1},{z:1.06}],fond:(c)=>flou3(c,14,f=>monde3(f,TNOW,{H:820})),devant:(c,t)=>{peint3(c,f=>compteur3(f,540,800,330,lerp(.2,.34,ease(clamp(t/.8))),{lim:.5}),{...LUM3.jour,rk:.2,ok:.12},420);},hud:(c,t)=>{const k=ressort((t-.4)/.45);if(t<.4)return;c.save();c.translate(540,1230);c.scale(k,k);c.font='900 92px M';c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=18;c.strokeStyle='rgba(14,8,34,.9)';c.strokeText('50 km/h',0,0);c.fillStyle='#fff';c.fillText('50 km/h',0,0);c.restore();}})],
 [K('cinq',1.9,-.25),profil({temps:'jour',sol:1180,ech:105,v:t=>6*t+3,cam:[{z:1},{z:1.03}],d:(c,t,Y,E,d,D)=>{autoPr3(c,540,Y+50,E*1.35,COL,{rot:D/.345});},hud:(c,t,d)=>{const q=clamp(t/Math.max(1,d-.9)),X0=110,X1=970,x=lerp(X0,X1,q);c.save();c.lineCap='round';for(const [w,k] of [[44,'rgba(14,8,34,.8)'],[26,'rgba(255,255,255,.35)']]){c.strokeStyle=k;c.lineWidth=w;c.beginPath();c.moveTo(X0,760);c.lineTo(X1,760);c.stroke();}c.strokeStyle=ROUGE3;c.lineWidth=26;c.beginPath();c.moveTo(X0,760);c.lineTo(x,760);c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(x,760,28,0,TAU);c.fill();
   // chronomètre
   c.shadowColor='rgba(8,4,24,.4)';c.shadowBlur=30;c.fillStyle='#fff';c.beginPath();c.arc(300,570,122,0,TAU);c.fill();c.shadowColor='transparent';c.strokeStyle='#dfe3ec';c.lineWidth=18;c.beginPath();c.arc(300,570,100,0,TAU);c.stroke();c.strokeStyle=ROUGE3;c.beginPath();c.arc(300,570,100,-Math.PI/2,-Math.PI/2+q*TAU);c.stroke();c.fillStyle=ENC3;c.textAlign='center';c.textBaseline='middle';c.font='900 76px M';c.fillText(Math.min(5,Math.floor(q*5+.02))+' s',300,575);c.font='900 128px M';c.lineJoin='round';c.lineWidth=22;c.strokeStyle='rgba(14,8,34,.9)';const s=Math.round(q*70)+' m';c.strokeText(s,710,575);c.fillStyle='#fff';c.fillText(s,710,575);c.restore();}})]],
 tags([['À 50 KM/H','info',.2,K('cinq',1.9,-.25)],['5 SECONDES SANS REGARDER','alerte',K('cinq',1.9,-.1)]])),
// 4. un obstacle apparaît sans être remarqué
plans3([[0,cabine({v:16,col:COL,persos:[t=>DR({ex:'neutre',tilt:.06,turn:.22,gaze:[.35,.95],R:{to:[.52,.75],hand:'grip',ang:-1.95,...TEL(e=>eConv(e,0),-.1)}})],cam:[{z:1.02},{x:560,y:900,z:1.14}]})],
 [K('obstacle',1.3,-.15),auVolant({who:'heros',vit:.45,lache:1,monde:t=>({v:14,objets:[auto(.1,()=>Math.max(5,34-t*11),'gris',{warn:1}),{x:1.7,z:()=>Math.max(5.4,34.4-t*11),d:(c,x,y,s)=>signe3(c,x,y,s*.8,'danger',{mat:.6})}]}),sur:(c,t)=>{const w=P3.heros;tel(c,800,1130,760,.12,eConv,t);mainB3(c,900,1420,-1.75,430,'grip',w,{manche:w.top,L:800,cote:1});}})]],
 tags([['UN OBSTACLE APPARAÎT','alerte',K('obstacle',1.3,-.1),K('remarques',2.5,-.4)],['TU NE LE VOIS PAS','non',K('remarques',2.5,-.3)]])),
// 5. même en mains libres
plans3([[0,support(eAppel,{})],
 [K('libres',1.4,.1),cabine({v:16,col:COL,persos:[t=>DR({ex:'doute',talk:1.1,tilt:.05,turn:.12,gaze:[.35,-.5]})],cam:[{z:1.02},{x:540,y:900,z:1.14}],sur:(c,t)=>{for(let i=0;i<3;i++){const q=clamp((t-.2-i*.15)/.2);c.save();c.globalAlpha=q;c.fillStyle='#fff';c.beginPath();if(i<2)c.arc(790+i*40,600-i*46,14+i*10,0,TAU);else{c.roundRect(800,360,220,150,60);}c.fill();if(i===2){c.fillStyle='#c0c6d8';for(let k=0;k<3;k++){c.beginPath();c.arc(856+k*54,435+8*Math.sin(TNOW*6-k),14,0,TAU);c.fill();}}c.restore();}}})]],
 tags([['MÊME EN MAINS LIBRES','alerte',.25,K('detourner',2.0,-.3)],['TON ATTENTION EST DÉTOURNÉE','alerte',K('detourner',2.0,-.15)]])),
// 6. mode conduite avant de démarrer
plans3([[0,cabine({v:0,col:COL,volant:0,persos:[t=>DR({ex:'sourire',tilt:.05,turn:.15,gaze:[.4,.85],R:{to:[.52,.8],hand:'grip',ang:-1.95,...TEL(null,-.1)}})],cam:[{z:1.02},{x:560,y:900,z:1.12}]})],
 [K('active',1.2,-.15),gTel('routejour','',{ecran:eMode(.75),plus:(c,t)=>{const q=ease(clamp((t-.3)/.35))-ease(clamp((t-1.05)/.3));if(q>0)mainB3(c,716+(1-q)*160,1310+(1-q)*260,-1.9,460,'point',P3.heros,{manche:P3.heros.top,L:800,cote:1});}})]],
 tags([['AVANT DE DÉMARRER','info',.2,K('active',1.2,-.15)],['ACTIVE LE MODE CONDUITE','oui',K('active',1.2)]])),
// 7. ranger, ou confier au passager
plans3([[0,boiteGants((c,t)=>{const k=1-eout(clamp((t-.15)/.45));c.save();c.translate(0,-k*560);tel3(c,540,860,720,.9,e=>{e.fillStyle='#10162a';e.fillRect(-.2,-.4,.4,.8);});c.restore();},{marque:'oui',mx:850,my:600,tm:.9})],
 [K('confie',1.9,-.25),cabine({v:0,col:COL,volant:0,yc:1640,persos:[t=>({who:'heros',x:760,u:255,haut:660,ex:'sourire',turn:-.5,gaze:[-.6,.4],L:{to:[lerp(-.75,-1.05,ease(clamp(t/.5))),1.0],hand:t<.75?'grip':'open',ang:-2.9,...(t<.75?TEL(null,-.2):{})}}),t=>({who:'femme',x:300,u:250,haut:680,ex:'sourire',conduit:false,sens:-1,turn:.5,gaze:[.6,.4],R:{to:[t<.75?.78:lerp(.78,.5,ease(clamp((t-.8)/.5))),1.0],hand:t<.6?'open':'grip',ang:lerp(-.3,-2.5,ease(clamp((t-.75)/.3))),...(t>=.75?TEL(null,-.05):{})}})],cam:[{z:1},{x:540,y:940,z:1.08}]})]],
 tags([['RANGE TON TÉLÉPHONE','oui',.1]])),
// 8. lire à l'arrêt
plans3([[0,profil({temps:'jour',sol:1200,ech:205,v:t=>-2.6*Math.pow(1-clamp(t/1.1),2),glissiere:false,d:(c,t,Y,E,d,D)=>{for(let i=-1;i<4;i++){c.fillStyle='#fff';c.save();c.translate(90+i*900-D*E,Y+110);c.transform(1,0,-.5,1,0,0);c.fillRect(0,0,16,170);c.restore();}signe3(c,900-D*E,Y+10,190,'parking',{mat:2.7});autoPr3(c,470,Y+90,E,COL,{rot:-D/.345});}})],
 [K('stationnement',2.6,-.5),cabine({v:0,col:COL,volant:0,persos:[t=>DR({ex:'sourire',ceinture:false,tilt:.05,turn:.15,gaze:[.4,.85],R:{to:[.52,.8],hand:'grip',ang:-1.95,...TEL(null,-.1)},L:{to:[-.3,1.6],hand:'rest',ang:.7}})],cam:[{z:1.02},{x:560,y:900,z:1.12}],hud:(c,t)=>tampon3(c,850,620,120,'oui',t-.35)})]],
 tags([['POUR LIRE TES MESSAGES','info',.2,K('pause',1.8,-.35)],['ATTENDS UNE PAUSE À L’ARRÊT','oui',K('pause',1.8,-.2)]])),
// 9. téléphone en main interdit, même à l'arrêt de la circulation
plans3([[0,cabine({v:14,col:COL,persos:[t=>DR({ex:'neutre',tilt:.06,turn:.22,gaze:[.35,.95],R:{to:[.52,.75],hand:'grip',ang:-1.95,...TEL(null,-.1)}})],cam:[{z:1.02},{x:560,y:900,z:1.12}],hud:(c,t)=>tampon3(c,850,620,140,'non',t-V3(K('xinterdit',2.09,-.6)))})],
 [K('meme9',2.7,-.25),auVolant({who:'heros',vit:0,lache:1,monde:t=>({v:0,voies:[-1.85,1.85],bord:[-5.6,6.4],pleines:[-5.3,5.6],objets:[auto(0,()=>5.6,'gris',{stop:1}),auto(-3.7,()=>6.4,'bleu',{stop:1}),auto(3.7,()=>7,'rouge',{stop:1}),auto(0,()=>11,'blanc',{stop:1})]}),sur:(c,t)=>{const w=P3.heros;tel(c,800,1130,760,.12,eConv,t);mainB3(c,900,1420,-1.75,430,'grip',w,{manche:w.top,L:800,cote:1});},hud:(c,t)=>tampon3(c,280,650,140,'non',t-.4)})]],
 tags([['TÉLÉPHONE EN MAIN : INTERDIT','non',.3,K('meme9',2.7,-.25)],['MÊME QUAND ÇA NE ROULE PAS','non',K('meme9',2.7,-.1)]])),
// 10. GPS et musique avant de partir
plans3([[0,support(carteGPS({nouv:t=>ease(clamp((t-.3)/.7))}),{plus:(c,t)=>{for(let i=0;i<3;i++){const q=MD(t*.5+i/3,1),x=800+Math.sin(q*5+i)*40,y=900-q*380;c.save();c.globalAlpha=clamp(q*5)*(1-q);c.translate(x,y);c.scale(1.3,1.3);c.fillStyle='#fff';c.beginPath();c.ellipse(-14,34,20,15,-.3,0,TAU);c.fill();dr(c,0,-40,9,74,'#fff');pol(c,[[0,-40],[44,-24],[44,0],[0,-18]],'#fff');c.restore();}}})],
 [K('avant10',1.7,-.2),cabine({v:0,col:COL,volant:0,persos:[DR({ex:'sourire'})],cam:[{z:1.02},{x:540,y:900,z:1.12}],hud:(c,t)=>tampon3(c,850,620,120,'oui',t-.3)})]],
 tags([['PROGRAMME GPS ET MUSIQUE','oui',.2,K('avant10',1.7,-.2)],['AVANT DE PARTIR','oui',K('avant10',1.7,-.05)]])),
// 11. message urgent : le passager répond
plans3([[0,support(eMsg,{vibre:1})],
 [K('demande',1.8,-.25),cabine({v:16,col:COL,yc:1640,persos:[t=>({who:'heros',x:760,u:255,haut:660,ex:'neutre',talk:t<1.1?1:0,turn:0}),t=>({who:'femme',x:300,u:250,haut:680,ex:'sourire',conduit:false,sens:-1,turn:.1,gaze:[.2,.9],tilt:.04,R:{to:[.45,.95],hand:'grip',ang:-1.95,...TEL(null,-.05)},L:{to:[-.1+.03*Math.sin(t*16),1.05],hand:'point',ang:-.7}})],cam:[{z:1},{x:500,y:940,z:1.1}]})]],
 tags([['UN MESSAGE URGENT ?','info',.3,K('demande',1.8,-.25)],['DEMANDE AU PASSAGER','oui',K('demande',1.8,-.1)]])),
// 12. aucun message ne vaut un accident
plans3([[0,gTel('routejour','',{ecran:eMsg,plus:(c,t)=>tampon3(c,790,700,150,'non',t-.45)})],
 [K('vaut',1.0,.15),poursuite({col:COL,monde:{temps:'soir'},etat:{feux:1},z:4.8})]],
 tags([['AUCUN MESSAGE','non',.1,K('vaut',1.0,-.1)],['NE VAUT UN ACCIDENT','non',K('vaut',1.0)]])),
// 13. fin
fin3('heros',{fond:'routejour',lum:'jour'},[['5 s sans regarder = 70 m à l’aveugle','alerte'],['Même le mains libres distrait','alerte'],['Mode conduite, téléphone rangé','oui'],['Messages : seulement à l’arrêt','oui']]),
];
