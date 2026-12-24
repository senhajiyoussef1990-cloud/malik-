# (début, fin, x, y, 'fiche', prénom, espèce, [(rubrique, valeur)…]) ou (début, fin, x, y, 'info', titre, texte)
# Infos vérifiées le 24/12 (UF/IFAS, BirdForum, BirdFact, Animal Diversity Web, HHMI, BTO, National Geographic) ; pas de chiffre sûr = pas de ligne
S = 'LE SAVIEZ-VOUS ?'
FICHES = dict(
 gilbert=[(13.9, 16.98, 40, 36, 'fiche', 'Gilbert', 'Opossum de Virginie', [('TAILLE', 'celle d’un chat'), ('POIDS', 'jusqu’à 6 kg'), ('VIT', '1 à 2 ans'), ('MANGE', 'presque tout')]),
          (26.2, 29.25, 50, 90, 'fenetre', 'LE KANGOUROU', 'Un marsupial, comme Gilbert', 'photo:kangourou.jpg'),
          (65.25, 69.2, 1350, 104, 'fenetre', 'SES BATTEMENTS DE CŒUR', 'Ils s’espacent peu à peu', 'schema:coeur'),
          (120.6, 126.4, 70, 110, 'info', S, 'Le venin des serpents à sonnette ne lui fait presque rien.')],
 dede=[(19.5, 25.4, 60, 100, 'fiche', 'Dédé', 'Drongo brillant', [('TAILLE', '25 cm'), ('POIDS', '50 g environ'), ('MANGE', 'surtout des insectes'), ('SIGNE', 'queue en fourche')]),
       (46.9, 51.2, 50, 90, 'fenetre', 'L’AIGLE MARTIAL', 'La terreur des suricates', 'photo:aigle.jpg'),
       (119.0, 125.0, 1370, 150, 'info', S, 'Il attaque des rapaces bien plus gros que lui pour les faire fuir.')],
 vanessa=[(16.55, 21.2, 50, 100, 'fiche', 'Vanessa', 'Luciole Photuris', [('TAILLE', '1 à 2 cm'), ('MANGE', 'd’autres lucioles'), ('SORT', 'les nuits d’été')]),
          (27.5, 32.0, 50, 90, 'fenetre', 'LE CODE DES LUCIOLES', 'Trois exemples de rythmes', 'schema:codes'),
          (111.6, 117.6, 60, 90, 'info', S, 'Les lucioles brillent déjà quand elles sont des larves. C’est un avertissement.')],
 jessica=[(25.05, 29.5, 18, 80, 'fiche', 'Jessica', 'Mante orchidée', [('TAILLE', '6 à 7 cm'), ('LE MÂLE', '2 à 3 cm'), ('MANGE', 'des insectes')]),
          (58.45, 62.55, 50, 620, 'fenetre', 'UNE VRAIE ORCHIDÉE', 'La fleur à qui elle ressemble', 'photo:orchidee.jpg'),
          (89.6, 95.1, 60, 850, 'info', S, 'À la naissance, les petits sont rouge et noir, pas blancs.')],
 jeanmichel=[(19.5, 25.0, 60, 640, 'fiche', 'Jean-Michel', 'Coucou gris', [('TAILLE', '33 cm'), ('POIDS', '120 g environ'), ('VIT', '4 ans en moyenne'), ('MANGE', 'des insectes')]),
             (84.05, 86.95, 50, 90, 'fenetre', 'CHERCHEZ L’INTRUS', 'Son œuf est à peine plus gros', 'schema:oeufs'),
             (167.9, 173.4, 1370, 150, 'info', S, 'Son plat préféré : les chenilles poilues, que beaucoup d’oiseaux évitent.')],
 mireille=[(28.7, 34.2, 1370, 150, 'fiche', 'Mireille', 'Pieuvre mimétique', [('TAILLE', '60 cm environ'), ('MANGE', 'poissons, crabes, crevettes'), ('SORT', 'en plein jour')]),
           (77.05, 79.7, 1350, 620, 'fenetre', 'LA VRAIE RASCASSE', 'Ses épines sont venimeuses', 'photo:rascasse.jpg'),
           (92.7, 96.15, 50, 90, 'fenetre', 'UN VRAI POISSON PLAT', 'Il vit couché sur le fond', 'photo:plat.jpg'),
           (100.3, 103.5, 1350, 104, 'fenetre', 'UN VRAI SERPENT DE MER', 'Son venin est très puissant', 'photo:serpent.jpg'),
           (126.6, 132.6, 60, 120, 'info', S, 'Comme toutes les pieuvres, elle a trois cœurs et le sang bleu.')])
