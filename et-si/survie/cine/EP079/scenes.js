/* STYLE3 OUTILS3 */
['malade','intoxication','confonds'].forEach(w=>RED_W.add(w));['médecin','antipoisons','espèces','quantité','symptômes','070','112'].forEach(w=>GREEN_W.add(w));
fonds3(['foret','cuisine','salon','cabinet']);
const TABLE=(dessin)=>(c,t)=>peint3(c,f=>{dr(f,-100,1330,1300,1000,'#a56e44');dr(f,-100,1330,1300,34,'#c98d5e');if(dessin)dessin(f,t);},LUM3.jour,400);
const MALADE=(o={})=>PE('ami',540,310,690,{ex:'mal',R:{to:[.24,1.2],hand:'rest',ang:-2.9},L:{to:[-.24,1.32],hand:'rest',ang:-.24},...o});
const TELO=(who)=>({R:{to:[.46,-.3],hand:'grip',ang:-1.85,av:.4,objet:(c,p,an,u)=>tel3(c,p[0]-.03*u,p[1]-.05*u,.95*u,.1,()=>{})},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3[who],1);}});
const CARTE=(L,o={})=>gros({fond:'salon',flou:9,lum:'jour',cam:[{z:1},{z:1.05}],...o},(c,t)=>{L.forEach(([x,y,t0,f],i)=>{const k=eout(clamp((t-V3(t0))/.4));if(k<=0)return;ob3(c,x,y,k,0,()=>{const p=new Path2D();p.arc(0,0,200,0,TAU);c.save();c.shadowColor='rgba(40,20,10,.35)';c.shadowBlur=36;c.shadowOffsetY=14;c.fillStyle='#fffdf6';c.fill(p);c.restore();c.strokeStyle='#e6d3b4';c.lineWidth=10;c.stroke(p);f(c,t);});});});
// >>> ajouts
[].forEach(w=>RED_W.add(w));["garde", "restes"].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,gros({fond:'cuisine',flou:8,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>{TABLE()(c,t);assiette3(c,540,1330,1.35);})],
 [2.2,plan3({fond:'cuisine',flou:6,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>MALADE({u:300})]})]],
 (c,t)=>accroche3(c,t,['ton repas de champignons','sauvages te rendait malade ?'])),
// 2. cueillette, repas, malade
plans3([[0,plan3({fond:'foret',flou:2,lum:'jour',cam:[{x:540,y:1000,z:1.0},{x:540,y:980,z:1.07}],devant:c=>panier3(c,540,1400,1.15)})],
 [K('famille2',2.0,-.25),plan3({fond:'cuisine',flou:4,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>PE('femme',255,235,700,{ex:'sourire',gaze:[.4,.4]}),t=>PE('ami',825,235,700,{ex:'sourire',gaze:[-.4,.4]}),t=>PE('enfant',540,170,920,{ex:'sourire'})],devant:TABLE((f)=>{for(const X of [230,540,850])assiette3(f,X,1390,.42);})})],
 [K('tard2',3.75,-.2),plan3({fond:'salon',flou:4,lum:'chaud',cam:[{z:1},{z:1.06}],persos:[t=>MALADE()]})]],
 tags([['APRÈS UNE CUEILLETTE','info',.3,K('tard2',3.75,-.2)],['QUELQU’UN SE SENT MALADE','alerte',K('malade',5.115,-.5)]])),
// 3. médecin ou antipoisons
plans3([[0,plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('femme',540,300,690,{ex:'inquiet',...TELO('femme')})]})],
 [K('medecin',3.508,-.3),plan3({fond:'cabinet',flou:3,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>PE('docteure',540,300,690,{ex:'neutre',...TELO('docteure')})]})],
 [K('antipoisons',4.404,-.15),gTel('salon','070 245 245',{lum:'jour'})]],
 tags([['CONTACTE IMMÉDIATEMENT','oui',K('contacte3',2.3,-.1)]])),
// 4. renseignements utiles
CARTE([[300,760,K('especes',2.037,-.2),c=>{for(const [x,k,a,col] of [[-70,.95,-.12,'#c98a5a'],[70,.8,.14,'#d8b25a'],[0,1.15,0,'#b9705a']])champi3(c,x,100,k,a,col);}],[780,760,K('quantite',3.3,-.2),c=>{ob3(c,0,40,.5,0,()=>assiette3(c,0,0,1));}],[540,1190,K('endroit4',4.6,-.2),c=>{for(const [x,y,r] of [[-90,30,62],[90,34,66],[-10,-30,80]])boule3(c,x,y,r);dr(c,-24,40,28,80,'#7a4a2c');const b=Math.abs(Math.sin(TNOW*4))*12;picto3(c,'lieu',62,-60-b,62,'#e8373d');}]]),
// 5. symptômes, temps écoulé, convives
plans3([[0,plan3({fond:'salon',flou:4,lum:'chaud',cam:[{z:1},{z:1.06}],persos:[t=>MALADE()]})],
 [K('temps5',1.6,-.15),gros({fond:'salon',flou:9,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{assiette3(c,540,1320,.95,0);const k=ease(clamp(t/1.6));c.save();c.translate(540,840);c.fillStyle='rgba(40,20,10,.25)';c.beginPath();c.arc(8,16,240,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(0,0,236,0,TAU);c.fill();c.strokeStyle='#ff9a2e';c.lineWidth=22;c.stroke();c.fillStyle='rgba(255,154,46,.28)';c.beginPath();c.moveTo(0,0);c.arc(0,0,200,-Math.PI/2,-Math.PI/2+k*TAU*.42);c.fill();c.fillStyle='#16203a';for(let i=0;i<12;i++){c.save();c.rotate(i*TAU/12);c.fillRect(-5,-206,10,i%3?22:40);c.restore();}c.strokeStyle='#16203a';c.lineCap='round';c.lineWidth=18;c.save();c.rotate(k*TAU*.42);c.beginPath();c.moveTo(0,10);c.lineTo(0,-118);c.stroke();c.restore();c.lineWidth=11;c.save();c.rotate(k*TAU*5);c.beginPath();c.moveTo(0,10);c.lineTo(0,-172);c.stroke();c.restore();c.fillStyle='#ff9a2e';c.beginPath();c.arc(0,0,17,0,TAU);c.fill();c.restore();})],
 [K('convives',4.208,-.55),plan3({fond:'cuisine',flou:5,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>PE('femme',300,250,740,{ex:t>1?'mal':'inquiet',R:{to:[.24,1.2],hand:'rest',ang:-2.9}}),t=>PE('ami',780,250,740,{ex:'inquiet',gaze:[-.7,0],turn:-.2})]})]],
 tags([['INDIQUE AUSSI','info',.25]])),
// 6. numéros
plans3([[0,gTel('salon','070 245 245',{lum:'jour'})],[K('danger6',6.3,-.3),gTel('cabinet','112',{lum:'jour'})]],
 tags([['EN BELGIQUE','info',.3,K('070',2.44,-.1)],['070 245 245','oui',K('070',2.44,-.05),K('danger6',6.3,-.3)]])),
// 7. pas un guide de reconnaissance
plans3([[0,gros({fond:'foret',flou:7,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{champi3(c,400,1180,2.4,-.05,'#c98a5a');loupe3(c,430,1000,190);})],
 [K('montage7',3.7,-.25),plan3({fond:'foret',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('docteure',400,275,730,{ex:'ferme',R:{to:[.8,.35],hand:'open',ang:-1.35}})],devant:c=>panier3(c,800,1400,.72),hud:(c,t)=>tampon3(c,800,1130,120,'non',t-.8)})]],
 tags([['NE CONFONDS PAS','alerte',.3,K('montage7',3.7,-.25)],['CETTE VIDÉO N’EST PAS UN GUIDE DE RECONNAISSANCE','alerte',K('montage7',3.7,-.1)]])),
// >>> ajouts
// garder les restes
plans3([[0,gros({fond:'cuisine',flou:8,lum:'jour',cam:[{z:1},{z:1.07}],marque:'oui',mx:860,my:600,tm:1.7},(c,t)=>{TABLE()(c,t);const k=ease(clamp((t-.6)/.6));boiteH3(c,350,1220,1.0,c=>assiette3(c,0,90,.62),k);boiteH3(c,770,1240,.86,c=>{champi3(c,-110,100,.95,-.15,'#c98a5a');champi3(c,20,104,1.1,.05,'#b9705a');champi3(c,130,100,.8,.2,'#d8b25a');},ease(clamp((t-1.0)/.6)));})]],
 tags([['GARDE LES RESTES','oui',.25]])),
// <<< ajouts
// 8. fin
fin3('femme',{fond:'cuisine',lum:'jour'},[['Malade après des champignons : appelle','alerte'],['Centre Antipoisons : 070 245 245','oui'],['Espèces, quantité, lieu, symptômes','oui'],['Danger vital : 112','oui']]),
];
SCENES[3]=((p,T)=>(c,t,d)=>{p(c,t,d);T(c,t);})(SCENES[3],tags([['PRÉPARE CES INFOS','info',.25]]));
