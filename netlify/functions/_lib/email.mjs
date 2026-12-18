// Envoi de l'e-mail de livraison via Resend (optionnel : sans clé, le client télécharge depuis la page de commande).
export const emailActif = () => Boolean(process.env.RESEND_API_KEY && process.env.EMAIL_FROM);

const echapper = (s) => String(s).replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

export async function envoyerLivraison({ email, produit, urlCommande }) {
  if (!emailActif()) return false;
  const html = `
  <div style="font-family:Arial,sans-serif;max-width:520px;margin:auto;color:#2f3a36">
    <h2 style="font-family:Georgia,serif">Votre lettre est prête</h2>
    <p>Merci ! Votre lettre <b>${echapper(produit)}</b> est prête à être téléchargée, imprimée, signée
    et envoyée en recommandé avec avis de réception.</p>
    <p style="text-align:center;margin:28px 0">
      <a href="${urlCommande}" style="background:#c98b6b;color:#fff;padding:12px 22px;border-radius:999px;text-decoration:none;font-weight:bold">
        Télécharger ma lettre (PDF)</a></p>
    <p style="font-size:13px;color:#6b7671">Le lien reste valable 30 jours. Passé ce délai, vos informations
    personnelles sont effacées de nos serveurs : pensez à enregistrer votre PDF.</p>
  </div>`;
  const rep = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: process.env.EMAIL_FROM,
      to: [email],
      subject: `Votre lettre est prête : ${produit}`,
      html,
    }),
  });
  if (!rep.ok) console.error("Resend", rep.status, await rep.text().catch(() => ""));
  return rep.ok;
}
