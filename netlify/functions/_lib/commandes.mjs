// Logique commune : vérifier une commande auprès de SumUp, envoyer la lettre à l'entreprise si le client
// l'a demandé, et prévenir le client (une seule fois).
import { envoyerAEntreprise, envoyerLivraison, envoyerPreuve } from "./email.mjs";
import { noter } from "./stats.mjs";
import { programmerRappel, urlAnnulerRappel } from "./rappels.mjs";
import { PAR_ID, rediger, t } from "./modeles.mjs";
import { lettreEnPdf } from "./pdf.mjs";
import { commandes } from "./stockage.mjs";
import { lirePaiement, paiementValide } from "./sumup.mjs";

export const REF_OK = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/;
export const urlSite = (req) => process.env.URL || new URL(req.url).origin;
/** Dossier des pages d'une commande, ex. « be-nl ». */
export const dossier = (cmd) => `${PAR_ID[cmd.type]?.pays || "fr"}-${cmd.langue || "fr"}`;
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
    try { await noter("paiement", `/${cmd.type}`); } catch { /* la mesure d'audience ne bloque jamais une vente */ }
  }
  if (cmd.rappel && !cmd.rappel_programme) { // demandé par le client à l'achat
    try {
      await programmerRappel(ref, cmd);
      cmd.rappel_programme = new Date().toISOString();
      await store.setJSON(ref, cmd);
    } catch (e) { console.error("rappel", e); }
  }
  if (cmd.envoi === "email" && !cmd.envoi_echec && !cmd.email_envoye) await envoyerParEmail(ref, cmd, site, store);
  if (!cmd.email_envoye && !(cmd.envoi === "email" && !cmd.envoi_echec)) {
    const ok = await envoyerLivraison({
      ref,
      email: cmd.email,
      langue: cmd.langue || "fr",
      produit: t(cmd.langue || "fr", PAR_ID[cmd.type]?.titre || "Votre lettre"),
      urlCommande: urlCommande(site, ref, cmd),
      urlRappel: cmd.rappel_programme ? urlAnnulerRappel(site, ref) : "",
    }).catch((e) => (console.error(e), false));
    if (ok) {
      cmd.email_envoye = new Date().toISOString();
      await store.setJSON(ref, cmd);
    }
  }
  return cmd;
}

const urlCommande = (site, ref, cmd) => `${site}/${dossier(cmd)}/commande.html?ref=${encodeURIComponent(ref)}`;
export const ESSAIS_ENVOI = 3;

/** La lettre de la commande, telle qu'elle est envoyée ou téléchargée. */
export function lettreDe(cmd, ui = cmd.langue) {
  return rediger(PAR_ID[cmd.type], cmd.donnees, cmd.donnees.date,
    { langue: cmd.langue_lettre, ui, parEmail: cmd.envoi === "email" });
}

/** Option « envoi par e-mail » : la lettre part chez l'entreprise, puis la preuve chez le client. */
async function envoyerParEmail(ref, cmd, site, store) {
  const modele = PAR_ID[cmd.type];
  const lettre = lettreDe(cmd);
  const pdf = await lettreEnPdf(lettre, modele.titre);
  const nomFichier = `lettre-${modele.id}.pdf`;
  if (!cmd.envoye_le) {
    const r = await envoyerAEntreprise({ ref, lettre, pdf, nomFichier, emailClient: cmd.email, emailDest: cmd.email_dest })
      .catch((e) => (console.error(e), { ok: false }));
    if (!r.ok) {
      // après plusieurs échecs, on n'insiste plus : le client télécharge sa lettre et reçoit le lien
      cmd.envoi_essais = (cmd.envoi_essais || 0) + 1;
      if (cmd.envoi_essais >= ESSAIS_ENVOI) cmd.envoi_echec = new Date().toISOString();
      await store.setJSON(ref, cmd);
      return;
    }
    cmd.envoye_le = new Date().toISOString();
    cmd.envoi_id = r.id;
    await store.setJSON(ref, cmd);
  }
  const ok = await envoyerPreuve({
    ref, langue: cmd.langue || "fr", emailClient: cmd.email, emailDest: cmd.email_dest,
    organisme: cmd.donnees.organisme, produit: t(cmd.langue || "fr", modele.titre),
    envoyeLe: cmd.envoye_le, idEnvoi: cmd.envoi_id, pdf, nomFichier, urlCommande: urlCommande(site, ref, cmd),
    urlRappel: cmd.rappel_programme ? urlAnnulerRappel(site, ref) : "",
  }).catch((e) => (console.error(e), false));
  if (ok) {
    cmd.email_envoye = new Date().toISOString();
    await store.setJSON(ref, cmd);
  }
}
