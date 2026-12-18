// Liste les textes du site qui n'ont pas encore de traduction en néerlandais ou en anglais.
// Usage : node outils/traductions.mjs            (affiche les textes manquants)
//         node outils/traductions.mjs --json     (les écrit en JSON, prêts à traduire)
import { readdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const RACINE = join(dirname(fileURLToPath(import.meta.url)), "..");
globalThis.__CLES_TRADUCTION__ = new Set();
const cles = globalThis.__CLES_TRADUCTION__;

const { MODELES, rediger, valider } = await import("../netlify/functions/_lib/modeles.mjs");
const { TRADUCTIONS } = await import("../netlify/functions/_lib/traductions.mjs");

// 1. Textes des modèles affichés sur le site
for (const m of MODELES) {
  [m.categorie, m.titre, m.court, m.page.intro].forEach((x) => cles.add(x));
  m.page.conseils.flat().forEach((x) => cles.add(x));
  for (const c of m.champs) {
    [c.label, c.aide, c.groupe].filter(Boolean).forEach((x) => cles.add(x));
    c.options?.forEach((o) => o.l !== "—" && cles.add(o.l));
  }
}
// 2. Textes passés à t(), ctx.u(), T(), p(), h() dans le code (chaînes littérales)
const fichiers = [
  ...readdirSync(join(RACINE, "netlify/functions")).filter((f) => f.endsWith(".mjs")).map((f) => `netlify/functions/${f}`),
  ...readdirSync(join(RACINE, "netlify/functions/_lib")).filter((f) => f.endsWith(".mjs")).map((f) => `netlify/functions/_lib/${f}`),
  "outils/construire_site.mjs", "site/assets/generateur.js", "site/assets/commande.js",
].filter((f) => !/traductions\.mjs$/.test(f));
const motif = /(?:\bt\(\s*\w+,\s*|\bctx\.u\(\s*|\bT\(\s*|\b[ph]\(\s*|\bpage\("[^"]+",\s*)"((?:[^"\\]|\\.)*)"/g;
for (const f of fichiers) {
  for (const [, x] of readFileSync(join(RACINE, f), "utf8").matchAll(motif)) cles.add(JSON.parse(`"${x}"`));
}
// 3. Une génération réelle des pages et des lettres, pour attraper le reste
await import("./construire_site.mjs");
for (const m of MODELES) valider(m, {}, "nl");

const manquants = {};
for (const lg of ["nl", "en"]) manquants[lg] = [...cles].filter((k) => k && /[a-zà-ÿ]/i.test(k) && !TRADUCTIONS[lg]?.[k]);
if (process.argv.includes("--json")) console.log(JSON.stringify(manquants, null, 1));
else for (const lg of ["nl", "en"]) console.log(`${lg} : ${manquants[lg].length} texte(s) sans traduction`);
export { manquants };
