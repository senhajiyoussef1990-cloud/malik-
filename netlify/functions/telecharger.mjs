// GET /api/telecharger?ref=...&version=imprimable|tablette  ->  le PDF, si la commande est payée
import { CATALOGUE, MAX_TELECHARGEMENTS, VALIDITE_JOURS, VERSIONS } from "./_lib/catalogue.mjs";
import { commandes, fichiers } from "./_lib/stockage.mjs";

const texte = (msg, statut) =>
  new Response(msg, { status: statut, headers: { "Content-Type": "text/plain; charset=utf-8" } });

export default async (req) => {
  const p = new URL(req.url).searchParams;
  const ref = p.get("ref") || "";
  const version = VERSIONS[p.get("version")];
  if (!/^[0-9a-f-]{36}$/.test(ref) || !version) return texte("Lien invalide.", 400);

  const store = commandes();
  const cmd = await store.get(ref, { type: "json" });
  if (!cmd || cmd.statut !== "payee") return texte("Commande introuvable ou non payée.", 404);
  const age = (Date.now() - Date.parse(cmd.payee_le)) / 86400000;
  if (age > VALIDITE_JOURS) return texte("Ce lien a expiré. Écrivez-nous, nous vous renverrons vos fichiers.", 410);
  if ((cmd.telechargements || 0) >= MAX_TELECHARGEMENTS) {
    return texte("Nombre maximum de téléchargements atteint. Écrivez-nous si besoin.", 429);
  }

  const nom = version.cle(cmd.produit);
  const pdf = await fichiers().get(nom, { type: "arrayBuffer" });
  if (!pdf) {
    console.error("Fichier absent du stockage :", nom);
    return texte("Fichier momentanément indisponible. Réessayez plus tard ou écrivez-nous.", 503);
  }
  cmd.telechargements = (cmd.telechargements || 0) + 1;
  await store.setJSON(ref, cmd);
  const titre = `${(CATALOGUE[cmd.produit]?.nom || cmd.produit).replace(/[^\w\- ]+/g, "").trim()}`;
  return new Response(pdf, {
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": `attachment; filename="${nom}"; filename*=UTF-8''${encodeURIComponent(titre + (nom.includes("tablette") ? " (tablette)" : "") + ".pdf")}`,
      "Cache-Control": "private, no-store",
    },
  });
};

export const config = { path: "/api/telecharger" };
