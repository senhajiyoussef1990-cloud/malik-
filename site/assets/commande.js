// Page de commande : attend la confirmation du paiement puis propose le téléchargement.
(() => {
  const zone = document.getElementById("commande");
  const cadre = zone.closest("[data-langue]");
  const langue = cadre?.dataset.langue || "fr";
  const dossier = cadre?.dataset.dossier || "fr-fr";
  const ref = new URLSearchParams(location.search).get("ref") || "";
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
  const T = (s, v) => (window.TXT?.[s] || s).replace(/\{(\w+)\}/g, (m, k) => (v && k in v ? v[k] : m));
  let essais = 0;

  async function verifier() {
    essais++;
    let res = {};
    try {
      const r = await fetch(`/api/commande?ref=${encodeURIComponent(ref)}&langue=${langue}`, { cache: "no-store" });
      res = await r.json().catch(() => ({}));
      if (r.status === 404) {
        zone.innerHTML = `<p>${esc(res.erreur || T("Commande introuvable."))}</p><p><a class="btn" href="${langue === "fr" ? "/" : `/${langue}/`}">${esc(T("Retour à l'accueil"))}</a></p>`;
        return;
      }
    } catch { res = { statut: "en_attente" }; }

    if (res.statut === "payee") {
      zone.innerHTML = `
        <p class="succes">✓ ${esc(T("Paiement confirmé. Merci !"))}</p>
        <p>${esc(T("Votre lettre « {titre} » est prête.", { titre: res.titre }))}</p>
        <p><a class="btn" href="${esc(res.lien)}">${esc(T("Télécharger ma lettre (PDF)"))}</a></p>
        <p>${esc(res.email_envoye ? T("Le lien vous a aussi été envoyé à {email}.", { email: res.email }) : T("Conservez cette page dans vos favoris : le lien reste valable 30 jours."))}</p>
        <h2>${esc(T("Et maintenant ?"))}</h2>
        <ol class="suite">
          <li>${esc(T("Relisez la lettre, imprimez-la et signez-la."))}</li>
          ${res.pj?.length ? `<li>${esc(T("Joignez : {liste}.", { liste: res.pj.join(" ; ") }))}</li>` : ""}
          <li>${esc(T("Envoyez-la en recommandé et gardez la preuve de dépôt."))}</li>
        </ol>
        <p class="petit">${esc(T("Vos informations seront effacées automatiquement dans 30 jours."))}</p>`;
      return;
    }
    if (res.statut === "echec") {
      zone.innerHTML = `<p>${esc(T("Le paiement n'a pas abouti. Aucun montant n'a été débité."))}</p>
        <p><a class="btn" href="/${dossier}/lettres/${esc(res.type)}.html">${esc(T("Réessayer"))}</a></p>
        <p class="petit">${esc(T("Vos informations sont restées enregistrées dans ce navigateur."))}</p>`;
      return;
    }
    if (essais < 40) {
      zone.innerHTML = `<p>${esc(T("Vérification de votre paiement…"))} <span class="roue"></span></p><p class="petit">${esc(T("Cela prend en général quelques secondes."))}</p>`;
      setTimeout(verifier, essais < 10 ? 2000 : 5000);
    } else {
      zone.innerHTML = `<p>${esc(T("Votre paiement n'est pas encore confirmé. Si vous avez payé, la confirmation arrive en général en quelques minutes : actualisez cette page. Vous recevrez aussi le lien par e-mail."))}</p>`;
    }
  }
  verifier();
})();
