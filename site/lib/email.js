// Envoi du résultat par e-mail via Gmail (utilisé par netlify/functions/sumup.js).
import nodemailer from "nodemailer";
import { getStore } from "@netlify/blobs";
// Textes de l'e-mail, par langue.
const M = {
  fr: {
    cats: ["Matrices", "Suites logiques", "Logique verbale"],
    verdict: ["Résultat exceptionnel !", "Très bon raisonnement.", "Dans la moyenne.", "Avec un peu d'entraînement, vous progresserez vite."],
    head: "VOTRE RÉSULTAT", iq: "QI estimé", better: (p) => `Vous faites mieux que <b>${p} %</b> de la population.`,
    betterText: (p) => `Vous faites mieux que ${p} % de la population.`,
    cta: "Défier un ami", subject: (iq) => `Votre résultat au test de QI : ${iq}`, textIq: "Votre QI estimé :",
    foot: "Score indicatif, à visée de divertissement : il ne remplace pas une évaluation par un·e psychologue.<br>Paiement unique de 1 €, sans abonnement. Vous ne serez plus débité·e.",
  },
  nl: {
    cats: ["Matrices", "Getallenreeksen", "Verbale logica"],
    verdict: ["Uitzonderlijk resultaat!", "Zeer goed redeneervermogen.", "Binnen het gemiddelde.", "Met wat oefening ga je snel vooruit."],
    head: "JE RESULTAAT", iq: "Geschat IQ", better: (p) => `Je doet het beter dan <b>${p} %</b> van de bevolking.`,
    betterText: (p) => `Je doet het beter dan ${p} % van de bevolking.`,
    cta: "Daag een vriend uit", subject: (iq) => `Je resultaat van de IQ-test: ${iq}`, textIq: "Je geschatte IQ:",
    foot: "Indicatieve score, bedoeld als ontspanning: dit vervangt geen evaluatie door een psycholoog.<br>Eenmalige betaling van 1 €, geen abonnement. Er wordt niets meer afgeschreven.",
  },
  en: {
    cats: ["Matrices", "Number series", "Verbal logic"],
    verdict: ["Outstanding result!", "Very good reasoning.", "Within the average range.", "With a little practice, you'll improve quickly."],
    head: "YOUR RESULT", iq: "Estimated IQ", better: (p) => `You did better than <b>${p}%</b> of the population.`,
    betterText: (p) => `You did better than ${p}% of the population.`,
    cta: "Challenge a friend", subject: (iq) => `Your IQ test result: ${iq}`, textIq: "Your estimated IQ:",
    foot: "Indicative score, for entertainment purposes: it does not replace an assessment by a psychologist.<br>One-time payment of €1, no subscription. You will not be charged again.",
  },
};

// Référence du test = "<uuid>__<qi>_<percentile>_<m>-<mn>_<s>-<sn>_<l>-<ln>[_<langue>]"
export function parseRef(ref) {
  const m = /^[0-9a-f-]{36}__(\d{2,3})_(\d{1,3})_(\d+)-(\d+)_(\d+)-(\d+)_(\d+)-(\d+)(?:_(fr|nl|en))?$/.exec(ref || "");
  if (!m) return null;
  const n = m.slice(1, 9).map(Number);
  const lang = m[9] || "fr";
  const names = M[lang].cats;
  return { lang, iq: n[0], pct: n[1], cats: [[names[0], n[2], n[3]], [names[1], n[4], n[5]], [names[2], n[6], n[7]]] };
}

const verdict = (iq, L) => L.verdict[iq >= 130 ? 0 : iq >= 115 ? 1 : iq >= 85 ? 2 : 3];

function emailHtml({ lang, iq, pct, cats }, site) {
  const L = M[lang];
  const rows = cats.map(([name, ok, n]) => `
    <tr><td style="padding:6px 0;font-weight:600;width:140px">${name}</td>
      <td style="padding:6px 8px"><div style="background:#e4e2ef;border-radius:99px;height:10px">
        <div style="background:#8b5cf6;border-radius:99px;height:10px;width:${Math.round((ok / n) * 100)}%"></div></div></td>
      <td style="padding:6px 0;text-align:right;width:40px">${ok}/${n}</td></tr>`).join("");
  return `<!DOCTYPE html><html lang="${lang}"><body style="margin:0;background:#f6f5fb;font-family:Arial,Helvetica,sans-serif;color:#1c1b29">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:32px 16px">
  <table role="presentation" width="100%" style="max-width:520px;background:#fff;border-radius:16px;padding:32px" cellpadding="0" cellspacing="0">
    <tr><td style="font-size:20px;font-weight:800"><span style="color:#5b3df5">◆</span> Mon<span style="color:#5b3df5">QI</span></td></tr>
    <tr><td style="padding-top:24px;text-align:center;color:#5b3df5;font-size:13px;font-weight:700;letter-spacing:1px">${L.head}</td></tr>
    <tr><td style="text-align:center;font-size:72px;font-weight:900;color:#5b3df5;line-height:1.1">${iq}</td></tr>
    <tr><td style="text-align:center;color:#6b6a7d;font-weight:600">${L.iq}</td></tr>
    <tr><td style="text-align:center;padding:16px 0;font-size:16px">${L.better(pct)} ${verdict(iq, L)}</td></tr>
    <tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:14px">${rows}</table></td></tr>
    <tr><td style="padding-top:24px;text-align:center">
      <a href="${site}/?ref=invite&amp;lang=${lang}" style="background:#5b3df5;color:#fff;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:12px;display:inline-block">${L.cta}</a></td></tr>
    <tr><td style="padding-top:24px;font-size:12px;color:#6b6a7d;text-align:center">${L.foot}</td></tr>
  </table></td></tr></table></body></html>`;
}

// Variables d'environnement Netlify :
//   GMAIL_USER          votre adresse Gmail (ex. monqi.resultats@gmail.com)
//   GMAIL_APP_PASSWORD  mot de passe d'application Google (16 lettres), PAS votre mot de passe Gmail
//   SITE_URL            ex. "https://monqi-test.netlify.app"
let transport;
function gmail() {
  transport ??= nodemailer.createTransport({
    service: "gmail",
    auth: { user: process.env.GMAIL_USER, pass: (process.env.GMAIL_APP_PASSWORD || "").replace(/\s/g, "") },
  });
  return transport;
}

// deps permet de remplacer Gmail et le registre pendant les tests.
export async function sendResultEmail({ to, ref, idempotencyKey }, deps = {}) {
  const result = parseRef(ref);
  if (!result || !to) return { ok: false, error: "données invalides" };
  const mailer = deps.mailer || gmail();
  const sent = deps.store || getStore("emails-envoyes");

  // Un seul e-mail par paiement : SumUp et le site peuvent confirmer le même paiement.
  const { modified } = await sent.set(idempotencyKey, to, { onlyIfNew: true });
  if (!modified) return { ok: true, duplicate: true };

  const site = (process.env.SITE_URL || "").replace(/\/$/, "");
  try {
    await mailer.sendMail({
      from: { name: "MonQI", address: process.env.GMAIL_USER },
      to,
      subject: M[result.lang].subject(result.iq),
      html: emailHtml(result, site),
      text: `${M[result.lang].textIq} ${result.iq}. ${M[result.lang].betterText(result.pct)}\n` +
        result.cats.map(([n, ok, t]) => `${n} : ${ok}/${t}`).join("\n"),
    });
    return { ok: true };
  } catch (e) {
    await sent.delete(idempotencyKey); // permettra un nouvel essai
    return { ok: false, error: e.message };
  }
}
