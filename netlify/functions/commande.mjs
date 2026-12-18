// GET /api/commande?ref=...  ->  état de la commande et lien de téléchargement si payée
import { json, REF_OK, urlSite, verifierEtLivrer } from "./_lib/commandes.mjs";
import { PAR_ID } from "./_lib/modeles.mjs";

export default async (req) => {
  const ref = new URL(req.url).searchParams.get("ref") || "";
  if (!REF_OK.test(ref)) return json({ erreur: "Commande introuvable" }, 404);
  let cmd;
  try { cmd = await verifierEtLivrer(ref, urlSite(req)); } catch (e) {
    console.error("commande", e);
    return json({ statut: "en_attente" });
  }
  if (!cmd) return json({ erreur: "Commande introuvable ou expirée (les lettres sont effacées après 30 jours)." }, 404);
  const titre = PAR_ID[cmd.type]?.titre || "Votre lettre";
  if (cmd.statut !== "payee") {
    return json({ statut: ["FAILED", "EXPIRED"].includes(cmd.statut_sumup) ? "echec" : "en_attente", titre, type: cmd.type });
  }
  return json({
    statut: "payee",
    titre,
    email: cmd.email.replace(/^(.).*(@.*)$/, "$1•••$2"),
    email_envoye: Boolean(cmd.email_envoye),
    lien: `/api/telecharger?ref=${ref}`,
    pj: PAR_ID[cmd.type]?.pj?.(cmd.donnees, { date: cmd.donnees.date }) || [],
  });
};

export const config = { path: "/api/commande" };
