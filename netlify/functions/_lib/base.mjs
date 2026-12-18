// Outils communs aux modèles de lettres : dates, langues, champs du formulaire.
import { TRADUCTIONS } from "./traductions.mjs";

export const MARQUE = "StopContract";
export const PRIX_LETTRE = 1.49;
/** Prix avec l'option « StopContract envoie la lettre par e-mail à l'entreprise ». */
export const PRIX_ENVOI_EMAIL = 2.49;
export const MAJ_JURIDIQUE = "2026-12";

// ------------------------------------------------------------------ pays et langues

export const PAYS = {
  fr: { nom: "France", drapeau: "🇫🇷", langues: ["fr", "nl", "en"], lettre: ["fr"] },
  be: { nom: "Belgique", drapeau: "🇧🇪", langues: ["fr", "nl", "en"], lettre: ["fr", "nl"] },
  nl: { nom: "Pays-Bas", drapeau: "🇳🇱", langues: ["fr", "nl", "en"], lettre: ["nl"] },
};
export const LANGUES = { fr: "Français", nl: "Nederlands", en: "English" };

/**
 * Traduit un texte écrit en français vers `langue` (fr, nl, en).
 * Les variables s'écrivent {nom}. Sans traduction, le texte français est utilisé.
 */
export function t(langue, texte, vars) {
  globalThis.__CLES_TRADUCTION__?.add(texte); // utilisé par outils/traductions.mjs pour repérer les textes
  let r = (langue !== "fr" && TRADUCTIONS[langue]?.[texte]) || texte;
  if (vars) r = r.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? vars[k] : m));
  return r;
}

// ------------------------------------------------------------------ dates

const MOIS = {
  fr: ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"],
  nl: ["januari", "februari", "maart", "april", "mei", "juni", "juli", "augustus", "september", "oktober", "november", "december"],
  en: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
};

export function lireDate(iso) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
  if (!m) return null;
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  return d.getUTCDate() === +m[3] ? d : null;
}
export const versIso = (d) => d.toISOString().slice(0, 10);

/** Date en toutes lettres : « 1er mars 2027 », « 1 maart 2027 », « 1 March 2027 ». */
export function dateEn(langue, iso) {
  const d = typeof iso === "string" ? lireDate(iso) : iso;
  if (!d) return { fr: "[date]", nl: "[datum]", en: "[date]" }[langue] || "[date]";
  const j = d.getUTCDate();
  return `${langue === "fr" && j === 1 ? "1er" : j} ${(MOIS[langue] || MOIS.fr)[d.getUTCMonth()]} ${d.getUTCFullYear()}`;
}
export const dateFr = (iso) => dateEn("fr", iso);

export function plusMois(iso, n) {
  const d = lireDate(iso);
  if (!d) return null;
  const j = d.getUTCDate();
  const r = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + n, 1));
  const dernier = new Date(Date.UTC(r.getUTCFullYear(), r.getUTCMonth() + 1, 0)).getUTCDate();
  r.setUTCDate(Math.min(j, dernier));
  return versIso(r);
}
export function plusJours(iso, n) {
  const d = lireDate(iso);
  if (!d) return null;
  d.setUTCDate(d.getUTCDate() + n);
  return versIso(d);
}
/** Premier jour du mois suivant. */
export function moisSuivant(iso) {
  const d = lireDate(iso);
  return d ? versIso(new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth() + 1, 1))) : null;
}
export const avant = (a, b) => a && b && a < b; // dates ISO comparables en texte

// ------------------------------------------------------------------ champs communs
// Tous les libellés sont écrits en français et traduits à l'affichage (voir traductions.mjs).

export const opt = (...l) => l.map((x) => (Array.isArray(x) ? { v: x[0], l: x[1] } : { v: x, l: x }));

export const EXPEDITEUR = [
  { id: "civilite", label: "Civilité", type: "select", options: opt(["", "—"], ["Madame", "Madame"], ["Monsieur", "Monsieur"]), groupe: "Vous" },
  { id: "prenom", label: "Prénom", requis: true, groupe: "Vous" },
  { id: "nom", label: "Nom", requis: true, groupe: "Vous" },
  { id: "adresse", label: "Adresse", requis: true, groupe: "Vous", aide: "Numéro et rue" },
  { id: "cp", label: "Code postal", requis: true, max: 10, groupe: "Vous" },
  { id: "ville", label: "Ville", requis: true, groupe: "Vous" },
];

// annuaire : "auto" = on cherche l'adresse à partir du nom ; "manuel" = particulier (propriétaire…),
// la recherche reste proposée mais les champs d'adresse sont affichés d'emblée.
export const destinataire = (label, exemple, annuaire = "auto") => [
  { id: "organisme", label, requis: true, groupe: "Destinataire", aide: exemple, annuaire },
  { id: "org_service", label: "Service (facultatif)", groupe: "Destinataire", aide: "Ex. : Service résiliation", detail: true },
  { id: "org_adresse", label: "Adresse du destinataire", groupe: "Destinataire",
    aide: "Rue, ou boîte postale (TSA, BP, CS…)", detail: true },
  { id: "org_cp", label: "Code postal du destinataire", requis: true, max: 10, groupe: "Destinataire", detail: true },
  { id: "org_ville", label: "Ville du destinataire", requis: true, groupe: "Destinataire", detail: true },
];

export const FIN = [
  { id: "lieu", label: "Fait à (ville)", groupe: "Signature", aide: "Par défaut : votre ville" },
  { id: "date", label: "Date de la lettre", type: "date", groupe: "Signature", aide: "Par défaut : aujourd'hui" },
];

// ------------------------------------------------------------------ outils de rédaction

export const P = (t) => ({ t });
export const J = (t) => ({ t, juridique: true }); // paragraphe juridique (flouté dans l'aperçu gratuit)
export const ref = (libelle, v) => (v ? `${libelle} : ${v}` : null);

/** Choisit le texte dans la langue de la lettre : L(ctx, { fr: "…", nl: "…" }). */
export const L = (ctx, textes) => textes[ctx.langue] ?? textes.fr;

/** Variantes propres à un pays (pays → langue → formules), appliquées par-dessus FORMULES. */
export const FORMULES_PAYS = {
  be: { fr: { envoi: "Envoi recommandé" } },
  nl: { nl: { envoi: "Aangetekend", salutation: "Geachte heer, mevrouw," } },
};

/** Formules propres à chaque langue de lettre. */
export const FORMULES = {
  fr: {
    envoi: "Lettre recommandée avec avis de réception",
    salutation: "Madame, Monsieur,",
    formule: "Je vous prie d'agréer, Madame, Monsieur, l'expression de mes salutations distinguées.",
    envoiEmail: "Lettre transmise par courrier électronique",
    objet: "Objet :", signature: "Signature :", pj: "Pièce(s) jointe(s) :",
    lieuDate: (lieu, date) => `À ${lieu}, le ${date}`, villeVide: "[ville]",
  },
  nl: {
    envoi: "Aangetekende zending",
    salutation: "Geachte mevrouw, geachte heer,",
    formule: "Met vriendelijke groeten,",
    envoiEmail: "Verzonden per e-mail",
    objet: "Betreft:", signature: "Handtekening:", pj: "Bijlage(n):",
    lieuDate: (lieu, date) => `${lieu}, ${date}`, villeVide: "[gemeente]",
  },
};
