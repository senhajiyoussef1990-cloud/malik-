// POST /api/apercu  {type, donnees, langue, langue_lettre}  ->  lettre masquée (aperçu gratuit)
import { json } from "./_lib/commandes.mjs";
import { langueUi, masquer, PAR_ID, rediger, t, valider } from "./_lib/modeles.mjs";

export default async (req) => {
  if (req.method !== "POST") return json({ erreur: "Méthode non autorisée" }, 405);
  const d = await req.json().catch(() => null);
  const ui = langueUi(d?.langue);
  const modele = PAR_ID[d?.type];
  if (!modele) return json({ erreur: t(ui, "Type de lettre inconnu") }, 400);
  const { donnees, erreurs } = valider(modele, d.donnees || {}, ui);
  const lettre = masquer(rediger(modele, donnees, undefined, { langue: d.langue_lettre, ui }));
  return json({ lettre, erreurs });
};

export const config = { path: "/api/apercu" };
