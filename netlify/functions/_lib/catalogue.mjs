// Prix et fichiers de chaque produit. Le prix est TOUJOURS pris ici, jamais dans le navigateur.
export const CATALOGUE = {
  "pack-complet":      { nom: "Pack complet — 4 planners",  prix: 12.90 },
  "agenda-2027":       { nom: "Agenda 2027",                prix: 6.90 },
  "planner-budget":    { nom: "Planner Budget",             prix: 4.90 },
  "planner-habitudes": { nom: "Planner Habitudes & Objectifs", prix: 4.90 },
  "planner-repas":     { nom: "Planner Repas & Courses",    prix: 3.90 },
};

// Chaque achat donne les deux versions. Clé = nom du fichier dans le stockage privé « fichiers ».
export const VERSIONS = {
  imprimable: { libelle: "Version à imprimer (A4)", cle: (p) => `${p}.pdf` },
  tablette:   { libelle: "Version tablette (GoodNotes, Notability…)", cle: (p) => `${p}-tablette.pdf` },
};

export const VALIDITE_JOURS = 365;     // durée de validité du lien de téléchargement
export const MAX_TELECHARGEMENTS = 30; // par commande, toutes versions confondues
