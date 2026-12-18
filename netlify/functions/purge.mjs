// Tâche planifiée (chaque nuit) : efface les données personnelles des commandes anciennes.
// - commandes payées : effacées CONSERVATION_JOURS après le paiement
// - commandes jamais payées : effacées après 2 jours
// - compteurs anti-abus de la lecture de factures : effacés après 2 jours
// La preuve de paiement (montant, date, référence) reste dans votre espace SumUp.
import { commandes, CONSERVATION_JOURS, magasin } from "./_lib/stockage.mjs";

export async function purger(maintenant = Date.now()) {
  const store = commandes();
  const { blobs } = await store.list();
  let effacees = 0;
  for (const { key } of blobs) {
    const cmd = await store.get(key, { type: "json" });
    if (!cmd) continue;
    const age = (maintenant - Date.parse(cmd.payee_le || cmd.cree)) / 86400000;
    if ((cmd.statut === "payee" && age > CONSERVATION_JOURS) || (cmd.statut !== "payee" && age > 2)) {
      await store.delete(key);
      effacees++;
    }
  }
  // compteurs de lectures de factures (clés « AAAA-MM-JJ… ») : gardés 2 jours
  const limites = magasin("limites");
  const hier = new Date(maintenant - 86400000).toISOString().slice(0, 10);
  for (const { key } of (await limites.list()).blobs) {
    if (key.slice(0, 10) < hier) await limites.delete(key);
  }
  return effacees;
}

export default async () => {
  const n = await purger();
  console.log(`Purge : ${n} commande(s) effacée(s).`);
};

export const config = { schedule: "@daily" };
