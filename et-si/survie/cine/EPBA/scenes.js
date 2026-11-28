// Bande-annonce : accroches de 5 épisodes (chacune isolée dans sa fonction), puis présentation de la chaîne
const H0=(()=>{
['douleur','poitrine','bras','dos','mâchoire','sueurs','nausées','essoufflement','malaise','fatigue','banalise'].forEach(w=>RED_W.add(w));
['112','compose','décris','réponds','secours','rapide','soins'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(300,600,0.5)],'#55555e');
// main sur la poitrine, visage crispé
function douleur(b,T,x,y,u,k,o={}){return acteur(b,'heros',x,y,u,{lean:0.06*k,look:0.6,ex:{eye:lerp(0.7,0.4,k),brow:0.9*k,mouth:0.3*k},near:{to:[x+0.55*u,y+0.95*u],hand:'open',ang:-2.6},far:o.far||{to:[x+0.2*u,y+2.1*u],bend:-1}});}
function pulse(c,x,y,a,T,col='rgba(229,57,53,'){if(a<=0)return;for(let i=0;i<3;i++){const ph=(T*1.4+i/3)%1;c.strokeStyle=col+(a*(1-ph))+')';c.lineWidth=8;c.beginPath();c.arc(x,y,30+ph*110,0,TAU);c.stroke();}}
const visage=(c,f)=>{c.fillStyle=rgb(PERSOS.heros.skin);c.beginPath();c.arc(0,0,72,0,TAU);c.fill();c.fillStyle=PERSOS.heros.hair;c.beginPath();c.arc(0,-24,74,Math.PI,0);c.fill();c.fillStyle='#222';c.beginPath();c.arc(-24,4,7,0,TAU);c.arc(24,4,7,0,TAU);c.fill();f(c);};
ICO.sueur=c=>visage(c,c=>{c.fillStyle='#7fc4ff';for(const [x,y] of [[-60,-10],[56,20],[40,-40]]){c.beginPath();c.moveTo(x,y-18);c.quadraticCurveTo(x+12,y,x,y+10);c.quadraticCurveTo(x-12,y,x,y-18);c.fill();}});
ICO.nausee=c=>visage(c,c=>{c.strokeStyle='#5a9a3a';c.lineWidth=7;c.beginPath();c.moveTo(-26,36);c.quadraticCurveTo(-13,26,0,36);c.quadraticCurveTo(13,46,26,36);c.stroke();c.fillStyle='rgba(120,180,90,0.35)';c.beginPath();c.arc(0,10,72,0,TAU);c.fill();});
ICO.souffle=c=>visage(c,c=>{c.fillStyle='#3a1712';c.beginPath();c.ellipse(0,38,14,18,0,0,TAU);c.fill();c.strokeStyle='rgba(200,220,255,0.9)';c.lineWidth=6;for(let i=0;i<3;i++){c.beginPath();c.moveTo(80,10+i*16);c.lineTo(110+i*6,10+i*16);c.stroke();}});
const SCENES=[
(c,t,d)=>{const [B,b]=salon(t);douleur(b,t,640,900,220,ease(seg(t,0.2,1.0)));AMB(b);accroche(c,t,d,B,camAt(t,d,{x:720,y:900,z:1.4},{x:730,y:880,z:1.55}),['tu faisais','une crise cardiaque ?']);
  c.save();camXf(c,camAt(t,d,{x:720,y:900,z:1.4},{x:730,y:880,z:1.55}));pulse(c,640+0.55*220,900+0.95*220,clamp(t-0.6),t);c.restore();},
(c,t,d)=>{const [B,b]=salon(t);assis(b,t,640,820);AMB(b);const k=ease(seg(t,C('serre',1.6)-0.2,C('serre',1.6)+0.6));const B2=buf('w2',WB,H),b2=B2.getContext('2d');b2.drawImage(B,0,0);
  show(c,B,{x:720,y:1150,z:1.0});if(k>0){const [B3,b3]=salon(t);assis(b3,t,640,820,{near:{to:[640+0.55*230,820+0.95*230],hand:'open',ang:-2.6},ex:{eye:0.5,brow:0.9,mouth:0.3}});AMB(b3);c.save();c.globalAlpha=k;show(c,B3,{x:720,y:1150,z:1.0});c.restore();}
  grade(c,t);tag(c,'AU REPOS',T1,clamp((t-C('repos',2.6))/0.3),'sombre');tag(c,'UNE DOULEUR QUI SERRE LA POITRINE',T2,clamp((t-C('serre',1.6))/0.3),'rouge',36);tag(c,'C’EST PEUT-ÊTRE UNE URGENCE',1250,clamp((t-C('urgence',4.0))/0.3),'rouge',40);},
(c,t,d)=>{darkBg(c);kicker(c,'LA DOULEUR PEUT S’ÉTENDRE',300,1);const r='rgba(229,57,53,0.95)',a=(k,dd)=>clamp((t-C(k,dd))/0.3)>0?r:undefined;
  corps(c,W/2,1060,1.05,{corps:'rgba(229,57,53,0.6)',brasG:a('bras',1.4),brasD:a('bras',1.4),tete:a('machoire',3.0)});pulse(c,W/2,1060-100*1.05,1,t);
  tag(c,'BRAS',400,clamp((t-C('bras',1.4))/0.3),'rouge',40);tag(c,'DOS',490,clamp((t-C('dos',2.2))/0.3),'rouge',40);tag(c,'MÂCHOIRE',580,clamp((t-C('machoire',3.0))/0.3),'rouge',40);grade(c,t,{vig:0.5});},
(c,t,d)=>planche(c,t,t,[['sueur','',C('sueurs',0.6)-0.2,'sueurs'],['nausee','',C('nausees',1.4)-0.2,'nausées'],['souffle','',C('essoufflement',2.4)-0.2,'essoufflement']],{kicker:'D’AUTRES SIGNES POSSIBLES',cols:3,s:0.95,y:880}),
(c,t,d)=>{darkBg(c);kicker(c,'ATTENTION',300,1);picto(c,'coeur',W/2,880,1.6,clamp(t/0.3),'');tag(c,'PAS TOUJOURS DE DOULEUR TYPIQUE',1250,clamp((t-C('toujours',1.6))/0.3),'jaune',38);grade(c,t,{vig:0.45});},
(c,t,d)=>{const [B,b]=salon(t);assis(b,t,640,820,{lean:-0.06,ex:{eye:0.35,brow:0.3,mouth:0.1}});AMB(b);show(c,B,{x:720,y:1100,z:1.1});grade(c,t);
  tag(c,'UN MALAISE',T1,clamp((t-C('malaise',2.2))/0.3),'rouge',44);tag(c,'UNE FATIGUE INEXPLIQUÉE',T2,clamp((t-C('fatigue',3.2))/0.3),'rouge',40);},
(c,t,d)=>{const [B,b]=salon(t);const ph=seg(t,C('compose',1.6)-0.4,C('compose',1.6));assis(b,t,640,820,{near:{to:[640+1.45*230,820+0.6*230],hand:'grip',ang:-1.3},ex:{eye:0.7,brow:0.6,mouth:0.2}});
  if(ph>0.5)phone(b,640+1.45*230+Math.cos(-1.3)*0.34*230,820+0.6*230+Math.sin(-1.3)*0.34*230,-0.12,t,1.2);AMB(b);show(c,B,{x:760,y:1060,z:1.15});grade(c,t);
  tag(c,'COMPOSE IMMÉDIATEMENT LE 112',T1,clamp((t-C('compose',1.6))/0.3),'vert',40);tag(c,'MÊME SI TU HÉSITES',T2,clamp((t-C('hesites',3.4))/0.3),'jaune',42);},
(c,t,d)=>{const [B,b]=salon(t);assis(b,t,640,820,{near:{to:[640+1.45*230,820+0.6*230],hand:'grip',ang:-1.3},ex:{eye:0.7,brow:0.4,mouth:0.4}});phone(b,640+1.45*230+Math.cos(-1.3)*0.34*230,820+0.6*230+Math.sin(-1.3)*0.34*230,-0.12,t,1.2);AMB(b);
  show(c,B,{x:760,y:1060,z:1.15});grade(c,t);bubble(c,W/2+40,1260,'J’AI MAL À LA POITRINE',clamp((t-C('decris',0.4))/0.3));tag(c,'DÉCRIS CE QUE TU RESSENS',T1,clamp((t-C('decris',0.4))/0.3),'vert',40);tag(c,'RÉPONDS AUX QUESTIONS',T2,clamp((t-C('reponds',2.4))/0.3),'vert',40);},
(c,t,d)=>planche(c,t,t,[['secours','oui',0.2,'secours'],['hopital','oui',C('prise',1.8)-0.2,'prise en charge rapide']],{kicker:'LES SECOURS S’ORGANISENT',y:860}),
(c,t,d)=>{planche(c,t,t,[['horloge','oui',0.3,'agis vite']],{kicker:'NE BANALISE PAS CES SYMPTÔMES',y:820,s:1.8});tag(c,'PLUS TÔT LES SOINS COMMENCENT…',1250,clamp((t-C('soins',2.6))/0.3),'vert',38);tag(c,'MOINS DE LÉSIONS',1340,clamp((t-C('lesions',4.6))/0.3),'vert',42);},
(c,t,d)=>fin(c,t,d,[['Douleur qui serre la poitrine',PAL.rouge],['Bras, dos, mâchoire, sueurs, nausées',PAL.rouge],['Parfois juste un malaise',PAL.rouge],['112 tout de suite, même si tu hésites',PAL.vert]]),
];

return SCENES[0];})();
const H1=(()=>{
['avc','faiblesse','asymétrique','mots','nourriture','boisson','médicament'].forEach(w=>RED_W.add(w));
['112','appelle','retiens','heure','rassure','reste','adresse','installer'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(300,600,0.5)],'#55555e');
const visage=(c,f)=>{c.fillStyle=rgb(PERSOS.femme.skin);c.beginPath();c.arc(0,0,72,0,TAU);c.fill();c.fillStyle=PERSOS.femme.hair;c.beginPath();c.arc(0,-24,76,Math.PI,0);c.fill();c.fillStyle='#222';c.beginPath();c.arc(-24,4,7,0,TAU);c.arc(24,4,7,0,TAU);c.fill();f(c);};
ICO.sourire=c=>visage(c,c=>{c.strokeStyle='#5a1a14';c.lineWidth=7;c.lineCap='round';c.beginPath();c.moveTo(-30,30);c.quadraticCurveTo(0,46,30,40);c.lineTo(34,48);c.stroke();c.strokeStyle=PAL.rouge;c.lineWidth=4;c.setLineDash([6,6]);c.beginPath();c.moveTo(-50,28);c.lineTo(50,28);c.stroke();c.setLineDash([]);});
ICO.bras=c=>{c.fillStyle=rgb(PERSOS.femme.skin);c.save();c.rotate(0.5);c.beginPath();c.roundRect(-20,-90,40,150,20);c.fill();c.restore();c.save();c.rotate(-0.15);c.beginPath();c.roundRect(-20,-90,40,150,20);c.fill();c.restore();c.strokeStyle=PAL.rouge;c.lineWidth=7;c.beginPath();c.moveTo(70,-30);c.lineTo(70,40);c.lineTo(56,26);c.moveTo(70,40);c.lineTo(84,26);c.stroke();};
ICO.parole=c=>{c.fillStyle='#f4f6f8';c.beginPath();c.roundRect(-90,-60,180,110,24);c.fill();c.beginPath();c.moveTo(-50,48);c.lineTo(-70,86);c.lineTo(-10,50);c.fill();c.font='900 54px M';c.fillStyle=PAL.rouge;c.textAlign='center';c.textBaseline='middle';c.fillText('…?',0,-4);};
ICO.non3=c=>{for(const [x,n] of [[-56,'pomme'],[0,'verre'],[56,'pilule']]){c.save();c.translate(x,0);c.scale(0.42,0.42);(ICO[n]||ICO.pilule)(c);c.restore();}};
function deux(b,T,o={}){const vx=760,vy=860,u=200;acteur(b,'heros',380,880,200,{look:1,ex:o.tex||{eye:0.8,brow:0.6,mouth:0.2},near:o.tnear||{},far:{bend:-1}});
  acteur(b,'femme',vx,vy,u,{lean:o.lean||0,look:0.3,ex:o.vex||{eye:0.6,brow:0.2,mouth:0.1},near:o.vnear||{},far:o.vfar||{bend:-1}},{mirror:true});}
const SCENES=[
(c,t,d)=>{const [B,b]=salon(t);deux(b,t,{vex:{eye:0.5,brow:0.6,mouth:0.4},lean:-0.06*ease(seg(t,0.3,1.0)),tex:{eye:1,brow:0.9,mouth:0.4}});AMB(b);accroche(c,t,d,B,camAt(t,d,{x:620,y:960,z:1.25},{x:640,y:940,z:1.36}),['quelqu’un faisait','un AVC devant toi ?']);},
(c,t,d)=>{const [B,b]=salon(t);const k=seg(t,C('mots',2.6)-0.2,C('mots',2.6)+0.4);deux(b,t,{vex:{eye:0.6,brow:0.5*k,mouth:0.3},lean:-0.04*k});AMB(b);show(c,B,{x:600,y:1050,z:1.15});grade(c,t);
  bubble(c,W/2+200,620,'…?',clamp((t-C('mots',2.6))/0.3));tag(c,'ELLE NE TROUVE PLUS SES MOTS',T1,clamp((t-C('mots',2.6))/0.3),'rouge',38);tag(c,'SOURIRE ASYMÉTRIQUE',T2,clamp((t-C('sourire',3.8))/0.3),'rouge',40);
  picto(c,'sourire',W/2+260,1220,0.8,clamp((t-C('sourire',3.8))/0.3),'');},
(c,t,d)=>{planche(c,t,t,[['bras','',C('faiblesse',0.8)-0.2,'bras faible'],['parole','',C('parler',2.0)-0.2,'parole difficile'],['sourire','',0.2,'visage']],{kicker:'LES SIGNES',cols:3,s:0.95,y:860});tag(c,'UN SEUL SIGNE SUFFIT POUR AGIR',1250,clamp((t-C('seul',3.4))/0.3),'rouge',38);},
(c,t,d)=>{const [B,b]=salon(t);deux(b,t,{tnear:{to:[380+1.45*200,880+0.6*200],hand:'grip',ang:-1.3},vex:{eye:0.6,brow:0.4,mouth:0.3}});phone(b,380+1.45*200+Math.cos(-1.3)*0.34*200,880+0.6*200+Math.sin(-1.3)*0.34*200,-0.12,t,1.1);AMB(b);
  show(c,B,{x:600,y:1050,z:1.15});grade(c,t);tag(c,'APPELLE IMMÉDIATEMENT LE 112',T1,clamp((t-C('appelle',0.2))/0.3),'vert',40);tag(c,'N’ATTENDS PAS QU’ELLE AILLE MIEUX',T2,clamp((t-C('attends',1.8))/0.3),'rouge',36);},
(c,t,d)=>{planche(c,t,t,[['horloge','',0.2,'ça passe ?'],['secours','oui',C('urgence',2.0)-0.2,'toujours urgent']],{kicker:'MÊME SI ÇA PASSE',y:860});},
(c,t,d)=>{const [B,b]=salon(t);acteur(b,'heros',400,860,200,{look:0.9,ex:{eye:0.7,brow:0.3,mouth:0.1},near:{to:[400+1.4*200,860+1.6*200],hand:'open',ang:0},far:{bend:-1}});assis(b,t,940,880,{who:'femme',u:200,ex:{eye:0.6,brow:0.2,mouth:0.1}});AMB(b);
  show(c,B,{x:720,y:1100,z:1.05});grade(c,t);tag(c,'AIDE-LA À S’INSTALLER',T1,clamp((t-C('installer',1.6))/0.3),'vert',42);tag(c,'ASSISE OU ALLONGÉE',T2,clamp((t-C('assise',2.8))/0.3),'vert',42);},
(c,t,d)=>{planche(c,t,t,[['horloge','oui',C('heure',1.0)-0.2,'l’heure du début']],{kicker:'RETIENS L’HEURE',y:820,s:1.8});c.save();c.font='900 90px M';c.fillStyle=PAL.etsi;c.textAlign='center';c.globalAlpha=clamp((t-C('heure',1.0))/0.3);c.fillText(new Date(2026,10,27,18,42).toTimeString().slice(0,5),W/2,1300);c.restore();tag(c,'ELLE AIDE LES MÉDECINS',1420,clamp((t-C('orienter',3.0))/0.3),'vert',40);},
(c,t,d)=>planche(c,t,t,[['pomme','non',C('nourriture',0.6)-0.2,'nourriture'],['verre','non',C('boisson',1.2)-0.2,'boisson'],['pilule','non',C('medicament',1.8)-0.2,'médicament']],{kicker:'NE DONNE RIEN',cols:3,s:0.95,y:880}),
(c,t,d)=>{const [B,b]=salon(t);acteur(b,'heros',400,860,200,{look:0.9,ex:{eye:0.7,brow:0.3,mouth:0.5},near:{to:[400+1.45*200,860+0.6*200],hand:'grip',ang:-1.3},far:{bend:-1}});phone(b,400+1.45*200+Math.cos(-1.3)*0.34*200,860+0.6*200+Math.sin(-1.3)*0.34*200,-0.12,t,1.1);assis(b,t,940,880,{who:'femme',u:200});AMB(b);
  show(c,B,{x:720,y:1100,z:1.05});grade(c,t);bubble(c,W/2+60,1240,'ADRESSE + SYMPTÔMES',clamp((t-C('adresse',1.2))/0.3));tag(c,'DONNE L’ADRESSE EXACTE',T1,clamp((t-C('adresse',1.2))/0.3),'vert',40);tag(c,'SUIS LEURS INSTRUCTIONS',T2,clamp((t-C('suis',3.4))/0.3),'vert',40);},
(c,t,d)=>{const [B,b]=salon(t);acteur(b,'heros',440,900,200,{look:0.9,ex:{eye:0.6,brow:0,mouth:0},near:{to:[920,1100],hand:'open',ang:0.2},far:{bend:-1}});assis(b,t,940,880,{who:'femme',u:200,ex:{eye:0.6,brow:0,mouth:0}});AMB(b);
  show(c,B,{x:740,y:1100,z:1.1});grade(c,t);tag(c,'RASSURE-LA',T1,clamp((t-C('rassure',0.2))/0.3),'vert',46);tag(c,'RESTE AUPRÈS D’ELLE',T2,clamp((t-C('reste',1.6))/0.3),'vert',42);},
(c,t,d)=>fin(c,t,d,[['Mots, sourire, bras : un seul signe suffit',PAL.rouge],['112 tout de suite, même si ça passe',PAL.vert],['Retiens l’heure du début',PAL.vert],['Rien à manger, à boire, aucun médicament',PAL.rouge]]),
];

return SCENES[0];})();
const H2=(()=>{
['brûlent','courir','collés','feu'].forEach(w=>RED_W.add(w));
['étouffe','couverture','anti-feu','naturel','112','appelle'].forEach(w=>GREEN_W.add(w));
function jardin(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'dehors',T,{});b.fillStyle='#1e3a1e';b.fillRect(0,1500,WB,H-1500);
  // barbecue
  b.fillStyle='#222';b.beginPath();b.ellipse(1150,1340,150,40,0,0,TAU);b.fill();b.fillRect(1000,1330,300,70);b.fillRect(1060,1400,16,180);b.fillRect(1230,1400,16,180);flames(b,1150,1320,200,160,T,0.5,6);return [B,b];}
const AMB=b=>ambiance(b,[{x:1150,y:1200,r:1100,c:'rgba(255,150,70,0.75)'},LUNE(400,400),LAMPE(600,900,0.6,900)],'#3a3e4a');
function enFeu(b,T,x,y,u,k,o={}){const R=acteur(b,'ami',x,y,u,{lean:o.lean||0,look:1,ex:{eye:1,brow:1,mouth:0.6},near:o.near||{to:[x+1.2*u,y+0.2*u],hand:'open',ang:-1.2},far:o.far||{to:[x-0.6*u,y+0.4*u],hand:'open',bend:1},legs:true},{light:LT(u,1.2,'rgba(255,140,60,1)')});
  if(k>0)flames(b,x+0.1*u,y+2.6*u,1.0*u,1.6*u*k,T,k,8);return R;}
function couverture(b,x,y,w,h,a=1,ang=0){b.save();b.globalAlpha=a;b.translate(x,y);b.rotate(ang);b.fillStyle=lg(b,-w/2,0,w/2,0,[[0,'#a82a2a'],[0.5,'#d84a3a'],[1,'#a82a2a']]);b.beginPath();b.roundRect(-w/2,-h/2,w,h,30);b.fill();
  b.strokeStyle='rgba(0,0,0,0.2)';b.lineWidth=6;for(let i=1;i<4;i++){b.beginPath();b.moveTo(-w/2+i*w/4,-h/2);b.quadraticCurveTo(-w/2+i*w/4+20,0,-w/2+i*w/4,h/2);b.stroke();}b.restore();}
const SCENES=[
(c,t,d)=>{const [B,b]=jardin(t);enFeu(b,t,560,820,200,ease(seg(t,0.2,0.8)));AMB(b);const s=shake(t,3);accroche(c,t,d,B,camAt(t,d,{x:700+s.x,y:1050+s.y,z:1.1},{x:700,y:1030,z:1.2}),['tes vêtements','prenaient feu ?']);},
(c,t,d)=>{const [B,b]=jardin(t);enFeu(b,t,520,820,200,1);acteur(b,'heros',940,840,200,{lean:-0.1,look:1,ex:{eye:1,brow:0.8,mouth:0.5},near:{to:[940+1.4*200,840+0.4*200],hand:'open',ang:-0.2},legs:true},{mirror:true,light:LT(200,1,'rgba(255,150,70,1)')});AMB(b);
  show(c,B,{x:740,y:1060,z:1.05});grade(c,t);c.save();camXf(c,{x:740,y:1060,z:1.05});dashArrow(c,[[440,1250],[120,1250]],seg(t,0.3,0.9),PAL.rouge,10);xMark(c,200,1250,70,seg(t,0.9,1.2));c.restore();
  bubble(c,W/2+120,560,'NE COURS PAS !',clamp((t-C('courir',1.6))/0.3));tag(c,'EMPÊCHE-LA DE COURIR',T1,clamp((t-C('courir',1.6))/0.3),'rouge',42);},
(c,t,d)=>{const [B,b]=jardin(t);const k=ease(seg(t,C('etouffe',0.4),C('etouffe',0.4)+1.4));enFeu(b,t,520,820,200,1-k);
  acteur(b,'heros',lerp(940,780,k),840,200,{lean:-0.15,look:1,ex:{eye:0.9,brow:0.6,mouth:0.2},near:{to:[lerp(1180,700,k),lerp(1000,1200,k)],hand:'grip'},far:{to:[lerp(1150,640,k),lerp(900,1100,k)],hand:'grip',bend:1},legs:true},{mirror:true,light:LT(200,1,'rgba(255,150,70,1)')});
  couverture(b,lerp(1180,560,k),lerp(960,1300,k),lerp(260,420,k),lerp(360,720,k),1,lerp(0.3,0,k));AMB(b);show(c,B,{x:740,y:1060,z:1.05});grade(c,t);
  tag(c,'ÉTOUFFE LES FLAMMES',T1,clamp((t-C('etouffe',0.4))/0.3),'vert',44);tag(c,'COUVERTURE ANTI-FEU OU TISSU NATUREL',T2,clamp((t-C('couverture',1.8))/0.3),'vert',32);},
(c,t,d)=>{const [B,b]=jardin(t);couverture(b,560,1300,420,720,1,0);acteur(b,'heros',860,840,200,{look:1,ex:{eye:0.8,brow:0.5,mouth:0.4},near:{to:[860+1.45*200,840+0.6*200],hand:'grip',ang:-1.3},legs:true},{mirror:true,after:f=>phone(f,860+1.45*200+Math.cos(-1.3)*0.34*200,840+0.6*200+Math.sin(-1.3)*0.34*200,-0.12,t,1.1)});AMB(b);
  show(c,B,{x:740,y:1060,z:1.05});grade(c,t);tag(c,'APPELLE LE 112',T1,clamp((t-0.1)/0.3),'vert',50);},
(c,t,d)=>{planche(c,t,t,[['couverture','oui',0.2,'flammes étouffées'],['main','non',C('detache',0.6)-0.2,'ne pas détacher']],{kicker:'ENSUITE',y:860});tag(c,'VÊTEMENTS COLLÉS À LA PEAU : NE LES DÉTACHE PAS',1250,clamp((t-C('colles',2.0))/0.3),'rouge',30);},
(c,t,d)=>fin(c,t,d,[['Empêche la personne de courir',PAL.rouge],['Étouffe avec une couverture anti-feu',PAL.vert],['Appelle le 112',PAL.vert],['Ne détache pas ce qui colle à la peau',PAL.rouge]]),
];
ICO.main=c=>{c.fillStyle=rgb(PERSOS.heros.skin);c.beginPath();c.ellipse(0,20,50,60,0,0,TAU);c.fill();for(let i=0;i<4;i++){c.beginPath();c.roundRect(-46+i*24,-80,20,80,10);c.fill();}c.beginPath();c.ellipse(-60,20,16,40,-0.5,0,TAU);c.fill();};

return SCENES[0];})();
const H3=(()=>{
['flacon','ingestion','vomissement','aggraver','lait','graves','connaissance'].forEach(w=>RED_W.add(w));
['avis','centre','antipoisons','070','245','emballage','notice','âge','poids','produit','quantité','décris','suis','112'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(300,600,0.5)],'#5a5a62');
function flacon(b,x,y,s,a=0){b.save();b.translate(x,y);b.rotate(a);b.scale(s,s);ICO.flacon(b);b.restore();}
function scene(b,T,k,o={}){flacon(b,1080,1620,0.6,1.4);b.fillStyle='rgba(240,176,32,0.5)';b.beginPath();b.ellipse(1150,1660,70,14,0,0,TAU);b.fill();
  acteur(b,'enfant',920,1360,95,{look:0.2,ex:{eye:0.9,brow:0,mouth:0.2},near:{to:[920+1.0*95,1360+1.2*95],hand:'grip'},far:{bend:-1}},{mirror:true});
  const x=o.x??lerp(260,480,k);acteur(b,'heros',x,820,190,{lean:0.08*k,look:0.9,ex:o.ex||{eye:1,brow:0.9*k,mouth:0.5*k},near:o.near||{to:[x+1.1*190,820+0.6*190],hand:'open',ang:-0.6},far:{bend:-1},walk:o.walk});}
const SCENES=[
(c,t,d)=>{const [B,b]=salon(t);const k=ease(seg(t,0.2,1.2));scene(b,t,k,{walk:k>0&&k<1?t*1.6:null});AMB(b);accroche(c,t,d,B,camAt(t,d,{x:740,y:1150,z:1.0},{x:760,y:1180,z:1.1}),['ton enfant avalait','un produit toxique ?']);},
(c,t,d)=>{const [B,b]=salon(t);scene(b,t,1);AMB(b);show(c,B,camAt(t,d,{x:800,y:1250,z:1.1},{x:980,y:1450,z:1.6}));grade(c,t);
  tag(c,'UN FLACON OUVERT',T1,clamp((t-C('flacon',0.6))/0.3),'rouge',42);tag(c,'INGESTION ACCIDENTELLE ?',T2,clamp((t-C('ingestion',3.6))/0.3),'rouge',40);},
(c,t,d)=>planche(c,t,t,[['horloge','non',C('symptomes',1.0)-0.3,'n’attends pas'],['antipoison','oui',C('symptomes',1.0)+0.6,'avis spécialisé']],{kicker:'MÊME SANS SYMPTÔMES',y:860}),
(c,t,d)=>{planche(c,t,t,[['vomir','non',0.3,'pas de vomissement']],{kicker:'NE LE FAIS PAS VOMIR',y:820,s:1.8});tag(c,'ÇA PEUT AGGRAVER L’INTOXICATION',1250,clamp((t-C('vomissement',1.2)-0.8)/0.3),'rouge',36);},
(c,t,d)=>{planche(c,t,t,[['lait','non',C('lait',0.4)-0.2,'pas un antidote']],{kicker:'IDÉE REÇUE',y:820,s:1.8});tag(c,'LE LAIT NE NEUTRALISE PAS LE POISON',1250,clamp((t-C('lait',0.4))/0.3),'rouge',34);},
(c,t,d)=>{planche(c,t,t,[['antipoison','oui',C('centre',1.4)-0.3,'Centre Antipoisons']],{kicker:'EN BELGIQUE',y:820,s:1.8});c.save();c.font='900 84px M';c.fillStyle=PAL.etsi;c.textAlign='center';c.globalAlpha=clamp((t-C('numero',2.6))/0.3);c.fillText('070 245 245',W/2,1250);c.restore();},
(c,t,d)=>{planche(c,t,t,[['emballage','oui',C('emballage',0.6)-0.2,'emballage + notice']],{kicker:'GARDE À PORTÉE DE MAIN',y:820,s:1.8});},
(c,t,d)=>planche(c,t,t,[['enfant','oui',C('age',0.6)-0.2,'âge'],['balance','oui',C('poids',1.2)-0.2,'poids'],['flacon','oui',C('produit',2.2)-0.2,'produit'],['gorgee','oui',C('quantite',3.2)-0.2,'quantité']],{kicker:'INDIQUE',cols:2,s:0.85,y:720}),
(c,t,d)=>{const [B,b]=salon(t);const x=520;scene(b,t,1,{x,ex:{eye:0.8,brow:0.4,mouth:0.4+0.2*Math.sin(t*8)},near:{to:[x+1.45*190,820+0.6*190],hand:'grip',ang:-1.3}});phone(b,x+1.45*190+Math.cos(-1.3)*0.34*190,820+0.6*190+Math.sin(-1.3)*0.34*190,-0.12,t,1.0);AMB(b);
  show(c,B,{x:800,y:1150,z:1.1});grade(c,t);tag(c,'DÉCRIS SYMPTÔMES ET CIRCONSTANCES',T1,clamp((t-C('decris',0.2))/0.3),'vert',34);tag(c,'SUIS LES INSTRUCTIONS',T2,clamp((t-C('instructions',3.0))/0.3),'vert',42);},
(c,t,d)=>{planche(c,t,t,[['bebeKO','',C('graves',1.2)-0.2,'perte de connaissance'],['secours','oui',C('appelle',3.2)-0.3,'112']],{kicker:'SIGNES GRAVES',y:860});tag(c,'APPELLE LE 112',1250,clamp((t-C('appelle',3.2))/0.3),'vert',46);},
(c,t,d)=>fin(c,t,d,[['N’attends pas les symptômes',PAL.rouge],['Pas de vomissement, pas de lait',PAL.rouge],['Antipoisons : 070 245 245, emballage en main',PAL.vert],['Perte de connaissance : 112',PAL.vert]]),
];

return SCENES[0];})();
const H4=(()=>{
['puissance','triangle','danger'].forEach(w=>RED_W.add(w));
['droite','détresse','gilet','opposées','glissière','abri','alerte','112','gilets'].forEach(w=>GREEN_W.add(w));
function bord(T,o={}){const B=buf('w',WB,H),b=B.getContext('2d');autorouteCote(b,T,{vitesse:o.v??0});const cx=o.x??900;if(o.trafic)voiture(b,(T*900)%(WB+800)-400,1230,0.7,'#8a8e94',{});voiture(b,cx,o.y??1530,0.85,'#3c8fd0',{warning:o.warn,T});return [B,b];}
const JOUR=b=>ambiance(b,[{x:1200,y:200,r:1900,c:'rgba(255,240,210,0.55)'}],'#c8c8cc');
const GILET={...PERSOS.heros,shirt:[216,240,32],shirtD:[150,170,20]};
const SCENES=[
(c,t,d)=>{const [B]=vueConducteur(t,{kmh:Math.round(lerp(110,60,seg(t,0.3,d))),devant:0.3,vitesse:lerp(1.6,0.6,seg(t,0.3,d))});accroche(c,t,d,B,camAt(t,d,{x:WB/2,y:H/2,z:1.0},{x:WB/2,y:880,z:1.1}),['ta voiture tombait en panne','sur l’autoroute ?']);},
(c,t,d)=>{planche(c,t,t,[['moteurPanne','',0.2,'le moteur perd sa puissance']],{kicker:'SUR L’AUTOROUTE',y:820,s:1.8});},
(c,t,d)=>{const k=ease(seg(t,0.2,d-0.4));const [B,b]=bord(t,{x:lerp(-200,900,k),y:lerp(1330,1530,k),trafic:true});JOUR(b);show(c,B,{x:WB/2,y:1300,z:1.0});grade(c,t);tag(c,'HORS DES VOIES',T1,clamp((t-1.0)/0.3),'vert',44);tag(c,'LE PLUS À DROITE POSSIBLE',T2,clamp((t-C('droite',3.6))/0.3),'vert',40);},
(c,t,d)=>{const [B,b]=bord(t,{warn:true,trafic:true});JOUR(b);show(c,B,{x:900,y:1350,z:1.25});grade(c,t);tag(c,'FEUX DE DÉTRESSE',T1,clamp((t-C('detresse',1.2))/0.3),'vert',46);},
(c,t,d)=>planche(c,t,t,[['gilet','oui',C('gilet',0.6)-0.2,'gilet réfléchissant']],{kicker:'AVANT DE SORTIR',y:820,s:1.8}),
(c,t,d)=>{const k=ease(seg(t,C('opposees',2.4)-0.2,d));const [B,b]=bord(t,{warn:true,trafic:true});acteur(b,GILET,lerp(700,640,k),lerp(1383,1440,k),50,{look:0.2,ex:{eye:0.9,brow:0.5,mouth:0.1}});JOUR(b);show(c,B,{x:900,y:1350,z:1.2});grade(c,t);
  tag(c,'SORS CÔTÉ OPPOSÉ AU TRAFIC',T1,clamp((t-C('opposees',2.4))/0.3),'vert',38);},
(c,t,d)=>{const k=ease(seg(t,0.2,d-0.4));const [B,b]=bord(t,{warn:true,trafic:true});for(const [w,dx,s] of [[GILET,0,1],[{...PERSOS.femme,shirt:[216,240,32],shirtD:[150,170,20]},140,0.95]])acteur(b,w,lerp(640,420,k)+dx*0.5,lerp(1440,1555,k),50*s,{look:0.9,walk:k>0&&k<1?t*1.6:null,ex:{eye:0.9,brow:0.3,mouth:0.1}});JOUR(b);show(c,B,{x:800,y:1350,z:1.15});grade(c,t);
  tag(c,'DERRIÈRE LA GLISSIÈRE',T1,clamp((t-C('glissiere',2.0))/0.3),'vert',42);tag(c,'AVEC TES PASSAGERS',T2,clamp((t-2.8)/0.3),'vert',42);},
(c,t,d)=>{planche(c,t,t,[['triangle','non',C('triangle',1.0)-0.2,'pas de triangle']],{kicker:'EN FRANCE, SUR L’AUTOROUTE',y:820,s:1.8});},
(c,t,d)=>planche(c,t,t,[['glissiere','oui',0.2,'endroit sûr'],['secours','oui',C('appelle',3.6)-0.3,'112 si danger']],{kicker:'ALERTE LES SERVICES COMPÉTENTS',y:860}),
(c,t,d)=>planche(c,t,t,[['gilet','oui',C('gilets',1.8)-0.3,'gilets dans l’habitacle']],{kicker:'AVANT TON PROCHAIN TRAJET',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Bande d’arrêt, le plus à droite',PAL.vert],['Warnings + gilet avant de sortir',PAL.vert],['Derrière la glissière, pas de triangle',PAL.vert],['Danger immédiat : 112',PAL.rouge]]),
];

return SCENES[0];})();

['seconde','compte'].forEach(w=>RED_W.add(w));['18','heures','gestes','minute','abonne-toi'].forEach(w=>GREEN_W.add(w));
// accroche sans la signature (elle est dite à la fin)
function hook(H){return (c,t,d)=>{const sig=signature;signature=()=>{};try{H(c,t,d);}finally{signature=sig;}flash(c,t);};}
function flash(c,t){const a=1-clamp(t/0.18);if(a>0){c.fillStyle=`rgba(255,255,255,${0.35*a})`;c.fillRect(0,0,W,H);}}
function logoEtSi(c,cx,cy,s,a){if(a<=0)return;c.save();c.globalAlpha=a;c.translate(cx,cy);c.scale(s,s);c.textAlign='center';c.textBaseline='middle';c.font='900 210px M';c.letterSpacing='6px';
  c.shadowColor='rgba(0,0,0,0.6)';c.shadowBlur=30;c.fillStyle='#FF9F1C';c.fillText('ET SI',-70,0);c.fillStyle=PAL.blanc;c.fillText('?',345,0);c.shadowBlur=0;c.fillStyle=PAL.rouge;c.fillRect(-300,120,600*eout(a),16);c.restore();}
function chrono(c,x,y,r,t,a){if(a<=0)return;c.save();c.globalAlpha=a;c.translate(x,y);c.fillStyle='rgba(16,24,36,0.9)';c.beginPath();c.arc(0,0,r,0,TAU);c.fill();
  c.strokeStyle='rgba(255,255,255,0.2)';c.lineWidth=14;c.beginPath();c.arc(0,0,r,0,TAU);c.stroke();
  const k=(t*0.35)%1;c.strokeStyle=PAL.rouge;c.lineWidth=14;c.lineCap='round';c.beginPath();c.arc(0,0,r,-Math.PI/2,-Math.PI/2+TAU*k);c.stroke();
  for(let i=0;i<12;i++){const an=i/12*TAU;c.strokeStyle=PAL.blanc;c.lineWidth=i%3?5:9;c.beginPath();c.moveTo(Math.cos(an)*r*0.72,Math.sin(an)*r*0.72);c.lineTo(Math.cos(an)*r*0.84,Math.sin(an)*r*0.84);c.stroke();}
  const an=-Math.PI/2+TAU*k;c.strokeStyle=PAL.blanc;c.lineWidth=10;c.beginPath();c.moveTo(0,0);c.lineTo(Math.cos(an)*r*0.66,Math.sin(an)*r*0.66);c.stroke();c.fillStyle=PAL.rouge;c.beginPath();c.arc(0,0,16,0,TAU);c.fill();c.restore();}
const SCENES=[hook(H0),hook(H1),hook(H2),hook(H3),hook(H4),
(c,t,d)=>{darkBg(c);flash(c,t);chrono(c,W/2,800,250,t,clamp(t/0.3));
  c.save();c.textAlign='center';c.font='900 86px M';c.fillStyle=PAL.blanc;c.globalAlpha=clamp(t/0.3);c.fillText('Dans ces moments-là,',W/2,300);
  c.fillStyle=PAL.rouge;c.globalAlpha=clamp((t-C('seconde',1.2)+0.3)/0.3);c.font='900 96px M';c.fillText('chaque seconde compte',W/2,1200);c.restore();grade(c,t,{vig:0.45});},
(c,t,d)=>{planche(c,t,t,[['horloge','',C('jour',0.4)-0.2,'chaque jour à 18 h'],['secours','oui',C('gestes',2.4)-0.3,'les bons gestes'],['sablier','',C('minute',3.6)-0.3,'moins d’une minute']],{kicker:'SUR LA CHAÎNE',cols:3,s:0.95,y:900});
  logoEtSi(c,W/2+30,470,0.62,clamp(t/0.3));},
(c,t,d)=>{darkBg(c);const g=rg(c,W/2,700,0,900,[[0,'rgba(255,140,40,0.22)'],[1,'rgba(0,0,0,0)']]);c.fillStyle=g;c.fillRect(0,0,W,H);
  logoEtSi(c,W/2+30,520,1.15,clamp(t/0.35));button(c,'ABONNE-TOI',1150,clamp((t-C('abonne',0.3))/0.3),true);signature(c,t,C('saurais',1.4)-0.2);
  c.save();c.font='700 40px M';c.fillStyle='rgba(245,245,245,0.75)';c.textAlign='center';c.globalAlpha=clamp((t-0.6)/0.4);c.fillText('1 vidéo par jour à 18 h',W/2,1300);c.restore();
  grade(c,t,{vig:0.45});const fo=ease(seg(t,d-0.9,d));if(fo>0){c.fillStyle=`rgba(4,6,10,${fo})`;c.fillRect(0,0,W,H);}},
];