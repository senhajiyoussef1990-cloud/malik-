/* STYLE3 OUTILS3 */
['puissance','triangle','danger'].forEach(w=>RED_W.add(w));
['droite','détresse','gilet','opposées','glissière','abri','alerte','112','gilets'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour','quartier']);
const G={...P3.heros,gilet:true},FG={...P3.femme,gilet:true};
const auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,o)});
const BAU={...AUT,bord:[-5.6,9.4],pleines:[-5.3,5.6]}; // avec bande d'arrêt d'urgence à droite
const fumees3=(x,y,s=1)=>(c,t)=>{c.save();c.filter='blur(10px)';for(let i=0;i<9;i++){const r=mulberry(i+3),q=MD(TNOW*.5+r(),1);c.fillStyle=`rgba(235,238,244,${.55*(1-q)*clamp(q*6)})`;c.beginPath();c.arc(x+(r()-.5)*200*s+q*60*s,y-q*420*s,(34+q*110)*s,0,TAU);c.fill();}c.restore();};
// bande d'arrêt vue du dessus : voies à gauche, glissière à droite
const arret=(o={})=>dessus3({v:0,L:[-5.4,4.6],voies:[-2.2],ech:112,...o,sol:(c,t,M,E,D)=>{c.fillStyle='#fff';c.fillRect(M(1.0,0)[0],-200,18,2400);c.fillStyle='#dfe5ec';c.fillRect(M(4.7,0)[0],-200,26,2400);c.fillStyle='#8a95a4';for(let i=0;i<14;i++)c.fillRect(M(4.62,0)[0],i*170-60,44,18);if(o.sol)o.sol(c,t,M,E,D);}});
const passe=(c,t,M,E,v=16)=>{for(const [x,k,y0] of [[-3.8,'bleu',4],[-.6,'gris',12],[-3.8,'rouge',20],[-.6,'blanc',28]])autoDe3(c,...M(x,MD(y0-t*v,34)-14),E*.92,0,k);};
const SCENES=[
// 1. accroche
plans3([[0,poursuite({z:4.8,x:t=>.4*t,monde:t=>({...BAU,v:Math.max(5,22-t*6),objets:[auto(-3.7,()=>9+t*4,'gris')]}),etat:{warn:1},sur:(c,t)=>fumees3(560+t*30,900,1)(c,t)})],
 [2.0,cabine({v:6,monde:AUT,yc:1640,persos:[{who:'heros',x:540,u:315,haut:690,ex:'inquiet'}],cam:[{z:1},{x:540,y:960,z:1.06}],sur:(c,t)=>fumees3(540,1640,1.3)(c,t)})]],
 (c,t)=>accroche3(c,t,['ta voiture tombait en','panne sur l’autoroute ?'])),
// 2. le moteur perd sa puissance
plans3([[0,auVolant({who:'heros',vit:t=>.72-.4*ease(clamp(t/1.8)),monde:t=>({...BAU,v:26-6*t,objets:[auto(0,()=>13+t*7,'bleu',{feux:1}),auto(-3.7,()=>5+t*12,'blanc')]}),cam:[{x:540,y:960,z:1.02},{x:540,y:1040,z:1.16}],ecran:(c)=>{const on=Math.sin(TNOW*8)>-.3;c.save();c.translate(540,1262);c.fillStyle=on?'#ffb020':'#5a4520';c.beginPath();c.roundRect(-34,-18,60,38,7);c.fill();c.fillRect(-14,-32,26,14);c.fillRect(26,-8,14,18);c.fillRect(-46,-8,12,18);if(on)eclat3(c,0,0,90,.5,'255,176,32');c.restore();}})]],
 tags([['LE MOTEUR PERD SA PUISSANCE','alerte',K('moteur',.35,.1)]])),
// 3. hors des voies, le plus à droite
plans3([[0,cabine({v:14,monde:AUT,persos:[t=>({who:'heros',x:540,u:350,haut:575,ex:'ferme',turn:-.5*ease(clamp((t-.5)/.4))*(1-ease(clamp((t-1.6)/.4))),gaze:[-.8*ease(clamp((t-.4)/.3))*(1-ease(clamp((t-1.6)/.4))),0]})],cam:[{z:1.02},{x:540,y:900,z:1.12}]})],
 [K('immobilise',1.5,-.2),arret({cam:[{z:1},{x:600,y:920,z:1.08}],d:(c,t,M,E)=>{passe(c,t,M,E,13);const q=ease(clamp((t-.4)/2)),y=lerp(7,-1.5,1-Math.pow(1-clamp(t/3.2),2));autoDe3(c,...M(lerp(-.6,3.1,q),y),E*.92,.24*Math.sin(q*Math.PI),'orange',{cligno:1,stop:t>1.6});}})]],
 tags([['HORS DES VOIES','oui',K('immobilise',1.5,.1),K('droite',4.66,-.5)],['LE PLUS À DROITE POSSIBLE','oui',K('droite',4.66,-.4)]])),
// 4. feux de détresse
plans3([[0,detresse({who:'heros',t0:.55})],
 [K('signaler',1.9,-.2),plan3({par:1,cam:[{x:540,y:960,z:1},{x:620,y:940,z:1.1}],fond:(c,t)=>monde3(c,TNOW,{...BAU,v:0,H:760,hc:1.7,cx:3.4,objets:[{x:4.6,z:()=>4.6,d:(c,x,y,s)=>autoAr3(c,x,y,s,'orange',{warn:1,feux:1})},{x:0,z:()=>3+MD(t*18,60),d:(c,x,y,s)=>autoAr3(c,x,y,s,'gris',{feux:1})},{x:-3.7,z:()=>3+MD(t*18+30,60),d:(c,x,y,s)=>autoAr3(c,x,y,s,'blanc',{feux:1})}]})})]],
 tags([['ACTIVE LES FEUX DE DÉTRESSE','oui',K('detresse',1.05,-.7)]])),
// 5. gilet avant de sortir
plans3([[0,gros({fond:'routejour',flou:16,lum:'jour',cam:[{z:1},{z:1.08}]},(c,t)=>gilet3(c,540,860+(1-eout(clamp(t/.35)))*260,1.7,.03*Math.sin(t*3)))],
 [K('avant5',1.5,-.35),(c,t,d)=>cabine({v:0,monde:AUT,volant:0,persos:[{who:G,x:540,u:350,haut:575,ex:'neutre',ceinture:false}],cam:[{z:1.02},{x:540,y:920,z:1.12}],hud:(c,t)=>tampon3(c,850,1090,120,'oui',t-.4)})(c,t,d)]],
 tags([['ENFILE TON GILET','oui',.15,K('avant5',1.5,-.35)],['AVANT DE QUITTER LA VOITURE','oui',K('avant5',1.5,-.2)]])),
// 6. sortir du côté opposé au trafic
plans3([[0,cabine({v:0,monde:AUT,volant:0,persos:[t=>({who:G,x:540,u:350,haut:575,ex:'neutre',ceinture:false,turn:.7*Math.sin(clamp(t/1.6)*Math.PI*2),gaze:[.9*Math.sin(clamp(t/1.6)*Math.PI*2),0]})],cam:[{z:1.02},{x:540,y:900,z:1.1}]})],
 [K('utilise',2.0,-.2),arret({cam:[{x:700,y:960,z:1.18},{x:730,y:950,z:1.26}],d:(c,t,M,E)=>{for(const [k,y0] of [['bleu',4],['gris',18]])autoDe3(c,...M(-.7,MD(y0-t*17,28)-12),E*.92,0,k);const [x,y]=M(2.85,.3);autoDe3(c,x,y,E*.92,0,'orange',{warn:1});// portières
   const o=ease(clamp((t-.3)/.5)),e=E*.92;for(const Y of [-.45,.7]){c.save();c.translate(x+.86*e,y+Y*e);c.rotate(-1.15*o);dr(c,-3,0,14,1.0*e,'#ff8a3c',5);c.strokeStyle='#b4501a';c.lineWidth=5;c.strokeRect(-3,0,14,1.0*e);c.restore();}
   for(const [i,Y,w] of [[0,.05,'heros'],[1,1.2,'femme']]){const q=ease(clamp((t-.8-i*.35)/1.5));vueH3(c,x+lerp(.45,2.35,q)*e,y+(Y+.25*q)*e,E*1.1,w,-1.57*q,1);}
   ex3p(c,x-1.55*e,y+.2*e,64,t-.35);if(t>.8)fleche3(c,[[x+.95*e,y-1.5*e],[x+1.25*e,y-1.5*e],[x+1.6*e,y-1.5*e],[x+1.95*e,y-1.5*e]],'#1fb45c',24,ease(clamp((t-.8)/.5)));}})]],
 tags([['SI C’EST POSSIBLE SANS DANGER','info',.2,K('utilise',2.0,-.2)],['SORS DU CÔTÉ OPPOSÉ AU TRAFIC','oui',K('utilise',2.0,-.05)]])),
// 7. derrière la glissière, avec les passagers
plans3([[0,bordR({auto:{x:-190,col:'orange'},passe:[['bleu',1500,900],['gris',1500,2900]],persos:[t=>PE(G,lerp(300,560,ease(clamp(t/1.3))),118,610,{ex:'neutre',turn:t<1.3?.5:0,walk:t<1.3?t*1.3:null}),t=>PE(FG,lerp(560,840,ease(clamp(t/1.3))),112,632,{ex:'neutre',turn:t<1.3?.5:-.2,walk:t<1.3?t*1.3+.4:null})]})],
 [K('passagers',2.9,-.35),bordR({ech:470,rail:1360,passe:[['bleu',1900,1700]],persos:[t=>PE(G,330,190,520,{ex:'sourire',turn:.3}),t=>PE(FG,760,184,545,{ex:'sourire',turn:-.3})]})]],
 tags([['DERRIÈRE LA GLISSIÈRE','oui',K('glissiere',1.45,-.4),K('passagers',2.9,-.35)],['AVEC TES PASSAGERS','oui',K('passagers',2.9,-.2)]])),
// 8. pas de triangle sur l'autoroute
plans3([[0,gros({fond:'routejour',flou:14,lum:'jour',cam:[{z:1},{z:1.08}]},(c,t)=>triangle3(c,540,880+(1-eout(clamp(t/.35)))*260,1.6))],
 [K('triangle',1.87,-.25),arret({ech:112,d:(c,t,M,E)=>{passe(c,t,M,E,15);autoDe3(c,...M(3.1,-3.4),E*.92,0,'orange',{warn:1});const [x,y]=M(3.1,2.6);pol(c,[[x,y-44],[x+46,y+34],[x-46,y+34]],'#e02b33');pol(c,[[x,y-12],[x+20,y+22],[x-20,y+22]],'#5d6472');},hud:(c,t)=>tampon3(c,540,760,170,'non',t-.2)})]],
 tags([['EN FRANCE, SUR L’AUTOROUTE','info',.2,K('triangle',1.87,-.3)],['NE VA PAS POSER LE TRIANGLE','non',K('triangle',1.87,-.15)]])),
// 9. alerter depuis un endroit sûr ; 112
plans3([[0,bordR({ech:470,rail:1360,auto:{x:-560,col:'orange'},persos:[t=>PE(G,600,190,520,{ex:'ferme',talk:1.1,turn:-.1,R:{to:[.62,.3],hand:'grip',ang:-1.9,...TEL(null,-.25)}})]})],
 [K('danger9',3.2,-.3),gTel('routejour','112')]],
 tags([['ALERTE DEPUIS UN ENDROIT SÛR','oui',K('alerte',.16),K('danger9',3.2,-.3)],['DANGER IMMÉDIAT : 112','alerte',K('danger9',3.2,-.1)]])),
// 10. gilets accessibles dans l'habitacle
plans3([[0,plan3({fond:'quartier',flou:4,lum:'jour',cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>PE('heros',540,330,560,{ex:'sourire',turn:.15,gaze:[.3,.7],R:{to:[.35,1.15],hand:'grip',ang:-2.4},L:{to:[-.35,1.15],hand:'grip',ang:-.74},avant:(c,R)=>gilet3(c,R.cou[0],R.cou[1]+1.35*R.u,1.0,.02)})]})],
 [K('gilets',2.06,-.3),boiteGants((c,t)=>{const k=1-eout(clamp((t-.15)/.4));gilet3(c,430,930-k*420,1.0,-.06);gilet3(c,640,940-k*520,1.0,.07);},{marque:'oui',mx:850,my:600,tm:.8})]],
 tags([['AVANT TON PROCHAIN TRAJET','info',.2,K('gilets',2.06,-.3)],['GILETS À PORTÉE DE MAIN','oui',K('gilets',2.06,-.15)]])),
// 11. ne pas attendre dans la voiture ni devant
plans3([[0,cabine({v:0,monde:{...AUT,objets:[]},volant:0,persos:[{who:'heros',x:540,u:350,haut:575,ex:'doute',R:{to:[.3,1.7],hand:'rest',ang:2.6},L:{to:[-.3,1.7],hand:'rest',ang:.54}}],cam:[{z:1.02},{x:540,y:900,z:1.08}],hud:(c,t)=>tampon3(c,850,620,130,'non',t-V3(K('xattendre',.94,-.1)))})],
 [K('devant11',2.2,-.25),arret({ech:120,cam:[{z:1},{x:600,y:900,z:1.06}],d:(c,t,M,E)=>{autoDe3(c,...M(-3.4,MD(6-t*15,30)-14),E*.92,0,'bleu');autoDe3(c,...M(3.0,-1.6),E*.92,0,'orange',{warn:1});vueH3(c,...M(3.0,-5.0),E*1.25,'heros',0,1);const q=clamp(t/2.6);camDe3(c,...M(lerp(-.7,1.6,ease(clamp((t-.5)/1.8))),lerp(13,6.2,eout(q))),E*.95,.12*ease(clamp((t-.5)/1)));const k=.6+.4*Math.sin(t*9);c.strokeStyle=`rgba(232,55,61,${k})`;c.lineWidth=16;c.beginPath();c.arc(...M(3.0,-5),82,0,TAU);c.stroke();},hud:(c,t)=>tampon3(c,300,560,140,'non',t-.35)})]],
 tags([['NE RESTE PAS DANS LA VOITURE','non',K('xattendre',.94,-.5),K('devant11',2.2,-.25)],['NI DEVANT ELLE','non',K('devant11',2.2,-.1)]])),
// 12. marcher derrière la glissière
plans3([[0,bordR({ech:300,def:1.1,passe:[['bleu',1500,900],['gris',1500,3000]],persos:[t=>PE(G,430,118,610,{ex:'neutre',turn:.75,walk:t*1.3}),t=>PE(FG,730,112,632,{ex:'neutre',turn:.75,walk:t*1.3+.5})]})],
 [K('jamais',2.9,-.25),arret({ech:120,d:(c,t,M,E)=>{autoDe3(c,...M(-3.6,MD(8-t*15,30)-14),E*.92,0,'bleu');vueH3(c,...M(-.4,1.4-t*.8),E*1.3,'heros',0,1);vueH3(c,...M(-.3,3.2-t*.8),E*1.3,'femme',0,1);},hud:(c,t)=>tampon3(c,540,640,150,'non',t-.3)})]],
 tags([['MARCHE DERRIÈRE LA GLISSIÈRE','oui',K('xmarche',1.72,-.7),K('jamais',2.9,-.25)],['JAMAIS SUR LA CHAUSSÉE','non',K('jamais',2.9,-.1)]])),
// 13. fin
fin3(G,{fond:'routejour',lum:'jour'},[['Bande d’arrêt, le plus à droite','oui'],['Warnings + gilet avant de sortir','oui'],['Derrière la glissière, pas de triangle','oui'],['Danger immédiat : 112','alerte']]),
];
