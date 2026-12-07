CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['flacon','ingestion','vomissement','aggraver','lait','graves','connaissance'].forEach(w=>RED_W.add(w));
['avis','centre','antipoisons','070','245','emballage','notice','âge','poids','produit','quantité','décris','suis','112'].forEach(w=>GREEN_W.add(w));
function salon(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{radiateur:false});return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(760,500,1.1),LAMPE(300,600,0.5)],'#5a5a62');
function flacon(b,x,y,s,a=0){b.save();b.translate(x,y);b.rotate(a);b.scale(s,s);ICO.flacon(b);b.restore();}
function scene(b,T,k,o={}){flacon(b,1080,1620,0.6,1.4);b.fillStyle='rgba(240,176,32,0.5)';b.beginPath();b.ellipse(1150,1660,70,14,0,0,TAU);b.fill();
  acteur(b,'enfant',920,1360,95,{look:0.2,ex:{eye:0.9,brow:0,mouth:0.2},near:{to:[920+1.0*95,1360+1.2*95],hand:'grip'},far:{bend:-1}},{mirror:true});
  const x=o.x??lerp(260,480,k);acteur(b,'heros',x,820,190,{lean:0.08*k,look:0.9,ex:o.ex||{eye:1,brow:0.9*k,mouth:0.5*k},near:o.near||{to:[x+1.1*190,820+0.6*190],hand:'open',ang:-0.6},far:{bend:-1},walk:o.walk});}
const E=T=>salon(T),A=b=>AMB(b);
function petit(b,T,x,o={}){return heros2(b,T,x,o.k||0,{who:PERSOS.enfant,U:80,turn:0.7,look:-0.8,ex:o.ex||{eye:0.9,brow:0.4,mouth:0.3}});}
const SCENES=[
sc2({env:E,amb:A,hook:['ton enfant avalait','un produit toxique ?'],x:520,g:'visage',at:['saurais',0.6],ex:'peur',tr:0.3,pre:(b,T)=>flacon(b,900,1560,1,0),post:(b,T)=>petit(b,T,1000),cam:{x:780,y:1080,z:1.0}}),
sc2({env:E,amb:A,x:520,g:'pointe',at:['flacon',0.6],ex:'inquiet',look:1,pre:(b,T)=>flacon(b,900,1560,1,0),post:(b,T)=>petit(b,T,1000),cam:{x:780,y:1080,z:1.05},cible:[[900,1520],'flacon',0.6,90],tags:[['UN FLACON OUVERT','rouge','flacon',0.6],['INGESTION ACCIDENTELLE ?','rouge','ingestion',2.4]]}),
sc2({env:E,amb:A,x:520,g:'tel',at:['symptomes',0.8],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'inquiet',post:(b,T)=>petit(b,T,1000),bul:[['antipoison','oui','avis spécialisé','symptomes',1.6]],tags:[['MÊME SANS SYMPTÔMES','sombre','saurais',0.2],['DEMANDE UN AVIS TOUT DE SUITE','vert','symptomes',1.6]]}),
sc2({env:E,amb:A,x:560,g:'stop',at:['vomissement',0.6],ex:'calme',look:1,post:(b,T)=>petit(b,T,1000),bul:[['vomir','non','ne le fais pas vomir','vomissement',0.6]],tags:[['NE LE FAIS PAS VOMIR','rouge','vomissement',0.6],['ÇA PEUT AGGRAVER L’INTOXICATION','rouge','vomissement',2.0]]}),
sc2({env:E,amb:A,x:560,g:'stop',at:['lait',0.6],ex:'calme',look:1,post:(b,T)=>petit(b,T,1000),bul:[['lait','non','pas de lait','lait',0.6]],tags:[['IDÉE REÇUE','sombre','saurais',0.2],['LE LAIT NE NEUTRALISE PAS LE POISON','rouge','lait',0.6]]}),
sc2({env:E,amb:A,x:560,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,post:(b,T)=>petit(b,T,1000),big:['070 245 245',PAL.vert,'numero',1.6,96],tags:[['EN BELGIQUE','sombre','saurais',0.2],['CENTRE ANTIPOISONS','vert','centre',1.0]]}),
sc2({env:E,amb:A,x:560,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},gF:'poitrineF',tenirF:{nom:'flacon',s:0.0055},ex:'parle',parle:true,cam:{x:740,y:1000,z:1.2},cible:['main','emballage',0.8,80],tags:[['GARDE L’EMBALLAGE ET LA NOTICE','vert','emballage',0.6]]}),
sc2({env:E,amb:A,x:560,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,post:(b,T)=>petit(b,T,1000),bul:[['enfant','','âge','age',0.6],['balance','','poids','poids',1.2],['flacon','','produit, quantité','produit',1.9]],tags:[['INDIQUE','vert','age',0.4]]}),
sc2({env:E,amb:A,x:560,g:'tel',tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'parle',parle:true,tilt:Math.sin(1)*0.05,post:(b,T)=>petit(b,T,1000),tags:[['DÉCRIS SYMPTÔMES ET CIRCONSTANCES','vert','decris',0.4],['SUIS LES INSTRUCTIONS','vert','instructions',2.6]]}),
sc2({env:E,amb:A,x:560,g:'tel',at:['appelle',2.6],tenir:{nom:'smartphone',s:0.006,ang:-0.3},ex:'peur',tr:0.3,post:(b,T)=>petit(b,T,1000,{k:0.8,ex:{eye:0.1,brow:0.3,mouth:0.1}}),big:['112',PAL.vert,'appelle',2.6,120],tags:[['SIGNES GRAVES ?','rouge','graves',1.0],['APPELLE LE 112','vert','appelle',2.6]]}),
sc2({env:E,amb:A,x:620,k:0.6,g:(x,y,U)=>({to:[x+1.3*U,y+0.8*U+Math.sin(TNOW*5)*0.05*U],hand:'grip',ang:-0.3}),tenir:{nom:'linge',s:0.004},ex:'concentre',look:1,post:(b,T)=>petit(b,T,900),cam:{x:760,y:1150,z:1.2},bul:[['vomir','non','sans le faire vomir','xretire',2.4]],tags:[['RETIRE CE QU’IL RESTE DANS SA BOUCHE','vert','xretire',0.4]]}),
sc2({env:E,amb:A,pre:(b,T)=>{b.fillStyle='#8a6a4a';b.fillRect(900,380,320,260);b.fillStyle='#6a4a32';b.fillRect(910,390,300,240);},x:760,g:(x,y,U)=>({to:[980,520],hand:'grip',ang:-0.6}),at:['xhauteur',0.6],tenir:{nom:'flacon',s:0.0055},ex:'calme',look:1,post:(b,T)=>petit(b,T,1180),cam:{x:860,y:980,z:1.05},bul:[['gorgee','non','jamais dans une bouteille','xhauteur',2.6]],tags:[['EN HAUTEUR, DANS L’EMBALLAGE D’ORIGINE','vert','xhauteur',0.6]]}),
(c,t,d)=>fin(c,t,d,[['N’attends pas les symptômes',PAL.rouge],['Pas de vomissement, pas de lait',PAL.rouge],['Antipoisons : 070 245 245, emballage en main',PAL.vert],['Perte de connaissance : 112',PAL.vert]]),
];
