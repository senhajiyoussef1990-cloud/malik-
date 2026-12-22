/* STYLE3 OUTILS3 */
['inquiétant','prétend','bancaires'].forEach(w=>RED_W.add(w));['BE-Alert','1789','gratuite','officiels','commune','adresses'].forEach(w=>GREEN_W.add(w));
fonds3(['salon','cuisine','quartier','jardin']);
const AMI=(o={})=>PE('ami',540,310,690,o),FAUX=ecranSMS('',{lien:1}),VRAI=(o={})=>ecranSMS('BE-Alert',{trait:'#1fb45c',...o});
// >>> ajouts
["doute", "lien", "rappelle", "transfère"].forEach(w=>RED_W.add(w));[].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,gEcran('salon',FAUX)],[2.2,plan3({fond:'salon',flou:7,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>AMI({ex:'doute',gaze:[.1,.6],R:{to:[.3,.62],hand:'grip',ang:-2.2,objet:(c,p,an,u)=>tel3(c,p[0]-.12*u,p[1]-.16*u,1.15*u,-.12,FAUX)},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.ami,1);}})]})]],
 (c,t)=>accroche3(c,t,['tu recevais une fausse','alerte d’urgence ?'])),
// 2. message inquiétant ; vraie alerte ?
plans3([[0,gEcran('salon',FAUX,{plus:(c,t)=>tampon3(c,850,560,0.01,'non',-1)})],
 [K('comment2',4.0,-.15),plan3({fond:'salon',flou:9,lum:'jour',cam:[{z:1},{z:1.05}],hud:(c,t)=>{const k=eout(clamp(t/.5));tel3(c,300-(1-k)*500,960,900,-.05,FAUX);tel3(c,780+(1-k)*500,960,900,.05,VRAI());c.save();c.translate(540,960);c.scale(k,k);c.fillStyle='#ff9a2e';c.beginPath();c.arc(0,0,96+4*Math.sin(TNOW*6),0,TAU);c.fill();c.strokeStyle='#fff';c.lineWidth=12;c.stroke();c.fillStyle='#fff';c.font='900 130px M';c.textAlign='center';c.textBaseline='middle';c.fillText('?',0,6);c.restore();}})]],
 tags([['UN MESSAGE INQUIÉTANT','alerte',.4,K('comment2',4.0,-.15)],['EST-CE UNE VRAIE ALERTE ?','info',K('comment2',4.0,-.1)]])),
// 3. commence par BE-Alert ; numéros
plans3([[0,gEcran('salon',VRAI(),{plus:(c,t)=>{const k=clamp((t-Kv('nom',2.73,-.3))/.3);if(k>0){c.save();c.globalAlpha=k;c.strokeStyle=VERT3;c.lineWidth=14;c.beginPath();c.ellipse(532,722,212+5*Math.sin(TNOW*6),72,-.05,0,TAU);c.stroke();c.restore();}}})],
 [K('numeros3',3.9,-.1),plan3({fond:'salon',flou:9,lum:'jour',cam:[{z:1},{z:1.05}],hud:(c,t)=>{const a=eout(clamp(t/.45)),b=eout(clamp((t-Kv('1789',5.57,1.0)+Kv('numeros3',3.9,-.1))/.45));tel3(c,lerp(540,295,b),960+(1-a)*500,920,-.04,VRAI({num:'1789'}));if(b>0)tel3(c,785+(1-b)*600,960,920,.04,VRAI({num:'0477 77 77 55'}));}})]],
 tags([['UNE VRAIE ALERTE','oui',.3,K('1789',5.57,-.15)],['1789 · 0477 77 77 55','oui',K('1789',5.57,-.1)]])),
// 4. gratuite ; jamais de données bancaires
plans3([[0,plan3({fond:'cuisine',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>AMI({ex:'neutre',gaze:[.1,.6],R:{to:[.3,.62],hand:'grip',ang:-2.2,objet:(c,p,an,u)=>tel3(c,p[0]-.12*u,p[1]-.16*u,1.15*u,-.12,VRAI())},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.ami,1);}})],hud:(c,t)=>tampon3(c,860,620,105,'oui',t-1.1)})],
 [K('elle4',2.3,-.1),gros({fond:'cuisine',flou:9,lum:'jour',cam:[{z:1},{z:1.07}],marque:'non',mx:850,my:640,tm:1.7},(c,t)=>carteB3(c,540,940,1.25,-.09+.02*Math.sin(TNOW*2)))]],
 tags([['UNE ALERTE AUTHENTIQUE','info',.3]])),
// 5. canaux de la commune
plans3([[0,plan3({fond:'quartier',flou:4,lum:'jour',cam:[{x:540,y:1000,z:1.0},{x:540,y:960,z:1.08}],derriere:c=>mairie3(c,540,1420,1.12)})],
 [K('obtenir5',3.6,-.2),plan3({fond:'salon',flou:8,lum:'jour',cam:[{z:1},{z:1.06}],hud:(c,t)=>{radio3(c,330,1240,1.15);tel3(c,760,1010+(1-eout(clamp(t/.4)))*300,880,.07,ecranAlerte('#2f8fe0'));tampon3(c,330,640,100,'oui',t-1.6);}})]],
 tags([['VÉRIFIE AUSSI','oui',.3]])),
// 6. enregistrer plusieurs adresses
plans3([[0,gEcran('salon',ecranAdr(K('adresses',2.87,-.5)))],
 [K('recevoir6',5.4,-.3),plan3({fond:'jardin',flou:4,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('ainee',250,225,770,{ex:'sourire'}),t=>PE('ami',545,250,720,{ex:'sourire'}),t=>PE('enfant',835,175,950,{ex:'sourire'})],hud:(c,t)=>tampon3(c,890,610,95,'oui',t-1.0)})]],
 tags([['INSCRIS-TOI AVANT','oui',.3]])),
// >>> ajouts
// ni lien, ni rappel
plans3([[0,plan3({fond:'salon',flou:7,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>AMI({ex:'doute',gaze:[.1,.6],R:{to:[.3,.62],hand:'grip',ang:-2.2,objet:(c,p,an,u)=>tel3(c,p[0]-.12*u,p[1]-.16*u,1.15*u,-.12,FAUX)},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.ami,1);}})]})],
 [K('b1',1.2,-.15),gEcran('salon',FAUX,{plus:(c,t)=>{peint3(c,f=>mainB3(f,730,1240+(1-eout(clamp(t/.4)))*500,-2.1,430,'point',P3.ami,{manche:P3.ami.top,L:900,cote:1}),LUM3.jour,420);tampon3(c,850,560,120,'non',t-.5);}})],
 [K('b2',2.7,-.1),gEcran('salon',ecranInconnu,{plus:(c,t)=>tampon3(c,850,560,120,'non',t-.5)})]],
 tags([['SI TU AS UN DOUTE','alerte',.25,K('b1',1.2,-.15)],['NE CLIQUE SUR AUCUN LIEN','non',K('b1',1.2,-.05),K('b2',2.7,-.1)],['NE RAPPELLE PAS LE NUMÉRO','non',K('b2',2.7,0)]])),
// ne pas transférer
plans3([[0,plan3({fond:'salon',flou:9,lum:'jour',cam:[{z:1},{z:1.06}],hud:(c,t)=>{for(const [i,x,y] of [[0,170,760],[1,910,760],[2,540,560]]){c.save();c.fillStyle='#fff';c.beginPath();c.arc(x,y,96,0,TAU);c.fill();picto3(c,'amis',x,y-4,52,'#2f8fe0');c.restore();const q=(TNOW*.6+i*.33)%1,sx=540,sy=980;c.save();c.globalAlpha=Math.sin(q*Math.PI);const X=lerp(sx,x,q*.8),Y=lerp(sy,y,q*.8);const p=new Path2D();p.roundRect(X-50,Y-36,100,72,14);c.fillStyle='#ffd35c';c.fill(p);c.strokeStyle='#9a5c08';c.lineWidth=7;c.stroke(p);c.beginPath();c.moveTo(X-44,Y-28);c.lineTo(X,Y+8);c.lineTo(X+44,Y-28);c.stroke();c.restore();}tel3(c,540,1080,880,0,FAUX);tampon3(c,540,960,150,'non',t-.7);}})]],
 tags([['NE TRANSFÈRE PAS LE MESSAGE','non',.25]])),
// <<< ajouts
// 7. fin
fin3('ami',{fond:'salon',lum:'jour'},[['Vraie alerte : commence par « BE-Alert »','oui'],['Numéros : 1789 et 0477 77 77 55','oui'],['Gratuite, jamais de données bancaires','non'],['Vérifie sur les canaux de ta commune','oui']]),
];
