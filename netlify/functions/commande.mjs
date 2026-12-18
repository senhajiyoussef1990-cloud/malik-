// GET /api/commande?ref=...  ->  état de la commande et lien de téléchargement si payée
import { json, lettreDe, REF_OK, urlSite, verifierEtLivrer } from "./_lib/commandes.mjs";
import { etatEnvoi } from "./_lib/email.mjs";
import { PAR_ID, t } from "./_lib/modeles.mjs";
import { commandes } from "./_lib/stockage.mjs";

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
  // option « envoi par e-mail » : on demande à Resend si l'e-mail a été remis, jusqu'à ce qu'il le soit
  let envoi = null;
  if (cmd.envoi === "email") {
    if (cmd.envoi_id && !cmd.envoi_remis && cmd.envoi_etat !== "refuse") {
      const etat = await etatEnvoi(cmd.envoi_id).catch(() => null);
      if (etat && etat !== cmd.envoi_etat) {
        cmd.envoi_etat = etat;
        if (etat === "remis") cmd.envoi_remis = new Date().toISOString();
        await commandes().setJSON(ref, cmd);
      }
    }
    envoi = {
      etat: cmd.envoi_echec ? "echec" : !cmd.envoye_le ? "en_attente" : cmd.envoi_etat || "en_cours",
      destinataire: cmd.email_dest,
      organisme: cmd.donnees.organisme,
      envoye_le: cmd.envoye_le || null,
      remis_le: cmd.envoi_remis || null,
      numero: cmd.envoi_id || null,
    };
  }
  return json({
    statut: "payee",
    envoi,
    titre,
    email: cmd.email.replace(/^(.).*(@.*)$/, "$1•••$2"),
    email_envoye: Boolean(cmd.email_envoye),
    lien: `/api/telecharger?ref=${ref}`,
    pj: modele ? lettreDe(cmd, langue).pj : [],
  });
};

export const config = { path: "/api/commande" };
