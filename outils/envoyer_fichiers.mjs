// Envoie les PDF payants dans le stockage PRIVÉ du site Netlify (Netlify Blobs, magasin « fichiers »).
// Ils ne sont jamais publics : seule la fonction /api/telecharger les lit, après un paiement vérifié.
//
// Usage :  NETLIFY_SITE_ID=xxxx NETLIFY_AUTH_TOKEN=xxxx node outils/envoyer_fichiers.mjs
// (après python3 outils/generer_planners.py)
import { readFile } from "node:fs/promises";
import { getStore } from "@netlify/blobs";
import { CATALOGUE, VERSIONS } from "../netlify/functions/_lib/catalogue.mjs";

const siteID = process.env.NETLIFY_SITE_ID;
const token = process.env.NETLIFY_AUTH_TOKEN;
if (!siteID || !token) {
  console.error("Indiquez NETLIFY_SITE_ID et NETLIFY_AUTH_TOKEN.");
  process.exit(1);
}
const store = getStore({ name: "fichiers", siteID, token });
for (const produit of Object.keys(CATALOGUE)) {
  for (const v of Object.values(VERSIONS)) {
    const nom = v.cle(produit);
    const chemin = nom.includes("-tablette") ? `produits/pdf/tablette/${nom}` : `produits/pdf/${nom}`;
    const data = await readFile(chemin);
    await store.set(nom, data);
    console.log(`✔ ${nom} (${Math.round(data.length / 1024)} Ko)`);
  }
}
