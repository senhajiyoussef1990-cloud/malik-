// Tâche planifiée (chaque jour) : envoie les rappels demandés il y a 11 mois.
import { envoyerRappelsDus } from "./_lib/rappels.mjs";

export default async () => {
  const n = await envoyerRappelsDus(process.env.URL || "https://stopcontract.net");
  console.log(`Rappels : ${n} envoyé(s).`);
};

export const config = { schedule: "@daily" };
