// Logique commune : vérifier une commande auprès de SumUp et la livrer (une seule fois).
import { CATALOGUE } from "./catalogue.mjs";
import { envoyerLivraison } from "./email.mjs";
import { commandes } from "./stockage.mjs";
import { lirePaiement, paiementValide } from "./sumup.mjs";

export const urlSite = (req) => process.env.URL || new URL(req.url).origin;
export const json = (corps, statut = 200) =>
  new Response(JSON.stringify(corps), {
    status: statut,
    headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
  });

export async function verifierEtLivrer(ref, site) {
  const store = commandes();
  const cmd = await store.get(ref, { type: "json" });
  if (!cmd) return null;
  if (cmd.statut !== "payee") {
    const paiement = await lirePaiement(cmd.checkout_id);
    if (!paiementValide(paiement, cmd)) {
      cmd.statut_sumup = paiement?.status || "INCONNU";
      return cmd;
    }
    cmd.statut = "payee";
    cmd.payee_le = new Date().toISOString();
    cmd.transaction = paiement.transaction_code || paiement.transactions?.[0]?.transaction_code || null;
    await store.setJSON(ref, cmd);
  }
  if (!cmd.email_envoye) {
    const ok = await envoyerLivraison({
      email: cmd.email,
      produit: CATALOGUE[cmd.produit]?.nom || cmd.produit,
      urlCommande: `${site}/commande.html?ref=${encodeURIComponent(ref)}`,
    }).catch((e) => (console.error(e), false));
    if (ok) {
      cmd.email_envoye = new Date().toISOString();
      await store.setJSON(ref, cmd);
    }
  }
  return cmd;
}
