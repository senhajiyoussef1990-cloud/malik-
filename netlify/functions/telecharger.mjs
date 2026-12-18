// GET /api/telecharger?ref=...  ->  la lettre en PDF, générée à la demande, si la commande est payée
import { REF_OK } from "./_lib/commandes.mjs";
import { PAR_ID, rediger, t } from "./_lib/modeles.mjs";
import { lettreEnPdf } from "./_lib/pdf.mjs";
import { commandes, CONSERVATION_JOURS, MAX_TELECHARGEMENTS } from "./_lib/stockage.mjs";

const texte = (msg, statut) =>
  new Response(msg, { status: statut, headers: { "Content-Type": "text/plain; charset=utf-8" } });

export default async (req) => {
  const ref = new URL(req.url).searchParams.get("ref") || "";
  if (!REF_OK.test(ref)) return texte("Lien invalide.", 400);
  const store = commandes();
  const cmd = await store.get(ref, { type: "json" });
  const modele = cmd && PAR_ID[cmd.type];
  const lg = cmd?.langue || "fr";
  if (!cmd || cmd.statut !== "payee" || !modele) return texte(t(lg, "Commande introuvable ou non payée."), 404);
  if ((Date.now() - Date.parse(cmd.payee_le)) / 86400000 > CONSERVATION_JOURS) {
    return texte(t(lg, "Ce lien a expiré."), 410);
  }
  if ((cmd.telechargements || 0) >= MAX_TELECHARGEMENTS) {
    return texte(t(lg, "Nombre maximum de téléchargements atteint. Écrivez-nous si besoin."), 429);
  }
  const pdf = await lettreEnPdf(rediger(modele, cmd.donnees, cmd.donnees.date, { langue: cmd.langue_lettre, ui: cmd.langue }), modele.titre);
  cmd.telechargements = (cmd.telechargements || 0) + 1;
  await store.setJSON(ref, cmd);
  return new Response(pdf, {
    headers: {
      "Content-Type": "application/pdf",
      "Content-Disposition": `attachment; filename="lettre-${modele.id}.pdf"`,
      "Cache-Control": "private, no-store",
    },
  });
};

export const config = { path: "/api/telecharger" };
