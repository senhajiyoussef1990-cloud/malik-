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
(c,t,d)=>fin(c,t,d,[['Erreur de dose : n’attends pas',PAL.rouge],['Centre Antipoisons : 070 245 245',PAL.vert],['Garde la notice et le nom du médicament',PAL.vert],['Demande conseil au pharmacien',PAL.vert]]),
];
