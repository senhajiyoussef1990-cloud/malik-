// POST /api/apercu  {type, donnees}  ->  lettre avec paragraphes juridiques masqués (aperçu gratuit)
import { json } from "./_lib/commandes.mjs";
import { masquer, PAR_ID, rediger, valider } from "./_lib/modeles.mjs";

export default async (req) => {
  if (req.method !== "POST") return json({ erreur: "Méthode non autorisée" }, 405);
  const d = await req.json().catch(() => null);
  const modele = PAR_ID[d?.type];
  if (!modele) return json({ erreur: "Type de lettre inconnu" }, 400);
  const { donnees, erreurs } = valider(modele, d.donnees || {});
  const lettre = masquer(rediger(modele, donnees));
  return json({ lettre, erreurs });
};

export const config = { path: "/api/apercu" };
