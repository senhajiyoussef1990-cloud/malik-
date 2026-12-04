CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['confusion','intoxication','symptômes'].forEach(w=>RED_W.add(w));
['antipoisons','070','245','notice','pharmacien','médecin','prépare','lis'].forEach(w=>GREEN_W.add(w));
function cuisine(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'cuisine',T,{plaques:false});b.fillStyle='#c9b48a';b.fillRect(300,1150,800,46);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(735,700,1.0),LAMPE(500,900,0.5,900),LUNE(200,700)],'#4a4a52');
function boites(b,x,y){for(const [dx,col] of [[0,'#3c8fd0'],[150,'#d33a3a'],[300,'#40b070']]){b.fillStyle='#f2f2f2';b.beginPath();b.roundRect(x+dx,y-120,110,120,10);b.fill();b.fillStyle=col;b.fillRect(x+dx,y-80,110,36);}
  b.save();b.translate(x+200,y-10);b.scale(0.35,0.35);ICO.pilule(b);b.restore();}
const H20=(b,T,o)=>heros2(b,T,o.x??620,0,{look:0.3,...o});
const deux=(k)=>({near:(x,y,U)=>mix2(G2.reposN(x,y,U),{to:[x+1.0*U,y+1.3*U],hand:'grip',ang:-0.6},k),far:(x,y,U)=>mix2(G2.reposF(x,y,U),{to:[x-1.0*U,y+1.3*U],hand:'grip',ang:-2.5,bend:-1},k)});
const SCENES=[
// 0 : il regarde sa boîte de médicaments… et réalise l'erreur
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);const a=ease(seg(t,1.2,2.0));H20(b,t,{ex:{eye:1,brow:1.1*a,mouth:0.7*a},tilt:0.1*(1-a),near:G2.poitrine,tenir:{nom:'pilule',s:0.006},far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.visage(x,y,U),0),look:lerp(0.2,0.9,a)});AMB(b);
  accroche(c,t,d,B,camAt(t,d,{x:740,y:800,z:1.05},{x:740,y:780,z:1.15}),['tu te trompais','de dose de médicament ?']);},
// 1 : deux traitements dans les mains : il hésite entre les deux
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);const k=ease(seg(t,0.2,0.9));H20(b,t,{...deux(k),tenir:{nom:'pilule',s:0.0055},tenirF:{nom:'flacon',s:0.0055},look:Math.sin(t*2.2)*0.9,ex:{eye:0.9,brow:0.7,mouth:0.15}});AMB(b);
  vue2(c,B,{x:740,y:960,z:1.2});tag(c,'UNE CONFUSION ENTRE DEUX DOSES',T1,clamp((t-C('confusion',0.5))/0.3),'rouge',38);tag(c,'SURTOUT AVEC PLUSIEURS TRAITEMENTS',T2,clamp((t-C('plusieurs',3.4))/0.3),'rouge',34);},
// 2 : il appelle tout de suite le Centre Antipoisons
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);const kp=ease(seg(t,C('contacte',2.2)-0.6,C('contacte',2.2)));H20(b,t,{ex:{eye:1,brow:0.7,mouth:0.3},near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.tel(x,y,U),kp),tenir:kp>0.5?{nom:'smartphone',s:0.006,ang:-0.3}:null,far:G2.poitrineF,tenirF:{nom:'pilule',s:0.0055}});AMB(b);
  vue2(c,B,{x:740,y:980,z:1.15});gros2(c,'070 245 245',1270,clamp((t-C('numero',4.4))/0.3),PAL.vert,96);tag(c,'POSSIBLE INTOXICATION ?',T1,clamp((t-0.3)/0.3),'rouge',40);tag(c,'CENTRE ANTIPOISONS',T2,clamp((t-C('centre',3.2))/0.3),'vert',42);},
// 3 : même sans symptômes : notice et boîte prêtes à la main
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);const k=ease(seg(t,C('notice',3.0)-0.8,C('notice',3.0)));H20(b,t,{ex:{eye:0.9,brow:0.5,mouth:0.2},...deux(k),tenir:k>0.5?{nom:'notice',s:0.0062}:null,tenirF:k>0.5?{nom:'pilule',s:0.0055}:null,look:0});AMB(b);
  vue2(c,B,{x:740,y:960,z:1.2});tag(c,'PAS DE SYMPTÔMES ? N’ATTENDS PAS',T1,clamp((t-0.3)/0.3),'rouge',36);tag(c,'PRÉPARE LA NOTICE ET LE NOM',T2,clamp((t-C('notice',3.0))/0.3),'vert',38);},
// 4 : au téléphone, il écoute et acquiesce
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);H20(b,t,{ex:{eye:0.9,brow:0.3,mouth:0.15},tilt:Math.sin(t*3)*0.05,near:G2.tel,tenir:{nom:'smartphone',s:0.006,ang:-0.3},far:G2.poitrineF,tenirF:{nom:'notice',s:0.0055}});AMB(b);
  vue2(c,B,{x:740,y:980,z:1.15});bulle2(c,'antipoison',W-210,760,0.8,clamp((t-0.5)/0.3),'oui','les professionnels');tag(c,'ILS TE DIRONT QUOI FAIRE',T1,clamp((t-C('conduite',2.0)-0.4)/0.3),'vert',42);},
// 5 : pour la suite : il lit la notice, demande au pharmacien
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);const k=ease(seg(t,C('lis',1.9)-0.6,C('lis',1.9)));H20(b,t,{ex:{eye:0.8,brow:0.6,mouth:0.1},tilt:0.12,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.poitrine(x,y,U),k),far:(x,y,U)=>mix2(G2.reposF(x,y,U),G2.poitrineF(x,y,U),k),tenir:k>0.5?{nom:'notice',s:0.0075,dx:-0.3,dy:-0.4}:null});AMB(b);
  vue2(c,B,{x:740,y:960,z:1.2});bulle2(c,'pharmacien',W-210,800,0.8,clamp((t-C('pharmacien',3.5))/0.3),'oui','pharmacien, médecin');tag(c,'POUR ÉVITER UNE NOUVELLE ERREUR',T1,clamp((t-0.2)/0.3),'sombre',36);tag(c,'LIS LA NOTICE, DEMANDE CONSEIL',T2,clamp((t-C('lis',1.9))/0.3),'vert',38);},
// + : chaque médicament dans sa boîte, avec sa notice
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);const k=ease(seg(t,0.4,1.4));H20(b,t,{ex:{eye:0.9,brow:0.3,mouth:0.15},look:0,...deux(1),tenir:{nom:'pilule',s:0.0055},tenirF:k<0.9?{nom:'notice',s:0.0055,dx:lerp(0,0.6,k)}:null});AMB(b);
  vue2(c,B,{x:740,y:960,z:1.2});tag(c,'DANS SA BOÎTE D’ORIGINE',T1,clamp((t-C('origine',1.6))/0.3),'vert',42);tag(c,'AVEC SA NOTICE',T2,clamp((t-2.4)/0.3),'vert',44);},
// + : il prépare un pilulier pour la semaine
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);b.save();b.translate(930,1130);b.fillStyle='#e8eef4';b.beginPath();b.roundRect(-150,-40,300,60,10);b.fill();for(let i=0;i<7;i++){b.fillStyle=['#e57373','#ffb74d','#fff176','#81c784','#64b5f6','#9575cd','#f06292'][i];b.fillRect(-142+i*42,-36,36,24);}b.restore();
  const a=Math.max(0,Math.sin(t*2.4));H20(b,t,{ex:{eye:0.8,brow:0.2,mouth:0.15},look:0,tilt:0.15,near:(x,y,U)=>({to:[910+60*Math.sin(t*1.2),1090-40*a],hand:'grip',ang:0.6}),tenir:{nom:'pilule',s:0.004}});AMB(b);
  vue2(c,B,{x:780,y:1000,z:1.25},()=>{cible2(c,930,1120,170,clamp((t-C('pilulier',0.5))/0.3),t);});tag(c,'UN PILULIER PRÉPARÉ À L’AVANCE',T1,clamp((t-C('pilulier',0.5))/0.3),'vert',36);tag(c,'MOINS DE DOUBLES PRISES',T2,clamp((t-2.4)/0.3),'vert',40);},
// + : jamais double dose pour compenser
(c,t,d)=>{const [B,b]=cuisine(t);boites(b,780,1150);const s=ease(seg(t,C('double',0.6)-0.4,C('double',0.6)));H20(b,t,{ex:{eye:1,brow:0.6,mouth:0.3},look:1,near:(x,y,U)=>mix2(G2.reposN(x,y,U),G2.stop(x,y,U),s)});AMB(b);
  vue2(c,B,{x:740,y:980,z:1.15});bulle2(c,'pilule',W-200,860,0.85,s,'non','2 doses d’un coup');tag(c,'NE DOUBLE JAMAIS LA DOSE',T1,clamp((t-C('double',0.6))/0.3),'rouge',42);tag(c,'SAUF AVIS D’UN PROFESSIONNEL',T2,clamp((t-3.6)/0.3),'jaune',38);},
// + : il range les médicaments en hauteur, dans une armoire fermée
(c,t,d)=>{const [B,b]=cuisine(t);b.fillStyle='#8a6a4a';b.fillRect(900,380,320,260);b.fillStyle='#6a4a32';b.fillRect(910,390,300,240);const op=1-ease(seg(t,2.6,3.4));b.fillStyle='#9a7a5a';b.fillRect(910,390,300*op,240);
  const k=ease(seg(t,0.4,1.6));heros2(b,t,760,0,{ex:{eye:0.9,brow:0.2,mouth:0.2},look:1,near:(x,y,U)=>mix2(G2.poitrine(x,y,U),{to:[980,520],hand:'grip',ang:-0.6},k),tenir:k<0.95?{nom:'pilule',s:0.0055}:null});
  acteur(b,'enfant',1180,1640-6.35*70,70,{legs:true,look:-0.6,turn:0.6,ex:{eye:1,brow:0.2,mouth:0.3},near:{to:[1180+0.6*70,1640-6.35*70-0.6*70],hand:'open'}});AMB(b);
  vue2(c,B,{x:860,y:960,z:1.05},()=>{cible2(c,1060,510,170,clamp((t-C('enfants',1.6))/0.3),t);});tag(c,'HORS DE PORTÉE DES ENFANTS',T1,clamp((t-C('enfants',1.6))/0.3),'vert',38);tag(c,'DANS UN ENDROIT FERMÉ',T2,clamp((t-3.0)/0.3),'vert',42);},
(c,t,d)=>fin(c,t,d,[['Erreur de dose : n’attends pas',PAL.rouge],['Centre Antipoisons : 070 245 245',PAL.vert],['Garde la notice et le nom du médicament',PAL.vert],['Demande conseil au pharmacien',PAL.vert]]),
];
