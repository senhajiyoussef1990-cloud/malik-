/* STYLE3 OUTILS3 */
['montée','exposés','menacée'].forEach(w=>RED_W.add(w));['limite','quitter','directives','bottes','112','consignes'].forEach(w=>GREEN_W.add(w));
fonds3(['cote','salon','cuisine','jardingris']);
const FW=(o={})=>PE('femme',540,330,690,o),MER=(y0,y1,o={})=>plan3({fond:'cote',cam:o.cam||[{x:540,y:950,z:1.02},{x:540,y:950,z:1.09}],persos:o.persos,flou:o.flou,lum:'aube',derriere:vague3(o.f??1),devant:(c,t)=>{c.save();c.filter='hue-rotate(150deg) saturate(1.25)';inonde3(c,lerp(y0,y1,ease(clamp(t/2.2))));c.restore();},hud:(c,t)=>{pluie3(70)(c,t);if(o.hud)o.hud(c,t);}});
// >>> ajouts
["plage", "digues", "vagues", "inondée", "dangers"].forEach(w=>RED_W.add(w));["étanche", "papiers", "radio", "officiels"].forEach(w=>GREEN_W.add(w));fonds3(["riviere"]);
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,MER(1480,1230)],[3.0,plan3({fond:'cote',flou:7,lum:'aube',cam:[{z:1},{z:1.07}],persos:[t=>FW({ex:'peur',gaze:[-.8,0],turn:-.3})],hud:pluie3(60)})]],
 (c,t)=>accroche3(c,t,['une submersion marine','menaçait ta résidence','de vacances ?'],300)),
// 2. près de la côte ; alerte
plans3([[0,plan3({fond:'cote',flou:1,lum:'aube',cam:[{z:1},{z:1.06}],derriere:vague3(.7),persos:[t=>FW({x:400,u:235,haut:780,ex:'inquiet',gaze:[-.7,.1]})],hud:pluie3(50)})],
 [K('alerte',1.655,-.25),gEcran('salon',ecranAlerte(),{lum:'aube'})]],
 tags([['PRÈS DE LA CÔTE','info',.2,K('alerte',1.655,-.25)],['ALERTE : LES EAUX MONTENT','alerte',K('alerte',1.655,-.2)]])),
// 3. limiter ses déplacements, éviter les endroits exposés
plans3([[0,profil({temps:'orage',sol:1200,v:0,ech:205,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,'gris',{}),hud:(c,t)=>tampon3(c,850,620,115,'non',t-.55)})],
 [K('evite3',1.6,-.1),MER(1330,1230,{f:1.4,hud:(c,t)=>tampon3(c,540,820,150,'non',t-.6)})]],
 tags([['PENDANT L’ALERTE','alerte',.2]])),
// 4. quitter le logement
plans3([[0,gEcran('salon',ecranAlerte(),{lum:'aube'})],
 [K('quitter',1.46,-.1),plan3({fond:'cote',flou:3,lum:'aube',cam:[{z:1},{z:1.06}],persos:[t=>FW({u:235,haut:780,x:480,walk:(TNOW*1.5)%1,ex:'neutre'})],devant:(c,t)=>{const y=1420+6*Math.sin(TNOW*9);valise3(c,800,y,1.05,'#e5484d','#8c1f26',0);},hud:(c,t)=>{pluie3(50)(c,t);tampon3(c,870,620,105,'oui',t-1.6);}})]],
 tags([['ON TE DEMANDE DE PARTIR ?','alerte',.25,K('respecte4',3.0,-.1)],['ON TE DEMANDE DE PARTIR ?','oui',K('respecte4',3.0,-.1)]])),
// 5. vêtements de rechange et bottes
plans3([[0,gros({fond:'salon',flou:7,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{habit3(c,540,900,1.3,[90,185,140],[40,112,80],{});couvPliee3(c,540,1370,.9,[64,120,190],[34,76,136]);})],
 [K('bottes',1.875,-.2),gros({fond:'salon',flou:7,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:860,my:600,tm:.8},(c,t)=>{bottes3(c,500,1280,1.75);})]],
 tags([['POUR LE DÉPART','info',.25]])),
// 6. appeler le 112
plans3([[0,MER(1200,1080,{f:1.3,persos:[t=>PE('ami',650,190,820,{ex:'peur',R:{to:[.7,-.75],hand:'open',ang:-1.3+.15*Math.sin(TNOW*8)},L:{to:[-.7,-.75],hand:'open',ang:-1.84-.15*Math.sin(TNOW*8)}})]})],
 [K('contacte6',1.7,-.1),gTel('cote','112',{lum:'aube'})]],
 tags([['IMMÉDIATEMENT','alerte',K('contacte6',1.7,.5),K('112',3.035,-.1)],['APPELLE LE 112','oui',K('112',3.035,-.05)]])),
// 7. après
plans3([[0,plan3({fond:'cote',flou:1,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>FW({u:235,haut:780,ex:'neutre',gaze:[-.6,.1]})],devant:(c,t)=>{c.save();c.filter='hue-rotate(150deg) saturate(1.25)';inonde3(c,lerp(1380,1640,clamp(t/1.4)));c.restore();}})],
 [K('respecte7',1.3,-.1),gEcran('cuisine',ecranAlerte('#2f8fe0'),{lum:'jour'})],
 [K('eau',3.91,-.75),gros({fond:'cuisine',flou:8,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{robinet3(c,400,760,1.15,1);verre3(c,572,1330,1.0,clamp(.15+t*.45));})]],
 tags([['APRÈS L’ÉVÉNEMENT','info',.25]])),
// >>> ajouts
// loin de la plage et des digues
plans3([[0,plan3({fond:'cote',cam:[{x:540,y:950,z:1.02},{x:540,y:950,z:1.1}],lum:'aube',derriere:vague3(1.7),hud:(c,t)=>{pluie3(70)(c,t);tampon3(c,540,860,140,'non',t-.7);}})],
 [K('b1',2.3,-.15),plan3({fond:'cote',flou:1,lum:'aube',cam:[{z:1},{z:1.06}],derriere:vague3(1.8),persos:[t=>FW({u:240,haut:770,x:430,ex:'sourire',gaze:[.4,.4],R:{to:[.55,.45],hand:'grip',ang:-1.75,...TEL(e=>ecranFilm(e))}})],hud:(c,t)=>{pluie3(60)(c,t);tampon3(c,850,640,125,'non',t-.5);}})]],
 tags([['NE T’APPROCHE PAS DE LA PLAGE','non',.25]])),
// papiers, médicaments, téléphone : sac étanche
plans3([[0,gros({fond:'salon',flou:8,lum:'jour',cam:[{z:1},{z:1.05}]},(c,t)=>{const a=i=>eout(clamp((t-.1-i*.55)/.35));const P=(i,x,y,f)=>{const k=a(i);if(k<=0)return;c.save();c.translate(x,y+(1-k)*-160);c.globalAlpha=k;f();c.restore();};P(0,300,840,()=>docs3(c,0,0,1.05,-.06));P(1,760,860,()=>plaquette3(c,0,0,.72,.1));P(2,560,1230,()=>tel3(c,0,0,640,.12,ecranBat(.9)));})],
 [K('b2',2.6,-.2),gros({fond:'salon',flou:8,lum:'jour',cam:[{z:1},{z:1.05}],marque:'oui',mx:860,my:600,tm:1.0},(c,t)=>{if(t<.5){c.save();c.beginPath();c.rect(0,0,1080,700);c.clip();const y=lerp(480,900,t/.5);docs3(c,480,y,.7,-.1);plaquette3(c,640,y-60,.5,.2);c.restore();}sacEt3(c,540,1100,1.45,ease(clamp((t-.5)/.4)));})]],
 tags([['PAPIERS, MÉDICAMENTS, TÉLÉPHONE','info',.25,K('b2',2.6,-.2)],['DANS UN SAC ÉTANCHE','oui',K('b2',2.6,-.1)]])),
// zone inondée : ni à pied ni en voiture
plans3([[0,plan3({fond:'riviere',flou:2,lum:'aube',cam:[{z:1},{z:1.05}],persos:[t=>FW({u:235,haut:790,walk:(TNOW*1.3)%1,ex:'inquiet'})],devant:(c,t)=>inonde3(c,1420),hud:(c,t)=>{pluie3(60)(c,t);tampon3(c,850,620,115,'non',t-.45);}})],
 [K('b3',1.1,-.1),profil({temps:'orage',sol:1200,v:0,ech:205,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,'gris',{}),hud:(c,t)=>{inonde3(c,1205);tampon3(c,850,620,115,'non',t-.35);}})],
 [K('b4',2.9,-.3),plan3({par:1,vig:.34,cam:[{x:540,y:1100,z:1},{x:540,y:1120,z:1.07}],fond:c=>{const w=TEMPS3.orage;c.fillStyle=lg(c,0,0,0,900,[[0,w.ciel[0]],[1,w.ciel[1]]]);c.fillRect(-200,-200,1500,1300);cache3(c);},devant:(c,t)=>{const k=ease(clamp((t-.3)/.7));inonde3(c,860,{a:`rgba(112,94,74,${lerp(.97,.36,k)})`,b:`rgba(74,62,52,${lerp(.98,.3,k)})`});if(k>.6)for(const [X,Y] of [[450,1330],[720,1290],[900,1260]])onde3(c,X,Y,TNOW,.9);}})]],
 tags([['UNE ZONE INONDÉE','alerte',.25,K('b4',2.9,-.3)],['L’EAU CACHE LES DANGERS','alerte',K('b4',2.9,-.2)]])),
// suivre l'évolution de l'alerte
plans3([[0,plan3({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>FW({x:600,u:285,ex:'neutre',gaze:[-.6,.6],turn:-.3})],devant:(c,t)=>peint3(c,f=>{dr(f,-100,1430,800,40,'#8a5a3a');dr(f,-100,1470,800,700,'#a56e44');radio3(f,280,1290,.75);},LUM3.jour,400)})],
 [K('b5',2.3,-.2),gEcran('salon',ecranAlerte('#2f8fe0'),{lum:'jour',plus:(c,t)=>tampon3(c,850,560,100,'oui',t-.8)})]],
 tags([['SUIS L’ÉVOLUTION DE L’ALERTE','oui',.25]])),
// <<< ajouts
// 8. fin
fin3('femme',{fond:'cote',lum:'jour'},[['Limite tes déplacements','oui'],['Évite les endroits exposés','alerte'],['Départ demandé : suis les directives','oui'],['Personne menacée : 112','oui']]),
];
