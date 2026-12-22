/* STYLE3 */
['alcool','bu','altérer','pression'].forEach(w=>RED_W.add(w));
['organise','boira','sobre','retour','préparation','taxi','transports','dormir','calmement'].forEach(w=>GREEN_W.add(w));
excCouleur('Ne monte pas','monte');excCouleur('ne boira pas','boira','#fff');
fonds3(['bar','rue','taxi','salon','canape','fete','horloge','biere','cafe','douche','balcon','route','bus']);
const OR='255,205,130',BL='150,170,255',RO='255,130,190';
const balance=(T,v=2.4,a=.35)=>Math.sin(T*v)*a;
// objets tenus
const CLES=(a=.35,s=.72)=>({objetApres:(c,p,an,u)=>cles3(c,p[0]+.02*u,p[1]-.02*u,u*s,balance(TNOW,2.6,a))});
const ecranTaxi=c=>{c.fillStyle='#dfe9f2';c.fillRect(-.2,-.4,.4,.8);c.strokeStyle='#fff';c.lineWidth=.035;for(const q of [-.2,-.05,.1]){c.beginPath();c.moveTo(-.2,q);c.lineTo(.2,q+.07);c.stroke();c.beginPath();c.moveTo(q,-.4);c.lineTo(q+.06,.4);c.stroke();}c.fillStyle='#f5b81f';c.beginPath();c.arc(.02,-.06,.045,0,TAU);c.fill();c.fillStyle='#1fb45c';c.beginPath();c.roundRect(-.12,.17,.24,.08,.04);c.fill();};
const TEL=(e,a)=>({objet:(c,p,an,u)=>tel3(c,p[0]+Math.cos(an)*.1*u,p[1]+Math.sin(an)*.1*u,u*.92,a??an+1.57,e)});
// personnages : raccourcis de pose (x, taille, haut du crâne)
const HE=(x,u,haut,o={})=>({who:'heros',x,u,haut,...o}),AM=(x,u,haut,o={})=>({who:'ami',ex:'ivre',x,u,haut,tilt:Math.sin(TNOW*1.3)*.07,lean:Math.sin(TNOW*1.1)*.035,...o}),FE=(x,u,haut,o={})=>({who:'femme',x,u,haut,...o});
const vers=(a,b,k)=>({...b,hand:k>.45?b.hand:'rest',mix:{de:a,k}});
const REPR=[.7,1.88,1.5],REPL=[-.7,1.88,1.64];
const leve=(t,t0,b,g=false,dur=.55)=>{const q=clamp((t-t0)/dur);return vers(g?REPL:REPR,b,q*q*(3-2*q));};
// gros plan d'un objet peint : lent travelling, marque éventuelle
const insert=(fond,o={})=>plan3({fond,cam:o.cam||[{z:1.04},{z:1.16}],par:1,vig:.3,bokeh:o.bokeh,devant:o.devant,hud:(c,t,d)=>{if(o.marque)tampon3(c,o.mx||800,o.my||760,150,o.marque,t-(o.tm??.25));if(o.hud)o.hud(c,t,d);},fz:o.fz,fx:o.fx,fy:o.fy,fond2:null});
const tags=L=>(c,t)=>L.forEach(([s,k,y,t0,t1])=>{if(t1==null||t<t1)etiq3(c,s,k,y,t-t0);});
const vapeur=(x,y,s)=>(c,t)=>{c.save();c.globalCompositeOperation='screen';c.filter='blur(14px)';c.lineCap='round';for(let i=0;i<4;i++){c.strokeStyle=`rgba(255,240,230,${.16-.02*i})`;c.lineWidth=34*s;c.beginPath();for(let k=0;k<=14;k++){const q=k/14,yy=y-q*420*s,xx=x+(i-1.5)*46*s+Math.sin(q*5+TNOW*1.7+i*1.6)*42*q*s;k?c.lineTo(xx,yy):c.moveTo(xx,yy);}c.stroke();}c.restore();};
const SCENES=[
// 1. accroche
plans3([[0,plan3({fond:'bar',flou:9,voile:'rgba(24,10,44,.36)',bokeh:OR,cam:[{z:1},{x:600,y:1000,z:1.08}],persos:[(t)=>HE(280,262,775,{turn:.55,ex:mixEx('sourire','inquiet',seg(t,.5,.9)),lean:-.03,L:{to:[-.7,1.88],hand:'rest',ang:1.64}}),(t)=>AM(785,268,750,{turn:-.45,ex:'ivre',talk:1,L:{to:[-1.0,.62+.05*Math.sin(TNOW*3)],hand:'grip',ang:-1.9,...CLES(.5)}})]})],
 [1.94,plan3({fond:'bar',flou:14,voile:'rgba(24,10,44,.36)',bokeh:OR,cam:[{z:1.02},{x:560,y:1000,z:1.1}],persos:[(t)=>HE(560,500,790,{turn:.35,ex:'inquiet',gaze:[.7,-.1],tilt:-.04})]})]],
 (c,t)=>accroche3(c,t,['ton conducteur','avait bu ?'])),
// 2. la soirée se termine
plans3([[0,plan3({fond:'bar',bokeh:OR,cam:[{x:540,y:940,z:1.0},{x:540,y:1010,z:1.12}],persos:[(t)=>HE(lerp(330,360,clamp(t/2)),188,790,{turn:.7,walk:t*.95,ex:'sourire'}),(t)=>AM(lerp(650,690,clamp(t/2)),192,775,{turn:.6,walk:t*.95+.4,ex:'rire',lean:.05+.05*Math.sin(t*5)})]})],
 [1.68,plan3({fond:'rue',flou:7,bokeh:OR,cam:[{z:1},{x:560,y:980,z:1.08}],persos:[(t)=>AM(480,390,605,{turn:-.35,talk:1,gaze:[-.5,0],R:leve(t,.05,{to:[1.0,.3],hand:'grip',ang:-1.35,...CLES(.6,.62)})})]})],
 [3.48,insert('biere',{bokeh:OR})]],
 tags([['IL PROPOSE DE TE RAMENER','info',322,1.79,3.48],['MAIS IL A CONSOMMÉ DE L’ALCOOL','alerte',322,3.70]])),
// 3. réflexes et coordination
plans3([[0,insert('biere',{bokeh:OR,cam:[{x:600,y:900,z:1.25},{x:560,y:940,z:1.12}]})],
 [2.18,(c,t,d)=>{const a=Math.sin(t*2.6)*26;plan3({fond:'route',par:1,cam:[{z:1.12},{z:1.3}],vig:.5})(c,t,d);c.save();c.globalAlpha=.5;c.translate(a,8*Math.sin(t*3.3));plan3({fond:'route',par:1,cam:[{z:1.14},{z:1.34}],vig:0})(c,t,d);c.restore();}],
 [3.43,plan3({fond:'rue',flou:7,bokeh:OR,cam:[{z:1},{z:1.05}],persos:[(t)=>{const f=clamp((t-.35)/.45);return AM(480,370,600,{turn:.1,ex:t<.45?'ivre':mixEx('ivre','choc',seg(t,.45,.6)),gaze:[.2,t>.4?1:0],R:{to:[.98,t<.35?.4:.5],hand:t<.35?'grip':'open',ang:-1.2,...(t<.35?CLES(.6,.62):{})},L:t>.5?leve(t,.5,{to:[-.35,1.15],hand:'open',ang:-.5},true,.45):undefined,apres:(c,R)=>{if(t>=.35){const y=t-.35;cles3(c,R.R.main[0]-10-40*y,R.R.main[1]+1700*y*y,236,y*5);}}});}]})]],
 tags([['MÊME EN PETITE QUANTITÉ','alerte',322,0.00,2.18],['RÉFLEXES ET COORDINATION ALTÉRÉS','alerte',322,2.34]])),
// 4. ne monte pas, organise un autre retour
plans3([[0,plan3({fond:'rue',flou:5,bokeh:OR,cam:[{z:1},{x:500,y:980,z:1.1}],persos:[(t)=>AM(845,285,690,{turn:-.6,R:{to:[.7,1.88],hand:'rest',ang:1.5},L:{to:[-.95,.4],hand:'grip',ang:-1.8,...CLES(.5)}}),(t)=>HE(270,310,650,{turn:.45,ex:'ferme',R:leve(t,.35,{to:[.85,.55],hand:'paume',ang:-1.5}),tilt:Math.sin(clamp((t-.5)/1.1)*Math.PI*4)*.05})]})],
 [1.88,plan3({fond:'taxi',flou:6,bokeh:OR,cam:[{z:1},{x:540,y:1010,z:1.1}],persos:[(t)=>HE(500,385,610,{turn:.25,ex:'sourire',gaze:[.3,.7],tilt:.05,R:{to:[.42,1.0],hand:'grip',ang:-1.75,...TEL(ecranTaxi,.12)}})]})]],
 tags([['NE MONTE PAS DANS SA VOITURE','non',322,0.32,1.88],['ORGANISE UN AUTRE RETOUR','oui',322,2.05]])),
// 5. prévois avant la soirée
plans3([[0,plan3({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{z:1.07}],persos:[(t)=>HE(540,380,600,{turn:-.2,ex:mixEx('neutre','sourire',seg(t,.4,.8)),gaze:[-.2,.7],tilt:-.04,L:{to:[-.4,1.0],hand:'grip',ang:-1.4,...TEL(ecranTaxi,-.12)}})],lumi:'jour'})],
 [1.17,plan3({fond:'salon',flou:9,lum:'jour',cam:[{x:520,y:960,z:1},{x:540,y:980,z:1.1}],persos:[(t)=>FE(540,395,590,{turn:.2,ex:'sourire',tilt:.03*Math.sin(t*4),R:leve(t,.1,{to:[.72,.88],hand:'pouce',ang:-.1}),L:leve(t,.95,{to:[-.75,.72],hand:'grip',ang:-1.75,...(t>1.2?CLES(.4,.6):{})},true)})]})]],
 tags([['AVANT LA SOIRÉE','info',322,0.00,1.17],['PRÉVOIS QUI NE BOIRA PAS','oui',322,1.34]])),
// 6. si tu as bu toi-même
plans3([[0,plan3({fond:'fete',flou:7,lum:'fete',bokeh:RO,cam:[{z:1},{z:1.08}],persos:[(t)=>HE(490,395,600,{turn:.2,ex:{...EX3.ivre,curve:lerp(.6,-.3,seg(t,.6,1.1))},tilt:Math.sin(t*2.2)*.06,gaze:[.2,.7],R:{to:[.92,.5],hand:'grip',ang:-1.3,...CLES(.4,.62)}})]})],
 [1.69,plan3({fond:'fete',flou:9,lum:'fete',bokeh:RO,cam:[{x:540,y:980,z:1.02},{x:540,y:1080,z:1.16}],persos:[(t)=>{const g=clamp((t-.55)/.3);return HE(215,330,620,{turn:.5,ex:{...EX3.ivre,rouge:1,curve:.4},R:{to:[lerp(.95,1.12,clamp(t/.5)),.95],hand:g<1?'grip':'open',ang:-.3}});},(t)=>{const g=clamp((t-.55)/.3);return FE(880,330,630,{turn:-.5,ex:'sourire',L:{to:[lerp(-.85,-.95,ease(clamp((t-.85)/.4))),lerp(1.0,.4,ease(clamp((t-.85)/.4)))],hand:g<.6?'open':'grip',ang:g<.6?-2.7:-2.2}});}],devant:(c,t,d,P)=>{const k=ease(clamp((t-.6)/.2)),a=P[0].R.main,b=P[1].L.main;cles3(c,lerp(a[0],b[0],k),lerp(a[1],b[1],k),205,balance(TNOW,3,.4));}})]],
 tags([['TU AS BU TOI-MÊME ?','info',322,0.00,1.69],['LAISSE LE VOLANT','oui',322,1.87]])),
// 7. la pression du groupe
plans3([[0,plan3({fond:'fete',flou:6,lum:'fete',bokeh:RO,cam:[{z:1},{z:1.07}],persos:[(t)=>AM(215,300,650,{turn:.6,ex:'rire',talk:1.1,R:{to:[1.05,.55+.12*Math.sin(t*7)],hand:'point',ang:-.2}}),(t)=>FE(870,300,665,{turn:-.6,ex:'rire',talk:.9,L:{to:[-1.0,.5+.12*Math.sin(t*6+1)],hand:'open',ang:-2.5}}),(t)=>HE(540,330,665,{turn:.3*Math.sin(t*4.5),ex:'inquiet',gaze:[Math.sin(t*4.5),0]})]})],
 [1.23,plan3({fond:'fete',flou:16,lum:'fete',bokeh:RO,cam:[{z:1},{x:540,y:930,z:1.1}],persos:[(t)=>HE(520,450,600,{turn:0,ex:'ferme',tilt:Math.sin(clamp((t-.3)/1.1)*Math.PI*4)*.06,R:leve(t,.15,{to:[.72,.45],hand:'paume',ang:-1.5})})]})]],
 tags([['LA PRESSION DU GROUPE','alerte',322,0.00,1.23],['C’EST TOI QUI DÉCIDES','oui',322,1.43]])),
// 8. le trajet retour se prépare
plans3([[0,plan3({fond:'salon',flou:9,lum:'jour',cam:[{x:540,y:960,z:1},{x:540,y:940,z:1.08}],devant:(c,t)=>{const y=(1-eout(clamp(t/.35)))*500;c.save();c.shadowColor='rgba(20,10,40,.45)';c.shadowBlur=50;c.shadowOffsetY=24;tel3(c,540,930+y,1330,-.05+.01*Math.sin(t*2),e=>{e.shadowColor='transparent';e.fillStyle='#fff';e.fillRect(-.2,-.4,.4,.8);e.fillStyle='#ff8a2a';e.fillRect(-.2,-.4,.4,.2);e.textAlign='left';e.textBaseline='middle';e.font='900 .037px M';e.save();e.scale(.001,.001);e.font='900 36px M';picto3(e,'lune',0,-262,34,'#fff');
   [['lieu',.25],['amis',.55],['voiture',.85],['maison',1.75]].forEach(([s,t0],i)=>{const yy=-140+i*92,on=clamp((t-t0)/.2),last=i===3;e.fillStyle=last&&on?'#dcf7e6':'#f1f2f7';e.beginPath();e.roundRect(-126,yy-36,252,72,18);e.fill();e.strokeStyle=on?'#1fb45c':'#b9bdcc';e.fillStyle=on?'#1fb45c':'#fff';e.lineWidth=5;e.beginPath();e.roundRect(-110,yy-19,38,38,10);e.fill();e.stroke();if(on){e.strokeStyle='#fff';coche3(e,-91,yy,19,6*on);}picto3(e,s,-28,yy,22,last?'#1fb45c':'#3b3568');e.fillStyle=last?'#8fdcae':'#c9cbdb';e.beginPath();e.roundRect(12,yy-8,[84,96,70,92][i],16,8);e.fill();});e.restore();});c.restore();}})]],
 tags([['LE TRAJET RETOUR SE PRÉPARE AUSSI','oui',322,1.79]])),
// 9. café, douche, air frais
plans3([[0,insert('cafe',{marque:'non',tm:.35,mx:790,my:640,devant:vapeur(540,900,1)})],
 [0.84,insert('douche',{marque:'non',tm:.25,mx:790,my:640})],
 [1.95,insert('balcon',{marque:'non',tm:.3,mx:790,my:640})],
 [3.10,plan3({fond:'balcon',flou:14,cam:[{z:1},{z:1.06}],persos:[(t)=>AM(540,385,600,{turn:0,ex:{...EX3.ivre,curve:-.35,ang:.6},R:leve(t,.05,{to:[1.0,.75],hand:'open',ang:-.6}),L:leve(t,.05,{to:[-1.0,.75],hand:'open',ang:-2.54},true)})]})]],
 tags([['LE CAFÉ','info',322,0.00,0.84],['LA DOUCHE FROIDE','info',322,0.92,1.95],['L’AIR FRAIS','info',322,2.04,3.10],['ÇA NE FAIT PAS BAISSER L’ALCOOL','alerte',322,3.19]])),
// 10. seul le temps
plans3([[0,plan3({fond:'horloge',flou:6,lum:'aube',cam:[{z:1},{z:1.08}],par:1,devant:(c,t,d)=>{const k=eout(clamp(t/.4)),R=300*k,x=540,y=860;c.save();c.shadowColor='rgba(16,10,40,.5)';c.shadowBlur=60;c.shadowOffsetY=26;c.fillStyle='#fff';c.beginPath();c.arc(x,y,R+26,0,TAU);c.fill();c.shadowColor='transparent';c.strokeStyle='#ff8a2a';c.lineWidth=26;c.beginPath();c.arc(x,y,R+13,0,TAU);c.stroke();if(k>.5){c.translate(x,y);const h=t*2.6+1.2;c.fillStyle='rgba(31,180,92,.2)';c.beginPath();c.moveTo(0,0);c.arc(0,0,R*.84,-Math.PI/2+1.2*TAU/12,-Math.PI/2+h*TAU/12);c.closePath();c.fill();c.strokeStyle='#2a2444';c.lineCap='round';for(let i=0;i<12;i++){c.lineWidth=i%3?8:15;c.beginPath();const a=i*TAU/12;c.moveTo(Math.sin(a)*R*.86,-Math.cos(a)*R*.86);c.lineTo(Math.sin(a)*R*(i%3?.79:.74),-Math.cos(a)*R*(i%3?.79:.74));c.stroke();}const aig=(a,l,w,col)=>{c.strokeStyle=col;c.lineWidth=w;c.beginPath();c.moveTo(-Math.sin(a)*R*.1,Math.cos(a)*R*.1);c.lineTo(Math.sin(a)*R*l,-Math.cos(a)*R*l);c.stroke();};aig(h*TAU/12,.46,24,'#2a2444');aig(h*TAU,.7,14,'#2a2444');c.fillStyle='#ff8a2a';c.beginPath();c.arc(0,0,20,0,TAU);c.fill();}c.restore();}})]],
 tags([['SEUL LE TEMPS ÉLIMINE L’ALCOOL','oui',322,0.44]])),
// 11. taxi, transports, dormir sur place
plans3([[0,plan3({fond:'taxi',flou:2,bokeh:OR,cam:[{z:1},{x:560,y:980,z:1.08}],persos:[(t)=>HE(330,250,760,{turn:.6,ex:'sourire',R:leve(t,.15,{to:[.85,-.55+.06*Math.sin(t*9)],hand:'paume',ang:-1.2},false,.85)})]})],
 [1.75,plan3({fond:'bus',flou:2,bokeh:OR,cam:[{z:1.02},{x:560,y:990,z:1.1}],persos:[(t)=>HE(300,240,790,{turn:.7,ex:'sourire',walk:t*1.1})]})],
 [2.80,plan3({fond:'canape',cam:[{x:540,y:960,z:1.02},{x:540,y:1040,z:1.14}],lum:'chaud',persos:[(t)=>AM(400,300,720,{turn:.35,ex:mixEx('rire','dort',seg(t,.7,1)),tilt:.1+.05*Math.sin(t*2),R:leve(t,.1,{to:[.5,.95],hand:'open',ang:-.8})}),(t)=>HE(800,300,700,{turn:-.5,ex:'sourire',L:leve(t,.2,{to:[-.95,.42],hand:'rest',ang:-3.0},true)})]})]],
 tags([['UN TAXI','oui',322,0.18,1.75],['LES TRANSPORTS','oui',322,1.86,2.80],['DORMIR SUR PLACE','oui',322,2.90]])),
// 12. récupérer ses clés
plans3([[0,plan3({fond:'rue',flou:5,bokeh:OR,cam:[{z:1},{x:620,y:960,z:1.08}],persos:[(t)=>HE(260,300,680,{turn:.55,ex:'inquiet'}),(t)=>AM(770,320,640,{turn:-.45,ex:{...EX3.ivre,ang:-.6,curve:-.5,brow:-.1},talk:1.2,L:{to:[-.8,.55+.08*Math.sin(t*6)],hand:'grip',ang:-1.9,...CLES(.7)}})]})],
 [2.16,plan3({fond:'rue',flou:12,bokeh:OR,cam:[{z:1},{x:560,y:980,z:1.08}],persos:[(t)=>HE(500,415,600,{turn:.35,ex:'sourire',talk:.7,R:leve(t,.1,{to:[.95,.95],hand:'open',ang:-.35})})]})],
 [3.47,plan3({fond:'rue',flou:9,bokeh:OR,cam:[{x:540,y:980,z:1.04},{x:540,y:1060,z:1.18}],persos:[(t)=>{const g=t>.35;return AM(872,330,640,{turn:-.5,ex:mixEx({...EX3.ivre,curve:-.2},{...EX3.ivre,curve:.7},seg(t,.4,.8)),L:{to:[lerp(-.95,-1.05,clamp(t/.3)),.95],hand:g?'open':'grip',ang:-2.8}});},(t)=>{const g=t>.35;return HE(212,330,625,{turn:.5,ex:'sourire',R:{to:[lerp(.95,.92,ease(clamp((t-.5)/.4))),lerp(1.0,.42,ease(clamp((t-.5)/.4)))],hand:g?'grip':'open',ang:g?-.9:-.35}});}],devant:(c,t,d,P)=>{const k=ease(clamp((t-.28)/.16)),a=P[0].L.main,b=P[1].R.main;cles3(c,lerp(a[0],b[0],k),lerp(a[1],b[1],k),205,balance(TNOW,3,.4));}})]],
 tags([['IL INSISTE POUR CONDUIRE ?','alerte',322,0.00,2.16],['RÉCUPÈRE SES CLÉS, CALMEMENT','oui',322,2.31]])),
// 13. fin
(c,t,d)=>{const tp=C('partage',4.97),ta=C('abonne',6.05);plan3({fond:'bar',flou:16,bokeh:OR,cam:[{z:1},{z:1.06}],persos:[(q)=>HE(540,lerp(330,385,ease(seg(q,tp-.4,tp))),lerp(1010,705,ease(seg(q,tp-.4,tp))),{turn:.12*Math.sin(q*.9),ex:'sourire',talk:q<8.2?.8:0,R:leve(q,tp,{to:[.98,.9],hand:'pouce',ang:-.2})})]})(c,t,d);
 const out=1-ease(seg(t,tp-.5,tp-.1));if(out>0){c.save();c.globalAlpha=out;c.textAlign='center';c.textBaseline='middle';c.font='900 74px M';c.fillStyle='#fff';c.shadowColor='rgba(8,4,24,.6)';c.shadowBlur=24;c.fillText('Tu sais quoi faire.',W/2,340);c.shadowColor='transparent';
  [['Il a bu : ne monte pas','non'],['Même un peu d’alcool altère les réflexes','non'],['Prévois un conducteur sobre','oui'],['Le retour se prépare avant la soirée','oui']].forEach(([s,k],i)=>{const a=ressort((t-.35-i*.2)/.45);if(t<.35+i*.2)return;const y=480+i*124;c.save();c.translate(W/2+(1-a)*120,y);c.fillStyle='#fff';c.beginPath();c.roundRect(-460,-52,920,104,30);c.fill();c.fillStyle=k==='oui'?VERT3:ROUGE3;c.beginPath();c.arc(-400,0,34,0,TAU);c.fill();c.strokeStyle='#fff';(k==='oui'?coche3:ex3)(c,-400,0,34,10);c.fillStyle=ENC3;c.textAlign='left';let fs=38;c.font=`800 ${fs}px M`;while(c.measureText(s).width>780&&fs>26){fs--;c.font=`800 ${fs}px M`;}c.fillText(s,-340,3);c.restore();});c.restore();}
 const bt=(s,y,q,plein)=>{if(q<=0)return;const k=ressort(q/.5),b=plein?1+.02*Math.sin(t*6):1;c.save();c.globalAlpha=clamp(q/.12);c.translate(W/2,y);c.scale((.7+.3*k)*b,(.7+.3*k)*b);c.font='900 54px M';const w=c.measureText(s).width+130;c.shadowColor='rgba(8,4,24,.5)';c.shadowBlur=30;c.shadowOffsetY=10;c.fillStyle=plein?ROUGE3:'#fff';c.beginPath();c.roundRect(-w/2,-62,w,124,62);c.fill();c.shadowColor='transparent';c.fillStyle=plein?'#fff':ENC3;c.textAlign='center';c.textBaseline='middle';c.fillText(s,0,3);c.restore();};
 bt('PARTAGE',330,t-tp,false);bt('ABONNE-TOI',480,t-ta,true);const fo=ease(seg(t,d-.9,d));if(fo>0){c.fillStyle=`rgba(10,6,24,${fo})`;c.fillRect(0,0,W,H);}},
];
