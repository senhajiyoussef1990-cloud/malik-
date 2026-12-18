// Construit les pages HTML du site à partir des modèles de lettres.
// Usage : node outils/construire_site.mjs
import { mkdirSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { CATEGORIES, MAJ_JURIDIQUE, MODELES, PRIX_LETTRE } from "../netlify/functions/_lib/modeles.mjs";

const RACINE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");

// ---------------------------------------------------------------- À PERSONNALISER
export const MARQUE = "Ma Lettre Prête";
const SITE_URL = process.env.SITE_URL || "https://ma-lettre-prete.netlify.app";
// ⚠️ À COMPLÉTER avant d'ouvrir le site (obligatoire en France)
const EDITEUR = {
  nom: "SYOR & CO SRL",
  statut: "Numéro d'entreprise (BCE) : 0805.346.062 — RPM Bruxelles",
  adresse: "Siège : boulevard Léopold II 27, 1080 Molenbeek-Saint-Jean, Belgique",
  email: "[votre adresse e-mail de contact]",
  tva: "TVA BE 0805.346.062 — prix TVA comprise",
};
// ----------------------------------------------------------------

const PRIX = PRIX_LETTRE.toFixed(2).replace(".", ",") + " €";
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

const ecrire = (chemin, html) => {
  const f = join(RACINE, chemin);
  mkdirSync(dirname(f), { recursive: true });
  writeFileSync(f, html);
  console.log("✔", chemin);
};

function gabarit({ titre, description, corps, chemin, noindex = false, scripts = "", jsonld = "" }) {
  return `<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>${esc(titre)}</title>
  <meta name="description" content="${esc(description)}">
  ${noindex ? '<meta name="robots" content="noindex">' : `<link rel="canonical" href="${SITE_URL}${chemin}">`}
  <meta property="og:title" content="${esc(titre)}">
  <meta property="og:description" content="${esc(description)}">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='22' fill='%232b4c7e'/><path d='M22 32h56v40H22z' fill='none' stroke='white' stroke-width='7'/><path d='M22 32l28 22 28-22' fill='none' stroke='white' stroke-width='7'/></svg>">
  <link rel="stylesheet" href="/assets/style.css">
  ${jsonld}
</head>
<body>
<header class="entete">
  <div class="conteneur">
    <a class="logo" href="/">✉ ${esc(MARQUE)}</a>
    <nav class="nav">
      <a href="/#lettres">Toutes les lettres</a>
      <a href="/#comment">Comment ça marche</a>
      <a href="/#faq">FAQ</a>
    </nav>
  </div>
</header>
<main>
${corps}
</main>
<footer class="pied">
  <div class="conteneur">
    <div>© <span id="annee"></span> ${esc(MARQUE)} — modèles de lettres mis à jour en ${MAJ_JURIDIQUE}.
      <br><small>Service indépendant de rédaction de lettres. Nous ne sommes affiliés à aucun des organismes cités et ne fournissons pas de conseil juridique.</small></div>
    <div class="liens-pied"><a href="/mentions-legales.html">Mentions légales</a><a href="/cgv.html">CGV</a><a href="/confidentialite.html">Données personnelles</a></div>
  </div>
</footer>
<script>document.getElementById("annee").textContent = new Date().getFullYear();</script>
${scripts}
</body>
</html>
`;
}

// ---------------------------------------------------------------- accueil

const cartes = CATEGORIES.map((cat) => `
    <h3 class="categorie">${esc(cat)}</h3>
    <div class="grille-lettres">
      ${MODELES.filter((m) => m.categorie === cat).map((m) => `
      <a class="carte-lettre" href="/lettres/${m.id}.html">
        <span class="icone" aria-hidden="true">${m.icone}</span>
        <span><b>${esc(m.court)}</b><small>${esc(m.titre)}</small></span>
      </a>`).join("")}
    </div>`).join("");

const FAQ_GENERALE = [
  ["Combien ça coûte ?", `L'aperçu est gratuit. Pour télécharger votre lettre complète en PDF, prête à imprimer, c'est ${PRIX}, payés une seule fois. Pas d'abonnement, rien d'autre à payer.`],
  ["Comment j'envoie ma lettre ?", "Imprimez-la, signez-la et envoyez-la en lettre recommandée avec avis de réception (au bureau de poste ou en ligne sur le site de La Poste). Gardez la preuve de dépôt et l'avis de réception : ce sont vos preuves."],
  ["Est-ce valable juridiquement ?", "Nos modèles citent les textes de loi en vigueur et sont mis à jour régulièrement. Ils restent des modèles : vérifiez qu'ils correspondent à votre situation et à votre contrat. En cas de doute ou de litige important, consultez un professionnel du droit ou une association de consommateurs."],
  ["Que faites-vous de mes informations ?", "Elles servent uniquement à rédiger votre lettre. Elles sont effacées automatiquement de nos serveurs 30 jours après l'achat (2 jours si vous ne finalisez pas l'achat). Elles ne sont jamais revendues."],
  ["Le paiement est-il sécurisé ?", "Oui : vous payez par carte sur la page sécurisée de notre prestataire de paiement SumUp. Nous ne voyons jamais vos coordonnées bancaires."],
  ["Je n'ai pas reçu ma lettre", "Après le paiement, vous êtes redirigé vers une page de téléchargement. Le lien vous est aussi envoyé par e-mail. Si vous avez un problème, écrivez-nous avec votre adresse e-mail : nous vous aiderons."],
];
const faqHtml = (liste) => liste.map(([q, r]) => `<details><summary>${esc(q)}</summary><p>${esc(r)}</p></details>`).join("\n    ");
const faqJsonLd = (liste) => `<script type="application/ld+json">${JSON.stringify({
  "@context": "https://schema.org", "@type": "FAQPage",
  mainEntity: liste.map(([q, r]) => ({ "@type": "Question", name: q, acceptedAnswer: { "@type": "Answer", text: r } })),
})}</script>`;

const ETAPES = `
  <div class="etapes">
    <div class="etape"><h3>Remplissez</h3><p>Choisissez votre lettre et répondez à quelques questions simples. L'aperçu se met à jour en direct.</p></div>
    <div class="etape"><h3>Téléchargez</h3><p>Payez ${PRIX} par carte et téléchargez aussitôt votre lettre en PDF, complète et prête à imprimer.</p></div>
    <div class="etape"><h3>Envoyez</h3><p>Signez-la et postez-la en recommandé avec avis de réception. Les délais et pièces à joindre sont indiqués.</p></div>
  </div>`;

ecrire("index.html", gabarit({
  titre: `${MARQUE} — Lettres de résiliation personnalisées en 2 minutes`,
  description: `Générez votre lettre de résiliation personnalisée : box internet, mobile, assurance, mutuelle, salle de sport, préavis de logement… Aperçu gratuit, PDF prêt à envoyer pour ${PRIX}.`,
  chemin: "/",
  jsonld: faqJsonLd(FAQ_GENERALE),
  corps: `
<section class="heros">
  <div class="conteneur">
    <h1>Votre lettre de résiliation,<br>prête en 2 minutes.</h1>
    <p>Remplissez un formulaire simple : nous rédigeons une lettre claire, avec les bons articles de loi et les bons délais. Aperçu gratuit, lettre complète pour ${PRIX}.</p>
    <a class="btn" href="#lettres">Choisir ma lettre</a>
    <ul class="garanties"><li>✓ Textes de loi à jour</li><li>✓ Délais calculés pour vous</li><li>✓ Données effacées après 30 jours</li></ul>
  </div>
</section>
<section class="section" id="lettres">
  <div class="conteneur">
    <h2>Quelle lettre voulez-vous envoyer ?</h2>
    ${cartes}
  </div>
</section>
<section class="section clair" id="comment">
  <div class="conteneur">
    <h2>Comment ça marche ?</h2>
    ${ETAPES}
  </div>
</section>
<section class="section" id="faq">
  <div class="etroit">
    <h2>Questions fréquentes</h2>
    ${faqHtml(FAQ_GENERALE)}
  </div>
</section>`,
}));

// ---------------------------------------------------------------- pages de lettres

function champHtml(c) {
  const id = `f-${c.id}`;
  const si = (c.si ? ` data-si="${c.si.champ}" data-si-valeurs="${esc(c.si.valeurs.join("|"))}"` : "")
    + (c.detail ? " data-detail" : "");
  const req = c.requis ? " required" : "";
  const aide = c.aide ? `<small>${esc(c.aide)}</small>` : "";
  const etoile = c.requis ? ' <span class="requis" aria-hidden="true">*</span>' : "";
  const type = c.type || "text";
  if (type === "checkbox") {
    return `<div class="champ case"${si}><label><input type="checkbox" id="${id}" name="${c.id}"${c.defaut ? " checked" : ""}> ${esc(c.label)}</label></div>`;
  }
  let input;
  if (type === "select") {
    input = `<select id="${id}" name="${c.id}">${c.options.map((o) => `<option value="${esc(o.v)}">${esc(o.l)}</option>`).join("")}</select>`;
  } else if (type === "textarea") {
    input = `<textarea id="${id}" name="${c.id}" rows="3" maxlength="${c.max || 600}"${req}></textarea>`;
  } else {
    const ac = { prenom: "given-name", nom: "family-name", adresse: "street-address", cp: "postal-code", ville: "address-level2" }[c.id];
    input = `<input type="${type === "date" ? "date" : "text"}" id="${id}" name="${c.id}" maxlength="${c.max || 120}"${req}${ac ? ` autocomplete="${ac}"` : ""}>`;
  }
  if (c.annuaire) {
    const conseil = c.annuaire === "auto"
      ? "Tapez le nom puis choisissez dans la liste : l'adresse se remplit toute seule."
      : `${c.aide} — pour une agence ou une société, choisissez-la dans la liste pour remplir l'adresse.`;
    return `<div class="champ recherche-org" data-annuaire="${c.annuaire}"><label for="${id}">${esc(c.label)}${etoile}</label>`
      + input.replace("<input ", '<input role="combobox" aria-autocomplete="list" aria-expanded="false" autocomplete="off" ')
      + `<ul class="suggestions" role="listbox" hidden></ul><small>${esc(conseil)}</small>`
      + `<div class="org-choisie" hidden></div></div>`;
  }
  return `<div class="champ"${si}><label for="${id}">${esc(c.label)}${etoile}</label>${input}${aide}</div>`;
}

function formulaire(m) {
  const groupes = [...new Set(m.champs.map((c) => c.groupe))];
  return groupes.map((g) => `
        <fieldset><legend>${esc(g)}</legend>
          ${m.champs.filter((c) => c.groupe === g).map(champHtml).join("\n          ")}
        </fieldset>`).join("");
}

const ENVOI = [
  ["Comment envoyer ma lettre ?", "Imprimez-la, signez-la, et envoyez-la en recommandé avec avis de réception. Le délai commence en général à la date de réception par le destinataire : gardez précieusement l'avis de réception."],
  ["Quelle adresse utiliser ?", "Utilisez l'adresse indiquée pour les résiliations ou les réclamations dans votre contrat, vos conditions générales ou sur vos factures. En cas de doute, contactez le service client."],
];

for (const m of MODELES) {
  const faq = [...m.page.conseils.map(([t, x]) => [t, x]), ...ENVOI];
  ecrire(`lettres/${m.id}.html`, gabarit({
    titre: `${m.titre} — lettre personnalisée | ${MARQUE}`,
    description: m.page.intro.slice(0, 155),
    chemin: `/lettres/${m.id}.html`,
    jsonld: faqJsonLd(faq),
    scripts: `<script src="/assets/generateur.js" defer></script>`,
    corps: `
<section class="titre-page">
  <div class="conteneur">
    <p class="fil"><a href="/">Accueil</a> › ${esc(m.categorie)}</p>
    <h1>${m.icone} ${esc(m.titre)}</h1>
    <p class="intro">${esc(m.page.intro)}</p>
  </div>
</section>
<section class="section generateur-zone">
  <div class="conteneur generateur" data-type="${m.id}" data-prix="${PRIX}">
    <form class="formulaire" novalidate autocomplete="on">
      ${formulaire(m)}
      <p class="mention-champs"><span class="requis">*</span> champs obligatoires</p>
    </form>
    <aside class="apercu-zone">
      <div class="apercu-tete"><b>Aperçu de votre lettre</b><span>gratuit</span></div>
      <div class="infos" hidden></div>
      <div class="alertes" hidden></div>
      <div class="feuille" aria-live="polite"><p class="vide">Commencez à remplir le formulaire : votre lettre apparaît ici.</p></div>
      <div class="achat">
        <p class="manque"></p>
        <button class="btn btn-achat" type="button">Obtenir ma lettre complète — ${PRIX}</button>
        <p class="petit">PDF prêt à imprimer · paiement sécurisé par carte · sans abonnement</p>
      </div>
    </aside>
  </div>
</section>
<section class="section clair">
  <div class="etroit">
    <h2>Ce qu'il faut savoir</h2>
    ${faqHtml(faq)}
    <p class="avertissement">Ce modèle est fourni à titre informatif et ne constitue pas un conseil juridique. Vérifiez qu'il correspond à votre situation et aux conditions de votre contrat.</p>
  </div>
</section>`,
  }));
}

// ---------------------------------------------------------------- commande, légal, sitemap

ecrire("commande.html", gabarit({
  titre: `Votre lettre — ${MARQUE}`, description: "Téléchargez votre lettre.", chemin: "/commande.html", noindex: true,
  scripts: `<script src="/assets/commande.js" defer></script>`,
  corps: `<section class="section"><div class="etroit"><h1>Votre lettre</h1><div id="commande"><p>Vérification de votre paiement…</p></div></div></section>`,
}));

const e = EDITEUR;
const pageTexte = (fichier, titre, html) => ecrire(fichier, gabarit({
  titre: `${titre} — ${MARQUE}`, description: titre, chemin: `/${fichier}`,
  corps: `<section class="section"><div class="etroit texte"><h1>${titre}</h1>${html}</div></section>`,
}));

pageTexte("mentions-legales.html", "Mentions légales", `
<h2>Éditeur du site</h2><p>${e.nom}<br>${e.statut}<br>${e.adresse}<br>Contact : ${e.email}</p>
<h2>Hébergement</h2><p>Netlify, Inc. — 512 2nd Street, Suite 200, San Francisco, CA 94107, États-Unis.</p>
<h2>Paiement</h2><p>Les paiements par carte sont traités par SumUp, prestataire de paiement agréé. Aucune donnée bancaire ne transite par ce site. ${e.tva}.</p>
<h2>Nature du service</h2><p>${MARQUE} est un service de génération de lettres à partir de modèles fondés sur le droit français, destinés aux contrats soumis au droit français. Il ne fournit pas de conseil juridique et n'est affilié à aucun des organismes, entreprises ou administrations cités.</p>`);

pageTexte("cgv.html", "Conditions générales de vente", `
<h2>Service</h2><p>${MARQUE} permet de générer une lettre personnalisée au format PDF, à partir des informations saisies par l'utilisateur et de modèles rédigés par l'éditeur. L'aperçu est gratuit ; la lettre complète est payante.</p>
<h2>Prix et paiement</h2><p>Le prix est de ${PRIX} par lettre. ${e.tva}. Le paiement s'effectue par carte bancaire sur la page sécurisée de SumUp.</p>
<h2>Fourniture</h2><p>La lettre est téléchargeable immédiatement après la confirmation du paiement, sur une page de commande personnelle dont le lien est aussi envoyé par e-mail. Le lien est valable 30 jours.</p>
<h2>Droit de rétractation</h2><p>Conformément à l'article VI.53, 13° du Code de droit économique belge et à l'article L221-28 du Code de la consommation français, le droit de rétractation ne peut être exercé pour un contenu numérique fourni sur un support immatériel dont l'exécution a commencé, avec l'accord exprès du consommateur, avant la fin du délai de rétractation. En validant sa commande, l'utilisateur demande la fourniture immédiate de la lettre et reconnaît perdre son droit de rétractation.</p>
<h2>Responsabilité</h2><p>Les modèles sont rédigés avec soin et mis à jour régulièrement, mais ne constituent pas un conseil juridique. L'utilisateur reste responsable des informations saisies, de l'adéquation de la lettre à sa situation et à son contrat, ainsi que de son envoi dans les délais. En cas de doute, il lui appartient de consulter un professionnel du droit.</p>
<h2>Réclamations</h2><p>Pour toute question ou réclamation : ${e.email}. En cas de lettre inutilisable du fait d'une erreur du service, la commande est remboursée.</p>
<h2>Médiation</h2><p>En cas de litige non résolu, le consommateur peut s'adresser gratuitement au Service de Médiation pour le Consommateur (mediationconsommateur.be) ou, s'il réside dans un autre pays de l'Union européenne, au Centre Européen des Consommateurs de son pays.</p>`);

pageTexte("confidentialite.html", "Données personnelles", `
<h2>Données collectées</h2><p>Pour rédiger votre lettre : vos nom, prénom, adresse, les coordonnées du destinataire et les informations du contrat que vous saisissez. Pour vous livrer : votre adresse e-mail. Nous ne collectons aucune donnée bancaire (le paiement est traité par SumUp).</p>
<h2>Pourquoi</h2><p>Uniquement pour générer votre lettre et vous la transmettre (exécution du contrat). Elles ne sont jamais revendues ni utilisées à des fins publicitaires.</p>
<h2>Combien de temps</h2><p>Les informations de l'aperçu ne sont pas enregistrées. Celles d'une commande sont effacées automatiquement 30 jours après le paiement, ou 2 jours après si le paiement n'est pas finalisé. La preuve de paiement (date, montant, référence) est conservée par notre prestataire de paiement, conformément à ses obligations légales.</p>
<h2>Prestataires</h2><p>Hébergement : Netlify. Paiement : SumUp. Envoi de l'e-mail de livraison : Resend.</p>
<h2>Vos droits</h2><p>Vous pouvez demander l'accès, la rectification ou l'effacement de vos données en écrivant à ${e.email}. Vous pouvez aussi saisir l'Autorité de protection des données (autoriteprotectiondonnees.be) ou, si vous résidez en France, la CNIL (cnil.fr).</p>
<p>Ce site n'utilise pas de cookies publicitaires ni de traceurs.</p>`);

ecrire("404.html", gabarit({
  titre: `Page introuvable — ${MARQUE}`, description: "Page introuvable", chemin: "/404.html", noindex: true,
  corps: `<section class="section"><div class="etroit"><h1>Page introuvable</h1><p><a class="btn" href="/">Voir toutes les lettres</a></p></div></section>`,
}));

const urls = ["/", ...MODELES.map((m) => `/lettres/${m.id}.html`), "/cgv.html", "/mentions-legales.html", "/confidentialite.html"];
const jour = new Date().toISOString().slice(0, 10);
ecrire("sitemap.xml", `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((u) => `  <url><loc>${SITE_URL}${u}</loc><lastmod>${jour}</lastmod></url>`).join("\n")}
</urlset>
`);
ecrire("robots.txt", `User-agent: *\nAllow: /\nDisallow: /commande.html\nSitemap: ${SITE_URL}/sitemap.xml\n`);
