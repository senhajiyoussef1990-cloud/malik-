// Miniatures 16:9 des épisodes de la saison 2 (chargé après miniatures_saison.js, qui fournit mini16).
const MINIS16_S2 = {
  9: (c) => mini16(c, { num: 9, fond: ['#9ad8ff', '#0a2a5a'], deco: (c) => { for (let i = 0; i < 90; i++) rond(c, 700 + hash(i) * 1220, 650 + hash(i + 7) * 430, 6 + hash(i + 2) * 6, 'rgba(255,140,120,.55)'); },
    animal: (k) => baleineBleue(k, 0, 0, 1, { gueule: 1, gorge: 1, sourire: .8, regard: [-.4, .1] }), ax: 1330, ay: 600, aw: 900, ah: 600,
    l1: 'ELLE AVALE', l2: 'DES TONNES', sous: '(de krill… chaque jour)', sticker: 'GLOUTONNE N°1', coul: '#1a6ab0' }),
  10: (c) => mini16(c, { num: 10, fond: ['#e8d8a0', '#5a3a2a'],
    animal: (k) => seiche(k, 0, 0, 1, { motif: 'nuages', camo: .25, sourire: .7, regard: [-.4, .1] }), ay: 580, aw: 1000, ah: 720,
    l1: 'TU NE LA VOIS', l2: 'JAMAIS', sous: '(elle change en 1 seconde)', sticker: 'CACHE-CACHE', coul: '#6a3aa0' }),
  11: (c) => mini16(c, { num: 11, fond: ['#4a5aa0', '#0a0a2a'], deco: (c) => { for (let i = 0; i < 50; i++) rond(c, 700 + hash(i) * 1220, hash(i + 3) * H, 3, 'rgba(255,255,255,.45)'); },
    animal: (k) => pipistrelle(k, 0, 0, 1, { enveloppe: 1, ferme: 1, bonnet: 1, sourire: .7 }), ay: 560, aw: 760, ah: 860,
    l1: '20 HEURES', l2: 'DE SOMMEIL', sous: '(la tête en bas)', sticker: 'ZZZ…', coul: '#3a5ab0' }),
};
