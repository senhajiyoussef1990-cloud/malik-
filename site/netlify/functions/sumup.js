// Paiement SumUp (0,99 €) + envoi du résultat par e-mail.
// Variables d'environnement Netlify :
//   SUMUP_API_KEY        sk_live_... (SumUp → Développeurs → Clés API)
//   SUMUP_MERCHANT_CODE  ex. "MXXXXXXX" (code marchand, visible dans le profil SumUp)
//   SITE_URL             ex. "https://monqitest.com"
//   RESEND_API_KEY, EMAIL_FROM  (voir lib/email.js)
//
// Appels :
//   POST {action:"create", ref, email}  → crée le paiement, renvoie {id}
//   POST {action:"confirm", id}         → vérifie auprès de SumUp, envoie l'e-mail, renvoie {paid, ref, email}
//   POST {event_type, id}               → notification envoyée par SumUp (même traitement que confirm)
import { parseRef, sendResultEmail, BRAIN_SLUG } from "../../lib/email.js";
import { noter } from "../../lib/stats.mjs";

const API = "https://api.sumup.com/v0.1/checkouts";
const PRICE = 0.99;
const SEP = " – ";
const auth = () => ({ Authorization: `Bearer ${process.env.SUMUP_API_KEY}`, "Content-Type": "application/json" });
const json = (data, status = 200) => Response.json(data, { status });

async function create({ ref, email }) {
  const result = parseRef(ref);
  if (!result) return json({ error: "référence invalide" }, 400);
  const brain = result.kind === "brain";
  if (!/^[^\s@]{1,64}@[^\s@]{1,190}\.[a-z]{2,}$/i.test(email || "")) return json({ error: "e-mail invalide" }, 400);
  const site = (process.env.SITE_URL || "").replace(/\/$/, "");
  const r = await fetch(API, {
    method: "POST",
    headers: auth(),
    body: JSON.stringify({
      checkout_reference: ref,
      amount: PRICE,
      currency: "EUR",
      merchant_code: process.env.SUMUP_MERCHANT_CODE,
      description: `${brain ? "Âge cérébral" : "Test de QI"}${SEP}${email}`, // l'e-mail est gardé dans le paiement lui-même
      return_url: `${site}/.netlify/functions/sumup`, // SumUp y signale chaque changement de statut
      redirect_url: brain ? `${site}/${result.lang}/${BRAIN_SLUG[result.lang]}/?paiement=retour` : `${site}/?paiement=retour`, // retour du client après Bancontact ou la validation 3D Secure
    }),
  });
  const data = await r.json();
  if (!r.ok) return json({ error: data.message || "création impossible" }, 502);
  return json({ id: data.id });
}

async function confirm(id) {
  if (!/^[0-9a-f-]{36}$/i.test(id || "")) return json({ paid: false }, 400);
  const r = await fetch(`${API}/${id}`, { headers: auth() });
  if (!r.ok) return json({ paid: false }, 404);
  const c = await r.json();
  const paid = c.status === "PAID" && c.currency === "EUR" && Number(c.amount) >= PRICE &&
    c.merchant_code === process.env.SUMUP_MERCHANT_CODE;
  const email = (c.description || "").split(SEP).pop();
  if (!paid) return json({ paid: false });
  // compté une seule fois par paiement, même si le client et SumUp confirment tous les deux
  try { await noter("paiement", parseRef(c.checkout_reference)?.kind === "brain" ? "/age-cerebral" : "/qi", "", `paiement-${c.id}`); } catch { /* sans effet sur le paiement */ }
  const sent = await sendResultEmail({ to: email, ref: c.checkout_reference, idempotencyKey: `sumup-${c.id}` });
  // En cas d'échec d'envoi, on renvoie 500 pour que SumUp réessaie sa notification.
  return json({ paid: true, ref: c.checkout_reference, email, emailSent: sent.ok }, sent.ok ? 200 : 500);
}

export default async (req) => {
  if (req.method !== "POST") return json({ error: "POST uniquement" }, 405);
  let body;
  try { body = await req.json(); } catch { return json({ error: "JSON invalide" }, 400); }
  if (body.action === "create") return create(body);
  return confirm(body.id); // action "confirm" ou notification SumUp
};
