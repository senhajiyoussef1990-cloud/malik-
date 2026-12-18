// GET  /api/lire-facture  ->  {actif}  (le bouton « Remplir avec ma facture » n'apparaît que si la lecture est configurée)
// POST /api/lire-facture  {type, langue, fichier: {media_type, data (base64)}}
//   ->  {valeurs: {champ: valeur}, reconnu}  : les champs du formulaire trouvés sur la facture
// La facture est envoyée à l'IA (Claude, d'Anthropic) puis oubliée : elle n'est jamais enregistrée.
import { createHash } from "node:crypto";
import { json } from "./_lib/commandes.mjs";
import { lireFacture, lectureActive } from "./_lib/facture.mjs";
import { langueUi, PAR_ID, t } from "./_lib/modeles.mjs";
import { magasin } from "./_lib/stockage.mjs";

const TYPES = ["image/jpeg", "image/png", "image/webp", "image/gif", "application/pdf"];
const TAILLE_MAX = 4_400_000;      // octets du fichier (limite des fonctions Netlify : 4,5 Mo)
const PAR_HEURE = 6;               // lectures par visiteur et par heure
const PAR_JOUR = () => Number(process.env.LIMITE_FACTURES_JOUR) || 300; // plafond global, pour maîtriser le coût

/** Compte une lecture ; renvoie false si une limite est atteinte. L'adresse IP n'est gardée que hachée. */
async function autoriser(ip) {
  const store = magasin("limites");
  const maintenant = new Date();
  const jour = maintenant.toISOString().slice(0, 10);
  const heure = maintenant.toISOString().slice(0, 13);
  const qui = createHash("sha256").update(`${ip || "?"}|${jour}`).digest("hex").slice(0, 24);
  const cleVisiteur = `${heure}-${qui}`;
  const cleJour = `${jour}-total`;
  const n = Number(await store.get(cleVisiteur)) || 0;
  const total = Number(await store.get(cleJour)) || 0;
  if (n >= PAR_HEURE || total >= PAR_JOUR()) return false;
  await store.set(cleVisiteur, String(n + 1));
  await store.set(cleJour, String(total + 1));
  return true;
}

export default async (req, context) => {
  if (req.method === "GET") return json({ actif: lectureActive() });
  if (req.method !== "POST") return json({ erreur: "Méthode non autorisée" }, 405);
  const d = await req.json().catch(() => null);
  const ui = langueUi(d?.langue);
  const modele = PAR_ID[d?.type];
  if (!modele) return json({ erreur: t(ui, "Type de lettre inconnu") }, 400);
  if (!lectureActive()) return json({ erreur: t(ui, "La lecture des factures est momentanément indisponible. Remplissez le formulaire à la main.") }, 503);
  const { media_type: type, data } = d.fichier || {};
  if (!TYPES.includes(type) || typeof data !== "string" || !/^[A-Za-z0-9+/=]+$/.test(data)) {
    return json({ erreur: t(ui, "Format non pris en charge : envoyez une photo (JPEG, PNG) ou un PDF.") }, 400);
  }
  if (data.length * 0.75 > TAILLE_MAX) return json({ erreur: t(ui, "Fichier trop lourd (4 Mo maximum).") }, 413);
  if (!(await autoriser(context?.ip))) {
    return json({ erreur: t(ui, "Trop de factures lues pour le moment. Réessayez dans une heure ou remplissez le formulaire à la main.") }, 429);
  }
  try {
    const r = await lireFacture(modele, { type, data });
    if (!r.reconnu) return json({ erreur: t(ui, "Nous n'avons pas reconnu de facture ou de contrat sur ce document. Essayez une photo plus nette, ou remplissez le formulaire à la main."), valeurs: {} }, 422);
    return json(r);
  } catch (e) {
    console.error("lire-facture", e?.status || "", e?.message || e);
    return json({ erreur: t(ui, "La lecture de la facture n'a pas abouti. Réessayez, ou remplissez le formulaire à la main.") }, 502);
  }
};

export const config = { path: "/api/lire-facture" };
