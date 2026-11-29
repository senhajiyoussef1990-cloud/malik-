['fumée','feu','filmer','danger'].forEach(w=>RED_W.add(w));['éloigne-toi','perpendiculairement','route','112','repères','aide'].forEach(w=>GREEN_W.add(w));
function sentier(T,k){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'sentier',T);fumee(b,1150,900,1.6,T,'rgba(70,66,62,',1.6*k);b.save();b.globalCompositeOperation='lighter';b.fillStyle=rg(b,1150,950,0,600,[[0,`rgba(255,120,40,${0.5*k})`],[1,'rgba(0,0,0,0)']]);b.fillRect(0,0,WB,H);b.restore();return [B,b];}
function scene(b,T,k){role(b,'heros',520,1000,180,{look:0.95,eye:1,brow:0.7*k,mouth:0.35*k,turn:0.1});}
const SCENES=[
(c,t,d)=>{const k=ease(seg(t,0,d));const [B,b]=sentier(t,k);scene(b,t,k);accroche(c,t,d,B,camAt(t,d,{x:760,y:1000,z:1.0},{x:780,y:1010,z:1.08}),['un feu de forêt','te surprenait','en randonnée ?']);},
(c,t,d)=>{const [B,b]=sentier(t,1);scene(b,t,1);show(c,B,camAt(t,d,{x:780,y:1010,z:1.08},{x:760,y:1060,z:1.25}));grade(c,t);tag(c,'UNE COLONNE DE FUMÉE',T1,clamp((t-C('fumee',1.0))/0.3),'rouge',42);tag(c,'NE FILME PAS, PARS',T2,clamp((t-C('filmer',6.0))/0.3),'rouge',42);},
(c,t,d)=>planche(c,t,t,[['feuForet','non',C('eloigne',0.3),'éloigne-toi'],['vent','oui',C('vent',4.4)-0.3,'vent de côté']],{kicker:'PAR LES CHEMINS EXISTANTS',y:860}),
(c,t,d)=>{planche(c,t,t,[['route','oui',C('route',1.6)-0.3,'route, village'],['feuForet','non',C('retourne',5.0)-0.3,'ne reviens pas']],{kicker:'REJOINS',y:860});},
(c,t,d)=>{planche(c,t,t,[['secours','oui',C('appelle',0.6)-0.2,'112'],['adresses','oui',C('reperes',3.6)-0.3,'tes repères']],{kicker:'DÈS QUE TU PEUX',y:860});},
(c,t,d)=>planche(c,t,t,[['evacuer','oui',C('capte',1.6),'continue'],['voisins','oui',C('aide',3.4)-0.3,'demande de l’aide']],{kicker:'PLUS DE RÉSEAU ?',y:860}),
(c,t,d)=>fin(c,t,d,[['Ne filme pas : pars',PAL.rouge],['Éloigne-toi, perpendiculaire au vent',PAL.vert],['Vise une route ou une zone habitée',PAL.vert],['112 avec des repères précis',PAL.vert]]),
];
