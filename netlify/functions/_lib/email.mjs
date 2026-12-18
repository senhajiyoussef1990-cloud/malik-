// Envoi de l'e-mail de livraison via Resend (optionnel : sans clé, le client télécharge depuis la page de commande).
import { t } from "./base.mjs";

export const emailActif = () => Boolean(process.env.RESEND_API_KEY && process.env.EMAIL_FROM);

const echapper = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

export async function envoyerLivraison({ email, produit, urlCommande, langue = "fr" }) {
  if (!emailActif()) return false;
  const T = (x, v) => echapper(t(langue, x, v));
  const html = `
  <div style="font-family:Arial,sans-serif;max-width:520px;margin:auto;color:#1d2939">
    <h2 style="font-family:Georgia,serif">${T("Votre lettre est prête")}</h2>
    <p>${T("Merci ! Votre lettre « {produit} » est prête à être téléchargée, imprimée, signée et envoyée en recommandé.", { produit })}</p>
    <p style="text-align:center;margin:28px 0">
      <a href="${urlCommande}" style="background:#2b4c7e;color:#fff;padding:12px 22px;border-radius:10px;text-decoration:none;font-weight:bold">
        ${T("Télécharger ma lettre (PDF)")}</a></p>
    <p style="font-size:13px;color:#475467">${T("Le lien reste valable 30 jours. Passé ce délai, vos informations personnelles sont effacées de nos serveurs : pensez à enregistrer votre PDF.")}</p>
  </div>`;
  const rep = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: process.env.EMAIL_FROM,
      to: [email],
      subject: t(langue, "Votre lettre est prête : {produit}", { produit }),
      html,
    }),
  });
  if (!rep.ok) console.error("Resend", rep.status, await rep.text().catch(() => ""));
  return rep.ok;
}
