// Rappel demandé par le client à l'achat : un seul e-mail, RAPPEL_JOURS jours après le paiement.
// On ne garde que l'adresse e-mail, la langue et la date ; tout est effacé dès l'envoi ou l'annulation.
import { envoyerRappel } from "./email.mjs";
import { magasin } from "./stockage.mjs";

export const RAPPEL_JOURS = 330; // environ 11 mois
const rappels = () => magasin("rappels");
const accueil = (site, langue) => `${site}${langue === "fr" ? "/" : `/${langue}/`}`;

export const urlAnnulerRappel = (site, ref) => `${site}/api/rappel?ref=${encodeURIComponent(ref)}`;

export async function programmerRappel(ref, cmd, maintenant = Date.now()) {
  const quand = new Date(maintenant + RAPPEL_JOURS * 86400000).toISOString().slice(0, 10);
  await rappels().setJSON(ref, { email: cmd.email, langue: cmd.langue || "fr", quand });
}

export const lireRappel = (ref) => rappels().get(ref, { type: "json" });
export const annulerRappel = (ref) => rappels().delete(ref);

/** Envoie les rappels arrivés à échéance. Un rappel qui échoue est réessayé 30 jours, puis effacé. */
export async function envoyerRappelsDus(site, maintenant = Date.now()) {
  const store = rappels();
  const aujourdhui = new Date(maintenant).toISOString().slice(0, 10);
  const abandon = new Date(maintenant - 30 * 86400000).toISOString().slice(0, 10);
  let envoyes = 0;
  for (const { key } of (await store.list()).blobs) {
    const r = await store.get(key, { type: "json" });
    if (!r || r.quand > aujourdhui) continue;
    const ok = await envoyerRappel({ id: key, email: r.email, langue: r.langue, urlSite: accueil(site, r.langue) }).catch(() => false);
    if (ok) envoyes++;
    if (ok || r.quand < abandon) await store.delete(key);
  }
  return envoyes;
}
