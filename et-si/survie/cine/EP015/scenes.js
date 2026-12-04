CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['distraction','détourne','regard','supposer'].forEach(w=>RED_W.add(w));
['surveillance','continue','responsable','baigne-toi','surveillé','nager','112','alerte','avant'].forEach(w=>GREEN_W.add(w));
const AMB=b=>ambiance(b,[{x:900,y:300,r:1500,c:'rgba(255,250,230,0.95)'}],'#8a8a90');
function eauDevant(b,T,y0=1150){b.save();b.globalAlpha=0.72;b.fillStyle=lg(b,0,y0,0,H,[[0,'rgba(47,166,216,0.9)'],[1,'rgba(26,111,168,1)']]);b.fillRect(0,y0,WB,H-y0);b.restore();
  b.strokeStyle='rgba(255,255,255,0.4)';b.lineWidth=4;b.beginPath();for(let x=0;x<=WB;x+=40){const y=y0+Math.sin(x*0.02+T*2)*8;x?b.lineTo(x,y):b.moveTo(x,y);}b.stroke();}
function pool(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');piscine(b,T,o);
  if(o.enfant!=null){const x=o.enfant;acteur(b,'enfant',x,1150-2.2*110+Math.sin(T*2)*6,110,{look:0.6,ex:{eye:0.8,brow:0.1,mouth:0.2},near:{to:[x+0.9*110,1150-3*110+Math.sin(T*5)*20],hand:'open',ang:-1.6}});eauDevant(b,T);}
  return [B,b];}
const SOLP=1085;
function poolE(T,x){const B=buf('w',WB,H),b=B.getContext('2d');piscine(b,T,{});if(x!=null){acteur(b,'enfant',x,1165-2.3*72+Math.sin(T*2)*5,72,{look:0.6,turn:0.6,ex:{eye:0.8,brow:0.1,mouth:0.3},near:{to:[x+0.9*72,1165-3.1*72+Math.sin(T*5)*14],hand:'open',ang:-1.6}});eauDevant(b,T);}return [B,b];}
function parent(b,T,x,o={}){return heros2(b,T,x,0,{U:100,sol:SOLP,...o});}
function amie(b,T,x,o={}){return heros2(b,T,x,0,{U:96,sol:SOLP,who:PERSOS.femme,turn:0.5,...o});}
const bavarde=(T,a=1)=>({eye:0.8,brow:0.2,mouth:a*(0.3+0.25*Math.sin(T*9))});
const SCENES=[
// 0 : il bavarde, tourné vers son amie ; l'enfant joue dans l'eau derrière
(c,t,d)=>{const [B,b]=poolE(t,950);parent(b,t,540,{turn:0.35,look:-1,ex:bavarde(t),near:(x,y,U)=>({to:[x+0.4*U,y+1.3*U],hand:'open',ang:-0.4+0.3*Math.sin(t*3)})});amie(b,t,260,{look:1,ex:bavarde(t,0.6)});AMB(b);
  accroche(c,t,d,B,camAt(t,d,{x:700,y:620,z:0.95},{x:720,y:600,z:1.02}),['ton enfant disparaissait','de ton champ de vision','à la piscine ?']);},
// 1 : la conversation détourne son regard… l'enfant s'éloigne ; il se retourne, inquiet
(c,t,d)=>{const k=ease(seg(t,C('conversation',2.8),C('conversation',2.8)+1.2));const r=ease(seg(t,C('distraction',5.9)-1.2,C('distraction',5.9)-0.3));const [B,b]=poolE(t,lerp(800,1380,k));
  parent(b,t,540,{turn:lerp(0.35,1,r),look:lerp(-1,1,r),ex:r>0.5?{eye:1,brow:1.1,mouth:0.7}:bavarde(t),near:(x,y,U)=>mix2({to:[x+0.4*U,y+1.3*U],hand:'open',ang:-0.4},G2.visage(x,y,U),r)});amie(b,t,260,{look:1,ex:bavarde(t,1-r)});AMB(b);
  vue2(c,B,{x:700,y:820,z:0.95},()=>{cible2(c,lerp(800,1380,k)+40,880,110,clamp((t-C('detourne',3.5))/0.3),t);});
  tag(c,'UNE CONVERSATION…',T1,clamp((t-C('conversation',2.8))/0.3),'sombre');tag(c,'ET TON REGARD SE DÉTOURNE',T2,clamp((t-C('detourne',3.5))/0.3),'rouge',40);tag(c,'C’EST CE QU’IL FAUT ÉVITER',1250,clamp((t-C('distraction',5.9))/0.3),'rouge',40);},
// 2 : il se désigne responsable (main sur la poitrine) puis garde les yeux sur l'enfant
(c,t,d)=>{const [B,b]=poolE(t,780);const k1=ease(seg(t,C('designe',2.6)-0.4,C('designe',2.6)+0.3)),k2=ease(seg(t,C('designe',2.6)+1.6,C('designe',2.6)+2.3));
  parent(b,t,520,{look:0.6,ex:{eye:1,brow:0.4,mouth:0.2},near:(x,y,U)=>mix2(mix2(G2.reposN(x,y,U),{to:[x+0.1*U,y+1.0*U],hand:'open',ang:-2.8},k1),G2.pointe(x,y,U),k2)});amie(b,t,220,{look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.pointe(x,y,U),k1)});AMB(b);
  vue2(c,B,{x:700,y:820,z:0.95},()=>{fleche2(c,620,560,790,960,seg(t,0.3,1.0),PAL.vert);});
  tag(c,'UNE SURVEILLANCE CONTINUE',T1,clamp((t-C('surveillance',0.5))/0.3),'vert',40);tag(c,'UN ADULTE DÉSIGNÉ',T2,clamp((t-C('designe',2.6))/0.3),'vert',42);tag(c,'NE SUPPOSE PAS QU’UN AUTRE REGARDE',1250,clamp((t-C('supposer',5.6))/0.3),'rouge',34);},
// 3 : il se baigne avec l'enfant, près du maître-nageur
(c,t,d)=>{const [B,b]=pool(t,{});heros2(b,t,600,0,{U:150,sol:1150+3.4*150,ombre:false,look:0.6,ex:{eye:0.8,brow:0,mouth:0.35},near:(x,y,U)=>({to:[x+1.4*U,y+0.9*U+Math.sin(t*2)*0.1*U],hand:'open',ang:-0.4})});acteur(b,'enfant',950,1150-2.0*110,110,{look:-0.5,ex:{eye:0.8,brow:0,mouth:0.4},turn:0.6,near:{to:[950-0.9*110,1150-0.6*110],hand:'open'}},{mirror:true});eauDevant(b,t);AMB(b);
  vue2(c,B,{x:800,y:1000,z:1.15},()=>{cible2(c,1310,600,120,clamp((t-C('surveille',2.3))/0.3),t);});tag(c,'BAIGNE-TOI AVEC LUI',T1,clamp((t-C('baigne',0.3))/0.3),'vert',42);tag(c,'DANS UN ENDROIT SURVEILLÉ',T2,clamp((t-C('surveille',2.3))/0.3),'vert',40);tag(c,'LES SAUVETEURS NE TE REMPLACENT PAS',1250,clamp((t-C('remplace',4.7))/0.3),'jaune',34);},
// 4 : il apprend à nager à l'enfant (il le soutient, l'enfant bat des bras)
(c,t,d)=>{const [B,b]=pool(t,{});const ex=860+Math.sin(t*1.2)*30;heros2(b,t,560,0,{U:150,sol:1150+3.4*150,ombre:false,look:0.8,ex:{eye:0.8,brow:0,mouth:0.4},near:(x,y,U)=>({to:[ex-40,1150-20],hand:'grip',ang:0}),far:(x,y,U)=>({to:[ex-120,1150+40],hand:'grip',ang:0,bend:-1})});
  b.save();b.translate(ex,1140);b.rotate(-1.35);acteur(b,'enfant',0,-120,90,{look:0.5,ex:{eye:0.9,brow:0,mouth:0.5},near:{to:[90+Math.sin(t*6)*60,-200],hand:'open'},far:{to:[-60+Math.cos(t*6)*60,-200],hand:'open',bend:-1},calme:false});b.restore();eauDevant(b,t);AMB(b);
  vue2(c,B,{x:760,y:1050,z:1.15});bulle2(c,'nageur',W-210,720,0.8,clamp((t-C('nager',0.8))/0.3),'oui','apprendre à nager');tag(c,'APPRENDRE À NAGER, DÈS QUE POSSIBLE',T1,clamp((t-C('nager',0.8))/0.3),'vert',34);},
// 5 : il lit le panneau des consignes au bord du bassin
(c,t,d)=>{const [B,b]=pool(t,{});b.fillStyle='#555';b.fillRect(906,700,14,390);b.fillStyle='#f4f4f0';b.beginPath();b.roundRect(820,560,190,160,12);b.fill();b.fillStyle=PAL.rouge;b.fillRect(820,560,190,40);b.fillStyle='#9aa0a8';for(let i=0;i<4;i++)b.fillRect(840,620+i*22,150,8);
  const kp=ease(seg(t,0.3,1.0));parent(b,t,560,{look:1,ex:{eye:0.8,brow:0.5,mouth:0.1},near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+1.95*U,y+0.1*U],hand:'point',ang:-0.4},kp)});AMB(b);
  vue2(c,B,{x:740,y:760,z:1.2},()=>{cible2(c,915,640,130,clamp((t-0.8)/0.3),t);});tag(c,'RESPECTE LES RESTRICTIONS',T1,clamp((t-0.3)/0.3),'vert',40);tag(c,'ELLES CHANGENT DANS LA JOURNÉE',T2,clamp((t-C('evoluer',4.0))/0.3),'jaune',38);},
// 6 : urgence : il appelle les sauveteurs en criant, puis le 112
(c,t,d)=>{const [B,b]=pool(t,{});const k1=ease(seg(t,C('alerte',1.8)-0.6,C('alerte',1.8))),k2=ease(seg(t,C('appel',3.9)-0.6,C('appel',3.9)));
  parent(b,t,560,{tr:0.3,ex:{eye:1,brow:1.0,mouth:0.8},look:1,near:(x,y,U)=>mix2(mix2(G2.reposN(x,y,U),G2.appel(x,y,U),k1),G2.tel(x,y,U),k2),tenir:k2>0.5?{nom:'smartphone',s:0.006,ang:-0.3}:null,far:(x,y,U)=>mix2(G2.reposF(x,y,U),{to:[x-0.5*U,y-0.6*U],hand:'open',ang:-1.2,bend:-1},k1*(1-k2))});AMB(b);
  vue2(c,B,{x:760,y:760,z:1.1});bubble(c,W/2+200,560,'À L’AIDE !',k1*(1-k2*0.6));gros2(c,'112',1250,k2,PAL.vert,110);tag(c,'ALERTE LES SAUVETEURS',T1,clamp((t-C('alerte',1.8))/0.3),'vert',42);tag(c,'ET LE 112',T2,clamp((t-C('appel',3.9))/0.3),'vert',46);},
// 7 : avant d'entrer dans l'eau : ils s'organisent (il se désigne, elle approuve)
(c,t,d)=>{const [B,b]=pool(t,{});const k=ease(seg(t,0.3,1.0));parent(b,t,560,{turn:0.6,look:-1,ex:{eye:0.9,brow:0.2,mouth:0.4},near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+0.1*U,y+1.0*U],hand:'open',ang:-2.8},k)});amie(b,t,250,{look:1,ex:{eye:0.9,brow:0.1,mouth:0.35},near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+1.2*U,y+0.3*U],hand:'open',ang:-1.2},k)});
  acteur(b,'enfant',840,SOLP-6.35*70,70,{legs:true,look:-0.6,turn:0.6,ex:{eye:0.9,brow:0,mouth:0.3}});AMB(b);vue2(c,B,{x:620,y:780,z:1.1});tag(c,'ORGANISE LA SURVEILLANCE',T1,clamp((t-0.3)/0.3),'vert',40);tag(c,'AVANT D’ENTRER DANS L’EAU',T2,clamp((t-1.6)/0.3),'vert',42);},
// + : dans l'eau, l'enfant à portée de bras
(c,t,d)=>{const [B,b]=pool(t,{});heros2(b,t,600,0,{U:150,sol:1150+3.4*150,ombre:false,look:0.6,ex:{eye:0.8,brow:0,mouth:0.35},near:(x,y,U)=>({to:[860,1120+Math.sin(t*2)*10],hand:'open',ang:-0.2})});acteur(b,'enfant',920,1150-2.0*100,100,{look:-0.5,ex:{eye:0.8,brow:0,mouth:0.4},turn:0.6},{mirror:true});eauDevant(b,t);AMB(b);
  vue2(c,B,{x:780,y:1000,z:1.15},()=>{cible2(c,780,1000,260,clamp((t-C('portee',2.0))/0.3),t);});tag(c,'LES PLUS JEUNES ENFANTS',T1,clamp((t-0.3)/0.3),'sombre',40);tag(c,'TOUJOURS À PORTÉE DE BRAS',T2,clamp((t-C('portee',2.0))/0.3),'vert',40);},
(c,t,d)=>fin(c,t,d,[['Ne le quitte jamais des yeux',PAL.rouge],['Un adulte désigné, toujours',PAL.vert],['Baigne-toi avec lui, lieu surveillé',PAL.vert],['Urgence : sauveteurs et 112',PAL.vert]]),
];
