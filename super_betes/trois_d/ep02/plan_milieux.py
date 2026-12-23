# Séquence de présentation des 6 animaux de l'épisode 2 dans leur milieu (muette) : pour validation avant l'épisode
DOSSIER = 'ep02_les_arnaqueurs'; MUSIQUES = []; V = []
MA, MI, A, SO = ('matin', 'matin'), ('midi', 'midi'), ('aprem', 'aprem'), ('soir', 'soir'); NU = dict(propre=(1.10, 1.08, 1.05)); ME = dict(propre=(1.10, 1.08, 1.10))
P_ = [('gilbert_marche', 4., 0, 0, .75, A, (.42, .54, .84), (.56, .54, .80), {}), ('gilbert_portrait', 2.6, 0, 0, .75, A, (.50, .50, .94), (.50, .50, .84), {}),
      ('dede_perche', 3., 0, 0, 1, A, (.50, .50, .95), (.48, .48, .84), {}), ('dede_suri', 3.4, 0, 0, .75, A, (.50, .50, .92), (.47, .48, .80), {}), ('dede_vol', 2.2, 0, 1, 1, A, (.50, .50, .95), (.48, .48, .88), {}),
      ('jeanmichel_perche', 3., 0, 0, 1, MI, (.50, .50, .94), (.48, .46, .82), {}), ('jeanmichel_nid', 3.6, 0, 0, .75, MI, (.50, .50, .95), (.46, .50, .82), {}),
      ('vanessa_pose', 3., 0, 0, 1, MI, (.50, .50, .95), (.52, .50, .80), NU), ('vanessa_vol', 2.4, 0, 0, 1, MI, (.50, .50, .95), (.48, .48, .86), NU),
      ('jessica_pose', 2.8, 0, 0, 1, MI, (.50, .50, .94), (.46, .52, .82), {}), ('jessica_frappe', 2.8, 0, 0, .75, MI, (.50, .50, .94), (.44, .46, .84), {}),
      ('mireille_pose', 3.4, 0, 0, .75, MI, (.50, .50, .94), (.50, .52, .82), ME), ('mireille_rascasse', 3.2, 0, 0, .75, MI, (.50, .50, .95), (.52, .48, .84), ME)]
S, T, H, t = [], [], [], 0.
NOMS = dict(gilbert=('GILBERT', 'Opossum de Virginie  ·  Amérique du Nord'), dede=('DÉDÉ', 'Drongo brillant  ·  Kalahari'), jeanmichel=('JEAN-MICHEL', 'Coucou gris  ·  Europe'), vanessa=('VANESSA', 'Luciole Photuris  ·  Amérique du Nord'), jessica=('JESSICA', 'Mante orchidée  ·  Asie du Sud-Est'), mireille=('MIREILLE', 'Pieuvre mimétique  ·  Indonésie')); vus = set()
for p, d, dec, mode, vit, lu, c0, c1, op in P_:
    S.append((round(t, 3), round(t + d, 3), p, dec, mode, vit, lu, c0, c1, op)); n = p.split('_')[0]
    if n not in vus: T.append((t + .4, t + d - .2, *NOMS[n])); vus.add(n)
    t += d
FIN = t
