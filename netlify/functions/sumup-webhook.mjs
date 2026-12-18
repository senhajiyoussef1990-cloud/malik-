// POST /api/sumup-webhook  — SumUp prévient qu'un paiement a changé d'état.
// Le message n'est pas signé : on ne le croit pas, on relit le paiement chez SumUp.
import { json, urlSite, verifierEtLivrer } from "./_lib/commandes.mjs";
import { lirePaiement } from "./_lib/sumup.mjs";

export default async (req) => {
  if (req.method !== "POST") return json({}, 405);
  const d = await req.json().catch(() => ({}));
  if (d?.event_type !== "CHECKOUT_STATUS_CHANGED" || typeof d.id !== "string" || d.id.length > 100) {
    return new Response(null, { status: 204 });
  }
  try {
    const paiement = await lirePaiement(d.id);
    const ref = paiement?.checkout_reference;
    if (ref && /^[0-9a-f-]{36}$/.test(ref)) await verifierEtLivrer(ref, urlSite(req));
    return new Response(null, { status: 204 });
  } catch (e) {
    console.error("webhook", e);
    return new Response(null, { status: 500 }); // SumUp réessaiera (1 min, 5 min, 20 min, 2 h)
  }
};

export const config = { path: "/api/sumup-webhook" };
