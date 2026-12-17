// Ouverture muette de chaque animal (routine jouée avant la première phrase). Source : outils/muets_saison1.py
const MUET_EP = {"ep02_les_arnaqueurs": {"s6": "mort", "s5": "hop", "s4": "danse", "s3": "immobile", "s2": "dort", "s1": "tourne"}, "ep03_les_costauds": {"s6": "hop", "s5": "fier", "s4": "immobile", "s3": "danse", "s2": "immobile", "s1": "danse"}, "ep04_les_batisseurs": {"s6": "danse", "s5": "hop", "s4": "tourne", "s3": "fier", "s2": "danse", "s1": "gonfle"}, "ep05_les_empoisonneurs": {"s6": "immobile", "s5": "fier", "s4": "tourne", "s3": "gonfle", "s2": "immobile", "s1": "fier"}, "ep06_les_rapides": {"s6": "hop", "s5": "dort", "s4": "tourne", "s3": "hop", "s2": "danse", "s1": "fier"}, "ep07_les_parents": {"s6": "gonfle", "s5": "tourne", "s4": "immobile", "s3": "danse", "s2": "gonfle", "s1": "immobile"}, "ep08_les_super_sens": {"s6": "danse", "s5": "dort", "s4": "hop", "s3": "tourne", "s2": "fier", "s1": "dort"}};
// saison 2 (ajouté à la main)
const MUET_S2 = { ep09_les_gloutons: { s6: 'immobile', s5: 'immobile', s4: 'hop', s3: 'dort', s2: 'danse', s1: 'gonfle' },
  ep10_les_deguises: { s6: 'immobile', s5: 'fier', s4: 'gonfle', s3: 'immobile', s2: 'dort', s1: 'tourne' },
  ep11_les_dormeurs: { s6: 'dort', s5: 'dort', s4: 'dort', s3: 'dort', s2: 'hop', s1: 'dort' },
  ep12_les_bruyants: { s6: 'gonfle', s5: 'danse', s4: 'immobile', s3: 'gonfle', s2: 'fier', s1: 'immobile' },
  ep13_les_voyageurs: { s6: 'hop', s5: 'immobile', s4: 'danse', s3: 'tourne', s2: 'fier', s1: 'immobile' } ,
  ep14_les_seducteurs: { s6: 'gonfle', s5: 'hop', s4: 'danse', s3: 'danse', s2: 'immobile', s1: 'fier' } ,
  ep15_les_colocataires: { s6: 'hop', s5: 'danse', s4: 'fier', s3: 'danse', s2: 'hop', s1: 'dort' },
  ep16_les_malins: { s6: 'danse', s5: 'fier', s4: 'hop', s3: 'tourne', s2: 'fier', s1: 'fier' } };
const MUET = MUET_EP[EP_NOM] || MUET_S2[EP_NOM] || {}, MUET_D = 4.5;
