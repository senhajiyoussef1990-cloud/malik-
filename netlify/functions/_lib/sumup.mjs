// Appels à l'API SumUp (paiement en ligne, « Hosted Checkout »).
const API = "https://api.sumup.com/v0.1";

function entetes() {
  const cle = process.env.SUMUP_API_KEY;
  if (!cle) throw new Error("SUMUP_API_KEY manquante (variables d'environnement Netlify)");
  return { Authorization: `Bearer ${cle}`, "Content-Type": "application/json" };
}

export async function creerPaiement({ reference, montant, description, urlRetour, urlNotification }) {
  const merchant = process.env.SUMUP_MERCHANT_CODE;
  if (!merchant) throw new Error("SUMUP_MERCHANT_CODE manquant (variables d'environnement Netlify)");
  const rep = await fetch(`${API}/checkouts`, {
    method: "POST",
    headers: entetes(),
    body: JSON.stringify({
      checkout_reference: reference,
      amount: montant,
      currency: "EUR",
      merchant_code: merchant,
      description,
      redirect_url: urlRetour,
      return_url: urlNotification,
      hosted_checkout: { enabled: true },
    }),
  });
  const corps = await rep.json().catch(() => ({}));
  if (!rep.ok || !corps.hosted_checkout_url) {
    const err = new Error(`SumUp ${rep.status} : ${corps.error_message || corps.message || JSON.stringify(corps)}`);
    err.statut = rep.status;
    throw err;
  }
  return { id: corps.id, url: corps.hosted_checkout_url };
}

export async function lirePaiement(id) {
  const rep = await fetch(`${API}/checkouts/${encodeURIComponent(id)}`, { headers: entetes() });
  if (!rep.ok) throw new Error(`SumUp ${rep.status} en lisant le paiement ${id}`);
  return rep.json();
}

// Un paiement n'est valide que s'il est PAID, en EUR, du bon montant et pour la bonne commande.
export function paiementValide(paiement, commande) {
  return paiement?.status === "PAID"
    && paiement.currency === "EUR"
    && Math.abs(Number(paiement.amount) - commande.montant) < 0.005
    && paiement.checkout_reference === commande.ref;
}
