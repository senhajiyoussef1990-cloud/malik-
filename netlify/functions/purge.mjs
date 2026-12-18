// Tâche planifiée (chaque nuit) : efface les données personnelles des commandes anciennes.
// - commandes payées : effacées CONSERVATION_JOURS après le paiement
// - commandes jamais payées : effacées après 2 jours
// La preuve de paiement (montant, date, référence) reste dans votre espace SumUp.
import { commandes, CONSERVATION_JOURS } from "./_lib/stockage.mjs";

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
  return effacees;
}

export default async () => {
  const n = await purger();
  console.log(`Purge : ${n} commande(s) effacée(s).`);
};

export const config = { schedule: "@daily" };
