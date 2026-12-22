/* ET SI ? — STYLE 3 : personnages redessinés (proportions, vêtements, coiffures, visages expressifs, mains).
   Tout est en unités u (hauteur de tête). perso3(c, o) dessine dans le repère courant ; o :
   {x, sol, u, who, turn (-1 gauche … 1 droite), lean, tilt, hx (décalage du bassin), dip, ex:{…}, R:{to:[dx,dy], hand, ang, bend, back}, L:{…},
    walk, held:{R:fn,L:fn}, sansJambes}  — to est relatif à la base du cou, en u. Renvoie les points utiles (mains, tête). */
const c3 = (a, k = 1, al = 1) => `rgba(${Math.min(255, a[0]*k)|0},${Math.min(255, a[1]*k)|0},${Math.min(255, a[2]*k)|0},${al})`;
const P3 = {
  heros: {skin:[214,156,118], skinD:[166,106,76], hair:[38,27,23], haut:'hoodie', top:[245,130,32], topD:[196,88,14], in:[250,246,238], pants:[54,72,108], pantsD:[36,48,76], shoe:[244,242,236], coiffe:'court', iris:[92,58,34]},
  ami: {skin:[238,190,158], skinD:[196,132,102], hair:[122,70,36], haut:'veste', top:[58,104,168], topD:[36,68,118], in:[238,234,226], pants:[62,62,72], pantsD:[40,40,50], shoe:[150,60,48], coiffe:'boucle', barbe:true, iris:[70,110,120]},
  femme: {skin:[132,84,58], skinD:[92,54,36], hair:[30,20,20], haut:'pull', top:[46,150,104], topD:[26,104,72], in:[240,236,228], pants:[44,48,66], pantsD:[28,30,44], shoe:[236,190,90], coiffe:'long', iris:[60,36,22], cils:true},
};
// variantes : même personne, autre tenue
P3.baigneur = {...P3.heros, haut:'tee', top:[34,170,186], topD:[16,112,132], bande:[250,246,236], short:true, pants:[240,96,72], pantsD:[176,56,42]};
P3.sauveteuse = {...P3.femme, haut:'tee', top:[255,206,54], topD:[206,146,22], sifflet:true, short:true, pants:[222,52,46], pantsD:[156,28,30]};
P3.sauveteur = {...P3.ami, haut:'tee', top:[255,206,54], topD:[206,146,22], sifflet:true, short:true, pants:[222,52,46], pantsD:[156,28,30]};
P3.medecin = {...P3.ami, haut:'veste', top:[246,250,252], topD:[170,188,204], in:[86,176,196], steto:true, pants:[70,110,140], pantsD:[46,78,104], shoe:[244,244,244]};
P3.docteure = {...P3.femme, haut:'veste', top:[246,250,252], topD:[170,188,204], in:[86,176,196], steto:true, pants:[70,110,140], pantsD:[46,78,104], shoe:[244,244,244]};
P3.hiver = {...P3.heros, haut:'hoodie', top:[206,58,52], topD:[150,34,36], in:[248,240,228], bonnet:[44,78,132], echarpe:[250,190,70], gants:[52,60,84]};
P3.hiverNu = {...P3.hiver, gants:null};
P3.femmeHiver = {...P3.femme, haut:'hoodie', top:[70,110,190], topD:[42,72,136], bonnet:[236,232,224], echarpe:[222,84,72], gants:[230,120,90]};
P3.amiHiver = {...P3.ami, haut:'hoodie', top:[66,124,92], topD:[38,84,60], bonnet:[190,70,54], echarpe:[236,226,206], gants:[70,54,46]};
P3.pecheur = {...P3.ami, haut:'tee', top:[242,120,84], topD:[186,76,48], bande:[255,236,214], short:true, pants:[52,92,140], pantsD:[32,62,100]};
P3.baigneuse = {...P3.femme, haut:'tee', top:[250,196,84], topD:[200,140,36], bande:[255,250,236], short:true, pants:[46,120,150], pantsD:[28,84,110]};
P3.ouvrier = {...P3.ami, haut:'veste', top:[250,140,32], topD:[196,92,14], in:[238,238,234], gilet:true, casqueCh:true, pants:[56,70,100], pantsD:[36,46,72]};
P3.motard = {...P3.heros, haut:'veste', top:[52,56,70], topD:[28,30,40], in:[210,60,54], gants:[36,38,48], pants:[44,48,62], pantsD:[26,28,38], shoe:[40,40,46]};
P3.motarde = {...P3.femme, haut:'veste', top:[150,40,48], topD:[100,22,30], in:[240,236,228], gants:[44,40,48], pants:[40,42,56], pantsD:[24,26,36], shoe:[44,42,48]};
P3.enfant = {...P3.heros, skin:[222,166,128], skinD:[174,114,84], hair:[96,58,30], coiffe:'boucle', haut:'pull', top:[90,150,220], topD:[54,104,168], pants:[70,78,110], pantsD:[46,52,80], iris:[70,90,60]};
P3.pompier = {...P3.ami, haut:'veste', top:[40,52,84], topD:[24,32,56], in:[60,72,104], casqueP:true, bandes:true, pants:[40,52,84], pantsD:[24,32,56], shoe:[30,30,34]};
P3.ainee = {...P3.femme, skin:[236,196,168], skinD:[194,146,118], hair:[206,206,214], iris:[84,120,140], top:[150,110,180], topD:[108,72,136]};
const EX3 = {
  neutre:{brow:0, ang:0, eye:1, low:0, curve:.15, open:0, wide:0}, sourire:{brow:.25, ang:.05, eye:.95, low:.35, curve:.9, open:0, wide:.35}, rire:{brow:.4, ang:.1, eye:.75, low:.7, curve:1, open:.7, wide:.5},
  inquiet:{brow:.45, ang:.7, eye:1.12, low:0, curve:-.45, open:.08, wide:-.2}, choc:{brow:1, ang:.4, eye:1.3, low:0, curve:-.2, open:.75, wide:-.35}, ferme:{brow:-.35, ang:-.45, eye:.92, low:.15, curve:-.25, open:0, wide:0},
  ivre:{brow:.35, ang:.3, eye:.52, low:.3, curve:.75, open:.15, wide:.3, rouge:1}, doute:{brow:.2, ang:.35, eye:.8, low:.1, curve:-.3, open:0, wide:-.15}, peur:{brow:.85, ang:.75, eye:1.25, low:0, curve:-.5, open:.32, wide:-.1}, mal:{brow:.3, ang:.75, eye:.4, low:.2, curve:-.65, open:.12, wide:-.05}, tousse:{brow:.4, ang:.6, eye:.35, low:.3, curve:-.3, open:.45, wide:-.4}, dort:{brow:.1, ang:.2, eye:0, low:0, curve:.3, open:0, wide:-.1},
};
function mixEx(a, b, k){a = typeof a === 'string' ? EX3[a] : a;b = typeof b === 'string' ? EX3[b] : b;k = clamp(k);const r = {};for(const q of ['brow','ang','eye','low','curve','open','wide','rouge'])r[q] = lerp(a[q]||0, b[q]||0, k);return r;}
// forme pleine avec contour de la même teinte, plus sombre
function forme(c, path, fill, trait, lw){c.fillStyle = fill;c.fill(path);if(trait){c.strokeStyle = trait;c.lineWidth = lw;c.lineJoin = 'round';c.lineCap = 'round';c.stroke(path);}}
// tube à largeur variable le long de S -> E -> W, coude arrondi
function tube3(S, E, W, w1, w2, w3, r = .34){const pts = [], add = (x, y, w) => pts.push([x, y, w]);
  const A = [lerp(E[0], S[0], r), lerp(E[1], S[1], r)], B = [lerp(E[0], W[0], r), lerp(E[1], W[1], r)];
  for(let i = 0;i <= 4;i++){const k = i/4;add(lerp(S[0], A[0], k), lerp(S[1], A[1], k), lerp(w1, lerp(w1, w2, 1-r), k));}
  for(let i = 1;i <= 8;i++){const k = i/8, m = 1-k;add(m*m*A[0]+2*m*k*E[0]+k*k*B[0], m*m*A[1]+2*m*k*E[1]+k*k*B[1], lerp(lerp(w1, w2, 1-r), lerp(w2, w3, r), k));}
  for(let i = 1;i <= 4;i++){const k = i/4;add(lerp(B[0], W[0], k), lerp(B[1], W[1], k), lerp(lerp(w2, w3, r), w3, k));}
  const Q = [];for(let i = 0;i < pts.length-1;i++)for(let k = 0;k < 5;k++)Q.push([0, 1, 2].map(j => lerp(pts[i][j], pts[i+1][j], k/5)));Q.push(pts[pts.length-1]);return Q;}
function trace3(c, pts, st, dw, i0 = 0){c.strokeStyle = st;c.lineCap = 'round';for(let i = i0;i < pts.length-1;i++){c.lineWidth = (pts[i][2]+pts[i+1][2])/2+dw;c.beginPath();c.moveTo(pts[i][0], pts[i][1]);c.lineTo(pts[i+1][0], pts[i+1][1]);c.stroke();}}
/* main : +x = prolongement de l'avant-bras, côté = 1 si le pouce est vers -y. Deux passes (contour puis chair) pour une silhouette unie. */
function main3(c, x, y, ang, u, type, col, cote = 1){const s = u*.98;c.save();c.translate(x, y);c.rotate(ang);c.scale(s, s*cote);c.lineCap = 'round';c.lineJoin = 'round';
  const F = [], palm = new Path2D(), sep = [];const doigt = (pts, w) => F.push([pts, w]);
  if(type === 'open'){palm.roundRect(-.03, -.125, .24, .25, .085);[[-.09, .17, -.2], [-.03, .2, -.05], [.03, .19, .08], [.088, .15, .24]].forEach(([yy, l, a]) => doigt([[.17, yy], [.17+Math.cos(a)*l, yy+Math.sin(a)*l]], .062));doigt([[.05, -.09], [.12, -.17], [.17, -.215]], .068);}
  else if(type === 'paume'){palm.roundRect(-.03, -.13, .25, .26, .09);[[-.09, .18, -.1], [-.03, .205, -.02], [.03, .2, .05], [.088, .16, .14]].forEach(([yy, l, a]) => doigt([[.18, yy], [.18+Math.cos(a)*l, yy+Math.sin(a)*l]], .06));doigt([[.05, -.1], [.12, -.17], [.19, -.19]], .068);}
  else if(type === 'point'){palm.roundRect(-.03, -.11, .23, .22, .09);doigt([[.16, -.075], [.29, -.085], [.4, -.08]], .06);[-.015, .042, .09].forEach(yy => {doigt([[.16, yy], [.225, yy+.004]], .064);});doigt([[.05, -.09], [.14, -.125], [.2, -.05]], .06);sep.push([.12, .014, .24, .014], [.12, .066, .23, .066]);}
  else if(type === 'grip'){palm.roundRect(-.03, -.115, .23, .23, .095);[-.082, -.028, .028, .08].forEach(yy => doigt([[.13, yy], [.215, yy+.003]], .066));doigt([[.03, -.085], [.12, -.135], [.2, -.1]], .066);sep.push([.13, -.055, .24, -.055], [.13, 0, .245, 0], [.13, .054, .235, .054]);}
  else if(type === 'pouce'){palm.roundRect(-.03, -.11, .23, .23, .09);[-.075, -.02, .034, .084].forEach(yy => doigt([[.12, yy], [.2, yy]], .064));doigt([[.06, -.08], [.085, -.2], [.09, -.27]], .074);sep.push([.12, -.047, .225, -.047], [.12, .007, .23, .007], [.12, .06, .22, .06]);}
  else{palm.roundRect(-.03, -.105, .22, .21, .085);[[-.07, .13], [-.02, .15], [.03, .14], [.075, .11]].forEach(([yy, l]) => doigt([[.15, yy], [.15+l*.7, yy+.012], [.15+l, yy+.05]], .06));doigt([[.04, -.08], [.12, -.125], [.19, -.1]], .064);}
  const D = c3(col.skinD, .82), K = c3(col.skin, 1);const trace = (dw, st) => {c.strokeStyle = st;for(const [p, w] of F){c.lineWidth = w+dw;c.beginPath();c.moveTo(...p[0]);p.slice(1).forEach(q => c.lineTo(...q));c.stroke();}};
  trace(.026, D);c.strokeStyle = D;c.lineWidth = .026;c.stroke(palm);c.fillStyle = K;c.fill(palm);trace(0, K);c.fill(palm);
  c.strokeStyle = c3(col.skinD, 1, .75);c.lineWidth = .013;for(const q of sep){c.beginPath();c.moveTo(q[0], q[1]);c.lineTo(q[2], q[3]);c.stroke();}
  if(type === 'paume' || type === 'open'){c.lineWidth = .012;c.strokeStyle = c3(col.skinD, 1, .55);c.beginPath();c.moveTo(.03, -.05);c.quadraticCurveTo(.1, 0, .05, .08);c.moveTo(.17, -.06);c.quadraticCurveTo(.12, .01, .16, .08);c.stroke();}
  c.restore();}
/* ANATOMIE DU BRAS (vue de face). L'épaule s'écarte le moins possible (angle th : 0 = bras le long du corps, 90° = à l'horizontale, 170° = levé) ;
   le coude reste donc en bas ou vers l'extérieur, jamais plié à l'envers. L'avant-bras peut venir vers nous (raccourci), pas s'allonger.
   Le poignet ne casse pas à plus de 50°. JOINTS3 garde les angles pour le contrôle automatique. */
const L1B = .86, L2B = .8, RAD = Math.PI/180;let JOINTS3 = null;
function epaule3(dx, dy, side, av = 1){ // cible relative à l'épaule, en u ; renvoie l'angle d'écartement (rad)
  let best = null, bc = 1e9;const X = dx*side;for(let d = -24;d <= 170;d += 1){const th = d*RAD, ex = av*L1B*Math.sin(th), ey = av*L1B*Math.cos(th), fx = X-ex, fy = dy-ey, l = Math.hypot(fx, fy);
    let k = Math.abs(d-10)/60;if(l > L2B)k += (l-L2B)*60;if(l < .4)k += (.4-l)*8;
    // avant-bras vers le bas : il prolonge le bras ou rentre vers le corps, il ne part pas vers l'extérieur
    const up = Math.atan2(ex, ey), fo = Math.atan2(fx, fy);let ou = fo-up;if(ou > Math.PI)ou -= TAU;if(ou < -Math.PI)ou += TAU;if(fy > -.1 && ou > .12)k += (ou-.12)*2.2*clamp((fy+.1)/.3);
    if(k < bc){bc = k;best = th;}}
  return best;}
function pose3(S0, to, ang, side, av = 1){let dx = to[0]-S0[2], dy = to[1]-S0[3];const dm = Math.hypot(dx, dy);if(dm < .5){const q = .5/(dm||1);dx = dm ? dx*q : side*.3;dy = dm ? dy*q : .4;}
  const th = epaule3(dx, dy, side, av), ex = side*Math.sin(th)*L1B*av, ey = Math.cos(th)*L1B*av, l = Math.hypot(dx-ex, dy-ey), fa = Math.atan2(dy-ey, dx-ex);let dv = (ang ?? fa)-fa;while(dv > Math.PI)dv -= TAU;while(dv < -Math.PI)dv += TAU;
  return {th, l:Math.min(l, L2B), hors:Math.max(0, l-L2B), fa, dv:clamp(dv, -50*RAD, 50*RAD), dv0:dv};}
// a.mix = {de:[x,y,ang], k} : on passe d'une pose à l'autre en faisant tourner l'épaule et le coude, jamais en déplaçant la main en ligne droite
// a.av (0 à 1) : coude porté vers l'avant, bras vu en raccourci (boire, téléphoner, s'éponger le cou)
function bras3(c, S0, a, u, col, side){let av = a.av ?? 1, q = pose3(S0, a.to, a.ang, side, av);
  if(a.mix && a.mix.k < 1){const p = pose3(S0, a.mix.de, a.mix.de[2], side), k = a.mix.k;let d = q.fa-p.fa;while(d > Math.PI)d -= TAU;while(d < -Math.PI)d += TAU;if(Math.abs(d) > 2.5 && d*side > 0)d -= TAU*side; // de bas en haut : l'avant-bras passe par l'extérieur
    q = {th:lerp(p.th, q.th, k), l:lerp(p.l, q.l, k), fa:p.fa+d*k, dv:lerp(p.dv, q.dv, k), dv0:q.dv0, hors:q.hors};av = lerp(1, av, k);}
  const th = q.th, l = q.l, fa = q.fa, dv = q.dv, dv0 = q.dv0;const haus = clamp((th/RAD-70)/90)*.1;const S = [S0[0]-side*haus*.3*u, S0[1]-haus*u];const E = [S[0]+side*Math.sin(th)*L1B*av*u, S[1]+Math.cos(th)*L1B*av*u];
  const W = [E[0]+Math.cos(fa)*l*u, E[1]+Math.sin(fa)*l*u];const ang = fa+dv;
  // pouce : vers le haut ou vers le milieu du corps (rotation douce de l'avant-bras)
  const pd = Math.sin(ang)*-side*.6+Math.cos(ang)*.8, cote = a.cote ?? (pd < 0 ? -1 : 1)*Math.max(.35, Math.min(1, Math.abs(pd)*3.2));
  if(JOINTS3)JOINTS3.push({side, epaule:th/RAD, poignet:dv/RAD, voulu:dv0/RAD, av:l/L2B, E:[(E[0]-S0[0])/u, (E[1]-S0[1])/u], W:[(W[0]-S0[0])/u, (W[1]-S0[1])/u], hors:q.hors});
  const r = {E, W, fa};const td = c3(col.topD, .72);
  const pli = Math.abs(((r.fa-Math.atan2(r.E[1]-S[1], r.E[0]-S[0])+Math.PI*3)%TAU)-Math.PI);const P = tube3([S[0], S[1]], r.E, [r.W[0]-Math.cos(r.fa)*.1*u, r.W[1]-Math.sin(r.fa)*.1*u], .42*u, .33*u, .25*u);const ct = c3(col.top, side > 0 ? 1 : .94);
  const nu = col.haut === 'tee';if(nu){const sk = side > 0 ? 1 : .96;const P2 = P.map(q => [q[0], q[1], q[2]*.84]);trace3(c, P2, c3(col.skinD, .82), .034*u, 15);trace3(c, P2, c3(col.skin, sk), 0);
    const n = 25, M2 = P.slice(0, n+1).map((q, i) => [q[0], q[1], q[2]*(1+.1*i/n)]), bord = (st, dw, i0) => {c.strokeStyle = st;for(let i = i0;i < n;i++){c.lineCap = i < n-8 ? 'round' : 'butt';c.lineWidth = M2[i][2]+dw;c.beginPath();c.moveTo(M2[i][0], M2[i][1]);c.lineTo(M2[i+1][0], M2[i+1][1]);c.stroke();}};bord(td, .036*u, 12);bord(ct, .004*u, 0);
    const a = Math.atan2(M2[n][1]-M2[n-2][1], M2[n][0]-M2[n-2][0])+Math.PI/2, h = M2[n][2]/2;c.lineCap = 'butt';c.strokeStyle = td;c.lineWidth = .02*u;for(const [d, w] of [[0, .018], [-.07, 0]]){const x = M2[n][0]+Math.cos(a-Math.PI/2)*d*u, y = M2[n][1]+Math.sin(a-Math.PI/2)*d*u;c.globalAlpha = d ? .5 : 1;c.beginPath();c.moveTo(x-Math.cos(a)*(h+w*u), y-Math.sin(a)*(h+w*u));c.lineTo(x+Math.cos(a)*(h+w*u), y+Math.sin(a)*(h+w*u));c.stroke();}c.globalAlpha = 1;}
  else{trace3(c, P, td, .036*u, 15);trace3(c, P, ct, 0);}
  const M = [(S[0]+r.W[0])/2, (S[1]+r.W[1])/2], md = Math.atan2(M[1]-r.E[1], M[0]-r.E[0]);if(pli > .5 && !nu){c.strokeStyle = c3(col.topD, .85, .75);c.lineWidth = .02*u;for(const k of [-.32, .32]){const a0 = md+k;c.beginPath();c.moveTo(r.E[0]+Math.cos(a0)*.1*u, r.E[1]+Math.sin(a0)*.1*u);c.lineTo(r.E[0]-Math.cos(a0-k*2)*.05*u, r.E[1]-Math.sin(a0-k*2)*.05*u);c.stroke();}}
  const mp = [r.W[0]+Math.cos(ang)*.17*u, r.W[1]+Math.sin(ang)*.17*u];
  if(a.objet)a.objet(c, mp, ang, u);
  main3(c, r.W[0]+Math.cos(ang)*.02*u, r.W[1]+Math.sin(ang)*.02*u, ang, u*(col.gants ? 1.1 : 1), a.hand || 'rest', col.gants ? {...col, skin:col.gants, skinD:col.gants.map(q => q*.7)} : a.teinte ? {...col, skin:a.teinte, skinD:a.teinte.map(q => q*.74)} : col, cote);
  // poignet
  if(!nu){const q0 = [r.W[0]-Math.cos(r.fa)*.1*u, r.W[1]-Math.sin(r.fa)*.1*u], q1 = [r.W[0]+Math.cos(r.fa)*.045*u, r.W[1]+Math.sin(r.fa)*.045*u];c.lineCap = 'butt';for(const [st, w, e] of [[td, .315, .016], [c3(col.topD, 1.05), .28, 0]]){c.strokeStyle = st;c.lineWidth = w*u;c.beginPath();c.moveTo(q0[0]-Math.cos(r.fa)*e*u, q0[1]-Math.sin(r.fa)*e*u);c.lineTo(q1[0]+Math.cos(r.fa)*e*u, q1[1]+Math.sin(r.fa)*e*u);c.stroke();}c.lineCap = 'round';}
  else{const e = [r.W[0]-Math.cos(r.fa)*.12*u, r.W[1]-Math.sin(r.fa)*.12*u];c.strokeStyle = c3(col.skin, side > 0 ? 1 : .96);c.lineWidth = .185*u;c.lineCap = 'butt';c.beginPath();c.moveTo(...e);c.lineTo(r.W[0]+Math.cos(r.fa)*.03*u, r.W[1]+Math.sin(r.fa)*.03*u);c.stroke();c.lineCap = 'round';}
  if(a.objetApres)a.objetApres(c, mp, ang, u);return {W:r.W, E:r.E, ang, fa:r.fa, main:mp};}
function vie3(o){const t = TNOW, sd = (o.who.top[0]*7+o.who.skin[1]*3)%97/97;const per = 2.9+sd*1.7, ph = (t+sd*per)%per;return {br:Math.sin(t*2*Math.PI/3.4+sd*6), blink:ph < .14 ? 1-Math.abs(ph-.07)/.07 : 0, nod:Math.sin(t*1.1+sd*5)*.022+Math.sin(t*2.7+sd*3)*.01, sway:Math.sin(t*.8+sd*4)*.02};}
function perso3(c, o0){const o = {turn:0, lean:0, tilt:0, hx:0, dip:0, ...o0};o.who = typeof o.who === 'string' ? P3[o.who] : o.who;const col = o.who, u = o.u, V = vie3(o);const td = c3(col.topD, .72), lw = .018*u;
  // marche de face (|turn| < .5) : on lève un pied puis l'autre vers nous ; de profil : les jambes balancent
  const wk = o.walk != null ? o.walk*Math.PI*2 : null, wf = wk != null && Math.abs(o.turn) < .5, bob = wk != null ? Math.abs(Math.sin(wk))*.06 : 0;
  const hip = [o.x+(o.hx+V.sway)*u, o.sol-(2.52-o.dip-bob)*u-.0*u];const lean = o.lean+V.sway*.4;
  const rot = (dx, dy) => [hip[0]+(dx*Math.cos(lean)-dy*Math.sin(lean))*u, hip[1]+(dx*Math.sin(lean)+dy*Math.cos(lean))*u];
  const NY = -1.72-V.br*.012;   // base du cou
  const nk = rot(0, NY), bt = clamp(o.turn, -1, 1)*.5;
  c.save();c.lineJoin = 'round';
  // jambes
  if(!o.sansJambes){for(const s of [-1, 1]){const ph = wk != null ? wk+(s > 0 ? 0 : Math.PI) : 0;const h = [hip[0]+s*.21*u, hip[1]+.02*u];let f = [o.x+s*.27*u, o.sol-.17*u];if(wf){const lv = Math.max(0, Math.sin(ph));f[0] = o.x+(s*(.23-.05*lv)+o.hx)*u;f[1] += (Math.cos(ph)*.045-lv*.3)*u;}else if(wk != null){f[0] = o.x+s*.12*u+Math.sin(ph)*.5*u*Math.sign(o.turn||1);f[1] -= Math.max(0, Math.cos(ph))*.24*u;}
      const k = ik(h, f, 1.18*u, 1.165*u, wk != null ? (o.turn >= 0 ? -1 : 1) : -s);
      if(wf){const lv = Math.max(0, Math.sin(ph));k.E = [(h[0]+f[0])/2+s*.035*u, lerp((h[1]+f[1])/2, h[1]+.92*u, lv*.55)];}
      // de face, le genou plie vers nous : la jambe reste droite, à peine ouverte quand le corps descend
      if(wk == null){const g = Math.min(.03+o.dip*.35, .3);k.E = [(h[0]+f[0])/2+s*g*u, (h[1]+f[1])/2];}
      const sh = new Path2D(), d = (wk != null && !wf) || Math.abs(o.turn) > .45 ? Math.sign(o.turn) : s*.45;sh.moveTo(f[0]-.15*u, f[1]-.02*u);sh.lineTo(f[0]+.15*u, f[1]-.02*u);sh.bezierCurveTo(f[0]+(.17+.2*Math.max(0, d))*u, f[1]+.02*u, f[0]+(.18+.24*Math.max(0, d))*u, f[1]+.1*u, f[0]+(.17+.24*Math.max(0, d))*u, f[1]+.17*u);sh.lineTo(f[0]-(.17+.24*Math.max(0, -d))*u, f[1]+.17*u);sh.bezierCurveTo(f[0]-(.18+.24*Math.max(0, -d))*u, f[1]+.1*u, f[0]-(.17+.2*Math.max(0, -d))*u, f[1]+.02*u, f[0]-.15*u, f[1]-.02*u);sh.closePath();
      forme(c, sh, c3(col.short ? col.skin : col.shoe), c3(col.short ? col.skinD : col.shoe, col.short ? .8 : .5), lw);c.fillStyle = col.short ? 'rgba(0,0,0,0)' : c3(col.shoe, .72);c.save();c.clip(sh);c.fillRect(f[0]-.6*u, f[1]+.115*u, 1.2*u, .1*u);c.restore();
      const P = tube3(h, k.E, [f[0], f[1]-.15*u], .5*u, .4*u, .32*u, .3);if(col.short){const P2 = P.map(q => [q[0], q[1], q[2]*.76]);trace3(c, P2, c3(col.skinD, .82), .034*u, 5);trace3(c, P2, c3(col.skin, s > 0 ? 1 : .95), 0);for(const [st, dw, i0] of [[c3(col.pantsD, .7), .05*u, 5], [c3(col.pants, s > 0 ? 1 : .9), .014*u, 0]]){c.strokeStyle = st;for(let i = i0;i < 34;i++){c.lineCap = i < 24 ? 'round' : 'butt';c.lineWidth = P[i][2]+dw;c.beginPath();c.moveTo(P[i][0], P[i][1]);c.lineTo(P[i+1][0], P[i+1][1]+.01*u);c.stroke();}}c.strokeStyle = c3(col.pantsD, .7);c.lineWidth = .024*u;c.beginPath();c.moveTo(P[34][0]-P[34][2]*.52, P[34][1]);c.lineTo(P[34][0]+P[34][2]*.52, P[34][1]);c.stroke();c.lineCap = 'round';continue;}trace3(c, P, c3(col.pantsD, .7), .036*u, 5);trace3(c, P, c3(col.pants, s > 0 ? 1 : .9), 0);
      c.lineCap = 'butt';for(const [st, w, e] of [[c3(col.pantsD, .7), .4, .016], [c3(col.pants, 1.25), .365, 0]]){c.strokeStyle = st;c.lineWidth = w*u;c.beginPath();c.moveTo(f[0], f[1]-(.12+e)*u);c.lineTo(f[0], f[1]+(.03+e)*u);c.stroke();}c.lineCap = 'round';
      c.strokeStyle = c3(col.pantsD, .9, .6);c.lineWidth = .02*u;for(const q of [-.06, .06]){c.beginPath();c.moveTo(k.E[0]-.14*u, k.E[1]+q*u);c.quadraticCurveTo(k.E[0], k.E[1]+(q+.05)*u, k.E[0]+.1*u, k.E[1]+q*u);c.stroke();}}
    const ba = new Path2D();ba.moveTo(hip[0]-.45*u, hip[1]-.25*u);ba.lineTo(hip[0]+.45*u, hip[1]-.25*u);ba.lineTo(hip[0]+.46*u, hip[1]+.14*u);ba.quadraticCurveTo(hip[0], hip[1]+.34*u, hip[0]-.46*u, hip[1]+.14*u);ba.closePath();c.fillStyle = c3(col.pants, .95);c.fill(ba);}
  // arrière des cheveux longs, capuche
  const hd = rot((o.hdx||0)+o.turn*.05, NY-.6);const tilt = o.tilt+V.nod+lean*.5;
  if(col.coiffe === 'long')cheveuxDos(c, hd, u, tilt, o.turn, col);
  if(col.haut === 'hoodie'){const h = new Path2D();h.ellipse(nk[0]-o.turn*.05*u, nk[1]+.02*u, .47*u, .25*u, lean, 0, TAU);forme(c, h, c3(col.topD, .92), td, lw);}
  const wR = .6-Math.abs(bt)*.1, off = bt*.06;const sR = [...rot(wR+off-.05, NY+.3), wR+off-.05, .3], sL = [...rot(-wR+off+.05, NY+.3), -wR+off+.05, .3];
  const RA = o.R || {to:[.7, 1.88], hand:'rest', ang:1.5}, LA = o.L || {to:[-.7, 1.88], hand:'rest', ang:1.64};
  const bal = wk != null ? Math.sin(wk)*.3 : 0, bf = wf ? Math.sin(wk) : 0;const rA = o.R ? RA : wf ? {...RA, to:[RA.to[0]-.07*Math.max(0, -bf)+.03, RA.to[1]-.2*Math.max(0, -bf)+.02*bf]} : {...RA, to:[RA.to[0]+bal, RA.to[1]-Math.abs(bal)*.2+V.br*.01]}, lA = o.L ? LA : wf ? {...LA, to:[LA.to[0]+.07*Math.max(0, bf)-.03, LA.to[1]-.2*Math.max(0, bf)-.02*bf]} : {...LA, to:[LA.to[0]-bal, LA.to[1]-Math.abs(bal)*.2+V.br*.01]};
  const out = {u, tete:hd, cou:nk, tilt, turn:o.turn};
  if(RA.back)out.R = bras3(c, sR, rA, u, col, 1);if(LA.back)out.L = bras3(c, sL, lA, u, col, -1);
  // torse
  c.save();c.translate(hip[0], hip[1]);c.rotate(lean);c.scale(u, u);const N = NY, lx = lw/u;
  const nq = new Path2D();nq.moveTo(-.15+o.turn*.03, N-.3);nq.lineTo(.15+o.turn*.03, N-.3);nq.lineTo(.2, N+.12);nq.lineTo(-.2, N+.12);nq.closePath();forme(c, nq, c3(col.skinD, 1.06), c3(col.skinD, .8), lx);
  const b0 = new Path2D(), br = V.br*.008;b0.moveTo(-.2, N+.0);b0.bezierCurveTo(-.36, N+.05, -wR+off-.02, N+.06, -wR+off-.05, N+.32);b0.bezierCurveTo(-wR+off-.03, N+.8, -.49-br, -.75, -.5, -.02);b0.quadraticCurveTo(0, .1, .5, -.02);b0.bezierCurveTo(.49+br, -.75, wR+off+.03, N+.8, wR+off+.05, N+.32);b0.bezierCurveTo(wR+off+.02, N+.06, .36, N+.05, .2, N+.0);b0.quadraticCurveTo(0, N+.16, -.2, N+.0);b0.closePath();
  forme(c, b0, lg(c, -.6, 0, .6, 0, [[0, c3(col.top, .9)], [.5, c3(col.top, 1.04)], [1, c3(col.top, .93)]]), td, lx);
  c.save();c.clip(b0);const m = bt*.24;
  if(col.haut === 'hoodie'){
    c.fillStyle = c3(col.topD, 1);c.fillRect(-.7, -.13, 1.4, .3);c.strokeStyle = c3(col.topD, .8, .6);c.lineWidth = .012;for(let i = -6;i < 7;i++){c.beginPath();c.moveTo(i*.085, -.12);c.lineTo(i*.085, .1);c.stroke();}
    const pk = new Path2D();pk.moveTo(-.25+m, -.62);pk.lineTo(.25+m, -.62);pk.lineTo(.36+m, -.14);pk.lineTo(-.36+m, -.14);pk.closePath();forme(c, pk, c3(col.top, .95), c3(col.topD, .9), .016);
    c.strokeStyle = c3(col.in, .96);c.lineWidth = .03;c.lineCap = 'round';for(const s of [-1, 1]){const w = Math.sin(TNOW*2.2+s)*.012;c.beginPath();c.moveTo(s*.09+m*.5, N+.14);c.quadraticCurveTo(s*.11+m*.6, N+.35, s*.1+m*.6+w, N+.55);c.stroke();}
    const cl = new Path2D();cl.moveTo(-.26, N-.02);cl.quadraticCurveTo(m*.4, N+.32, .26, N-.02);cl.lineTo(.2, N-.06);cl.quadraticCurveTo(m*.4, N+.18, -.2, N-.06);cl.closePath();forme(c, cl, c3(col.topD, 1.05), td, .014);}
  else if(col.haut === 'veste'){const ts = new Path2D();ts.moveTo(-.2+m*.4, N-.05);ts.lineTo(.2+m*.4, N-.05);ts.lineTo(.17+m, .1);ts.lineTo(-.17+m, .1);ts.closePath();forme(c, ts, c3(col.in), c3(col.in, .6), .014);
    c.strokeStyle = c3(col.in, .8);c.lineWidth = .02;c.beginPath();c.moveTo(-.17+m*.4, N+.02);c.quadraticCurveTo(m*.4, N+.2, .17+m*.4, N+.02);c.stroke();
    for(const s of [-1, 1]){const rv = new Path2D();rv.moveTo(s*.16+m*.4, N-.08);rv.lineTo(s*.42+m*.3, N+.06);rv.lineTo(s*.36+m*.6, N+.38);rv.lineTo(s*.17+m*.7, N+.2);rv.closePath();forme(c, rv, c3(col.top, 1.16), td, .016);
      c.strokeStyle = c3([214, 160, 90], 1, .85);c.lineWidth = .012;c.setLineDash([.03, .022]);c.beginPath();c.moveTo(s*.2+m, N+.42);c.lineTo(s*.2+m, 0);c.stroke();c.strokeRect(s*.36+m*.8-.11, N+.55, .22, .24);c.setLineDash([]);
      c.fillStyle = c3([214, 176, 110]);for(let i = 0;i < 4;i++){if(s < 0)continue;c.beginPath();c.arc(.235+m, N+.52+i*.3, .02, 0, TAU);c.fill();}}
    c.fillStyle = c3(col.topD, 1);c.fillRect(-.7, -.1, .53+m, .3);c.fillRect(.17+m, -.1, .6, .3);}
  else if(col.haut === 'tee'){c.fillStyle = c3(col.topD, 1, .8);c.fillRect(-.7, -.05, 1.4, .02);if(col.bande){c.fillStyle = c3(col.bande);c.fillRect(-.8, N+.62, 1.6, .2);c.fillStyle = c3(col.topD, 1);c.fillRect(-.8, N+.86, 1.6, .05);}
    const cl = new Path2D();cl.ellipse(m*.4, N-.02, .23, .17, 0, 0, TAU);forme(c, cl, c3(col.skinD, 1.1), c3(col.topD, .95), .05);
    if(col.sifflet){c.strokeStyle = '#e23b3b';c.lineWidth = .026;c.beginPath();c.moveTo(-.2+m*.4, N+.08);c.quadraticCurveTo(-.1+m, N+.6, m+Math.sin(TNOW*2)*.01, N+.72);c.quadraticCurveTo(.12+m, N+.6, .2+m*.4, N+.08);c.stroke();c.fillStyle = '#39404f';c.beginPath();c.roundRect(-.09+m, N+.71, .16, .075, .02);c.arc(.03+m, N+.78, .06, 0, TAU);c.fill();c.fillStyle = '#c9ced8';c.beginPath();c.arc(.03+m, N+.78, .025, 0, TAU);c.fill();}}
  else{c.fillStyle = c3(col.topD, 1);c.fillRect(-.7, -.11, 1.4, .3);c.strokeStyle = c3(col.topD, 1, .35);c.lineWidth = .014;for(let i = -7;i < 8;i++){c.beginPath();c.moveTo(i*.08+m*.4, N+.2);c.quadraticCurveTo(i*.085+m, -.8, i*.075, -.1);c.stroke();}
    const cr = new Path2D();cr.roundRect(-.2, N-.16, .4, .26, .08);forme(c, cr, c3(col.top, 1.05), td, .016);}
  if(col.steto){c.strokeStyle = '#2b3448';c.lineWidth = .034;c.lineCap = 'round';c.beginPath();c.moveTo(-.2+m*.4, N+.02);c.quadraticCurveTo(-.24+m, N+.42, -.06+m, N+.62);c.quadraticCurveTo(.14+m, N+.42, .2+m*.4, N+.02);c.moveTo(-.06+m, N+.62);c.quadraticCurveTo(-.02+m, N+.86, .18+m, N+.84);c.stroke();c.fillStyle = '#c9d2dc';c.beginPath();c.arc(.24+m, N+.83, .062, 0, TAU);c.fill();c.fillStyle = '#6b7788';c.beginPath();c.arc(.24+m, N+.83, .034, 0, TAU);c.fill();}
  if(col.gilet){c.fillStyle = '#d8f03a';for(const q of [-1, 1]){c.beginPath();c.moveTo(q*.2+m*.4, N-.04);c.lineTo(q*.52, N+.02);c.lineTo(q*.62, .1);c.lineTo(q*.03+m, .1);c.lineTo(q*.03+m, N+.42);c.closePath();c.fill();}c.fillStyle = '#eef3f6';for(const y of [N+.72, N+1.12])c.fillRect(-.7, y, 1.4, .13);for(const q of [-1, 1])c.fillRect(q*.36-.06, N-.02, .12, .74);c.strokeStyle = 'rgba(120,140,20,.8)';c.lineWidth = .014;c.beginPath();c.moveTo(m, N+.42);c.lineTo(m, .1);c.stroke();}
  if(col.moto){const k = c3(col.moto);c.fillStyle = k;c.beginPath();c.moveTo(-.7, N+.5);c.lineTo(m-.02, N+.62);c.lineTo(m+.02, N+.62);c.lineTo(.7, N+.5);c.lineTo(.7, N+.68);c.lineTo(m, N+.8);c.lineTo(-.7, N+.68);c.fill();for(const q of [-1, 1]){const e = new Path2D();e.ellipse(q*.53+m*.3, N+.2, .15, .19, q*.35, 0, TAU);forme(c, e, c3(col.topD, 1.5), td, .018);}c.strokeStyle = c3(col.topD, .7);c.lineWidth = .045;c.beginPath();c.moveTo(m*.4, N+.1);c.lineTo(m, .1);c.stroke();c.strokeStyle = '#aeb8c8';c.lineWidth = .016;c.setLineDash([.02, .016]);c.stroke();c.setLineDash([]);}
  if(col.bandes){c.fillStyle = '#e9f03a';c.fillRect(-.7, N+.78, 1.4, .13);c.fillStyle = '#eef3f6';c.fillRect(-.7, N+.82, 1.4, .05);}
  // ombre portée de la tête et plis de taille
  c.fillStyle = 'rgba(30,14,30,.2)';c.beginPath();c.ellipse(o.turn*.06, N+.02, .34, .2, 0, 0, TAU);c.fill();c.strokeStyle = c3(col.topD, .9, .55);c.lineWidth = .02;c.lineCap = 'round';c.beginPath();c.moveTo(-.46, -.5);c.quadraticCurveTo(-.3, -.44, -.22, -.5);c.moveTo(.47, -.66);c.quadraticCurveTo(.34, -.58, .28, -.62);c.stroke();
  c.restore();c.restore();
  if(col.echarpe){c.save();c.translate(...nk);c.rotate(lean);c.scale(u, u);const e = c3(col.echarpe), ed = c3(col.echarpe, .7), w = Math.sin(TNOW*2)*.02;const b = new Path2D();b.moveTo(.06, .1);b.lineTo(.28, .1);b.lineTo(.3+w, .72);b.lineTo(.08+w, .74);b.closePath();forme(c, b, e, ed, .018);c.strokeStyle = ed;c.lineWidth = .02;for(let i = 0;i < 4;i++){c.beginPath();c.moveTo(.1+w+i*.06, .73);c.lineTo(.1+w+i*.06, .81);c.stroke();}const p = new Path2D();p.ellipse(o.turn*.03, .02, .4, .19, 0, 0, TAU);forme(c, p, e, ed, .02);c.beginPath();c.moveTo(-.34, .05);c.quadraticCurveTo(0, .2, .35, .02);c.stroke();c.restore();}
  const ex = {...(typeof o.ex === 'string' ? EX3[o.ex] : (o.ex || EX3.neutre))};if(V.blink)ex.eye *= 1-V.blink;
  if(o.talk){const q = TNOW*o.talk;ex.open = Math.max(ex.open*.4, .12+.5*Math.abs(Math.sin(q*13.1)*Math.sin(q*5.3+1)));ex.wide = (ex.wide||0)+.25*Math.sin(q*7.7);}
  tete3(c, hd, u, tilt, o.turn, ex, o.gaze || [o.turn*.6, 0], col);
  if(o.avant)o.avant(c, out);
  if(!RA.back)out.R = bras3(c, sR, rA, u, col, 1);if(!LA.back)out.L = bras3(c, sL, lA, u, col, -1);
  c.restore();return out;}
function cheveuxDos(c, h, u, tilt, turn, col){c.save();c.translate(h[0], h[1]);c.rotate(tilt*.5);c.scale(u, u);const w = Math.sin(TNOW*1.6)*.02;const p = new Path2D(), k = -turn*.08;
  p.moveTo(-.4+k, -.2);p.bezierCurveTo(-.56+k, .2, -.5+k+w, .5, -.6+k+w, .86);p.bezierCurveTo(-.4+k+w, 1.02, -.16+k, .9, 0+k, .92);p.bezierCurveTo(.16+k, .9, .4+k+w, 1.02, .6+k+w, .86);p.bezierCurveTo(.5+k+w, .5, .56+k, .2, .4+k, -.2);p.closePath();forme(c, p, c3(col.hair, 1.0), c3(col.hair, .6), .018);
  c.strokeStyle = c3(col.hair, 1.9, .5);c.lineWidth = .018;c.lineCap = 'round';for(const s of [-1, 1])for(let i = 0;i < 3;i++){c.beginPath();c.moveTo(s*(.38+i*.03)+k, .1+i*.1);c.bezierCurveTo(s*(.44+i*.02)+k, .4, s*(.38+i*.04)+k+w, .6, s*(.44+i*.04)+k+w, .8);c.stroke();}c.restore();}
function tete3(c, h, u, tilt, turn, ex, gaze, col){const T = clamp(turn, -1, 1), a = Math.abs(T), sg = Math.sign(T) || 1, lw = .018;c.save();c.translate(h[0], h[1]);c.rotate(tilt);c.scale(u, u);const kd = c3(col.skinD, .82);
  const oreille = s => {const x = s*.375-T*(s*T > 0 ? .1 : .13), p = new Path2D();p.ellipse(x, .03, .07*(s*T > 0 ? 1-a*.5 : 1), .1, s*.15, 0, TAU);forme(c, p, c3(col.skin, .95), kd, lw);c.strokeStyle = c3(col.skinD, .95, .8);c.lineWidth = .014;c.beginPath();c.arc(x, .03, .035, 1, 4.6);c.stroke();};
  if(col.coiffe !== 'long'){oreille(sg);if(a < .25)oreille(-sg);}
  // visage
  const X = (x, z = 1) => x+T*.055*z, f = new Path2D();f.moveTo(X(-.375, -.6), -.1);f.bezierCurveTo(X(-.385, -.4), .14, X(-.33, .2), .32, X(-.17, 1), .425);f.bezierCurveTo(X(-.08, 1.3), .475, X(.08, 1.3), .475, X(.17, 1), .425);f.bezierCurveTo(X(.33, .2), .32, X(.385, -.4), .14, X(.375, -.6), -.1);f.bezierCurveTo(X(.39, -.6), -.5, X(-.39, -.6), -.5, X(-.375, -.6), -.1);f.closePath();
  forme(c, f, c3(col.skin), kd, lw);
  c.save();c.clip(f);c.fillStyle = c3(col.skinD, 1, .3);c.beginPath();c.ellipse(-sg*.5+T*.05, .1, .26, .6, 0, 0, TAU);c.fill();
  const rg3 = .16+.42*(ex.rouge||0);for(const s of [-1, 1]){const x = s*.215+T*.12;c.fillStyle = rg(c, x, .15, 0, .13, [[0, `rgba(226,72,62,${rg3})`], [1, 'rgba(226,72,62,0)']]);c.fillRect(x-.14, .01, .28, .28);}
  if(ex.rouge > .3){c.fillStyle = rg(c, T*.14, .1, 0, .1, [[0, `rgba(226,60,50,${.45*ex.rouge})`], [1, 'rgba(226,60,50,0)']]);c.fillRect(-.2, -.05, .6, .3);}
  if(col.barbe){const b = new Path2D();b.moveTo(-.5+T*.02, .06);b.bezierCurveTo(-.3+T*.03, .12, -.27+T*.06, .21, -.15+T*.1, .19);b.quadraticCurveTo(T*.12, .155, .15+T*.1, .19);b.bezierCurveTo(.27+T*.06, .21, .3+T*.03, .12, .5+T*.02, .06);b.lineTo(.5, .6);b.lineTo(-.5, .6);b.closePath();c.fillStyle = c3(col.hair, 1.02, .93);c.fill(b);}
  c.restore();
  if(col.coiffe !== 'long' && a >= .25)oreille(-sg);
  // yeux
  const ey = -.015, op = clamp(ex.eye, 0, 1.35);for(const s of [-1, 1]){const near = s*T <= 0, k = near ? 1 : 1-a*.26, x = s*.15+T*.115-(near ? 0 : T*.02);const rx = .088*k, ry = .1;c.save();c.translate(x, ey);
    if(op < .1){c.strokeStyle = c3(col.hair, .8);c.lineWidth = .024;c.lineCap = 'round';c.beginPath();c.ellipse(0, .015, rx, .032, 0, .15, Math.PI-.15);c.stroke();c.restore();continue;}
    const e = new Path2D();e.ellipse(0, 0, rx, ry*Math.max(1, op), 0, 0, TAU);c.save();c.clip(e);c.fillStyle = '#fdfaf6';c.fillRect(-.2, -.2, .4, .4);c.fillStyle = 'rgba(60,40,60,.16)';c.fillRect(-.2, -.2, .4, .11);
    const gx = clamp(gaze[0], -1, 1)*.034*k, gy = clamp(gaze[1], -1, 1)*.034+(op < .7 ? .012 : 0);c.fillStyle = c3(col.iris);c.beginPath();c.ellipse(gx, gy, .056*Math.max(.8, k), .06, 0, 0, TAU);c.fill();c.fillStyle = '#120c0a';c.beginPath();c.ellipse(gx, gy, .034, .038, 0, 0, TAU);c.fill();c.fillStyle = '#fff';c.beginPath();c.arc(gx+.02, gy-.024, .015, 0, TAU);c.arc(gx-.018, gy+.02, .007, 0, TAU);c.fill();
    const yl = -ry*Math.max(1, op)+2*ry*(1-Math.min(1, op))+.012;c.fillStyle = c3([lerp(col.skin[0], col.skinD[0], .3), lerp(col.skin[1], col.skinD[1], .3), lerp(col.skin[2], col.skinD[2], .3)]);c.beginPath();c.moveTo(-.2, -.3);c.lineTo(.2, -.3);c.lineTo(.2, yl+.03);c.quadraticCurveTo(0, yl-.03, -.2, yl+.03);c.closePath();c.fill();
    if(ex.low > .05){const yb = ry-.085*ex.low;c.fillStyle = c3(col.skin, 1);c.beginPath();c.moveTo(-.2, .3);c.lineTo(.2, .3);c.lineTo(.2, yb+.03);c.quadraticCurveTo(0, yb-.03, -.2, yb+.03);c.closePath();c.fill();}
    c.restore();c.strokeStyle = c3(col.hair, .7);c.lineWidth = col.cils ? .032 : .025;c.lineCap = 'round';c.beginPath();const w = rx*Math.sqrt(Math.max(.15, 1-Math.pow(Math.min(1, Math.abs(yl)/ry), 2)))+.01;c.moveTo(-Math.max(w, rx*.72), yl+.028);c.quadraticCurveTo(0, yl-.032, Math.max(w, rx*.72), yl+.028);if(col.cils){c.moveTo(s*rx*.8, yl+.025);c.lineTo(s*(rx+.035), yl-.012);}c.stroke();c.restore();
    // sourcil
    const bx = s*.152+T*.12, by = -.175-ex.brow*.052, ia = ex.ang*.05;c.strokeStyle = c3(col.hair, col.barbe ? .85 : 1);c.lineCap = 'round';c.lineWidth = .043;c.beginPath();c.moveTo(bx-s*.085*k, by-ia);c.quadraticCurveTo(bx, by-.028, bx+s*.088*k, by+.012+ia*.7);c.stroke();}
  // nez
  c.strokeStyle = c3(col.skinD, .84);c.lineWidth = .024;c.lineCap = 'round';c.beginPath();c.moveTo(T*.13+sg*.012, .045);c.quadraticCurveTo(T*.15+sg*.055*(0.6+a*.4), .125, T*.14-sg*.02, .142);c.stroke();
  // bouche
  const mx = T*.125, my = .275, mw = (.105+.035*ex.wide)*(1-a*.12), cv = ex.curve*.05, ho = ex.open*.14;
  if(ex.open > .06){const p = new Path2D();p.moveTo(mx-mw, my-cv*.8);p.quadraticCurveTo(mx, my+cv*.5-.012, mx+mw, my-cv*.8);p.bezierCurveTo(mx+mw*.85, my+ho+cv*.4, mx-mw*.85, my+ho+cv*.4, mx-mw, my-cv*.8);p.closePath();c.fillStyle = '#4a1518';c.fill(p);c.save();c.clip(p);c.fillStyle = '#fbf8f2';c.beginPath();c.roundRect(mx-mw*.8, my-cv*.8-.03, mw*1.6, .034+Math.max(0, cv)*.55+.018, .012);c.fill();c.fillStyle = '#d8656a';c.beginPath();c.ellipse(mx, my+ho*.86+cv*.3, mw*.6, ho*.36, 0, 0, TAU);c.fill();c.restore();c.strokeStyle = 'rgba(96,30,30,.9)';c.lineWidth = .016;c.stroke(p);}
  else{c.strokeStyle = col.barbe ? '#5a2020' : c3(col.skinD, .55);c.lineWidth = .026;c.beginPath();c.moveTo(mx-mw, my-cv*.7);c.quadraticCurveTo(mx, my+cv*1.15, mx+mw, my-cv*.7);c.stroke();if(ex.curve > .5){c.lineWidth = .014;for(const s of [-1, 1]){c.beginPath();c.arc(mx+s*mw, my-cv*.7, .022, s > 0 ? -1 : 2.1, s > 0 ? 1 : 4.1);c.stroke();}}}
  coiffe3(c, T, a, sg, col);if(col.bonnet || col.casqueCh || col.casqueP || col.casque)chapeau3(c, T, col, lw);c.restore();}
function coiffe3(c, T, a, sg, col){const hd = c3(col.hair, .55), hl = c3(col.hair, 1.9, .55);const S = -T*.05;
  if(col.coiffe === 'court'){const p = new Path2D();p.moveTo(-.395+S, .02);p.bezierCurveTo(-.45+S, -.16, -.46+S, -.4, -.3+S, -.52);p.quadraticCurveTo(-.24+S, -.6, -.12+S, -.575);p.quadraticCurveTo(-.02+S, -.65, .1+S, -.59);p.quadraticCurveTo(.24+S, -.61, .31+S, -.51);p.bezierCurveTo(.46+S, -.4, .45+S, -.16, .395+S, .02);
    p.lineTo(.365+S*.4, -.02);p.quadraticCurveTo(.375+S*.3, -.17, .32+T*.03, -.24);p.quadraticCurveTo(.22+T*.05, -.27, .17+T*.06, -.33);p.quadraticCurveTo(.05+T*.07, -.27, -.05+T*.06, -.315);p.quadraticCurveTo(-.16+T*.05, -.26, -.31+T*.04, -.25);p.quadraticCurveTo(-.375+S*.3, -.17, -.365+S*.4, -.02);p.closePath();forme(c, p, c3(col.hair), hd, .016);
    c.strokeStyle = hl;c.lineWidth = .022;c.lineCap = 'round';for(const [x, y, l] of [[-.2, -.46, .12], [-.03, -.5, .13], [.15, -.47, .11]]){c.beginPath();c.moveTo(x+S, y);c.quadraticCurveTo(x+S+.05, y+.05, x+S+.03, y+l);c.stroke();}}
  else if(col.coiffe === 'boucle'){const r = mulberry(5), B = [];for(let i = 0;i < 15;i++){const an = Math.PI*(.96-i/14*.92);B.push([Math.cos(an)*.4+S, -.13-Math.sin(an)*.36, .115+r()*.03]);}for(let i = 0;i < 9;i++)B.push([-.3+i*.075+S*.5+T*.03, -.3-Math.sin(i/8*Math.PI)*.07, .1+r()*.03]);for(let i = 0;i < 6;i++)B.push([-.2+i*.08+S, -.44, .12]);
    c.fillStyle = hd;for(const [x, y, q] of B){c.beginPath();c.arc(x, y, q+.012, 0, TAU);c.fill();}c.fillStyle = c3(col.hair);for(const [x, y, q] of B){c.beginPath();c.arc(x, y, q, 0, TAU);c.fill();}
    c.strokeStyle = c3(col.hair, 1.45, .7);c.lineWidth = .018;c.lineCap = 'round';B.forEach(([x, y, q], i) => {if(i%2)return;c.beginPath();c.arc(x, y, q*.6, 3.5+i*.2, 5.3+i*.2);c.stroke();});c.strokeStyle = c3(col.hair, .66, .6);B.forEach(([x, y, q], i) => {if(i%2 === 0)return;c.beginPath();c.arc(x, y, q*.7, .4, 2);c.stroke();});}
  else{const p = new Path2D(), q = .1*sg;p.moveTo(-.43+S, .3);p.bezierCurveTo(-.53+S, -.1, -.5+S, -.58, 0+S, -.6);p.bezierCurveTo(.5+S, -.58, .53+S, -.1, .43+S, .3);p.bezierCurveTo(.4+S*.4, .1, .4+T*.02, -.08, .3+T*.04, -.18);p.bezierCurveTo(.16+T*.05, -.24, -q*.2+T*.05, -.3, -q+T*.05, -.41);p.bezierCurveTo(-.16+T*.05, -.26, -.28+T*.04, -.2, -.33+T*.03, -.12);p.bezierCurveTo(-.4+T*.02, 0, -.4+S*.4, .1, -.43+S, .3);p.closePath();forme(c, p, c3(col.hair), hd, .016);
    c.strokeStyle = hl;c.lineWidth = .022;c.lineCap = 'round';c.beginPath();c.moveTo(-.34+S, -.28);c.quadraticCurveTo(-.22+S, -.48, -.03+S, -.5);c.moveTo(.1+S, -.5);c.quadraticCurveTo(.3+S, -.44, .37+S, -.2);c.stroke();c.fillStyle = '#f2c14e';for(const s of [-1, 1])if(s*T < .4){c.beginPath();c.arc(s*.41-T*.09, .19, .032, 0, TAU);c.fill();}}}

// bonnet, casque de chantier, casque de pompier, casque de moto (visière relevée ou baissée)
function chapeau3(c, T, col, lw){const S = -T*.04;c.save();c.lineJoin = 'round';
  if(col.bonnet){const e = c3(col.bonnet), d = c3(col.bonnet, .66), p = new Path2D();p.moveTo(-.43+S, -.2);p.bezierCurveTo(-.5+S, -.66, -.22+S, -.82, S, -.82);p.bezierCurveTo(.22+S, -.82, .5+S, -.66, .43+S, -.2);p.closePath();forme(c, p, e, d, lw);c.strokeStyle = d;c.lineWidth = .014;for(let i = -3;i < 4;i++){c.beginPath();c.moveTo(i*.115+S, -.3);c.quadraticCurveTo(i*.1+S, -.6, i*.03+S, -.8);c.stroke();}const b = new Path2D();b.roundRect(-.46+S, -.36, .92, .2, .08);forme(c, b, c3(col.bonnet, 1.18), d, lw);for(let i = -6;i < 7;i++){c.beginPath();c.moveTo(i*.068+S, -.34);c.lineTo(i*.068+S, -.18);c.stroke();}c.fillStyle = c3(col.bonnet, 1.3);c.strokeStyle = d;c.beginPath();c.arc(S, -.86, .1, 0, TAU);c.fill();c.stroke();}
  if(col.casqueCh || col.casqueP){const e = col.casqueP ? '#dfe4ea' : '#ffc928', d = col.casqueP ? '#7d8896' : '#b07c08', p = new Path2D();p.moveTo(-.45+S, -.24);p.bezierCurveTo(-.47+S, -.7, -.2+S, -.78, S, -.78);p.bezierCurveTo(.2+S, -.78, .47+S, -.7, .45+S, -.24);p.closePath();forme(c, p, e, d, lw);const k = new Path2D();k.roundRect(-.1+S*.5, -.83, .2, .56, .07);forme(c, k, e, d, lw);const b = new Path2D();b.moveTo(-.5+S, -.27);b.quadraticCurveTo(T*.1, -.38, .5+S, -.27);b.quadraticCurveTo(.52+S, -.19, .46+S, -.19);b.quadraticCurveTo(T*.1, -.27, -.46+S, -.19);b.quadraticCurveTo(-.52+S, -.19, -.5+S, -.27);b.closePath();forme(c, b, col.casqueP ? '#c9d0d8' : '#ffb800', d, lw);if(col.casqueP){c.fillStyle = '#e8373d';c.beginPath();c.arc(T*.06, -.43, .085, 0, TAU);c.fill();}}
  if(col.casque){const e = c3(col.casque), d = c3(col.casque, .55), p = new Path2D(), f = T*.07;p.moveTo(-.5, .1);p.bezierCurveTo(-.56, -.5, -.3, -.74, 0, -.74);p.bezierCurveTo(.3, -.74, .56, -.5, .5, .1);p.bezierCurveTo(.5, .4, .34, .56, .16+f, .56);p.lineTo(-.16+f, .56);p.bezierCurveTo(-.34, .56, -.5, .4, -.5, .1);p.closePath();p.moveTo(-.36+f, -.2);p.bezierCurveTo(-.38+f, .02, -.36+f, .14, -.3+f, .2);p.quadraticCurveTo(f, .26, .3+f, .2);p.bezierCurveTo(.36+f, .14, .38+f, .02, .36+f, -.2);p.quadraticCurveTo(f, -.36, -.36+f, -.2);p.closePath();c.fillStyle = e;c.fill(p, 'evenodd');c.strokeStyle = d;c.lineWidth = .024;c.stroke(p);c.fillStyle = 'rgba(255,255,255,.35)';c.beginPath();c.ellipse(-.26, -.52, .13, .055, -.7, 0, TAU);c.fill();c.fillStyle = c3(col.casque2 || [250, 246, 238]);c.beginPath();c.moveTo(-.07+f*.4, -.735);c.lineTo(.07+f*.4, -.735);c.lineTo(.09+f, -.36);c.lineTo(-.09+f, -.36);c.fill();c.strokeStyle = d;c.lineWidth = .02;for(const q of [-.09, 0, .09]){c.beginPath();c.moveTo(q+f, .33);c.lineTo(q+f, .44);c.stroke();}
    const v = new Path2D();if(col.visiere){v.moveTo(-.4+f, -.24);v.quadraticCurveTo(f, -.4, .4+f, -.24);v.bezierCurveTo(.42+f, .02, .4+f, .16, .32+f, .23);v.quadraticCurveTo(f, .29, -.32+f, .23);v.bezierCurveTo(-.4+f, .16, -.42+f, .02, -.4+f, -.24);v.closePath();forme(c, v, 'rgba(40,60,90,.72)', '#16202f', .02);c.fillStyle = 'rgba(200,230,255,.4)';c.beginPath();c.moveTo(-.3+f, -.2);c.lineTo(-.1+f, -.25);c.lineTo(-.2+f, .2);c.lineTo(-.29+f, .18);c.fill();}else{v.moveTo(-.44+f, -.28);v.quadraticCurveTo(f, -.5, .44+f, -.28);v.lineTo(.4+f, -.42);v.quadraticCurveTo(f, -.66, -.4+f, -.42);v.closePath();forme(c, v, 'rgba(70,96,130,.75)', '#16202f', .018);}}
  c.restore();}
