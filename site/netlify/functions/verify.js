// Vérifie auprès de Stripe qu'une session de paiement a bien été payée.
// Variable d'environnement à définir dans Netlify : STRIPE_SECRET_KEY (sk_live_... ou sk_test_...).
export default async (req) => {
  const sid = new URL(req.url).searchParams.get("session_id") || "";
  if (!/^cs_[A-Za-z0-9_]+$/.test(sid)) return Response.json({ paid: false }, { status: 400 });
  const r = await fetch(`https://api.stripe.com/v1/checkout/sessions/${sid}`, {
    headers: { Authorization: `Bearer ${process.env.STRIPE_SECRET_KEY}` },
  });
  if (!r.ok) return Response.json({ paid: false }, { status: 404 });
  const s = await r.json();
  return Response.json({
    paid: s.payment_status === "paid",
    ref: s.client_reference_id,
    email: s.customer_details?.email || null,
  });
};
