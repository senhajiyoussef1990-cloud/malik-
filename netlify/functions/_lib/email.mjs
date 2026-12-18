// E-mails envoyés via Resend :
// - au client : le lien de téléchargement, ou la preuve d'envoi (option « envoi par e-mail ») ;
// - à l'entreprise : la lettre du client, en son nom (option « envoi par e-mail »).
// Sans RESEND_API_KEY ni EMAIL_FROM, rien n'est envoyé et l'option d'envoi par e-mail est refusée.
import { MARQUE, t } from "./base.mjs";

const API = "https://api.resend.com/emails";
export const emailActif = () => Boolean(process.env.RESEND_API_KEY && process.env.EMAIL_FROM);

const echapper = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const enBase64 = (octets) => Buffer.from(octets).toString("base64");
const STYLE = "font-family:Arial,sans-serif;max-width:560px;margin:auto;color:#141414;line-height:1.5";

/**
 * Envoie un e-mail. `cle` évite les doublons : Resend n'envoie qu'une fois le même message
 * pendant 24 h, même si le webhook et la page de commande le demandent en même temps.
 * Renvoie { ok, id }.
 */
async function envoyer(message, cle) {
  if (!emailActif()) return { ok: false };
  const rep = await fetch(API, {
    method: "POST",
    headers: {
      Authorization: `Bearer ${process.env.RESEND_API_KEY}`,
      "Content-Type": "application/json",
      ...(cle ? { "Idempotency-Key": cle } : {}),
    },
    body: JSON.stringify({ from: process.env.EMAIL_FROM, ...message }),
  });
  const corps = await rep.json().catch(() => ({}));
  if (!rep.ok) console.error("Resend", rep.status, JSON.stringify(corps));
  return { ok: rep.ok, id: corps.id || null };
}

/** Date et heure lisibles, heure de Bruxelles (même fuseau qu'à Paris et Amsterdam). */
export function dateHeure(iso, langue = "fr") {
  const loc = { fr: "fr-BE", nl: "nl-BE", en: "en-GB" }[langue] || "fr-BE";
  return new Intl.DateTimeFormat(loc, { dateStyle: "long", timeStyle: "short", timeZone: "Europe/Brussels" }).format(new Date(iso));
}

// ------------------------------------------------------------------ lettre à télécharger

export async function envoyerLivraison({ email, produit, urlCommande, langue = "fr", ref, urlRappel = "" }) {
  const T = (x, v) => echapper(t(langue, x, v));
  const html = `
  <div style="${STYLE}">
    <h2 style="font-family:Georgia,serif">${T("Votre lettre est prête")}</h2>
    <p>${T("Merci ! Votre lettre « {produit} » est prête à être téléchargée, imprimée, signée et envoyée en recommandé.", { produit })}</p>
    <p style="text-align:center;margin:28px 0">
      <a href="${urlCommande}" style="background:#d1281f;color:#fff;padding:12px 22px;border-radius:6px;text-decoration:none;font-weight:bold">
        ${T("Télécharger ma lettre (PDF)")}</a></p>
    <p style="font-size:13px;color:#475467">${T("Le lien reste valable 30 jours. Passé ce délai, vos informations personnelles sont effacées de nos serveurs : pensez à enregistrer votre PDF.")}</p>${mentionRappel(langue, urlRappel)}
  </div>`;
  const r = await envoyer({
    to: [email],
    subject: t(langue, "Votre lettre est prête : {produit}", { produit }),
    html,
  }, ref && `${ref}-livraison`);
  return r.ok;
}

// ------------------------------------------------------------------ option « envoi par e-mail »

/** Le texte de la lettre, en HTML, repris dans le corps de l'e-mail envoyé à l'entreprise. */
function lettreEnHtml(l) {
  const lignes = (tab) => tab.map(echapper).join("<br>");
  return `
    <div style="border:1px solid #d0d5dd;border-radius:8px;padding:20px;margin:18px 0;font-size:14px">
      <p>${lignes(l.expediteur)}</p>
      <p style="text-align:right">${lignes(l.destinataire)}</p>
      <p style="text-align:right">${echapper(l.lieuDate)}</p>
      <p><b>${echapper(l.libelles?.objet || "Objet :")} ${echapper(l.objet)}</b>${l.references.length ? "<br>" + lignes(l.references) : ""}</p>
      <p>${echapper(l.salutation)}</p>
      ${l.paragraphes.map((p) => `<p>${echapper(p.t).replace(/\n/g, "<br>")}</p>`).join("")}
      <p>${echapper(l.formule)}</p>
      <p><b>${echapper(l.signature)}</b></p>
      ${l.pj.length ? `<p style="font-size:13px">${echapper(l.libelles?.pj || "")} ${l.pj.map(echapper).join(" ; ")}</p>` : ""}
    </div>`;
}

/**
 * Envoie la lettre à l'entreprise, au nom du client. L'e-mail part de l'adresse du site ;
 * « Répondre » écrit directement au client (Reply-To). Renvoie { ok, id }.
 */
export async function envoyerAEntreprise({ ref, lettre, pdf, nomFichier, emailClient, emailDest }) {
  const lg = lettre.langue; // la langue de la lettre (fr ou nl), pas celle du site
  const T = (x, v) => echapper(t(lg, x, v));
  const nom = lettre.signature;
  const html = `
  <div style="${STYLE}">
    <p>${T("Madame, Monsieur,")}</p>
    <p>${T("Ce message vous est transmis par {marque} au nom et à la demande de {nom}, auteur du courrier ci-dessous, également joint en PDF.", { marque: MARQUE, nom })}</p>
    <p>${T("Pour répondre à {nom}, utilisez simplement « Répondre » : votre réponse lui parviendra directement à l'adresse {email}. Merci de lui accuser réception de ce courrier.", { nom, email: emailClient })}</p>
    ${lettreEnHtml(lettre)}
    <p style="font-size:12px;color:#667085">${T("{marque} est un service de rédaction et d'envoi de lettres. Il n'est pas partie au contrat et ne reçoit pas les réponses.", { marque: MARQUE })}</p>
  </div>`;
  return envoyer({
    to: [emailDest],
    reply_to: emailClient,
    subject: `${lettre.objet} — ${nom}`.slice(0, 250),
    html,
    attachments: [{ filename: nomFichier, content: enBase64(pdf) }],
  }, `${ref}-entreprise`);
}

/** Envoie au client la preuve d'envoi, avec la lettre envoyée en PDF. */
export async function envoyerPreuve({ ref, langue, emailClient, emailDest, organisme, produit, envoyeLe, idEnvoi, pdf, nomFichier, urlCommande, urlRappel = "" }) {
  const T = (x, v) => echapper(t(langue, x, v));
  const ligne = (k, v) => `<tr><td style="padding:6px 12px 6px 0;color:#475467;vertical-align:top">${k}</td><td style="padding:6px 0"><b>${echapper(v)}</b></td></tr>`;
  const html = `
  <div style="${STYLE}">
    <h2 style="font-family:Georgia,serif">${T("Votre lettre a été envoyée")}</h2>
    <p>${T("Votre lettre « {produit} » a été envoyée par e-mail en votre nom. Voici votre preuve d'envoi :", { produit })}</p>
    <table style="font-size:14px;border-collapse:collapse;margin:12px 0">
      ${ligne(T("Destinataire"), `${organisme} <${emailDest}>`)}
      ${ligne(T("Envoyée le"), dateHeure(envoyeLe, langue))}
      ${ligne(T("Numéro d'envoi"), idEnvoi || "—")}
      ${ligne(T("Référence de commande"), ref)}
    </table>
    <p>${T("La lettre envoyée est jointe à ce message (PDF). Si l'entreprise répond, sa réponse arrivera directement dans votre boîte e-mail.")}</p>
    <p style="text-align:center;margin:24px 0">
      <a href="${urlCommande}" style="background:#d1281f;color:#fff;padding:12px 22px;border-radius:6px;text-decoration:none;font-weight:bold">
        ${T("Voir la confirmation de remise")}</a></p>
    <p style="font-size:13px;color:#475467">${T("Conservez cet e-mail : c'est votre preuve d'envoi. Sans réponse de l'entreprise après 15 jours, relancez-la ou envoyez la même lettre en recommandé.")}</p>${mentionRappel(langue, urlRappel)}
  </div>`;
  const r = await envoyer({
    to: [emailClient],
    subject: t(langue, "Preuve d'envoi : {produit}", { produit }),
    html,
    attachments: [{ filename: nomFichier, content: enBase64(pdf) }],
  }, `${ref}-preuve`);
  return r.ok;
}

/**
 * Où en est un e-mail envoyé : "remis" (accepté par le serveur du destinataire),
 * "refuse" (adresse inexistante ou refus), "en_cours", ou null si on ne sait pas.
 */
export async function etatEnvoi(id) {
  if (!emailActif() || !id) return null;
  const rep = await fetch(`${API}/${encodeURIComponent(id)}`, {
    headers: { Authorization: `Bearer ${process.env.RESEND_API_KEY}` },
  }).catch(() => null);
  if (!rep?.ok) return null;
  const { last_event: e } = await rep.json().catch(() => ({}));
  if (["delivered", "opened", "clicked", "complained"].includes(e)) return "remis";
  if (["bounced", "failed"].includes(e)) return "refuse";
  return e ? "en_cours" : null;
}

// ------------------------------------------------------------------ rappel (un seul e-mail, avec l'accord du client)

function mentionRappel(langue, url) {
  if (!url) return "";
  return `<p style="font-size:13px;color:#475467">${echapper(t(langue, "Comme demandé, nous vous enverrons un seul e-mail de rappel dans 11 mois pour vérifier vos contrats."))}
    <a href="${url}" style="color:#475467">${echapper(t(langue, "Annuler le rappel"))}</a></p>`;
}

/** Le rappel, 11 mois après l'achat. Un seul e-mail : l'adresse est effacée juste après. */
export async function envoyerRappel({ id, email, langue = "fr", urlSite }) {
  const T = (x, v) => echapper(t(langue, x, v));
  const html = `
  <div style="${STYLE}">
    <h2 style="font-family:Georgia,serif">${T("Vos contrats se renouvellent bientôt ?")}</h2>
    <p>${T("Il y a 11 mois, vous avez préparé une lettre avec StopContract et vous nous avez demandé ce rappel.")}</p>
    <p>${T("Beaucoup d'abonnements et d'assurances se renouvellent automatiquement chaque année. C'est le bon moment pour vérifier les vôtres et, si vous voulez en changer, envoyer votre lettre à temps.")}</p>
    <p style="text-align:center;margin:28px 0">
      <a href="${urlSite}" style="background:#d1281f;color:#fff;padding:12px 22px;border-radius:6px;text-decoration:none;font-weight:bold">
        ${T("Préparer une lettre")}</a></p>
    <p style="font-size:13px;color:#475467">${T("C'est le seul rappel que vous recevrez : votre adresse e-mail est maintenant effacée de nos serveurs.")}</p>
  </div>`;
  const r = await envoyer({ to: [email], subject: t(langue, "Rappel : vérifiez vos contrats avant leur renouvellement"), html }, `${id}-rappel`);
  return r.ok;
}
