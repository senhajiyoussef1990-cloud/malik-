// GET /api/commande?ref=...  ->  état de la commande et liens de téléchargement si payée
import { CATALOGUE, VERSIONS } from "./_lib/catalogue.mjs";
import { json, urlSite, verifierEtLivrer } from "./_lib/commandes.mjs";
import { emailActif } from "./_lib/email.mjs";

const REF_OK = /^[0-9a-f-]{36}$/;

export default async (req) => {
  const ref = new URL(req.url).searchParams.get("ref") || "";
  if (!REF_OK.test(ref)) return json({ erreur: "Commande introuvable" }, 404);
  let cmd;
  try { cmd = await verifierEtLivrer(ref, urlSite(req)); } catch (e) {
    console.error("commande", e);
    return json({ statut: "en_attente", message: "Vérification du paiement en cours…" });
  }
  if (!cmd) return json({ erreur: "Commande introuvable" }, 404);
  const produit = CATALOGUE[cmd.produit]?.nom || cmd.produit;
  if (cmd.statut !== "payee") {
    const echec = ["FAILED", "EXPIRED"].includes(cmd.statut_sumup);
    return json({ statut: echec ? "echec" : "en_attente", produit });
  }
  return json({
    statut: "payee",
    produit,
    email: cmd.email.replace(/^(.).*(@.*)$/, "$1•••$2"),
    email_envoye: Boolean(cmd.email_envoye),
    email_actif: emailActif(),
    liens: Object.entries(VERSIONS).map(([v, info]) => ({
      libelle: info.libelle,
      url: `/api/telecharger?ref=${ref}&version=${v}`,
    })),
  });
};

export const config = { path: "/api/commande" };
