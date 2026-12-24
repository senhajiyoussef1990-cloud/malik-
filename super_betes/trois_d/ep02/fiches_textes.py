# (début, fin, x, y, 'fiche', prénom, espèce, [(rubrique, valeur)…]) ou (début, fin, x, y, 'info', titre, texte)
# Infos vérifiées le 24/12 (UF/IFAS, BirdForum, BirdFact, Animal Diversity Web, HHMI, BTO, National Geographic) ; pas de chiffre sûr = pas de ligne
S = 'LE SAVIEZ-VOUS ?'
FICHES = dict(
 gilbert=[(16.4, 21.0, 1360, 150, 'fiche', 'Gilbert', 'Opossum de Virginie', [('TAILLE', 'celle d’un chat'), ('POIDS', 'jusqu’à 6 kg'), ('VIT', '1 à 2 ans'), ('MANGE', 'presque tout')]),
          (62.4, 66.4, 1340, 110, 'fenetre', 'SES BATTEMENTS DE CŒUR', 'Ils s’espacent peu à peu', 'schema:coeur'),
          (120.6, 126.4, 70, 110, 'info', S, 'Le venin des serpents à sonnette ne lui fait presque rien.')],
 dede=[(17.5, 23.2, 1370, 150, 'fiche', 'Dédé', 'Drongo brillant', [('TAILLE', '25 cm'), ('POIDS', '50 g environ'), ('MANGE', 'surtout des insectes'), ('SIGNE', 'queue en fourche')]),
       (119.0, 125.0, 1370, 150, 'info', S, 'Il attaque des rapaces bien plus gros que lui pour les faire fuir.')],
 vanessa=[(15.1, 20.6, 1370, 150, 'fiche', 'Vanessa', 'Luciole Photuris', [('TAILLE', '1 à 2 cm'), ('MANGE', 'd’autres lucioles'), ('SORT', 'les nuits d’été')]),
          (26.0, 32.6, 60, 110, 'fenetre', 'LE CODE DES LUCIOLES', 'Trois exemples de rythmes', 'schema:codes'),
          (111.6, 117.6, 1370, 150, 'info', S, 'Les lucioles brillent déjà quand elles sont des larves. C’est un avertissement.')],
 jessica=[(25.3, 30.6, 60, 660, 'fiche', 'Jessica', 'Mante orchidée', [('TAILLE', '6 à 7 cm'), ('LE MÂLE', '2 à 3 cm'), ('MANGE', 'des insectes')]),
          (89.6, 95.6, 60, 120, 'info', S, 'À la naissance, les petits sont rouge et noir, pas blancs.')],
 jeanmichel=[(19.5, 25.0, 60, 640, 'fiche', 'Jean-Michel', 'Coucou gris', [('TAILLE', '33 cm'), ('POIDS', '120 g environ'), ('VIT', '4 ans en moyenne'), ('MANGE', 'des insectes')]),
             (166.6, 172.4, 1370, 150, 'info', S, 'Son plat préféré : les chenilles poilues, que beaucoup d’oiseaux évitent.')],
 mireille=[(28.7, 34.2, 1370, 150, 'fiche', 'Mireille', 'Pieuvre mimétique', [('TAILLE', '60 cm environ'), ('MANGE', 'poissons, crabes, crevettes'), ('SORT', 'en plein jour')]),
           (126.6, 132.6, 60, 120, 'info', S, 'Comme toutes les pieuvres, elle a trois cœurs et le sang bleu.')])
