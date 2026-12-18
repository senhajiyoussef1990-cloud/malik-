// Chaque jour : efface les statistiques de plus de 90 jours.
import { purger } from "../../lib/stats.mjs";

export default async () => { await purger(); };

export const config = { schedule: "@daily" };
