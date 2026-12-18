// Mesure d'audience sans cookie ni adresse IP : un petit enregistrement par événement,
// rangé par jour (« AAAA-MM-JJ/… »). Effacé après STATS_JOURS jours par la purge.
import { randomUUID } from "node:crypto";
import { magasin } from "./stockage.mjs";

export const STATS_JOURS = 90;
export const EVENEMENTS = ["vue", "remplissage", "achat", "paiement"];

const propre = (s, max, motif) => { s = String(s || "").slice(0, max); return motif.test(s) ? s : ""; };

/** Enregistre un événement. p : page (chemin), s : site d'où vient le visiteur (nom de domaine). */
export async function noter(e, p = "", s = "", maintenant = new Date()) {
  if (!EVENEMENTS.includes(e)) return false;
  const v = { e, p: propre(p, 120, /^\/[\w\-./]*$/), s: propre(s.toLowerCase(), 80, /^[a-z0-9.-]+$/) };
  await magasin("stats").set(`${maintenant.toISOString().slice(0, 10)}/${randomUUID()}`, JSON.stringify(v));
  return true;
}

/** Totaux des `jours` derniers jours : par jour, par page, par provenance. */
export async function totaux(jours = 30, maintenant = Date.now()) {
  const store = magasin("stats");
  const depuis = new Date(maintenant - (jours - 1) * 86400000).toISOString().slice(0, 10);
  const { blobs } = await store.list();
  const parJour = {}, pages = {}, sources = {}, total = Object.fromEntries(EVENEMENTS.map((x) => [x, 0]));
  for (const { key } of blobs) {
    const jour = key.slice(0, 10);
    if (jour < depuis) continue;
    let v; try { v = JSON.parse(await store.get(key)); } catch { continue; }
    if (!v || !EVENEMENTS.includes(v.e)) continue;
    total[v.e]++;
    (parJour[jour] ??= Object.fromEntries(EVENEMENTS.map((x) => [x, 0])))[v.e]++;
    if (v.e === "vue" && v.p) pages[v.p] = (pages[v.p] || 0) + 1;
    if (v.e === "vue" && v.s) sources[v.s] = (sources[v.s] || 0) + 1;
    if (v.e !== "vue" && v.p) (pages[`${v.p} (${v.e})`] = (pages[`${v.p} (${v.e})`] || 0) + 1);
  }
  const tri = (o, n) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, n);
  return { total, parJour: Object.entries(parJour).sort(), pages: tri(pages, 40), sources: tri(sources, 20) };
}
