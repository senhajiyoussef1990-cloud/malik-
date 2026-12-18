// Page de commande : attend la confirmation du paiement puis propose le téléchargement.
(() => {
  const zone = document.getElementById("commande");
  const ref = new URLSearchParams(location.search).get("ref") || "";
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
  let essais = 0;

  async function verifier() {
    essais++;
    let res = {};
    try {
      const r = await fetch(`/api/commande?ref=${encodeURIComponent(ref)}`, { cache: "no-store" });
      res = await r.json().catch(() => ({}));
      if (r.status === 404) {
        zone.innerHTML = `<p>${esc(res.erreur || "Commande introuvable.")}</p><p><a class="btn" href="/">Retour à l'accueil</a></p>`;
        return;
      }
    } catch { res = { statut: "en_attente" }; }

    if (res.statut === "payee") {
      zone.innerHTML = `
        <p class="succes">✓ Paiement confirmé. Merci !</p>
        <p>Votre lettre « ${esc(res.titre)} » est prête.</p>
        <p><a class="btn" href="${esc(res.lien)}">Télécharger ma lettre (PDF)</a></p>
        ${res.email_envoye ? `<p>Le lien vous a aussi été envoyé à ${esc(res.email)}.</p>` : "<p>Conservez cette page dans vos favoris : le lien reste valable 30 jours.</p>"}
        <h2>Et maintenant ?</h2>
        <ol class="suite">
          <li>Relisez la lettre, imprimez-la et signez-la.</li>
          ${res.pj?.length ? `<li>Joignez : ${res.pj.map(esc).join(" ; ")}.</li>` : ""}
          <li>Envoyez-la en <b>lettre recommandée avec avis de réception</b> (bureau de poste ou laposte.fr).</li>
          <li>Gardez la preuve de dépôt et l'avis de réception.</li>
        </ol>
        <p class="petit">Vos informations seront effacées automatiquement dans 30 jours.</p>`;
      return;
    }
    if (res.statut === "echec") {
      zone.innerHTML = `<p>Le paiement n'a pas abouti. Aucun montant n'a été débité.</p>
        <p><a class="btn" href="/lettres/${esc(res.type)}.html">Réessayer</a></p>
        <p class="petit">Vos informations sont restées enregistrées dans ce navigateur.</p>`;
      return;
    }
    if (essais < 40) {
      zone.innerHTML = `<p>Vérification de votre paiement… <span class="roue"></span></p><p class="petit">Cela prend en général quelques secondes.</p>`;
      setTimeout(verifier, essais < 10 ? 2000 : 5000);
    } else {
      zone.innerHTML = `<p>Votre paiement n'est pas encore confirmé. Si vous avez payé, la confirmation arrive en général en quelques minutes : <a href="">actualisez cette page</a>. Vous recevrez aussi le lien par e-mail.</p>`;
    }
  }
  verifier();
})();
