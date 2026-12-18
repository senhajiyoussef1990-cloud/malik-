// GET /api/commande?ref=...  ->  état de la commande et lien de téléchargement si payée
import { json, REF_OK, urlSite, verifierEtLivrer } from "./_lib/commandes.mjs";
import { PAR_ID, rediger, t } from "./_lib/modeles.mjs";

export default async (req) => {
  const ref = new URL(req.url).searchParams.get("ref") || "";
  if (!REF_OK.test(ref)) return json({ erreur: t(new URL(req.url).searchParams.get("langue") || "fr", "Commande introuvable ou expirée (les lettres sont effacées après 30 jours).") }, 404);
  let cmd;
  try { cmd = await verifierEtLivrer(ref, urlSite(req)); } catch (e) {
    console.error("commande", e);
    return json({ statut: "en_attente" });
  }
  const langue = new URL(req.url).searchParams.get("langue") || cmd?.langue || "fr";
  if (!cmd) return json({ erreur: t(langue, "Commande introuvable ou expirée (les lettres sont effacées après 30 jours).") }, 404);
  const modele = PAR_ID[cmd.type];
  const titre = t(langue, modele?.titre || "Votre lettre");
  if (cmd.statut !== "payee") {
    return json({ statut: ["FAILED", "EXPIRED"].includes(cmd.statut_sumup) ? "echec" : "en_attente", titre, type: cmd.type });
  }
  return json({
    statut: "payee",
    titre,
    email: cmd.email.replace(/^(.).*(@.*)$/, "$1•••$2"),
    email_envoye: Boolean(cmd.email_envoye),
    lien: `/api/telecharger?ref=${ref}`,
    pj: modele ? rediger(modele, cmd.donnees, cmd.donnees.date, { langue: cmd.langue_lettre, ui: langue }).pj : [],
  });
};

export const config = { path: "/api/commande" };
