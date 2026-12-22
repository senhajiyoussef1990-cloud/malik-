/* STYLE3 OUTILS3 */
['chaleur','chaud','intenses','soif'].forEach(w=>RED_W.add(w));['frais','bois','eau','légers','rafraîchis','ombragées','emporte'].forEach(w=>GREEN_W.add(w));RED_W.delete('eau');
fonds3(['salon','jardin','cuisine','quartier','foret','routejour']);
const HE=(o={})=>PE('ete3',540,330,690,o),SU=(n=4)=>(c,R)=>sueur3(c,R.cou[0],R.cou[1]-.7*R.u,R.u*1.25,n);
const SCENES=[
// 1. accroche
plans3([[0,gros({fond:'salon',flou:7,lum:'chaud',cam:[{z:1},{z:1.07}],hud:chaud3(.9)},(c,t)=>{thermo3(c,540,1010,1.5,lerp(.45,1,ease(clamp((t-.2)/1.8))));})],
 [2.3,plan3({fond:'salon',flou:7,lum:'chaud',cam:[{z:1},{z:1.07}],persos:[t=>HE({ex:'mal',gaze:[0,.3],apres:SU()})],hud:chaud3(.8)})]],
 (c,t)=>accroche3(c,t,['une vague de chaleur','rendait ton logement','étouffant ?'],300)),
// 2. la chaleur ; chercher un lieu frais
plans3([[0,plan3({fond:'salon',flou:3,lum:'chaud',cam:[{z:1},{z:1.06}],persos:[t=>HE({u:290,haut:690,ex:'mal',R:{to:[.74+.05*Math.sin(TNOW*11),-.05],hand:'grip',ang:-1.7,av:.5,objet:(c,p,an,u)=>{ob3(c,p[0],p[1],.0026*u,-.35+.3*Math.sin(TNOW*11),()=>{for(let i=0;i<7;i++)plg3(c,[[0,0],[-150+i*43,-190-20*Math.sin(i*.52)],[-107+i*43,-196-20*Math.sin(i*.52)]],i%2?'#ff8a3c':'#ffd35c');});}},apres:SU()})],hud:chaud3(.8)})],
 [K('chaleur2',2.4,-.1),maisonC3({ciel:(c)=>soleil3(c,880,330,80),persos:[t=>({who:'ete3',x:460,sol:1374,ex:'mal'})],hud:(c,t)=>{c.save();c.globalAlpha=.32+.1*Math.sin(TNOW*4);c.fillStyle='#ff5a20';c.fillRect(90,640,905,740);c.restore();thermo3(c,900,1230,.62,.97);}})],
 [K('frais',5.24,-1.05),plan3({fond:'foret',flou:1,lum:'jour',cam:[{x:540,y:1000,z:1.02},{x:540,y:960,z:1.09}],persos:[t=>HE({who:'ete3',u:230,haut:800,walk:(TNOW*1.4)%1,ex:'sourire'})],hud:(c,t)=>tampon3(c,860,600,110,'oui',t-.7)})]],
 tags([['LA CHALEUR DEVIENT INSUPPORTABLE','alerte',.3,K('frais',5.24,-1.05)],['CHERCHE UN LIEU PLUS FRAIS','oui',K('frais',5.24,-1.0)]])),
// 3. boire
plans3([[0,plan3({fond:'cuisine',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HE({ex:'neutre',R:leve(t,.25,{to:[.2,.02],hand:'grip',ang:-2.1,av:.4},false,.6),apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u*1.05,'grip',P3.ete3,1);}})].map(f=>t=>{const p=f(t);const R0=p.R;p.R={...R0,objet:(c,q,an,u)=>verre3(c,q[0]-.05*u,q[1]+.12*u,.0014*u,.75)};return p;})})],
 [K('soif',1.91,-.55),gros({fond:'cuisine',flou:9,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:860,my:600,tm:.5},(c,t)=>{ob3(c,400,1330,1.9,0,()=>eauB3(c,0,0,1,1));verre3(c,690,1330,1.35,clamp(.2+t*.7));})]],
 tags([['SANS ATTENDRE LA SOIF','oui',.3]])),
// 4. pas d'effort aux heures chaudes
plans3([[0,plan3({fond:'quartier',flou:2,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HE({u:240,haut:760,walk:(TNOW*2.6)%1,ex:'mal',apres:SU()})],hud:(c,t)=>{chaud3(.7)(c,t);tampon3(c,850,620,120,'non',t-.9);}})],
 [K('intenses',1.6,.75),gros({fond:'quartier',flou:8,lum:'jour',cam:[{z:1},{z:1.07}],hud:chaud3(.8)},(c,t)=>{soleil3(c,540,860,215);})]],
 tags([['ÉVITE','alerte',.2]])),
// 5. vêtements légers, front et cou
plans3([[0,gros({fond:'salon',flou:7,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{habit3(c,540,930,1.45,[120,205,240],[60,140,185],{});})],
 [K('rafraichis5',1.55,-.1),plan3({fond:'salon',flou:6,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HE({ex:'neutre',R:leve(t,.05,{to:[.3,-.52],hand:'rest',ang:-2.2,av:.12,objet:(c,p,an,u)=>{ob3(c,p[0]-.2*u,p[1]-.04*u,.0021*u,-.15,()=>{const q=new Path2D();q.roundRect(-150,-46,300,96,30);forme(c,q,'#dff2fb','#5ba3c4',10);for(const X of [-90,-20,50])dr(c,X,-20,44,10,'#9fd2e8',5);});}},false,.45),apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'rest',P3.ete3,1);}})]})],
 [K('cou',3.21,-.35),plan3({fond:'salon',flou:6,lum:'jour',cam:[{z:1.06},{z:1.12}],persos:[t=>HE({ex:'sourire',R:{to:[.04,.16],hand:'rest',ang:-2.7,av:.6,objet:(c,p,an,u)=>{ob3(c,p[0]-.12*u,p[1],.0019*u,.5,()=>{const q=new Path2D();q.roundRect(-120,-46,240,96,30);forme(c,q,'#dff2fb','#5ba3c4',10);for(const X of [-70,0])dr(c,X,-20,44,10,'#9fd2e8',5);});}},apres:(c,R)=>{const h=R.R;if(h)main3(c,h.W[0],h.W[1],h.ang,R.u,'rest',P3.ete3,1);}})],hud:(c,t)=>tampon3(c,860,620,105,'oui',t-.4)})]],
 tags([['RAFRAÎCHIS-TOI','oui',K('rafraichis5',1.55,0)]])),
// 6. à l'ombre
plans3([[0,plan3({fond:'jardin',flou:1,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HE({u:240,haut:760,walk:(TNOW*1.5)%1,ex:'inquiet'})],hud:chaud3(.5)})],
 [K('ombragees',2.39,-.75),plan3({fond:'jardin',flou:1,lum:'jour',cam:[{x:540,y:1000,z:1.02},{x:540,y:980,z:1.08}],derriere:(c)=>{c.save();c.translate(570,1560);c.scale(1.05,1.05);dr(c,-46,-900,92,900,'#7a4a2c',20);for(const [X,Y,r] of [[-280,-900,210],[270,-920,220],[0,-1060,270],[-120,-820,180],[150,-810,190]])boule3(c,X,Y,r);c.restore();c.fillStyle='rgba(20,50,40,.35)';c.beginPath();c.ellipse(560,1590,470,90,0,0,TAU);c.fill();},persos:[t=>HE({x:350,u:205,haut:860,ex:'sourire'})],hud:(c,t)=>tampon3(c,860,640,105,'oui',t-.5)})]],
 tags([['SI TU DOIS SORTIR','info',.2,K('ombragees',2.39,-.75)],['SI TU DOIS SORTIR','oui',K('ombragees',2.39,-.75)]])),
// 7. emporter de l'eau
plans3([[0,plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>HE({ex:'sourire',R:{to:[.52,.5],hand:'grip',ang:-1.75,objet:(c,p,an,u)=>eauB3(c,p[0],p[1]+.42*u,.0027*u,1)}})]})],
 [K('deplacement7',2.4,-.35),profil({temps:'jour',sol:1200,v:14,ech:205,d:(c,t,Y,E)=>autoPr3(c,540,Y+60,E,'bleu',{rot:ROT(14)}),hud:(c,t)=>{soleil3(c,860,560,80);}})]],
 tags([['LONG DÉPLACEMENT','info',.25]])),
// 8. fin
fin3('ete3',{fond:'jardin',lum:'jour'},[['Trop chaud chez toi : va au frais','oui'],['Bois sans attendre la soif','oui'],['Pas d’effort aux heures chaudes','alerte'],['Vêtements légers, ombre, eau','oui']]),
];
