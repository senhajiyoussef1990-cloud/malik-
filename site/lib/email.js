// Envoi du résultat par e-mail via Resend (utilisé par netlify/functions/sumup.js).
// Textes de l'e-mail, par langue.
const M = {
  fr: {
    cats: ["Matrices", "Suites logiques", "Logique verbale"],
    verdict: ["Résultat exceptionnel !", "Très bon raisonnement.", "Dans la moyenne.", "Avec un peu d'entraînement, vous progresserez vite."],
    head: "VOTRE RÉSULTAT", iq: "QI estimé", better: (p) => `Vous faites mieux que <b>${p} %</b> de la population.`,
    betterText: (p) => `Vous faites mieux que ${p} % de la population.`,
    cta: "Défier un ami", subject: (iq) => `Votre résultat au test de QI : ${iq}`, textIq: "Votre QI estimé :",
    foot: "Score indicatif, à visée de divertissement : il ne remplace pas une évaluation par un·e psychologue.<br>Paiement unique de 0,99 €, sans abonnement. Vous ne serez plus débité·e.",
  },
  nl: {
    cats: ["Matrices", "Getallenreeksen", "Verbale logica"],
    verdict: ["Uitzonderlijk resultaat!", "Zeer goed redeneervermogen.", "Binnen het gemiddelde.", "Met wat oefening ga je snel vooruit."],
    head: "JE RESULTAAT", iq: "Geschat IQ", better: (p) => `Je doet het beter dan <b>${p} %</b> van de bevolking.`,
    betterText: (p) => `Je doet het beter dan ${p} % van de bevolking.`,
    cta: "Daag een vriend uit", subject: (iq) => `Je resultaat van de IQ-test: ${iq}`, textIq: "Je geschatte IQ:",
    foot: "Indicatieve score, bedoeld als ontspanning: dit vervangt geen evaluatie door een psycholoog.<br>Eenmalige betaling van € 0,99, geen abonnement. Er wordt niets meer afgeschreven.",
  },
  en: {
    cats: ["Matrices", "Number series", "Verbal logic"],
    verdict: ["Outstanding result!", "Very good reasoning.", "Within the average range.", "With a little practice, you'll improve quickly."],
    head: "YOUR RESULT", iq: "Estimated IQ", better: (p) => `You did better than <b>${p}%</b> of the population.`,
    betterText: (p) => `You did better than ${p}% of the population.`,
    cta: "Challenge a friend", subject: (iq) => `Your IQ test result: ${iq}`, textIq: "Your estimated IQ:",
    foot: "Indicative score, for entertainment purposes: it does not replace an assessment by a psychologist.<br>One-time payment of €0.99, no subscription. You will not be charged again.",
  },
};

// Référence du test = "<uuid>__<qi>_<percentile>_<m>-<mn>_<s>-<sn>_<l>-<ln>[_<langue>]"
export function parseRef(ref) {
  const b = parseBrainRef(ref);
  if (b) return b;
  const m = /^[0-9a-f-]{36}__(\d{2,3})_(\d{1,3})_(\d+)-(\d+)_(\d+)-(\d+)_(\d+)-(\d+)(?:_(fr|nl|en))?$/.exec(ref || "");
  if (!m) return null;
  const n = m.slice(1, 9).map(Number);
  const lang = m[9] || "fr";
  const names = M[lang].cats;
  return { kind: "iq", lang, iq: n[0], pct: n[1], cats: [[names[0], n[2], n[3]], [names[1], n[4], n[5]], [names[2], n[6], n[7]]] };
}


// Test d'âge cérébral : "<uuid>__ba_<âge cérébral>_<âge réel>_<ms>-<âge>_<chiffres>-<âge>_<ms>-<âge>_<ms>-<âge>_<langue>"
const B = {
  fr: {
    tests: ["Réflexes", "Mémoire", "Attention", "Rapidité"], unit: "ans", head: "VOTRE ÂGE CÉRÉBRAL", label: "Âge cérébral estimé",
    younger: (n, a) => `Votre cerveau a <b>${n} ans de moins</b> que vous (${a} ans). Bravo !`,
    older: (n, a) => `Votre cerveau a <b>${n} ans de plus</b> que vous (${a} ans).`,
    same: (a) => `Votre cerveau a à peu près votre âge (${a} ans).`,
    digits: "chiffres", approx: (a) => `≈ ${a} ans`, cta: "Défier un ami", textAge: "Votre âge cérébral estimé :",
    subject: (b) => `Votre âge cérébral : ${b} ans`,
    foot: "Estimation ludique à partir de vos performances : elle ne remplace pas un avis médical.<br>Paiement unique de 0,99 €, sans abonnement. Vous ne serez plus débité·e.",
  },
  nl: {
    tests: ["Reflexen", "Geheugen", "Aandacht", "Snelheid"], unit: "jaar", head: "JE HERSENLEEFTIJD", label: "Geschatte hersenleeftijd",
    younger: (n, a) => `Je brein is <b>${n} jaar jonger</b> dan jij (${a} jaar). Knap!`,
    older: (n, a) => `Je brein is <b>${n} jaar ouder</b> dan jij (${a} jaar).`,
    same: (a) => `Je brein is ongeveer even oud als jij (${a} jaar).`,
    digits: "cijfers", approx: (a) => `≈ ${a} jaar`, cta: "Daag een vriend uit", textAge: "Je geschatte hersenleeftijd:",
    subject: (b) => `Je hersenleeftijd: ${b} jaar`,
    foot: "Speelse schatting op basis van je prestaties: dit vervangt geen medisch advies.<br>Eenmalige betaling van € 0,99, geen abonnement. Er wordt niets meer afgeschreven.",
  },
  en: {
    tests: ["Reflexes", "Memory", "Attention", "Speed"], unit: "years", head: "YOUR BRAIN AGE", label: "Estimated brain age",
    younger: (n, a) => `Your brain is <b>${n} years younger</b> than you (${a}). Well done!`,
    older: (n, a) => `Your brain is <b>${n} years older</b> than you (${a}).`,
    same: (a) => `Your brain is about your age (${a}).`,
    digits: "digits", approx: (a) => `≈ ${a} years`, cta: "Challenge a friend", textAge: "Your estimated brain age:",
    subject: (b) => `Your brain age: ${b} years`,
    foot: "A playful estimate based on your performance: it does not replace medical advice.<br>One-time payment of €0.99, no subscription. You will not be charged again.",
  },
};
export const BRAIN_SLUG = { fr: "age-cerebral", nl: "hersenleeftijd", en: "brain-age" };

function parseBrainRef(ref) {
  const m = /^[0-9a-f-]{36}__ba_(\d{2})_(\d{2})_(\d{1,5})-(\d{2})_(\d{1,2})-(\d{2})_(\d{1,5})-(\d{2})_(\d{1,5})-(\d{2})_(fr|nl|en)$/.exec(ref || "");
  if (!m) return null;
  const n = m.slice(1, 11).map(Number);
  const lang = m[11];
  const L = B[lang];
  const sec = new Intl.NumberFormat(lang === "en" ? "en-GB" : `${lang}-BE`, { minimumFractionDigits: 1, maximumFractionDigits: 1 }).format(n[8] / 1000);
  const values = [`${n[2]} ms`, `${n[4]} ${L.digits}`, `${n[6]} ms`, `${sec} s`];
  return { kind: "brain", lang, brain: n[0], age: n[1], tests: L.tests.map((name, i) => [name, values[i], n[3 + 2 * i]]) };
}

const brainVerdict = ({ brain, age }, L, html = true) => {
  const d = brain - age;
  const s = Math.abs(d) < 3 ? L.same(age) : d < 0 ? L.younger(-d, age) : L.older(d, age);
  return html ? s : s.replace(/<\/?b>/g, "");
};

const logo = (site) => `<img src="${site}/apple-touch-icon.png" width="28" height="28" alt="" style="vertical-align:middle;border-radius:7px">`;

function brainHtml(r, site) {
  const L = B[r.lang];
  const rows = r.tests.map(([name, v, a]) => `
    <tr><td style="padding:6px 0;font-weight:600;width:100px">${name}</td>
      <td style="padding:6px 8px"><div style="background:#e3ebf7;border-radius:99px;height:10px">
        <div style="background:#14b8a6;border-radius:99px;height:10px;width:${Math.max(6, Math.round(((85 - a) / 67) * 100))}%"></div></div></td>
      <td style="padding:6px 0;text-align:right;width:110px">${v}<br><span style="color:#5d6b88;font-size:12px">${L.approx(a)}</span></td></tr>`).join("");
  return `<!DOCTYPE html><html lang="${r.lang}"><body style="margin:0;background:#eef5fd;font-family:Arial,Helvetica,sans-serif;color:#1b2540">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:32px 16px">
  <table role="presentation" width="100%" style="max-width:520px;background:#fff;border-radius:16px;padding:32px" cellpadding="0" cellspacing="0">
    <tr><td style="font-size:20px;font-weight:800">${logo(site)} Mon<span style="color:#2f6bff">QI</span></td></tr>
    <tr><td style="padding-top:24px;text-align:center;color:#2f6bff;font-size:13px;font-weight:700;letter-spacing:1px">${L.head}</td></tr>
    <tr><td style="text-align:center;font-size:72px;font-weight:900;color:#2f6bff;line-height:1.1">${r.brain} <span style="font-size:28px;color:#5d6b88">${L.unit}</span></td></tr>
    <tr><td style="text-align:center;color:#5d6b88;font-weight:600">${L.label}</td></tr>
    <tr><td style="text-align:center;padding:16px 0;font-size:16px">${brainVerdict(r, L)}</td></tr>
    <tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:14px">${rows}</table></td></tr>
    <tr><td style="padding-top:24px;text-align:center">
      <a href="${site}/${r.lang}/${BRAIN_SLUG[r.lang]}/?ref=invite" style="background:#2f6bff;color:#fff;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:12px;display:inline-block">${L.cta}</a></td></tr>
    <tr><td style="padding-top:24px;font-size:12px;color:#5d6b88;text-align:center">${L.foot}</td></tr>
  </table></td></tr></table></body></html>`;
}

const verdict = (iq, L) => L.verdict[iq >= 130 ? 0 : iq >= 115 ? 1 : iq >= 85 ? 2 : 3];

function emailHtml({ lang, iq, pct, cats }, site) {
  const L = M[lang];
  const rows = cats.map(([name, ok, n]) => `
    <tr><td style="padding:6px 0;font-weight:600;width:140px">${name}</td>
      <td style="padding:6px 8px"><div style="background:#e3ebf7;border-radius:99px;height:10px">
        <div style="background:#14b8a6;border-radius:99px;height:10px;width:${Math.round((ok / n) * 100)}%"></div></div></td>
      <td style="padding:6px 0;text-align:right;width:40px">${ok}/${n}</td></tr>`).join("");
  return `<!DOCTYPE html><html lang="${lang}"><body style="margin:0;background:#eef5fd;font-family:Arial,Helvetica,sans-serif;color:#1b2540">
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr><td align="center" style="padding:32px 16px">
  <table role="presentation" width="100%" style="max-width:520px;background:#fff;border-radius:16px;padding:32px" cellpadding="0" cellspacing="0">
    <tr><td style="font-size:20px;font-weight:800">${logo(site)} Mon<span style="color:#2f6bff">QI</span></td></tr>
    <tr><td style="padding-top:24px;text-align:center;color:#2f6bff;font-size:13px;font-weight:700;letter-spacing:1px">${L.head}</td></tr>
    <tr><td style="text-align:center;font-size:72px;font-weight:900;color:#2f6bff;line-height:1.1">${iq}</td></tr>
    <tr><td style="text-align:center;color:#5d6b88;font-weight:600">${L.iq}</td></tr>
    <tr><td style="text-align:center;padding:16px 0;font-size:16px">${L.better(pct)} ${verdict(iq, L)}</td></tr>
    <tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:14px">${rows}</table></td></tr>
    <tr><td style="padding-top:24px;text-align:center">
      <a href="${site}/${lang}/?ref=invite" style="background:#2f6bff;color:#fff;text-decoration:none;font-weight:700;padding:12px 20px;border-radius:12px;display:inline-block">${L.cta}</a></td></tr>
    <tr><td style="padding-top:24px;font-size:12px;color:#5d6b88;text-align:center">${L.foot}</td></tr>
  </table></td></tr></table></body></html>`;
}

// Variables d'environnement Netlify :
//   RESEND_API_KEY  clé API Resend (re_...), domaine monqitest.com vérifié dans Resend
//   EMAIL_FROM      ex. "MonQI <resultats@monqitest.com>"
//   SITE_URL        ex. "https://monqitest.com"

// deps.fetch permet de simuler Resend pendant les tests.
export async function sendResultEmail({ to, ref, idempotencyKey }, deps = {}) {
  const result = parseRef(ref);
  if (!result || !to) return { ok: false, error: "données invalides" };
  const site = (process.env.SITE_URL || "").replace(/\/$/, "");
  let subject, html, text;
  if (result.kind === "brain") {
    const L = B[result.lang];
    subject = L.subject(result.brain);
    html = brainHtml(result, site);
    text = `${L.textAge} ${result.brain} ${L.unit}. ${brainVerdict(result, L, false)}\n` +
      result.tests.map(([n, v, a]) => `${n}${result.lang === "fr" ? " :" : ":"} ${v} (${L.approx(a)})`).join("\n");
  } else {
    const L = M[result.lang];
    subject = L.subject(result.iq);
    html = emailHtml(result, site);
    text = `${L.textIq} ${result.iq}. ${L.betterText(result.pct)}\n` +
      result.cats.map(([n, ok, t]) => `${n}${result.lang === "fr" ? " :" : ":"} ${ok}/${t}`).join("\n");
  }
  const r = await (deps.fetch || fetch)("https://api.resend.com/emails", {
    method: "POST",
    headers: {
      Authorization: `Bearer ${process.env.RESEND_API_KEY}`,
      "Content-Type": "application/json",
      // Un seul e-mail par paiement : SumUp et le site peuvent confirmer le même paiement.
      "Idempotency-Key": idempotencyKey,
    },
    body: JSON.stringify({ from: process.env.EMAIL_FROM, to: [to], subject, html, text }),
  });
  return r.ok ? { ok: true } : { ok: false, error: await r.text() };
}
