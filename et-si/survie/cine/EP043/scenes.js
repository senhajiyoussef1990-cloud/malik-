/* STYLE3 OUTILS3 */
['douleur','douleurs','épines','infection','généraux','rouge','cassées'].forEach(w=>RED_W.add(w));
['sors','pince','désinfecter','évaluation','chaussures','protection','médecin','consulte','vaccination'].forEach(w=>GREEN_W.add(w));
excCouleur('sans protection','protection');
fonds3(['rochers','fondrochers','plage','poste','cabinet','salon']);
const J='jour',BA=(x,u,haut,o={})=>PE('baigneuse',x,u,haut,o),DO=(x,u,haut,o={})=>PE('medecin',x,u,haut,o),COL=P3.baigneuse;
const DOUL={brow:.1,ang:.85,eye:.35,low:.5,curve:-.7,open:.35,wide:.2};
const pl=(o={})=>gPlante({col:COL,...o});
const nid=(c,t)=>{for(const [x,y,s] of [[250,1230,.85],[640,1330,1.15],[900,1180,.7]])oursin3(c,x,y,s,TNOW+x);};
const SCENES=[
// 1. accroche
plans3([[0,plan3({fond:'fondrochers',lum:J,cam:[{x:540,y:1000,z:1},{x:560,y:1080,z:1.2}],devant:(c,t)=>{nid(c,t);peint3(c,f=>pied3(f,560,lerp(620,1010,Math.pow(clamp(t/1.25),2)),1.35,COL),LUM3.jour,500);if(t>1.2)onde3(c,640,1060,t,1.6);}})],
 [1.75,plan3({fond:'rochers',flou:9,lum:J,cam:[{z:1.02},{x:540,y:1000,z:1.1}],persos:[(t)=>BA(540,430,770,{turn:.1,ex:t<.8?mixEx('choc',DOUL,seg(t,.3,.7)):DOUL,tilt:.06*Math.sin(t*6),R:leve(t,0,{to:[.95,.2],hand:'open',ang:-1.1},false,.35),L:leve(t,.05,{to:[-.95,.35],hand:'open',ang:-2.1},true,.35)})]})]],
 (c,t)=>accroche3(c,t,['tu marchais','sur un oursin ?'])),
// 2. pieds nus entre les rochers
plans3([[0,plan3({fond:'rochers',flou:1,lum:J,cam:[{x:540,y:980,z:1},{x:560,y:1000,z:1.08}],persos:[(t)=>BA(lerp(430,540,clamp(t/2)),255,770,{turn:.55,walk:t*.8,ex:'sourire',R:{to:[1.0,.75],hand:'open',ang:-.5},L:{to:[-1.0,.75],hand:'open',ang:-2.6}})],devant:(c)=>voileEau(c,TNOW,1610,.6)})],
 [K('douleur',2.0,-.25),plan3({fond:'fondrochers',lum:J,cam:[{x:560,y:1040,z:1.12},{x:580,y:1060,z:1.22}],devant:(c,t)=>{const h=t<.25?0:ease(clamp((t-.25)/.35))*250;nid(c,t);peint3(c,f=>pied3(f,560,1010-h,1.35,COL,{a:-h*.0008,rouge:clamp(t*3)}),LUM3.jour,500);onde3(c,640,1050-h,t,1.5);}})]],
 tags([['PIEDS NUS ENTRE LES ROCHERS','info',K('pieds',.6),K('douleur',2.0,-.25)],['UNE DOULEUR AIGUË','alerte',K('douleur',2.0)]])),
// 3. des épines dans la peau
plans3([[0,plan3({fond:'fondrochers',flou:6,lum:J,cam:[{z:1},{z:1.14}],devant:(c,t)=>oursin3(c,540,900,2.1,TNOW)})],
 [K('rester',1.6),pl({sur:(c,t)=>onde3(c,...PLT(10,-116),t,1.5)})]],
 tags([['DES ÉPINES DANS LA PEAU','alerte',K('rester',1.6)]])),
// 4. sortir de l'eau, examiner
plans3([[0,plan3({fond:'rochers',flou:2,lum:J,cam:[{z:1},{x:560,y:1000,z:1.09}],persos:[(t)=>BA(lerp(470,560,clamp(t/1.6)),250,770,{turn:.5,walk:t*.75,ex:'inquiet',lean:.05*Math.sin(t*9)})]})],
 [K('examiner',1.4),pl({fond:'plage',rouge:.6,sur:(c,t)=>loupe3(c,lerp(330,560,ease(clamp(t/.9))),lerp(900,650,ease(clamp(t/.9))),190)})]],
 tags([['SORS DE L’EAU','oui',K('sors',.2,.05),K('examiner',1.4)],['EXAMINE LA ZONE EN SÉCURITÉ','oui',K('examiner',1.4)]])),
// 5. bénin, mais risque d'infection
plans3([[0,plan3({fond:'plage',flou:9,lum:J,cam:[{z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>BA(540,410,640,{turn:.1,ex:mixEx('neutre','doute',seg(t,1.2,1.8)),gaze:[.2,.7]})]})],
 [K('elles',2.4),pl({pts:()=>[],sur:(c,t)=>{const q=.55+.45*Math.sin(t*5);const [x,y]=PLT(8,-116);c.fillStyle=rg(c,x,y,20,250,[[0,`rgba(226,40,30,${.55*q})`],[1,'rgba(226,40,30,0)']]);c.fillRect(x-260,y-260,520,520);for(let i=0;i<5;i++){const a=t*.8+i*TAU/5,X=x+Math.cos(a)*170,Y=y+Math.sin(a)*140;ob3(c,X,Y,.42,t+i,()=>{c.fillStyle='#8fd13f';c.strokeStyle='#3f7a16';c.lineWidth=12;for(let k=0;k<8;k++){c.beginPath();c.moveTo(0,0);c.lineTo(Math.cos(k*TAU/8)*92,Math.sin(k*TAU/8)*92);c.stroke();}c.beginPath();c.arc(0,0,62,0,TAU);c.fill();c.stroke();c.fillStyle='#fff';c.beginPath();c.arc(-20,-10,14,0,TAU);c.arc(20,-10,14,0,TAU);c.fill();c.fillStyle='#1a2a0c';c.beginPath();c.arc(-18,-8,7,0,TAU);c.arc(18,-8,7,0,TAU);c.fill();c.lineWidth=8;c.strokeStyle='#1a2a0c';c.beginPath();c.arc(0,30,16,3.5,5.9);c.stroke();});}}})]],
 tags([['GÉNÉRALEMENT BÉNIN','info',K('benignes',1.4),K('elles',2.4)],['MAIS RISQUE D’INFECTION','alerte',K('infection',3.6,-.6)]])),
// 6. retirer à la pince
plans3([[0,pl({rouge:.7,sur:(c,t)=>{const [x,y]=PLT(12,-92),q=ease(clamp((t-1.4)/.8)),X=x+Math.max(0,(1-clamp(t/.8)))*300,Y=y-46*2.05+20-q*170;if(q>0){c.strokeStyle='#2a1838';c.lineWidth=20;c.lineCap='round';c.beginPath();c.moveTo(X,Y);c.lineTo(X-10,Y+88);c.stroke();}pince3(c,X,Y,.6,1.05);mainB3(c,X+300,Y+205,-2.5,600,'grip',COL,{L:900});},pts:(t)=>t>1.4?PTS3.filter((p,i)=>i!==1):PTS3})]],
 tags([['ÉPINES ACCESSIBLES','info',.3,K('pince',3.0,-.25)],['RETIRE-LES À LA PINCE','oui',K('pince',3.0,-.2)]])),
// 7. désinfecter
plans3([[0,gros({fond:'plage',flou:14,lum:J,cam:[{z:1},{z:1.08}],my:0},(c,t)=>flacon3(c,540,900+(1-eout(clamp(t/.35)))*300,1.75))],
 [K('zone',1.6,-.25),pl({pts:()=>[],rouge:.45,sur:(c,t)=>{const [x,y]=PLT(5+18*Math.cos(t*5),-112+14*Math.sin(t*5));compresse3(c,x+30,y+10,.85,.3);mainB3(c,x+230,y+130,-2.5,600,'rest',COL,{L:900});}})]],
 tags([['ENSUITE, DÉSINFECTE','oui',K('desinfecter',1.0)]])),
// 8. symptômes généraux
plans3([[0,plan3({fond:'plage',flou:11,lum:J,voile:'rgba(70,20,40,.22)',cam:[{z:1},{x:540,y:1000,z:1.11}],persos:[(t)=>BA(540,415,640,{turn:0,ex:{...EX3.inquiet,eye:.62,rouge:.9},tilt:.1*Math.sin(t*2),lean:.035*Math.sin(t*2),R:leve(t,.15,{to:[.62,.2],hand:'open',ang:-2.0})})]})],
 [K('evaluation',2.2),plan3({fond:'cabinet',flou:4,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>DO(790,285,720,{turn:-.5,ex:'ferme',talk:1,L:leve(t,.2,{to:[-.95,.75],hand:'open',ang:-2.7},true)}),(t)=>BA(285,280,745,{turn:.5,ex:{...EX3.inquiet,eye:.7,rouge:.8}})]})]],
 tags([['ÇA SE GÉNÉRALISE ?','alerte',K('generaux',1.4,-.5),K('evaluation',2.2)],['ÉVALUATION MÉDICALE URGENTE','oui',K('evaluation',2.2,.1)]])),
// 9. chaussures adaptées
plans3([[0,gros({fond:'rochers',flou:10,lum:J,cam:[{z:1},{z:1.1}],marque:'oui',mx:800,my:620,tm:K('adaptees',2.0)},(c,t)=>{const y=(1-eout(clamp(t/.4)))*260;chausson3(c,440,880+y,1.35,'#2f9c92');chausson3(c,560,1090+y,1.5);})],
 [K('zones',3.6,-.2),plan3({fond:'rochers',flou:1,lum:J,cam:[{x:540,y:1000,z:1.02},{x:560,y:1040,z:1.12}],devant:(c,t)=>{peint3(c,f=>marcheEau(f,TNOW,540,1330,1.15,COL,{chausse:'#36b3a8'}),LUM3.jour,420);voileEau(c,TNOW,1180,.3);}})]],
 tags([['POUR TE PROTÉGER','info',.2,K('chaussures',1.6,-.2)],['DES CHAUSSURES ADAPTÉES','oui',K('chaussures',1.6)]])),
// 10. pas sans protection
plans3([[0,plan3({fond:'rochers',flou:1,lum:J,cam:[{x:540,y:1040,z:1.05},{x:560,y:1060,z:1.14}],devant:(c,t)=>{peint3(c,f=>marcheEau(f,TNOW,540,1330,1.15,COL),LUM3.jour,420);voileEau(c,TNOW,1180,.3);},hud:(c,t)=>tampon3(c,820,620,145,'non',t-C('sans10',1.2)+.1)})],
 [K('oursins',2.8,-.4),plan3({fond:'fondrochers',lum:J,cam:[{x:560,y:1100,z:1.1},{x:580,y:1140,z:1.24}],devant:nid})]],
 tags([['ZONES ROCHEUSES','info',.2,K('sans10',1.6)],['PAS SANS PROTECTION','non',K('sans10',1.6)]])),
// 11. épines profondes : un médecin
plans3([[0,pl({cam:[{x:540,y:760,z:1.15},{x:540,y:700,z:1.35}],pts:()=>PTS3.map(([a,b,d],i)=>[a,b,d]).slice(0,4),marque:'non',mx:810,my:560,tm:1.1,sur:(c,t)=>{const [x,y]=PLT(12,-92),j=Math.sin(t*22)*5;pince3(c,x+18+j,y-46+j,.6,1.05);mainB3(c,x+318+j,y+165+j,-2.5,600,'grip',COL,{L:900});}})],
 [K('medecin11',3.4,-.35),plan3({fond:'cabinet',flou:6,lum:J,cam:[{z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>DO(540,400,640,{turn:.05,ex:'sourire',talk:.9,R:leve(t,.15,{to:[.85,.8],hand:'open',ang:-.7})})]})]],
 tags([['ÉPINES PROFONDES OU CASSÉES ?','alerte',K('xprofondes',1.6,-.5),K('medecin11',3.4,-.35)],['LAISSE FAIRE UN MÉDECIN','oui',K('medecin11',3.4,-.2)]])),
// 12. ça s'aggrave
plans3([[0,plan3({fond:'salon',flou:8,lum:J,cam:[{z:1},{x:540,y:1000,z:1.1}],persos:[(t)=>BA(540,410,640,{who:'femme',turn:-.1,ex:mixEx('neutre','inquiet',seg(t,.4,1)),gaze:[-.2,.9]})]})],
 [K('xchaude',1.7,-.4),pl({fond:'salon',pts:()=>[],rouge:1,sur:(c,t)=>onde3(c,...PLT(8,-116),t,1.9)})],
 [K('consulte12',4.4,-.3),plan3({fond:'cabinet',flou:4,lum:J,cam:[{x:540,y:980,z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>DO(780,285,720,{turn:-.5,ex:'sourire',talk:1}),(t)=>BA(290,280,745,{who:'femme',turn:.5,ex:'neutre'})]})]],
 tags([['LES JOURS SUIVANTS','info',.2,K('xchaude',1.7,-.4)],['ÇA S’AGGRAVE ? CONSULTE','oui',K('xchaude',1.7,.3)]])),
// 13. tétanos
plans3([[0,gros({fond:'cabinet',flou:10,lum:J,cam:[{z:1},{z:1.08}]},(c,t)=>carnet3(c,540,880+(1-eout(clamp(t/.4)))*300,1.75,-.04,clamp((t-.3)/1.4)))],
 [K('xtetanos',2.3,-.5),plan3({fond:'cabinet',flou:5,lum:J,cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>DO(540,395,640,{turn:.1,ex:'sourire',R:{to:[.8,.6],hand:'grip',ang:-1.3,objet:(c,p,a,u)=>seringue3(c,p[0]+.02*u,p[1]-.12*u,u*.0021,2.9,.2)}})]})]],
 tags([['ET LE TÉTANOS ?','info',.2,K('vaccination',1.3,-.1)],['VÉRIFIE TA VACCINATION','oui',K('vaccination',1.3)]])),
// 14. fin
fin3('baigneuse',{fond:'plage',lum:J},[['Sors de l’eau, examine la zone','oui'],['Épines accessibles : pince à épiler','oui'],['Désinfecte, surveille l’infection','oui'],['Chaussures sur les rochers','oui']]),
];
