['silhouette','confond','manque'].forEach(w=>RED_W.add(w));['clairs','réfléchissants','visible','prudence','tenue'].forEach(w=>GREEN_W.add(w));
function rue(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'dehors',T);b.fillStyle='#f4f4f4';for(let i=0;i<6;i++)b.fillRect(180+i*120,1660,70,200);return [B,b];}
const NUIT=b=>ambiance(b,[{x:1220,y:720,r:700,c:'rgba(255,226,168,0.55)'}],'#4a5468');
const SOMBRE={...PERSOS.heros,shirt:[34,36,42],shirtD:[20,20,24],pants:[26,28,32]};
const SCENES=[
(c,t,d)=>{const [B,b]=rue(t);role(b,SOMBRE,520,1060,160,{walk:t*1.4,look:0.8});NUIT(b);phares(b,1280,1720,-1,ease(seg(t,0.6,1.4)));accroche(c,t,d,B,camAt(t,d,{x:720,y:1150,z:1.0},{x:720,y:1170,z:1.08}),['tu traversais une rue','sans être visible','la nuit ?']);},
(c,t,d)=>{const [B,b]=rue(t);role(b,SOMBRE,520,1060,160,{walk:t*1.4,look:0.8});NUIT(b);phares(b,1280,1720,-1,1);show(c,B,camAt(t,d,{x:720,y:1150,z:1.08},{x:700,y:1250,z:1.3}));grade(c,t);tag(c,'TU RENTRES À PIED',T1,clamp((t-0.3)/0.3),'sombre',42);tag(c,'TA SILHOUETTE SE CONFOND',T2,clamp((t-C('silhouette',2.6))/0.3),'rouge',40);},
(c,t,d)=>planche(c,t,t,[['yeux','oui',C('visibilite',1.0)-0.2,'fais-toi remarquer']],{kicker:'QUAND LA VISIBILITÉ BAISSE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['vetementClair','oui',C('clairs',0.8)-0.3,'vêtements clairs']],{kicker:'PLUS VISIBLE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['reflechissant','oui',C('accessoires',0.6)-0.2,'accessoires réfléchissants']],{kicker:'UN COMPLÉMENT UTILE',y:820,s:1.8}),
(c,t,d)=>planche(c,t,t,[['phare','',0.3,'conducteurs'],['carrefour','oui',C('passages',3.6)-0.3,'passages piétons']],{kicker:'PRUDENCE AUSSI AU VOLANT',y:860}),
(c,t,d)=>planche(c,t,t,[['vetementClair','oui',C('tenue',0.8)-0.3,'tenue adaptée au trajet']],{kicker:'AVANT DE PARTIR',y:820,s:1.8}),
(c,t,d)=>fin(c,t,d,[['La nuit, tu te confonds avec le décor',PAL.rouge],['Vêtements clairs',PAL.vert],['Accessoires réfléchissants',PAL.vert],['Conducteurs : prudence aux passages',PAL.vert]]),
];
