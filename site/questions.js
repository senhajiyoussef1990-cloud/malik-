// Banque de questions originale.
// Matrices : chaque case = { s: forme, n: nombre, f: remplissage, r: rotation }.
// Formes : circle, square, triangle, diamond, arrow. Remplissage : solid, empty, half.
const C = (s, n = 1, f = "solid", r = 0) => ({ s, n, f, r });

const QUESTIONS = [
  // ---- Matrices ----
  {
    cat: "matrix", text: "Quelle figure complète la matrice ?",
    grid: [C("circle",1),C("circle",2),C("circle",3), C("square",1),C("square",2),C("square",3), C("triangle",1),C("triangle",2)],
    answer: C("triangle",3),
    wrong: [C("triangle",2),C("square",3),C("triangle",3,"empty"),C("circle",3),C("triangle",1)]
  },
  {
    cat: "matrix", text: "Quelle figure complète la matrice ?",
    grid: [C("circle",1,"empty"),C("square",1,"empty"),C("diamond",1,"empty"), C("circle",1,"half"),C("square",1,"half"),C("diamond",1,"half"), C("circle"),C("square")],
    answer: C("diamond"),
    wrong: [C("diamond",1,"half"),C("square"),C("diamond",1,"empty"),C("circle"),C("triangle")]
  },
  {
    cat: "matrix", text: "Quelle flèche complète la matrice ?",
    grid: [0,45,90,135,180,225,270,315].map(r => C("arrow",1,"solid",r)),
    answer: C("arrow",1,"solid",0),
    wrong: [45,90,180,315,270].map(r => C("arrow",1,"solid",r))
  },
  {
    cat: "matrix", text: "Quelle case complète la matrice ?",
    grid: [1,2,3,2,3,4,3,4].map(n => C("square",n,"empty")),
    answer: C("square",5,"empty"),
    wrong: [C("square",4,"empty"),C("square",6,"empty"),C("square",3,"empty"),C("square",5),C("circle",5,"empty")]
  },
  {
    cat: "matrix", text: "Quelle figure complète la matrice ?",
    grid: [C("circle",1,"solid"),C("square",1,"empty"),C("triangle",1,"half"), C("square",1,"solid"),C("triangle",1,"empty"),C("circle",1,"half"), C("triangle",1,"solid"),C("circle",1,"empty")],
    answer: C("square",1,"half"),
    wrong: [C("square"),C("circle",1,"half"),C("triangle",1,"half"),C("square",1,"empty"),C("diamond",1,"half")]
  },
  {
    cat: "matrix", text: "Quelle figure complète la matrice ? (forme, nombre et remplissage comptent)",
    grid: [C("circle",1,"empty"),C("square",2,"empty"),C("triangle",3,"empty"), C("square",3,"half"),C("triangle",1,"half"),C("circle",2,"half"), C("triangle",2),C("circle",3)],
    answer: C("square",1),
    wrong: [C("square",2),C("square",1,"half"),C("circle",1),C("square",3),C("triangle",1)]
  },

  // ---- Suites numériques ----
  { cat: "series", text: "Quel nombre continue la suite ?", display: "2 · 4 · 8 · 16 · ?", options: ["24","32","30","64"], answer: "32" },
  { cat: "series", text: "Quel nombre continue la suite ?", display: "81 · 27 · 9 · 3 · ?", options: ["0","1","2","1,5"], answer: "1" },
  { cat: "series", text: "Quel nombre continue la suite ?", display: "1 · 1 · 2 · 3 · 5 · 8 · ?", options: ["11","12","13","16"], answer: "13" },
  { cat: "series", text: "Quel nombre continue la suite ?", display: "2 · 3 · 5 · 7 · 11 · 13 · ?", options: ["15","17","19","16"], answer: "17" },
  { cat: "series", text: "Quel nombre continue la suite ?", display: "5 · 10 · 8 · 16 · 14 · ?", options: ["12","28","20","26"], answer: "28" },
  { cat: "series", text: "Quel nombre continue la suite ?", display: "7 · 10 · 16 · 25 · 37 · ?", options: ["49","50","52","55"], answer: "52" },
  { cat: "series", text: "Quel nombre continue la suite ?", display: "4 · 9 · 19 · 39 · ?", options: ["59","78","79","80"], answer: "79" },

  // ---- Logique verbale ----
  { cat: "logic", text: "Livre est à lire ce que fourchette est à…", options: ["cuisine","manger","couteau","assiette"], answer: "manger" },
  { cat: "logic", text: "Quel mot est l'intrus ?", options: ["Chien","Lapin","Aigle","Cheval"], answer: "Aigle" },
  { cat: "logic", text: "Marie est plus grande que Paul. Paul est plus grand que Jean. Qui est le plus petit ?", options: ["Marie","Paul","Jean","Impossible à dire"], answer: "Jean" },
  { cat: "logic", text: "Tous les zorbs sont des plics. Tous les plics sont des trums. Donc tous les zorbs sont des trums.", options: ["Vrai","Faux","Impossible à dire"], answer: "Vrai" },
  { cat: "logic", text: "Avant-hier, c'était vendredi. Quel jour serons-nous après-demain ?", options: ["Lundi","Mardi","Mercredi","Dimanche"], answer: "Mardi" },
  { cat: "logic", text: "Une raquette et une balle coûtent 1,10 € au total. La raquette coûte 1 € de plus que la balle. Combien coûte la balle ?", options: ["0,10 €","0,05 €","0,15 €","0,01 €"], answer: "0,05 €" },
  { cat: "logic", text: "5 machines fabriquent 5 pièces en 5 minutes. Combien de minutes faut-il à 100 machines pour fabriquer 100 pièces ?", options: ["100","20","5","1"], answer: "5" }
];

// Ordre : on alterne les catégories, de la plus facile à la plus difficile.
const ORDER = [6,13,0,7,14,1,8,15,2,9,16,3,10,17,4,11,18,5,12,19];
