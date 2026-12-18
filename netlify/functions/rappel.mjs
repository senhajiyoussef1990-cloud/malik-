// GET  /api/rappel?ref=…  ->  page qui propose d'annuler le rappel (un bouton, pour que les
//                             robots qui ouvrent les liens des e-mails n'annulent rien)
// POST /api/rappel  (ref)  ->  rappel annulé, adresse e-mail effacée
import { t } from "./_lib/modeles.mjs";
import { annulerRappel, lireRappel } from "./_lib/rappels.mjs";

const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const REF = /^[0-9a-f-]{36}$/;

function page(langue, titre, corps) {
  return new Response(`<!DOCTYPE html><html lang="${langue}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>${esc(titre)} — StopContract</title><link rel="stylesheet" href="/assets/style.css"></head>
<body><header class="entete"><div class="conteneur"><a class="logo" href="/"><span class="logo-stop">Stop</span>Contract</a></div></header>
<main><section class="section"><div class="etroit"><h1>${esc(titre)}</h1>${corps}</div></section></main></body></html>`, {
    headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store", "Referrer-Policy": "no-referrer" },
  });
}

export default async (req) => {
  let ref = new URL(req.url).searchParams.get("ref") || "";
  if (req.method === "POST") ref = new URLSearchParams(await req.text()).get("ref") || "";
  const r = REF.test(ref) ? await lireRappel(ref) : null;
  if (!r) { // déjà envoyé, déjà annulé ou lien inconnu : on répond dans les trois langues
    const titre = ["fr", "nl", "en"].map((l) => t(l, "Rappel annulé")).join(" · ");
    return page("fr", titre, `<p>${["fr", "nl", "en"].map((l) => esc(t(l, "Aucun rappel n'est prévu."))).join(" · ")}</p>`);
  }
  const T = (s) => t(r.langue, s);
  if (req.method === "POST") {
    await annulerRappel(ref);
    return page(r.langue, T("Rappel annulé"), `<p>${esc(T("Vous ne recevrez pas de rappel. Votre adresse e-mail a été effacée."))}</p>`);
  }
  return page(r.langue, T("Annuler le rappel"), `<p>${esc(T("Vous avez demandé un e-mail de rappel dans 11 mois pour vérifier vos contrats. Voulez-vous l'annuler ?"))}</p>
<form method="post"><input type="hidden" name="ref" value="${esc(ref)}"><button class="btn" type="submit">${esc(T("Annuler le rappel"))}</button></form>`);
};

export const config = { path: "/api/rappel" };
