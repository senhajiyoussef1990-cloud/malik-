/* STYLE3 OUTILS3 */
['accident','impact','violent','aspect'].forEach(w=>RED_W.add(w));
['remplacement','homologué','morphologie','ajustement','jugulaire','intégral','protection'].forEach(w=>GREEN_W.add(w));
fonds3(['garage','routejour','quartier','salon']);
const table=(f,y=1240)=>{dr(f,-200,y,1500,46,'#8a5a3a');dr(f,-200,y+46,1500,16,'#6b4430');dr(f,-200,y+62,1500,900,'#46597a');for(let i=0;i<5;i++)dr(f,-160+i*290,y+100,250,300,'#3a4b69',16);};
const EB=(dessin,o={})=>gros({fond:'garage',flou:8,lum:'jour',cam:[{z:1},{z:1.08}],...o},(c,t,d)=>{table(c);dessin(c,t,d);});
// casque tenu à deux mains devant soi
const TIENT=(col,o={})=>({R:{to:[.46,1.0],hand:'grip',ang:-2.5},L:{to:[-.46,1.0],hand:'grip',ang:-.64},apres:(c,R)=>{const [x,y]=R.cou;casque3(c,x+.02*R.u,y+1.02*R.u,.0023*R.u,{col,a:.08*Math.sin(TNOW*1.6),...o});for(const [g,A] of [[1,'R'],[-1,'L']]){const h=R[A];if(h)main3(c,h.W[0],h.W[1],h.ang,R.u*1.1,'grip',{...P3.motard,skin:P3.motard.gants,skinD:[26,28,38]},g);}}});
const MO=(o={})=>PE('motard',540,300,640,o);
const SCENES=[
// 1. accroche : le choc
plans3([[0,gros({fond:'routejour',flou:14,lum:'jour',cam:[{x:540,y:960,z:1},{x:540,y:1060,z:1.1}]},(c,t)=>{dr(c,-200,1330,1500,900,'#646c7c');const [y,a]=chute3(t,.25,1130,900,-.5,.35);c.fillStyle='rgba(10,12,24,.35)';c.beginPath();c.ellipse(540,1345,lerp(120,290,clamp(y/1130)),26,0,0,TAU);c.fill();casque3(c,540,y,1.15,{a,fele:clamp((t-.68)/.2)});impact3(c,540,1330,420,t-.66);})],
 [2.2,debout('garage',[t=>PE('motard',540,350,720,{ex:'inquiet',tilt:.06,gaze:[0,.8],...TIENT('rouge',{fele:1})})])]],
 (c,t)=>accroche3(c,t,['ton casque de moto','avait subi un choc ?'])),
// 2. l'aspect ne suffit pas
plans3([[0,debout('garage',[t=>MO({ex:mixEx('neutre','sourire',seg(t,1.2,1.6)),tilt:.05,gaze:[0,.7],...TIENT('rouge')})])],
 [K('apparence',3.1,-.2),EB((c,t)=>{casque3(c,540,1020,1.25,{});},{sur:(c,t)=>{const q=ease(clamp(t/1.8));loupe3(c,lerp(330,650,q),lerp(860,960,q),180);}})],
 [K('fie',4.6,-.15),EB((c,t)=>{casque3(c,540,1020,1.25,{coupe:1,int:ease(clamp((t-.5)/.7))});},{cam:[{x:540,y:960,z:1},{x:440,y:900,z:1.3}]})]],
 tags([['APRÈS UN ACCIDENT','info',K('casque',.9,-.4),K('fie',4.6,-.15)],['L’ASPECT NE SUFFIT PAS','alerte',K('fie',4.6)]])),
// 3. remplacer après un impact violent
plans3([[0,EB((c,t)=>{const q=ease(clamp((t-1.75)/.55)),k=1-eout(clamp((t-2.15)/.5));casque3(c,540-q*1100,1020,1.25,{fele:1,a:-q*.6});if(t>2.15)casque3(c,540+k*900,1020,1.25,{col:'bleu'});},{})],
 [K('apres3',2.95,.1),debout('garage',[t=>MO({ex:'sourire',...TIENT('bleu')})],{hud:(c,t)=>tampon3(c,840,620,120,'oui',t-.35)})]],
 tags([['APRÈS UN IMPACT VIOLENT','alerte',.2,K('remplacement',1.9,-.2)],['REMPLACE-LE','oui',K('remplacement',1.9,-.05)]])),
// 4. homologué, à ta morphologie
plans3([[0,EB((c,t)=>{casque3(c,500,1020,1.2,{col:'bleu'});const k=eout(clamp((t-1.1)/.4));if(k>0)certif3(c,840,900-(1-k)*700,.85,t-1.6);},{})],
 [K('correspond',3.3,-.1),EB((c,t)=>{for(const [i,x,s] of [[0,200,.62],[1,520,.85],[2,880,1.02]])casque3(c,x,1238-200*s,s,{col:i===1?'bleu':'noir'});const k=eout(clamp((t-.3)/.4));if(k>0){c.save();c.globalAlpha=k;c.strokeStyle='#1fb45c';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(330,800);c.lineTo(710,800);c.moveTo(330,770);c.lineTo(330,830);c.moveTo(710,770);c.lineTo(710,830);c.stroke();c.restore();}},{hud:(c,t)=>tampon3(c,540,650,110,'oui',t-.7)})]],
 tags([['UN MODÈLE HOMOLOGUÉ','oui',K('homologue',2.5,-.9),K('correspond',3.3,-.1)],['ADAPTÉ À TA MORPHOLOGIE','oui',K('correspond',3.3)]])),
// 5. ajustement et jugulaire
plans3([[0,debout('garage',[t=>PE('motard',540,380,610,{turn:.55*Math.sin(clamp((t-.5)/1.4)*Math.PI*4),R:{to:[.62,.05],hand:'rest',ang:-1.9},L:{to:[-.62,.05],hand:'rest',ang:-1.24},apres:casqF3('bleu')})])],
 [K('fermeture',1.75,-.1),gros({fond:'garage',flou:16,lum:'jour',cam:[{x:540,y:1000,z:1.05},{x:560,y:1080,z:1.2}],marque:'oui',mx:850,my:620,tm:1.45},(c,t)=>casque3(c,480,820,1.5,{col:'bleu',jug:ease(clamp((t-.45)/.6))}))]],
 tags([['VÉRIFIE L’AJUSTEMENT','oui',.25,K('fermeture',1.75,-.1)],['FERME LA JUGULAIRE','oui',K('fermeture',1.75)]])),
// 6. intégral : le bas du visage aussi
plans3([[0,EB((c,t)=>casque3(c,540,1020,1.3,{col:'bleu'}),{cam:[{z:1},{x:600,y:960,z:1.12}]})],
 [K('offre',1.2,0),debout('garage',[t=>PE('motard',540,470,560,{ex:'sourire',turn:.1,apres:(c,R)=>casqF3('bleu',{sur:(c)=>{const q=.5+.5*Math.sin(TNOW*5);c.strokeStyle=`rgba(74,222,128,${.5+.5*q})`;c.lineWidth=.075;c.lineCap='round';c.beginPath();c.moveTo(-.46,.3);c.bezierCurveTo(-.4,.68,.4,.68,.46,.3);c.stroke();}})(c,R)})],{cam:[{x:540,y:860,z:1},{x:540,y:840,z:1.14}]})]],
 tags([['UN CASQUE INTÉGRAL','oui',.3,K('bas',2.4,-.4)],['PROTÈGE AUSSI LE BAS DU VISAGE','oui',K('bas',2.4,-.3)]])),
// 7. la protection commence avant de démarrer
plans3([[0,debout('quartier',[t=>PE('motard',540,330,640,{ex:'sourire',R:{to:[.56,lerp(1.0,.15,ease(clamp((t-.2)/.6)))],hand:'rest',ang:-1.9},L:{to:[-.56,lerp(1.0,.15,ease(clamp((t-.2)/.6)))],hand:'rest',ang:-1.24},apres:(c,R)=>{const k=ease(clamp((t-.2)/.6)),S={...R,tete:[R.tete[0],R.tete[1]+(1-k)*1.3*R.u]};casqF3('bleu')(c,S);}})])],
 [K('avant7',1.5,-.15),profil({sol:1190,ech:300,v:0,glissiere:false,d:(c,t,Y,E)=>moto3(c,540,Y+50,E,{pilote:'motard',col:'bleu',casque:'bleu',feu:clamp((t-.9)/.1)})})]],
 tags([['LA PROTECTION COMMENCE','oui',.2,K('avant7',1.5,-.15)],['AVANT DE DÉMARRER','oui',K('avant7',1.5)]])),
// 8. une chute du casque : dégâts invisibles
plans3([[0,gros({fond:'garage',flou:8,lum:'jour',cam:[{x:540,y:960,z:1},{x:540,y:1060,z:1.08}]},(c,t)=>{dr(c,-200,1390,1500,900,'#6d7a8d');dr(c,-200,700,560,44,'#8a5a3a');dr(c,-200,744,560,14,'#6b4430');dr(c,260,758,40,640,'#6b4430');const q=ease(clamp((t-.2)/.45)),[y,a]=chute3(t,.65,1190,735,.5,2.2);casque3(c,t<.65?lerp(200,470,q):lerp(470,600,clamp((t-.65)/.8)),t<.65?lerp(500,455,Math.sin(q*Math.PI/2)):y,.98,{col:'bleu',a:t<.65?q*.5:a});impact3(c,560,1390,380,t-1.07);})],
 [K('abimer',2.4,-.1),EB((c,t)=>casque3(c,540,1020,1.25,{col:'bleu',coupe:1,int:ease(clamp((t-.3)/.8))}),{cam:[{x:540,y:960,z:1},{x:440,y:900,z:1.3}]})],
 [K('meme8',4.4,-.1),EB((c,t)=>casque3(c,540,1020,1.25,{col:'bleu'}),{hud:(c,t)=>{const k=ressort((t-.25)/.4);if(t<.25)return;c.save();c.translate(850,640);c.scale(k,k);c.fillStyle='#ff9a2e';c.beginPath();c.arc(0,0,112,0,TAU);c.fill();c.fillStyle='#fff';c.font='900 160px M';c.textAlign='center';c.textBaseline='middle';c.fillText('?',0,10);c.restore();}})]],
 tags([['UNE CHUTE IMPORTANTE DU CASQUE','alerte',.2,K('abimer',2.4,-.1)],['DES DÉGÂTS INVISIBLES','alerte',K('abimer',2.4,.05)]])),
// 9. pas d'occasion
plans3([[0,debout('quartier',[t=>PE('ami',240,250,700,{ex:'sourire',turn:.4,talk:t<1.6?1:0,R:{to:[.8,1.0],hand:'open',ang:-.5,objet:(c,p,an,u)=>casque3(c,p[0]+.2*u,p[1]-.42*u,.0021*u,{col:'noir'})}}),t=>PE('heros',870,245,715,{ex:mixEx('neutre','doute',seg(t,.8,1.2)),turn:-.45,gaze:[-.7,.3],...(t>1.9?{R:leve(t,1.9,{to:[.1,.7],hand:'paume',ang:-1.9})}:{})})],{hud:(c,t)=>tampon3(c,560,600,120,'non',t-V3(K('xoccasion',1.28,.1)))})],
 [K('tu9',2.3,-.1),EB((c,t)=>{casque3(c,540,1020,1.25,{col:'noir',a:.03*Math.sin(t*2)});},{hud:(c,t)=>{for(const [i,x,y] of [[0,250,640],[1,540,540],[2,830,640]]){const k=ressort((t-.2-i*.25)/.4);if(t<.2+i*.25)continue;c.save();c.translate(x,y);c.scale(k*.8,k*.8);c.fillStyle='#ff9a2e';c.beginPath();c.arc(0,0,100,0,TAU);c.fill();c.fillStyle='#fff';c.font='900 140px M';c.textAlign='center';c.textBaseline='middle';c.fillText('?',0,8);c.restore();}}})]],
 tags([['ÉVITE L’OCCASION','alerte',.3,K('tu9',2.3,-.1)],['TU NE CONNAIS PAS SON HISTOIRE','alerte',K('tu9',2.3,.05)]])),
// 10. durée d'utilisation
plans3([[0,EB((c,t)=>{calend3(c,320,800,1.05,t*1.3);casque3(c,770,1060,.85,{col:'bleu'});},{})],
 [K('recommandee',1.75,-.1),gros({fond:'garage',flou:14,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>{const k=1-eout(clamp(t/.4));notice3(c,540,900+k*600,1.55,()=>casque3(c,-150,-20,.55,{col:'bleu'}));})]],
 tags([['RESPECTE LA DURÉE D’UTILISATION','oui',.2,K('recommandee',1.75,-.1)],['INDIQUÉE PAR LE FABRICANT','oui',K('recommandee',1.75)]])),
// 11. visière propre, remplacée si rayée
plans3([[0,EB((c,t)=>{const q=clamp((t-.35)/1.0);casque3(c,500,1020,1.3,{col:'bleu',sale:q<.6?1:0});if(q>0&&q<1){const x=lerp(620,820,.5+.5*Math.sin(q*16)),y=lerp(840,1080,q);const p=new Path2D();p.roundRect(x-110,y-80,200,170,50);forme(c,p,'#ffd35c','#b07c08',12);mainB3(c,x+20,y+30,-2.3,420,'open',{...P3.motard,skin:P3.motard.gants,skinD:[26,28,38]},{manche:P3.motard.top,L:1000,cote:1});}},{})],
 [K('remplace11',2.1,-.15),EB((c,t)=>casque3(c,500,1020,1.3,{col:'bleu',rayee:t<1.0?1:0,visiere:t<1.0?0:.9*(1-ease(clamp((t-1.0)/.4)))}),{cam:[{x:600,y:940,z:1.1},{x:640,y:940,z:1.2}],hud:(c,t)=>tampon3(c,860,640,110,'oui',t-1.35)})]],
 tags([['GARDE LA VISIÈRE PROPRE','oui',.2,K('remplace11',2.1,-.15)],['RAYÉE ? REMPLACE-LA','oui',K('remplace11',2.1)]])),
// 12. fin
fin3('motard',{fond:'garage',lum:'jour'},[['Choc violent : casque à remplacer','alerte'],['Même s’il a l’air intact','alerte'],['Homologué, à ta taille','oui'],['Jugulaire fermée avant de partir','oui']]),
];
