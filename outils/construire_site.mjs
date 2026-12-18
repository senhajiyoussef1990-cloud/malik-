// Construit les pages HTML du site à partir des modèles de lettres, pour chaque pays et chaque langue.
// Usage : node outils/construire_site.mjs
// Pages produites : /  (choix du pays et de la langue), puis /fr-fr/, /fr-nl/, /fr-en/, /be-fr/, /be-nl/, /be-en/
import { mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import {
  categoriesDu, LANGUES, MAJ_JURIDIQUE, modelesDu, PAYS, PRIX_LETTRE, t,
} from "../netlify/functions/_lib/modeles.mjs";

const ICI = dirname(fileURLToPath(import.meta.url));
const RACINE = join(ICI, "..", "site");

// ---------------------------------------------------------------- À PERSONNALISER
export const MARQUE = "Ma Lettre Prête";
const SITE_URL = process.env.SITE_URL || "https://ma-lettre-prete.netlify.app";
// ⚠️ À COMPLÉTER avant d'ouvrir le site
const EDITEUR = {
  nom: "SYOR & CO SRL",
  bce: "0805.346.062",
  rpm: "RPM Bruxelles",
  adresse: "Boulevard Léopold II 27, 1080 Molenbeek-Saint-Jean, Belgique",
  email: "[votre adresse e-mail de contact]",
  tva: "BE 0805.346.062",
};
// ----------------------------------------------------------------

/** Textes utilisés par les scripts du navigateur (generateur.js, commande.js) : extraits de leurs T("…"). */
const TEXTES_JS = ["generateur.js", "commande.js"].flatMap((f) =>
  [...readFileSync(join(RACINE, "assets", f), "utf8").matchAll(/\bT\("((?:[^"\\]|\\.)*)"/g)].map((m) => JSON.parse(`"${m[1]}"`)));

const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
const prix = (lg) => (lg === "en" ? `€${PRIX_LETTRE.toFixed(2)}` : `${PRIX_LETTRE.toFixed(2).replace(".", ",")} €`);
const mois = (lg) => { const [a, m] = MAJ_JURIDIQUE.split("-"); return t(lg, "{mois} {annee}", { mois: ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"].map((x) => t(lg, x))[+m - 1], annee: a }); };

const ecrire = (chemin, html) => {
  const f = join(RACINE, chemin);
  mkdirSync(dirname(f), { recursive: true });
  writeFileSync(f, html);
};

const COMBINAISONS = Object.entries(PAYS).flatMap(([pays, p]) => p.langues.map((langue) => ({ pays, langue, dossier: `${pays}-${langue}` })));

// ---------------------------------------------------------------- gabarit

function gabarit({ c, titre, description, corps, chemin, alternatives, noindex = false, scripts = "", jsonld = "" }) {
  const T = (s, v) => t(c.langue, s, v);
  const autreLangue = (lg) => alternatives?.[`${c.pays}-${lg}`] || `/${c.pays}-${lg}/`;
  const autrePays = Object.keys(PAYS).filter((p) => p !== c.pays)
    .map((p) => `<a href="/${p}-${c.langue}/">${PAYS[p].drapeau} ${esc(T(PAYS[p].nom))}</a>`).join("");
  const hreflang = alternatives
    ? Object.entries(alternatives).map(([d, u]) => `<link rel="alternate" hreflang="${d.split("-")[1]}-${d.split("-")[0].toUpperCase()}" href="${SITE_URL}${u}">`).join("\n  ")
    : "";
  return `<!DOCTYPE html>
<html lang="${c.langue}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(titre)}</title>
  <meta name="description" content="${esc(description)}">
  ${noindex ? '<meta name="robots" content="noindex">' : `<link rel="canonical" href="${SITE_URL}${chemin}">`}
  ${hreflang}
  <meta property="og:title" content="${esc(titre)}">
  <meta property="og:description" content="${esc(description)}">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%232b4c7e'/><path d='M22 32h56v40H22z' fill='none' stroke='white' stroke-width='7'/><path d='M22 32l28 22 28-22' fill='none' stroke='white' stroke-width='7'/></svg>">
  <link rel="stylesheet" href="/assets/style.css">
  ${jsonld}
</head>
<body>
<header class="entete">
  <div class="conteneur">
    <a class="logo" href="/${c.dossier}/">✉ ${esc(MARQUE)}</a>
    <nav class="nav">
      <a href="/${c.dossier}/#lettres">${esc(T("Toutes les lettres"))}</a>
      <a href="/${c.dossier}/#faq">${esc(T("FAQ"))}</a>
    </nav>
    <div class="choix-langue">
      <span class="pays-actuel" title="${esc(T(PAYS[c.pays].nom))}">${PAYS[c.pays].drapeau}</span>
      ${PAYS[c.pays].langues.map((lg) => `<a href="${autreLangue(lg)}" hreflang="${lg}"${lg === c.langue ? ' class="actif" aria-current="true"' : ""}>${lg.toUpperCase()}</a>`).join("")}
      <span class="sep"></span>${autrePays}
    </div>
  </div>
</header>
<main>
${corps}
</main>
<footer class="pied">
  <div class="conteneur">
    <div>© <span id="annee"></span> ${esc(MARQUE)} — ${esc(T("modèles de lettres mis à jour en {date}.", { date: mois(c.langue) }))}
      <br><small>${esc(T("Service indépendant de rédaction de lettres. Nous ne sommes affiliés à aucun des organismes cités et ne fournissons pas de conseil juridique."))}</small></div>
    <div class="liens-pied">
      <a href="/${c.dossier}/mentions-legales.html">${esc(T("Mentions légales"))}</a>
      <a href="/${c.dossier}/cgv.html">${esc(T("CGV"))}</a>
      <a href="/${c.dossier}/confidentialite.html">${esc(T("Données personnelles"))}</a>
      <a href="/">${esc(T("Changer de pays ou de langue"))}</a>
    </div>
  </div>
</footer>
<script>document.getElementById("annee").textContent = new Date().getFullYear();
try { localStorage.setItem("choix", ${JSON.stringify(c.dossier)}); } catch (e) {}</script>
${scripts}
</body>
</html>
`;
}

const faqHtml = (liste) => liste.map(([q, r]) => `<details><summary>${esc(q)}</summary><p>${esc(r)}</p></details>`).join("\n    ");
const faqJsonLd = (liste) => `<script type="application/ld+json">${JSON.stringify({
  "@context": "https://schema.org", "@type": "FAQPage",
  mainEntity: liste.map(([q, r]) => ({ "@type": "Question", name: q, acceptedAnswer: { "@type": "Answer", text: r } })),
}).replace(/</g, "\\u003c")}</script>`;

// ---------------------------------------------------------------- textes par pays

function faqGenerale(c) {
  const T = (s, v) => t(c.langue, s, v);
  const P = prix(c.langue);
  return [
    [T("Combien ça coûte ?"), T("L'aperçu est gratuit. Pour télécharger votre lettre complète en PDF, prête à imprimer, c'est {prix}, payés une seule fois. Pas d'abonnement, rien d'autre à payer.", { prix: P })],
    [T("Comment j'envoie ma lettre ?"), c.pays === "be"
      ? T("Imprimez-la, signez-la et envoyez-la par envoi recommandé (dans un bureau de poste ou un point poste bpost). Gardez la preuve de dépôt : c'est votre preuve.")
      : T("Imprimez-la, signez-la et envoyez-la en lettre recommandée avec avis de réception (au bureau de poste ou en ligne sur le site de La Poste). Gardez la preuve de dépôt et l'avis de réception : ce sont vos preuves.")],
    [T("Dans quelle langue est la lettre ?"), c.pays === "be"
      ? T("En français ou en néerlandais, au choix : utilisez la langue de votre contrat ou de la région du destinataire.")
      : T("En français : c'est la langue attendue par les entreprises et administrations françaises, quelle que soit la langue du site.")],
    [T("Est-ce valable juridiquement ?"), T("Nos modèles citent les textes de loi en vigueur et sont mis à jour régulièrement. Ils restent des modèles : vérifiez qu'ils correspondent à votre situation et à votre contrat. En cas de doute ou de litige important, consultez un professionnel du droit ou une association de consommateurs.")],
    [T("Que faites-vous de mes informations ?"), T("Elles servent uniquement à rédiger votre lettre. Elles sont effacées automatiquement de nos serveurs 30 jours après l'achat (2 jours si vous ne finalisez pas l'achat). Elles ne sont jamais revendues.")],
    [T("Le paiement est-il sécurisé ?"), T("Oui : vous payez par carte sur la page sécurisée de notre prestataire de paiement SumUp. Nous ne voyons jamais vos coordonnées bancaires.")],
  ];
}

// ---------------------------------------------------------------- accueil d'un pays/langue

function accueil(c) {
  const T = (s, v) => t(c.langue, s, v);
  const P = prix(c.langue);
  const faq = faqGenerale(c);
  const alternatives = Object.fromEntries(PAYS[c.pays].langues.map((lg) => [`${c.pays}-${lg}`, `/${c.pays}-${lg}/`]));
  const cartes = categoriesDu(c.pays).map((cat) => `
    <h3 class="categorie">${esc(T(cat))}</h3>
    <div class="grille-lettres">
      ${modelesDu(c.pays).filter((m) => m.categorie === cat).map((m) => `
      <a class="carte-lettre" href="/${c.dossier}/lettres/${m.id}.html">
        <span class="icone" aria-hidden="true">${m.icone}</span>
        <span><b>${esc(T(m.court))}</b><small>${esc(T(m.titre))}</small></span>
      </a>`).join("")}
    </div>`).join("");
  ecrire(`${c.dossier}/index.html`, gabarit({
    c, alternatives, chemin: `/${c.dossier}/`, jsonld: faqJsonLd(faq),
    titre: `${MARQUE} — ${T(c.pays === "be" ? "Lettres de résiliation personnalisées pour la Belgique" : "Lettres de résiliation personnalisées pour la France")}`,
    description: T("Générez votre lettre de résiliation personnalisée en 2 minutes : télécom, énergie, assurance, logement, achats. Aperçu gratuit, PDF prêt à envoyer pour {prix}.", { prix: P }),
    corps: `
<section class="heros">
  <div class="conteneur">
    <p class="pays-titre">${PAYS[c.pays].drapeau} ${esc(T(PAYS[c.pays].nom))}</p>
    <h1>${esc(T("Votre lettre de résiliation,"))}<br>${esc(T("prête en 2 minutes."))}</h1>
    <p>${esc(T("Tapez le nom de la société : nous trouvons son adresse et rédigeons une lettre claire, avec les bons articles de loi et les bons délais. Aperçu gratuit, lettre complète pour {prix}.", { prix: P }))}</p>
    <a class="btn" href="#lettres">${esc(T("Choisir ma lettre"))}</a>
    <ul class="garanties"><li>✓ ${esc(T("Textes de loi à jour"))}</li><li>✓ ${esc(T("Adresse trouvée automatiquement"))}</li><li>✓ ${esc(T("Données effacées après 30 jours"))}</li></ul>
  </div>
</section>
<section class="section" id="lettres">
  <div class="conteneur">
    <h2>${esc(T("Quelle lettre voulez-vous envoyer ?"))}</h2>
    ${cartes}
  </div>
</section>
<section class="section clair" id="comment">
  <div class="conteneur">
    <h2>${esc(T("Comment ça marche ?"))}</h2>
    <div class="etapes">
      <div class="etape"><h3>${esc(T("Remplissez"))}</h3><p>${esc(T("Choisissez votre lettre et répondez à quelques questions simples. L'aperçu se met à jour en direct."))}</p></div>
      <div class="etape"><h3>${esc(T("Téléchargez"))}</h3><p>${esc(T("Payez {prix} par carte et téléchargez aussitôt votre lettre en PDF, complète et prête à imprimer.", { prix: P }))}</p></div>
      <div class="etape"><h3>${esc(T("Envoyez"))}</h3><p>${esc(T("Signez-la et envoyez-la en recommandé. Les délais et les pièces à joindre sont indiqués."))}</p></div>
    </div>
  </div>
</section>
<section class="section" id="faq">
  <div class="etroit">
    <h2>${esc(T("Questions fréquentes"))}</h2>
    ${faqHtml(faq)}
  </div>
</section>`,
  }));
}

// ---------------------------------------------------------------- page d'une lettre

function champHtml(c, ch) {
  const T = (s, v) => t(c.langue, s, v);
  const id = `f-${ch.id}`;
  const si = (ch.si ? ` data-si="${ch.si.champ}" data-si-valeurs="${esc(ch.si.valeurs.join("|"))}"` : "") + (ch.detail ? " data-detail" : "");
  const req = ch.requis ? " required" : "";
  const aide = ch.aide ? `<small>${esc(T(ch.aide))}</small>` : "";
  const etoile = ch.requis ? ' <span class="requis" aria-hidden="true">*</span>' : "";
  const type = ch.type || "text";
  if (type === "checkbox") {
    return `<div class="champ case"${si}><label><input type="checkbox" id="${id}" name="${ch.id}"${ch.defaut ? " checked" : ""}> ${esc(T(ch.label))}</label></div>`;
  }
  let input;
  if (type === "select") {
    input = `<select id="${id}" name="${ch.id}">${ch.options.map((o) => `<option value="${esc(o.v)}">${esc(T(o.l))}</option>`).join("")}</select>`;
  } else if (type === "textarea") {
    input = `<textarea id="${id}" name="${ch.id}" rows="3" maxlength="${ch.max || 600}"${req}></textarea>`;
  } else {
    const ac = { prenom: "given-name", nom: "family-name", adresse: "street-address", cp: "postal-code", ville: "address-level2" }[ch.id];
    input = `<input type="${type === "date" ? "date" : "text"}" id="${id}" name="${ch.id}" maxlength="${ch.max || 120}"${req}${ac ? ` autocomplete="${ac}"` : ""}>`;
  }
  if (ch.annuaire) {
    const conseil = ch.annuaire === "auto"
      ? T("Tapez le nom puis choisissez dans la liste : l'adresse se remplit toute seule.")
      : T("{exemple} — pour une agence ou une société, choisissez-la dans la liste pour remplir l'adresse.", { exemple: T(ch.aide) });
    return `<div class="champ recherche-org" data-annuaire="${ch.annuaire}"><label for="${id}">${esc(T(ch.label))}${etoile}</label>`
      + input.replace("<input ", '<input role="combobox" aria-autocomplete="list" aria-expanded="false" autocomplete="off" ')
      + `<ul class="suggestions" role="listbox" hidden></ul><small>${esc(conseil)}</small>`
      + `<div class="org-choisie" hidden></div></div>`;
  }
  return `<div class="champ"${si}><label for="${id}">${esc(T(ch.label))}${etoile}</label>${input}${aide}</div>`;
}

function formulaire(c, m) {
  const T = (s, v) => t(c.langue, s, v);
  let html = "";
  if (m.langues.length > 1) {
    const defaut = m.langues.includes(c.langue) ? c.langue : m.langues[0];
    html += `
        <fieldset class="langue-lettre"><legend>${esc(T("Langue de la lettre"))}</legend>
          ${m.langues.map((lg) => `<label><input type="radio" name="_langue_lettre" value="${lg}"${lg === defaut ? " checked" : ""}> ${LANGUES[lg]}</label>`).join("\n          ")}
          <small>${esc(T("Utilisez la langue de votre contrat ou de la région du destinataire."))}</small>
        </fieldset>`;
  } else if (c.langue !== m.langues[0]) {
    html += `<p class="note-langue">ℹ️ ${esc(T("Votre lettre sera rédigée en français : c'est la langue attendue par les entreprises françaises."))}</p>`;
  }
  const groupes = [...new Set(m.champs.map((ch) => ch.groupe))];
  return html + groupes.map((g) => `
        <fieldset><legend>${esc(T(g))}</legend>
          ${m.champs.filter((ch) => ch.groupe === g).map((ch) => champHtml(c, ch)).join("\n          ")}
        </fieldset>`).join("");
}

function pageLettre(c, m) {
  const T = (s, v) => t(c.langue, s, v);
  const P = prix(c.langue);
  const envoi = c.pays === "be"
    ? [T("Comment envoyer ma lettre ?"), T("Imprimez-la, signez-la et envoyez-la par envoi recommandé. Gardez la preuve de dépôt.")]
    : [T("Comment envoyer ma lettre ?"), T("Imprimez-la, signez-la, et envoyez-la en recommandé avec avis de réception. Le délai commence en général à la date de réception par le destinataire : gardez précieusement l'avis de réception.")];
  const faq = [...m.page.conseils.map(([q, r]) => [T(q), T(r)]), envoi,
    [T("Quelle adresse utiliser ?"), T("Le site propose l'adresse de la société dès que vous tapez son nom. Si votre contrat ou vos factures indiquent une adresse précise pour les résiliations, utilisez plutôt celle-là.")]];
  const alternatives = Object.fromEntries(PAYS[c.pays].langues.map((lg) => [`${c.pays}-${lg}`, `/${c.pays}-${lg}/lettres/${m.id}.html`]));
  const textesJs = Object.fromEntries([...new Set(TEXTES_JS)].map((k) => [k, T(k)]));
  ecrire(`${c.dossier}/lettres/${m.id}.html`, gabarit({
    c, alternatives, chemin: `/${c.dossier}/lettres/${m.id}.html`, jsonld: faqJsonLd(faq),
    titre: `${T(m.titre)} — ${MARQUE}`,
    description: T(m.page.intro).slice(0, 155),
    scripts: `<script>window.TXT = ${JSON.stringify(textesJs).replace(/</g, "\\u003c")};</script>\n<script src="/assets/generateur.js" defer></script>`,
    corps: `
<section class="titre-page">
  <div class="conteneur">
    <p class="fil"><a href="/${c.dossier}/">${esc(T("Accueil"))}</a> › ${esc(T(m.categorie))}</p>
    <h1>${m.icone} ${esc(T(m.titre))}</h1>
    <p class="intro">${esc(T(m.page.intro))}</p>
  </div>
</section>
<section class="section generateur-zone">
  <div class="conteneur generateur" data-type="${m.id}" data-prix="${esc(P)}" data-langue="${c.langue}" data-pays="${c.pays}" data-dossier="${c.dossier}">
    <form class="formulaire" novalidate autocomplete="on">
      ${formulaire(c, m)}
      <p class="mention-champs"><span class="requis">*</span> ${esc(T("champs obligatoires"))}</p>
    </form>
    <aside class="apercu-zone">
      <div class="apercu-tete"><b>${esc(T("Aperçu de votre lettre"))}</b><span>${esc(T("gratuit"))}</span></div>
      <div class="infos" hidden></div>
      <div class="alertes" hidden></div>
      <div class="feuille" aria-live="polite"><p class="vide">${esc(T("Commencez à remplir le formulaire : votre lettre apparaît ici."))}</p></div>
      <div class="achat">
        <p class="manque"></p>
        <button class="btn btn-achat" type="button">${esc(T("Obtenir ma lettre complète — {prix}", { prix: P }))}</button>
        <p class="petit">${esc(T("PDF prêt à imprimer · paiement sécurisé par carte · sans abonnement"))}</p>
      </div>
    </aside>
  </div>
</section>
<section class="section clair">
  <div class="etroit">
    <h2>${esc(T("Ce qu'il faut savoir"))}</h2>
    ${faqHtml(faq)}
    <p class="avertissement">${esc(T("Ce modèle est fourni à titre informatif et ne constitue pas un conseil juridique. Vérifiez qu'il correspond à votre situation et aux conditions de votre contrat."))}</p>
  </div>
</section>`,
  }));
}

// ---------------------------------------------------------------- commande et pages légales

function pagesFixes(c) {
  const T = (s, v) => t(c.langue, s, v);
  const P = prix(c.langue);
  const e = EDITEUR;
  const textesJs = Object.fromEntries([...new Set(TEXTES_JS)].map((k) => [k, T(k)]));
  const alt = (f) => Object.fromEntries(PAYS[c.pays].langues.map((lg) => [`${c.pays}-${lg}`, `/${c.pays}-${lg}/${f}`]));

  ecrire(`${c.dossier}/commande.html`, gabarit({
    c, titre: `${T("Votre lettre")} — ${MARQUE}`, description: T("Votre lettre"), chemin: `/${c.dossier}/commande.html`, noindex: true,
    scripts: `<script>window.TXT = ${JSON.stringify(textesJs).replace(/</g, "\\u003c")};</script>\n<script src="/assets/commande.js" defer></script>`,
    corps: `<section class="section"><div class="etroit" data-langue="${c.langue}" data-dossier="${c.dossier}"><h1>${esc(T("Votre lettre"))}</h1><div id="commande"><p>${esc(T("Vérification de votre paiement…"))}</p></div></div></section>`,
  }));

  const page = (fichier, titre, html) => ecrire(`${c.dossier}/${fichier}`, gabarit({
    c, titre: `${T(titre)} — ${MARQUE}`, description: T(titre), chemin: `/${c.dossier}/${fichier}`, alternatives: alt(fichier),
    corps: `<section class="section"><div class="etroit texte"><h1>${esc(T(titre))}</h1>${html}</div></section>`,
  }));
  const p = (s, v) => `<p>${esc(T(s, v))}</p>`;
  const h = (s) => `<h2>${esc(T(s))}</h2>`;

  page("mentions-legales.html", "Mentions légales",
    h("Éditeur du site") + `<p>${esc(e.nom)}<br>${esc(T("Numéro d'entreprise (BCE)"))} : ${esc(e.bce)} — ${esc(e.rpm)}<br>${esc(T("Siège"))} : ${esc(e.adresse)}<br>${esc(T("TVA"))} : ${esc(e.tva)}<br>${esc(T("Contact"))} : ${esc(e.email)}</p>`
    + h("Hébergement") + "<p>Netlify, Inc. — 512 2nd Street, Suite 200, San Francisco, CA 94107, USA.</p>"
    + h("Paiement") + p("Les paiements par carte sont traités par SumUp, prestataire de paiement agréé. Aucune donnée bancaire ne transite par ce site.")
    + h("Nature du service") + p("{marque} est un service de génération de lettres à partir de modèles fondés sur le droit français ou sur le droit belge, selon le pays choisi. Il ne fournit pas de conseil juridique et n'est affilié à aucun des organismes, entreprises ou administrations cités.", { marque: MARQUE }));

  page("cgv.html", "Conditions générales de vente",
    h("Service") + p("{marque} permet de générer une lettre personnalisée au format PDF, à partir des informations saisies par l'utilisateur et de modèles rédigés par l'éditeur. L'aperçu est gratuit ; la lettre complète est payante.", { marque: MARQUE })
    + h("Prix et paiement") + p("Le prix est de {prix} par lettre, TVA comprise. Le paiement s'effectue par carte bancaire sur la page sécurisée de SumUp.", { prix: P })
    + h("Fourniture") + p("La lettre est téléchargeable immédiatement après la confirmation du paiement, sur une page de commande personnelle dont le lien est aussi envoyé par e-mail. Le lien est valable 30 jours.")
    + h("Droit de rétractation") + p("Le droit de rétractation ne s'applique pas à un contenu numérique fourni immédiatement avec l'accord exprès du consommateur, qui reconnaît ainsi perdre ce droit (article VI.53, 13° du Code de droit économique belge ; article L221-28 du Code de la consommation français). En validant sa commande, l'utilisateur demande la fourniture immédiate de la lettre et reconnaît perdre son droit de rétractation.")
    + h("Responsabilité") + p("Les modèles sont rédigés avec soin et mis à jour régulièrement, mais ne constituent pas un conseil juridique. L'utilisateur reste responsable des informations saisies, de l'adéquation de la lettre à sa situation et à son contrat, ainsi que de son envoi dans les délais. En cas de doute, il lui appartient de consulter un professionnel du droit.")
    + h("Réclamations") + p("Pour toute question ou réclamation : {email}. En cas de lettre inutilisable du fait d'une erreur du service, la commande est remboursée.", { email: e.email })
    + h("Médiation") + p("En cas de litige non résolu, le consommateur peut s'adresser gratuitement au Service de Médiation pour le Consommateur (mediationconsommateur.be) ou, s'il réside dans un autre pays de l'Union européenne, au Centre Européen des Consommateurs de son pays."));

  page("confidentialite.html", "Données personnelles",
    h("Données collectées") + p("Pour rédiger votre lettre : vos nom, prénom, adresse, les coordonnées du destinataire et les informations du contrat que vous saisissez. Pour vous livrer : votre adresse e-mail. Nous ne collectons aucune donnée bancaire (le paiement est traité par SumUp).")
    + h("Pourquoi") + p("Uniquement pour générer votre lettre et vous la transmettre (exécution du contrat). Elles ne sont jamais revendues ni utilisées à des fins publicitaires.")
    + h("Combien de temps") + p("Les informations de l'aperçu ne sont pas enregistrées. Celles d'une commande sont effacées automatiquement 30 jours après le paiement, ou 2 jours après si le paiement n'est pas finalisé. La preuve de paiement (date, montant, référence) est conservée par notre prestataire de paiement, conformément à ses obligations légales.")
    + h("Recherche d'adresse") + p("Le nom de société que vous tapez est envoyé à l'annuaire officiel des entreprises (France : recherche-entreprises.api.gouv.fr ; Belgique : Banque-Carrefour des Entreprises) pour trouver son adresse. Aucune donnée vous concernant n'est transmise.")
    + h("Prestataires") + p("Hébergement : Netlify. Paiement : SumUp. Envoi de l'e-mail de livraison : Resend.")
    + h("Vos droits") + p("Vous pouvez demander l'accès, la rectification ou l'effacement de vos données en écrivant à {email}. Vous pouvez aussi saisir l'Autorité de protection des données (autoriteprotectiondonnees.be) ou, si vous résidez en France, la CNIL (cnil.fr).", { email: e.email })
    + p("Ce site n'utilise pas de cookies publicitaires ni de traceurs."));
}

// ---------------------------------------------------------------- page de choix (racine)

function racine() {
  const blocs = Object.entries(PAYS).map(([pays, p]) => `
      <div class="carte-pays">
        <div class="drapeau" aria-hidden="true">${p.drapeau}</div>
        <h2>${p.langues.map((lg) => esc(t(lg, p.nom))).filter((v, i, a) => a.indexOf(v) === i).join(" · ")}</h2>
        <div class="langues">${p.langues.map((lg) => `<a class="btn btn-langue" href="/${pays}-${lg}/" hreflang="${lg}">${LANGUES[lg]}</a>`).join("")}</div>
      </div>`).join("");
  ecrire("index.html", `<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(MARQUE)} — France · Belgique / België</title>
  <meta name="description" content="Lettres de résiliation personnalisées — Gepersonaliseerde opzeggingsbrieven — Personalised cancellation letters. France, Belgique / België.">
  <link rel="canonical" href="${SITE_URL}/">
  ${COMBINAISONS.map((c) => `<link rel="alternate" hreflang="${c.langue}-${c.pays.toUpperCase()}" href="${SITE_URL}/${c.dossier}/">`).join("\n  ")}
  <link rel="alternate" hreflang="x-default" href="${SITE_URL}/">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%232b4c7e'/><path d='M22 32h56v40H22z' fill='none' stroke='white' stroke-width='7'/><path d='M22 32l28 22 28-22' fill='none' stroke='white' stroke-width='7'/></svg>">
  <link rel="stylesheet" href="/assets/style.css">
</head>
<body class="page-choix">
<main class="choix">
  <p class="logo">✉ ${esc(MARQUE)}</p>
  <h1>Choisissez votre pays<span>Kies uw land · Choose your country</span></h1>
  <div class="cartes-pays">${blocs}
  </div>
  <p class="petit" id="reprendre" hidden></p>
</main>
<script>
(function () {
  var choix; try { choix = localStorage.getItem("choix"); } catch (e) {}
  if (choix && /^(fr|be)-(fr|nl|en)$/.test(choix)) {
    var p = document.getElementById("reprendre");
    p.innerHTML = '<a href="/' + choix + '/">→ ' + choix.toUpperCase().replace("-", " · ") + "</a>";
    p.hidden = false;
  }
})();
</script>
</body>
</html>
`);
}

// ---------------------------------------------------------------- construction

for (const d of ["fr-fr", "fr-nl", "fr-en", "be-fr", "be-nl", "be-en", "lettres"]) rmSync(join(RACINE, d), { recursive: true, force: true });
for (const f of ["commande.html", "cgv.html", "mentions-legales.html", "confidentialite.html"]) rmSync(join(RACINE, f), { force: true });

racine();
const urls = ["/"];
for (const c of COMBINAISONS) {
  accueil(c);
  for (const m of modelesDu(c.pays)) pageLettre(c, m);
  pagesFixes(c);
  urls.push(`/${c.dossier}/`, ...modelesDu(c.pays).map((m) => `/${c.dossier}/lettres/${m.id}.html`),
    ...["cgv.html", "mentions-legales.html", "confidentialite.html"].map((f) => `/${c.dossier}/${f}`));
}

ecrire("404.html", gabarit({
  c: { pays: "fr", langue: "fr", dossier: "fr-fr" }, titre: `Page introuvable — ${MARQUE}`, description: "404", chemin: "/404.html", noindex: true,
  corps: `<section class="section"><div class="etroit"><h1>Page introuvable · Pagina niet gevonden · Page not found</h1><p><a class="btn" href="/">Accueil · Home</a></p></div></section>`,
}));

const jour = new Date().toISOString().slice(0, 10);
ecrire("sitemap.xml", `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((u) => `  <url><loc>${SITE_URL}${u}</loc><lastmod>${jour}</lastmod></url>`).join("\n")}
</urlset>
`);
ecrire("robots.txt", `User-agent: *\nAllow: /\nDisallow: /*/commande.html\nSitemap: ${SITE_URL}/sitemap.xml\n`);
console.log(`✔ ${urls.length} pages (${COMBINAISONS.length} combinaisons pays/langue)`);
