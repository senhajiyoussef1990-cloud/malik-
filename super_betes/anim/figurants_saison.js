// Figurants des épisodes 4 à 8 : la faune réelle de chaque milieu, qui vit autour de la star sans lui voler la vedette.
// Format : [type, x, y, échelle, options] (voir figurants() dans saison.js). Le sol est à y ≈ 780 (loin) … 900 (GSOL) … 1060 (premier plan).
const nuee = (n, f) => [...Array(n)].map((_, i) => f(i));
const VOLEE = (y, s, v, sens = 1, ph = 0) => ['oiseau', 0, y, s, { passe: sens > 0 ? [-120, 2050] : [2050, -120], v, vol: 18, ph }];
const BANC = (n, y, v, sens = -1, s = 1.2, ph = 0) => nuee(n, (i) => ['sardine', 0, y + (i % 4) * 26 - (i % 3) * 9, s, { passe: sens > 0 ? [-300, 2200] : [2200, -300], v, vol: 8, ph: ph + i * .022 + (i % 4) * .006 }]);
const LUCIOLES = (n, y0, y1) => nuee(n, (i) => { const x = 120 + hash(i + 40) * 1700, y = y0 + hash(i + 70) * (y1 - y0); return ['luciole', x, y, .14, { va: [x - 90, x + 90], v: 14 + hash(i) * 12, vol: 26, f: 1.3, ph: i * .3, o: { lumiere: 1, vole: 1 } }]; });

const FIGURANTS_EP = {
  4: () => ({
    // le studio « de charme » : colocataires inclus
    s0: [['araignee', 150, 260, .3, { vol: 20, f: .5 }], ['souris', 0, 948, .21, { va: [600, 1050], v: 90 }]],
    // Canada : rivière, forêt de conifères
    s6: [VOLEE(210, 2.2, 140), VOLEE(290, 1.6, 110, 1, .8), VOLEE(170, 1.3, 90, -1, .3),
      ['poisson', 1000, 735, .13, { va: [700, 1800], v: 50, vol: 5, o: { couleur: '#8a9a70' } }], ['poisson', 1500, 745, .11, { va: [1880, 1000], v: 40, saute: 28, f: 1.1, o: { couleur: '#a07060' } }],
      ['renard', 400, 668, .15, { va: [150, 750], v: 30 }], ['castor', 1780, 905, .38, { va: [1700, 1880], v: 18 }],
      ['papillon', 700, 600, .5, { va: [520, 900], v: 40, vol: 40, f: 3 }], ['crapaud', 150, 1010, .3, { avant: 1, saute: 18, f: 1.4 }], ['escargot', 1840, 1045, .35, { avant: 1 }]],
    // Kalahari : suricates, tisserins qui font la navette, un guépard au loin
    s5: [['guepard', 450, 795, .18, { va: [250, 750], v: 35 }],
      ['tisserin', 0, 300, .42, { passe: [2050, 1450], v: 150, vol: 30, o: { vol: 1 } }], ['tisserin', 0, 240, .38, { passe: [-100, 1050], v: 130, vol: 25, ph: .5, o: { vol: 1 } }],
      ['suricate', 230, 905, .55], ['suricate', 345, 915, .5, { d: -1 }], ['suricate', 1790, 880, .45, { d: -1 }], ['suricate', 1690, 895, .4],
      ['fourmi', 620, 1030, .12, { va: [450, 820], v: 30, avant: 1 }]],
    // Madagascar : crocodile du Nil dans la rivière, papillons, oiseaux
    s4: [VOLEE(200, 1.8, 150), VOLEE(260, 1.3, 120, -1, .5),
      ['crocodile', 600, 760, .32, { va: [200, 950], v: 14 }], ['poisson', 1100, 745, .11, { va: [1000, 1600], v: 45, saute: 25, f: 1 }],
      ['papillon', 400, 520, .6, { va: [200, 800], v: 50, vol: 50, f: 3 }], ['papillon', 1700, 650, .45, { va: [1550, 1880], v: 40, vol: 30, ph: .4 }],
      ['escargot', 1650, 965, .35, { va: [1500, 1800], v: 5 }], ['chenille', 300, 1010, .45, { avant: 1, va: [250, 500], v: 9 }]],
    // savane : d'autres ouvrières, éléphants au loin, un bousier, des fourmis (ennemies des termites)
    s3: [VOLEE(230, 1.8, 100, -1), VOLEE(300, 1.3, 80, -1, .4),
      ['elephant', 330, 772, .15, { va: [150, 620], v: 11 }], ['elephant', 470, 776, .1, { va: [250, 700], v: 11, ph: .05 }],
      ['termite', 420, 925, .3, { va: [250, 700], v: 20, o: { boulette: 1 } }], ['termite', 560, 945, .28, { va: [380, 760], v: 24, ph: .5, o: { boulette: 1 } }],
      ['bousier', 300, 1000, .38, { va: [150, 600], v: 22, avant: 1 }], ['fourmi', 1350, 1030, .12, { va: [1280, 1520], v: 30, avant: 1 }]],
    // Australie : les femelles inspectent, un rival rôde
    s2: [VOLEE(220, 1.6, 120, -1),
      ['jardiniere', 290, 890, .45], ['jardiniere', 1830, 870, .38, { d: -1 }], ['jardinier', 0, 805, .28, { va: [150, 560], v: 25 }],
      ['papillon', 600, 560, .5, { va: [400, 800], v: 40, vol: 40, f: 3 }], ['escargot', 230, 1045, .35, { avant: 1 }]],
    // mer du Japon : poissons, banc de sardines, tortue caouanne, crabes, hippocampe
    s1: [['poisson', 0, 300, .3, { passe: [-200, 2100], v: 90, vol: 15, o: { couleur: '#e0a040' } }], ['poisson', 0, 430, .24, { passe: [2100, -200], v: 70, vol: 12, ph: .5, o: { couleur: '#70b0d0' } }],
      ['poisson', 0, 200, .2, { passe: [-200, 2100], v: 110, ph: .2, o: { couleur: '#d06a8a' } }], ...BANC(14, 130, 160),
      ['caouanne', 0, 360, .32, { passe: [-300, 2200], v: 38, vol: 20, f: .8 }],
      ['crabe', 230, 935, .28, { va: [100, 450], v: 30 }], ['crabe', 1800, 965, .24, { va: [1650, 1880], v: 25, ph: .4 }],
      ['hippocampe', 150, 770, .3, { vol: 15, f: 1 }], ['escargot', 620, 1035, .3, { avant: 1 }]],
  }),
  5: () => ({
    // nuit en Asie : lucioles, chauves-souris, papillons de nuit, une araignée, une souris
    s6: [...LUCIOLES(12, 280, 950), ['chauveSouris', 0, 170, .32, { passe: [-200, 2100], v: 180, vol: 30 }], ['chauveSouris', 0, 260, .24, { passe: [2100, -200], v: 150, vol: 25, ph: .6 }],
      ['teigne', 400, 420, .25, { va: [200, 620], v: 40, vol: 40, o: { vol: 1 } }], ['araignee', 520, 430, .3, { vol: 25, f: .7 }], ['souris', 300, 905, .2, { va: [150, 620], v: 40 }]],
    // Nouvelle-Guinée : la famille pitohui, papillons, oiseaux
    s5: [['pitohui', 1760, 585, .75, { d: -1 }], ['pitohui', 0, 250, .5, { passe: [-100, 2050], v: 130, vol: 30, o: { vol: 1 } }], VOLEE(180, 1.5, 120, -1),
      ['papillon', 500, 500, .7, { va: [300, 800], v: 45, vol: 45, f: 3 }], ['papillon', 800, 750, .55, { va: [600, 950], v: 40, vol: 35, f: 3, ph: .3 }],
      ['fourmi', 400, 1030, .12, { va: [250, 700], v: 28, avant: 1 }], ['chenille', 1600, 1020, .4, { avant: 1, va: [1500, 1800], v: 8 }]],
    // rivière australienne : crapaud buffle, tortue à long cou, poissons
    s4: [VOLEE(200, 1.6, 120), ['poisson', 450, 745, .12, { va: [200, 900], v: 40, saute: 25 }], ['tortue', 1750, 762, .17, { va: [1550, 1880], v: 8 }],
      ['crapaud', 300, 930, .4, { saute: 15, f: 1 }], ['papillon', 700, 620, .45, { va: [550, 850], v: 40, vol: 30, f: 3 }], ['escargot', 1800, 1035, .35, { avant: 1 }]],
    // sous-bois japonais : fourmis en file, coccinelle, chenille, escargot, araignée
    s3: [...nuee(5, (i) => ['fourmi', 0, 1000 + (i % 2) * 6, .1, { passe: [1900, 1300], v: 30, ph: i * .06, avant: 1 }]),
      ['coccinelle', 300, 960, .3, { va: [200, 500], v: 10 }], ['chenille', 1700, 930, .4, { va: [1600, 1850], v: 8 }], ['escargot', 160, 1045, .35, { avant: 1 }],
      ['araignee', 1700, 380, .3, { vol: 30, f: .6 }], ['papillon', 450, 560, .45, { va: [300, 650], v: 40, vol: 35, f: 3 }]],
    // récif : sardines, poisson-globe, hippocampe, crabes… et Rocky de l'épisode 3 en voisine
    s2: [...BANC(12, 150, 150), ['poissonGlobe', 400, 400, .3, { va: [200, 700], v: 30, vol: 15 }], ['caouanne', 0, 260, .26, { passe: [2200, -300], v: 35, vol: 15 }],
      ['hippocampe', 1860, 780, .3, { vol: 10, f: 1, d: -1 }], ['crabe', 300, 960, .28, { va: [150, 500], v: 30 }], ['crevetteMante', 1760, 965, .3, { d: -1 }]],
    // Colombie : d'autres grenouilles dorées, les fourmis qu'elle mange, une mante, des papillons
    s1: [['grenouilleDoree', 380, 905, .32, { saute: 30, f: 1.3 }], ['grenouilleDoree', 1780, 895, .28, { d: -1, saute: 25, f: 1.1, ph: .4 }],
      ...nuee(4, (i) => ['fourmi', 0, 1030, .1, { passe: [200, 900], v: 25, ph: i * .08, avant: 1 }]),
      ['mante', 160, 960, .35], ['papillon', 600, 520, .55, { va: [400, 850], v: 45, vol: 40, f: 3 }], ['papillon', 1600, 600, .45, { va: [1450, 1850], v: 40, vol: 35, f: 3, ph: .5 }], VOLEE(200, 1.5, 110, -1)],
  }),
  6: () => ({
    // la route du radar : le seul usager sous la limite
    s0: [VOLEE(200, 1.6, 120), VOLEE(280, 1.2, 90, -1, .4), ['escargot', 0, 800, .45, { va: [700, 760], v: 1 }]],
    // océan : les voiliers chassent en groupe, une tortue, des poissons
    s6: [['voilier', 0, 300, .32, { passe: [-400, 2300], v: 70, vol: 15 }], ['voilier', 0, 870, .28, { passe: [2300, -400], v: 60, ph: .5, vol: 10 }],
      ['caouanne', 0, 960, .28, { passe: [-300, 2200], v: 30, vol: 15 }], ['poisson', 0, 180, .2, { passe: [2100, -200], v: 90, o: { couleur: '#70b0d0' } }]],
    // savane : vautours, éléphants, bousier
    s5: [['aigle', 0, 190, .38, { passe: [-200, 2100], v: 60, vol: 20 }], ['aigle', 0, 260, .3, { passe: [-200, 2100], v: 55, vol: 18, ph: .7 }],
      ['elephant', 300, 790, .14, { va: [150, 500], v: 10 }], ['elephant', 1750, 795, .12, { va: [1600, 1880], v: 10, ph: .3 }],
      ['bousier', 400, 1010, .35, { va: [200, 700], v: 22, avant: 1 }]],
    // plage : crabes, mouettes, tortue au large
    s4: [VOLEE(180, 1.8, 130), VOLEE(240, 1.4, 100, -1, .4), VOLEE(140, 1.1, 120, 1, .7),
      ['caouanne', 0, 650, .13, { passe: [2100, -200], v: 20, vol: 4 }], ['crabe', 300, 920, .3, { va: [150, 600], v: 35 }], ['crabe', 1750, 960, .26, { va: [1550, 1880], v: 30, ph: .3 }],
      ['crabe', 600, 1040, .32, { va: [450, 750], v: 25, avant: 1, ph: .6 }], ['escargot', 1850, 1045, .3, { avant: 1 }]],
    // sol de forêt tropicale : la colonie d'Odile, une chenille, une araignée
    s3: [['fourmiPiege', 300, 830, .35, { va: [150, 600], v: 25 }], ['fourmiPiege', 1750, 850, .4, { va: [1600, 1880], v: 20, ph: .3 }],
      ['coccinelle', 650, 980, .28, { va: [550, 800], v: 10 }], ['chenille', 1500, 1025, .4, { avant: 1, va: [1450, 1700], v: 8 }],
      ['araignee', 300, 400, .32, { vol: 30, f: .6 }], ['papillon', 400, 560, .45, { va: [200, 650], v: 40, vol: 35, f: 3 }]],
    // ville : moineaux, un chat, un chien
    s2: [['chat', 230, 965, .33], ['chien', 1700, 1000, .33, { va: [1500, 1860], v: 40 }],
      ['rousserolle', 600, 950, .32, { saute: 10, f: 2 }], ['rousserolle', 700, 970, .28, { d: -1, saute: 12, f: 2.4 }]],
    // tours : pigeons, martinets, un chat dans la rue
    s1: [VOLEE(250, 1.8, 130), VOLEE(320, 1.5, 120, 1, .4), VOLEE(200, 1.3, 100, -1, .2), ['martinet', 0, 140, .22, { passe: [2050, -100], v: 220, vol: 30, o: { bat: 1 } }],
      ['chat', 380, 985, .33], ['rousserolle', 650, 965, .3, { saute: 10, f: 2 }], ['rousserolle', 1700, 975, .3, { d: -1, saute: 10, f: 2.2 }]],
  }),
  7: () => ({
    // Nouvelle-Zélande la nuit : escargots géants, papillons de nuit, chauves-souris (les seuls mammifères du pays)
    s6: [['chauveSouris', 0, 170, .3, { passe: [-200, 2100], v: 170, vol: 30 }], ['teigne', 450, 430, .24, { va: [250, 650], v: 40, vol: 40, o: { vol: 1 } }],
      ['escargot', 300, 945, .45, { va: [200, 500], v: 5 }], ['araignee', 1700, 420, .3, { vol: 25, f: .7 }], ['escargot', 820, 1045, .35, { avant: 1 }]],
    // terrier : termites et fourmis (le menu des cécilies)
    s5: [['termite', 320, 905, .26, { va: [150, 600], v: 18 }], ['termite', 1750, 920, .24, { va: [1550, 1880], v: 18, ph: .4 }],
      ['fourmi', 500, 1030, .11, { va: [350, 800], v: 26, avant: 1 }], ['chenille', 1500, 1030, .35, { avant: 1, va: [1400, 1700], v: 6 }]],
    // mare amazonienne : poissons, tortue, caïman qui passe
    s4: [['poisson', 0, 300, .24, { passe: [-200, 2100], v: 60, vol: 12, o: { couleur: '#8a9a50' } }], ['poisson', 0, 520, .2, { passe: [2100, -200], v: 50, ph: .4, o: { couleur: '#c08a40' } }],
      ['tortue', 0, 380, .22, { passe: [-300, 2200], v: 28, vol: 10 }], ['crocodile', 0, 220, .24, { passe: [2300, -500], v: 24 }], ['escargot', 300, 945, .35]],
    // Antarctique : toute la colonie de manchots se serre contre le froid
    s3: [VOLEE(200, 1.4, 90),
      ...nuee(7, (i) => ['manchot', 90 + i * 95, 815 + (i % 2) * 12, .28 - (i % 2) * .03, { d: i % 3 ? 1 : -1, vol: 2, f: 1 }]),
      ['manchot', 1820, 820, .25, { d: -1, vol: 2 }], ['manchot', 1730, 828, .22, { vol: 2 }], ['manchot', 140, 1050, .55, { avant: 1 }]],
    // herbier : d'autres hippocampes, poissons, crabe, sardines
    s2: [['hippocampe', 300, 720, .4, { vol: 15, f: .8, o: { couleur: '#8ac040' } }], ['hippocampe', 620, 650, .32, { vol: 12, f: .9, o: { couleur: '#e07a3a' } }],
      ...BANC(10, 140, 140, 1), ['poisson', 0, 380, .22, { passe: [2100, -200], v: 60, o: { couleur: '#e0a040' } }],
      ['crabe', 1780, 965, .28, { va: [1650, 1880], v: 25 }], ['escargot', 240, 1040, .3, { avant: 1 }]],
    // abysses : très peu de monde, des poissons pâles qui passent
    s1: [['poisson', 0, 380, .24, { passe: [2100, -200], v: 30, vol: 10, o: { couleur: '#6a6a8a' } }], ['poisson', 0, 240, .18, { passe: [-200, 2100], v: 24, ph: .5, o: { couleur: '#8a7a9a' } }]],
  }),
  8: () => ({
    // la plage de naissance : crabes fantômes, poissons qui sautent
    s0: [['crabe', 300, 900, .24, { va: [150, 600], v: 45 }], ['crabe', 1650, 980, .22, { va: [1450, 1850], v: 40, ph: .3 }], ['poisson', 900, 640, .1, { va: [700, 1500], v: 40, saute: 30, f: 1, o: { couleur: '#6a8ab0' } }]],
    // jardin la nuit : les abeilles gardent la ruche, chauves-souris, lucioles, souris
    s6: [...LUCIOLES(8, 300, 900), ['abeille', 650, 935, .22, { va: [560, 760], v: 18 }], ['abeille', 700, 650, .2, { va: [560, 800], v: 25, vol: 15, ph: .4 }],
      ['chauveSouris', 0, 170, .32, { passe: [-200, 2100], v: 170, vol: 30 }], ['chauveSouris', 0, 250, .24, { passe: [2100, -200], v: 140, vol: 25, ph: .5 }],
      ['souris', 1700, 935, .22, { va: [1500, 1880], v: 35 }], ['escargot', 220, 1045, .35, { avant: 1 }]],
    // désert : un rapace, un géocoucou (c'est un coucou !), des fourmis, un scarabée
    s5: [['aigle', 0, 210, .36, { passe: [-200, 2100], v: 60, vol: 20 }], ['coucou', 0, 800, .28, { va: [80, 420], v: 120, saute: 6, f: 8 }],
      ['bousier', 1700, 965, .33, { va: [1550, 1880], v: 20 }], ['fourmi', 450, 1030, .11, { va: [300, 700], v: 28, avant: 1 }], ['cicindele', 1500, 1040, .22, { va: [1450, 1800], v: 60, avant: 1 }]],
    // savane : le troupeau d'Éléonore, un bousier, des oiseaux
    s4: [VOLEE(200, 1.5, 100, -1), ['elephant', 1700, 805, .3, { d: -1 }], ['elephant', 1830, 812, .16, { d: -1, va: [1650, 1890], v: 8 }], ['elephant', 220, 795, .25, { va: [100, 420], v: 8 }],
      ['bousier', 400, 1010, .34, { va: [250, 700], v: 20, avant: 1 }]],
    // grange : souris, araignée, chauve-souris, le chat qui dort
    s3: [['souris', 1650, 945, .2, { va: [1500, 1880], v: 40 }], ['souris', 1800, 960, .17, { va: [1600, 1880], v: 50, ph: .4 }],
      ['araignee', 1700, 320, .3, { vol: 30, f: .6 }], ['chauveSouris', 0, 150, .25, { passe: [2100, -200], v: 140, vol: 25 }], ['chat', 300, 845, .32, { o: { ferme: 1 } }]],
    // galerie : fourmis, larve, escargot
    s2: [['fourmi', 300, 1030, .11, { va: [150, 600], v: 26, avant: 1 }], ['chenille', 1700, 1025, .35, { avant: 1, va: [1600, 1850], v: 6 }], ['escargot', 250, 900, .3]],
    // plage la nuit : crabes fantômes et bébés tortues qui filent vers la mer
    s1: [['crabe', 300, 905, .26, { va: [150, 600], v: 45 }], ['crabe', 1650, 990, .24, { va: [1500, 1880], v: 40, ph: .3 }], ['crabe', 700, 1045, .3, { va: [550, 850], v: 35, avant: 1, ph: .6 }],
      ...nuee(4, (i) => ['caouanne', 0, 880 + i * 16, .06, { passe: [100 + i * 50, 700], v: 25, ph: i * .2 }])],
  }),
};
const FIGURANTS = (FIGURANTS_EP[+EP_NOM.slice(2, 4)] || (() => ({})))();
