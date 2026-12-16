// Webhook Stripe : à chaque paiement réussi, envoie le résultat du test par e-mail (via Resend).
// Variables d'environnement Netlify :
//   STRIPE_WEBHOOK_SECRET  whsec_...  (donné par Stripe quand on crée le webhook)
//   RESEND_API_KEY         re_...     (compte Resend)
//   EMAIL_FROM             ex. "Cortexa <resultats@votre-domaine.fr>" (domaine vérifié dans Resend)
//   SITE_URL               ex. "https://votre-site.netlify.app"
import { createHmac, timingSafeEqual } from "node:crypto";

function validSignature(body, header, secret) {
  const parts = Object.fromEntries((header || "").split(",").map((p) => p.split("=")));
  const sigs = (header || "").split(",").filter((p) => p.startsWith("v1=")).map((p) => p.slice(3));
  const t = Number(parts.t);
  if (!t || Math.abs(Date.now() / 1000 - t) > 300) return false;
  const expected = Buffer.from(createHmac("sha256", secret).update(`${t}.${body}`).digest("hex"));
  return sigs.some((s) => s.length === expected.length && timingSafeEqual(Buffer.from(s), expected));
}

// client_reference_id = "<uuid>__<qi>_<percentile>_<m>-<mn>_<s>-<sn>_<l>-<ln>"
function parseRef(ref) {
  const m = /^[0-9a-f-]{36}__(\d{2,3})_(\d{1,3})_(\d+)-(\d+)_(\d+)-(\d+)_(\d+)-(\d+)$/.exec(ref || "");
  if (!m) return null;
  const n = m.slice(1).map(Number);
  return { iq: n[0], pct: n[1], cats: [["Matrices", n[2], n[3]], ["Suites logiques", n[4], n[5]], ["Logique verbale", n[6], n[7]]] };
}

function verdict(iq) {
  return iq >= 130 ? "Résultat exceptionnel !" : iq >= 115 ? "Très bon raisonnement." : iq >= 85 ? "Dans la moyenne." : "Avec un peu d'entraînement, vous progresserez vite.";
}

function emailHtml({ iq, pct, cats }, site) {
  const rows = cats.map(([name, ok, n]) => `
    <tr><td style="padding:6px 0;font-weight:600;width:140px">${name}</td>
      <td style="padding:6px 8px"><div style="background:#e4e2ef;border-radius:99px;height:10px">
        <div style="background:#8b5cf6;border-radius:99px;height:10px;width:${Math.round((ok / n) * 100)}%"></div></div></td>
      <td style="padding:6px 0;text-align:right;width:40px">${ok}/${n}</td></tr>`).join("");
  return `<!DOCTYPE html><html><body style="margin:0;background:#f6f5fb;font-family:Arial,Helvetica,sans-serif;color:#1c1b29">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:32px 16px">
  <table role="presentation" width="100%" style="max-width:520px;background:#fff;border-radius:16px;padding:32px" cellpadding="0" cellspacing="0">
    <tr><td style="font-size:20px;font-weight:800"><span style="color:#5b3df5">◆</span> Cortexa</td></tr>
    <tr><td style="padding-top:24px;text-align:center;color:#5b3df5;font-size:13px;font-weight:700;letter-spacing:1px">VOTRE RÉSULTAT</td></tr>
    <tr><td style="text-align:center;font-size:72px;font-weight:900;color:#5b3df5;line-height:1.1">${iq}</td></tr>
    <tr><td style="text-align:center;color:#6b6a7d;font-weight:600">QI estimé</td></tr>
    <tr><td style="text-align:center;padding:16px 0;font-size:16px">Vous faites mieux que <b>${pct} %</b> de la population. ${verdict(iq)}</td></tr>
    <tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:14px">${rows}</table></td></tr>
    <tr><td style="padding-top:24px;text-align:center">
      <a href="${site}/?ref=invite" style="background:#5b3df5;color:#fff;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:12px;display:inline-block">Défier un ami</a></td></tr>
    <tr><td style="padding-top:24px;font-size:12px;color:#6b6a7d;text-align:center">
      Score indicatif, à visée de divertissement : il ne remplace pas une évaluation par un·e psychologue.<br>
      Paiement unique de 1 €, sans abonnement. Vous ne serez plus débité·e.</td></tr>
  </table></td></tr></table></body></html>`;
}

export default async (req) => {
  if (req.method !== "POST") return new Response("Method not allowed", { status: 405 });
  const body = await req.text();
  if (!validSignature(body, req.headers.get("stripe-signature"), process.env.STRIPE_WEBHOOK_SECRET)) {
    return new Response("Bad signature", { status: 400 });
  }
  const event = JSON.parse(body);
  if (event.type !== "checkout.session.completed") return new Response("ignored");

  const s = event.data.object;
  const to = s.customer_details?.email;
  const result = parseRef(s.client_reference_id);
  if (s.payment_status !== "paid" || !to || !result) return new Response("nothing to send");

  const site = (process.env.SITE_URL || "").replace(/\/$/, "");
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${process.env.RESEND_API_KEY}`,
      "Content-Type": "application/json",
      "Idempotency-Key": s.id, // Stripe peut renvoyer l'événement : un seul e-mail par paiement
    },
    body: JSON.stringify({
      from: process.env.EMAIL_FROM,
      to: [to],
      subject: `Votre résultat au test de QI : ${result.iq}`,
      html: emailHtml(result, site),
      text: `Votre QI estimé : ${result.iq}. Vous faites mieux que ${result.pct} % de la population.\n` +
        result.cats.map(([n, ok, t]) => `${n} : ${ok}/${t}`).join("\n"),
    }),
  });
  // Une erreur 500 fait réessayer Stripe automatiquement.
  if (!r.ok) return new Response(`Email error: ${await r.text()}`, { status: 500 });
  return new Response("sent");
};
