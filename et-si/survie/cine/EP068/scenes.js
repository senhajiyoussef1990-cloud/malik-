/* STYLE3 OUTILS3 */
['secousses','tomber','fenêtres','répliques','flammes','endommagé'].forEach(w=>RED_W.add(w));['table','tête','torse','accroupis-toi','mur'].forEach(w=>GREEN_W.add(w));
fonds3(['salon','piece','quartier','jardin']);
const S1=t=>clamp(t/.15),AM=(o={})=>PE('ami',540,330,690,o);
// sous la table : plateau devant, personnage accroupi entre les pieds
const SOUS=(o={})=>tremble(plan3({fond:'salon',flou:3,lum:'jour',cam:o.cam||[{z:1},{z:1.05}],par:1,persos:[t=>({...accroupi3('ami',540,1640,o.u||205,{ex:'peur',gaze:[.5*Math.sin(TNOW*2),-.3],...(typeof o.p==='function'?o.p(t):o.p||{})})})],devant:(c,t)=>{peint3(c,f=>table3(f,540,790,1.06,{w:300,h:800}),LUM3.jour,400);if(o.sur)o.sur(c,t);},hud:o.hud}),o.f??1);
// >>> ajouts
["dehors", "ascenseur", "verre", "gaz"].forEach(w=>RED_W.add(w));["chaussures", "solides", "secours"].forEach(w=>GREEN_W.add(w));fonds3(["cuisine"]);
// <<< ajouts
const SCENES=[
// 1. accroche
plans3([[0,tremble(maisonC3({persos:[t=>({who:'ami',x:440,sol:1374,ex:'peur'})],rez:(c)=>etagere3(c,260,1374,.36,0,.03*Math.sin(TNOW*30))}),1.6)],
 [2.3,tremble(plan3({fond:'salon',flou:8,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>AM({ex:'peur',gaze:[.8*Math.sin(t*5),-.3],R:{to:[.8,.55],hand:'open',ang:-1.2},L:{to:[-.8,.55],hand:'open',ang:-1.94}})]}),1)]],
 (c,t)=>accroche3(c,t,['la terre tremblait','pendant que tu étais chez toi ?'])),
// 2. les objets tombent
plans3([[0,tremble(gros({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>{etagere3(c,360,1420,1.02,clamp((t-1.0)/1.6),.025*Math.sin(TNOW*30));ob3(c,820,1420,1,.03*Math.sin(TNOW*27),()=>pot3(c,0,0,1.1));}),1.2)],
 [K('protege2',2.9,-.1),tremble(plan3({fond:'salon',flou:6,lum:'jour',cam:[{z:1},{z:1.07}],persos:[t=>AM({ex:'peur',dip:.3*ease(clamp(t/.5)),R:leve(t,.05,{to:[.36,-.6],hand:'rest',ang:-2.3},false,.35),L:leve(t,.05,{to:[-.36,-.6],hand:'rest',ang:-.84},true,.35)})]}),1)]],
 tags([['LES OBJETS TOMBENT','alerte',K('meubles',.36,0),K('protege2',2.9,-.1)],['PROTÈGE-TOI PENDANT LES SECOUSSES','oui',K('protege2',2.9,0)]])),
// 3. sous une table robuste, s'y tenir
plans3([[0,SOUS()],
 [K('maintiens3',2.0,-.1),SOUS({cam:[{x:540,y:1120,z:1.08},{x:540,y:1120,z:1.16}],p:{R:{to:[1.36,.15],hand:'grip',ang:-.7},L:{to:[-1.36,.15],hand:'grip',ang:-2.44},ex:'inquiet'},hud:(c,t)=>tampon3(c,860,560,110,'oui',t-.5)})]],
 tags([['ABRITE-TOI','oui',.25]])),
// 4. protéger tête et torse
plans3([[0,SOUS({cam:[{x:540,y:1060,z:1.05},{x:540,y:1060,z:1.12}],sur:(c,t)=>{for(const [i,x,col] of [[0,300,'#e5484d'],[1,760,'#2f8fe0'],[2,520,'#ffb020']]){const q=t-.5-i*.7;if(q<0||q>1.1)continue;const h=.28,y=q<h?lerp(-100,690,(q/h)**2):690-160*Math.sin(Math.min(1,(q-h)/.5)*Math.PI)+(q>h+.5?(q-h-.5)*1600:0),X=x+(q>h?(q-h)*(i%2?420:-420):0);ob3(c,X,y,1,q*6,()=>{const p=new Path2D();p.roundRect(-46,-34,92,68,10);forme(c,p,col,c3mel(col,.55),9);});}}})]],
 tags([['PROTÈGE','oui',K('tete',.8,-.4)]])),
// 5. pas de meuble : mur intérieur, loin des fenêtres
plans3([[0,tremble(plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>AM({ex:'inquiet',gaze:[.9*Math.sin(t*3.4),.2],turn:.3*Math.sin(t*3.4)})]}),1)],
 [K('accroupis',2.36,-.2),tremble(plan3({fond:'piece',flou:1,lum:'jour',cam:[{x:540,y:1000,z:1.02},{x:560,y:1050,z:1.1}],persos:[t=>accroupi3('ami',560,1500,225,{ex:'peur',gaze:[0,.4]})],hud:(c,t)=>tampon3(c,860,600,105,'oui',t-.6)}),1)],
 [K('fenetres',4.57,-.35),tremble(gros({fond:'salon',flou:8,lum:'jour',cam:[{z:1},{z:1.05}],marque:'non',mx:860,my:560,tm:.45},(c,t)=>{fenetre3(c,540,880,1.25,{k:1,ciel:[[0,'#3f9fe8'],[1,'#cdeefb']]});const k=clamp((t-.25)/.15);if(k>0){c.save();c.strokeStyle='#fff';c.lineWidth=7;c.globalAlpha=k;for(const [x,y] of [[430,760],[690,980]])for(let i=0;i<9;i++){const a=i*TAU/9+.3,L=90+(i%3)*50;c.beginPath();c.moveTo(x,y);c.lineTo(x+Math.cos(a)*L*.5,y+Math.sin(a)*L*.5+8);c.lineTo(x+Math.cos(a+.15)*L,y+Math.sin(a+.15)*L);c.stroke();}c.restore();}}),1.2)]],
 tags([['PAS DE MEUBLE SOLIDE ?','alerte',.25,K('accroupis',2.36,-.2)],['PAS DE MEUBLE SOLIDE ?','oui',K('accroupis',2.36,-.2),K('fenetres',4.57,-.35)]])),
// 6. répliques, pas de flammes
plans3([[0,tremble(plan3({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>AM({ex:mixEx('inquiet','peur',seg(t,1.9,2.1)),gaze:[0,-.5]})]}),t=>t>2.0&&t<2.9?1.2:0)],
 [K('flammes',3.27,-.65),gros({fond:'salon',flou:10,lum:'chaud',cam:[{z:1},{z:1.06}],marque:'non',mx:830,my:640,tm:.6},(c,t)=>bougie3(c,540,1240,1.9))]],
 tags([['APRÈS LES SECOUSSES','alerte',.25]])),
// 7. bâtiment endommagé
plans3([[0,gros({fond:'jardin',flou:0,lum:'jour',cam:[{x:440,y:1000,z:1.2},{x:430,y:960,z:1.3}]},(c,t)=>{fissure3(c,120,880,.8,.1,clamp(t/.8));fissure3(c,360,960,.7,-.3,clamp((t-.2)/.8));fissure3(c,250,700,.5,.5,clamp((t-.3)/.8));})],
 [K('retourne7',2.85,-.2),plan3({fond:'jardin',flou:4,lum:'jour',cam:[{z:1},{z:1.05}],persos:[t=>AM({ex:'inquiet',u:300,haut:690,R:{to:[.62,.3],hand:'open',ang:-1.4},L:{to:[-.62,.3],hand:'open',ang:-1.74}})],hud:(c,t)=>tampon3(c,850,620,110,'non',t-.3)})],
 [K('evaluation7',4.0,-.3),plan3({fond:'jardin',flou:2,lum:'jour',cam:[{z:1},{z:1.06}],persos:[t=>PE('ouvrier',610,250,730,{ex:'neutre',turn:-.35,gaze:[-.7,.2],L:{to:[-.45,.9],hand:'grip',ang:-1.1,objet:(c,p,an,u)=>{ob3(c,p[0]-.05*u,p[1]-.2*u,.0032*u,-.1,()=>{const b=new Path2D();b.roundRect(-130,-170,260,340,16);forme(c,b,'#b97c4d','#54301a',10);dr(c,-104,-130,208,280,'#fff',6);for(let i=0;i<4;i++)dr(c,-80,-100+i*56,160,14,'#b9c4d2',6);dr(c,-44,-190,88,40,'#8a95a4',10);});}}})]})]],
 tags([])),
// >>> ajouts
// ni dehors, ni ascenseur
plans3([[0,tremble(maisonC3({cam:[{x:540,y:1000,z:1.05},{x:480,y:1050,z:1.12}],persos:[t=>({who:'ami',x:lerp(660,300,clamp(t/2.2)),sol:1374,turn:-.6,walk:(TNOW*2.2)%1,ex:'peur'})],hud:(c,t)=>tampon3(c,850,560,120,'non',t-.8)}),1.2)],
 [K('b1',2.4,-.15),tremble(gros({fond:'piece',flou:6,lum:'jour',cam:[{z:1},{z:1.05}],marque:'non',mx:470,my:940,tm:.4},(c,t)=>ascenseur3(c,470,1500,1.15,.55+.05*Math.sin(TNOW*20))),1)]],
 tags([['PENDANT LES SECOUSSES','alerte',.2]])),
// chaussures solides, verre
plans3([[0,gros({fond:'salon',flou:7,lum:'jour',cam:[{z:1},{z:1.06}],marque:'oui',mx:850,my:620,tm:1.0},(c,t)=>{const y=(1-eout(clamp(t/.4)))*-200;godasse3(c,330,1080+y,1.15);godasse3(c,640,1270+y,1.25);})],
 [K('b2',4.0,-1.2),gros({fond:'salon',flou:5,lum:'jour',cam:[{z:1},{z:1.05}]},(c,t)=>{dr(c,-200,1180,1500,1000,'#b98a5e');for(let i=0;i<6;i++)dr(c,-200,1180+i*130,1500,7,'#94683f');eclats3(c,540,1470,900,24);const q=ease(clamp((t-.2)/.7));godasse3(c,470,lerp(980,1400,q),1.3);if(q>.95)eclats3(c,780,1560,520,8);})]],
 tags([['QUAND ELLES S’ARRÊTENT','info',.2,K('b2',4.0,-1.2)],['DES CHAUSSURES SOLIDES','oui',K('b2',4.0,-1.1)]])),
// odeur de gaz
plans3([[0,gros({fond:'cuisine',flou:6,lum:'jour',cam:[{z:1},{z:1.06}]},(c,t)=>gaz3(c,540,1200,1.2,clamp(t/.6)))],
 [K('b3',2.3,-.75),gros({fond:'cuisine',flou:9,lum:'jour',cam:[{z:1},{z:1.05}],marque:'non',mx:800,my:640,tm:.35},(c,t)=>interr3(c,540,960,1.6,0))],
 [K('b4',3.6,-.15),gTel('jardin','112',{lum:'jour'})]],
 tags([['UNE ODEUR DE GAZ','alerte',.2,K('b3',2.3,-.75)],['SORS SANS TOUCHER AUX INTERRUPTEURS','alerte',K('b3',2.3,-.7),K('b4',3.6,-.15)],['PRÉVIENS LES SECOURS','oui',K('b4',3.6,-.05)]])),
// <<< ajouts
// 8. fin
fin3('ami',{fond:'salon',lum:'jour'},[['Sous une table solide, tiens-la','oui'],['Protège ta tête et ton torse','oui'],['Sinon : mur intérieur, loin des fenêtres','oui'],['Après : répliques, pas de flammes','alerte']]),
];
