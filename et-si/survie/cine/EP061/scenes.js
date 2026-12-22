/* STYLE3 OUTILS3 */
['chute','chaussée','carrosserie'].forEach(w=>RED_W.add(w));['blouson','gants','pantalon','chaussures','airbag','protectrices'].forEach(w=>GREEN_W.add(w));
fonds3(['garage','routejour','quartier','plage']);
const G=(dessin,o={})=>gros({fond:'garage',flou:12,lum:'jour',cam:[{z:1},{z:1.07}],...o},dessin);
const entre=(t,t0,y=900)=>(1-eout(clamp((t-t0)/.45)))*y;
const PM=(o)=>(c,t,Y,E)=>moto3(c,540,Y+50+2*Math.sin(t*23),E,{rot:ROT(o.v||12),...o});
const SCENES=[
// 1. accroche
plans3([[0,profil({sol:1190,ech:300,v:14,d:PM({pilote:'ete3',col:'rouge',casque:'blanc',v:14})})],
 [2.2,plan3({fond:'routejour',flou:12,lum:'jour',cam:[{x:540,y:960,z:1},{x:540,y:980,z:1.08}],persos:[t=>PE('ete3',540,330,690,{ex:'inquiet',gaze:[.2,.6],apres:casqF3('blanc')})]})]],
 (c,t)=>accroche3(c,t,['tu tombais à moto','sans protection ?'])),
// 2. aucune carrosserie
plans3([[0,profil({sol:1190,ech:215,v:0,glissiere:false,d:(c,t,Y,E)=>{const x=lerp(1500,540,eout(clamp(t/.7)));autoPr3(c,x,Y+50,E,'gris',{});if(t>.75){c.save();c.globalAlpha=clamp((t-.75)/.3)*(.6+.4*Math.sin(TNOW*6));c.strokeStyle='#4ade80';c.lineWidth=16;c.beginPath();c.ellipse(x,Y-.55*E,2.3*E,1.05*E,0,Math.PI*1.04,Math.PI*1.96);c.stroke();c.restore();}}})],
 [K('carrosserie',1.5,-.15),profil({sol:1190,ech:300,v:12,d:PM({pilote:'ete3',col:'rouge',casque:'blanc'})})],
 [K('chaussee',3.57,-.75),profil({sol:1000,ech:560,v:14,cam:[{x:540,y:900,z:1},{x:540,y:1000,z:1.1}],d:(c,t,Y,E)=>{moto3(c,540,Y+110,E,{pilote:'ete3',col:'rouge',casque:'blanc',rot:ROT(14)});const k=ease(clamp((t-.3)/.4));fleche3(c,[[800,Y-250],[800,Y-150],[800,Y-40],[800,Y+80]],ROUGE3,24,k);}})]],
 tags([['AUCUNE CARROSSERIE','alerte',K('carrosserie',1.5,-.15),K('chaussee',3.57,-.75)],['TON CORPS FACE À LA CHAUSSÉE','alerte',K('chaussee',3.57,-.6)]])),
// 3. la chute ; les vêtements font barrière
plans3([[0,poursuite({col:'gris',z:40,monde:t=>({v:12,objets:[{x:.6*Math.sin(t*5),z:()=>4.6,d:(c,x,y,s)=>motoAr3(c,x,y,s,{pilote:'ete3',casque:'blanc',incl:.34*Math.sin(t*5)*clamp(t*1.5),stop:1})}]})})],
 [K('vetements',1.25,-.1),G((c,t)=>blouson3(c,540,860+entre(t,.05),1.35),{})],
 [K('barriere',2.87,-.35),G((c,t)=>{dr(c,-200,1230,1500,900,'#646c7c');for(let i=0;i<26;i++){const r=mulberry(i+3);dr(c,r()*1300-100,1250+r()*300,18,9,'rgba(255,255,255,.16)',4);}const k=ressort((t-.1)/.45);if(t>.1)bouclier3(c,540,820,1.25*k);blouson3(c,540,810,.92);},{})]],
 tags([['EN CAS DE CHUTE','alerte',.3,K('vetements',1.25,-.1)],['DES VÊTEMENTS ADAPTÉS','oui',K('vetements',1.25,.05)]])),
// 4. blouson et gants
plans3([[0,G((c,t)=>blouson3(c,540,880+entre(t,.1),1.45,{prot:t>.9}),{})],
 [K('gants',2.06,-.2),G((c,t)=>gants3(c,540,880+entre(t,.05),1.5),{})]],
 tags([['UN BLOUSON DE PROTECTION','oui',K('blouson',.7,-.3),K('gants',2.06,-.2)],['DES GANTS ADAPTÉS','oui',K('gants',2.06,-.05)]])),
// 5. pantalon
plans3([[0,G((c,t)=>pantalon3(c,540,880+entre(t,.15),1.4,{prot:t<1.9?false:undefined}),{})],
 [K('proteger',2.6,-.2),profil({sol:1190,ech:300,v:10,d:PM({pilote:'motard',col:'rouge',v:10})})]],
 tags([['UN PANTALON CONÇU POUR LA MOTO','oui',K('pantalon',1.3,-.3)]])),
// 6. chaussures
plans3([[0,G((c,t)=>{botte3(c,330,880+entre(t,.05),1.15,0,1);botte3(c,740,940+entre(t,.2),1.15);},{})],
 [K('completent',1.7,-.1),debout('garage',[t=>PE('motard',540,250,560,{ex:'sourire',R:{to:[.62,1.2],hand:'rest',ang:-2.9},L:{to:[-.62,1.2],hand:'rest',ang:-.24}})],{cam:[{x:540,y:1100,z:1.1},{x:540,y:940,z:1.02}]})]],
 tags([['DES CHAUSSURES PROTECTRICES','oui',.25]])),
// 7. airbag moto
plans3([[0,G((c,t)=>{const e=ease(clamp((t-.3)/.4));blouson3(c,lerp(540,330,e),760,.95,{dos:1});c.save();c.globalAlpha=1;airbagM3(c,760,1040+entre(t,1.0),.95,0);c.restore();},{})],
 [K('airbag',2.58,-.25),G((c,t)=>{airbagM3(c,540,900,1.5,clamp((t-.55)/.18)*(1+.12*Math.exp(-(t-.75)*6)*Math.sin((t-.75)*26)*(t>.75)));},{cam:[{z:1},{z:1.05}]})],
 [K('motocyclistes',3.75,-.2),debout('garage',[t=>PE('motard',540,330,620,{ex:'sourire',apres:(c,R)=>{airbagM3(c,R.cou[0],R.cou[1]+.86*R.u,.0031*R.u,0);casqF3('rouge')(c,R);}})])]],
 tags([['PROTECTIONS SUPPLÉMENTAIRES','oui',.3,K('airbag',2.58,-.25)],['COMME UN AIRBAG MOTO','oui',K('airbag',2.58,-.1)]])),
// 8. équipements certifiés
plans3([[0,G((c,t)=>{blouson3(c,430,860,1.2);const k=eout(clamp((t-.6)/.45));if(k>0)certif3(c,810,900-(1-k)*900,1.1,t-1.15);},{})],
 [K('pratique',2.3,-.1),profil({sol:1190,ech:300,v:12,d:PM({pilote:'motard',col:'rouge'})})]],
 tags([['CHOISIS DES ÉQUIPEMENTS CERTIFIÉS','oui',.4]])),
// 9. protections : coudes, épaules, dos, genoux
plans3([[0,G((c,t)=>blouson3(c,540,880,1.5,{prot:t>V3(K('xcoudes',1.93,-.1))}),{cam:[{z:1},{z:1.05}]})],
 [K('dos',3.0,-.15),G((c,t)=>blouson3(c,540,880,1.5,{prot:1,dos:1}),{})],
 [K('genoux',3.75,-.25),G((c,t)=>pantalon3(c,540,880,1.45),{cam:[{x:540,y:960,z:1.05},{x:540,y:980,z:1.15}]})]],
 tags([['AVEC DES PROTECTIONS','oui',K('xcoudes',1.93,-1.0)]])),
// 10. trop grand
plans3([[0,G((c,t)=>{const b=Math.sin(t*4);blouson3(c,540+22*b,890+10*Math.abs(b),1.62,{a:.05*b});c.save();c.setLineDash([26,20]);c.strokeStyle='#ffd35a';c.lineWidth=15;c.lineJoin='round';c.translate(540,890);c.scale(1.02,1.02);c.stroke(P2('M-60 -226 C-130 -214 -154 -180 -154 -140 L-138 236 L138 236 L154 -140 C154 -180 130 -214 60 -226 Z'));c.restore();},{})],
 [K('lors',2.0,-.1),G((c,t)=>{const q=ease(clamp((t-.3)/.5));blouson3(c,540+60*q,890-40*q,1.62,{a:.16*q});c.save();c.setLineDash([26,20]);c.strokeStyle='#ffd35a';c.lineWidth=15;c.lineJoin='round';c.translate(540,890);c.stroke(P2('M-60 -226 C-130 -214 -154 -180 -154 -140 L-138 236 L138 236 L154 -140 C154 -180 130 -214 60 -226 Z'));c.restore();},{hud:(c,t)=>tampon3(c,850,560,120,'non',t-.8)})]],
 tags([['UN ÉQUIPEMENT TROP GRAND','alerte',.25,K('proteger10',3.2,-.4)],['IL PROTÈGE MOINS BIEN','alerte',K('proteger10',3.2,-.25)]])),
// 11. le passager aussi
plans3([[0,profil({sol:1190,ech:300,v:12,d:PM({pilote:'motard',passager:'motarde',col:'rouge',casqueP:'blanc'})})],
 [K('niveau',1.6,-.2),debout('quartier',[t=>PE('motard',310,265,660,{ex:'sourire',turn:.15,apres:casqF3('rouge')}),t=>PE('motarde',780,258,680,{ex:'sourire',turn:-.15,apres:casqF3('blanc')})],{hud:(c,t)=>{tampon3(c,310,540,84,'oui',t-.4);tampon3(c,780,540,84,'oui',t-.65);}})]],
 tags([['TON PASSAGER AUSSI','oui',.2,K('niveau',1.6,-.2)],['MÊME NIVEAU DE PROTECTION','oui',K('niveau',1.6,-.05)]])),
// 12. même par forte chaleur
plans3([[0,gros({fond:'routejour',flou:12,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>{c.save();c.translate(330,700);c.rotate(t*.3);c.fillStyle='#ffc21a';for(let i=0;i<12;i++){c.rotate(TAU/12);pol(c,[[-30,-190],[30,-190],[0,-270]],'#ffc21a');}c.beginPath();c.arc(0,0,165,0,TAU);c.fill();c.restore();thermo3(c,780,880,1.35,lerp(.5,.95,ease(clamp(t/1))));})],
 [K('roule',1.35,-.2),profil({sol:1190,ech:300,v:12,d:PM({pilote:'ete3',col:'rouge',casque:'blanc'}),hud:(c,t)=>tampon3(c,850,560,130,'non',t-V3(K('tee',2.4,-1.35)))})],
 [K('short',3.0,.35),profil({sol:1190,ech:300,v:12,d:PM({pilote:'motard',col:'rouge',casque:'blanc'}),hud:(c,t)=>tampon3(c,850,560,120,'oui',t-.2)})]],
 tags([['MÊME PAR FORTE CHALEUR','alerte',.2,K('roule',1.35,-.2)],['PAS DE TEE-SHIRT NI DE SHORT','non',K('roule',1.35,-.05)]])),
// 13. fin
fin3('motard',{fond:'garage',lum:'jour'},[['Pas de carrosserie pour te protéger','alerte'],['Blouson et gants de moto','oui'],['Pantalon et chaussures de protection','oui'],['Pense à l’airbag pour motard','oui']]),
];
