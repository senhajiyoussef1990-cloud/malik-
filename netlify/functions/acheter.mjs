// POST /api/acheter  {type, donnees, email, accord}  ->  {url} de la page de paiement SumUp
import { randomUUID } from "node:crypto";
import { json, urlSite } from "./_lib/commandes.mjs";
import { aujourdhuiParis, PAR_ID, PRIX_LETTRE, valider } from "./_lib/modeles.mjs";
import { commandes } from "./_lib/stockage.mjs";
import { creerPaiement } from "./_lib/sumup.mjs";

const EMAIL_OK = /^[^\s@]{1,64}@[^\s@]{1,255}\.[^\s@]{2,}$/;

export default async (req) => {
  if (req.method !== "POST") return json({ erreur: "Méthode non autorisée" }, 405);
  const d = await req.json().catch(() => null);
  const modele = PAR_ID[d?.type];
  if (!modele) return json({ erreur: "Type de lettre inconnu" }, 400);
  const email = String(d?.email || "").trim().toLowerCase();
  if (!EMAIL_OK.test(email) || email.length > 254) return json({ erreur: "Adresse e-mail invalide" }, 400);
  if (d?.accord !== true) {
    return json({ erreur: "Merci d'accepter les conditions de vente et la fourniture immédiate de la lettre." }, 400);
  }
  const { donnees, erreurs } = valider(modele, d.donnees || {});
  if (erreurs.length) return json({ erreur: "Formulaire incomplet : " + erreurs.join(", "), erreurs }, 400);
  donnees.date ||= aujourdhuiParis(); // fige la date de la lettre au jour de l'achat

  const ref = randomUUID();
  const site = urlSite(req);
  try {
    const p = await creerPaiement({
      reference: ref,
      montant: PRIX_LETTRE,
      description: `Lettre — ${modele.court}`,
      urlRetour: `${site}/commande.html?ref=${ref}`,
      urlNotification: `${site}/api/sumup-webhook`,
    });
    await commandes().setJSON(ref, {
      ref, type: modele.id, donnees, email, montant: PRIX_LETTRE, checkout_id: p.id,
      statut: "en_attente", cree: new Date().toISOString(),
      accord_cgv_et_renonciation: new Date().toISOString(), telechargements: 0,
    });
    return json({ url: p.url });
  } catch (e) {
    console.error("acheter", e);
    return json({ erreur: "Le paiement est momentanément indisponible. Réessayez dans quelques minutes." }, 502);
  }
};

export const config = { path: "/api/acheter" };
