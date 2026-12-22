/* STYLE3 OUTILS3 */
['nucléaire','spontanément','jamais','initiative'].forEach(w=>RED_W.add(w));['instructions','bâtiment','rester','ferme','arrête','annonces','iode'].forEach(w=>GREEN_W.add(w));
fonds3(['salon','quartier','piece','cuisine','cabinet']);
const HO=(o={})=>PE('heros',540,310,690,o),LIT=(o={})=>HO({R:{to:[.3,.62],hand:'grip',ang:-2.2,objet:(c,p,an,u)=>tel3(c,p[0]-.12*u,p[1]-.16*u,1.15*u,-.12,ecranNuc)},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.heros,1);},...o});
// >>> ajouts
[].forEach(w=>RED_W.add(w));["école"].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,gEcran('salon',ecranNuc)],[2.6,plan3({fond:'salon',flou:7,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>LIT({ex:'peur',gaze:[.1,.6]})]})]],
 (c,t)=>accroche3(c,t,['une alerte nucléaire','arrivait sur ton téléphone ?'])),
// 2. comprendre les instructions avant tout déplacement
plans3([[0,plan3({fond:'quartier',flou:3,lum:'jour',cam:[{x:540,y:900,z:1.02},{x:540,y:880,z:1.08}],derriere:c=>centrale3(c,470,1170,.95)})],
 [K('avant2',4.3,-.1),plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HO({ex:'inquiet',gaze:[.7*Math.sin(t*2.6),0],R:{...CLES(),to:[.62,.55]}})],hud:(c,t)=>tampon3(c,850,620,115,'non',t-1.2)})],
 [K('instructions',7.15,-.35),gEcran('salon',ecranAlerte('#2f8fe0'))]],
 tags([['UNE ALERTE OFFICIELLE','alerte',.4,K('avant2',4.3,-.1)],['LIS D’ABORD LES INSTRUCTIONS','oui',K('instructions',7.15,-.3)]])),
// 3. rejoindre un bâtiment et y rester
plans3([[0,maisonC3({persos:[t=>({who:'heros',x:lerp(-40,470,ease(clamp((t-.3)/2.2))),sol:1374,turn:t<2.5?.6:0,...(t<2.5&&t>.3?{walk:(TNOW*1.6)%1}:{})})],hud:(c,t)=>tampon3(c,870,560,105,'oui',t-2.7)})],
 [K('voiture',4.94,-.95),profil({temps:'jour',sol:1200,v:14,ech:205,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,'orange',{rot:ROT(14)}),hud:(c,t)=>tampon3(c,850,620,125,'non',t-.7)})]],
 tags([['LA PRIORITÉ','info',.25,K('voiture',4.94,-.95)]])),
// 4. fermer et arrêter
plans3([[0,maisonC3({ferm:t=>clamp((t-.5)/.7),persos:[t=>({who:'heros',x:520,sol:1374})]})],
 [K('dispositifs4',1.9,-.1),gros({fond:'cuisine',flou:9,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{const k=clamp((t-1.1)/.8),a=9*(t<1.1?t:1.1+(k-k*k/2)*.8);ventil3(c,350,820,.95,{a});interr3(c,800,900,.9,t<1.1?1:0);mainB3(c,830+(1-eout(clamp((t-.4)/.4)))*200,lerp(1500,1010,eout(clamp((t-.45)/.4))),-1.9,420,'point',P3.heros,{manche:P3.heros.top,L:1000,cote:1});})],
 [K('conformement4',4.9,-.2),plan3({fond:'piece',flou:2,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HO({u:285,ex:'neutre'})],hud:(c,t)=>tampon3(c,850,610,110,'oui',t-.5)})]],
 tags([['MISE À L’ABRI','oui',.3]])),
// 5. iode
plans3([[0,gros({fond:'cabinet',flou:9,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{croixPh3(c,540,640,130);plaquette3(c,540,1080,1.15,-.06);})],
 [K('attention5',3.7,-.1),plan3({fond:'cuisine',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HO({ex:'inquiet',gaze:[.2,.6],R:{to:[.42,.66],hand:'grip',ang:-2.0,objet:(c,p,an,u)=>plaquette3(c,p[0]-.12*u,p[1]-.2*u,.0019*u,-.2)},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.heros,1);}})],hud:(c,t)=>tampon3(c,850,620,125,'non',t-Kv('jamais',4.89,0)+Kv('attention5',3.7,-.1))})]],
 tags([['COMPRIMÉS D’IODE EN PHARMACIE','info',.35,K('attention5',3.7,-.1)],['SEULEMENT SUR CONSIGNE','alerte',K('jamais',4.89,-.1)]])),
// 6. suivre les annonces ; zones de planification
plans3([[0,plan3({fond:'piece',flou:4,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HO({x:600,u:285,ex:'neutre',gaze:[-.6,.6],turn:-.3})],devant:(c,t)=>peint3(c,f=>{dr(f,-100,1430,800,40,'#8a5a3a');dr(f,-100,1470,800,700,'#a56e44');radio3(f,280,1290,.75);},LUM3.jour,400)})],
 [K('sortir6',3.4,-.35),gEcran('piece',ecranAlerte('#1fb45c'),{lum:'jour'})],
 [K('prepare6',4.4,-.1),gEcran('salon',ecranZones,{lum:'jour',plus:(c,t)=>tampon3(c,850,560,105,'oui',t-3.4)})]],
 tags([['SUIS ET PRÉPARE-TOI','oui',.3]])),
// >>> ajouts
// les enfants sont à l'abri à l'école
plans3([[0,plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HO({ex:'inquiet',gaze:[.7*Math.sin(t*2.6),0],R:{...CLES(),to:[.62,.55]}})],hud:(c,t)=>tampon3(c,850,620,115,'non',t-.8)})],
 [K('b1',2.6,-.95),gros({fond:'quartier',flou:3,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:860,my:600,tm:.9},(c,t)=>ecole3(c,540,1420,1.05))]],
 tags([['TES ENFANTS À L’ÉCOLE','info',.25,K('b1',2.6,-.95)],['ILS Y SONT MIS À L’ABRI','oui',K('b1',2.6,-.85)]])),
// pas d'appel sans urgence
plans3([[0,plan3({fond:'piece',flou:4,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>HO({u:300,ex:'neutre',gaze:[-.4,-.2],R:{to:[.46,-.3],hand:'grip',ang:-1.85,av:.4,objet:(c,p,an,u)=>tel3(c,p[0]-.03*u,p[1]-.05*u,.95*u,.1,()=>{})},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'grip',P3.heros,1);}})],hud:(c,t)=>tampon3(c,850,620,115,'non',t-1.0)})]],
 tags([['ÉVITE DE TÉLÉPHONER SANS URGENCE','alerte',.25]])),
// <<< ajouts
// 7. fin
fin3('heros',{fond:'piece',lum:'jour'},[['Lis d’abord les instructions','oui'],['Entre dans un bâtiment et restes-y','oui'],['Ne pars pas en voiture spontanément','non'],['Iode : jamais sans consigne','non']]),
];
