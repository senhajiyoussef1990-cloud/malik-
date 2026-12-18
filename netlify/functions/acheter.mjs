// POST /api/acheter  {type, donnees, email, accord, langue, langue_lettre, envoi?, email_dest?, mandat?, rappel?}
//   ->  {url} de la page de paiement SumUp
// envoi = "email" : StopContract envoie aussi la lettre à l'entreprise (email_dest), au nom du client (mandat).
import { randomUUID } from "node:crypto";
import { json, urlSite } from "./_lib/commandes.mjs";
import { emailActif } from "./_lib/email.mjs";
import { aujourdhuiParis, langueLettre, langueUi, PAR_ID, PRIX_ENVOI_EMAIL, PRIX_LETTRE, t, valider } from "./_lib/modeles.mjs";
import { commandes } from "./_lib/stockage.mjs";
import { creerPaiement } from "./_lib/sumup.mjs";

const EMAIL_OK = /^[^\s@]{1,64}@[^\s@]{1,255}\.[^\s@]{2,}$/;

export default async (req) => {
  if (req.method !== "POST") return json({ erreur: "Méthode non autorisée" }, 405);
  const d = await req.json().catch(() => null);
  const ui = langueUi(d?.langue);
  const modele = PAR_ID[d?.type];
  if (!modele) return json({ erreur: t(ui, "Type de lettre inconnu") }, 400);
  const email = String(d?.email || "").trim().toLowerCase();
  if (!EMAIL_OK.test(email) || email.length > 254) return json({ erreur: t(ui, "Adresse e-mail invalide") }, 400);
  if (d?.accord !== true) {
    return json({ erreur: t(ui, "Merci d'accepter les conditions de vente et la fourniture immédiate de la lettre.") }, 400);
  }
  const parEmail = d.envoi === "email";
  const emailDest = String(d.email_dest || "").trim().toLowerCase();
  if (parEmail) {
    if (!modele.email) return json({ erreur: t(ui, "Pour cette lettre, la loi exige un envoi recommandé : l'envoi par e-mail n'est pas proposé.") }, 400);
    if (!emailActif()) return json({ erreur: t(ui, "L'envoi par e-mail est momentanément indisponible. Vous pouvez télécharger la lettre.") }, 503);
    if (!EMAIL_OK.test(emailDest) || emailDest.length > 254) return json({ erreur: t(ui, "Adresse e-mail de l'entreprise invalide") }, 400);
    if (d.mandat !== true) return json({ erreur: t(ui, "Merci d'autoriser l'envoi de la lettre en votre nom.") }, 400);
  }
  const montant = parEmail ? PRIX_ENVOI_EMAIL : PRIX_LETTRE;
  const { donnees, erreurs } = valider(modele, d.donnees || {}, ui);
  if (erreurs.length) return json({ erreur: t(ui, "Formulaire incomplet : {liste}", { liste: erreurs.join(", ") }), erreurs }, 400);
  const lettre = langueLettre(modele, d.langue_lettre);
  donnees.date ||= aujourdhuiParis(); // fige la date de la lettre au jour de l'achat

  const ref = randomUUID();
  const site = urlSite(req);
  try {
    const p = await creerPaiement({
      reference: ref,
      montant,
      description: `Lettre — ${modele.court}${parEmail ? " + envoi par e-mail" : ""}`,
      urlRetour: `${site}/${modele.pays}-${ui}/commande.html?ref=${ref}`,
      urlNotification: `${site}/api/sumup-webhook`,
    });
    await commandes().setJSON(ref, {
      ref, type: modele.id, donnees, email, langue: ui, langue_lettre: lettre, montant, checkout_id: p.id,
      ...(parEmail ? { envoi: "email", email_dest: emailDest, mandat_envoi: new Date().toISOString() } : { envoi: "pdf" }),
      ...(d.rappel === true ? { rappel: true } : {}),
      statut: "en_attente", cree: new Date().toISOString(),
      accord_cgv_et_renonciation: new Date().toISOString(), telechargements: 0,
    });
    return json({ url: p.url });
  } catch (e) {
    console.error("acheter", e);
    return json({ erreur: t(ui, "Le paiement est momentanément indisponible. Réessayez dans quelques minutes.") }, 502);
  }
};

export const config = { path: "/api/acheter" };
