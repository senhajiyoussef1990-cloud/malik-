// Banque de questions originale.
// Matrices : chaque case = { s: forme, n: nombre, f: remplissage, r: rotation }.
// Formes : circle, square, triangle, diamond, arrow. Remplissage : solid, empty, half.
const C = (s, n = 1, f = "solid", r = 0) => ({ s, n, f, r });

const QUESTIONS = [
  // ---- Matrices ----
  {
    cat: "matrix", tk: "q.matrix",
    grid: [C("circle",1),C("circle",2),C("circle",3), C("square",1),C("square",2),C("square",3), C("triangle",1),C("triangle",2)],
    answer: C("triangle",3),
    wrong: [C("triangle",2),C("square",3),C("triangle",3,"empty"),C("circle",3),C("triangle",1)]
  },
  {
    cat: "matrix", tk: "q.matrix",
    grid: [C("circle",1,"empty"),C("square",1,"empty"),C("diamond",1,"empty"), C("circle",1,"half"),C("square",1,"half"),C("diamond",1,"half"), C("circle"),C("square")],
    answer: C("diamond"),
    wrong: [C("diamond",1,"half"),C("square"),C("diamond",1,"empty"),C("circle"),C("triangle")]
  },
  {
    cat: "matrix", tk: "q.arrow",
    grid: [0,45,90,135,180,225,270,315].map(r => C("arrow",1,"solid",r)),
    answer: C("arrow",1,"solid",0),
    wrong: [45,90,180,315,270].map(r => C("arrow",1,"solid",r))
  },
  {
    cat: "matrix", tk: "q.cell",
    grid: [1,2,3,2,3,4,3,4].map(n => C("square",n,"empty")),
    answer: C("square",5,"empty"),
    wrong: [C("square",4,"empty"),C("square",6,"empty"),C("square",3,"empty"),C("square",5),C("circle",5,"empty")]
  },
  {
    cat: "matrix", tk: "q.matrix",
    grid: [C("circle",1,"solid"),C("square",1,"empty"),C("triangle",1,"half"), C("square",1,"solid"),C("triangle",1,"empty"),C("circle",1,"half"), C("triangle",1,"solid"),C("circle",1,"empty")],
    answer: C("square",1,"half"),
    wrong: [C("square"),C("circle",1,"half"),C("triangle",1,"half"),C("square",1,"empty"),C("diamond",1,"half")]
  },
  {
    cat: "matrix", tk: "q.matrixFull",
    grid: [C("circle",1,"empty"),C("square",2,"empty"),C("triangle",3,"empty"), C("square",3,"half"),C("triangle",1,"half"),C("circle",2,"half"), C("triangle",2),C("circle",3)],
    answer: C("square",1),
    wrong: [C("square",2),C("square",1,"half"),C("circle",1),C("square",3),C("triangle",1)]
  },

  // ---- Suites numériques (a = index de la bonne réponse) ----
  { cat: "series", tk: "q.series", display: "2 · 4 · 8 · 16 · ?", options: [24, 32, 30, 64], a: 1 },
  { cat: "series", tk: "q.series", display: "81 · 27 · 9 · 3 · ?", options: [0, 1, 2, 1.5], a: 1 },
  { cat: "series", tk: "q.series", display: "1 · 1 · 2 · 3 · 5 · 8 · ?", options: [11, 12, 13, 16], a: 2 },
  { cat: "series", tk: "q.series", display: "2 · 3 · 5 · 7 · 11 · 13 · ?", options: [15, 17, 19, 16], a: 1 },
  { cat: "series", tk: "q.series", display: "5 · 10 · 8 · 16 · 14 · ?", options: [12, 28, 20, 26], a: 1 },
  { cat: "series", tk: "q.series", display: "7 · 10 · 16 · 25 · 37 · ?", options: [49, 50, 52, 55], a: 2 },
  { cat: "series", tk: "q.series", display: "4 · 9 · 19 · 39 · ?", options: [59, 78, 79, 80], a: 2 },

  // ---- Logique verbale (a = index de la bonne réponse, identique dans chaque langue) ----
  { cat: "logic", a: 1, t: {
    fr: { q: "Livre est à lire ce que fourchette est à…", o: ["cuisine", "manger", "couteau", "assiette"] },
    nl: { q: "Boek staat tot lezen zoals vork staat tot…", o: ["keuken", "eten", "mes", "bord"] },
    en: { q: "Book is to read as fork is to…", o: ["kitchen", "eat", "knife", "plate"] } } },
  { cat: "logic", a: 2, t: {
    fr: { q: "Quel mot est l'intrus ?", o: ["Chien", "Lapin", "Aigle", "Cheval"] },
    nl: { q: "Welk woord hoort er niet bij?", o: ["Hond", "Konijn", "Arend", "Paard"] },
    en: { q: "Which word is the odd one out?", o: ["Dog", "Rabbit", "Eagle", "Horse"] } } },
  { cat: "logic", a: 2, t: {
    fr: { q: "Marie est plus grande que Paul. Paul est plus grand que Jean. Qui est le plus petit ?", o: ["Marie", "Paul", "Jean", "Impossible à dire"] },
    nl: { q: "Marie is groter dan Paul. Paul is groter dan Jan. Wie is het kleinst?", o: ["Marie", "Paul", "Jan", "Niet te zeggen"] },
    en: { q: "Mary is taller than Paul. Paul is taller than John. Who is the shortest?", o: ["Mary", "Paul", "John", "Impossible to tell"] } } },
  { cat: "logic", a: 0, t: {
    fr: { q: "Tous les zorbs sont des plics. Tous les plics sont des trums. Donc tous les zorbs sont des trums.", o: ["Vrai", "Faux", "Impossible à dire"] },
    nl: { q: "Alle zorbs zijn plics. Alle plics zijn trums. Dus alle zorbs zijn trums.", o: ["Waar", "Niet waar", "Niet te zeggen"] },
    en: { q: "All zorbs are plics. All plics are trums. Therefore all zorbs are trums.", o: ["True", "False", "Impossible to tell"] } } },
  { cat: "logic", a: 1, t: {
    fr: { q: "Avant-hier, c'était vendredi. Quel jour serons-nous après-demain ?", o: ["Lundi", "Mardi", "Mercredi", "Dimanche"] },
    nl: { q: "Eergisteren was het vrijdag. Welke dag is het overmorgen?", o: ["Maandag", "Dinsdag", "Woensdag", "Zondag"] },
    en: { q: "The day before yesterday was Friday. What day will it be the day after tomorrow?", o: ["Monday", "Tuesday", "Wednesday", "Sunday"] } } },
  { cat: "logic", a: 1, t: {
    fr: { q: "Une raquette et une balle coûtent 1,10 € au total. La raquette coûte 1 € de plus que la balle. Combien coûte la balle ?", o: ["0,10 €", "0,05 €", "0,15 €", "0,01 €"] },
    nl: { q: "Een racket en een bal kosten samen € 1,10. Het racket kost € 1 meer dan de bal. Hoeveel kost de bal?", o: ["€ 0,10", "€ 0,05", "€ 0,15", "€ 0,01"] },
    en: { q: "A racket and a ball cost €1.10 in total. The racket costs €1 more than the ball. How much does the ball cost?", o: ["€0.10", "€0.05", "€0.15", "€0.01"] } } },
  { cat: "logic", a: 2, t: {
    fr: { q: "5 machines fabriquent 5 pièces en 5 minutes. Combien de minutes faut-il à 100 machines pour fabriquer 100 pièces ?", o: ["100", "20", "5", "1"] },
    nl: { q: "5 machines maken 5 onderdelen in 5 minuten. Hoeveel minuten hebben 100 machines nodig om 100 onderdelen te maken?", o: ["100", "20", "5", "1"] },
    en: { q: "5 machines make 5 parts in 5 minutes. How many minutes do 100 machines need to make 100 parts?", o: ["100", "20", "5", "1"] } } }
];

// Ordre : on alterne les catégories, de la plus facile à la plus difficile.
const ORDER = [6,13,0,7,14,1,8,15,2,9,16,3,10,17,4,11,18,5,12,19];
