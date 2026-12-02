// VERSION TEST : personnage qui agit, mains plus grandes, contour lumineux, t-shirt orange, gros plans, repères visuels, ralenti
CONTOUR=6;MAIN=1.45;
['secousses','tomber','fenêtres','répliques','flammes','endommagé'].forEach(w=>RED_W.add(w));['table','tête','torse','accroupis-toi','mur'].forEach(w=>GREEN_W.add(w));
const HEROS2={...PERSOS.heros,shirt:[255,140,30],shirtD:[196,92,14]};
const SOL=1640,U=140;
function salon(T,chute){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});if(chute>0){for(let i=0;i<5;i++){const r=mulberry(i+3);const ph=((T*0.9+r())%1);b.fillStyle=['#a0524a','#3c6e8f','#d9b25a','#6a8a4a','#c86a2a'][i];b.save();b.translate(580+i*60,640+ph*900*chute);b.rotate(ph*4);b.fillRect(-18,-50,36,100);b.restore();}}return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(700,300,1.15)],'#8e9298');
// table solide vue de face (dessus + pieds), dessinée devant ou derrière le personnage
const TX0=800,TX1=1320,TY=870;
function tableFond(b){b.fillStyle='#5a3a22';b.fillRect(TX0+30,TY+40,22,SOL-TY-40);b.fillRect(TX1-52,TY+40,22,SOL-TY-40);}
function tableAvant(b){b.fillStyle=lg(b,0,TY,0,TY+50,[[0,'#9a6a3e'],[1,'#6e4626']]);b.fillRect(TX0-20,TY,TX1-TX0+40,46);b.fillStyle='#7a5030';b.fillRect(TX0,TY+46,30,SOL-TY-46);b.fillRect(TX1-30,TY+46,30,SOL-TY-46);b.fillStyle='rgba(0,0,0,0.25)';b.fillRect(TX0-20,TY+46,TX1-TX0+40,10);}
// mouvements naturels : pieds posés au sol (genoux qui plient), pas calés sur la distance, bras qui passent d'une pose à l'autre
const back=(x,c1=0.9)=>{x=clamp(x);const c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2);};
function pas(x,x0){return (x-x0)/(2.2*U);}
function mix(a,b,k){k=clamp(k);if(k<=0)return a;if(k>=1)return b;return {to:[lerp(a.to[0],b.to[0],k),lerp(a.to[1],b.to[1],k)],hand:k<0.5?a.hand:b.hand,ang:lerp(a.ang??1.57,b.ang??1.57,k),bend:(k<0.5?a.bend:b.bend)};}
// bras au repos ; en marchant ils se balancent en opposition avec les jambes
let BALANCE=0;
const reposN=(x,y)=>({to:[x+0.78*U+Math.sin(BALANCE)*0.35*U,y+2.4*U-Math.abs(Math.sin(BALANCE))*0.08*U],hand:'rest',ang:1.5-Math.sin(BALANCE)*0.3}),reposF=(x,y)=>({to:[x-0.78*U-Math.sin(BALANCE)*0.35*U,y+2.4*U-Math.abs(Math.sin(BALANCE))*0.08*U],hand:'rest',ang:1.64+Math.sin(BALANCE)*0.3,bend:-1});
// ombre de contact sous les pieds (ancre le personnage au sol)
function ombreSol(b,x,k){b.save();b.fillStyle=rg(b,x,SOL,0,lerp(1.5,1.9,k)*U,[[0,'rgba(0,0,0,0.42)'],[1,'rgba(0,0,0,0)']]);b.beginPath();b.ellipse(x,SOL-0.04*U,lerp(1.5,1.9,k)*U,0.32*U,0,0,TAU);b.fill();b.restore();}
// suivi : la tête et le buste réagissent avec un léger retard aux changements de vitesse
let VPREC=null;
// k : 0 debout -> 1 accroupi ; o.tr : tremblement (genoux fléchis, équilibre) ; o.near/o.far : fonctions (x,yNeck) -> bras
function perso(b,T,x,k,o={}){const tr=o.tr||0;BALANCE=o.walk!=null?o.walk*Math.PI*2*(o.walkAmp??1):0;ombreSol(b,x+0.02*U,k);const amp=o.walkAmp??0;const yNeck=lerp(SOL-6.35*U,SOL-3.4*U,k)+0.28*U*tr+(o.dip||0)*U;const ex=o.ex||{eye:1,brow:0.9,mouth:0.6};
  const TT=o.turn??(o.walk!=null?0.3:1);const lean=lerp(0,0.5,k)*(1-TT)+(o.lean||0)*(1-TT)+(o.walk!=null?Math.sin(o.walk*Math.PI*4)*0.018*amp:0)+Math.sin(T*15)*0.035*tr+Math.sin(T*6.3)*0.02*tr;
  const nr=o.near?o.near(x,yNeck):reposN(x,yNeck),fr=o.far?o.far(x,yNeck):reposF(x,yNeck);
  const R=acteur(b,HEROS2,x,yNeck,U,{lean,look:o.look??0.9,tilt:(o.tilt||0)+Math.sin(T*11)*0.04*tr+(o.walk!=null?Math.sin(o.walk*Math.PI*2)*0.05*amp:0)-(o.dip||0)*0.4,turn:TT,ex:{eye:ex.eye,brow:ex.brow,mouth:ex.mouth},near:nr,far:fr,walk:o.walk,walkAmp:o.walkAmp,legs:true,sol:SOL,legsFront:k>0.45,ecart:0.55*k*TT},{mirror:o.mirror});
  // de face accroupi : genoux qui viennent vers nous, devant le t-shirt
  const kg=clamp((k-0.4)/0.5)*clamp((TT-0.5)/0.5);if(kg>0){const pc=HEROS2.pants||[40,46,58];for(const s of [-1,1]){const kx=x+s*0.5*U,ky=yNeck+lerp(3.4,3.0,kg)*U;b.fillStyle=lg(b,kx-0.4*U,ky-0.4*U,kx+0.3*U,ky+0.4*U,[[0,rgb(pc,1.15)],[1,rgb(pc,0.8)]]);b.globalAlpha=kg;b.beginPath();b.ellipse(kx,ky,0.46*U,0.4*U,s*0.25,0,TAU);b.fill();b.globalAlpha=1;}}
  return {x,yNeck,R};}
// repères visuels (dans le repère monde : à dessiner après camXf)
function cible(c,x,y,r,a,T){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle='#ffd84a';c.lineWidth=10;c.setLineDash([22,14]);c.lineDashOffset=-T*60;c.beginPath();c.arc(x,y,r*(1+0.06*Math.sin(T*6)),0,TAU);c.stroke();c.restore();}
function fleche(c,x1,y1,x2,y2,a,col='#ffd84a'){if(a<=0)return;c.save();c.globalAlpha=a;const k=eout(a),X=lerp(x1,x2,k),Y=lerp(y1,y2,k),an=Math.atan2(y2-y1,x2-x1);c.strokeStyle=col;c.fillStyle=col;c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(x1,y1);c.lineTo(X,Y);c.stroke();c.beginPath();c.moveTo(X+Math.cos(an)*30,Y+Math.sin(an)*30);c.lineTo(X+Math.cos(an+2.4)*40,Y+Math.sin(an+2.4)*40);c.lineTo(X+Math.cos(an-2.4)*40,Y+Math.sin(an-2.4)*40);c.closePath();c.fill();c.restore();}
function croix(c,x,y,s,a){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle=PAL.rouge;c.lineWidth=18;c.lineCap='round';c.beginPath();c.moveTo(x-s,y-s);c.lineTo(x+s,y+s);c.moveTo(x+s,y-s);c.lineTo(x-s,y+s);c.stroke();c.restore();}
// ralenti : temps d'animation qui avance plus lentement entre a et b
function ralenti(t,a,b,k=0.35){return t<a?t:t<b?a+(t-a)*k:a+(b-a)*k+(t-b);}
function secoue(cam,t,a){const s=shake(t,a);return {...cam,x:cam.x+s.x,y:cam.y+s.y};}
function vue(c,B,cam,f){show(c,B,cam);grade(c,TNOW);c.save();camXf(c,cam);f&&f();c.restore();}
const SCENES=[
// 0 accroche : ça tremble, il perd l'équilibre et porte la main au visage
(c,t,d)=>{const k=ease(seg(t,0.3,0.8));const [B,b]=salon(t,k);tableFond(b);const h=ease(seg(t,0.5,1.3));
  perso(b,t,580,0,{tr:k,ex:{eye:1,brow:1.2*k,mouth:0.9*k},lean:-0.05*k,near:(x,y)=>mix(reposN(x,y),{to:[x+0.55*U,y-0.55*U],hand:'open',ang:-1.9},h),far:(x,y)=>mix(reposF(x,y),{to:[x-0.9*U,y+1.7*U],hand:'open',ang:2.4,bend:-1},k)});tableAvant(b);AMB(b);
  accroche(c,t,d,B,secoue(camAt(t,d,{x:760,y:1060,z:1.0},{x:760,y:1080,z:1.08}),t,14*k),['la terre tremblait','pendant que tu étais','chez toi ?']);},
// 1 il regarde les objets tomber, repère la table, puis y va (pas calés sur la distance)
(c,t,d)=>{const [B,b]=salon(t,1);const w=ease(seg(t,2.5,d));const x=lerp(580,760,w);tableFond(b);const marche=w>0&&w<1;
  perso(b,t,x,0,{tr:marche?0.3:1,walk:marche?pas(x,580):null,walkAmp:Math.sin(Math.PI*clamp(w)),ex:{eye:1,brow:1.1,mouth:0.6},look:t<1.6?-0.2:1,lean:marche?0.06:0,
    near:(x,y)=>mix({to:[x+0.6*U,y+1.6*U],hand:'open',ang:0.6},reposN(x,y),seg(t,2.2,2.8)),far:(x,y)=>reposF(x,y)});tableAvant(b);AMB(b);
  const cam=secoue(camAt(t,d,{x:760,y:1080,z:1.08},{x:840,y:1150,z:1.15}),t,10);vue(c,B,cam,()=>{fleche(c,700,950,1000,1060,clamp((t-1.9)/0.6));});
  tag(c,'LES OBJETS TOMBENT',T1,clamp((t-C('tomber',1.6))/0.3),'rouge',42);tag(c,'VISE UNE TABLE SOLIDE',T2,clamp((t-2.0)/0.3),'vert',42);},
// 2 petite flexion (anticipation), plongeon au ralenti avec léger dépassement, puis il agrippe un pied ; gros plan sur la main
(c,t,d)=>{const tt=ralenti(t,0.25,1.4,0.45);const dip=Math.sin(Math.PI*seg(tt,0,0.25))*0.25;const k=back(seg(tt,0.2,0.85));const [B,b]=salon(t,1);tableFond(b);const x=lerp(760,970,ease(seg(tt,0.2,0.85)));
  const G=[TX0+22,TY+330];const g=ease(seg(tt,0.7,1.1));
  perso(b,t,x,Math.min(k,1),{tr:0.4,dip,ex:{eye:1,brow:0.9,mouth:0.3},look:-0.4,near:(x,y)=>mix(reposN(x,y),{to:[G[0]+10,G[1]],hand:'grip',ang:Math.PI},g),far:(x,y)=>mix(reposF(x,y),{to:[x+0.25*U,TY+70],hand:'open',ang:-1.6,bend:-1},g)});tableAvant(b);AMB(b);
  const zoom=seg(t,1.7,2.4);const cam=secoue(camAt(zoom,1,{x:920,y:1300,z:1.15},{x:G[0]+40,y:G[1],z:2.2},ease),t,8);vue(c,B,cam,()=>{cible(c,G[0],G[1],95,clamp((t-2.0)/0.3),t);});
  tag(c,'ABRITE-TOI SOUS LA TABLE',T1,clamp((t-C('table',1.1)+0.3)/0.3),'vert',40);tag(c,'TIENS-TOI À UN PIED',T2,clamp((t-2.0)/0.3),'vert',42);},
// 3 il rentre la tête et lève le bras pour la protéger ; objets qui rebondissent sur la table
(c,t,d)=>{const [B,b]=salon(t,1);tableFond(b);const x=970,G=[TX0+22,TY+330];const a=ease(seg(t,0.1,0.8));
  perso(b,t,x,1,{tr:0.5,ex:{eye:lerp(1,0.25,a),brow:1.0,mouth:0.15},tilt:0.25*a,lean:0.08*a,near:()=>({to:[G[0]+10,G[1]],hand:'grip',ang:Math.PI}),far:(x,y)=>mix({to:[x+0.25*U,TY+70],hand:'open',ang:-1.6,bend:-1},{to:[x+0.15*U,y-1.2*U],hand:'open',ang:-2.6,bend:-1},a)});
  for(let i=0;i<3;i++){const ph=(t*1.1+i*0.33)%1;b.fillStyle=['#d9b25a','#3c6e8f','#a0524a'][i];b.save();b.translate(TX0+120+i*130,TY-20-Math.abs(Math.sin(ph*Math.PI))*220);b.rotate(ph*5);b.fillRect(-20,-40,40,80);b.restore();}
  tableAvant(b);AMB(b);const yN=SOL-3.4*U;const cam=secoue({x:1000,y:1280,z:1.4},t,9);
  vue(c,B,cam,()=>{cible(c,x+0.5*U,yN-0.6*U,120,clamp((t-C('tete',0.85)+0.2)/0.3),t);cible(c,x+0.6*U,yN+1.3*U,130,clamp((t-C('torse',1.5)+0.2)/0.3),t);});
  tag(c,'PROTÈGE TA TÊTE',T1,clamp((t-C('tete',0.85)+0.2)/0.3),'vert',44);tag(c,'ET TON TORSE',T2,clamp((t-C('torse',1.5)+0.2)/0.3),'vert',44);},
// 4 pas de meuble solide : il marche jusqu'au mur intérieur, s'accroupit, se couvre la tête
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',t,{nuit:false});b.fillStyle=lg(b,600,0,760,0,[[0,'#b8a890'],[1,'#d8ccb4']]);b.fillRect(600,300,160,SOL-300);b.fillStyle='rgba(0,0,0,0.18)';b.fillRect(760,300,14,SOL-300);
  const w=ease(seg(t,0.4,1.9));const x=lerp(1180,840,w);const k=back(seg(ralenti(t,1.9,3.0,0.5),1.9,2.6));const marche=w>0&&w<1;const a=ease(seg(t,2.3,2.9));
  perso(b,t,x,Math.min(k,1),{tr:0.35,walk:marche?pas(1180,x):null,walkAmp:Math.sin(Math.PI*w),ex:{eye:lerp(1,0.3,a),brow:0.9,mouth:0.2},tilt:0.2*a,look:-0.9,mirror:true,
    near:(x,y)=>mix(reposN(x,y),{to:[x+0.25*U,y-1.15*U],hand:'open',ang:-2.6,bend:-1},a),far:(x,y)=>mix(reposF(x,y),{to:[x,y-1.1*U],hand:'open',ang:-2.2,bend:-1},a)});AMB(b);
  const cam=secoue({x:760,y:1150,z:1.08},t,8);vue(c,B,cam,()=>{croix(c,255,620,110,clamp((t-C('fenetres',4.5)+0.4)/0.3));fleche(c,420,1250,740,1250,clamp((t-C('fenetres',4.5)+0.2)/0.5),PAL.vert);cible(c,700,1300,150,clamp((t-C('accroupis',2.4)+0.2)/0.3),t);});
  tag(c,'PAS DE MEUBLE SOLIDE ?',T1,clamp((t-0.3)/0.3),'sombre',40);tag(c,'CONTRE UN MUR INTÉRIEUR',T2,clamp((t-C('accroupis',2.4)+0.2)/0.3),'vert',40);},
// 5 après : il se relève, regarde autour (répliques), tend la main « stop » vers la bougie
(c,t,d)=>{const [B,b]=salon(t,0);tableFond(b);tableAvant(b);b.fillStyle='#f0e8d8';b.fillRect(1180,TY-120,30,120);const fl=0.9+0.1*Math.sin(t*20);b.fillStyle='#ffb040';b.beginPath();b.ellipse(1195,TY-145,14*fl,30*fl,0,0,TAU);b.fill();
  const lev=1-ease(seg(t,0,0.9));const r=seg(t,C('repliques',2.5)-0.3,C('repliques',2.5)+0.6);const s=ease(seg(t,C('flammes',3.4)-0.6,C('flammes',3.4)));
  perso(b,t,820,lev*0.6,{tr:Math.sin(r*Math.PI)*0.8,ex:{eye:1,brow:0.7+0.4*Math.sin(r*Math.PI),mouth:0.3},look:t<C('repliques',2.5)?Math.sin(t*1.7)*0.9:1,
    near:(x,y)=>mix(reposN(x,y),{to:[x+1.75*U,y+0.8*U],hand:'open',ang:-1.57},s)});AMB(b);
  const cam=secoue({x:950,y:1100,z:1.15},t,6*Math.sin(r*Math.PI));vue(c,B,cam,()=>{croix(c,1195,TY-110,80,clamp((t-C('flammes',3.4)+0.2)/0.3));});
  tag(c,'APRÈS : DES RÉPLIQUES POSSIBLES',T1,clamp((t-C('repliques',2.5)+0.2)/0.3),'rouge',36);tag(c,'ÉVITE LES FLAMMES',T2,clamp((t-C('flammes',3.4)+0.2)/0.3),'rouge',42);},
// 6 dehors : il s'éloigne du bâtiment fissuré, se retourne, geste stop
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'dehors',t);b.strokeStyle='#0a0806';b.lineWidth=12;b.beginPath();b.moveTo(600,380);b.lineTo(650,620);b.lineTo(580,820);b.lineTo(660,1050);b.lineTo(600,1330);b.stroke();
  const w=ease(seg(t,0.2,1.8));const x=lerp(700,1020,w);const marche=w>0&&w<1;const s=ease(seg(t,2.6,3.2));
  const SOL0=SOL;perso(b,t,x,0,{walk:marche?pas(x,700):null,walkAmp:Math.sin(Math.PI*w),ex:{eye:1,brow:0.8,mouth:0.25},look:marche?1:lerp(1,-0.6,s),turn:marche?0.3:lerp(0.3,1,s),
    far:(x,y)=>mix(reposF(x,y),{to:[x-1.75*U,y+0.7*U],hand:'open',ang:-1.57,bend:-1},s)});
  ambiance(b,[{x:1220,y:700,r:900,c:'rgba(255,226,168,0.6)'},{x:700,y:900,r:900,c:'rgba(200,210,230,0.45)'}],'#5a6070');
  const cam={x:820,y:1050,z:1.0};vue(c,B,cam,()=>{cible(c,630,850,240,clamp((t-C('endommage',1.3)+0.2)/0.3),t);croix(c,580,1460,90,clamp((t-3.2)/0.3));});
  tag(c,'BÂTIMENT ENDOMMAGÉ ?',T1,clamp((t-C('endommage',1.3)+0.2)/0.3),'rouge',40);tag(c,'N’Y RETOURNE PAS',T2,clamp((t-3.0)/0.3),'rouge',44);},
(c,t,d)=>fin(c,t,d,[['Sous une table solide, tiens-la',PAL.vert],['Protège ta tête et ton torse',PAL.vert],['Sinon : mur intérieur, loin des fenêtres',PAL.vert],['Après : répliques, pas de flammes',PAL.rouge]]),
];
