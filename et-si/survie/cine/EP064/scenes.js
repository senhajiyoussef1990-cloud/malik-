/* STYLE3 OUTILS3 */
['silhouette','confond','manque'].forEach(w=>RED_W.add(w));['clairs','réfléchissants','visible','prudence','tenue'].forEach(w=>GREEN_W.add(w));
fonds3(['rue','salon']);
const SOMB={...P3.femme,top:[40,46,66],topD:[24,28,44],pants:[34,38,54],pantsD:[20,24,36]},CLAIR={...P3.femme,sole:1,haut:'veste',top:[246,240,226],topD:[186,172,146],in:[230,120,90],pants:[206,196,176],pantsD:[158,146,124]};
const marche=(who,o={})=>()=>({ex:'neutre',walk:(TNOW*1.5)%1,...o,who});
// conductrice au volant la nuit, piéton qui traverse
const NUITV=(who,o={})=>auVolant({who:'ami',vit:o.vit??.36,cam:o.cam,monde:t=>({temps:'nuit',ville:1,v:o.v??7,sol:o.passage?travers3(()=>o.z(t)+1.5,'nuit',{passage:1,p:.1}):undefined,objets:[{x:o.x?o.x(t):.4,z:()=>o.z(t),d:(c,x,y,s)=>pieton3(typeof who==='function'?who(t):who,()=>({walk:(TNOW*1.4)%1,turn:-.6}))(c,x,y,s)}]}),...o.plus});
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
// 8. fin
fin3(CLAIR,{fond:'rue',lum:'nuit'},[['La nuit, tu te confonds avec le décor','alerte'],['Vêtements clairs','oui'],['Accessoires réfléchissants','oui'],['Conducteurs : prudence aux passages','oui']]),
];
