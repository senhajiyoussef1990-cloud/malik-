// Construit les pages HTML du site à partir des modèles de lettres, pour chaque pays et chaque langue.
// Usage : node outils/construire_site.mjs
// Pages produites :
//   /, /nl/, /en/            accueil (liste des services) et pages légales, une par langue
//   /{pays}-{langue}/lettres/ une page par lettre ; le pays se choisit sur la page de la lettre
//   /{pays}-{langue}/commande.html  page de commande après paiement
import { mkdirSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import {
  LANGUES, MAJ_JURIDIQUE, MARQUE, MODELES, modelesDu, PAR_ID, PAYS, PRIX_ENVOI_EMAIL, PRIX_LETTRE, rediger, t, valider,
} from "../netlify/functions/_lib/modeles.mjs";
import { ENTREPRISES } from "../netlify/functions/_lib/entreprises.mjs";
import { lettreEnPdf } from "../netlify/functions/_lib/pdf.mjs";
import { degrees, PDFDocument, rgb, StandardFonts } from "pdf-lib";

const ICI = dirname(fileURLToPath(import.meta.url));
const RACINE = join(ICI, "..", "site");

// ---------------------------------------------------------------- À PERSONNALISER
const SITE_URL = process.env.SITE_URL || "https://stopcontract.net";
// ⚠️ À COMPLÉTER avant d'ouvrir le site
const EDITEUR = {
  nom: "SYOR & CO SRL",
  bce: "0805.346.062",
  rpm: "RPM Bruxelles",
  adresse: "Boulevard Léopold II 27, 1080 Molenbeek-Saint-Jean, Belgique",
  email: "contact@stopcontract.net",
  tva: "BE 0805.346.062",
};
// ----------------------------------------------------------------

/** Textes utilisés par les scripts du navigateur (generateur.js, commande.js) : extraits de leurs T("…"). */
const TEXTES_JS = ["generateur.js", "commande.js"].flatMap((f) =>
  [...readFileSync(join(RACINE, "assets", f), "utf8").matchAll(/\bT\("((?:[^"\\]|\\.)*)"/g)].map((m) => JSON.parse(`"${m[1]}"`)));

const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
export { MARQUE };
const prix = (lg, montant = PRIX_LETTRE) => (lg === "en" ? `€${montant.toFixed(2)}` : `${montant.toFixed(2).replace(".", ",")} €`);
const mois = (lg) => { const [a, m] = MAJ_JURIDIQUE.split("-"); return t(lg, "{mois} {annee}", { mois: ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"].map((x) => t(lg, x))[+m - 1], annee: a }); };

const ecrire = (chemin, html) => {
  const f = join(RACINE, chemin);
  mkdirSync(dirname(f), { recursive: true });
  writeFileSync(f, html);
};

/**
 * Services proposés sur l'accueil, avec la lettre correspondante dans chaque pays.
 * `proche` : lettre à proposer dans l'autre pays quand le service n'y existe pas.
 */
const SERVICES = [
  { categorie: "Abonnements", icone: "📡", court: "Internet, TV, téléphone fixe", desc: "Box, décodeur, ligne fixe", fr: "box-internet", be: "be-telecom", nl: "nl-telecom" },
  { categorie: "Abonnements", icone: "📱", court: "Forfait mobile / GSM", desc: "Abonnement de téléphone mobile", fr: "forfait-mobile", be: "be-telecom", nl: "nl-telecom" },
  { categorie: "Abonnements", icone: "⚡", court: "Électricité / gaz", desc: "Contrat d'énergie, déménagement", fr: "electricite-gaz", be: "be-energie", nl: "nl-energie" },
  { categorie: "Abonnements", icone: "🏋️", court: "Salle de sport", desc: "Club de fitness, abonnement sportif", fr: "salle-de-sport", be: "be-salle-de-sport", nl: "nl-sportschool" },
  { categorie: "Abonnements", icone: "🔁", court: "Abonnement reconduit", desc: "Magazine, streaming, logiciel…", fr: "abonnement", be: null, nl: "nl-abonnement" },
  { categorie: "Abonnements", icone: "🏦", court: "Compte bancaire", desc: "Clôture de compte", fr: "compte-bancaire", be: null, nl: null },
  { categorie: "Assurances", icone: "📅", court: "Assurance à l'échéance", desc: "Auto, habitation, familiale…", fr: "assurance-echeance", be: "be-assurance", nl: "nl-verzekering" },
  { categorie: "Assurances", icone: "🚗", court: "Assurance auto / habitation après 1 an", desc: "Loi Hamon", fr: "assurance-hamon", be: null, nl: "nl-verzekering", proche: { be: "be-assurance" } },
  { categorie: "Assurances", icone: "🩺", court: "Mutuelle santé", desc: "Après un an d'adhésion", fr: "mutuelle", be: null, nl: null },
  { categorie: "Assurances", icone: "💍", court: "Assurance : déménagement, mariage, retraite…", desc: "Changement de situation", fr: "assurance-situation", be: null, nl: null, proche: { be: "be-assurance", nl: "nl-verzekering" } },
  { categorie: "Assurances", icone: "🔑", court: "Assurance auto après vente", desc: "Véhicule vendu", fr: "assurance-vente-vehicule", be: null, nl: null, proche: { be: "be-assurance", nl: "nl-verzekering" } },
  { categorie: "Logement", icone: "🏠", court: "Préavis de départ du logement", desc: "Congé ou renon du locataire", fr: "conge-locataire", be: "be-renon-bail", nl: "nl-huur-opzeggen" },
  { categorie: "Logement", icone: "💶", court: "Dépôt / garantie locative", desc: "Récupérer votre garantie", fr: "depot-garantie", be: "be-garantie-locative", nl: "nl-borg" },
  { categorie: "Achats", icone: "↩️", court: "Rétractation (14 jours)", desc: "Achat en ligne ou à domicile", fr: "retractation", be: "be-retractation", nl: "nl-herroeping" },
  { categorie: "Achats", icone: "🔧", court: "Produit en panne ou défectueux", desc: "Garantie légale de 2 ans", fr: "garantie-conformite", be: "be-garantie-conformite", nl: "nl-garantie" },
  { categorie: "Achats", icone: "💳", court: "Prélèvement après résiliation", desc: "Contester un prélèvement", fr: "contestation-prelevement", be: null, nl: null },
];
/** Lettre équivalente dans l'autre pays (ou null). */
const equivalent = (id, pays) => {
  const s = SERVICES.find((x) => x[PAYS_DE[id]] === id);
  return s ? (s[pays] || s.proche?.[pays] || null) : null;
};
const PAYS_DE = {};

const COMBINAISONS = Object.entries(PAYS).flatMap(([pays, p]) => p.langues.map((langue) => ({ pays, langue, dossier: `${pays}-${langue}` })));
for (const p of Object.keys(PAYS)) for (const m of modelesDu(p)) PAYS_DE[m.id] = p;
/** Accueil d'une langue : /, /nl/, /en/ */
const lienEntreprise = (pays, lg, id) => `/${pays}-${lg}/resilier/${id}.html`;
const entreprisesDe = (pays, lettre) => ENTREPRISES.filter((e) => e.pays === pays && (!lettre || e.lettre === lettre));

const accueilDe = (lg) => (lg === "fr" ? "/" : `/${lg}/`);
/** Pays proposé par défaut tant que le visiteur n'a rien choisi. */
const paysParDefaut = (lg) => (lg === "nl" ? "nl" : "fr");
const lienLettre = (pays, lg, id) => `/${pays}-${lg}/lettres/${id}.html`;

// ---------------------------------------------------------------- gabarit

function gabarit({ c, titre, description, corps, chemin, alternatives, pays = null, noindex = false, scripts = "", jsonld = "" }) {
  // c.langue : langue de l'interface ; pays : pays de la page (lettre, commande) ou null (accueil, pages légales)
  // alternatives : { langue: chemin } pour le choix de langue ; pays : { pays: chemin ou null } pour le choix du pays
  const T = (s, v) => t(c.langue, s, v);
  const A = accueilDe(c.langue);
  const langues = Object.keys(LANGUES).map((lg) => `<a href="${alternatives?.[lg] || accueilDe(lg)}" hreflang="${lg}"${lg === c.langue ? ' class="actif" aria-current="true"' : ""}>${lg.toUpperCase()}</a>`).join("");
  const choixPays = Object.keys(PAYS).map((p) => {
    const nom = `${drapeau(p)} <span class="nom-pays">${esc(T(PAYS[p].nom))}</span>`;
    if (!pays) return `<button type="button" class="pays-btn" data-choisir-pays="${p}" aria-pressed="false">${nom}</button>`;
    if (p === pays.actuel) return `<span class="pays-btn actif" aria-current="true">${nom}</span>`;
    return pays[p] ? `<a class="pays-btn" href="${pays[p]}" data-choisir-pays="${p}">${nom}</a>`
      : `<span class="pays-btn indispo" title="${esc(T("Non disponible pour ce pays"))}">${nom}</span>`;
  }).join("");
  const hreflang = alternatives
    ? Object.entries(alternatives).map(([lg, u]) => `<link rel="alternate" hreflang="${lg}" href="${SITE_URL}${u}">`).join("\n  ")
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
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="${esc(MARQUE)}">
  <meta property="og:image" content="${SITE_URL}/assets/partage.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  ${noindex ? "" : `<meta property="og:url" content="${SITE_URL}${chemin}">`}
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><rect width='100' height='100' rx='14' fill='%23d1281f'/><rect x='20' y='41' width='60' height='18' fill='white'/></svg>">
  <link rel="preload" href="/assets/polices/archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/style.css">
  ${jsonld}
</head>
<body>
<header class="entete">
  <div class="conteneur">
    <a class="logo" href="${A}" aria-label="${esc(MARQUE)}"><span class="logo-stop">${esc(MARQUE.slice(0, 4))}</span>${esc(MARQUE.slice(4))}</a>
    <nav class="nav">
      <a href="${A}#lettres">${esc(T("Toutes les lettres"))}</a>
      <a href="${A}#faq">${esc(T("FAQ"))}</a>
    </nav>
    <div class="reglages">
      <div class="choix-pays" role="group" aria-label="${esc(T("Pays de la lettre"))}">${choixPays}</div>
      <div class="choix-langue" role="group" aria-label="Langue · Taal · Language">${langues}</div>
    </div>
  </div>
</header>
<main>
${corps}
</main>
<footer class="pied">
  <div class="conteneur">
    <div>© <span id="annee"></span> ${esc(MARQUE)} — ${esc(T("modèles de lettres mis à jour en {date}.", { date: mois(c.langue) }))}
      <details class="infos-legales"><summary>${esc(T("Informations légales"))}</summary>
        <small>${esc(T("{marque} est un service de {societe}, BCE {bce}, {adresse}.", { marque: MARQUE, societe: EDITEUR.nom, bce: EDITEUR.bce, adresse: EDITEUR.adresse }))} <a href="mailto:${EDITEUR.email}">${EDITEUR.email}</a></small>
        <small>${esc(T("Service indépendant de rédaction de lettres. Nous ne sommes affiliés à aucun des organismes cités et ne fournissons pas de conseil juridique."))}</small>
      </details></div>
    <div class="liens-pied">
      <a href="${A}mentions-legales.html">${esc(T("Mentions légales"))}</a>
      <a href="${A}cgv.html">${esc(T("CGV"))}</a>
      <a href="${A}confidentialite.html">${esc(T("Données personnelles"))}</a>
    </div>
  </div>
</footer>
<script>
document.getElementById("annee").textContent = new Date().getFullYear();
// Mesure d'audience sans cookie : la page vue et le site d'où vient le visiteur, rien d'autre
try {
  if (!navigator.webdriver && location.hostname !== "localhost") {
    var src = ""; try { var h = new URL(document.referrer).hostname; if (h !== location.hostname) src = h; } catch (x) {}
    navigator.sendBeacon("/api/stat", JSON.stringify({ e: "vue", p: location.pathname, s: src }));
  }
} catch (x) {}
// Pays choisi par le visiteur : retenu dans ce navigateur, modifiable en haut à droite
document.addEventListener("click", function (e) {
  var b = e.target.closest && e.target.closest("[data-choisir-pays]");
  if (b) { try { localStorage.setItem("pays", b.dataset.choisirPays); } catch (x) {} }
});
</script>
${scripts}
</body>
</html>
`;
}

// Petits drapeaux dessinés (les drapeaux emoji ne s'affichent pas sous Windows)
const COULEURS_DRAPEAU = {
  fr: ["v", "#0055a4", "#ffffff", "#ef4135"],
  be: ["v", "#000000", "#fdda24", "#ef3340"],
  nl: ["h", "#ae1c28", "#ffffff", "#21468b"],
};
function drapeau(p) {
  const [sens, ...c] = COULEURS_DRAPEAU[p];
  const bandes = c.map((coul, i) => sens === "v"
    ? `<rect x="${i}" y="0" width="1" height="2" fill="${coul}"/>`
    : `<rect x="0" y="${(i * 2) / 3}" width="3" height="${2 / 3}" fill="${coul}"/>`).join("");
  return `<svg class="drapeau" viewBox="0 0 3 2" width="18" height="12" aria-hidden="true" focusable="false">${bandes}</svg>`;
}

// Illustration de l'accueil : une lettre tamponnée « STOP »
const ILLUSTRATION = `<svg class="illus" viewBox="0 0 440 380" aria-hidden="true" focusable="false">
  <g transform="rotate(-6 210 190)">
    <rect x="96" y="22" width="250" height="330" fill="#000" opacity=".18" transform="translate(10 12)"/>
    <rect x="96" y="22" width="250" height="330" fill="#fff"/>
    <rect x="250" y="52" width="66" height="7" fill="#cfccc5"/><rect x="270" y="66" width="46" height="7" fill="#cfccc5"/>
    <rect x="126" y="52" width="74" height="7" fill="#141414"/><rect x="126" y="66" width="56" height="7" fill="#cfccc5"/><rect x="126" y="80" width="64" height="7" fill="#cfccc5"/>
    <rect x="216" y="114" width="100" height="7" fill="#141414"/><rect x="216" y="128" width="80" height="7" fill="#cfccc5"/><rect x="216" y="142" width="90" height="7" fill="#cfccc5"/>
    <rect x="126" y="178" width="120" height="8" fill="#141414"/>
    <rect x="126" y="202" width="190" height="6" fill="#cfccc5"/><rect x="126" y="216" width="176" height="6" fill="#cfccc5"/><rect x="126" y="230" width="186" height="6" fill="#cfccc5"/><rect x="126" y="244" width="120" height="6" fill="#cfccc5"/>
    <rect x="126" y="266" width="190" height="6" fill="#cfccc5"/><rect x="126" y="280" width="150" height="6" fill="#cfccc5"/>
    <path d="M128 318c10-14 18-16 20-6s-6 16 4 8 14-16 20-8 6 10 16 2 12-8 22-4" fill="none" stroke="#141414" stroke-width="3" stroke-linecap="round"/>
  </g>
  <g transform="translate(300 262) rotate(-14)" fill="none" stroke="#141414">
    <rect x="-106" y="-48" width="212" height="96" rx="10" stroke-width="7"/>
    <rect x="-92" y="-35" width="184" height="70" rx="5" stroke-width="2.5"/>
    <text x="0" y="22" text-anchor="middle" fill="#141414" stroke="none" font-family="Archivo, sans-serif" font-size="54" font-weight="800" font-stretch="108%" letter-spacing="3">STOP</text>
  </g>
</svg>`;

const faqHtml = (liste) => liste.map(([q, r]) => `<details><summary>${esc(q)}</summary><p>${esc(r)}</p></details>`).join("\n    ");
const faqJsonLd = (liste) => `<script type="application/ld+json">${JSON.stringify({
  "@context": "https://schema.org", "@type": "FAQPage",
  mainEntity: liste.map(([q, r]) => ({ "@type": "Question", name: q, acceptedAnswer: { "@type": "Answer", text: r } })),
}).replace(/</g, "\\u003c")}</script>`;

// ---------------------------------------------------------------- textes par pays

function faqGenerale(lg) {
  const T = (s, v) => t(lg, s, v);
  return [
    [T("Combien ça coûte ?"), T("L'aperçu est gratuit. Pour télécharger votre lettre complète en PDF, prête à imprimer, c'est {prix}, payés une seule fois. Pas d'abonnement, rien d'autre à payer.", { prix: prix(lg) })],
    [T("Est-ce un abonnement ?"), T("Non. Vous payez une seule fois, {prix} ou {prixEmail} selon l'option choisie, et c'est tout. Nous n'enregistrons pas votre carte bancaire : nous ne pouvons rien prélever d'autre, ni maintenant ni plus tard.", { prix: prix(lg), prixEmail: prix(lg, PRIX_ENVOI_EMAIL) })],
    [T("Puis-je résilier gratuitement moi-même ?"), T("Oui. Vous pouvez écrire vous-même à l'entreprise, ou résilier depuis votre espace client quand elle le permet. En Belgique, si vous changez d'opérateur internet ou télé, Easy Switch permet au nouvel opérateur de résilier l'ancien contrat pour vous, gratuitement. StopContract vous fait gagner du temps : une lettre complète qui cite les bons textes de loi, l'adresse de l'entreprise trouvée pour vous, et si vous le souhaitez l'envoi par e-mail avec preuve d'envoi.")],
    [T("Puis-je remplir le formulaire avec ma facture ?"), T("Oui : prenez en photo une facture ou votre contrat (ou envoyez le PDF). Notre assistant lit vos nom, adresse, numéro de client et les coordonnées de l'entreprise, et remplit le formulaire. Vous vérifiez avant de continuer. Le document n'est pas conservé.")],
    [T("Pouvez-vous envoyer la lettre pour moi ?"), T("Oui, pour la plupart des lettres : pour {prix}, nous l'envoyons par e-mail à l'entreprise, en votre nom, et vous recevez aussitôt la preuve d'envoi et le PDF. Pour les lettres qui doivent légalement partir en recommandé (préavis de location, par exemple), seul le téléchargement est proposé.", { prix: prix(lg, PRIX_ENVOI_EMAIL) })],
    [T("Pour quels pays ?"), T("La Belgique, la France et les Pays-Bas. Vous choisissez le pays en préparant votre lettre, et vous pouvez le changer à tout moment en haut à droite : la lettre suit alors la loi de ce pays.")],
    [T("Comment j'envoie ma lettre ?"), T("Imprimez-la, signez-la et envoyez-la en recommandé : en Belgique par envoi recommandé bpost, en France en lettre recommandée avec avis de réception, aux Pays-Bas en envoi recommandé PostNL (aangetekend). Gardez la preuve de dépôt : c'est votre preuve.")],
    [T("Dans quelle langue est la lettre ?"), T("Pour la Belgique, en français ou en néerlandais, au choix. Pour la France, en français, et pour les Pays-Bas, en néerlandais : c'est la langue attendue par les entreprises de ces pays, quelle que soit la langue du site.")],
    [T("Est-ce valable juridiquement ?"), T("Nos modèles citent les textes de loi en vigueur et sont mis à jour régulièrement. Ils restent des modèles : vérifiez qu'ils correspondent à votre situation et à votre contrat. En cas de doute ou de litige important, consultez un professionnel du droit ou une association de consommateurs.")],
    [T("Que faites-vous de mes informations ?"), T("Elles servent uniquement à rédiger votre lettre. Elles sont effacées automatiquement de nos serveurs 30 jours après l'achat (2 jours si vous ne finalisez pas l'achat). Elles ne sont jamais revendues.")],
    [T("Le paiement est-il sécurisé ?"), T("Oui : vous payez par carte sur la page sécurisée de notre prestataire de paiement SumUp. Nous ne voyons jamais vos coordonnées bancaires.")],
  ];
}

// ---------------------------------------------------------------- accueil d'une langue : la liste des services

function accueil(lg) {
  const T = (s, v) => t(lg, s, v);
  const P = prix(lg);
  const faq = faqGenerale(lg);
  const defaut = paysParDefaut(lg);
  const categories = [...new Set(SERVICES.map((s) => s.categorie))];
  const cartes = categories.map((cat) => `
    <div class="bloc-cat">
    <h3 class="categorie">${esc(T(cat))}</h3>
    <div class="grille-lettres">
      ${SERVICES.filter((s) => s.categorie === cat).map((s) => {
        const liens = Object.fromEntries(Object.keys(PAYS).map((p) => [p, s[p] ? lienLettre(p, lg, s[p]) : ""]));
        const seul = Object.keys(PAYS).filter((p) => s[p]);
        const dispo = seul.length < Object.keys(PAYS).length
          ? `<em class="seul-pays">${esc(T("Disponible pour : {pays}", { pays: seul.map((p) => T(PAYS[p].nom)).join(", ") }))}</em>` : "";
        return `
      <a class="carte-lettre" href="${liens[defaut] || liens[seul[0]]}" ${Object.entries(liens).map(([p, u]) => `data-${p}="${u}"`).join(" ")}>
        <span><b>${esc(T(s.court))}</b><small>${esc(T(s.desc))}</small>${dispo}</span>
      </a>`;
      }).join("")}
    </div>
    </div>`).join("");
  const alternatives = Object.fromEntries(Object.keys(LANGUES).map((l) => [l, accueilDe(l)]));
  ecrire(`${accueilDe(lg).slice(1)}index.html`, gabarit({
    c: { langue: lg }, alternatives, chemin: accueilDe(lg), jsonld: faqJsonLd(faq),
    titre: `${MARQUE} — ${T("Lettres de résiliation personnalisées pour la Belgique, la France et les Pays-Bas")}`,
    description: T("Générez votre lettre de résiliation personnalisée en 2 minutes : télécom, énergie, assurance, logement, achats. Aperçu gratuit, PDF prêt à envoyer pour {prix}.", { prix: P }),
    scripts: `<script>
(function () {
  // Les cartes mènent à la lettre du pays choisi (France ou Belgique)
  var PAYS = ${JSON.stringify(Object.keys(PAYS))}, defaut = ${JSON.stringify(defaut)}, pays;
  try { pays = localStorage.getItem("pays"); } catch (e) {}
  if (PAYS.indexOf(pays) < 0) { // pas encore choisi : on devine d'après la langue du navigateur (fr-BE, nl-NL…)
    pays = defaut;
    (navigator.languages || [navigator.language || ""]).some(function (l) {
      var r = String(l).split("-")[1]; r = r && r.toLowerCase();
      if (PAYS.indexOf(r) >= 0) { pays = r; return true; }
    });
  }
  function appliquer(p) {
    document.querySelectorAll("[data-choisir-pays]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.choisirPays === p)); });
    document.querySelectorAll(".carte-lettre").forEach(function (a) {
      if (a.dataset[p]) a.href = a.dataset[p];
      a.classList.toggle("autre-pays", !a.dataset[p]);
    });
  }
  appliquer(pays);
  document.querySelectorAll("[data-choisir-pays]").forEach(function (b) {
    b.addEventListener("click", function () { appliquer(b.dataset.choisirPays); });
  });
  // Recherche : filtre les lettres et les entreprises pendant la frappe
  var q = document.getElementById("q"), vide = document.querySelector(".recherche-vide");
  function norm(t) { return String(t).toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, ""); }
  function filtrer() {
    var mots = norm(q.value).split(/\s+/).filter(Boolean), total = 0;
    function ok(el) { var t = norm(el.textContent); return mots.every(function (m) { return t.indexOf(m) >= 0; }); }
    [[".bloc-cat", ".carte-lettre"], [".colonnes-entreprises > div", "li"]].forEach(function (r) {
      document.querySelectorAll(r[0]).forEach(function (bloc) {
        var n = 0;
        bloc.querySelectorAll(r[1]).forEach(function (el) { var v = ok(el); el.hidden = !v; if (v) n++; });
        bloc.hidden = !n; total += n;
      });
    });
    ["lettres", "entreprises"].forEach(function (id) {
      var sec = document.getElementById(id);
      sec.hidden = mots.length > 0 && !sec.querySelector(id === "lettres" ? ".carte-lettre:not([hidden])" : "li:not([hidden])");
    });
    document.getElementById("lettres").classList.toggle("en-recherche", mots.length > 0);
    vide.hidden = !mots.length || total > 0;
    if (!total && mots.length) document.getElementById("lettres").hidden = false, document.querySelectorAll(".bloc-cat, .carte-lettre").forEach(function (el) { el.hidden = false; });
  }
  q.addEventListener("input", filtrer);
  q.addEventListener("keydown", function (e) {
    if (e.key !== "Enter") return;
    var l = document.querySelector("#lettres:not([hidden]) .carte-lettre:not([hidden]), #entreprises:not([hidden]) li:not([hidden]) a");
    if (l && q.value.trim()) location.href = l.href;
  });
})();
</script>`,
    corps: `
<section class="heros">
  <div class="conteneur heros-grille">
    <div>
      <h1>${esc(T("Préparez votre lettre de résiliation en ligne. On l'envoie pour vous."))}</h1>
      <p>${esc(T("Abonnement, assurance, logement, achat : choisissez votre lettre ci-dessous et remplissez quelques champs. Téléchargez-la en PDF pour {prix}, ou nous l'envoyons par e-mail à l'entreprise, avec preuve d'envoi, pour {prixEmail}.", { prix: P, prixEmail: prix(lg, PRIX_ENVOI_EMAIL) }))}</p>
      <p class="sans-abo">${esc(T("Paiement unique. Aucun abonnement, aucune carte enregistrée."))}</p>
      <form class="recherche" role="search" onsubmit="return false">
        <label for="q" class="visuel-cache">${esc(T("Rechercher une lettre ou une entreprise"))}</label>
        <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" focusable="false"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>
        <input id="q" type="search" autocomplete="off" placeholder="${esc(T("Ex. : Proximus, salle de sport…"))}">
      </form>
      <p class="recherche-vide" hidden>${esc(T("Aucun résultat. Choisissez la lettre la plus proche ci-dessous : vous pourrez indiquer n'importe quelle entreprise."))}</p>
    </div>
    ${ILLUSTRATION}
  </div>
</section>
<section class="liste-lettres" id="lettres">
  <div class="conteneur">
    <h2>${esc(T("Quelle lettre voulez-vous envoyer ?"))}</h2>
    <div class="colonnes-lettres">${cartes}
    </div>
    <ul class="garanties"><li>${esc(T("Belgique, France et Pays-Bas"))}</li><li>${esc(T("Textes de loi à jour"))}</li><li>${esc(T("Adresse trouvée automatiquement"))}</li><li>${esc(T("Données effacées après 30 jours"))}</li></ul>
  </div>
</section>
<section class="section entreprises" id="entreprises">
  <div class="conteneur">
    <h2>${esc(T("Lettre déjà remplie pour ces entreprises"))}</h2>
    <div class="colonnes-entreprises">${Object.keys(PAYS).map((p) => `
      <div><h3 class="categorie">${drapeau(p)} ${esc(T(PAYS[p].nom))}</h3>
      <ul class="liste-entreprises">${entreprisesDe(p).slice().sort((x, y) => x.titre.localeCompare(y.titre, "fr")).map((x) => `<li><a href="${lienEntreprise(p, PAYS[p].langues.includes(lg) ? lg : PAYS[p].langues[0], x.id)}">${esc(x.titre)}</a></li>`).join("")}</ul></div>`).join("")}
    </div>
  </div>
</section>
<section class="section nuit" id="comment">
  <div class="conteneur">
    <h2>${esc(T("Comment ça marche ?"))}</h2>
    <div class="etapes">
      <div class="etape"><h3>${esc(T("Remplissez"))}</h3><p>${esc(T("Choisissez votre lettre et répondez à quelques questions simples. L'aperçu se met à jour en direct."))}</p></div>
      <div class="etape"><h3>${esc(T("Téléchargez"))}</h3><p>${esc(T("Payez {prix} par carte et téléchargez aussitôt votre lettre en PDF, complète et prête à imprimer.", { prix: P }))}</p></div>
      <div class="etape"><h3>${esc(T("Envoyez"))}</h3><p>${esc(T("Envoyez-la en recommandé, ou laissez-nous l'envoyer par e-mail à l'entreprise pour {prix}, avec preuve d'envoi.", { prix: prix(lg, PRIX_ENVOI_EMAIL) }))}</p></div>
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
  const demi = ["prenom", "nom", "cp", "ville", "lieu"].includes(ch.id) || type === "date" ? " demi" : "";
  return `<div class="champ${demi}"${si}><label for="${id}">${esc(T(ch.label))}${etoile}</label>${input}${aide}</div>`;
}

function formulaire(c, m) {
  const T = (s, v) => t(c.langue, s, v);
  const autres = Object.keys(PAYS).map((p) => {
    const nom = `${drapeau(p)} ${esc(T(PAYS[p].nom))}`;
    if (p === c.pays) return `<button type="button" class="pays-btn actif" data-choisir-pays="${p}" aria-pressed="true">${nom}</button>`;
    const eq = equivalent(m.id, p);
    return eq ? `<a class="pays-btn" href="${lienLettre(p, c.langue, eq)}" data-choisir-pays="${p}">${nom}</a>`
      : `<span class="pays-btn indispo">${nom}<small>${esc(T("Non disponible pour ce pays"))}</small></span>`;
  }).join("");
  let html = `
        <fieldset class="pays-lettre" data-pays="${c.pays}"><legend>${esc(T("Pays de la lettre"))}</legend>
          <p class="question-pays">${esc(T("Pour quel pays est votre lettre ?"))}</p>
          <div class="boutons-pays">${autres}</div>
          <small>${esc(T("La lettre suit la loi du pays du destinataire. Vous pouvez aussi changer de pays en haut à droite."))}</small>
        </fieldset>`;
  if (m.langues.length > 1) {
    const defaut = m.langues.includes(c.langue) ? c.langue : m.langues[0];
    html += `
        <fieldset class="langue-lettre"><legend>${esc(T("Langue de la lettre"))}</legend>
          ${m.langues.map((lg) => `<label><input type="radio" name="_langue_lettre" value="${lg}"${lg === defaut ? " checked" : ""}> ${LANGUES[lg]}</label>`).join("\n          ")}
          <small>${esc(T("Utilisez la langue de votre contrat ou de la région du destinataire."))}</small>
        </fieldset>`;
  } else if (c.langue !== m.langues[0]) {
    html += `<p class="note-langue">${esc(T(m.langues[0] === "nl"
      ? "Votre lettre sera rédigée en néerlandais : c'est la langue attendue par les entreprises néerlandaises."
      : "Votre lettre sera rédigée en français : c'est la langue attendue par les entreprises françaises."))}</p>`;
  }
  html += `
        <div class="facture-bloc" hidden>
          <input type="file" accept="image/*,application/pdf" hidden>
          <button type="button" class="btn-facture"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" focusable="false"><path d="M6 2h8l5 5v15H6z M14 2v5h5" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M12.5 18v-7M9.5 14l3-3 3 3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg> ${esc(T("Remplir avec ma facture"))}</button>
          <small>${esc(T("Photo ou PDF d'une facture ou de votre contrat : nous remplissons le formulaire pour vous. Le document n'est pas conservé."))}</small>
          <p class="facture-etat" role="status" aria-live="polite"></p>
        </div>`;
  const groupes = [...new Set(m.champs.map((ch) => ch.groupe))];
  return html + groupes.map((g) => `
        <fieldset><legend>${esc(T(g))}</legend><div class="grille-champs">
          ${m.champs.filter((ch) => ch.groupe === g).map((ch) => champHtml(c, ch)).join("\n          ")}
        </div></fieldset>`).join("");
}

function pageLettre(c, m, e = null) {
  const T = (s, v) => t(c.langue, s, v);
  const P = prix(c.langue);
  const PE = prix(c.langue, PRIX_ENVOI_EMAIL);
  const parEmail = m.email
    ? [T("Pouvez-vous envoyer la lettre pour moi ?"), T("Oui : pour {prix}, nous envoyons la lettre par e-mail à l'adresse de l'entreprise que vous indiquez, en votre nom. Vous recevez aussitôt la preuve d'envoi (date, heure, destinataire) et la lettre en PDF, et l'entreprise vous répond directement. L'e-mail suffit pour la plupart des contrats ; si le vôtre exige un recommandé, choisissez plutôt le téléchargement.", { prix: PE })]
    : [T("Pouvez-vous envoyer la lettre pour moi ?"), T("Pas pour cette lettre : la loi exige un envoi recommandé, un e-mail ne suffirait pas. Téléchargez-la, signez-la et envoyez-la en recommandé.")];
  const envoi = c.pays !== "fr"
    ? [T("Comment envoyer ma lettre ?"), T("Imprimez-la, signez-la et envoyez-la par envoi recommandé. Gardez la preuve de dépôt.")]
    : [T("Comment envoyer ma lettre ?"), T("Imprimez-la, signez-la, et envoyez-la en recommandé avec avis de réception. Le délai commence en général à la date de réception par le destinataire : gardez précieusement l'avis de réception.")];
  const faq = [...m.page.conseils.map(([q, r]) => [T(q), T(r)]), envoi, parEmail,
    [T("Est-ce un abonnement ?"), m.email
      ? T("Non. Vous payez une seule fois, {prix} ou {prixEmail} selon l'option choisie, et c'est tout. Nous n'enregistrons pas votre carte bancaire : nous ne pouvons rien prélever d'autre, ni maintenant ni plus tard.", { prix: P, prixEmail: PE })
      : T("Non. Vous payez une seule fois {prix}, et c'est tout. Nous n'enregistrons pas votre carte bancaire : nous ne pouvons rien prélever d'autre, ni maintenant ni plus tard.", { prix: P })],
    [T("Quelle adresse utiliser ?"), c.pays === "nl"
      ? T("Indiquez l'adresse qui figure sur votre contrat ou vos factures : c'est souvent une adresse « Postbus » réservée au service clients.")
      : T("Le site propose l'adresse de la société dès que vous tapez son nom. Si votre contrat ou vos factures indiquent une adresse précise pour les résiliations, utilisez plutôt celle-là.")]];
  if (e) faq.unshift([T("Où envoyer ma lettre pour {nom} ?", { nom: e.titre }), [e.nom, e.service, e.adresse, `${e.cp} ${e.ville}`].filter(Boolean).join(", ") + ". "
    + (e.source === "resiliation" ? T("C'est l'adresse indiquée par l'entreprise pour les résiliations.") : T("C'est le siège social officiel de l'entreprise. Si votre contrat ou votre facture indique une autre adresse pour les résiliations, utilisez plutôt celle-là."))]);
  const lien = (lg) => (e ? lienEntreprise(c.pays, lg, e.id) : lienLettre(c.pays, lg, m.id));
  const chemin = lien(c.langue);
  const alternatives = Object.fromEntries(PAYS[c.pays].langues.map((lg) => [lg, lien(lg)]));
  const pays = { actuel: c.pays, ...Object.fromEntries(Object.keys(PAYS).map((p) => [p, p === c.pays ? null
    : (equivalent(m.id, p) ? lienLettre(p, c.langue, equivalent(m.id, p)) : null)])) };
  const textesJs = Object.fromEntries([...new Set(TEXTES_JS)].map((k) => [k, T(k)]));
  const titreH1 = e ? T("Résilier {nom}", { nom: e.titre }) : T(m.titre);
  const intro = e ? `${T("Votre lettre pour {nom}, avec l'adresse déjà remplie.", { nom: e.titre })} ${T(m.page.intro)}` : T(m.page.intro);
  const autres = e ? entreprisesDe(c.pays, m.id).filter((x) => x.id !== e.id) : entreprisesDe(c.pays, m.id);
  const blocEntreprises = autres.length ? `
<section class="section entreprises">
  <div class="conteneur">
    <h2>${esc(e ? T("Autres entreprises") : T("Lettre déjà remplie pour ces entreprises"))}</h2>
    <ul class="liste-entreprises">${autres.map((x) => `<li><a href="${lienEntreprise(c.pays, c.langue, x.id)}">${esc(T("Résilier {nom}", { nom: x.titre }))}</a></li>`).join("")}</ul>
    ${e ? `<p><a href="${lienLettre(c.pays, c.langue, m.id)}">${esc(T("Autre entreprise : lettre à compléter"))}</a></p>` : ""}
  </div>
</section>` : "";
  const entreprise = e ? esc(JSON.stringify({ organisme: e.nom, org_service: e.service, org_adresse: e.adresse, org_cp: e.cp, org_ville: e.ville, source: e.source })) : "";
  ecrire(chemin.slice(1), gabarit({
    c, alternatives, pays, chemin, jsonld: faqJsonLd(faq),
    titre: e ? `${T("{nom} : lettre de résiliation prête en 2 minutes", { nom: e.titre })} — ${MARQUE}` : `${T(m.titre)} — ${MARQUE}`,
    description: intro.slice(0, 155),
    scripts: `<script>window.TXT = ${JSON.stringify(textesJs).replace(/</g, "\\u003c")};</script>\n<script src="/assets/generateur.js" defer></script>`,
    corps: `
<section class="titre-page">
  <div class="conteneur">
    <p class="fil"><a href="${accueilDe(c.langue)}">${esc(T("Accueil"))}</a> › ${e ? `<a href="${lienLettre(c.pays, c.langue, m.id)}">${esc(T(m.titre))}</a>` : esc(T(m.categorie))} › ${drapeau(c.pays)} ${esc(T(PAYS[c.pays].nom))}</p>
    <h1>${esc(titreH1)}</h1>
    <p class="intro">${esc(intro)}</p>
  </div>
</section>
<section class="section generateur-zone">
  <div class="conteneur generateur" data-type="${m.id}" data-prix="${esc(P)}" data-prix-email="${m.email ? esc(PE) : ""}" data-langue="${c.langue}" data-pays="${c.pays}" data-dossier="${c.dossier}" data-accueil="${accueilDe(c.langue)}"${e ? ` data-entreprise="${entreprise}"` : ""}>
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
        <p class="sans-abo">${esc(T("Paiement unique. Aucun abonnement, aucune carte enregistrée."))}</p>
        <p class="petit">${esc(T("PDF prêt à imprimer · paiement sécurisé par carte"))}</p>
        ${m.email ? `<button type="button" class="option-email"><b>${esc(T("On l'envoie pour vous par e-mail — {prix}", { prix: PE }))}</b><span>${esc(T("Envoi à l'entreprise en votre nom, avec preuve d'envoi"))}</span></button>` : ""}
        <p class="petit"><a href="/assets/exemples/exemple-${c.pays}.pdf" target="_blank" rel="noopener">${esc(T("Voir un exemple de lettre complète (PDF)"))}</a></p>
      </div>
    </aside>
  </div>
</section>
${blocEntreprises}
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

function pageCommande(c) {
  const T = (s, v) => t(c.langue, s, v);
  const textesJs = Object.fromEntries([...new Set(TEXTES_JS)].map((k) => [k, T(k)]));
  ecrire(`${c.dossier}/commande.html`, gabarit({
    c, pays: { actuel: c.pays }, titre: `${T("Votre lettre")} — ${MARQUE}`, description: T("Votre lettre"), chemin: `/${c.dossier}/commande.html`, noindex: true,
    scripts: `<script>window.TXT = ${JSON.stringify(textesJs).replace(/</g, "\\u003c")};</script>\n<script src="/assets/commande.js" defer></script>`,
    corps: `<section class="section"><div class="etroit" data-langue="${c.langue}" data-dossier="${c.dossier}"><h1>${esc(T("Votre lettre"))}</h1><div id="commande"><p>${esc(T("Vérification de votre paiement…"))}</p></div></div></section>`,
  }));
}

function pagesLegales(lg) {
  const c = { langue: lg };
  const T = (s, v) => t(lg, s, v);
  const P = prix(lg);
  const e = EDITEUR;
  const A = accueilDe(lg);
  const alt = (f) => Object.fromEntries(Object.keys(LANGUES).map((l) => [l, `${accueilDe(l)}${f}`]));

  const page = (fichier, titre, html) => ecrire(`${A.slice(1)}${fichier}`, gabarit({
    c, titre: `${T(titre)} — ${MARQUE}`, description: T(titre), chemin: `${A}${fichier}`, alternatives: alt(fichier),
    corps: `<section class="section"><div class="etroit texte"><h1>${esc(T(titre))}</h1>${html}</div></section>`,
  }));
  const p = (s, v) => `<p>${esc(T(s, v))}</p>`;
  const h = (s) => `<h2>${esc(T(s))}</h2>`;

  page("mentions-legales.html", "Mentions légales",
    h("Éditeur du site") + `<p>${esc(e.nom)}<br>${esc(T("Numéro d'entreprise (BCE)"))} : ${esc(e.bce)} — ${esc(e.rpm)}<br>${esc(T("Siège"))} : ${esc(e.adresse)}<br>${esc(T("TVA"))} : ${esc(e.tva)}<br>${esc(T("Contact"))} : ${esc(e.email)}</p>`
    + h("Hébergement") + "<p>Netlify, Inc. — 512 2nd Street, Suite 200, San Francisco, CA 94107, USA.</p>"
    + h("Paiement") + p("Les paiements par carte sont traités par SumUp, prestataire de paiement agréé. Aucune donnée bancaire ne transite par ce site.")
    + h("Nature du service") + p("{marque} est un service de génération de lettres à partir de modèles fondés sur le droit belge, français ou néerlandais, selon le pays choisi. Il ne fournit pas de conseil juridique et n'est affilié à aucun des organismes, entreprises ou administrations cités.", { marque: MARQUE }));

  page("cgv.html", "Conditions générales de vente",
    h("Service") + p("{marque} permet de générer une lettre personnalisée au format PDF, à partir des informations saisies par l'utilisateur et de modèles rédigés par l'éditeur. L'aperçu est gratuit ; la lettre complète est payante.", { marque: MARQUE })
    + h("Prix et paiement") + p("Le prix est de {prix} par lettre, TVA comprise, ou de {prixEmail} avec l'option d'envoi par e-mail. Le paiement s'effectue par carte bancaire sur la page sécurisée de SumUp.", { prix: P, prixEmail: prix(lg, PRIX_ENVOI_EMAIL) })
    + h("Fourniture") + p("La lettre est téléchargeable immédiatement après la confirmation du paiement, sur une page de commande personnelle dont le lien est aussi envoyé par e-mail. Le lien est valable 30 jours.")
    + h("Envoi par e-mail") + p("Avec l'option d'envoi par e-mail, {marque} transmet la lettre, au nom et pour le compte de l'utilisateur, à l'adresse e-mail que celui-ci indique ; l'utilisateur est responsable de l'exactitude de cette adresse. Les réponses du destinataire sont adressées directement à l'utilisateur. {marque} fournit une preuve d'envoi (date, heure, destinataire, numéro d'envoi) et, lorsqu'elle est disponible, la confirmation de remise au serveur du destinataire. {marque} ne garantit pas que le destinataire lira le message ni qu'il acceptera une résiliation par e-mail lorsque son contrat impose un autre moyen. Si l'e-mail ne peut pas être remis, le supplément est remboursé sur demande.", { marque: MARQUE })
    + h("Droit de rétractation") + p("Le droit de rétractation ne s'applique pas à un contenu numérique fourni immédiatement avec l'accord exprès du consommateur, qui reconnaît ainsi perdre ce droit (article VI.53, 13° du Code de droit économique belge ; article L221-28 du Code de la consommation français). En validant sa commande, l'utilisateur demande la fourniture immédiate de la lettre et reconnaît perdre son droit de rétractation.")
    + h("Responsabilité") + p("Les modèles sont rédigés avec soin et mis à jour régulièrement, mais ne constituent pas un conseil juridique. L'utilisateur reste responsable des informations saisies, de l'adéquation de la lettre à sa situation et à son contrat, ainsi que de son envoi dans les délais. En cas de doute, il lui appartient de consulter un professionnel du droit.")
    + h("Réclamations") + p("Pour toute question ou réclamation : {email}. En cas de lettre inutilisable du fait d'une erreur du service, la commande est remboursée.", { email: e.email })
    + h("Médiation") + p("En cas de litige non résolu, le consommateur peut s'adresser gratuitement au Service de Médiation pour le Consommateur (mediationconsommateur.be) ou, s'il réside dans un autre pays de l'Union européenne, au Centre Européen des Consommateurs de son pays."));

  page("confidentialite.html", "Données personnelles",
    h("Données collectées") + p("Pour rédiger votre lettre : vos nom, prénom, adresse, les coordonnées du destinataire et les informations du contrat que vous saisissez. Pour vous livrer : votre adresse e-mail. Nous ne collectons aucune donnée bancaire (le paiement est traité par SumUp).")
    + h("Pourquoi") + p("Uniquement pour générer votre lettre et vous la transmettre (exécution du contrat). Elles ne sont jamais revendues ni utilisées à des fins publicitaires.")
    + h("Combien de temps") + p("Les informations de l'aperçu ne sont pas enregistrées. Celles d'une commande sont effacées automatiquement 30 jours après le paiement, ou 2 jours après si le paiement n'est pas finalisé. La preuve de paiement (date, montant, référence) est conservée par notre prestataire de paiement, conformément à ses obligations légales.")
    + h("Recherche d'adresse") + p("Le nom de société que vous tapez est envoyé à l'annuaire officiel des entreprises (France : recherche-entreprises.api.gouv.fr ; Belgique : Banque-Carrefour des Entreprises) pour trouver son adresse. Aucune donnée vous concernant n'est transmise.")
    + h("Prestataires") + p("Hébergement : Netlify. Paiement : SumUp. Envoi des e-mails : Resend. Lecture des factures : Anthropic (Claude).")
    + h("Lecture de votre facture") + p("Si vous utilisez « Remplir avec ma facture », la photo ou le PDF est transmis à Anthropic, qui fournit l'intelligence artificielle Claude, uniquement pour en extraire les informations utiles à votre lettre. Le document n'est pas enregistré sur nos serveurs et Anthropic ne l'utilise pas pour entraîner ses modèles. Votre adresse IP n'est conservée que sous forme d'empreinte irréversible, deux jours au plus, pour limiter les abus.")
    + h("Envoi par e-mail") + p("Si vous choisissez l'envoi par e-mail, votre lettre (avec les informations qu'elle contient) et votre adresse e-mail sont transmises à l'entreprise destinataire, à l'adresse que vous indiquez, pour qu'elle puisse vous répondre.")
    + h("Vos droits") + p("Vous pouvez demander l'accès, la rectification ou l'effacement de vos données en écrivant à {email}. Vous pouvez aussi saisir l'Autorité de protection des données (autoriteprotectiondonnees.be) ou, si vous résidez en France, la CNIL (cnil.fr).", { email: e.email })
    + h("Rappel par e-mail") + p("Si vous le demandez à l'achat, nous gardons votre adresse e-mail et votre langue pour vous envoyer un seul e-mail de rappel 11 mois plus tard. Elles sont effacées dès l'envoi du rappel, ou dès que vous l'annulez avec le lien reçu par e-mail.")
    + h("Mesure d'audience") + p("Pour savoir quelles pages sont utiles, nous comptons les pages vues et le site d'où vient le visiteur (par exemple google.com), sans cookie, sans adresse IP et sans rien qui permette de vous reconnaître. Ces comptages sont effacés après 90 jours.")
    + p("Ce site n'utilise aucun cookie ni traceur publicitaire."));
}

// ---------------------------------------------------------------- construction

for (const d of ["fr-fr", "fr-nl", "fr-en", "be-fr", "be-nl", "be-en", "nl-nl", "nl-fr", "nl-en", "nl", "en", "lettres"]) rmSync(join(RACINE, d), { recursive: true, force: true });
for (const f of ["index.html", "commande.html", "cgv.html", "mentions-legales.html", "confidentialite.html"]) rmSync(join(RACINE, f), { force: true });

const urls = [];
for (const lg of Object.keys(LANGUES)) {
  accueil(lg);
  pagesLegales(lg);
  urls.push(accueilDe(lg), ...["cgv.html", "mentions-legales.html", "confidentialite.html"].map((f) => `${accueilDe(lg)}${f}`));
}
for (const c of COMBINAISONS) {
  for (const m of modelesDu(c.pays)) pageLettre(c, m);
  for (const e of entreprisesDe(c.pays)) pageLettre(c, MODELES.find((m) => m.id === e.lettre), e);
  pageCommande(c);
  urls.push(...modelesDu(c.pays).map((m) => lienLettre(c.pays, c.langue, m.id)));
  urls.push(...entreprisesDe(c.pays).map((e) => lienEntreprise(c.pays, c.langue, e.id)));
}

ecrire("404.html", gabarit({
  c: { langue: "fr" }, titre: `Page introuvable — ${MARQUE}`, description: "404", chemin: "/404.html", noindex: true,
  corps: `<section class="section"><div class="etroit"><h1>Page introuvable · Pagina niet gevonden · Page not found</h1><p><a class="btn" href="/">Accueil · Home</a></p></div></section>`,
}));

// ---------------------------------------------------------------- exemples de lettre complète (un par pays)
// Données fictives, filigrane « EXEMPLE » : le visiteur voit la qualité de la lettre finale.
const EXEMPLES = {
  fr: { modele: "box-internet", entreprise: "free-box", ville: "Lyon", cp: "69003", adresse: "12 rue des Exemples",
    lieu: "Lyon", textes: { engagement: "" } },
  be: { modele: "be-telecom", entreprise: "proximus", ville: "Namur", cp: "5000", adresse: "Rue de l'Exemple 12" , lieu: "Namur", textes: {} },
  nl: { modele: "nl-telecom", entreprise: "kpn", ville: "Utrecht", cp: "3511 AB", adresse: "Voorbeeldstraat 12", lieu: "Utrecht", textes: {} },
};
async function exemples() {
  for (const [pays, x] of Object.entries(EXEMPLES)) {
    const m = PAR_ID[x.modele];
    const e = ENTREPRISES.find((y) => y.id === x.entreprise);
    const brut = {};
    for (const ch of m.champs) {
      if (ch.type === "select") brut[ch.id] = ch.options.find((o) => o.v)?.v ?? "";
      else if (ch.type === "checkbox") brut[ch.id] = false;
    }
    Object.assign(brut, {
      civilite: brut.civilite, prenom: pays === "nl" ? "Sanne" : "Marie", nom: pays === "nl" ? "de Vries" : "Exemple",
      adresse: x.adresse, cp: x.cp, ville: x.ville, organisme: e.nom, org_service: e.service, org_adresse: e.adresse,
      org_cp: e.cp, org_ville: e.ville, num_client: "123456789", num_ligne: "", lieu: x.lieu, date: "2026-12-01", date_debut: "2024-03-01",
      ...x.textes,
    });
    const { donnees, erreurs } = valider(m, brut);
    if (erreurs.length) throw new Error(`exemple ${pays} : ${erreurs.join(", ")}`);
    const lettre = rediger(m, donnees, "2026-12-01");
    const doc = await PDFDocument.load(await lettreEnPdf(lettre, `${MARQUE} — exemple`));
    const police = await doc.embedFont(StandardFonts.HelveticaBold);
    for (const page of doc.getPages()) {
      page.drawText(pays === "nl" ? "VOORBEELD" : "EXEMPLE", { x: 120, y: 260, size: 90, font: police, color: rgb(0.82, 0.16, 0.12), opacity: 0.13, rotate: degrees(40) });
    }
    const fixe = new Date(`${MAJ_JURIDIQUE}-01T00:00:00Z`);
    doc.setCreationDate(fixe);
    doc.setModificationDate(fixe);
    const chemin = join(RACINE, "assets", "exemples", `exemple-${pays}.pdf`);
    mkdirSync(dirname(chemin), { recursive: true });
    writeFileSync(chemin, await doc.save());
  }
}
await exemples();

const jour = new Date().toISOString().slice(0, 10);
ecrire("sitemap.xml", `<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
${urls.map((u) => `  <url><loc>${SITE_URL}${u}</loc><lastmod>${jour}</lastmod></url>`).join("\n")}
</urlset>
`);
ecrire("robots.txt", `User-agent: *\nAllow: /\nDisallow: /*/commande.html\nSitemap: ${SITE_URL}/sitemap.xml\n`);
console.log(`✔ ${urls.length} pages (accueil par langue, lettres pour ${Object.keys(PAYS).length} pays)`);
