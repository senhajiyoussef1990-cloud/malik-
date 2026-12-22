/* STYLE3 OUTILS3 */
['tard','suppose','intersections'].forEach(w=>RED_W.add(w));['contrastent','réfléchissants','anticipe'].forEach(w=>GREEN_W.add(w));
fonds3(['garage','routejour','quartier']);
const auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,o)});
const AMI=(o={})=>({who:'ami',x:540,u:350,haut:575,...o});
const DE=(o)=>dessus3({v:0,voies:[0],L:[-3.9,3.9],ech:104,cam:[{z:1},{z:1.03}],...o});
const MT=(o={})=>PE('motarde',540,330,650,o);
// carrefour vu de dessus : la moto monte, la voiture d'en face veut tourner
const CARREF=(fn,o={})=>DE({...o,sol:(c,t,M,E)=>croise3(c,M,E,-2.2),d:fn});
const profX=(x0,x1,t,d)=>lerp(x0,x1,ease(clamp(t/d)));
// voiture en travers dans la perspective
const travV=(z,x,col,mi)=>({x:0,z,d:(c,X,y,s)=>autoPr3(c,540+x()*s,y,s,col,{miroir:mi})});
const SCENES=[
// 1. accroche
plans3([[0,auGuidon({who:'motarde',col:'bleu',vit:.4,monde:t=>{const z=()=>Math.max(5.5,24-t*8);return {ville:1,v:8,sol:travers3(z),objets:[travV(()=>z()+3,()=>lerp(7,.4,ease(clamp((t-.7)/1.1))),'rouge',1)]};}})],
 [2.1,cabine({v:8,col:'rouge',yc:1640,persos:[AMI({u:315,haut:690,turn:-.5,gaze:[-.9,0]})],cam:[{x:540,y:960,z:1},{x:540,y:1000,z:1.07}]})]],
 (c,t)=>accroche3(c,t,['un automobiliste ne te','voyait pas à moto ?'])),
// 2. carrefour, une voiture va tourner
plans3([[0,auGuidon({who:'motarde',col:'bleu',vit:.4,monde:t=>{const z=()=>30-t*5;return {ville:1,v:5,sol:travers3(z),objets:[]};}})],
 [K('voiture2',2.4,-.15),CARREF((c,t,M,E)=>{motoDe3(c,...M(1.9,6.2-t*1.1),E*1.15,0,'#3f7fd6');const q=ease(clamp((t-1.1)/1.1));autoDe3(c,...M(-1.9+q*1.1,-6.2+Math.min(t,1)*1.6+q*2),E*.94,Math.PI-q*.6,'rouge',{clig:1,warn:1});fleche3(c,[...Array(9)].map((_,i)=>{const a=i/8;return M(-1.9+a*a*5.4,-3.2+Math.sin(a*1.57)*2.4);}),ROUGE3,22,ease(clamp((t-.4)/.6)));})]],
 tags([['À L’APPROCHE D’UN CARREFOUR','info',K('carrefour',.86,-.5),K('tourner',3.38,-.5)],['UNE VOITURE VA TOURNER','alerte',K('tourner',3.38,-.4)]])),
// 3. ne suppose pas qu'il t'a remarqué
plans3([[0,auGuidon({who:'motarde',col:'bleu',vit:.36,monde:t=>{const z=()=>12-t*1.5;return {ville:1,v:1.5,sol:travers3(z),objets:[travV(()=>z()+3,()=>4.4,'rouge',1)]};}})],
 [K('conducteur',1.2,-.1),cabine({v:0,col:'rouge',persos:[t=>AMI({turn:-.55+.0*t,gaze:[-.9,.05],ex:'neutre'})],cam:[{z:1.03},{x:540,y:840,z:1.2}],hud:(c,t)=>tampon3(c,850,620,130,'non',t-.8)})]],
 tags([['NE SUPPOSE PAS','alerte',.2,K('conducteur',1.2,-.1)],['QU’IL T’A REMARQUÉ','alerte',K('conducteur',1.2,.05)]])),
// 4. vus trop tard, surtout aux intersections
plans3([[0,cabine({v:8,col:'rouge',persos:[t=>AMI({gaze:[.4,.3],turn:.15})],cam:[{z:1.02},{x:540,y:900,z:1.1}]})],
 [K('deuxroues',1.6,-.15),auVolant({who:'ami',vit:.4,monde:t=>({ville:1,v:9,objets:[{x:-1.2,z:()=>Math.max(4.6,34-t*20),d:(c,x,y,s)=>motoAv3(c,x,y,s,{pilote:'motarde',col:'bleu',casque:'blanc'})}]})})],
 [K('intersections',3.33,-.55),CARREF((c,t,M,E)=>{motoDe3(c,...M(1.9,5.4-t*2),E*1.15,0,'#3f7fd6');autoDe3(c,...M(-6+Math.min(t,.9)*4.2,-.4),E*.94,Math.PI/2,'rouge',{stop:t>.7});if(t>.6){c.strokeStyle=ROUGE3;c.lineWidth=16;c.beginPath();c.arc(...M(1.2,-.6),150+10*Math.sin(TNOW*8),0,TAU);c.stroke();}})]],
 tags([['LES DEUX-ROUES SONT VUS TARD','alerte',K('deuxroues',1.6,-.05),K('intersections',3.33,-.55)],['SURTOUT AUX INTERSECTIONS','alerte',K('intersections',3.33,-.4)]])),
// 5. des vêtements qui contrastent
plans3([[0,debout('quartier',[t=>PE('motard',310,265,660,{...(t>.5?{}:{}),apres:casqF3('noir')}),t=>PE({...P3.motarde,gilet:true},780,258,680,{ex:'sourire',apres:casqF3('jaune')})],{hud:(c,t)=>{tampon3(c,310,540,84,'non',t-.7);tampon3(c,780,540,84,'oui',t-1.0);}})],
 [K('environnement',2.4,-.3),auVolant({who:'ami',vit:.4,monde:t=>({v:10,objets:[{x:-1.0,z:()=>9-t*1.2,d:(c,x,y,s)=>motoAv3(c,x,y,s,{pilote:'motJ',col:'bleu',casque:'jaune'})}]})})]],
 tags([['DES VÊTEMENTS QUI CONTRASTENT','oui',K('contrastent',1.33,-.4)]])),
// 6. éléments réfléchissants
plans3([[0,auVolant({who:'ami',vit:.36,monde:t=>({temps:'nuit',v:9,objets:[{x:0,z:()=>10-t*.6,d:(c,x,y,s)=>motoAr3(c,x,y,s,{pilote:'motard',casque:'blanc',feux:1,reflet:ease(clamp((t-.55)/.35))})}]})})],
 [K('visibilite6',2.9,-.5),auVolant({who:'ami',vit:.36,cam:[{x:540,y:860,z:1.5},{x:540,y:850,z:1.75}],retro:false,monde:t=>({temps:'nuit',v:9,objets:[{x:0,z:()=>8.4,d:(c,x,y,s)=>motoAr3(c,x,y,s,{pilote:'motard',casque:'blanc',feux:1,reflet:.85+.15*Math.sin(TNOW*6)})}]})})]],
 tags([['DES ÉLÉMENTS RÉFLÉCHISSANTS','oui',K('reflechissants',.72,-.35)]])),
// 7. anticipe
plans3([[0,auGuidon({who:'motarde',col:'bleu',vit:t=>.42-.1*t,frein:t=>ease(clamp((t-.4)/.4)),monde:t=>{const z=()=>17-t*3;return {ville:1,v:3,sol:travers3(z),objets:[travV(()=>z()+3,()=>4.6-.5*clamp((t-1)/.6),'rouge',1)]};}})],
 [K('autres',1.7,-.1),cabine({v:4,col:'rouge',persos:[t=>AMI({turn:-.5,gaze:[-.9,0]})],cam:[{z:1.03},{x:540,y:860,z:1.16}]})],
 [K('apercu',3.3,-.3),auGuidon({who:'motarde',col:'bleu',vit:.08,frein:1,monde:t=>({ville:1,v:0,sol:travers3(6),objets:[travV(()=>9,()=>4-t*5,'rouge',1)]})})]],
 tags([['ANTICIPE','oui',.1,K('autres',1.7,-.1)],['ILS NE T’ONT PEUT-ÊTRE PAS VU','alerte',K('autres',1.7,.05)]])),
// 8. feux allumés en plein jour
plans3([[0,(c,t,d)=>{const f=clamp((t-C('xfeux',.63))/.12);c.save();cam3(c,[{x:540,y:1000,z:1},{x:540,y:1000,z:1.09}],clamp(t/d),1);monde3(c,-TNOW,{H:760,hc:1.7,v:12,objets:[{x:0,z:()=>3.5,d:(c,x,y,s)=>motoAv3(c,x,y+Math.sin(TNOW*19)*1.5,s,{pilote:'motarde',col:'bleu',casque:'blanc',feu:f*.95})}]});c.restore();grade3(c,TNOW,.3);}],
 [K('meme8',1.4,-.1),profil({sol:1190,ech:300,v:12,d:(c,t,Y,E)=>moto3(c,540,Y+50+2*Math.sin(t*23),E,{pilote:'motarde',col:'bleu',casque:'blanc',feu:1,rot:ROT(12)}),hud:(c,t)=>tampon3(c,850,560,120,'oui',t-.5)})]],
 tags([['ALLUME TES FEUX','oui',.2,K('meme8',1.4,-.1)],['MÊME EN PLEIN JOUR','oui',K('meme8',1.4,.05)]])),
// 9. angles morts
plans3([[0,DE({v:10,d:(c,t,M,E)=>{const y=-.6;angles3(c,M,E,-1.9,y,[[[1.0,.2],[1.0,1.4],[3.6,4.6],[3.6,1.4]],[[-1.0,.2],[-1.0,1.4],[-2.6,4.2],[-2.6,1.2]]]);autoDe3(c,...M(-1.9,y),E*.94,0,'rouge');const q=ease(clamp((t-1.1)/.8));motoDe3(c,...M(.8+.1*Math.sin(t*2),2.3-q*7.2),E*1.15,0,'#3f7fd6');},hud:(c,t)=>tampon3(c,830,1180,100,'non',t<1.2?t-.35:-1)})],
 [K('camions',2.6,-.55),DE({v:10,d:(c,t,M,E)=>{const y=-1.2;angles3(c,M,E,-1.9,y,[[[1.2,-3.6],[1.2,3.2],[4.6,5.4],[4.6,-4.6]],[[-1.2,4.4],[1.2,4.4],[1.8,8.6],[-1.8,8.6]],[[-1.2,-4.2],[1.2,-4.2],[1.2,-6],[-1.2,-6]]]);camDe3(c,...M(-1.9,y),E*.96,0);motoDe3(c,...M(1.5,2.6+t*1.6),E*1.15,0,'#3f7fd6');},hud:(c,t)=>tampon3(c,850,620,100,'non',t-.35)})]],
 tags([['ÉVITE LES ANGLES MORTS','alerte',.3,K('camions',2.6,-.55)],['VOITURES ET CAMIONS','alerte',K('camions',2.6,-.4)]])),
// 10. carrefour : ralentir, prêt à freiner
plans3([[0,auGuidon({who:'motarde',col:'bleu',vit:t=>.46-.09*t,monde:t=>{const z=()=>26-t*5.2;return {ville:1,v:5.2,sol:travers3(z)};}})],
 [K('reduis',1.35,-.15),plan3({par:1,vig:.3,cam:[{z:1},{z:1.06}],fond:(c)=>flou3(c,14,f=>monde3(f,TNOW,{H:820,ville:1})),devant:(c,t)=>peint3(c,f=>compteur3(f,540,860,340,lerp(.58,.3,ease(clamp((t-.15)/.9))),{lim:.4}),{...LUM3.jour,rk:.2,ok:.12},420)})],
 [K('prepare',2.35,-.1),auGuidon({who:'motarde',col:'bleu',vit:.25,frein:t=>ease(clamp((t-.4)/.4)),cam:[{x:700,y:1300,z:1.25},{x:760,y:1340,z:1.4}],monde:t=>{const z=()=>12-t*2.4;return {ville:1,v:2.4,sol:travers3(z)};}})]],
 tags([['À L’APPROCHE D’UN CARREFOUR','info',.2,K('reduis',1.35,-.15)],['RALENTIS, PRÊT À FREINER','oui',K('reduis',1.35)]])),
// 11. visible dans les rétroviseurs
plans3([[0,DE({v:10,d:(c,t,M,E)=>{const q=ease(clamp((t-.4)/.9));autoDe3(c,...M(1.9,-2.6),E*.94,0,'rouge');motoDe3(c,...M(lerp(3.2,1.2,q),4.2),E*1.15,-.14*Math.sin(q*Math.PI),'#3f7fd6');if(q>.95){c.save();c.setLineDash([22,16]);c.strokeStyle='#4ade80';c.lineWidth=12;for(const g of [-1,1]){c.beginPath();c.moveTo(...M(1.9+g*1.0,-3.2));c.lineTo(...M(1.2,3.1));c.stroke();}c.restore();}},hud:(c,t)=>tampon3(c,280,700,110,'oui',t-1.5)})],
 [K('xretroviseurs',2.95,-.7),auVolant({who:'ami',vit:.42,cam:[{x:540,y:760,z:1.3},{x:540,y:560,z:1.8}],monde:{},retroCiel:'#a9d8f2',retroD:(c)=>motoAv3(c,0,70,86,{pilote:'motarde',col:'bleu',casque:'blanc',feu:1})})]],
 tags([['PLACE-TOI POUR ÊTRE VU','oui',.3,K('xretroviseurs',2.95,-.7)],['DANS SES RÉTROVISEURS','oui',K('xretroviseurs',2.95,-.55)]])),
// 12. chercher le regard, sans rien supposer
plans3([[0,cabine({v:0,col:'rouge',persos:[t=>AMI({turn:lerp(-.5,0,ease(clamp((t-.6)/.35))),gaze:[lerp(-.9,0,ease(clamp((t-.5)/.35))),0]})],cam:[{z:1.05},{x:540,y:800,z:1.3}]})],
 [K('sans12',2.1,-.15),auGuidon({who:'motarde',col:'bleu',vit:.18,frein:1,monde:t=>({ville:1,v:.8,sol:travers3(7-t*.8),objets:[travV(()=>10-t*.8,()=>5.2-5*ease(clamp((t-.6)/1.2)),'rouge',1)]})})]],
 tags([['CHERCHE LE REGARD DES CONDUCTEURS','oui',.2,K('sans12',2.1,-.15)],['SANS SUPPOSER QU’ILS T’ONT VU','alerte',K('sans12',2.1)]])),
// 13. fin
fin3('motarde',{fond:'quartier',lum:'jour'},[['Ne suppose pas qu’on t’a vu','alerte'],['Danger aux intersections','alerte'],['Tenue contrastée et réfléchissante','oui'],['Anticipe les erreurs des autres','oui']]),
];
