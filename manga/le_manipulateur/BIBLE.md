# LE MANIPULATEUR — 操る者
*Drama en animation manga · format vertical 9:16 · 10 épisodes × 2 min 30 · saison 1*

> **Pitch** — Rayan, 19 ans, donne à un escroc toutes les économies de sa mère : 18 000 €, quinze ans de nuits de garde.
> Pour les récupérer, il va apprendre les techniques de manipulation… et les retourner contre ceux qui les ont inventées.

**Promesse au spectateur :** chaque épisode dévoile **une vraie technique de manipulation** (preuve sociale, rareté, engagement…), montrée dans l'action puis expliquée sur une « carte technique ». On suit une vengeance, et on repart en sachant se protéger.

---

## Personnages

| | Personnage | Look (repères visuels) | Rôle |
|---|---|---|---|
| 🔵 | **Rayan Benali**, 19 ans | Cheveux noirs en mèches avec frange balayée, **yeux ambrés**, sourcil fendu (cicatrice), peau mate, manteau bordeaux, **écharpe rouge** (celle de son père) | Le héros. Intelligent mais impulsif, veut sortir sa famille de la galère trop vite. |
| 🟣 | **Nadia Benali**, 44 ans | Chignon brun, yeux noisette, blouse d'infirmière bleue | La mère. Infirmière de nuit, digne, épuisée. Elle économise pour une maison. |
| 🟡 | **Inès Benali**, 12 ans | Couettes brunes, sweat jaune | La petite sœur. Drôle, lucide, rêve d'une chambre « avec une porte qui ferme ». |
| 🟠 | **Yanis Diallo**, 19 ans | Cheveux orange en bataille, casquette à l'envers, sweat vert | Le meilleur ami. C'est lui qui amène Rayan au séminaire… sans savoir qu'il est lui-même une victime. |
| ⚪ | **Victor Sorel**, 47 ans | Cheveux blancs plaqués, **yeux dorés**, lunettes fines, costume gris, cravate rouge sombre | Le méchant. Fondateur de « Cercle Invest ». Charmeur, calme, ne hausse jamais la voix. |
| ⚫ | **Léa** (« L. »), 22 ans | Longs cheveux noirs, mèche sur l'œil, yeux violets, boucle d'oreille rouge | La mentore mystérieuse. Ancienne protégée de Victor. Son but réel reste flou jusqu'au bout. |

**Fil rouge de la saison :** *Qui dirige vraiment le Cercle ?*

---

## Arc de la saison 1 (10 épisodes)

| Ép. | Titre | Technique dévoilée | Cliffhanger |
|---|---|---|---|
| **1** | **Tout ce qu'elle avait** | La preuve sociale | SMS anonyme : « Tu veux savoir comment il t'a eu ? — L. » |
| 2 | La fille sous le pont | L'engagement (pied dans la porte) | Léa montre une photo : Victor… avec Yanis. |
| 3 | Le premier test | La réciprocité | Yanis recrute de nouvelles victimes au lycée d'Inès. |
| 4 | L'ami | La dissonance cognitive | Victor appelle Rayan par son prénom : « Tu m'as l'air doué. » |
| 5 | L'invitation | L'ancrage | Le bras droit de Victor reconnaît Léa sur le téléphone de Rayan. |
| 6 | Double jeu | L'escalade d'engagement | Victor exige que Rayan arnaque une collègue de sa mère. |
| 7 | Le passé de Léa | Le recadrage | Léa disparaît. Nadia reçoit un appel de Victor. |
| 8 | L'appât | La rareté (retournée contre Victor) | Yanis révèle le plan à Victor. Trahison ? |
| 9 | Le Cercle | Le biais de confirmation | Victor : « Tu crois que c'est toi qui m'as trouvé ? C'est moi qui t'ai choisi. » |
| 10 | Le Manipulateur | Toutes à la fois | La trahison de Yanis était un double bluff : Victor avoue en direct devant ses investisseurs. Mais Léa repart avec son carnet noir. « Le Cercle n'a jamais eu un seul chef. » |

---

## Structure type d'un épisode (2 min 30)

1. **0–5 s — Accroche** : une image forte + une phrase qui intrigue.
2. **Situation** : la vie de Rayan, ce qu'il a à perdre.
3. **La technique en action** : la manipulation vue de l'intérieur (cases manga, gros plans sur les yeux).
4. **Carte technique** : nom + explication en 2 phrases + comment s'en protéger.
5. **Conséquence / retournement**.
6. **Cliffhanger** (≈15 s) puis carton « À SUIVRE ».

## Grammaire visuelle

- Couleurs chaudes (coucher de soleil) = famille, espoir · Violet/bleu froid = le Cercle, la nuit.
- Le séminaire est filmé avec projecteurs, foule en silhouettes, yeux dorés de Victor qui brillent.
- Les moments de bascule passent en **noir et blanc tramé** (cases manga), les chocs en **image négative**.
- Onomatopées japonaises : ゴゴゴ (menace), ドン (choc), キッ (regard), ザワ (foule qui murmure).
- Sous-titres incrustés en bas (beaucoup regardent sans le son).

## Voix (ElevenLabs, modèle v3)

Voix enregistrées dans le compte sous « Le Manipulateur - … » (identifiants dans `voix_design/voix_choisies.json`).
Rayan : proposition 1 · Victor : 3 · Nadia : 2 · Inès : Maevys (bibliothèque) · Yanis : 1 · Léa : 2 · Mme Durand : 1.
Génération : `python3 outils/voix_eleven.py le_manipulateur/epXX` (le champ `jeu` de chaque réplique donne l'intention : `[crying]`, `[whispers]`…).
