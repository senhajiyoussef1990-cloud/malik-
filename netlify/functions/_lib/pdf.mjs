// Met en page une lettre (blocs produits par rediger()) dans un PDF A4.
import { PDFDocument, StandardFonts, rgb } from "pdf-lib";

const A4 = [595.28, 841.89];
const MARGE = 62;
const TAILLE = 10.5;
const INTERLIGNE = 15;
const NOIR = rgb(0.1, 0.1, 0.1);

export async function lettreEnPdf(lettre, titre = "Lettre") {
  const doc = await PDFDocument.create();
  doc.setTitle(titre);
  doc.setCreator("Générateur de lettres");
  doc.setProducer("Générateur de lettres");
  const normal = await doc.embedFont(StandardFonts.Helvetica);
  const gras = await doc.embedFont(StandardFonts.HelveticaBold);

  // Remplace les caractères que la police standard ne sait pas afficher.
  const cache = new Map();
  const sur = (police, t) => [...String(t)].map((ch) => {
    if (ch === "\n") return ch;
    const k = police === gras ? "g" + ch : ch;
    if (!cache.has(k)) {
      try { police.widthOfTextAtSize(ch, 10); cache.set(k, ch); } catch { cache.set(k, "?"); }
    }
    return cache.get(k);
  }).join("");

  let page = doc.addPage(A4);
  let y = A4[1] - MARGE;
  const largeur = A4[0] - 2 * MARGE;

  const nouvellePageSiBesoin = (h) => {
    if (y - h < MARGE) { page = doc.addPage(A4); y = A4[1] - MARGE; }
  };
  const decouper = (texte, police, taille, w) => {
    const lignes = [];
    for (const para of sur(police, texte).split("\n")) {
      let ligne = "";
      for (const mot of para.split(" ")) {
        const essai = ligne ? `${ligne} ${mot}` : mot;
        if (police.widthOfTextAtSize(essai, taille) <= w || !ligne) ligne = essai;
        else { lignes.push(ligne); ligne = mot; }
      }
      lignes.push(ligne);
    }
    return lignes;
  };
  const ecrire = (texte, { x = MARGE, w = largeur, police = normal, taille = TAILLE, apres = 0, droite = false } = {}) => {
    for (const l of decouper(texte, police, taille, w)) {
      nouvellePageSiBesoin(INTERLIGNE);
      const lx = droite ? x + w - police.widthOfTextAtSize(l, taille) : x;
      page.drawText(l, { x: lx, y: y - taille, size: taille, font: police, color: NOIR });
      y -= INTERLIGNE;
    }
    y -= apres;
  };

  // Expéditeur (gauche)
  const haut = y;
  lettre.expediteur.forEach((l, i) => ecrire(l, { police: i === 0 ? gras : normal }));
  const basExp = y;
  // Destinataire (bloc à droite, position adaptée aux enveloppes à fenêtre)
  y = haut - 95;
  const xDest = A4[0] / 2 + 20;
  lettre.destinataire.forEach((l, i) => ecrire(l, { x: xDest, w: A4[0] - MARGE - xDest, police: i === 0 ? gras : normal }));
  y = Math.min(y, basExp) - 22;

  ecrire(lettre.lieuDate, { droite: true, apres: 18 });
  ecrire(lettre.envoi, { police: gras, taille: 9.5, apres: 4 });
  ecrire(`${lettre.libelles?.objet || "Objet :"} ${lettre.objet}`, { police: gras, apres: 2 });
  lettre.references.forEach((r) => ecrire(r, { taille: 9.5 }));
  y -= 16;
  ecrire(lettre.salutation, { apres: 8 });
  for (const p of lettre.paragraphes) ecrire(p.t, { apres: 8 });
  ecrire(lettre.formule, { apres: 26 });

  nouvellePageSiBesoin(70);
  ecrire(lettre.signature, { x: A4[0] / 2 + 20, w: A4[0] / 2 - 20 - MARGE, police: gras });
  page.drawText(lettre.libelles?.signature || "Signature :", { x: A4[0] / 2 + 20, y: y - 9, size: 8.5, font: normal, color: rgb(0.5, 0.5, 0.5) });
  y -= 60;

  if (lettre.pj.length) {
    nouvellePageSiBesoin(20 + lettre.pj.length * INTERLIGNE);
    ecrire(lettre.langue === "nl" ? "Bijlage(n):" : `Pièce${lettre.pj.length > 1 ? "s" : ""} jointe${lettre.pj.length > 1 ? "s" : ""} :`, { police: gras, taille: 9.5 });
    lettre.pj.forEach((p) => ecrire(`– ${p}`, { taille: 9.5 }));
  }
  return doc.save();
}
