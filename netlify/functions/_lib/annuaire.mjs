// Recherche de l'adresse d'un organisme à partir de son nom.
// 1. Adresses de « service résiliation » connues (liste courte, à revérifier régulièrement).
// 2. Sinon, siège social officiel via l'annuaire des entreprises de l'État français
//    (recherche-entreprises.api.gouv.fr : gratuit, sans clé).

export const VERIFIE_LE = "décembre 2026";

// Adresses relevées sur plusieurs sources concordantes. En cas de doute, ne pas en ajouter :
// le siège social (étape 2) reste une adresse valable.
export const ANNUAIRE = [
  { nom: "Bouygues Telecom", alias: ["bouygues", "bbox", "b&you", "b and you", "byou"], service: "Service Clients",
    adresse: "TSA 59013", cp: "60643", ville: "Chantilly Cedex" },
  { nom: "Sosh (Orange)", alias: ["sosh"], service: "Service Clients Sosh",
    adresse: "", cp: "33734", ville: "Bordeaux Cedex 9" },
  { nom: "SFR", alias: ["sfr", "sfr box", "red by sfr", "red"], service: "Service Résiliation",
    adresse: "TSA 30103", cp: "69947", ville: "Lyon Cedex 20" },
  { nom: "Free", alias: ["free", "freebox", "free mobile", "iliad"], service: "Service Résiliation",
    adresse: "", cp: "75371", ville: "Paris Cedex 08" },
  { nom: "EDF", alias: ["edf", "electricite de france"], service: "Service Client Résiliation",
    adresse: "TSA 20012", cp: "41975", ville: "Blois Cedex 9" },
  { nom: "Engie", alias: ["engie", "gdf", "gdf suez"], service: "Service clients et résiliation",
    adresse: "TSA 42108", cp: "76934", ville: "Rouen Cedex 9" },
  { nom: "TotalEnergies", alias: ["total", "totalenergies", "total energies", "total direct energie", "direct energie"],
    service: "Service Client", adresse: "TSA 21519", cp: "75901", ville: "Paris Cedex 15" },
  { nom: "Basic-Fit", alias: ["basic fit", "basicfit", "basic-fit"], service: "",
    adresse: "Postbus 3124", cp: "2130 KC", ville: "Hoofddorp (Pays-Bas)" },
];

const simple = (s) => String(s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase()
  .replace(/[^a-z0-9&]+/g, " ").trim();

function dansAnnuaire(q) {
  const s = simple(q);
  return ANNUAIRE.filter((e) => [e.nom, ...e.alias].some((a) => {
    const x = simple(a);
    return x.startsWith(s) || (s.length >= 3 && s.startsWith(x));
  })).map((e) => ({
    nom: e.nom, service: e.service, adresse: e.adresse, cp: e.cp, ville: e.ville, source: "resiliation",
  }));
}

const PETITS = new Set(["de", "du", "des", "la", "le", "les", "et", "à", "a", "en", "sur", "aux", "au", "d", "l"]);
const titre = (s) => String(s || "").toLowerCase()
  .replace(/(^|[\s\-'(])([a-zà-ÿ]+)/g, (m, a, mot, pos) =>
    a + (pos > 0 && PETITS.has(mot) ? mot : mot[0].toUpperCase() + mot.slice(1)))
  .replace(/^(\d+) À /, "$1 à ");

/** Construit l'adresse d'un siège à partir d'un résultat de l'annuaire de l'État. */
export function adresseSiege(r) {
  const s = r.siege || {};
  const voie = [s.type_voie, s.libelle_voie].filter(Boolean).join(" ");
  const comp = s.complement_adresse || "";
  let rue;
  if (/^\d/.test(comp)) rue = `${comp.replace(/\s+A\s+/, " à ")} ${voie}`; // « 13 A 15 » ou « 22-30 »
  else rue = [comp, [s.numero_voie, s.indice_repetition, voie].filter(Boolean).join(" ")].filter(Boolean).join(", ");
  if (s.distribution_speciale) rue += `, ${s.distribution_speciale}`;
  return {
    nom: r.nom_complet,
    service: "",
    adresse: titre(rue.trim()),
    cp: s.cedex || s.code_postal || "",
    ville: titre(s.libelle_cedex || s.libelle_commune || ""),
    source: "siege",
  };
}

const POIDS = { GE: 0, ETI: 1, PME: 2 };

export async function chercherSieges(q, { delai = 4000 } = {}) {
  const url = `https://recherche-entreprises.api.gouv.fr/search?q=${encodeURIComponent(q)}&per_page=10&etat_administratif=A`;
  const rep = await fetch(url, { signal: AbortSignal.timeout(delai), headers: { Accept: "application/json" } });
  if (!rep.ok) throw new Error(`annuaire ${rep.status}`);
  const { results = [] } = await rep.json();
  return results
    .filter((r) => r.etat_administratif === "A" && r.siege && !r.siege.code_pays_etranger && r.siege.code_postal)
    // grandes entreprises d'abord ; les entrepreneurs individuels (nature juridique 1xxx) en dernier
    .map((r, i) => ({ r, i, p: (POIDS[r.categorie_entreprise] ?? 3) + (String(r.nature_juridique || "").startsWith("1") ? 5 : 0) }))
    .sort((a, b) => a.p - b.p || a.i - b.i)
    .map(({ r }) => adresseSiege(r))
    .filter((x) => x.adresse && x.cp && x.ville);
}

// ------------------------------------------------------------------ Belgique : registre BCE (KBO)

const entites = (s) => s.replace(/&nbsp;/g, " ").replace(/&amp;/g, "&").replace(/&#39;|&apos;/g, "'")
  .replace(/&quot;/g, '"').replace(/&#(\d+);/g, (m, n) => String.fromCharCode(+n));
const texte = (h) => entites(h.replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();

/** Lit la page de résultats de la recherche par nom de la BCE (kbopub). */
export function lireResultatsKbo(html) {
  const corps = html.split('id="onderneminglistfonetisch"')[1]?.split("</table>")[0] || "";
  const res = [];
  for (const [, ligne] of corps.matchAll(/<tr class="(?:odd|even)">([\s\S]*?)<\/tr>/g)) {
    const cases = [...ligne.matchAll(/<td[^>]*>([\s\S]*?)<\/td>/g)].map((m) => m[1]);
    if (cases.length < 6) continue;
    const genre = texte(cases[1]);
    if (!/ENT PM/.test(genre) || !/Actif|Actief/.test(genre)) continue; // sociétés actives uniquement
    const [rue = "", cpVille = ""] = cases[5].split(/<br\s*\/?>/).map((x) => texte(x).replace(/\s*\([^)]*\)/g, ""));
    const m = /^(\d{4})\s+(.+)$/.exec(cpVille);
    if (!rue || !m || +m[1] < 1000 || /^[A-Z]{2}\s/.test(m[2])) continue; // adresses belges uniquement
    res.push({
      nom: texte(cases[4]), service: "", adresse: rue.replace(/([a-zé])(I{2,3}|IV)\b/g, "$1 $2").replace(/\s+/g, " "),
      cp: m[1], ville: m[2], source: "siege", unites: +(/<strong>(\d+)<\/strong>/.exec(cases[3])?.[1] || 0),
    });
  }
  return res.sort((a, b) => b.unites - a.unites).map(({ unites, ...r }) => r);
}

export async function chercherKbo(q, { delai = 5000 } = {}) {
  const p = new URLSearchParams({
    lang: "fr", searchWord: q, _oudeBenaming: "on", pstcdeNPRP: "", postgemeente1: "", ondNP: "true", _ondNP: "on",
    ondRP: "true", _ondRP: "on", rechtsvormFonetic: "ALL", _vest: "on", filterEnkelActieve: "true", actionNPRP: "Rechercher",
  });
  const rep = await fetch(`https://kbopub.economie.fgov.be/kbopub/zoeknaamfonetischform.html?${p}`, {
    signal: AbortSignal.timeout(delai), headers: { "User-Agent": "Mozilla/5.0 (generateur de lettres)", Accept: "text/html" },
  });
  if (!rep.ok) throw new Error(`kbo ${rep.status}`);
  return lireResultatsKbo(await rep.text());
}

/** Suggestions pour un nom saisi : adresses de résiliation connues, puis sièges sociaux officiels. */
export async function rechercher(q, pays = "fr") {
  q = String(q || "").replace(/[\u0000-\u001F]/g, "").trim().slice(0, 80);
  if (q.length < 2 || pays === "nl") return []; // Pays-Bas : pas d'annuaire gratuit, saisie manuelle
  const connues = pays === "fr" ? dansAnnuaire(q) : [];
  let sieges = [];
  try { sieges = pays === "be" ? await chercherKbo(q) : await chercherSieges(q); } catch (e) { console.error("annuaire", pays, e.message); }
  return [...connues, ...sieges].slice(0, 7);
}
