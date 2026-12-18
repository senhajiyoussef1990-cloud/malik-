// GET /api/organismes?q=nom  ->  suggestions d'adresses (résiliation connue ou siège social)
import { json } from "./_lib/commandes.mjs";
import { rechercher } from "./_lib/annuaire.mjs";

export default async (req) => {
  const url = new URL(req.url);
  const pays = ["be", "nl"].includes(url.searchParams.get("pays")) ? url.searchParams.get("pays") : "fr";
  const resultats = await rechercher(url.searchParams.get("q") || "", pays);
  return new Response(JSON.stringify({ resultats }), {
    headers: { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "public, max-age=86400" },
  });
};

export const config = { path: "/api/organismes" };
