/* STYLE3 OUTILS3 */
['glace','verglas','brusques','brutaux','contrôle'].forEach(w=>RED_W.add(w));
['modère','distance','prépare','reporter'].forEach(w=>GREEN_W.add(w));
fonds3(['route','salon','hiver']);
const G='verglas',auto=(x,z,col,o={})=>({x,z:typeof z==='function'?z:()=>z,d:(c,X,y,s)=>autoAr3(c,X,y,s,col,o)});
const HI=(o={})=>({who:'hiver',x:540,u:350,haut:575,...o});
// plaque de glace en gros plan sur le bitume
const glaceGros=(k=1)=>(c,t)=>{const P=new Path2D();P.moveTo(130,900);P.bezierCurveTo(230,700,480,740,620,700);P.bezierCurveTo(860,650,1010,820,960,980);P.bezierCurveTo(920,1160,680,1140,520,1190);P.bezierCurveTo(330,1230,60,1120,130,900);c.save();c.globalAlpha=k;forme(c,P,lg(c,0,680,0,1200,[[0,'#eaf7ff'],[1,'#a9d4ee']]),'rgba(255,255,255,.95)',14);c.save();c.clip(P);c.strokeStyle='rgba(90,150,195,.65)';c.lineWidth=7;c.lineCap='round';for(const L of [[[300,860],[430,900],[520,1010],[640,1040]],[[430,900],[560,850],[700,870],[830,800]],[[520,1010],[430,1090]],[[700,870],[760,980],[880,1010]]]){c.beginPath();L.forEach((p,i)=>i?c.lineTo(...p):c.moveTo(...p));c.stroke();}c.fillStyle='rgba(255,255,255,.7)';const x=-300+((TNOW*420)%2200);c.beginPath();c.moveTo(x,600);c.lineTo(x+90,600);c.lineTo(x-120,1300);c.lineTo(x-210,1300);c.fill();c.restore();c.restore();};
const bitume=(c,t)=>{c.fillStyle=lg(c,0,0,0,1920,[[0,'#6d7a90'],[1,'#3d4558']]);c.fillRect(-200,-200,1500,2400);for(let i=0;i<260;i++){const r=mulberry(i+9);c.fillStyle=r()<.5?'rgba(255,255,255,.09)':'rgba(10,14,28,.16)';c.beginPath();c.arc(r()*1400-150,r()*2100-80,3+r()*9,0,TAU);c.fill();}c.fillStyle='rgba(240,246,252,.9)';c.save();c.translate(870,900);c.rotate(.12);c.fillRect(60,-1300,90,2600);c.restore();};
// pont vu de profil
const pont=(c,t,Y,E,d,D)=>{};
const SCENES=[
// 1. accroche
plans3([[0,poursuite({col:'rouge',z:4.8,x:t=>.55*Math.sin(t*3.2),lacet:t=>1.2*Math.cos(t*3.2),monde:{temps:G,v:16},etat:{feux:1,stop:1}})],
 [1.6,cabine({temps:G,col:'rouge',yc:1640,persos:[{who:'hiver',x:540,u:310,haut:705,ex:'inquiet'}],cam:[{z:1},{x:540,y:960,z:1.06}]})]],
 (c,t)=>accroche3(c,t,['la route devenait','verglacée ?'])),
// 2. humide ? non, de la glace
plans3([[0,auVolant({who:'hiver',vit:.5,monde:t=>({temps:G,v:18,objets:[auto(0,()=>24,'gris',{feux:1})]})})],
 [K('pourtant',2.6,-.2),plan3({par:1,vig:.3,cam:[{z:1},{z:1.1}],fond:(c,t)=>bitume(c,t),devant:(c,t)=>glaceGros(ease(clamp((t-.7)/1)))(c,t),hud:null})]],
 tags([['LA ROUTE SEMBLE HUMIDE','info',K('humide',2.0,-1.1),K('pourtant',2.6,-.1)],['C’EST PEUT-ÊTRE DE LA GLACE','alerte',K('pourtant',2.6,.7)]])),
// 3. ponts et zones d'ombre
plans3([[0,profil({temps:G,sol:960,ech:150,v:7,glissiere:false,cam:[{z:1},{x:540,y:980,z:1.06}],d:(c,t,Y,E)=>{const y=Y+150;c.fillStyle='#8fb0cf';c.fillRect(-300,y,1800,1100);c.fillStyle='#c9dcec';for(let i=0;i<10;i++){c.beginPath();c.ellipse(i*170-100,y+330+(i%4)*70,90,11,0,0,TAU);c.fill();}for(let i=0;i<4;i++){const x=MD(i*560-TNOW*7*E,2240)-450;const p=new Path2D();p.rect(x,y+70,110,700);forme(c,p,'#aab4c2','#6d7888',10);dr(c,x-60,y+60,230,54,'#97a3b2',10);}const p=new Path2D();p.rect(-320,y-14,1840,92);forme(c,p,'#b9c3cf','#6d7888',10);dr(c,-320,y-24,1840,18,'#fff');for(let i=0;i<26;i++){const x=i*74-280;pol(c,[[x,y+78],[x+20,y+78],[x+10,y+78+24+(i*37%5)*9]],'rgba(225,243,255,.95)');}autoPr3(c,540,Y+92,E*1.05,'rouge',{rot:ROT(7)});c.strokeStyle='#8a95a4';c.lineWidth=12;c.beginPath();c.moveTo(-300,Y+20);c.lineTo(1500,Y+20);c.stroke();for(let i=0;i<14;i++)dr(c,MD(i*150-TNOW*7*E,2100)-400,Y+20,12,120,'#8a95a4');}})],
 [K('ombrages',1.15,-.15),auVolant({who:'hiver',vit:.45,monde:t=>({temps:G,v:13,sol:(c,{bande,X,Y,D})=>{c.fillStyle='rgba(30,44,86,.42)';for(let i=0;i<8;i++){const z0=i*9-(D%9)+1.4;const a=Math.max(1.3,z0),b=Math.max(1.3,z0+6);if(b<=1.3)continue;c.beginPath();c.moveTo(X(-7,a),Y(a));c.lineTo(X(4,a),Y(a));c.lineTo(X(4,b),Y(b));c.lineTo(X(-7,b),Y(b));c.fill();}},repete:[{pas:4,n:16,x:(z,i)=>i%2?5.6:-9,d:(c,x,y,s,i)=>arbre3(c,x,y,s*1.25,TEMPS3.verglas,i)}]})})],
 [K('verglas3',3.7,-.25),signal([{k:'neige',x:540,y:800,s:420}],{temps:G,monde:{}})]],
 tags([['ATTENTION PARTICULIÈRE','alerte',K('ponts',.38,-.2)]])),
// 4. modérer avant ces zones
plans3([[0,ralentir({temps:G,monde:{},de:.6,a:.26,lim:.4,dur:1.3})],
 [K('avant4',1.0,.35),auVolant({who:'hiver',vit:t=>.34-.04*t,monde:t=>({temps:G,v:9,objets:[fixe(5,t,2,6,9,panneau('neige')),auto(0,()=>26,'gris',{feux:1})]})})],
 [K('adherence',3.2,-.3),poursuite({col:'rouge',z:4.6,x:t=>.5*Math.sin(t*3.4),lacet:t=>1.2*Math.cos(t*3.4),monde:{temps:G,v:14},etat:{feux:1,stop:1}})]],
 tags([['MODÈRE TON ALLURE','oui',.1,K('avant4',1.0,.35)],['AVANT CES ZONES','oui',K('avant4',1.0,.45),K('adherence',3.2,-.3)]])),
// 5. plus de distance
plans3([[0,dessus3({temps:G,v:7,voies:[0],L:[-3.9,3.9],ech:100,d:(c,t,M,E)=>{const q=ease(clamp((t-.4)/1.6)),y0=lerp(-.9,-6.1,q);autoDe3(c,...M(1.9,y0),E*.94,0,'gris');autoDe3(c,...M(1.9,4),E*.94,0,'rouge');if(t>.4)cote3(c,M(1.9,0)[0],M(0,1.75)[1],M(0,y0+2.3)[1],1,'#22a95a');}})],
 [K('anticiper5',2.7,-.3),auVolant({who:'hiver',vit:.32,monde:t=>({temps:G,v:9,objets:[auto(0,()=>19-t*1.4,'gris',{stop:t>.4,feux:1})]})})]],
 tags([['PLUS DE DISTANCE','oui',K('distance',1.08,-.4),K('anticiper5',2.7,-.3)],['ANTICIPE LEUR RALENTISSEMENT','oui',K('anticiper5',2.7,-.15)]])),
// 6. pas de geste brutal
plans3([[0,auVolant({who:'hiver',vit:.4,retro:false,cam:[{x:540,y:1240,z:1.1},{x:540,y:1280,z:1.2}],volant:t=>.75*Math.sin(t*5.5)*clamp(t*3),roulis:t=>.022*Math.sin(t*5.5-.5),monde:t=>({temps:G,v:13,cx:.6*Math.sin(t*5.5-.7)}),hud:(c,t)=>tampon3(c,540,640,140,'non',t-V3(K('volant',1.5,-.3)))})],
 [K('accelerations',2.0,-.15),pied({who:'hiver',k:t=>.2+.8*clamp((t-.2)/.18),marque:'non',tm:.4})],
 [K('freinages',3.4,-.2),poursuite({col:'rouge',z:4.6,x:t=>.7*Math.sin(t*2.6),lacet:t=>2.2*Math.cos(t*2.6),monde:{temps:G,v:12},etat:{stop:1,feux:1},hud:(c,t)=>tampon3(c,840,640,130,'non',t-.35)})]],
 tags([['PAS DE COUP DE VOLANT','non',K('volant',1.5,-.9),K('accelerations',2.0,-.15)],['NI ACCÉLÉRATION, NI FREINAGE BRUTAL','non',K('accelerations',2.0)]])),
// 7. préparer tôt, surtout avant les virages
plans3([[0,pied({who:'hiver',k:.6,leve:t=>ease(clamp((t-.3)/.9))})],
 [K('notamment',2.4,-.3),auVolant({who:'hiver',vit:t=>.34-.05*t,volant:t=>.3*ease(clamp((t-.4)/1.3)),monde:t=>({temps:G,v:9,courbe:lerp(1.2,3.4,clamp(t/1.6)),objets:[fixe(-6.2,t,2.4,6,9,panneau('fleches',{sens:1,mat:1.5})),fixe(-6.2,t,3.5,6,9,panneau('fleches',{sens:1,mat:1.5}))]})})]],
 tags([['PRÉPARE-TOI TÔT','oui',.2,K('notamment',2.4,-.3)],['SURTOUT AVANT LES VIRAGES','oui',K('notamment',2.4,-.15)]])),
// 8. reporter le voyage
plans3([[0,plan3({fond:'hiver',lum:'aube',flou:2,cam:[{z:1},{x:540,y:1000,z:1.08}],devant:(c,t)=>{peint3(c,f=>{autoPr3(f,540,1290,215,'rouge',{});const n=P2('M-1.62 -1.36 Q-1.5 -1.72 -1.2 -1.68 L-.1 -1.7 Q.2 -1.68 .4 -1.34 Q-.6 -1.5 -1.62 -1.36 Z');f.save();f.translate(540,1290);f.scale(215,215);f.fillStyle='#fff';f.fill(n);f.fill(P2('M.8 -.98 Q1.3 -1.1 1.9 -.84 Q1.3 -.9 .8 -.92 Z'));f.restore();},LUM3.aube,420);neige3(150,2)(c,t);}})],
 [K('decision',2.0,-.2),plan3({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{x:540,y:1000,z:1.09}],persos:[(t)=>PE('heros',540,335,560,{ex:mixEx('neutre','sourire',seg(t,.8,1.6)),turn:-.1,R:leve(t,.3,{to:[.62,.3],hand:'grip',ang:-1.9,...TEL(null,-.25)})})]})]],
 tags([['CONDITIONS EXTRÊMES ?','alerte',.2,K('decision',2.0,-.2)],['REPORTE LE VOYAGE','oui',K('reporter',3.9,-.7)]])),
// 9. météo et état des routes
plans3([[0,plan3({fond:'salon',flou:4,lum:'jour',cam:[{z:1},{x:540,y:1000,z:1.08}],persos:[(t)=>PE('heros',540,335,560,{ex:'neutre',gaze:[.5,.7],turn:.12,tilt:.05,R:{to:[.62,1.0],hand:'grip',ang:-2.35,...TEL(null,-.1)}})]})],
 [K('consulte',1.0,-.1),gTel('salon','',{ecran:(e,t)=>{e.shadowColor='transparent';e.fillStyle='#1c3f7a';e.fillRect(-.2,-.4,.4,.8);e.save();e.scale(.001,.001);e.fillStyle='#fff';e.beginPath();for(const [x,y,r] of [[-60,-190,44],[0,-222,62],[62,-190,46],[0,-176,44]]){e.moveTo(x+r,y);e.arc(x,y,r,0,TAU);}e.fill();for(let i=0;i<5;i++){const q=MD(t*.7+i*.31,1);e.globalAlpha=1-q;flocon3(e,-80+i*40,-120+q*110,15,t);e.globalAlpha=1;}const on=clamp((t-V3(()=>1.0))/.25);e.fillStyle='rgba(255,255,255,.14)';e.beginPath();e.roundRect(-130,20,260,260,30);e.fill();pol(e,[[-86,270],[-22,60],[22,60],[86,270]],'#6b7280');e.fillStyle='#fff';for(const [y,h,w] of [[80,28,6],[130,38,9],[196,54,12]])e.fillRect(-w/2,y,w,h);e.save();e.translate(70,80);e.scale(on*62,on*62);signe3(e,0,0,1,'neige',{mat:0});e.restore();e.restore();}})]],
 tags([['AVANT DE PARTIR','info',.15,K('consulte',1.0,-.1)],['CONSULTE LA MÉTÉO','oui',K('consulte',1.0)]])),
// 10. dégager le givre
plans3([[0,gros({fond:'hiver',flou:13,lum:'jour',cam:[{z:1},{z:1.07}]},(c,t)=>{const P=new Path2D();P.moveTo(60,1240);P.lineTo(210,640);P.quadraticCurveTo(540,570,870,640);P.lineTo(1020,1240);P.quadraticCurveTo(540,1140,60,1240);P.closePath();forme(c,P,lg(c,0,600,0,1240,[[0,'#51709a'],[1,'#2b3f5e']]),'#1c2130',30);const q=clamp((t-.3)/2.2),G2=buf('givre3'),g=G2.getContext('2d');g.setTransform(c.getTransform());g.save();g.clip(P);g.fillStyle='#e9f5fd';g.fillRect(0,500,1080,800);for(let i=0;i<150;i++){const r=mulberry(i+4);g.strokeStyle=`rgba(150,195,225,${.35+.4*r()})`;g.lineWidth=4;const x=r()*1080,y=560+r()*700,a=r()*6;g.beginPath();for(let k=0;k<3;k++){g.moveTo(x-Math.cos(a+k*1.05)*22,y-Math.sin(a+k*1.05)*22);g.lineTo(x+Math.cos(a+k*1.05)*22,y+Math.sin(a+k*1.05)*22);}g.stroke();}g.restore();g.globalCompositeOperation='destination-out';g.lineWidth=170;g.lineCap='butt';g.lineJoin='round';const N=6,pos=u=>{const n=Math.min(N-1,Math.floor(u*N)),f=u*N-n,x=210+n*132,d=n%2?1-f:f;return [x-(d*40)*(1-n/2.5),lerp(1170,690,d)];};g.beginPath();for(let i=0;i<=80*q;i++){const p=pos(i/80);i?g.lineTo(...p):g.moveTo(...p);}g.stroke();g.globalCompositeOperation='source-over';g.setTransform(1,0,0,1,0,0);c.save();c.setTransform(1,0,0,1,0,0);c.drawImage(G2,0,0);c.restore();const p=pos(q);c.save();c.translate(p[0],p[1]);const s=new Path2D();s.roundRect(-96,-30,192,58,14);forme(c,s,'#ff8a3c','#b4501a',9);dr(c,-22,20,44,150,'#39404f',14);c.restore();mainB3(c,p[0]+8,p[1]+236,-1.5,560,'grip',{...P3.hiver,skin:P3.hiver.gants,skinD:[34,40,58]},{manche:P3.hiver.top,L:900,cote:1});})],
 [K('retroviseurs',1.9,-.25),gros({fond:'hiver',flou:13,lum:'jour',marque:'oui',mx:850,my:560,tm:.6,cam:[{z:1},{z:1.08}]},(c,t)=>{c.save();c.translate(520,900);dr(c,-420,60,260,120,CAR3.rouge[1],40);const m=new Path2D();m.roundRect(-300,-230,660,440,110);forme(c,m,CAR3.rouge[0],CAR3.rouge[1],18);const g=new Path2D();g.roundRect(-240,-176,540,332,76);forme(c,g,lg(c,0,-176,0,156,[[0,'#bfe0f5'],[.55,'#e8f4fb'],[.56,'#8593a6'],[1,'#667386']]),'#1c2130',12);c.save();c.clip(g);const q=ease(clamp(t/.7));c.fillStyle='#eaf6fd';c.fillRect(-240+560*q,-200,600,400);c.fillStyle='rgba(255,255,255,.4)';c.beginPath();c.moveTo(-160,-190);c.lineTo(-80,-190);c.lineTo(-190,170);c.lineTo(-270,170);c.fill();c.restore();c.restore();const x=520-240+560*ease(clamp(t/.7));if(t<1.0)mainB3(c,x+60,1030,-1.9,560,'open',{...P3.hiver,skin:P3.hiver.gants,skinD:[34,40,58]},{manche:P3.hiver.top,L:900,cote:1});})]],
 tags([['DÉGAGE TOUT LE GIVRE','oui',K('xgivre',1.17,-.6),K('retroviseurs',1.9,-.25)],['VITRES ET RÉTROVISEURS','oui',K('retroviseurs',1.9,-.1)]])),
// 11. la voiture glisse : calme, freiner en douceur
plans3([[0,poursuite({col:'rouge',z:4.6,x:t=>.5*Math.sin(t*2.8),lacet:t=>1.3*Math.cos(t*2.8),monde:{temps:G,v:12},etat:{feux:1}})],
 [K('garde',1.8,-.2),cabine({temps:G,col:'rouge',v:9,persos:[t=>HI({ex:mixEx('inquiet','neutre',seg(t,.2,.8))})],cam:[{z:1.02},{x:540,y:900,z:1.14}],volant:.05})],
 [K('evite',2.8,-.2),pied({who:'hiver',k:t=>.12+.3*ease(clamp(t/1.6)),marque:'oui',tm:.9})]],
 tags([['LA VOITURE GLISSE ?','alerte',K('xglisser',1.3,-.8),K('garde',1.8,-.2)],['GARDE TON CALME, FREINE EN DOUCEUR','oui',K('garde',1.8,-.05)]])),
// 12. fin
fin3('hiver',{fond:'hiver',lum:'jour'},[['Humide + froid : pense au verglas','alerte'],['Ponts et zones d’ombre : ralentis','oui'],['Distance doublée, gestes doux','oui'],['Conditions extrêmes : reporte','oui']]),
];
