/* STYLE3 OUTILS3 */
['eau','adhèrent','brusques','dangereux'].forEach(w=>RED_W.add(w));
['réduis','augmente','espace','anticipe','interromps-le','sûr'].forEach(w=>GREEN_W.add(w));
fonds3(['route']);
const P='pluie',O='orage',auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,o)});
const FE=(o={})=>({who:'femme',x:540,u:350,haut:575,...o});
const SCENES=[
// 1. accroche
plans3([[0,auVolant({who:'femme',retro:false,vit:.5,monde:t=>({temps:O,v:24,objets:[auto(0,()=>13+t*1.5,'gris',{feux:1})]})})],
 [2.0,cabine({temps:O,col:'vert',yc:1640,persos:[{who:'femme',x:540,u:315,haut:690,ex:'inquiet'}],cam:[{z:1},{x:540,y:960,z:1.06}]})]],
 (c,t)=>accroche3(c,t,['une pluie torrentielle','réduisait ta visibilité ?'])),
// 2. le ciel s'assombrit, l'eau couvre la route
plans3([[0,(c,t,d)=>{poursuite({col:'vert',monde:{temps:'jour'},etat:{}})(c,t,d);const k=ease(clamp((t-.5)/1.3));if(k>0){const F=buf('nuit3'),f=F.getContext('2d');f.save();poursuite({col:'vert',monde:{temps:O},etat:{feux:1}})(f,t,d);f.restore();c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=k;c.drawImage(F,0,0);c.restore();}}],
 [K('chaussee',3.4,-.2),profil({temps:O,sol:1200,v:13,ech:200,d:(c,t,Y,E)=>{autoPr3(c,540,Y+60,E,'vert',{rot:ROT(13)});gerbe3(c,540-1.55*E,Y+50,1.1);gerbe3(c,540+1.0*E,Y+50,.8);}})],
 [K('voitures',4.7,-.2),auVolant({who:'femme',vit:.42,monde:t=>({temps:O,v:18,objets:[auto(0,()=>16+t*5,'gris',{feux:1})]}),sur:(c,t)=>{c.fillStyle=`rgba(120,135,155,${.32*clamp(t/1)})`;c.fillRect(0,120,1080,1080);}})]],
 tags([['LE CIEL S’ASSOMBRIT','info',K('sombre',1.15,-.2),K('chaussee',3.4,-.2)],['LA CHAUSSÉE SE COUVRE D’EAU','alerte',K('chaussee',3.4)]])),
// 3. moins d'adhérence, plus de distance pour s'arrêter
plans3([[0,gros({fond:'route',flou:16,lum:'aube',cam:[{z:1},{z:1.08}]},(c,t)=>{const q=TNOW*7;c.save();c.translate(540,860);c.fillStyle='#4a5364';c.fillRect(-900,330,1800,1300);c.fillStyle='rgba(170,210,240,.75)';c.beginPath();c.ellipse(0,342,760,46,0,0,TAU);c.fill();c.fillStyle='#1d212c';c.beginPath();c.arc(0,0,350,0,TAU);c.fill();c.save();c.rotate(q);c.strokeStyle='#0e1118';c.lineWidth=26;for(let i=0;i<30;i++){c.rotate(TAU/30);c.beginPath();c.moveTo(0,-350);c.lineTo(16,-296);c.stroke();}c.fillStyle='#cfd6df';c.beginPath();c.arc(0,0,214,0,TAU);c.fill();c.strokeStyle='#7d8796';c.lineWidth=46;for(let i=0;i<5;i++){c.rotate(TAU/5);c.beginPath();c.moveTo(0,-20);c.lineTo(0,-196);c.stroke();}c.fillStyle='#5b6576';c.beginPath();c.arc(0,0,54,0,TAU);c.fill();c.restore();c.fillStyle='rgba(190,226,250,.85)';c.beginPath();c.moveTo(-300,350);c.quadraticCurveTo(-160,300,0,346);c.quadraticCurveTo(170,296,320,350);c.quadraticCurveTo(0,392,-300,350);c.fill();c.restore();gerbe3(c,440,1200,1.7);})],
 [K('davantage',3.2,-.3),dessus3({temps:P,v:0,voies:[0],L:[-3.9,3.9],ech:104,cam:[{z:1},{z:1.03}],sol:(c,t,M,E)=>{c.save();c.beginPath();c.rect(-200,-200,740,2400);c.clip();c.fillStyle='#7c8598';c.fillRect(M(-3.9,0)[0],-200,3.9*E,2400);c.fillStyle='#fff';c.fillRect(M(-3.65,0)[0],-200,16,2400);for(let i=-1;i<9;i++)c.fillRect(M(-.07,0)[0],i*300,8,150);c.restore();},d:(c,t,M,E)=>{const y0=7.3,q=(D)=>D*eout(clamp((t-.1)/1.7)),a=q(7.1),b=q(12.0);for(const [x,D,s] of [[-1.9,a,1],[1.9,b,0]]){const [X,Y]=M(x,y0-D);if(D>2.2){c.strokeStyle='rgba(20,16,30,.45)';c.lineWidth=20;for(const g of [-.72,.72]){c.beginPath();c.moveTo(...M(x+g,y0));c.lineTo(...M(x+g,y0-D+1.6));c.stroke();}cote3(c,M(x-1.45,0)[0],M(0,y0)[1],Y,1,s?'#ffe07a':'#ff6a5e');}autoDe3(c,X,Y,E*.92,0,s?'jaune':'rouge',{stop:1});}
   // soleil et goutte : route sèche / route mouillée
   for(const [x,s] of [[-1.9,1],[1.9,0]]){const [X]=M(x,0),Y=1306;c.save();c.shadowColor='rgba(8,4,24,.4)';c.shadowBlur=22;c.fillStyle='#fff';c.beginPath();c.arc(X,Y,66,0,TAU);c.fill();c.restore();if(s){c.strokeStyle='#ffb020';c.lineWidth=11;c.lineCap='round';for(let i=0;i<8;i++){const a=i*TAU/8+t*.3;c.beginPath();c.moveTo(X+Math.cos(a)*38,Y+Math.sin(a)*38);c.lineTo(X+Math.cos(a)*50,Y+Math.sin(a)*50);c.stroke();}c.fillStyle='#ffb020';c.beginPath();c.arc(X,Y,25,0,TAU);c.fill();}else{c.fillStyle='#2f8fe0';c.beginPath();c.moveTo(X,Y-46);c.bezierCurveTo(X+10,Y-18,X+34,Y-6,X+34,Y+14);c.arc(X,Y+14,34,0,Math.PI);c.bezierCurveTo(X-34,Y-6,X-10,Y-18,X,Y-46);c.fill();}}}})]],
 tags([['ROUTE MOUILLÉE','alerte',K('mouillee',.5,-.2),K('davantage',3.2,-.3)],['IL FAUT PLUS DE DISTANCE POUR T’ARRÊTER','alerte',K('davantage',3.2,-.1)]])),
// 4. réduire sa vitesse ; la limite n'est pas un objectif
plans3([[0,pied({who:'femme',k:.7,leve:t=>ease(clamp((t-.3)/.5))})],
 [1.5,poursuite({col:'vert',z:5,monde:{temps:P,v:13},etat:{feux:1}})],
 [K('limitation',3.75,-.45),signal([{k:'limite',n:90,x:540,y:740,s:400}],{temps:P,monde:{}})],
 [K('vitesse4',5.0,-.2),ralentir({temps:P,monde:{},de:.52,a:.4,lim:.6,dur:1})]],
 tags([['RÉDUIS TA VITESSE','oui',.1,K('limitation',3.75,-.45)],['LA LIMITE N’EST PAS UN OBJECTIF','alerte',K('limitation',3.75,-.2)]])),
// 5. augmenter la distance
plans3([[0,dessus3({temps:P,v:8,voies:[0],L:[-3.9,3.9],ech:104,d:(c,t,M,E)=>{const q=ease(clamp((t-.5)/1.7)),y0=lerp(-.7,-5.6,q);autoDe3(c,...M(1.9,y0),E*.94,0,'gris');autoDe3(c,...M(1.9,4.1),E*.94,0,'vert');if(t>.5)cote3(c,M(1.9,0)[0],M(0,1.8)[1],M(0,y0+2.4)[1],1,'#4ade80');}})],
 [K('temps',3.6,-.3),auVolant({who:'femme',vit:.38,monde:t=>({temps:P,v:14,objets:[auto(0,()=>21-t*1.2,'gris',{feux:1,stop:t>.8})]})})]],
 tags([['AUGMENTE LA DISTANCE','oui',.1,K('temps',3.6,-.3)],['PLUS DE TEMPS POUR RÉAGIR','oui',K('temps',3.6,-.15)]])),
// 6. anticiper, pas de gestes brusques
plans3([[0,auVolant({who:'femme',vit:t=>.42-.1*t,monde:t=>({temps:P,v:14-t*2,objets:[auto(0,()=>18-t*2.5,'gris',{stop:t>.3}),auto(0,()=>30-t*5,'rouge',{stop:1})]})})],
 [K('brusques',2.4,-.7),auVolant({who:'femme',vit:.45,retro:false,cam:[{x:540,y:1240,z:1.1},{x:540,y:1280,z:1.2}],volant:t=>.75*Math.sin(t*5.5)*clamp(t*3),roulis:t=>.025*Math.sin(t*5.5-.5),monde:t=>({temps:P,v:16,cx:.6*Math.sin(t*5.5-.7)}),hud:(c,t)=>tampon3(c,540,640,140,'non',t-.35)})]],
 tags([['ANTICIPE LES RALENTISSEMENTS','oui',.1,K('brusques',2.4,-.7)],['PAS DE GESTES BRUSQUES','non',K('brusques',2.4,-.5)]])),
// 7. ne pas suivre le rythme des autres
plans3([[0,dessus3({temps:P,v:7,voies:[0],L:[-3.9,3.9],ech:104,d:(c,t,M,E)=>{autoDe3(c,...M(1.9,2.4),E*.94,0,'vert');for(const [k,y] of [['rouge',9],['noir',15.5],['bleu',22]])autoDe3(c,...M(-1.9,y-t*9),E*.94,0,k);},hud:(c,t)=>tampon3(c,790,560,130,'non',t-.6)})],
 [K('vois',2.5,-.4),cabine({temps:O,col:'vert',v:12,persos:[FE({ex:'doute',lean:.02})],cam:[{z:1.02},{x:540,y:900,z:1.16}]})]],
 tags([['NE SUIS PAS LE RYTHME DES AUTRES','non',K('suivre',1.0,-.5),K('vois',2.5,-.4)],['SI TU NE VOIS PAS ASSEZ LOIN','alerte',K('vois',2.5,-.25)]])),
// 8. interrompre le trajet, en lieu sûr
plans3([[0,cabine({temps:O,col:'vert',v:10,persos:[FE({ex:'inquiet'})],cam:[{z:1.02},{x:540,y:900,z:1.12}]})],
 [K('interrompsle',2.7,-.3),profil({temps:P,sol:1200,ech:205,v:t=>-2.6*Math.pow(1-clamp(t/1.3),2),glissiere:false,d:(c,t,Y,E,d,D)=>{for(let i=-1;i<4;i++){c.fillStyle='#fff';c.save();c.translate(90+i*900-D*E,Y+110);c.transform(1,0,-.5,1,0,0);c.fillRect(0,0,16,170);c.restore();}signe3(c,900-D*E,Y+10,190,'parking',{mat:2.7});autoPr3(c,470,Y+90,E,'vert',{rot:-D/.345,warn:0});}})]],
 tags([['TROP DANGEREUX ?','alerte',K('intemperies',.4,-.2),K('interrompsle',2.7,-.3)],['INTERROMPS TON TRAJET','oui',K('interrompsle',2.7,-.15)]])),
// 9. feux de croisement
plans3([[0,face({col:'vert',monde:{temps:O,v:12},etat:t=>({conduit:'#845438',phares:clamp((t-C('xcroisement',.95)+.3)/.12)*.95})})],
 [K('voir9',1.5,-.15),auVolant({who:'femme',vit:.4,monde:t=>({temps:O,v:14,objets:[{x:-3.7,z:()=>Math.max(4,26-t*14),d:(c,x,y,s)=>autoAv3(c,x,y,s,'blanc',{phares:.7,conduit:'#d69c76'})}],sol:(c,{X,Y})=>{c.save();c.globalCompositeOperation='screen';c.filter='blur(16px)';c.fillStyle=lg(c,0,Y(16),0,Y(3),[[0,'rgba(255,244,200,0)'],[.35,'rgba(255,244,200,.34)'],[1,'rgba(255,244,200,.1)']]);c.beginPath();c.moveTo(X(-.8,2),Y(2));c.lineTo(X(-3.4,20),Y(20));c.lineTo(X(3.6,20),Y(20));c.lineTo(X(.8,2),Y(2));c.fill();c.restore();}})})]],
 tags([['ALLUME TES FEUX DE CROISEMENT','oui',K('xcroisement',.95,-.5),K('voir9',1.5,-.15)],['POUR VOIR ET ÊTRE VU','oui',K('voir9',1.5)]])),
// 10. nappe d'eau : lever le pied, tenir le volant
plans3([[0,poursuite({col:'vert',z:5,x:t=>.5*Math.sin(t*3),lacet:t=>Math.cos(t*3),monde:{temps:O,v:18,sol:(c,{X,Y})=>{c.fillStyle='rgba(180,212,240,.55)';c.beginPath();c.ellipse(540,Y(4.6)+16,460,60,0,0,TAU);c.fill();}},etat:{feux:1},sur:(c,t)=>{gerbe3(c,400,1240,1.2);c.save();c.translate(1080,0);c.scale(-1,1);gerbe3(c,400,1240,1.2);c.restore();}})],
 [K('freine',2.5,-.35),pied({who:'femme',k:t=>.3+.7*clamp(t/.25),marque:'non',tm:.35})],
 [K('leve',3.9,-.2),pied({who:'femme',k:.3,leve:t=>ease(clamp((t-.1)/.4)),marque:'oui',tm:.5})],
 [K('tiens',4.6,-.2),auVolant({who:'femme',vit:.4,retro:false,cam:[{x:540,y:1200,z:1.08},{x:540,y:1240,z:1.18}],monde:{temps:O,v:14},hud:(c,t)=>tampon3(c,540,640,130,'oui',t-.35)})]],
 tags([['LA VOITURE GLISSE SUR L’EAU ?','alerte',K('xnappe',1.4,-1.0),K('leve',3.9,-.2)],['LÈVE LE PIED, TIENS LE VOLANT','oui',K('leve',3.9,-.05)]])),
// 11. fin
fin3('femme',{fond:'route',lum:'nuit'},[['Route mouillée : freinage plus long','alerte'],['Ralentis selon la visibilité','oui'],['Plus de distance, pas de gestes brusques','oui'],['Trop dangereux : arrête-toi en sécurité','oui']]),
];
