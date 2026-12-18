// GET /api/stats  (en-tête « Authorization: Bearer <STATS_CLE> »)  ->  totaux des 30 derniers jours.
// STATS_CLE est un mot de passe que vous choisissez et enregistrez dans les variables de Netlify.
import { timingSafeEqual, createHash } from "node:crypto";
import { totaux } from "./_lib/stats.mjs";

const empreinte = (s) => createHash("sha256").update(String(s)).digest();

export default async (req) => {
  const cle = process.env.STATS_CLE || "";
  const donnee = (req.headers.get("authorization") || "").replace(/^Bearer\s+/i, "");
  if (cle.length < 12 || !timingSafeEqual(empreinte(cle), empreinte(donnee))) {
    return Response.json({ erreur: "Mot de passe incorrect." }, { status: 401 });
  }
  const jours = Math.min(Math.max(parseInt(new URL(req.url).searchParams.get("jours"), 10) || 30, 1), 90);
  return Response.json(await totaux(jours), { headers: { "Cache-Control": "no-store" } });
};

export const config = { path: "/api/stats" };
