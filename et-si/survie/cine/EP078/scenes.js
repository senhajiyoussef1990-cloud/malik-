/* STYLE3 OUTILS3 */
['baies','bouche','toxicité','innocuité'].forEach(w=>RED_W.add(w));['retire','antipoisons','plante','photographies','070','112','étiquettes','surveille'].forEach(w=>GREEN_W.add(w));
fonds3(['jardin','salon']);
const J=(o={})=>plan3({fond:'jardin',lum:'jour',flou:2,cam:[{z:1},{z:1.06}],...o}),GP=(dessin,o={})=>gros({fond:'jardin',flou:8,lum:'jour',cam:[{z:1},{z:1.07}],...o},dessin);
const MAINA=(o)=>(c,R)=>{for(const [g,A] of [[1,'R'],[-1,'L']]){const h=R[A];if(h&&(o||'RL').includes(A))main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3[R.qui||'enfant'],g);}};
// >>> ajouts
["vomir"].forEach(w=>RED_W.add(w));["médical"].forEach(w=>GREEN_W.add(w));fonds3(["cabinet"]);
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,J({flou:1,derriere:c=>buissonB3(c,790,1330,.95),persos:[t=>PE('enfant',390,225,830,{ex:'sourire',gaze:[.7,.3],turn:.3,R:{to:[.85,.75],hand:'open',ang:-.4}})]})],
 [2.0,J({flou:6,persos:[t=>PE('femme',540,330,690,{ex:'peur',gaze:[-.4,.5]})]})]],
 (c,t)=>accroche3(c,t,['ton enfant avalait','des baies inconnues ?'])),
// 2. baies colorées ; à la bouche
plans3([[0,GP((c,t)=>buissonB3(c,540,1390,1.35))],
 [K('parent2',3.55,-.25),J({persos:[t=>PE('enfant',540,265,740,{ex:'neutre',gaze:[0,.2],R:leve(t,.35,{to:[.2,.06],hand:'grip',ang:-2.1,av:.4,objet:(c,p,an,u)=>{for(const [x,y] of [[-.12,-.02],[-.05,-.12]])baie3(c,p[0]+x*u,p[1]+y*u,.075*u);}},false,.6),apres:MAINA('R')})],hud:(c,t)=>tampon3(c,850,620,115,'non',t-1.5)})]],
 tags([['DE PETITES BAIES COLORÉES','info',.4,K('parent2',3.55,-.25)],['IL EN A MIS EN BOUCHE','alerte',K('bouche',5.29,-.7)]])),
// 3. retirer les restes ; antipoisons
plans3([[0,J({flou:3,cam:[{x:540,y:900,z:1.1},{x:540,y:880,z:1.18}],persos:[t=>PE('enfant',540,330,650,{ex:'inquiet',apres:(c,R)=>{const q=ease(clamp((t-.5)/.5)),r=ease(clamp((t-1.5)/.7)),X=R.cou[0]+.14*R.u,Y=R.cou[1]-.33*R.u;const x=lerp(1250,X,q)+r*230,y=lerp(1250,Y,q)+r*150;if(r>0)for(const [a,b] of [[-22,-6],[4,-22]])baie3(c,x+a,y+b,17);mainB3(c,x+46,y+44,-2.35,270,'grip',P3.femme,{manche:P3.femme.top,L:1100,cote:-1});}})]})],
 [K('contacte3',3.0,-.1),gTel('salon','070 245 245',{lum:'jour'})]],
 tags([['TOUT DE SUITE','oui',.25]])),
// 4. identifier la plante, photographier
plans3([[0,GP((c,t)=>{ob3(c,540,1000,1.25,.02*Math.sin(TNOW*1.6),()=>rameau3(c,0,0,1));})],
 [K('photographies',2.595,-.45),plan3({fond:'jardin',flou:9,lum:'jour',cam:[{z:1},{z:1.06}],hud:(c,t)=>{tel3(c,540,940+(1-eout(clamp(t/.4)))*400,1230,-.03,e=>ecranPhoto(f=>rameau3(f,0,-10,.4))(e,t));tampon3(c,850,560,105,'oui',t-2.2);}})]],
 tags([['IDENTIFIE-LA','oui',.3]])),
// 5. la toxicité varie ; l'apparence ne dit rien
plans3([[0,GP((c,t)=>{for(const [i,x,y,col] of [[0,270,800,'#e0304a'],[1,800,820,'#5a3fb0'],[2,540,1240,'#ffb020']]){const k=eout(clamp((t-i*.35)/.4));if(k<=0)continue;ob3(c,x,y,k*1.0,0,()=>{c.fillStyle='rgba(255,255,255,.93)';c.beginPath();c.arc(0,0,205,0,TAU);c.fill();c.strokeStyle='#d6dee8';c.lineWidth=9;c.stroke();c.save();c.beginPath();c.arc(0,0,196,0,TAU);c.clip();rameau3(c,-14,-20,.46,0,col);c.restore();});}})],
 [K('apparence',5.085,-2.0),J({flou:4,persos:[t=>PE('femme',540,320,690,{ex:'inquiet',gaze:[.3,.5],R:{to:[.42,.6],hand:'open',ang:-1.9,objet:(c,p,an,u)=>{for(const [x,y] of [[-.16,-.14],[-.02,-.18],[-.09,-.26]])baie3(c,p[0]+x*u,p[1]+y*u,.075*u);}}})],hud:(c,t)=>tampon3(c,850,620,120,'non',t-1.0)})]],
 tags([['LA TOXICITÉ VARIE','alerte',.2,K('apparence',5.085,-2.0)],['NE TE FIE PAS À L’ASPECT','non',K('apparence',5.085,-1.9)]])),
// 6. numéros belges
plans3([[0,gTel('salon','070 245 245',{lum:'jour'})],[K('danger6',5.6,-.3),gTel('jardin','112',{lum:'jour'})]],
 tags([['EN BELGIQUE','info',.3,K('070',1.52,-.1)],['070 245 245','oui',K('070',1.52,-.05),K('danger6',5.6,-.3)]])),
// 7. étiquettes et surveillance
plans3([[0,GP((c,t)=>{pot3(c,540,1400,2.1);etiqPl3(c,770,1010,1.15,.08);})],
 [K('surveille',3.6,-.3),J({persos:[t=>PE('enfant',340,205,870,{ex:'sourire',gaze:[.4,.2]}),t=>PE('femme',740,245,740,{ex:'sourire',gaze:[-.7,.4],turn:-.2})],hud:(c,t)=>tampon3(c,900,600,95,'oui',t-1.1)})]],
 tags([['POUR LA SUITE','info',.25]])),
// >>> ajouts
// ni vomir, ni boire sans avis
plans3([[0,J({flou:4,persos:[t=>PE('enfant',340,215,850,{ex:'mal',R:{to:[.24,1.1],hand:'rest',ang:-2.9},L:{to:[-.24,1.2],hand:'rest',ang:-.24}}),t=>PE('femme',760,245,730,{ex:'inquiet',gaze:[-.7,.5],turn:-.25})],hud:(c,t)=>tampon3(c,340,640,105,'non',t-.55)})],
 [K('b1',1.3,-.1),GP((c,t)=>verre3(c,540,1330,1.9,.75),{marque:'non',mx:820,my:640,tm:.4})],
 [K('b2',2.6,-.15),plan3({fond:'cabinet',flou:3,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>PE('docteure',540,300,690,{ex:'neutre',R:{to:[.46,-.3],hand:'grip',ang:-1.85,av:.4,objet:(c,p,an,u)=>tel3(c,p[0]-.03*u,p[1]-.05*u,.95*u,.1,()=>{})},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.docteure,1);}})],hud:(c,t)=>tampon3(c,220,620,105,'oui',t-.5)})]],
 tags([['NE LE FAIS PAS VOMIR','non',.2,K('b1',1.3,-.1)],['NE LUI DONNE RIEN À BOIRE','non',K('b1',1.3,0),K('b2',2.6,-.15)],['AVIS MÉDICAL','oui',K('b2',2.6,-.1)]])),
// <<< ajouts
// 8. fin
fin3('femme',{fond:'jardin',lum:'jour'},[['Retire les restes de sa bouche','oui'],['Centre Antipoisons : 070 245 245','oui'],['Photographie la plante','oui'],['L’aspect ne dit rien de la toxicité','alerte']]),
];
