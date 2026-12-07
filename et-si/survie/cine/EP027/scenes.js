CONTOUR=6;MAIN=1.45;SIG_Y=1300;
['éclat','violemment','douleur','trouble','pénétrer','globe','extraire','intense','altérée'].forEach(w=>RED_W.add(w));
['consultation','urgente','ophtalmologique','explique','matériau','examens'].forEach(w=>GREEN_W.add(w));
function atelier(T){const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'atelier',T);return [B,b];}
const AMB=b=>ambiance(b,[LAMPE(800,400,1.1),{x:870,y:1060,r:700,c:'rgba(255,190,90,0.5)'}],'#6a6660');
function etincelles(c,x,y,T,a=1,vers=null){if(a<=0)return;c.save();c.globalCompositeOperation='lighter';for(let i=0;i<26;i++){const r=mulberry(i),p=((T*1.6+r())%1);const ang=-Math.PI*0.75+r()*0.9,v=180+r()*260;
  const px=vers&&i===0?lerp(x,vers[0],clamp(p*1.4)):x+Math.cos(ang)*v*p,py=vers&&i===0?lerp(y,vers[1],clamp(p*1.4)):y+Math.sin(ang)*v*p+200*p*p;c.fillStyle=`rgba(255,${200-p*100|0},80,${a*(1-p)})`;c.beginPath();c.arc(px,py,i===0&&vers?9:4,0,TAU);c.fill();}c.restore();}
function bricoleur(b,T,x,y,u,k){const E=[x+0.92*u,y-0.55*u];acteur(b,'heros',x,y,u,{lean:0.1-0.15*k,look:0.85,ex:{eye:lerp(0.8,0.15,k),brow:0.9*k,mouth:0.5*k},near:k>0.5?{to:E,hand:'open',ang:-2.4}:{to:[860,1030],hand:'grip',ang:0},far:k>0.5?{bend:-1}:{to:[820,1060],hand:'grip',bend:-1}});return E;}
const E=T=>atelier(T),A=b=>AMB(b);
const lunettes=(b,P)=>{b.save();b.strokeStyle='#cfe8f6';b.lineWidth=7;b.fillStyle='rgba(200,230,250,0.35)';const y=P.yNeck-0.78*P.U;b.beginPath();b.roundRect(P.x-0.62*P.U,y-0.18*P.U,1.24*P.U,0.36*P.U,0.15*P.U);b.fill();b.stroke();b.restore();};
const SCENES=[
sc2({env:E,amb:A,hook:['un éclat de métal','frappait ton œil ?'],g:'visage',at:['saurais',0.5],ex:{eye:0.2,brow:1.1,mouth:0.8},tr:0.5,over:(c,t,P)=>etincelles(c,P.x+260,P.yNeck+200,t,clamp(1-t/1.5)),cam:{x:760,y:1060,z:1.0}}),
sc2({env:E,amb:A,g:'visage',ex:{eye:0.2,brow:1.1,mouth:0.7},tr:0.3,over:(c,t,P)=>etincelles(c,P.x+260,P.yNeck+200,t,clamp(1-t/1.0)),tags:[['UN ÉCLAT PROJETÉ VERS TON VISAGE','rouge','eclat',0.6]]}),
sc2({env:E,amb:A,g:'visage',ex:{eye:0.3,brow:1.0,mouth:0.4},cam:'tete',zoom:[0.3,1.4],cible:['tete','douleur',0.8,100],tags:[['DOULEUR SOUDAINE, VISION TROUBLE','rouge','douleur',0.8],['BLESSURE SÉRIEUSE POSSIBLE','rouge','vision',2.4]]}),
sc2({env:E,amb:A,g:'visage',ex:{eye:0.3,brow:1.0,mouth:0.4},cam:'tete',bul:[['eclat','','fragment','globe',1.0]],tags:[['ATTENTION','sombre','saurais',0.2],['IL PEUT PÉNÉTRER DANS L’ŒIL','rouge','globe',1.0]]}),
sc2({env:E,amb:A,g:'menton',ex:'concentre',bul:[['cil','','un simple cil','cil',1.0],['eclat','non','≠ éclat projeté','cil',2.2]],tags:[['CE N’EST PAS LA MÊME CHOSE','jaune','cil',0.8]]}),
sc2({env:E,amb:A,g:'stop',at:['extraire',0.8],ex:'calme',bul:[['pince','non','ne l’extrais pas','extraire',0.8]],tags:[['FRAGMENT PÉNÉTRANT','sombre','saurais',0.2],['NE TENTE PAS DE LE RETIRER','rouge','extraire',0.8]]}),
sc2({env:E,amb:A,walk:[560,820,0.5,2.2],g:'pointe',at:['urgente',1.8],ex:'inquiet',look:1,cam:{x:760,y:1000,z:1.05},bul:[['hopital','oui','ophtalmo en urgence','urgente',1.8]],tags:[['PROJECTION VIOLENTE','sombre','saurais',0.2],['CONSULTATION URGENTE','vert','urgente',1.8]]}),
sc2({env:E,amb:A,g:'visage',ex:'douleur',bul:[['choc','','douleur intense','intense',0.8],['oeil','','vision altérée','vision',2.0]],tags:[['AUTRES MOTIFS D’URGENCE','rouge','intense',0.6]]}),
sc2({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'hopital',T);return [B,b];},amb:b=>ambiance(b,[LAMPE(760,300,1.2)],'#a8b0b8'),g:'poitrine',tenir:{nom:'eclatsVerre',s:0.004},ex:'parle',parle:true,tags:[['EXPLIQUE AU MÉDECIN','vert','materiau',0.4],['LE MATÉRIAU, LES CIRCONSTANCES','vert','materiau',1.6]]}),
sc2({env:T=>{const B=buf('w',WB,H),b=B.getContext('2d');decor(b,'hopital',T);return [B,b];},amb:b=>ambiance(b,[LAMPE(760,300,1.2)],'#a8b0b8'),g:'visage',ex:'calme',bul:[['imagerie','oui','examens','examens',0.6],['hopital','oui','parfois une intervention','intervention',2.2]],tags:[['À L’HÔPITAL','sombre','saurais',0.2]]}),
sc2({env:E,amb:A,g:'stop',at:['xfrotte',0.4],gF:(x,y,U)=>({to:[x-0.6*U,y+1.6*U],hand:'open',ang:-1.6,bend:-1}),ex:{eye:0.3,brow:0.9,mouth:0.3},cam:'tete',zoom:[0,1.0],croix:[760,700,'xfrotte',0.8,80],tags:[['NE FROTTE PAS, N’APPUIE PAS','rouge','xfrotte',0.4]]}),
sc2({env:E,amb:A,g:(x,y,U)=>({to:[x+0.4*U,y-0.75*U],hand:'grip',ang:-2.4}),at:['xplante',1.8],tenir:{nom:'verre',s:0.0045},ex:{eye:0.5,brow:0.9,mouth:0.3},cam:'tete',zoom:[0.4,1.6],bul:[['pince','non','ne le retire pas','xplante',1.0],['verre','oui','un gobelet, sans appuyer','xplante',3.0]],tags:[['UN OBJET PLANTÉ ?','rouge','xplante',0.6],['PROTÈGE L’ŒIL, SANS APPUYER','vert','xplante',3.0]]}),
sc2({env:E,amb:A,g:'poitrine',tenir:{nom:'eclatsVerre',s:0.0035},ex:'calme',post:(b,T,P)=>lunettes(b,P),cam:'tete',zoom:[0.3,1.2],bul:[['lunettes','oui','lunettes adaptées','xbricoles',0.8]],tags:[['QUAND TU BRICOLES','sombre','xbricoles',0.3],['PORTE DES LUNETTES DE PROTECTION','vert','xbricoles',1.2]]}),
(c,t,d)=>fin(c,t,d,[['Douleur, vision trouble : urgence',PAL.rouge],['N’extrais jamais un fragment',PAL.rouge],['Ophtalmologue en urgence',PAL.vert],['Dis le matériau et les circonstances',PAL.vert]]),
];
