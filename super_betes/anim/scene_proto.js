// Prototype Super-Bêtes : plan 1 = ouverture de l'épisode (Gérard le tardigrade), plan 2 = Kévin l'axolotl.
// Minutage calé mot à mot sur les voix (voix/teaser.mp3 démarre à 0,5 s, voix/axolotl.mp3 à P1 + 0,6 s).
const P1 = OUV_DUREE, P2 = KEV_DUREE, DUREE = P1 + P2;
const PISTES = [['voix/teaser.mp3', .5, 1], ['voix/axolotl.mp3', P1 + .6, 1]];

function frame(c, t) { if (t < P1) plan1(c, t); else plan2(c, t - P1); }
