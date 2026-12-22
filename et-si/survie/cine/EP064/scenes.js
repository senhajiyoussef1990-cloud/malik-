/* STYLE3 OUTILS3 */
['silhouette','confond','manque'].forEach(w=>RED_W.add(w));['clairs','réfléchissants','visible','prudence','tenue'].forEach(w=>GREEN_W.add(w));
fonds3(['rue','salon']);
const SOMB={...P3.femme,top:[40,46,66],topD:[24,28,44],pants:[34,38,54],pantsD:[20,24,36]},CLAIR={...P3.femme,sole:1,haut:'veste',top:[246,240,226],topD:[186,172,146],in:[230,120,90],pants:[206,196,176],pantsD:[158,146,124]};
const marche=(who,o={})=>()=>({ex:'neutre',walk:(TNOW*1.5)%1,...o,who});
// conductrice au volant la nuit, piéton qui traverse
const NUITV=(who,o={})=>auVolant({who:'ami',vit:o.vit??.36,cam:o.cam,monde:t=>({temps:'nuit',ville:1,v:o.v??7,sol:o.passage?travers3(()=>o.z(t)+1.5,'nuit',{passage:1,p:.1}):undefined,objets:[{x:o.x?o.x(t):.4,z:()=>o.z(t),d:(c,x,y,s)=>pieton3(typeof who==='function'?who(t):who,()=>({walk:(TNOW*1.4)%1,turn:-.6}))(c,x,y,s)}]}),...o.plus});
// >>> ajouts
[].forEach(w=>RED_W.add(w));["passage", "éclairé", "regarde", "deux", "côtés", "arrêtent", "range", "retire", "lampe"].forEach(w=>GREEN_W.add(w));
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,NUITV(t=>nuit3(SOMB,lerp(.86,.45,ease(clamp((t-.9)/.8)))),{z:t=>Math.max(7.5,17-t*4.4),x:t=>lerp(3.2,.6,clamp(t/2.6))})],
 [2.6,plan3({fond:'rue',flou:7,lum:'nuit',cam:[{z:1},{x:540,y:1000,z:1.07}],persos:[t=>PE(SOMB,540,330,690,{ex:'inquiet',gaze:[.8*Math.sin(t*2),0]})]})]],
 (c,t)=>accroche3(c,t,['tu traversais une rue','sans être visible la nuit ?'])),
// 2. la nuit tombe, la silhouette se confond
plans3([[0,plan3({fond:'rue',flou:3,lum:'nuit',cam:[{z:1},{z:1.08}],persos:[t=>PE(SOMB,540+30*Math.sin(t),215,840,{...marche(SOMB)()})]})],
 [K('silhouette',2.4,-.15),plan3({fond:'rue',flou:3,lum:'nuit',cam:[{z:1.08},{z:1.12}],persos:[t=>PE(nuit3(SOMB,.82*ease(clamp((t-.2)/1.1))),540,215,840,{...marche(nuit3(SOMB,.82*ease(clamp((t-.2)/1.1))))()})]})]],
 tags([['TU RENTRES À PIED','info',.3,K('silhouette',2.4,-.15)],['TA SILHOUETTE SE CONFOND','alerte',K('silhouette',2.4)]])),
// 3. se faire remarquer quand la visibilité diminue
plans3([[0,cabine({temps:'nuit',v:7,col:'gris',persos:[()=>({who:'ami',x:540,u:350,haut:575,ex:'neutre',gaze:[.3,.1]})],cam:[{z:1.03},{x:540,y:860,z:1.12}]})],
 [2.0,NUITV(t=>nuit3(SOMB,.84),{z:()=>11,x:t=>1.6-.35*t,v:4})],
 [K('important3',3.55,-.2),NUITV(t=>CLAIR,{z:()=>9,x:t=>1.4-.3*t,v:4,plus:{hud:(c,t)=>tampon3(c,850,620,110,'oui',t-.5)}})]],
 tags([['QUAND LA VISIBILITÉ BAISSE','alerte',K('visibilite',.68,-.3)]])),
// 4. vêtements clairs
plans3([[0,plan3({fond:'rue',flou:6,lum:'nuit',cam:[{z:1},{z:1.07}],persos:[t=>PE(t<.7?SOMB:CLAIR,540,340,640,{ex:mixEx('neutre','sourire',seg(t,.7,1)),...(t<.7?{}:{})})],hud:(c,t)=>{const k=clamp((t-.6)/.12)*(1-clamp((t-.78)/.3));if(k>0){c.fillStyle=`rgba(255,255,255,${.75*k})`;c.fillRect(0,0,1080,1920);}}})],
 [K('rendre',2.1,-.1),NUITV(CLAIR,{z:()=>8.6,x:t=>1.3-.3*t,v:4,cam:[{x:540,y:860,z:1.1},{x:540,y:850,z:1.25}]})]],
 tags([['PLUS VISIBLE','oui',K('clairs',.76,-.2)]])),
// 5. accessoires réfléchissants
plans3([[0,gros({fond:'rue',flou:14,lum:'nuit',cam:[{z:1},{z:1.08}]},(c,t)=>{const e=clamp((t-.6)/.2);brassard3(c,540,620+(1-eout(clamp(t/.4)))*-500,1.15,-.06,e);gilet3(c,540,1010+(1-eout(clamp((t-.15)/.4)))*800,1.15);})],
 [K('complement',1.95,-.1),NUITV({...CLAIR,gilet:true},{z:()=>10-0,x:t=>1.0-.25*t,v:4,cam:[{x:540,y:860,z:1.15},{x:540,y:850,z:1.32}],plus:{hud:(c,t)=>tampon3(c,850,620,110,'oui',t-.6)}})]],
 tags([['UN COMPLÉMENT UTILE','oui',K('complement',1.95,-.2)]])),
// 6. côté conducteurs : prudence aux passages piétons
plans3([[0,cabine({temps:'nuit',v:7,col:'gris',persos:[()=>({who:'ami',x:540,u:350,haut:575,ex:'doute',gaze:[.4*Math.sin(TNOW*2),.05]})],cam:[{z:1.03},{x:540,y:860,z:1.12}]})],
 [K('manque6',1.85,-.2),pied({who:'ami',leve:t=>ease(clamp((t-.5)/.5))})],
 [K('passages',4.53,-1.0),NUITV(CLAIR,{passage:1,vit:.12,v:0,z:()=>8,x:t=>2.6-1.0*t})]],
 tags([['PRUDENCE AUSSI AU VOLANT','oui',K('conducteurs',.97,-.3)]])),
// 7. préparer sa tenue
plans3([[0,plan3({fond:'salon',flou:5,lum:'chaud',cam:[{z:1},{z:1.07}],persos:[t=>PE(CLAIR,540,330,640,{ex:'sourire',gaze:[.3,.7],R:leve(t,.2,{to:[.42,1.05],hand:'grip',ang:-2.3}),L:leve(t,.2,{to:[-.42,1.05],hand:'grip',ang:-.84},true),apres:(c,R)=>{const k=ease(clamp((t-.2)/.5));if(k>.5)gilet3(c,R.cou[0],R.cou[1]+1.45*R.u,.0017*R.u);}})]})],
 [K('fonction7',1.35,0),gEcran('salon',ecranMeteo,{lum:'chaud'})],
 [K('trajet7',2.7,-.3),plan3({fond:'rue',flou:4,lum:'nuit',cam:[{z:1},{z:1.06}],persos:[t=>PE({...CLAIR,gilet:true},540,240,780,{...marche({...CLAIR,gilet:true})(),ex:'sourire'})]})]],
 tags([['AVANT DE PARTIR','oui',.3]])),
// >>> ajouts
// passage piéton, endroit éclairé
plans3([[0,NUITV(CLAIR,{passage:1,vit:.1,v:0,z:()=>8.4,x:t=>2.4-.8*t})],
 [K('b1',1.5,-.1),plan3({fond:'rue',flou:3,lum:'nuit',cam:[{z:1},{z:1.06}],derriere:c=>{c.save();c.globalCompositeOperation='screen';plg3(c,[[690,560],[850,560],[1010,1660],[330,1660]],'rgba(255,226,150,.26)');c.restore();lamp3(c,900,1600,175,1);halo3b(c,680,560,300,'255,226,150',.7);},persos:[t=>PE(CLAIR,620,215,840,{ex:'sourire'})],hud:(c,t)=>tampon3(c,240,640,105,'oui',t-.7)})]],
 tags([['SUR UN PASSAGE PIÉTON','oui',.25,K('b1',1.5,-.1)],['UN ENDROIT ÉCLAIRÉ','oui',K('b1',1.5,0)]])),
// regarder des deux côtés ; les voitures s'arrêtent
plans3([[0,plan3({fond:'rue',flou:5,lum:'nuit',cam:[{z:1},{z:1.05}],persos:[t=>{const q=Math.sin(clamp((t-.3)/2.2)*TAU);return PE(CLAIR,540,320,690,{ex:'neutre',turn:.75*q,gaze:[.9*q,0]});}]})],
 [K('b2',2.6,-.1),profil({temps:'nuit',sol:1220,ech:170,v:0,d:(c,t,Y,E)=>{const q=1-Math.pow(1-clamp(t/1.3),2),x=lerp(-420,330,q);for(let i=0;i<6;i++)dr(c,690+i*62,Y+34,40,74,'#e8edf4');autoPr3(c,x,Y+62,E,'gris',{phares:1,rot:q*6});halo3b(c,x+400,Y-20,240,'255,240,190',.6);perso3(c,{...marche(CLAIR)(),walk:t>1.5?(TNOW*1.4)%1:undefined,x:lerp(1010,820,clamp((t-1.5)/1.6)),sol:Y+80,u:88,turn:-.6,gaze:[-.7,0]});},hud:(c,t)=>tampon3(c,240,620,105,'oui',t-1.4)})]],
 tags([['REGARDE DES DEUX CÔTÉS','oui',.25]])),
// téléphone et écouteurs rangés
plans3([[0,plan3({fond:'rue',flou:5,lum:'nuit',cam:[{z:1},{z:1.05}],persos:[t=>PE(CLAIR,540,310,690,{ex:'neutre',gaze:[.35,.6],R:{to:[.42,.72],hand:'grip',ang:-1.9,...TEL(e=>{e.fillStyle='#cfe6ff';e.fillRect(-.2,-.4,.4,.8);})}})],hud:(c,t)=>tampon3(c,850,620,115,'non',t-.5)})],
 [K('b3',1.3,-.1),gros({fond:'rue',flou:14,lum:'nuit',cam:[{z:1},{z:1.07}],marque:'non',mx:830,my:640,tm:.4},(c,t)=>ecouteurs3(c,540,960,1.7))]],
 tags([['RANGE TON TÉLÉPHONE','oui',.2,K('b3',1.3,-.1)],['RETIRE TES ÉCOUTEURS','oui',K('b3',1.3,0)]])),
// route sans trottoir : une lampe
plans3([[0,auVolant({who:'ami',vit:.36,cam:[{z:1.05},{x:540,y:860,z:1.14}],monde:()=>({temps:'nuit',v:6,objets:[{x:2.6,z:()=>10,d:(c,x,y,s)=>pieton3(nuit3(SOMB,.84),()=>({walk:(TNOW*1.4)%1}))(c,x,y,s)}]})})],
 [K('b4',2.0,-.1),auVolant({who:'ami',vit:.24,cam:[{x:560,y:860,z:1.14},{x:580,y:850,z:1.28}],monde:()=>({temps:'nuit',v:4,objets:[{x:2.6,z:()=>9,d:(c,x,y,s)=>{pieton3(CLAIR,()=>({walk:(TNOW*1.4)%1}))(c,x,y,s);const X=x-.3*s,Y=y-.75*s;halo3b(c,X,Y,1.5*s,'255,240,180',.95);c.fillStyle='#fffbe6';c.beginPath();c.arc(X,Y,.09*s,0,TAU);c.fill();}}]}),hud:(c,t)=>tampon3(c,240,620,105,'oui',t-.8)})]],
 tags([['SUR UNE ROUTE SANS TROTTOIR','alerte',.25,K('b4',2.0,-.1)],['UNE LAMPE AIDE LES CONDUCTEURS','oui',K('b4',2.0,0)]])),
// <<< ajouts
// 8. fin
fin3(CLAIR,{fond:'rue',lum:'nuit'},[['La nuit, tu te confonds avec le décor','alerte'],['Vêtements clairs','oui'],['Accessoires réfléchissants','oui'],['Conducteurs : prudence aux passages','oui']]),
];
