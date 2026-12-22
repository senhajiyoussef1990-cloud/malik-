/* STYLE3 OUTILS3 */
['refuse','collision'].forEach(w=>RED_W.add(w));
['ceinture','propre','dispositif','attachés','correctement'].forEach(w=>GREEN_W.add(w));
fonds3(['routejour','quartier']);
const COL='orange';
const HE=(o={})=>({who:'heros',x:540,u:350,haut:575,...o});
const SANS=(o)=>({ceinture:false,...o}),MIS=(sens,m=1,e=0,o={})=>({ceinture:false,avant:ceinB3(sens,m,e),...o});
const CROISE={R:{to:[.2,1.02],hand:'rest',ang:-3.0},L:{to:[-.2,1.14],hand:'rest',ang:-.14}};
const SCENES=[
// 1. accroche
plans3([[0,banc3({col:COL,persos:[t=>SANS(PE('ami',540,310,650,{ex:'ferme',tilt:Math.sin(clamp((t-.4)/1.1)*Math.PI*4)*.05,...CROISE}))],cam:[{z:1},{x:540,y:900,z:1.07}]})],
 [2.0,cabine({v:0,col:COL,volant:0,yc:1640,persos:[t=>HE({u:315,haut:690,ex:'inquiet',turn:.5,gaze:[.8,.1]})],cam:[{x:540,y:960,z:1},{x:540,y:1000,z:1.07}]})]],
 (c,t)=>accroche3(c,t,['un passager refusait','sa ceinture ?'])),
// 2. un ami monte derrière et refuse
plans3([[0,profil({sol:1210,ech:215,v:0,glissiere:false,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,COL,{})})],
 [K('refuse',1.4,-.25),banc3({col:COL,persos:[t=>SANS(PE('ami',540,310,650,{ex:'ferme',tilt:Math.sin(clamp((t-.5)/1.1)*Math.PI*4)*.05,R:leve(t,.15,{to:[.85,.75],hand:'paume',ang:-1.4})}))],cam:[{z:1},{x:540,y:920,z:1.08}]})]],
 tags([['UN TRAJET TRÈS COURT…','info',.2,K('refuse',1.4,-.25)],['IL REFUSE DE S’ATTACHER','non',K('refuse',1.4,-.1)]])),
// 3. collision près de chez toi
plans3([[0,auVolant({who:'heros',vit:t=>.3-.2*clamp((t-.8)*2),monde:t=>({ville:1,v:Math.max(0,11-t*7),objets:[{x:0,z:()=>9,d:(c,x,y,s)=>{const q=eout(clamp((t-.35)/1.0));autoPr3(c,x+(1-q)*9*s,y,s*1.0,'bleu',{miroir:1,rot:-q*20});}}]}),hud:0})],
 [K('proximite',1.75,-.1),cabine({v:0,col:COL,persos:[t=>HE({ex:'choc',lean:.02})],cam:[{z:1.04},{x:540,y:860,z:1.18}]})]],
 tags([['MÊME À DEUX PAS DE CHEZ TOI','alerte',.3]])),
// 4. une place, une ceinture
plans3([[0,banc3({col:COL,persos:[t=>MIS(1,(t-.5)/.4,0,PE('femme',215,245,700,{ex:'sourire'})),t=>MIS(1,(t-.9)/.4,0,PE('enfant',545,190,890,{ex:'sourire'})),t=>MIS(-1,(t-1.3)/.4,0,PE('ami',870,245,700,{ex:'sourire'}))],cam:[{z:1},{z:1.05}]})],
 [K('ceinture',3.0,-.3),banc3({col:COL,persos:[t=>MIS(1,1,.55+.45*Math.sin(TNOW*5),PE('femme',540,330,630,{ex:'sourire'}))],cam:[{x:540,y:1000,z:1.05},{x:540,y:1060,z:1.16}]})]],
 tags([['POUR CHAQUE OCCUPANT','info',.4,K('propre',1.9,-.35)],['UNE PLACE, UNE CEINTURE','oui',K('propre',1.9,-.2)]])),
// 5. enfants : siège adapté
plans3([[0,banc3({col:COL,persos:[t=>SANS(PE('enfant',540,250,820,{ex:'neutre'}))],cam:[{z:1},{z:1.05}]})],
 [K('dispositif',1.6,-.2),banc3({col:COL,surSiege:(c)=>reh3(c,540,770,255),persos:[t=>MIS(1,(t-.4)/.4,0,PE('enfant',540,255,770,{ex:'sourire'}))],cam:[{z:1.03},{x:540,y:1000,z:1.12}],hud:(c,t)=>tampon3(c,850,640,120,'oui',t-1.0)})]],
 tags([['POUR LES ENFANTS','info',.2,K('dispositif',1.6,-.2)],['UN SIÈGE ADAPTÉ À LEUR TAILLE','oui',K('dispositif',1.6,-.05)]])),
// 6. vérifier avant de démarrer
plans3([[0,cabine({v:0,col:COL,volant:0,persos:[t=>HE({turn:.65*ease(clamp((t-.1)/.4)),gaze:[.8,0],ex:'sourire'})],cam:[{z:1.02},{x:540,y:880,z:1.1}]})],
 [K('passagers',1.0,-.1),banc3({col:COL,surSiege:(c)=>reh3(c,545,860,195),persos:[MIS(1,1,0,PE('femme',215,245,700,{ex:'sourire'})),MIS(1,1,0,PE('enfant',545,195,860,{ex:'sourire'})),MIS(-1,1,0,PE('ami',870,245,700,{ex:'sourire'}))],cam:[{z:1},{z:1.04}],hud:(c,t)=>{[190,540,890].forEach((x,i)=>tampon3(c,x,560,80,'oui',t-.3-i*.3));}})],
 [K('demarrer',2.6,-.4),auVolant({who:'heros',vit:t=>.1*t,monde:t=>({ville:1,v:t*4})})]],
 tags([['VÉRIFIE QUE TOUS SONT ATTACHÉS','oui',.4,K('demarrer',2.6,-.4)],['AVANT DE DÉMARRER','oui',K('demarrer',2.6,-.25)]])),
// 7. l'airbag ne suffit pas
plans3([[0,planche3({},(c,t)=>{temoin3(c,540,860,1.5,1,0);ex3p(c,800,620,130,t-.7);})],
 [K('dispense',1.4,-.1),cabine({v:0,col:COL,volant:0,persos:[t=>HE({ceinture:false,avant:ceinB3(1,(t-.5)/.4),ex:mixEx('neutre','sourire',seg(t,.7,1))})],cam:[{z:1.02},{x:540,y:900,z:1.1}],hud:(c,t)=>tampon3(c,850,620,120,'oui',t-1.0)})]],
 tags([['L’AIRBAG NE SUFFIT PAS','alerte',.3]])),
// 8. on ne démarre pas
plans3([[0,cabine({v:0,col:COL,volant:0,persos:[t=>HE({ex:'ferme',turn:.4,gaze:[.6,0],tilt:Math.sin(clamp((t-.3)/1.1)*Math.PI*4)*.04,R:leve(t,.1,{to:[.8,.7],hand:'paume',ang:-1.45})})],cam:[{z:1.02},{x:540,y:900,z:1.1}]})],
 [K('tant',1.75,-.15),banc3({col:COL,persos:[t=>MIS(1,1,0,PE('femme',300,280,670,{ex:'neutre',turn:.4,gaze:[.7,0]})),t=>MIS(-1,(t-1.1)/.4,0,PE('ami',780,280,660,{ex:mixEx('ferme','sourire',seg(t,1.2,1.6))}))],cam:[{z:1},{z:1.06}]})]],
 tags([['ON NE DÉMARRE PAS','non',.25,K('tant',1.75,-.15)],['TANT QUE CHACUN N’EST PAS ATTACHÉ','oui',K('tant',1.75)]])),
// 9. projeté vers l'avant
plans3([[0,banc3({col:COL,v:14,persos:[t=>SANS(PE('ami',540,310,650,{ex:'neutre',...CROISE}))],cam:[{z:1},{z:1.05}]})],
 [K('xprojete',2.6,-.35),cabine({v:t=>8,col:COL,yc:1640,volant:0,persos:[t=>{const q=ease(clamp((t-.35)/.4));return {who:'ami',x:540,u:lerp(170,250,q),haut:lerp(700,590,q),conduit:false,ceinture:false,ex:mixEx('neutre','choc',seg(t,.25,.45)),lean:0,R:leve(t,.3,{to:[1.0,.5],hand:'open',ang:-1.0},false,.35),L:leve(t,.3,{to:[-1.0,.5],hand:'open',ang:-2.14},true,.35)};},t=>({who:'heros',x:800,u:250,haut:690,ex:mixEx('neutre','choc',seg(t,.35,.6)),turn:-.2*seg(t,.4,.7)}),t=>({who:'femme',x:280,u:245,haut:705,conduit:false,sens:-1,ex:mixEx('neutre','choc',seg(t,.35,.6)),turn:.2*seg(t,.4,.7)})],cam:[{z:1},{x:540,y:900,z:1.12}]})]],
 tags([['SANS CEINTURE À L’ARRIÈRE','alerte',.2,K('xprojete',2.6,-.35)],['IL PEUT BLESSER CEUX DEVANT','non',K('blesser',3.6,-.2)]])),
// 10. épaule et bassin
plans3([[0,banc3({col:COL,persos:[t=>MIS(1,1,.5+.5*Math.sin(TNOW*5),PE('femme',540,340,620,{ex:'sourire'}))],cam:[{z:1.02},{x:540,y:1040,z:1.14}],hud:(c,t)=>tampon3(c,860,620,120,'oui',t-1.6)})],
 [K('jamais',2.3,-.15),banc3({col:COL,persos:[t=>SANS({...PE('femme',540,340,620,{ex:'doute'}),avant:ceinB3(1,1,0,'bras')})],cam:[{x:540,y:1000,z:1.06},{x:540,y:1040,z:1.14}],hud:(c,t)=>tampon3(c,860,620,130,'non',t-.35)})]],
 tags([['SUR L’ÉPAULE ET LE BASSIN','oui',.4,K('jamais',2.3,-.15)],['JAMAIS SOUS LE BRAS NI DANS LE DOS','non',K('jamais',2.3)]])),
// 11. jamais sur les genoux
plans3([[0,banc3({col:COL,persos:[t=>MIS(1,1,0,PE('femme',540,320,640,{ex:'neutre'})),t=>SANS(PE('enfant',560,195,950,{ex:'sourire'}))],cam:[{z:1},{x:540,y:1000,z:1.1}],hud:(c,t)=>tampon3(c,850,640,140,'non',t-V3(K('xgenoux',2.1,-1.2)))})],
 [K('xgenoux',2.1,.35),banc3({col:COL,surSiege:(c)=>reh3(c,760,820,220),persos:[MIS(1,1,0,PE('femme',300,280,670,{ex:'sourire',turn:.3})),MIS(-1,1,0,PE('enfant',760,220,820,{ex:'rire'}))],cam:[{z:1},{z:1.05}],hud:(c,t)=>tampon3(c,760,590,100,'oui',t-.4)})]],
 tags([['UN ENFANT SUR LES GENOUX ?','alerte',.2,K('xgenoux',2.1,-1.1)],['JAMAIS','non',K('xgenoux',2.1,-1.0)]])),
// 12. rappeler la règle calmement
plans3([[0,cabine({v:0,col:COL,volant:0,persos:[t=>HE({turn:.45,gaze:[.6,0],talk:1,ex:'sourire',R:leve(t,.2,{to:[.8,.95],hand:'open',ang:-.9})})],cam:[{z:1.02},{x:540,y:900,z:1.12}]})],
 [K('tant12',1.8,-.1),banc3({col:COL,persos:[t=>SANS({...PE('ami',540,310,650,{ex:mixEx('ferme','sourire',seg(t,1.3,1.7))}),avant:ceinB3(1,(t-1.2)/.45)})],cam:[{z:1},{x:540,y:940,z:1.08}]})],
 [K('voiture12',3.9,-.1),profil({sol:1210,ech:200,v:t=>2.6*t*t,ville:1,glissiere:false,d:(c,t,Y,E,d,D)=>autoPr3(c,540,Y+60,E,COL,{rot:D/.345})})]],
 tags([['RAPPELLE LA RÈGLE, CALMEMENT','oui',.3,K('tant12',1.8,-.1)],['PAS ATTACHÉ ? ON NE PART PAS','oui',K('tant12',1.8,.05)]])),
// 13. fin
fin3('heros',{fond:'quartier',lum:'jour'},[['Même un trajet court','alerte'],['Une place, une ceinture chacun','oui'],['Enfants : dispositif adapté','oui'],['Tout le monde attaché avant de démarrer','oui']]),
];
