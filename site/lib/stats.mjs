// Mesure d'audience sans cookie ni adresse IP : un petit enregistrement par événement,
// rangé par jour (« AAAA-MM-JJ/… »), effacé après STATS_JOURS jours (fonction stats-purge).
import { randomUUID } from "node:crypto";
import { getStore } from "@netlify/blobs";

export const STATS_JOURS = 90;
// vue : page vue ; debut : test commencé ; fin : test terminé (page de paiement) ; paiement : payé
export const EVENEMENTS = ["vue", "debut", "fin", "paiement"];
const store = () => getStore("stats");
const propre = (s, max, motif) => { s = String(s || "").slice(0, max); return motif.test(s) ? s : ""; };

/** Enregistre un événement. p : page, s : site d'où vient le visiteur, id : clé fixe (un paiement n'est compté qu'une fois). */
export async function noter(e, p = "", s = "", id = "") {
  if (!EVENEMENTS.includes(e)) return false;
  const v = { e, p: propre(p, 120, /^\/[\w\-./]*$/), s: propre(String(s).toLowerCase(), 80, /^[a-z0-9.-]+$/) };
  await store().set(`${new Date().toISOString().slice(0, 10)}/${id || randomUUID()}`, JSON.stringify(v));
  return true;
}

export async function totaux(jours = 30) {
  const st = store();
  const depuis = new Date(Date.now() - (jours - 1) * 86400000).toISOString().slice(0, 10);
  const { blobs } = await st.list();
  const parJour = {}, pages = {}, sources = {}, total = Object.fromEntries(EVENEMENTS.map((x) => [x, 0]));
  for (const { key } of blobs) {
    const jour = key.slice(0, 10);
    if (jour < depuis) continue;
    let v; try { v = JSON.parse(await st.get(key)); } catch { continue; }
    if (!v || !EVENEMENTS.includes(v.e)) continue;
    total[v.e]++;
    (parJour[jour] ??= Object.fromEntries(EVENEMENTS.map((x) => [x, 0])))[v.e]++;
    if (v.e === "vue" && v.p) pages[v.p] = (pages[v.p] || 0) + 1;
    if (v.e === "vue" && v.s) sources[v.s] = (sources[v.s] || 0) + 1;
  }
  const tri = (o, n) => Object.entries(o).sort((a, b) => b[1] - a[1]).slice(0, n);
  return { total, parJour: Object.entries(parJour).sort(), pages: tri(pages, 40), sources: tri(sources, 20) };
}

export async function purger() {
  const st = store();
  const limite = new Date(Date.now() - STATS_JOURS * 86400000).toISOString().slice(0, 10);
  const { blobs } = await st.list();
  let n = 0;
  for (const { key } of blobs) if (key.slice(0, 10) < limite) { await st.delete(key); n++; }
  return n;
}
