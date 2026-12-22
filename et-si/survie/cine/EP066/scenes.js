/* STYLE3 OUTILS3 */
['éclairs','orage','arbre','métalliques','foudre'].forEach(w=>RED_W.add(w));['alertes','bâtiment','sécurité','recommandations','attends','passé'].forEach(w=>GREEN_W.add(w));
fonds3(['foretgris','foret','salon','jardin','jardingris']);
const FE=(o={},u=300,h=660)=>PE('femme',540,u,h,o),marche=()=>({walk:(TNOW*1.4)%1});
// clairière par temps d'orage : grand arbre isolé
const CHAMP=(d,o={})=>plan3({par:1,vig:.3,cam:[{z:1},{z:1.06}],...o,fond:(c,t)=>{monde3Champ(c);if(o.orage!==false)orage3(o.per||1.5,{y:900,x:o.ex})(c,t);},devant:(c,t,dd)=>peint3(c,f=>d(f,t,dd),LUM3.aube,380)});
// >>> ajouts
["éclair", "tonnerre", "dangereusement"].forEach(w=>RED_W.add(w));["terre", "ferme", "accroupis-toi"].forEach(w=>GREEN_W.add(w));fonds3(["mer", "plage"]);
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,CHAMP((c,t)=>{perso3(c,{...FE({},150),sol:1420,x:540,...marche(),ex:'inquiet',haut:undefined});arbreV3(c,170,1330,1.1,.1*Math.sin(TNOW*5));arbreV3(c,960,1360,.9,.1*Math.sin(TNOW*5+1));},{per:1.15,hud:pluie3(50)})],
 [2.1,plan3({fond:'foretgris',flou:6,lum:'aube',cam:[{z:1},{x:540,y:1000,z:1.07}],persos:[t=>FE({ex:'peur',gaze:[.2,-.9],tilt:-.05},330,690)],hud:(c,t)=>{orage3(1.1,{x:900,y:500})(c,t);pluie3(60)(c,t);}})]],
 (c,t)=>accroche3(c,t,['un orage éclatait','pendant ta promenade ?'])),
// 2. des éclairs au loin
plans3([[0,plan3({fond:'foret',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>FE({...marche(),ex:mixEx('sourire','inquiet',seg(t,.8,1.2)),gaze:[.4*clamp(t-.6),-.4*clamp(t-.6)]},250,760)]})],
 [K('eclairs',.89,.35),CHAMP((c,t)=>{arbreV3(c,140,1330,.8,.05);perso3(c,{who:'femme',x:640,sol:1640,u:200,turn:-.2,ex:'inquiet',gaze:[-.4,-.7]});},{per:.95,ex:330})],
 [K('conditions',3.1,-.1),(c,t,d)=>{const k=ease(clamp((t-.2)/1.4));plan3({fond:'foret',flou:4,lum:'jour',cam:[{z:1.02},{z:1.05}],persos:[()=>FE({ex:'inquiet',gaze:[0,-.8]},300,660)]})(c,t,d);const F=buf('nuit3'),f=F.getContext('2d');f.save();plan3({fond:'foretgris',flou:4,lum:'aube',cam:[{z:1.02},{z:1.05}],persos:[()=>FE({ex:'inquiet',gaze:[0,-.8]},300,660)],hud:(q,tt)=>pluie3(70)(q,tt)})(f,t,d);f.restore();c.save();c.setTransform(1,0,0,1,0,0);c.globalAlpha=k;c.drawImage(F,0,0);c.restore();}]],
 tags([['DES ÉCLAIRS AU LOIN','alerte',K('eclairs',.89,.35),K('conditions',3.1,-.1)]])),
// 3. consulter les alertes avant de partir
plans3([[0,plan3({fond:'salon',flou:6,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>FE({ex:'neutre',gaze:[.35,.6],R:leve(t,.1,{to:[.42,.72],hand:'grip',ang:-1.9,...TEL(e=>ecranMeteo(e))})},340,640)]})],
 [K('alertes',1.94,-.25),gEcran('salon',ecranMeteo)],
 [K('eviter3',3.5,-.1),CHAMP((c,t)=>{perso3(c,{who:'femme',x:540,sol:1480,u:190,ex:'peur',L:{to:[-.45,-.5],hand:'rest',ang:-1.1},R:{to:[.45,-.5],hand:'rest',ang:-2.04}});},{per:1.1,hud:(c,t)=>{pluie3(90,1.3)(c,t);tampon3(c,860,620,120,'non',t-.6);}})]],
 tags([['AVANT DE PARTIR','oui',.3,K('eviter3',3.5,-.1)]])),
// 4. un bâtiment
plans3([[0,maisonC3({temps:'orage',ciel:orage3(1.2,{x:180,y:420}),persos:[t=>({who:'femme',x:lerp(-60,440,ease(clamp(t/1.3))),sol:1374,...(t<1.3?marche():{}),ex:mixEx('peur','sourire',seg(t,1.3,1.7)),turn:t<1.3?.5:0})],hud:(c,t)=>{pluie3(50)(c,t);tampon3(c,860,560,115,'oui',t-1.6);}})]],
 tags([['PENDANT L’ORAGE','alerte',.2]])),
// 5. jamais un arbre
plans3([[0,CHAMP((c,t)=>{arbreV3(c,540,1440,1.75,.05*Math.sin(TNOW*5));perso3(c,{who:'femme',x:690,sol:1530,u:150,ex:'inquiet'});},{orage:false,hud:(c,t)=>{pluie3(70)(c,t);tampon3(c,250,560,125,'non',t-V3(K('jamais5',.55,0)));}})],
 [K('foudre5',2.35,-.35),CHAMP((c,t)=>{arbreV3(c,540,1440,1.75,.05*Math.sin(TNOW*5));const k=t<.12?1:t<.2?.3:Math.max(0,1-(t-.2)/.5);zig3(c,470,-20,540,760,5,k);if(t>.1){c.save();c.globalAlpha=clamp((t-.1)/.2);for(let i=0;i<5;i++){const q=.8+.2*Math.sin(TNOW*11+i*2);c.fillStyle=['#ff7a2a','#ffb020','#ffd83a'][i%3];c.beginPath();const x=430+i*55,y=900-(i%2)*70;c.moveTo(x-34,y);c.quadraticCurveTo(x-30,y-70*q,x,y-140*q);c.quadraticCurveTo(x+34,y-60*q,x+34,y);c.arc(x,y,34,0,Math.PI);c.fill();}c.restore();}},{orage:false,hud:(c,t)=>{pluie3(70)(c,t);const k=t<.1?1:Math.max(0,1-(t-.1)/.3);c.fillStyle=`rgba(230,240,255,${k*.7})`;c.fillRect(0,0,1080,1920);tampon3(c,250,560,125,'non',.5);}})]],
 tags([['CONTRE LA FOUDRE','alerte',K('jamais5',.55,-.2)]])),
// 6. loin du métal ; recommandations officielles
plans3([[0,CHAMP((c,t)=>{pylone3(c,800,1330,.95);grille3(c,700,1470,.75);const x=lerp(560,230,ease(clamp((t-.5)/1.8)));perso3(c,{who:'femme',x,sol:1640,u:170,...marche(),turn:-.6,ex:'inquiet'});},{per:1.4,ex:820,hud:(c,t)=>{pluie3(50)(c,t);tampon3(c,850,560,110,'non',t-V3(K('metalliques',1.52,-.3)));}})],
 [K('suis6',2.7,-.1),plan3({fond:'salon',flou:6,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>FE({ex:'neutre',gaze:[-.6,.6],turn:-.3},300,640)],devant:(c,t)=>peint3(c,f=>{dr(f,-100,1430,800,40,'#8a5a3a');dr(f,-100,1470,800,700,'#a56e44');radio3(f,260,1290,.75);},LUM3.jour,400)})]],
 tags([['ÉLOIGNE-TOI','oui',.15,K('suis6',2.7,-.1)]])),
// 7. attendre que le danger soit passé
plans3([[0,gros({fond:'salon',flou:6,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{const k=ease(clamp((t-.7)/1));fenetre3(c,540,860,1.3,{k:1,ciel:[[0,k>.5?'#3f9fe8':'#3f4d63'],[1,k>.5?'#cdeefb':'#9aabbc']],dehors:f=>{f.save();f.globalAlpha=1-k;f.scale(.42,.42);f.translate(-540,-900);pluie3(80)(f,t);f.restore();f.save();f.globalAlpha=k;f.fillStyle='#ffd35c';f.beginPath();f.arc(110,-170,54,0,TAU);f.fill();f.restore();arbreV3(f,-90,330,.55,0);}});})],
 [K('reprendre7',2.1,-.1),plan3({fond:'foret',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>FE({...marche(),ex:'sourire'},250,760)],hud:(c,t)=>tampon3(c,850,600,110,'oui',t-.5)})]],
 tags([['AVANT DE REPARTIR','oui',.3]])),
// >>> ajouts
// dix secondes entre l'éclair et le tonnerre
plans3([[0,CHAMP((c,t)=>{arbreV3(c,140,1330,.8,.05);if(t<.5)zig3(c,760,-20,700,900,7,t<.12?1:Math.max(0,1-(t-.12)/.38));},{orage:false,hud:(c,t)=>{const k=t<.1?1:Math.max(0,1-(t-.1)/.3);c.fillStyle=`rgba(230,240,255,${k*.7})`;c.fillRect(0,0,1080,1920);if(t>.35){const q=clamp((t-.35)/2.1);chrono3(c,540,900,230*ressort(clamp((t-.35)/.4)),q,String(Math.round(q*10)),'#ff9a2e');}}})],
 [K('b1',2.8,-.1),CHAMP((c,t)=>{arbreV3(c,140,1330,.8,.1*Math.sin(TNOW*5));perso3(c,{who:'femme',x:600,sol:1640,u:200,ex:'peur',gaze:[-.3,-.8]});},{per:.7,hud:pluie3(80,1.2)})]],
 tags([['DIX SECONDES OU MOINS','alerte',.3]])),
// sortir de l'eau
plans3([[0,plan3({fond:'mer',flou:2,lum:'aube',voile:'rgba(24,34,62,.62)',cam:[{z:1},{z:1.05}],persos:[t=>PE('baigneuse',540,250,860+10*Math.sin(TNOW*2),{ex:mixEx('sourire','peur',seg(t,.6,1)),gaze:[.4,-.8],R:{to:[.95,.75],hand:'open',ang:-.35},L:{to:[-.95,.75],hand:'open',ang:-2.79}})],devant:(c,t)=>eau3(c,TNOW,1200),hud:(c,t)=>{orage3(1.2,{y:560})(c,t);tampon3(c,850,620,115,'non',t-1.3);}})],
 [K('b2',2.6,-.1),plan3({fond:'plage',flou:2,lum:'aube',voile:'rgba(24,34,62,.56)',cam:[{z:1},{z:1.06}],persos:[t=>PE('baigneuse',540,lerp(200,250,clamp(t/2.6)),lerp(830,760,clamp(t/2.6)),{...marche(),ex:'inquiet'})],hud:(c,t)=>{orage3(1.7,{y:460})(c,t);tampon3(c,850,620,110,'oui',t-1.1);}})]],
 tags([['SI TU TE BAIGNES','alerte',.25,K('b2',2.6,-.1)],['REJOINS LA TERRE FERME','oui',K('b2',2.6,0)]])),
// aucun abri : accroupi, pas allongé
plans3([[0,CHAMP((c,t)=>{arbreV3(c,110,1290,.62,.08*Math.sin(TNOW*5));arbreV3(c,990,1280,.55,.08*Math.sin(TNOW*5+1));perso3(c,{who:'femme',x:540,sol:1560,u:190,ex:'peur',gaze:[.8*Math.sin(t*4),-.3],turn:.4*Math.sin(t*4)});},{per:1.2,hud:pluie3(80,1.2)})],
 [K('b3',1.7,-.1),CHAMP((c,t)=>{arbreV3(c,90,1290,.5,.08*Math.sin(TNOW*5));perso3(c,accroupi3('femme',600,1580,215,{ex:'peur',gaze:[0,.4]}));},{per:1.2,hud:(c,t)=>{pluie3(80,1.2)(c,t);tampon3(c,850,620,110,'oui',t-.5);}})],
 [K('b4',3.6,-.1),CHAMP((c,t)=>{couche3(c,540,1350,150,'femme',{ex:'peur'},1,'aube');},{per:1.0,hud:(c,t)=>{pluie3(80,1.2)(c,t);tampon3(c,850,900,125,'non',t-.35);}})]],
 tags([['AUCUN ABRI ?','alerte',.2,K('b3',1.7,-.1)],['ACCROUPIS-TOI LOIN DES ARBRES','oui',K('b3',1.7,0),K('b4',3.6,-.1)],['SANS T’ALLONGER AU SOL','non',K('b4',3.6,0)]])),
// <<< ajouts
// 8. fin
fin3('femme',{fond:'foret',lum:'jour'},[['Consulte les alertes avant de partir','oui'],['Abrite-toi dans un bâtiment','oui'],['Jamais sous un arbre, loin du métal','alerte'],['Attends que le danger soit passé','oui']]),
];
