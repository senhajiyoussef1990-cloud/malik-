/* STYLE3 OUTILS3 */
['montée','exposés','menacée'].forEach(w=>RED_W.add(w));['limite','quitter','directives','bottes','112','consignes'].forEach(w=>GREEN_W.add(w));
fonds3(['cote','salon','cuisine','jardingris']);
const FW=(o={})=>PE('femme',540,330,690,o),MER=(y0,y1,o={})=>plan3({fond:'cote',cam:o.cam||[{x:540,y:950,z:1.02},{x:540,y:950,z:1.09}],persos:o.persos,flou:o.flou,lum:'aube',derriere:vague3(o.f??1),devant:(c,t)=>{c.save();c.filter='hue-rotate(150deg) saturate(1.25)';inonde3(c,lerp(y0,y1,ease(clamp(t/2.2))));c.restore();},hud:(c,t)=>{pluie3(70)(c,t);if(o.hud)o.hud(c,t);}});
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
// 8. fin
fin3('femme',{fond:'cote',lum:'jour'},[['Limite tes déplacements','oui'],['Évite les endroits exposés','alerte'],['Départ demandé : suis les directives','oui'],['Personne menacée : 112','oui']]),
];
