// POST /api/stat  {e, p, s}  ->  204. Aucune donnée personnelle : ni cookie, ni IP, ni navigateur.
import { noter } from "../../lib/stats.mjs";

export default async (req) => {
  if (req.method !== "POST") return new Response(null, { status: 405 });
  try {
    const texte = await req.text();
    if (texte.length > 600) return new Response(null, { status: 413 });
    const { e, p, s } = JSON.parse(texte);
    if (e === "paiement") return new Response(null, { status: 400 }); // compté par le serveur seulement
    await noter(e, p, s);
  } catch { /* requête invalide : ignorée */ }
  return new Response(null, { status: 204 });
};

export const config = { path: "/api/stat" };
