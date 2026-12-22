/* STYLE3 OUTILS3 */
['airbag','danger','doute','ignores'].forEach(w=>RED_W.add(w));
['désactiver','notices','vérifier','instructions'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour','quartier','garage','salon']);
const COL='vert';
const FE=(o={})=>({who:'femme',x:540,u:350,haut:575,...o});
const main=(c,x,y,a,type='grip')=>mainB3(c,x,y,a,430,type,P3.femme,{manche:P3.femme.top,L:900,cote:1});
const SCENES=[
// 1. accroche
plans3([[0,coupe3({cam:[{x:540,y:960,z:1},{x:600,y:960,z:1.1}]})],
 [2.0,coupe3({airbag:t=>clamp((t-.35)/.22)*2,cam:[{x:600,y:940,z:1.1},{x:600,y:940,z:1.16}]})]],
 (c,t)=>accroche3(c,t,['ton bébé voyageait','devant un airbag ?'])),
// 2. tu installes le siège à l'avant
plans3([[0,coupe3({pose:t=>-(1-eout(clamp((t-.15)/.6)))*620})],
 [K('passager',2.4,-.55),plan3({fond:'quartier',flou:6,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('femme',540,300,620,{ex:'sourire',turn:-.1,gaze:[0,.6],tilt:.04,R:{to:[.62,1.28],hand:'grip',ang:-2.7},L:{to:[-.62,1.28],hand:'grip',ang:-.44},apres:(c,R)=>{const [x,y]=R.cou;coque3(c,x-10,y+1.32*R.u,.78,{});}})]})]],
 tags([['SIÈGE DOS À LA ROUTE','info',.25,K('passager',2.4,-.55)],['SUR LE SIÈGE PASSAGER AVANT','alerte',K('passager',2.4,-.4)]])),
// 3. airbag actif : danger
plans3([[0,planche3({},(c,t)=>{temoin3(c,540,860,1.5,clamp((t-.25)/.15),0);})],
 [K('danger',2.5,-.45),coupe3({airbag:t=>clamp((t-.3)/.22)*2,cam:[{x:560,y:960,z:1},{x:620,y:940,z:1.12}],hud:(c,t)=>tampon3(c,800,1290,130,'non',t-.75)})]],
 tags([['UN AIRBAG FRONTAL ACTIF','alerte',.2,K('danger',2.5,-.45)],['DANGER GRAVE POUR L’ENFANT','non',K('danger',2.5,-.3)]])),
// 4. désactiver avant d'installer
plans3([[0,planche3({cam:[{z:1},{x:540,y:940,z:1.08}]},(c,t)=>contact3(c,540,1000,1.05,ease(clamp((t-.8)/.5))))],
 [K('avant4',1.75,-.15),coupe3({pose:t=>-(1-eout(clamp((t-.25)/.6)))*620,plus:(f,t)=>temoin3(f,1010,1010,.42,1),hud:(c,t)=>tampon3(c,800,1290,120,'oui',t-1.1)})]],
 tags([['DÉSACTIVE L’AIRBAG','oui',.3,K('avant4',1.75,-.15)],['AVANT D’INSTALLER LE SIÈGE','oui',K('avant4',1.75)]])),
// 5. les deux notices
plans3([[0,gros({fond:'salon',flou:12,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>{const k=eout(clamp((t-.1)/.4)),q=eout(clamp((t-1.3)/.4));notice3(c,540,700-(1-k)*700,1.35,()=>{c.save();c.translate(-150,40);autoAv3(c,0,50,84,'vert',{});c.restore();});notice3(c,540,1210+(1-q)*900,1.35,()=>coque3(c,-150,10,.42,{}));})]],
 tags([['LIS LES DEUX NOTICES','oui',.3]])),
// 6. un doute : faire vérifier
plans3([[0,plan3({fond:'quartier',flou:9,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('femme',540,380,600,{ex:'doute',turn:.15,gaze:[.4,.5],tilt:.06,R:leve(t,.1,{to:[.72,.55],hand:'open',ang:-1.2})})]})],
 [K('verifier',.4,.45),plan3({fond:'garage',flou:5,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('meca',330,250,700,{ex:'ferme',turn:.4,gaze:[.6,.7],R:{to:[.9,1.15],hand:'open',ang:-.2}}),t=>PE('femme',830,240,720,{ex:'neutre',turn:-.4,gaze:[-.6,.6]})],devant:(c,t)=>{peint3(c,f=>{dr(f,220,1330,680,40,'#8a5a3a',10);dr(f,260,1370,36,700,'#6b4430');dr(f,820,1370,36,700,'#6b4430');coque3(f,570,1140,.8,{bebe:false});},{...LUM3.jour,rk:.3},420);},hud:(c,t)=>tampon3(c,560,720,110,'oui',t-.7)})]],
 tags([['UN DOUTE ?','info',.15,K('verifier',.4,.45)],['FAIS VÉRIFIER LE MONTAGE','oui',K('verifier',.4,.6)]])),
// 7. ne pars pas si tu ignores
plans3([[0,cabine({v:0,col:COL,volant:0,persos:[t=>FE({ex:'doute',turn:.2,gaze:[.6,.3]})],cam:[{z:1.02},{x:540,y:880,z:1.12}]})],
 [K('lance',.36,.75),planche3({cam:[{z:1},{z:1.06}]},(c,t)=>{const p=new Path2D();p.arc(540,900,190,0,TAU);forme(c,p,'#2b3348','#141925',16);c.save();c.translate(540,900);c.rotate(-.7);dr(c,-30,-140,60,150,'#d6dde8',18);const r=new Path2D();r.roundRect(-92,0,184,250,60);forme(c,r,'#39435c','#0f1420',14);c.fillStyle='#8fa0bd';c.beginPath();c.arc(0,180,26,0,TAU);c.fill();c.restore();ex3p(c,800,640,140,t-.3);})],
 [K('ignores',2.2,-.2),coupe3({airbag:0,hud:(c,t)=>{const k=ressort((t-.25)/.4);if(t<.25)return;c.save();c.translate(850,480);c.scale(k,k);c.shadowColor='rgba(8,4,24,.4)';c.shadowBlur=24;c.fillStyle='#ff9a2e';c.beginPath();c.arc(0,0,112,0,TAU);c.fill();c.restore();c.save();c.translate(850,486);c.scale(k,k);c.fillStyle='#fff';c.font='900 160px M';c.textAlign='center';c.textBaseline='middle';c.fillText('?',0,6);c.restore();}})]],
 tags([['TU N’ES PAS SÛR ?','alerte',.1,K('lance',.36,.75)],['NE PARS PAS','non',K('lance',.36,.9)]])),
// 8. respecter les instructions
plans3([[0,planche3({},(c,t)=>temoin3(c,540,860,1.5,1,1))],
 [K('retenue',1.45,-.3),gros({fond:'quartier',flou:14,lum:'jour',cam:[{z:1},{z:1.08}]},(c,t)=>harnais3(c,540,930,1.35,1))],
 [K('conformement',2.9,-.2),gros({fond:'salon',flou:12,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>notice3(c,540,920,1.55,()=>coque3(c,-150,10,.42,{})))]],
 tags([['RESPECTE LES INSTRUCTIONS','oui',K('retenue',1.45,-.3)]])),
// 9. plutôt à l'arrière
plans3([[0,profil({sol:1210,ech:215,v:0,glissiere:false,d:(c,t,Y,E)=>{autoPr3(c,540,Y+60,E,COL,{});},hud:(c,t)=>{const k=ressort((t-.35)/.4);if(t<.35)return;c.save();c.translate(400,600);c.scale(k,k);c.fillStyle='#fff';c.shadowColor='rgba(8,4,24,.4)';c.shadowBlur=24;c.beginPath();c.arc(0,0,150,0,TAU);c.fill();pol(c,[[-44,134],[44,134],[4,206]],'#fff');c.shadowColor='transparent';coque3(c,0,10,.4,{});c.restore();}})],
 [K('installe',1.2,-.1),coupe3({arriere:1,pose:t=>-(1-eout(clamp((t-.1)/.6)))*620,hud:(c,t)=>tampon3(c,780,1290,120,'oui',t-1.1)})]],
 tags([['QUAND C’EST POSSIBLE','info',.15,K('installe',1.2,-.1)],['LE SIÈGE À L’ARRIÈRE','oui',K('installe',1.2)]])),
// 10. vérifier le témoin
plans3([[0,cabine({v:0,col:COL,volant:0,persos:[t=>FE({ex:'neutre',turn:.25,gaze:[.6,.6],tilt:.04})],cam:[{z:1.02},{x:540,y:880,z:1.12}]})],
 [K('verifie10',1.2,-.2),planche3({cam:[{z:1},{x:540,y:900,z:1.12}],marque:'oui',mx:830,my:640,tm:1.9},(c,t)=>{temoin3(c,540,860,1.4,.75+.25*Math.sin(TNOW*4),1);const q=ease(clamp((t-.6)/.4));if(q>0)main(c,640+(1-q)*260,1130+(1-q)*360,-2.0,'point');})]],
 tags([['AVANT CHAQUE TRAJET','info',.15,K('verifie10',1.2,-.2)],['VÉRIFIE LE TÉMOIN AIRBAG','oui',K('verifie10',1.2,-.05)]])),
// 11. réactiver pour un adulte
plans3([[0,planche3({cam:[{z:1},{x:540,y:940,z:1.08}]},(c,t)=>contact3(c,540,1000,1.05,1-ease(clamp((t-.45)/.5))))],
 [K('adulte',1.65,-.15),cabine({v:0,col:COL,yc:1640,persos:[t=>({who:'femme',x:760,u:255,haut:660,ex:'sourire',turn:-.3,gaze:[-.5,0]}),t=>({who:'ami',x:300,u:255,haut:650,ex:'sourire',conduit:false,sens:-1,turn:.2})],cam:[{z:1},{x:500,y:940,z:1.09}],hud:(c,t)=>{const k=ressort((t-.4)/.4);if(t>.4){c.save();c.translate(300,470);c.scale(k,k);temoin3(c,0,0,.62,1,0);c.restore();}}})]],
 tags([['UN ADULTE REPREND LA PLACE ?','info',K('adulte',1.65,-.15),K('adulte',1.65,1.0)],['RÉACTIVE L’AIRBAG','oui',.15,K('adulte',1.65,-.15)]])),
// 12. le harnais, sans jeu
plans3([[0,gros({fond:'quartier',flou:14,lum:'jour',cam:[{z:1},{x:540,y:940,z:1.1}]},(c,t)=>{const k=ease(clamp((t-.9)/.7));harnais3(c,540,930,1.35,k);})],
 [K('jeu',2.5,-.1),gros({fond:'quartier',flou:14,lum:'jour',cam:[{x:540,y:940,z:1.2},{x:540,y:960,z:1.28}],hud:(c,t)=>tampon3(c,850,640,120,'oui',t-.3)},(c,t)=>harnais3(c,540,930,1.35,1))],
 [K('court',3.6,-.55),profil({sol:1210,ech:190,v:7,ville:1,glissiere:false,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,COL,{rot:ROT(7)})})]],
 tags([['ATTACHE BIEN LE HARNAIS','oui',.2,K('jeu',2.5,-.4)],['SANS JEU, MÊME POUR UN COURT TRAJET','oui',K('jeu',2.5,-.25)]])),
// 13. fin
fin3('femme',{fond:'quartier',lum:'jour'},[['Dos à la route + airbag actif : danger','alerte'],['Désactive l’airbag avant','oui'],['Lis les deux notices','oui'],['Un doute : fais vérifier, ne pars pas','oui']]),
];
