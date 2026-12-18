// Registre des modèles de lettres (France, Belgique, Pays-Bas), validation et rédaction.
// Fichier partagé par le serveur (aperçu, PDF) et par le script qui construit les pages du site.
import { dateEn, FORMULES, FORMULES_PAYS, lireDate, t } from "./base.mjs";
import { MODELES_BE } from "./modeles_be.mjs";
import { MODELES_FR } from "./modeles_fr.mjs";
import { MODELES_NL } from "./modeles_nl.mjs";

export { MAJ_JURIDIQUE, MARQUE, PAYS, LANGUES, PRIX_ENVOI_EMAIL, PRIX_LETTRE, t, dateEn, dateFr } from "./base.mjs";

/**
 * Lettres pour lesquelles la loi exige un recommandé (ou un huissier) : l'envoi par e-mail n'y est pas proposé.
 * Préavis et caution de location en France, en Belgique et aux Pays-Bas ; résiliation d'assurance en Belgique.
 */
const SANS_EMAIL = new Set([
  "conge-locataire", "depot-garantie",
  "be-renon-bail", "be-garantie-locative", "be-assurance",
  "nl-huur-opzeggen", "nl-borg",
]);

export const MODELES = [
  ...MODELES_FR.map((m) => ({ ...m, pays: "fr", langues: ["fr"] })),
  ...MODELES_BE.map((m) => ({ ...m, pays: "be", langues: ["fr", "nl"] })),
  ...MODELES_NL.map((m) => ({ ...m, pays: "nl", langues: ["nl"] })),
].map((m) => ({ ...m, email: !SANS_EMAIL.has(m.id) }));
export const PAR_ID = Object.fromEntries(MODELES.map((m) => [m.id, m]));
export const modelesDu = (pays) => MODELES.filter((m) => m.pays === pays);
export const categoriesDu = (pays) => [...new Set(modelesDu(pays).map((m) => m.categorie))];

/** Langue de la lettre : celle demandée si le modèle l'accepte, sinon la première disponible. */
export function langueLettre(modele, demandee) {
  return modele.langues.includes(demandee) ? demandee : modele.langues[0];
}
export const langueUi = (l) => (["fr", "nl", "en"].includes(l) ? l : "fr");

// ------------------------------------------------------------------ validation

const LONGUEUR_MAX = { text: 120, textarea: 600, date: 10, select: 80 };

/** Nettoie et vérifie les données du formulaire. Renvoie { donnees, erreurs } (erreurs dans la langue `ui`). */
export function valider(modele, brut = {}, ui = "fr") {
  const d = {};
  const erreurs = [];
  for (const c of modele.champs) {
    const type = c.type || "text";
    let v = brut[c.id];
    if (type === "checkbox") { d[c.id] = v === true || v === "true" || v === "on"; continue; }
    v = typeof v === "string" ? v.replace(/[\u0000-\u0008\u000B-\u001F\u007F]/g, "").trim() : "";
    if (type !== "textarea") v = v.replace(/\s+/g, " ");
    const max = c.max || LONGUEUR_MAX[type] || 120;
    if (v.length > max) v = v.slice(0, max);
    if (c.id === "montant" || c.id === "loyer") v = v.replace(/€|eur(os?)?/gi, "").trim();
    const label = t(ui, c.label);
    if (type === "date" && v && !lireDate(v)) { erreurs.push(t(ui, "{label} : date invalide", { label })); v = ""; }
    if (type === "select" && v && !c.options.some((o) => o.v === v)) v = "";
    if (type === "select" && !v && !c.options.some((o) => o.v === "")) v = c.options[0].v;
    const visible = !c.si || c.si.valeurs.includes(d[c.si.champ] ?? brut[c.si.champ]);
    if (!visible) v = "";
    if (c.requis && visible && !v) erreurs.push(t(ui, "{label} : obligatoire", { label }));
    d[c.id] = v;
  }
  return { donnees: d, erreurs };
}

export function aujourdhuiParis() {
  return new Intl.DateTimeFormat("fr-CA", { timeZone: "Europe/Paris" }).format(new Date());
}

// ------------------------------------------------------------------ rédaction

const CIVILITE = { nl: { Madame: "Mevrouw", Monsieur: "De heer" } };

/**
 * Construit la lettre sous forme de blocs, utilisés pour l'aperçu et pour le PDF.
 * options.langue : langue de la lettre ; options.ui : langue des alertes et informations affichées ;
 * options.parEmail : la lettre est transmise par e-mail (et non en recommandé).
 */
export function rediger(modele, d, aujourdhui = aujourdhuiParis(), options = {}) {
  const langue = langueLettre(modele, options.langue);
  const ui = langueUi(options.ui || langue);
  const ctx = {
    date: d.date || aujourdhui,
    langue,
    u: (texte, vars) => t(ui, texte, vars),
    du: (iso) => dateEn(ui, iso),
  };
  const f = { ...FORMULES[langue], ...FORMULES_PAYS[modele.pays]?.[langue] };
  const nomComplet = [d.prenom, d.nom].filter(Boolean).join(" ");
  const civ = d.civilite && d.civilite !== "—" ? `${CIVILITE[langue]?.[d.civilite] || d.civilite} ` : "";
  const nettoyer = (l) => (l || []).filter(Boolean);
  return {
    langue,
    libelles: { objet: f.objet, signature: f.signature, pj: f.pj },
    expediteur: nettoyer([`${civ}${nomComplet}`, d.adresse, `${d.cp} ${d.ville}`.trim()]),
    destinataire: nettoyer([d.organisme, d.org_service, d.org_adresse, `${d.org_cp} ${d.org_ville}`.trim()]),
    lieuDate: f.lieuDate(d.lieu || d.ville || f.villeVide, dateEn(langue, ctx.date)),
    envoi: options.parEmail ? f.envoiEmail : f.envoi,
    objet: modele.objet(d, ctx),
    // « Libellé : valeur » en français, « Label: value » en néerlandais
    references: nettoyer(modele.references?.(d, ctx))?.map((r) => (langue === "fr" ? r : r.replace(" : ", ": "))),
    salutation: f.salutation,
    paragraphes: nettoyer(modele.corps(d, ctx)),
    formule: f.formule,
    signature: nomComplet,
    pj: nettoyer(modele.pj?.(d, ctx)),
    alertes: nettoyer(modele.alertes?.(d, ctx)),
    infos: nettoyer(modele.infos?.(d, ctx)),
  };
}

/** Version « aperçu gratuit » : le texte est remplacé par des lettres au hasard, sauf le premier paragraphe. */
export function masquer(lettre) {
  const brouiller = (s) => s.replace(/[A-Za-zÀ-ÿ0-9]/g, () => "abcdefghijklmnopqrstuvwxyz"[Math.floor(Math.random() * 26)]);
  return {
    ...lettre,
    paragraphes: lettre.paragraphes.map((p, i) =>
      i > 0 || p.juridique ? { t: brouiller(p.t), juridique: Boolean(p.juridique), masque: true } : p),
  };
}
