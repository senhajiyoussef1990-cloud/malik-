// VERSION TEST : personnage qui agit, mains plus grandes, contour lumineux, t-shirt orange, gros plans, repères visuels, ralenti
CONTOUR=6;MAIN=1.45;
['secousses','tomber','fenêtres','répliques','flammes','endommagé'].forEach(w=>RED_W.add(w));['table','tête','torse','accroupis-toi','mur'].forEach(w=>GREEN_W.add(w));
const HEROS2={...PERSOS.heros,shirt:[255,140,30],shirtD:[196,92,14]};
const SOL=1640,U=140;
function salon(T,chute){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});if(chute>0){for(let i=0;i<5;i++){const r=mulberry(i+3);const ph=((T*0.9+r())%1);b.fillStyle=['#a0524a','#3c6e8f','#d9b25a','#6a8a4a','#c86a2a'][i];b.save();b.translate(580+i*60,640+ph*900*chute);b.rotate(ph*4);b.fillRect(-18,-50,36,100);b.restore();}}return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(700,300,1.15)],'#8e9298');
// table solide vue de face (dessus + pieds), dessinée devant ou derrière le personnage
const TX0=800,TX1=1320,TY=930;
function tableFond(b){b.fillStyle='#5a3a22';b.fillRect(TX0+30,TY+40,22,SOL-TY-40);b.fillRect(TX1-52,TY+40,22,SOL-TY-40);}
function tableAvant(b){b.fillStyle=lg(b,0,TY,0,TY+50,[[0,'#9a6a3e'],[1,'#6e4626']]);b.fillRect(TX0-20,TY,TX1-TX0+40,46);b.fillStyle='#7a5030';b.fillRect(TX0,TY+46,30,SOL-TY-46);b.fillRect(TX1-30,TY+46,30,SOL-TY-46);b.fillStyle='rgba(0,0,0,0.25)';b.fillRect(TX0-20,TY+46,TX1-TX0+40,10);}
// debout -> accroupi (k 0..1) ; renvoie les points utiles
function perso(b,T,x,k,o={}){const yNeck=lerp(SOL-6.35*U,SOL-3.1*U,k);const ex=o.ex||{eye:1,brow:0.9,mouth:0.6};
  const R=role(b,HEROS2,x,yNeck,U,{lean:lerp(0,0.32,k)+(o.lean||0),look:o.look??0.9,tilt:o.tilt||0,eye:ex.eye,brow:ex.brow,mouth:ex.mouth,legs:k<0.5,near:o.near||{},far:o.far||{bend:-1},walk:o.walk,turn:o.turn});
  if(k>=0.5){b.fillStyle=rgb(HEROS2.pants||[40,46,58],1);b.beginPath();b.ellipse(x+0.55*U,SOL-0.55*U,0.62*U,0.5*U,-0.3,0,TAU);b.fill();b.fillStyle='#16181c';b.beginPath();b.roundRect(x+0.6*U,SOL-0.26*U,0.62*U,0.26*U,0.12*U);b.fill();}
  return {x,yNeck,R,tete:[x+0.05*U,yNeck-0.72*U]};}
// repères visuels (dans le repère monde : à dessiner après camXf)
function cible(c,x,y,r,a,T){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle='#ffd84a';c.lineWidth=10;c.setLineDash([22,14]);c.lineDashOffset=-T*60;c.beginPath();c.arc(x,y,r*(1+0.06*Math.sin(T*6)),0,TAU);c.stroke();c.restore();}
function fleche(c,x1,y1,x2,y2,a,col='#ffd84a'){if(a<=0)return;c.save();c.globalAlpha=a;const k=eout(a),X=lerp(x1,x2,k),Y=lerp(y1,y2,k),an=Math.atan2(y2-y1,x2-x1);c.strokeStyle=col;c.fillStyle=col;c.lineWidth=16;c.lineCap='round';c.beginPath();c.moveTo(x1,y1);c.lineTo(X,Y);c.stroke();c.beginPath();c.moveTo(X+Math.cos(an)*30,Y+Math.sin(an)*30);c.lineTo(X+Math.cos(an+2.4)*40,Y+Math.sin(an+2.4)*40);c.lineTo(X+Math.cos(an-2.4)*40,Y+Math.sin(an-2.4)*40);c.closePath();c.fill();c.restore();}
function croix(c,x,y,s,a){if(a<=0)return;c.save();c.globalAlpha=a;c.strokeStyle=PAL.rouge;c.lineWidth=18;c.lineCap='round';c.beginPath();c.moveTo(x-s,y-s);c.lineTo(x+s,y+s);c.moveTo(x+s,y-s);c.lineTo(x-s,y+s);c.stroke();c.restore();}
// ralenti : temps d'animation qui avance plus lentement entre a et b
function ralenti(t,a,b,k=0.35){return t<a?t:t<b?a+(t-a)*k:a+(b-a)*k+(t-b);}
function secoue(cam,t,a){const s=shake(t,a);return {...cam,x:cam.x+s.x,y:cam.y+s.y};}
function vue(c,B,cam,f){show(c,B,cam);grade(c,TNOW);c.save();camXf(c,cam);f&&f();c.restore();}
const SCENES=[
// 0 accroche : ça tremble, il a peur
(c,t,d)=>{const k=ease(seg(t,0.3,0.8));const [B,b]=salon(t,k);tableFond(b);perso(b,t,580,0,{ex:{eye:1,brow:1.2*k,mouth:0.9*k},lean:-0.06*k,near:k>0.3?{to:[580+0.5*U,SOL-6.35*U-0.6*U],hand:'open',ang:-1.8}:{}});tableAvant(b);AMB(b);
  accroche(c,t,d,B,secoue(camAt(t,d,{x:760,y:1060,z:1.0},{x:760,y:1080,z:1.08}),t,14*k),['la terre tremblait','pendant que tu étais','chez toi ?']);},
// 1 les objets tombent, il repère la table (flèche) et y va
(c,t,d)=>{const [B,b]=salon(t,1);const w=seg(t,2.4,d);tableFond(b);const P=perso(b,t,lerp(580,720,ease(w)),0,{walk:w>0&&w<1?t*1.6:null,ex:{eye:1,brow:1.1,mouth:0.7},look:1});tableAvant(b);AMB(b);
  const cam=secoue(camAt(t,d,{x:760,y:1080,z:1.08},{x:820,y:1150,z:1.15}),t,10);vue(c,B,cam,()=>{fleche(c,640,950,980,1080,clamp((t-2.0)/0.6));});
  tag(c,'LES OBJETS TOMBENT',T1,clamp((t-C('tomber',1.6))/0.3),'rouge',42);tag(c,'VISE UNE TABLE SOLIDE',T2,clamp((t-2.2)/0.3),'vert',42);},
// 2 il plonge sous la table (ralenti) et la tient ; gros plan sur la main
(c,t,d)=>{const tt=ralenti(t,0.2,1.4,0.45);const k=ease(seg(tt,0.2,0.95));const [B,b]=salon(t,1);tableFond(b);const x=lerp(700,960,k);
  const G=[TX0+22,TY+330];const P=perso(b,t,x,k,{ex:{eye:1,brow:0.9,mouth:0.3},near:k>0.6?{to:[G[0]+10,G[1]],hand:'grip',ang:Math.PI}:{},far:k>0.6?{to:[x+0.2*U,TY+60],hand:'open',ang:-1.6,bend:-1}:{bend:-1},look:-0.4});tableAvant(b);AMB(b);
  const zoom=seg(t,1.6,2.3);const cam=secoue(camAt(zoom,1,{x:900,y:1300,z:1.15},{x:G[0]+40,y:G[1],z:2.3},ease),t,8);vue(c,B,cam,()=>{cible(c,G[0],G[1],95,clamp((t-1.9)/0.3),t);});
  tag(c,'ABRITE-TOI SOUS LA TABLE',T1,clamp((t-C('table',1.1)+0.3)/0.3),'vert',40);tag(c,'TIENS-TOI À UN PIED',T2,clamp((t-2.0)/0.3),'vert',42);},
// 3 tête et torse protégés ; objets qui rebondissent sur la table
(c,t,d)=>{const [B,b]=salon(t,1);tableFond(b);const x=960,G=[TX0+22,TY+330];const yN=SOL-3.1*U;
  const P=perso(b,t,x,1,{ex:{eye:0.3,brow:1.0,mouth:0.15},near:{to:[G[0]+10,G[1]],hand:'grip',ang:Math.PI},far:{to:[x+0.15*U,yN-1.25*U],hand:'open',ang:-2.6,bend:-1},tilt:0.25,lean:0.08});
  for(let i=0;i<3;i++){const ph=(t*1.1+i*0.33)%1;b.fillStyle=['#d9b25a','#3c6e8f','#a0524a'][i];b.save();b.translate(TX0+120+i*130,TY-20-Math.abs(Math.sin(ph*Math.PI))*220);b.rotate(ph*5);b.fillRect(-20,-40,40,80);b.restore();}
  tableAvant(b);AMB(b);const cam=secoue({x:1000,y:1280,z:1.45},t,9);
  vue(c,B,cam,()=>{cible(c,x+0.1*U,yN-0.8*U,120,clamp((t-C('tete',0.85)+0.2)/0.3),t);cible(c,x+0.3*U,yN+1.2*U,130,clamp((t-C('torse',1.5)+0.2)/0.3),t);});
  tag(c,'PROTÈGE TA TÊTE',T1,clamp((t-C('tete',0.85)+0.2)/0.3),'vert',44);tag(c,'ET TON TORSE',T2,clamp((t-C('torse',1.5)+0.2)/0.3),'vert',44);},
// 4 pas de meuble solide : accroupi contre un mur intérieur, loin de la fenêtre
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',t,{nuit:false});b.fillStyle=lg(b,600,0,760,0,[[0,'#b8a890'],[1,'#d8ccb4']]);b.fillRect(600,300,160,SOL-300);b.fillStyle='rgba(0,0,0,0.18)';b.fillRect(760,300,14,SOL-300);
  const k=ease(seg(ralenti(t,1.6,2.8,0.5),1.6,2.6));const x=lerp(1150,860,ease(seg(t,0.4,1.8)));const yN=SOL-3.1*U;
  perso(b,t,x,k,{walk:t>0.4&&t<1.8?t*1.6:null,ex:{eye:k>0.5?0.3:1,brow:0.9,mouth:0.2},near:k>0.5?{to:[x+0.2*U,yN-1.2*U],hand:'open',ang:-2.6,bend:-1}:{},far:k>0.5?{to:[x-0.05*U,yN-1.15*U],hand:'open',ang:-2.2,bend:-1}:{bend:-1},tilt:0.2*k,look:-0.9,mirror:true});AMB(b);
  const cam=secoue({x:760,y:1150,z:1.08},t,8);vue(c,B,cam,()=>{croix(c,255,620,110,clamp((t-C('fenetres',4.5)+0.4)/0.3));fleche(c,420,1250,760,1250,clamp((t-C('fenetres',4.5)+0.2)/0.5),PAL.vert);cible(c,690,1200,140,clamp((t-C('accroupis',2.4)+0.2)/0.3),t);});
  tag(c,'PAS DE MEUBLE SOLIDE ?',T1,clamp((t-0.3)/0.3),'sombre',40);tag(c,'CONTRE UN MUR INTÉRIEUR',T2,clamp((t-C('accroupis',2.4)+0.2)/0.3),'vert',40);},
// 5 après : répliques possibles, pas de flamme (geste stop)
(c,t,d)=>{const [B,b]=salon(t,0);tableFond(b);tableAvant(b);b.fillStyle='#f0e8d8';b.fillRect(1180,TY-120,30,120);const fl=0.9+0.1*Math.sin(t*20);b.fillStyle='#ffb040';b.beginPath();b.ellipse(1195,TY-145,14*fl,30*fl,0,0,TAU);b.fill();
  const yN=SOL-6.35*U;perso(b,t,820,0,{ex:{eye:1,brow:0.7,mouth:0.3},near:{to:[820+1.75*U,yN+0.8*U],hand:'open',ang:-1.57},look:1});AMB(b);
  const r=seg(t,C('repliques',2.5)-0.3,C('repliques',2.5)+0.6);const cam=secoue({x:950,y:1100,z:1.15},t,6*Math.sin(r*Math.PI));vue(c,B,cam,()=>{croix(c,1195,TY-110,80,clamp((t-C('flammes',3.4)+0.2)/0.3));});
  tag(c,'APRÈS : DES RÉPLIQUES POSSIBLES',T1,clamp((t-C('repliques',2.5)+0.2)/0.3),'rouge',36);tag(c,'ÉVITE LES FLAMMES',T2,clamp((t-C('flammes',3.4)+0.2)/0.3),'rouge',42);},
// 6 bâtiment endommagé : il reste dehors, geste stop
(c,t,d)=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'dehors',t);b.strokeStyle='#0a0806';b.lineWidth=12;b.beginPath();b.moveTo(600,380);b.lineTo(650,620);b.lineTo(580,820);b.lineTo(660,1050);b.lineTo(600,1330);b.stroke();
  const yN=1600-6.35*U;const k=ease(seg(t,0.3,1.6));perso(b,t,lerp(700,1000,k),0,{walk:k>0&&k<1?t*1.6:null,ex:{eye:1,brow:0.8,mouth:0.25},near:{to:[1000-1.7*U,yN+0.8*U],hand:'open',ang:-1.57},look:-1,mirror:true});
  ambiance(b,[{x:1220,y:700,r:900,c:'rgba(255,226,168,0.6)'},{x:700,y:900,r:900,c:'rgba(200,210,230,0.45)'}],'#5a6070');
  const cam={x:820,y:1050,z:1.0};vue(c,B,cam,()=>{cible(c,630,850,240,clamp((t-C('endommage',1.3)+0.2)/0.3),t);croix(c,580,1460,90,clamp((t-3.2)/0.3));});
  tag(c,'BÂTIMENT ENDOMMAGÉ ?',T1,clamp((t-C('endommage',1.3)+0.2)/0.3),'rouge',40);tag(c,'N’Y RETOURNE PAS',T2,clamp((t-3.0)/0.3),'rouge',44);},
(c,t,d)=>fin(c,t,d,[['Sous une table solide, tiens-la',PAL.vert],['Protège ta tête et ton torse',PAL.vert],['Sinon : mur intérieur, loin des fenêtres',PAL.vert],['Après : répliques, pas de flammes',PAL.rouge]]),
];
