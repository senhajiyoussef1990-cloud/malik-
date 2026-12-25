# « Et si ? » — personnages 3D

Personnages humains réutilisables, calculés avec Blender (Cycles, processeur).

- `persos.py` : fiches des personnages (âge, traits, peau, yeux, cheveux, haut).
- `humain.py` : corps et visage anatomiques, symétrie exacte, 52 mimiques, squelette.
- `noeuds.py` : matières (peau, iris, cornée, dents, cheveux). `poils.py` : poils accrochés à la peau.
- `perso3d.py` : yeux, dents, cils, sourcils, cheveux, duvet. `habits.py` : sweat et jean en tissu simulé.
- `pose.py` : gestes ; `LIM` contient les limites des articulations humaines, `controle()` refuse tout dépassement.
- `decor.py` : salon. `jouer.py` : bouche d'après la voix et partition des gestes.
- `prepare.py` : gestes + contrôles + tissu. `images.py` : rendu des images (`-1` = fond seul).
- `vue.py`, `t4.py`, `t5.py`, `t6.py` : vues de contrôle (visage, corps, mains, mimiques).

## Installation
`pip install bpy numpy scipy scikit-image pillow`, puis `pip download anny==0.6.2 --no-deps`, décompresser le paquet
et créer un lien `don` vers `anny/data` (données MakeHuman et mimiques : licence CC0).
`salon.py` et `perso.py` (dossier `3d/` du premier essai) servent de fonctions d'appoint : garder tout dans le même dossier.
