/* STYLE3 OUTILS3 */
['collés','tirer','brutalement','chaleur','brûler'].forEach(w=>RED_W.add(w));['trempage','tiède','vaisselle','avis','070'].forEach(w=>GREEN_W.add(w));
fonds3(['garage','cuisine','salon','cabinet']);
const GG=(fond,dessin,o={})=>gros({fond,flou:9,lum:'jour',cam:[{z:1},{z:1.06}],...o},dessin);
const TELO=(who)=>({R:{to:[.46,-.3],hand:'grip',ang:-1.85,av:.4,objet:(c,p,an,u)=>tel3(c,p[0]-.03*u,p[1]-.05*u,.95*u,.1,()=>{})},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3[who],1);}});
// >>> ajouts
["œil", "paupières", "force", "acétone", "dissolvant"].forEach(w=>RED_W.add(w));["médical"].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,GG('garage',(c,t)=>{mainColle3(c,470,1150,1.25,'heros');colle3(c,880,1240,.95,.12);})],
 [2.3,plan3({fond:'garage',flou:6,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('heros',540,310,690,{ex:'choc',gaze:[.5,.3],R:{to:[.62,.2],hand:'paume',ang:-1.6}})]})]],
 (c,t)=>accroche3(c,t,['tes doigts restaient collés','par une colle instantanée ?'])),
// 2. bricolage ; réflexe de tirer
plans3([[0,GG('garage',(c,t)=>{dr(c,-100,1400,1300,700,'#a56e44');dr(c,-100,1400,1300,34,'#c98d5e');nichoir3(c,380,1408,1.25);const y=880+20*Math.sin(TNOW*2);colle3(c,740,y,1.05,-2.3);c.fillStyle='rgba(236,248,255,.95)';const q=(TNOW*.9)%1;c.beginPath();c.ellipse(548,1035+q*120,14,20,0,0,TAU);c.fill();})],
 [K('doigts2',1.5,-.15),GG('garage',(c,t)=>mainColle3(c,540,1150,1.35,'heros'))],
 [K('tirer',4.174,-.35),GG('garage',(c,t)=>{const k=.5+.5*Math.sin(TNOW*9);mainColle3(c,540,1150,1.35,'heros',{k,rouge:.8,dessus:c=>{fleche3(c,[[-190,-240],[-250,-240],[-330-20*k,-240]],ROUGE3,24,1);fleche3(c,[[90,-300],[150,-300],[230+20*k,-300]],ROUGE3,24,1);}});tampon3(c,870,620,115,'non',t-.9);})]],
 tags([['DEUX DOIGTS COLLÉS','info',K('doigts2',1.5,-.1),K('tirer',4.174,-.35)],['LE RÉFLEXE : TIRER','alerte',K('tirer',4.174,-.3)]])),
// 3. trempage eau tiède savonneuse
plans3([[0,GG('garage',(c,t)=>{mainColle3(c,540,1150,1.35,'heros',{k:.3+.3*Math.sin(TNOW*9),rouge:.7});tampon3(c,850,620,130,'non',t-.6);})],
 [K('centre3',2.0,-.1),GG('cuisine',(c,t)=>{savon3(c,820,980,1.35);bassine3(c,400,1240,1.25,TNOW,null);thermo3(c,170,820,.62,.55);})],
 [K('trempage',3.685,.7),GG('cuisine',(c,t)=>{const q=ease(clamp(t/.8));bassine3(c,540,1180,1.75,TNOW,c=>{c.save();c.rotate(Math.PI);mainColle3(c,0,lerp(420,150,q),.62,'heros',{colle:clamp(1-(t-1.4)/1.8)});c.restore();});c.save();c.fillStyle='rgba(126,214,236,.62)';c.beginPath();c.ellipse(540,1235,330,86,0,0,TAU);c.fill();c.restore();for(let i=0;i<16;i++){const r=mulberry(i+3),k=(TNOW*.25+r())%1;c.save();c.globalAlpha=Math.sin(k*Math.PI)*.9;c.strokeStyle='#fff';c.lineWidth=5;c.fillStyle='rgba(200,235,255,.5)';c.beginPath();c.arc(250+r()*580,1120-k*330,14+r()*26,0,TAU);c.fill();c.stroke();c.restore();}tampon3(c,870,600,110,'oui',t-1.6);})]],
 tags([['NE LES ÉCARTE PAS BRUTALEMENT','non',.25,K('centre3',2.0,-.1)]])),
// 4. demander un avis
plans3([[0,plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('heros',540,300,690,{ex:'inquiet',...TELO('heros')})]})],
 [K('decoller4',3.0,-.2),plan3({fond:'cabinet',flou:3,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>PE('medecin',540,300,690,{ex:'neutre',...TELO('medecin')})],hud:(c,t)=>tampon3(c,220,620,105,'oui',t-.7)})]],
 tags([['ÇA NE SE DÉCOLLE PAS ?','alerte',.25]])),
// 5. les résidus partent seuls
plans3([[0,GG('cuisine',(c,t)=>{mainColle3(c,540,1150,1.35,'heros',{colle:0,dessus:c=>{for(let i=0;i<9;i++){const r=mulberry(i+8),q=clamp((t-.9-i*.18)/1.4);c.save();c.globalAlpha=(1-q)*.95;c.translate(-70+r()*70+q*(r()-.5)*160,-330+r()*230+q*q*300);c.rotate(r()*3+q*3);c.fillStyle='#eef8ff';c.strokeStyle='#7fb0cc';c.lineWidth=5;c.beginPath();c.ellipse(0,0,20+r()*12,12+r()*6,0,0,TAU);c.fill();c.stroke();c.restore();}}});})],
 [K('jours5',3.6,-1.1),GG('cuisine',(c,t)=>{calend3(c,540,960,1.5,t);tampon3(c,850,600,105,'oui',t-.8);})]],
 tags([['PAS DE PANIQUE','oui',.25]])),
// 6. colle + coton = chaleur
plans3([[0,GG('garage',(c,t)=>{const q=ease(clamp((t-.4)/.8));colle3(c,lerp(260,330,q),940,1.1,.15);coton3(c,lerp(840,760,q),980,1.15,0);c.save();c.strokeStyle='#ff9a2e';c.lineWidth=26;c.lineCap='round';const k=clamp((t-1)/.3);c.globalAlpha=k;c.beginPath();c.moveTo(545-40*k,960);c.lineTo(545+40*k,960);c.moveTo(545,960-40*k);c.lineTo(545,960+40*k);c.stroke();c.restore();})],
 [K('coton',3.36,.2),GG('garage',(c,t)=>coton3(c,540,980,1.9,clamp(t/1.0)))],
 [K('chaleur',4.8,.3),GG('garage',(c,t)=>{mainColle3(c,540,1150,1.35,'heros',{colle:.6,rouge:1});tampon3(c,850,620,115,'non',t-.6);})]],
 tags([['ATTENTION','alerte',.25]])),
// 7. antipoisons
plans3([[0,plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('heros',540,300,690,{ex:'inquiet',gaze:[.5,.3],R:{to:[.62,.2],hand:'paume',ang:-1.6}})]})],
 [K('contacte7',1.9,-.15),gTel('salon','070 245 245',{lum:'jour'})]],
 tags([['EXPOSITION INQUIÉTANTE ?','alerte',.3,K('070',3.83,-.1)],['070 245 245','oui',K('070',3.83,-.05)]])),
// >>> ajouts
// colle dans l'œil
plans3([[0,GG('salon',(c,t)=>{const T=P3.heros;dr(c,-300,-300,1800,2600,c3(T.skin));oeil3(c,540,960,1.35,'heros',{rouge:clamp(t/.8),ferme:t>1.6?.5+.5*Math.abs(Math.sin(TNOW*2.4)):0});},{flou:18})],
 [K('b1',2.9,-.25),plan3({fond:'salon',flou:6,lum:'jour',cam:[{z:1.1},{z:1.16}],persos:[t=>PE('heros',540,320,690,{ex:'mal',R:{to:[.34,-.42],hand:'rest',ang:-2.25,av:.15},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'rest',P3.heros,1);}})],hud:(c,t)=>tampon3(c,850,620,115,'non',t-.3)})],
 [K('b2',3.6,-.1),plan3({fond:'cabinet',flou:3,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>PE('medecin',540,300,690,{ex:'neutre',...TELO('medecin')})],hud:(c,t)=>tampon3(c,220,620,105,'oui',t-.6)})]],
 tags([['LA COLLE TOUCHE L’ŒIL','alerte',.25,K('b1',2.9,-.25)],['NE FORCE PAS','non',K('b1',2.9,-.15),K('b2',3.6,-.1)],['DEMANDE VITE UN AVIS MÉDICAL','oui',K('b2',3.6,0)]])),
// ni acétone ni dissolvant près du visage
plans3([[0,GG('salon',(c,t)=>{const E=(k)=>c=>{c.strokeStyle='#e8373d';c.lineWidth=12;c.beginPath();c.moveTo(0,-52);c.lineTo(66,62);c.lineTo(-66,62);c.closePath();c.stroke();dr(c,-7,-14,14,42,'#16203a',5);dr(c,-7,38,14,14,'#16203a',5);};flacon3(c,320,1010,1.55,{col:'#7fc4e8',trait:'#2d6f94',etiq:E()});flacon3(c,770,1010,1.55,{col:'#f29ac0',trait:'#a03c6c',etiq:E()});tampon3(c,540,700,125,'non',t-.6);})],
 [K('b3',2.0,-.2),plan3({fond:'salon',flou:6,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('heros',470,310,690,{ex:'peur',gaze:[.8,.3],turn:-.15})],devant:(c,t)=>peint3(c,f=>flacon3(f,890,1010,.95,{col:'#7fc4e8',trait:'#2d6f94',a:-.25,etiq:()=>{}}),LUM3.jour,400),hud:(c,t)=>tampon3(c,860,640,110,'non',t-.35)})]],
 tags([['NI ACÉTONE NI DISSOLVANT','non',.25]])),
// <<< ajouts
// 8. fin
fin3('heros',{fond:'cuisine',lum:'jour'},[['Ne tire pas sur les doigts collés','non'],['Trempe dans l’eau tiède savonneuse','oui'],['Pas décollé : demande un avis','oui'],['Colle + coton : risque de brûlure','alerte']]),
];
