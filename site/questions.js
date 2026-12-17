// Banque de questions originale : 3 questions par niveau de difficulté et par catégorie.
// À chaque partie, une question est tirée au hasard pour chaque étape : le test change,
// mais sa difficulté reste la même pour tout le monde.
// Matrices : chaque case = { s: forme, n: nombre, f: remplissage, r: rotation }.
// Formes : circle, square, triangle, diamond, arrow. Remplissage : solid, empty, half.
const C = (s, n = 1, f = "solid", r = 0) => ({ s, n, f, r });

const QUESTIONS = [
  // ---- Matrices ----
  {
    cat: "matrix", lv: 1, tk: "q.matrix",
    grid: [C("circle",1),C("circle",2),C("circle",3), C("square",1),C("square",2),C("square",3), C("triangle",1),C("triangle",2)],
    answer: C("triangle",3),
    wrong: [C("triangle",2),C("square",3),C("triangle",3,"empty"),C("circle",3),C("triangle",1)]
  },
  {
    cat: "matrix", lv: 2, tk: "q.matrix",
    grid: [C("circle",1,"empty"),C("square",1,"empty"),C("diamond",1,"empty"), C("circle",1,"half"),C("square",1,"half"),C("diamond",1,"half"), C("circle"),C("square")],
    answer: C("diamond"),
    wrong: [C("diamond",1,"half"),C("square"),C("diamond",1,"empty"),C("circle"),C("triangle")]
  },
  {
    cat: "matrix", lv: 3, tk: "q.arrow",
    grid: [0,45,90,135,180,225,270,315].map(r => C("arrow",1,"solid",r)),
    answer: C("arrow",1,"solid",0),
    wrong: [45,90,180,315,270].map(r => C("arrow",1,"solid",r))
  },
  {
    cat: "matrix", lv: 4, tk: "q.cell",
    grid: [1,2,3,2,3,4,3,4].map(n => C("square",n,"empty")),
    answer: C("square",5,"empty"),
    wrong: [C("square",4,"empty"),C("square",6,"empty"),C("square",3,"empty"),C("square",5),C("circle",5,"empty")]
  },
  {
    cat: "matrix", lv: 5, tk: "q.matrix",
    grid: [C("circle",1,"solid"),C("square",1,"empty"),C("triangle",1,"half"), C("square",1,"solid"),C("triangle",1,"empty"),C("circle",1,"half"), C("triangle",1,"solid"),C("circle",1,"empty")],
    answer: C("square",1,"half"),
    wrong: [C("square"),C("circle",1,"half"),C("triangle",1,"half"),C("square",1,"empty"),C("diamond",1,"half")]
  },
  {
    cat: "matrix", lv: 6, tk: "q.matrixFull",
    grid: [C("circle",1,"empty"),C("square",2,"empty"),C("triangle",3,"empty"), C("square",3,"half"),C("triangle",1,"half"),C("circle",2,"half"), C("triangle",2),C("circle",3)],
    answer: C("square",1),
    wrong: [C("square",2),C("square",1,"half"),C("circle",1),C("square",3),C("triangle",1)]
  },

  // ---- Suites numériques (a = index de la bonne réponse) ----
  { cat: "series", lv: 1, tk: "q.series", display: "2 · 4 · 8 · 16 · ?", options: [24, 32, 30, 64], a: 1 },
  { cat: "series", lv: 2, tk: "q.series", display: "81 · 27 · 9 · 3 · ?", options: [0, 1, 2, 1.5], a: 1 },
  { cat: "series", lv: 3, tk: "q.series", display: "1 · 1 · 2 · 3 · 5 · 8 · ?", options: [11, 12, 13, 16], a: 2 },
  { cat: "series", lv: 4, tk: "q.series", display: "2 · 3 · 5 · 7 · 11 · 13 · ?", options: [15, 17, 19, 16], a: 1 },
  { cat: "series", lv: 5, tk: "q.series", display: "5 · 10 · 8 · 16 · 14 · ?", options: [12, 28, 20, 26], a: 1 },
  { cat: "series", lv: 6, tk: "q.series", display: "7 · 10 · 16 · 25 · 37 · ?", options: [49, 50, 52, 55], a: 2 },
  { cat: "series", lv: 7, tk: "q.series", display: "4 · 9 · 19 · 39 · ?", options: [59, 78, 79, 80], a: 2 },

  // ---- Logique verbale (a = index de la bonne réponse, identique dans chaque langue) ----
  { cat: "logic", lv: 1, a: 1, t: {
    fr: { q: "Livre est à lire ce que fourchette est à…", o: ["cuisine", "manger", "couteau", "assiette"] },
    nl: { q: "Boek staat tot lezen zoals vork staat tot…", o: ["keuken", "eten", "mes", "bord"] },
    en: { q: "Book is to read as fork is to…", o: ["kitchen", "eat", "knife", "plate"] } } },
  { cat: "logic", lv: 2, a: 2, t: {
    fr: { q: "Quel mot est l'intrus ?", o: ["Chien", "Lapin", "Aigle", "Cheval"] },
    nl: { q: "Welk woord hoort er niet bij?", o: ["Hond", "Konijn", "Arend", "Paard"] },
    en: { q: "Which word is the odd one out?", o: ["Dog", "Rabbit", "Eagle", "Horse"] } } },
  { cat: "logic", lv: 3, a: 2, t: {
    fr: { q: "Marie est plus grande que Paul. Paul est plus grand que Jean. Qui est le plus petit ?", o: ["Marie", "Paul", "Jean", "Impossible à dire"] },
    nl: { q: "Marie is groter dan Paul. Paul is groter dan Jan. Wie is het kleinst?", o: ["Marie", "Paul", "Jan", "Niet te zeggen"] },
    en: { q: "Mary is taller than Paul. Paul is taller than John. Who is the shortest?", o: ["Mary", "Paul", "John", "Impossible to tell"] } } },
  { cat: "logic", lv: 4, a: 0, t: {
    fr: { q: "Tous les zorbs sont des plics. Tous les plics sont des trums. Donc tous les zorbs sont des trums.", o: ["Vrai", "Faux", "Impossible à dire"] },
    nl: { q: "Alle zorbs zijn plics. Alle plics zijn trums. Dus alle zorbs zijn trums.", o: ["Waar", "Niet waar", "Niet te zeggen"] },
    en: { q: "All zorbs are plics. All plics are trums. Therefore all zorbs are trums.", o: ["True", "False", "Impossible to tell"] } } },
  { cat: "logic", lv: 5, a: 1, t: {
    fr: { q: "Avant-hier, c'était vendredi. Quel jour serons-nous après-demain ?", o: ["Lundi", "Mardi", "Mercredi", "Dimanche"] },
    nl: { q: "Eergisteren was het vrijdag. Welke dag is het overmorgen?", o: ["Maandag", "Dinsdag", "Woensdag", "Zondag"] },
    en: { q: "The day before yesterday was Friday. What day will it be the day after tomorrow?", o: ["Monday", "Tuesday", "Wednesday", "Sunday"] } } },
  { cat: "logic", lv: 6, a: 1, t: {
    fr: { q: "Une raquette et une balle coûtent 1,10 € au total. La raquette coûte 1 € de plus que la balle. Combien coûte la balle ?", o: ["0,10 €", "0,05 €", "0,15 €", "0,01 €"] },
    nl: { q: "Een racket en een bal kosten samen € 1,10. Het racket kost € 1 meer dan de bal. Hoeveel kost de bal?", o: ["€ 0,10", "€ 0,05", "€ 0,15", "€ 0,01"] },
    en: { q: "A racket and a ball cost €1.10 in total. The racket costs €1 more than the ball. How much does the ball cost?", o: ["€0.10", "€0.05", "€0.15", "€0.01"] } } },
  { cat: "logic", lv: 7, a: 2, t: {
    fr: { q: "Dans une famille, chaque fille a autant de frères que de sœurs, et chaque garçon a deux fois plus de sœurs que de frères. Combien y a-t-il d'enfants ?", o: ["5", "6", "7", "8"] },
    nl: { q: "In een gezin heeft elke dochter evenveel broers als zussen, en elke zoon heeft twee keer zoveel zussen als broers. Hoeveel kinderen zijn er?", o: ["5", "6", "7", "8"] },
    en: { q: "In a family, each daughter has as many brothers as sisters, and each son has twice as many sisters as brothers. How many children are there?", o: ["5", "6", "7", "8"] } } },

  // ======== Variantes : 2 questions de plus par niveau, de même difficulté ========
  // ---- Matrices ----
  { cat: "matrix", lv: 1, tk: "q.matrix",
    grid: [C("diamond",1),C("circle",1),C("square",1), C("diamond",2),C("circle",2),C("square",2), C("diamond",3),C("circle",3)],
    answer: C("square",3),
    wrong: [C("square",2),C("circle",3),C("square",3,"empty"),C("diamond",3),C("square",1)] },
  { cat: "matrix", lv: 1, tk: "q.matrix",
    grid: [C("triangle",3),C("triangle",2),C("triangle",1), C("circle",3),C("circle",2),C("circle",1), C("diamond",3),C("diamond",2)],
    answer: C("diamond",1),
    wrong: [C("diamond",2),C("circle",1),C("diamond",1,"empty"),C("triangle",1),C("diamond",3)] },
  { cat: "matrix", lv: 2, tk: "q.matrix",
    grid: [C("circle",1,"empty"),C("circle",1,"half"),C("circle"), C("triangle",1,"empty"),C("triangle",1,"half"),C("triangle"), C("square",1,"empty"),C("square",1,"half")],
    answer: C("square"),
    wrong: [C("square",1,"half"),C("square",1,"empty"),C("circle"),C("triangle"),C("diamond")] },
  { cat: "matrix", lv: 2, tk: "q.matrix",
    grid: [C("square"),C("diamond"),C("circle"), C("square",1,"half"),C("diamond",1,"half"),C("circle",1,"half"), C("square",1,"empty"),C("diamond",1,"empty")],
    answer: C("circle",1,"empty"),
    wrong: [C("circle",1,"half"),C("circle"),C("diamond",1,"empty"),C("square",1,"empty"),C("triangle",1,"empty")] },
  { cat: "matrix", lv: 3, tk: "q.arrow",
    grid: [0,45,90, 90,135,180, 180,225].map(r => C("arrow",1,"solid",r)),
    answer: C("arrow",1,"solid",270),
    wrong: [315,180,90,0,225].map(r => C("arrow",1,"solid",r)) },
  { cat: "matrix", lv: 3, tk: "q.arrow",
    grid: [0,90,180, 90,180,270, 180,270].map(r => C("arrow",1,"solid",r)),
    answer: C("arrow",1,"solid",0),
    wrong: [90,180,270,45,135].map(r => C("arrow",1,"solid",r)) },
  { cat: "matrix", lv: 4, tk: "q.cell",
    grid: [1,1,2, 1,2,3, 2,2].map(n => C("circle",n)),
    answer: C("circle",4),
    wrong: [C("circle",3),C("circle",5),C("circle",6),C("square",4),C("circle",4,"half")] },
  { cat: "matrix", lv: 4, tk: "q.cell",
    grid: [2,1,3, 1,3,4, 3,2].map(n => C("triangle",n,"empty")),
    answer: C("triangle",5,"empty"),
    wrong: [C("triangle",4,"empty"),C("triangle",6,"empty"),C("triangle",1,"empty"),C("triangle",5),C("square",5,"empty")] },
  { cat: "matrix", lv: 5, tk: "q.matrixFull",
    grid: [C("circle",1),C("square",2),C("triangle",3), C("square",3),C("triangle",1),C("circle",2), C("triangle",2),C("circle",3)],
    answer: C("square",1),
    wrong: [C("square",2),C("square",3),C("circle",1),C("triangle",1),C("square",1,"empty")] },
  { cat: "matrix", lv: 5, tk: "q.matrix",
    grid: [C("diamond",2),C("circle",2,"empty"),C("square",2,"half"), C("circle",2,"half"),C("square",2),C("diamond",2,"empty"), C("square",2,"empty"),C("diamond",2,"half")],
    answer: C("circle",2),
    wrong: [C("circle",2,"half"),C("circle",2,"empty"),C("diamond",2),C("square",2),C("circle",1)] },
  { cat: "matrix", lv: 6, tk: "q.matrixFull",
    grid: [C("circle",1,"empty"),C("triangle",2,"half"),C("square",3), C("triangle",3,"half"),C("square",1),C("circle",2,"empty"), C("square",2),C("circle",3,"empty")],
    answer: C("triangle",1,"half"),
    wrong: [C("triangle",1),C("triangle",2,"half"),C("circle",1,"half"),C("triangle",1,"empty"),C("square",1,"half")] },
  { cat: "matrix", lv: 6, tk: "q.matrixFull",
    grid: [C("diamond",2),C("circle",3,"empty"),C("square",1,"half"), C("circle",1,"half"),C("square",2),C("diamond",3,"empty"), C("square",3,"empty"),C("diamond",1,"half")],
    answer: C("circle",2),
    wrong: [C("circle",2,"half"),C("circle",3),C("square",2),C("circle",2,"empty"),C("diamond",2)] },

  // ---- Suites numériques ----
  { cat: "series", lv: 1, tk: "q.series", display: "5 · 10 · 15 · 20 · ?", options: [30, 25, 35, 24], a: 1 },
  { cat: "series", lv: 1, tk: "q.series", display: "3 · 7 · 11 · 15 · ?", options: [19, 18, 21, 23], a: 0 },
  { cat: "series", lv: 2, tk: "q.series", display: "64 · 32 · 16 · 8 · ?", options: [2, 4, 6, 0], a: 1 },
  { cat: "series", lv: 2, tk: "q.series", display: "50 · 45 · 40 · 35 · ?", options: [30, 25, 32, 20], a: 0 },
  { cat: "series", lv: 3, tk: "q.series", display: "1 · 3 · 4 · 7 · 11 · 18 · ?", options: [25, 29, 27, 36], a: 1 },
  { cat: "series", lv: 3, tk: "q.series", display: "2 · 2 · 4 · 6 · 10 · 16 · ?", options: [22, 24, 26, 32], a: 2 },
  { cat: "series", lv: 4, tk: "q.series", display: "1 · 8 · 27 · 64 · ?", options: [100, 125, 128, 216], a: 1 },
  { cat: "series", lv: 4, tk: "q.series", display: "2 · 6 · 12 · 20 · 30 · ?", options: [42, 40, 36, 44], a: 0 },
  { cat: "series", lv: 5, tk: "q.series", display: "1 · 4 · 8 · 11 · 22 · ?", options: [44, 25, 26, 33], a: 1 },
  { cat: "series", lv: 5, tk: "q.series", display: "2 · 6 · 5 · 15 · 14 · ?", options: [28, 42, 41, 45], a: 1 },
  { cat: "series", lv: 6, tk: "q.series", display: "2 · 3 · 6 · 11 · 18 · ?", options: [25, 27, 29, 26], a: 1 },
  { cat: "series", lv: 6, tk: "q.series", display: "4 · 6 · 10 · 18 · 34 · ?", options: [50, 64, 66, 68], a: 2 },
  { cat: "series", lv: 7, tk: "q.series", display: "3 · 5 · 9 · 17 · 33 · ?", options: [65, 64, 66, 49], a: 0 },
  { cat: "series", lv: 7, tk: "q.series", display: "1 · 2 · 6 · 24 · 120 · ?", options: [240, 600, 720, 840], a: 2 },

  // ---- Logique verbale ----
  { cat: "logic", lv: 1, a: 2, t: {
    fr: { q: "Oiseau est à nid ce qu'abeille est à…", o: ["miel", "fleur", "ruche", "guêpe"] },
    nl: { q: "Vogel staat tot nest zoals bij staat tot…", o: ["honing", "bloem", "bijenkorf", "wesp"] },
    en: { q: "Bird is to nest as bee is to…", o: ["honey", "flower", "hive", "wasp"] } } },
  { cat: "logic", lv: 1, a: 1, t: {
    fr: { q: "Chaud est à froid ce que jour est à…", o: ["soleil", "nuit", "matin", "semaine"] },
    nl: { q: "Warm staat tot koud zoals dag staat tot…", o: ["zon", "nacht", "ochtend", "week"] },
    en: { q: "Hot is to cold as day is to…", o: ["sun", "night", "morning", "week"] } } },
  { cat: "logic", lv: 2, a: 2, t: {
    fr: { q: "Quel mot est l'intrus ?", o: ["Pomme", "Banane", "Carotte", "Poire"] },
    nl: { q: "Welk woord hoort er niet bij?", o: ["Appel", "Banaan", "Wortel", "Peer"] },
    en: { q: "Which word is the odd one out?", o: ["Apple", "Banana", "Carrot", "Pear"] } } },
  { cat: "logic", lv: 2, a: 2, t: {
    fr: { q: "Quel mot est l'intrus ?", o: ["Violon", "Guitare", "Trompette", "Harpe"] },
    nl: { q: "Welk woord hoort er niet bij?", o: ["Viool", "Gitaar", "Trompet", "Harp"] },
    en: { q: "Which word is the odd one out?", o: ["Violin", "Guitar", "Trumpet", "Harp"] } } },
  { cat: "logic", lv: 3, a: 0, t: {
    fr: { q: "Léa court plus vite que Tom. Sam court moins vite que Tom. Qui est le plus rapide ?", o: ["Léa", "Tom", "Sam", "Impossible à dire"] },
    nl: { q: "Lea loopt sneller dan Tom. Sam loopt trager dan Tom. Wie is het snelst?", o: ["Lea", "Tom", "Sam", "Niet te zeggen"] },
    en: { q: "Lea runs faster than Tom. Sam runs slower than Tom. Who is the fastest?", o: ["Lea", "Tom", "Sam", "Impossible to tell"] } } },
  { cat: "logic", lv: 3, a: 2, t: {
    fr: { q: "Anna est plus âgée que Lucas. Anna est plus jeune que Nora. Qui est le plus âgé ?", o: ["Anna", "Lucas", "Nora", "Impossible à dire"] },
    nl: { q: "Anna is ouder dan Lucas. Anna is jonger dan Nora. Wie is het oudst?", o: ["Anna", "Lucas", "Nora", "Niet te zeggen"] },
    en: { q: "Anna is older than Lucas. Anna is younger than Nora. Who is the oldest?", o: ["Anna", "Lucas", "Nora", "Impossible to tell"] } } },
  { cat: "logic", lv: 4, a: 1, t: {
    fr: { q: "Tous les blips sont des flons. Certains flons sont verts. Peut-on conclure que certains blips sont verts ?", o: ["Oui, forcément", "Non, pas forcément", "C'est forcément faux"] },
    nl: { q: "Alle blips zijn flons. Sommige flons zijn groen. Kun je besluiten dat sommige blips groen zijn?", o: ["Ja, zeker", "Nee, niet zeker", "Het is zeker fout"] },
    en: { q: "All blips are flons. Some flons are green. Can we conclude that some blips are green?", o: ["Yes, necessarily", "No, not necessarily", "It is definitely false"] } } },
  { cat: "logic", lv: 4, a: 0, t: {
    fr: { q: "Aucun grik n'est un plon. Tous les dars sont des griks. Donc aucun dar n'est un plon.", o: ["Vrai", "Faux", "Impossible à dire"] },
    nl: { q: "Geen enkele grik is een plon. Alle dars zijn griks. Dus geen enkele dar is een plon.", o: ["Waar", "Niet waar", "Niet te zeggen"] },
    en: { q: "No grik is a plon. All dars are griks. Therefore no dar is a plon.", o: ["True", "False", "Impossible to tell"] } } },
  { cat: "logic", lv: 5, a: 1, t: {
    fr: { q: "Dans 3 jours, nous serons samedi. Quel jour étions-nous il y a 2 jours ?", o: ["Mardi", "Lundi", "Dimanche", "Jeudi"] },
    nl: { q: "Over 3 dagen is het zaterdag. Welke dag was het 2 dagen geleden?", o: ["Dinsdag", "Maandag", "Zondag", "Donderdag"] },
    en: { q: "In 3 days it will be Saturday. What day was it 2 days ago?", o: ["Tuesday", "Monday", "Sunday", "Thursday"] } } },
  { cat: "logic", lv: 5, a: 1, t: {
    fr: { q: "Un train part à 9 h 45 et le trajet dure 2 h 30. À quelle heure arrive-t-il ?", o: ["12 h 25", "12 h 15", "12 h 45", "11 h 15"] },
    nl: { q: "Een trein vertrekt om 9.45 uur en de rit duurt 2 uur en 30 minuten. Hoe laat komt hij aan?", o: ["12.25 uur", "12.15 uur", "12.45 uur", "11.15 uur"] },
    en: { q: "A train leaves at 9:45 and the journey takes 2 h 30 min. What time does it arrive?", o: ["12:25", "12:15", "12:45", "11:15"] } } },
  { cat: "logic", lv: 6, a: 1, t: {
    fr: { q: "Un nénuphar double de taille chaque jour. Il couvre tout l'étang en 30 jours. En combien de jours en couvre-t-il la moitié ?", o: ["15", "29", "28", "20"] },
    nl: { q: "Een waterlelie verdubbelt elke dag in grootte. Na 30 dagen bedekt ze de hele vijver. Na hoeveel dagen bedekt ze de helft?", o: ["15", "29", "28", "20"] },
    en: { q: "A water lily doubles in size every day. It covers the whole pond in 30 days. After how many days does it cover half of it?", o: ["15", "29", "28", "20"] } } },
  { cat: "logic", lv: 6, a: 1, t: {
    fr: { q: "Un escargot est au fond d'un puits de 10 m. Chaque jour il monte de 3 m, chaque nuit il redescend de 2 m. Au bout de combien de jours sort-il ?", o: ["10", "8", "7", "9"] },
    nl: { q: "Een slak zit onderaan een put van 10 m. Elke dag klimt hij 3 m, elke nacht zakt hij 2 m terug. Na hoeveel dagen is hij uit de put?", o: ["10", "8", "7", "9"] },
    en: { q: "A snail is at the bottom of a 10 m well. Each day it climbs 3 m, each night it slides back 2 m. After how many days is it out?", o: ["10", "8", "7", "9"] } } },
  { cat: "logic", lv: 7, a: 2, t: {
    fr: { q: "Si 2 peintres peignent 2 murs en 2 heures, combien de murs peignent 6 peintres en 6 heures ?", o: ["6", "12", "18", "36"] },
    nl: { q: "Als 2 schilders 2 muren schilderen in 2 uur, hoeveel muren schilderen 6 schilders in 6 uur?", o: ["6", "12", "18", "36"] },
    en: { q: "If 2 painters paint 2 walls in 2 hours, how many walls do 6 painters paint in 6 hours?", o: ["6", "12", "18", "36"] } } },
  { cat: "logic", lv: 7, a: 0, t: {
    fr: { q: "Je suis un nombre. Multiplié par 3 puis diminué de 4, je donne le double de moi-même plus 6. Qui suis-je ?", o: ["10", "5", "8", "12"] },
    nl: { q: "Ik ben een getal. Maal 3 en dan min 4 geeft het dubbele van mezelf plus 6. Welk getal ben ik?", o: ["10", "5", "8", "12"] },
    en: { q: "I am a number. Multiply me by 3 and subtract 4, and you get double me plus 6. What number am I?", o: ["10", "5", "8", "12"] } } }
];

// Parcours : on alterne les catégories, de la plus facile à la plus difficile (20 étapes).
const SLOTS = [];
for (let lv = 1; lv <= 7; lv++) for (const cat of ["series", "logic", "matrix"]) if (!(cat === "matrix" && lv === 7)) SLOTS.push([cat, lv]);

// Tire un test : une question au hasard pour chaque étape.
function drawTest() {
  return SLOTS.map(([cat, lv]) => {
    const pool = QUESTIONS.filter((q) => q.cat === cat && q.lv === lv);
    return pool[Math.floor(Math.random() * pool.length)];
  });
}
