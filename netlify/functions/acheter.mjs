// POST /api/acheter  {produit, email, accord}  ->  {url} de la page de paiement SumUp
import { randomUUID } from "node:crypto";
import { CATALOGUE } from "./_lib/catalogue.mjs";
import { json, urlSite } from "./_lib/commandes.mjs";
import { commandes } from "./_lib/stockage.mjs";
import { creerPaiement } from "./_lib/sumup.mjs";

const EMAIL_OK = /^[^\s@]{1,64}@[^\s@]{1,255}\.[^\s@]{2,}$/;

export default async (req) => {
  if (req.method !== "POST") return json({ erreur: "Méthode non autorisée" }, 405);
  let d;
  try { d = await req.json(); } catch { return json({ erreur: "Requête invalide" }, 400); }
  const produit = CATALOGUE[d?.produit];
  const email = String(d?.email || "").trim().toLowerCase();
  if (!produit) return json({ erreur: "Produit inconnu" }, 400);
  if (!EMAIL_OK.test(email) || email.length > 254) return json({ erreur: "Adresse e-mail invalide" }, 400);
  if (d?.accord !== true) {
    return json({ erreur: "Merci d'accepter les conditions de vente et la livraison immédiate du fichier." }, 400);
  }

  const ref = randomUUID();
  const site = urlSite(req);
  try {
    const p = await creerPaiement({
      reference: ref,
      montant: produit.prix,
      description: `Plume & Planning — ${produit.nom}`,
      urlRetour: `${site}/commande.html?ref=${ref}`,
      urlNotification: `${site}/api/sumup-webhook`,
    });
    await commandes().setJSON(ref, {
      ref, produit: d.produit, email, montant: produit.prix, checkout_id: p.id,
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
