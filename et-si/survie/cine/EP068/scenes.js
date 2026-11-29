['secousses','tomber','fenêtres','répliques','flammes','endommagé'].forEach(w=>RED_W.add(w));['table','tête','torse','accroupis-toi','mur'].forEach(w=>GREEN_W.add(w));
function salon(T,k){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'salon',T,{nuit:false});if(k>0){for(let i=0;i<5;i++){const r=mulberry(i+3);const ph=((T*0.9+r())%1);b.fillStyle=['#a0524a','#3c6e8f','#d9b25a','#6a8a4a','#c86a2a'][i];b.save();b.translate(580+i*60,640+ph*900*k);b.rotate(ph*4);b.fillRect(-18,-50,36,100);b.restore();}}return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(700,300,1.1)],'#8a8e96');
function scene(b,T,k){role(b,'heros',420,1000,170,{lean:0.1*k,look:0.9,eye:1,brow:0.8*k,mouth:0.4*k,near:k>0.3?{to:[420+0.4*170,1000-0.9*170],hand:'open'}:{}});}
function secoue(cam,t,a){const s=shake(t,a);return {...cam,x:cam.x+s.x,y:cam.y+s.y};}
const SCENES=[
(c,t,d)=>{const k=ease(seg(t,0.3,0.8));const [B,b]=salon(t,k);scene(b,t,k);AMB(b);accroche(c,t,d,B,secoue(camAt(t,d,{x:740,y:1050,z:1.05},{x:740,y:1060,z:1.12}),t,14*k),['la terre tremblait','pendant que tu étais','chez toi ?']);},
(c,t,d)=>{const [B,b]=salon(t,1);scene(b,t,1);AMB(b);show(c,B,secoue(camAt(t,d,{x:740,y:1060,z:1.12},{x:700,y:1150,z:1.3}),t,12));grade(c,t);tag(c,'LES OBJETS TOMBENT',T1,clamp((t-C('tomber',1.6))/0.3),'rouge',42);tag(c,'PROTÈGE-TOI PENDANT LES SECOUSSES',T2,clamp((t-3.0)/0.3),'vert',36);},
(c,t,d)=>planche(c,t,t,[['table','oui',C('table',1.4)-0.3,'sous une table solide']],{kicker:'ABRITE-TOI',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['protegeTete','oui',C('tete',0.8)-0.3,'tête et torse']],{kicker:'PROTÈGE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['murInterieur','oui',C('accroupis',2.4)-0.3,'mur intérieur, loin des vitres']],{kicker:'PAS DE MEUBLE SOLIDE ?',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['replique','',C('repliques',2.0)-0.3,'répliques'],['flamme','non',C('flammes',3.4)-0.3,'pas de flammes']],{kicker:'APRÈS LES SECOUSSES',y:860}),
(c,t,d)=>planche(c,t,t,[['fissure','non',C('endommage',1.6)-0.3,'n’y retourne pas']],{kicker:'BÂTIMENT ENDOMMAGÉ ?',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['Sous une table solide, tiens-la',PAL.vert],['Protège ta tête et ton torse',PAL.vert],['Sinon : mur intérieur, loin des fenêtres',PAL.vert],['Après : répliques, pas de flammes',PAL.rouge]]),
];
