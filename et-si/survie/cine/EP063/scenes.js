/* STYLE3 OUTILS3 */
['usure','usés'].forEach(w=>RED_W.add(w));['vérifier','remplacer','clignotants','feux','entretien'].forEach(w=>GREEN_W.add(w));
fonds3(['garage','routejour','quartier']);
const bande=(k,tem,o={})=>gros({fond:'garage',flou:12,lum:'jour',cam:[{z:1},{z:1.08}],...o},(c,t,d)=>{const q=typeof k==='function'?k(t):k;bande3(c,540,880,430,1240,q,typeof tem==='function'?tem(t):tem||0,o.dec?o.dec(t):0);if(o.plus)o.plus(c,t,d);});
const PMO=(x,o)=>(c,t,Y,E)=>moto3(c,x,Y+50,E,{col:'jaune',bequille:1,...(typeof o==='function'?o(t):o)});
const loupeEn=(c,x,y,r)=>loupe3(c,x,y,r);
const SCENES=[
// 1. accroche
plans3([[0,bande(t=>lerp(.9,.18,ease(clamp((t-.2)/1.2))),t=>clamp((t-1.2)/.3),{dec:t=>t*260*(1-clamp((t-1.2)/.5))})],
 [2.0,plan3({fond:'garage',flou:7,lum:'jour',cam:[{x:540,y:960,z:1},{x:540,y:1000,z:1.07}],persos:[t=>PE('motard',540,330,700,{ex:'inquiet',gaze:[.2,.7]})]})]],
 (c,t)=>accroche3(c,t,['tes pneus de moto','étaient trop usés ?'])),
// 2. avant une balade, regarde l'état de ta moto
plans3([[0,profil({sol:1190,ech:290,v:0,glissiere:false,d:PMO(540,{})})],
 [K('etat',2.24,-.45),profil({sol:1190,ech:290,v:0,glissiere:false,cam:[{x:400,y:1040,z:1.35},{x:680,y:1040,z:1.4}],d:PMO(540,{}),hud:(c,t)=>{const q=ease(clamp(t/1.7));loupeEn(c,lerp(280,800,q),1000,170);}})]],
 tags([['AVANT UNE BALADE','info',.2,K('etat',2.24,-.45)],['REGARDE L’ÉTAT DE TA MOTO','oui',K('etat',2.24,-.3)]])),
// 3. l'usure des pneus
plans3([[0,profil({sol:1150,ech:620,v:0,glissiere:false,cam:[{x:540,y:960,z:1},{x:540,y:980,z:1.08}],d:PMO(1000,{}),hud:(c,t)=>loupeEn(c,lerp(300,520,ease(clamp(t/1.4))),1000,190)})],
 [K('points',1.6,-.1),bande(1,0,{plus:(c,t)=>{for(const q of [-.27,0,.27]){c.strokeStyle='#4ade80';c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(540+q*430,540);c.lineTo(540+q*430,540+560*clamp((t-.2)/.7));c.stroke();}},marque:'oui',mx:850,my:620,tm:1.0})]],
 tags([['À VÉRIFIER RÉGULIÈREMENT','oui',.4]])),
// 4. indicateurs atteints : remplacer
plans3([[0,bande(.22,t=>.55+.45*Math.sin(TNOW*7),{cam:[{x:540,y:900,z:1.1},{x:540,y:950,z:1.24}],sur:(c,t)=>{c.save();c.strokeStyle='#ffd35a';c.lineWidth=13;c.globalAlpha=clamp((t-.5)/.2);for(const q of [-.27,0,.27]){c.beginPath();c.arc(540+q*430,880+.145*1240,50+4*Math.sin(TNOW*7),0,TAU);c.stroke();}c.restore();}})],
 [K('faut',2.3,-.1),gros({fond:'garage',flou:10,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:850,my:600,tm:1.35},(c,t)=>{const q=ease(clamp((t-.3)/.5)),k=1-eout(clamp((t-.75)/.5));bande3(c,540-q*1200,880,430,1240,.18,1);if(t>.7)bande3(c,540+k*1000,880,430,1240,1,0,(1-k)*200);})]],
 tags([['INDICATEURS D’USURE','alerte',K('indicateurs',.68,-.3),K('faut',2.3,-.1)]])),
// 5. les deux roues
plans3([[0,profil({sol:1190,ech:290,v:0,glissiere:false,d:PMO(540,{}),cam:[{x:720,y:1080,z:1.3},{x:540,y:1040,z:1.02}],hud:0})],
 [K('uniquement',1.9,-.2),profil({sol:1190,ech:290,v:0,glissiere:false,d:(c,t,Y,E)=>{PMO(540,{})(c,t,Y,E);for(const [i,x] of [[0,540+.76*E],[1,540-.74*E]]){const q=t-.3-i*.45;if(q<0)continue;c.save();c.strokeStyle='#4ade80';c.lineWidth=18;c.beginPath();c.arc(x,Y+50-.33*E,.42*E*ressort(q/.4),0,TAU);c.stroke();c.restore();tampon3(c,x,Y+50+.38*E,62,'oui',q-.3);}}})]],
 tags([['LES DEUX ROUES','oui',K('uniquement',1.9,-.05)]])),
// 6. clignotants et feux
plans3([[0,plan3({fond:'garage',flou:7,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('motard',540,330,640,{ex:'sourire',turn:.2,gaze:[.3,.4],R:leve(t,.15,{to:[.72,.88],hand:'pouce',ang:-.1})})]})],
 [K('clignotants',2.82,-.85),(c,t,d)=>{c.save();cam3(c,[{x:540,y:1000,z:1},{x:540,y:1000,z:1.06}],clamp(t/d),1);monde3(c,0,{H:760,hc:1.7,v:0,objets:[{x:0,z:()=>3.2,d:(c,x,y,s)=>motoAv3(c,x,y,s,{pilote:'motard',col:'jaune',casque:'rouge',clig:2})}]});c.restore();grade3(c,TNOW,.3);}],
 [K('feux',3.58,-.15),(c,t,d)=>{c.save();cam3(c,[{x:540,y:1000,z:1.02},{x:540,y:1000,z:1.08}],clamp(t/d),1);monde3(c,0,{H:760,hc:1.7,v:0,objets:[{x:0,z:()=>3.2,d:(c,x,y,s)=>motoAv3(c,x,y,s,{pilote:'motard',col:'jaune',casque:'rouge',feu:clamp((t-.15)/.1)*.95})}]});c.restore();grade3(c,TNOW,.3);tampon3(c,850,620,110,'oui',t-.5);}]],
 tags([['PROFITES-EN POUR CONTRÔLER','oui',.3]])),
// 7. un entretien suivi
plans3([[0,plan3({fond:'garage',flou:5,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>PE('meca',330,250,690,{ex:'sourire',turn:.35,gaze:[.5,.7]}),t=>PE('motard',830,245,700,{ex:'sourire',turn:-.35,gaze:[-.5,.7]})],devant:(c,t)=>peint3(c,f=>moto3(f,540,1560,330,{col:'jaune',bequille:1}),{...LUM3.jour,rk:.3},420)})],
 [K('preserver',1.7,-.15),profil({sol:1190,ech:300,v:13,d:(c,t,Y,E)=>moto3(c,540,Y+50+2*Math.sin(t*23),E,{pilote:'motard',col:'jaune',casque:'rouge',feu:1,rot:ROT(13)})})]],
 tags([['POUR TA SÉCURITÉ','oui',K('preserver',1.7,-.05)]])),
// 8. fin
fin3('motard',{fond:'garage',lum:'jour'},[['Vérifie l’usure avant chaque balade','oui'],['Témoins atteints : remplace','alerte'],['Les deux roues, pas que l’avant','oui'],['Clignotants et feux aussi','oui']]),
];
