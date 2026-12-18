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

    if (res.statut === "payee" && res.envoi && res.envoi.etat !== "echec") {
      afficherEnvoi(res);
      // tant que l'e-mail n'est pas parti ou pas encore confirmé, on revérifie de temps en temps
      if (["en_attente", "en_cours"].includes(res.envoi.etat) && essais < 60) setTimeout(verifier, essais < 10 ? 3000 : 10000);
      return;
    }
    if (res.statut === "payee") {
      const echec = res.envoi?.etat === "echec"
        ? `<p class="alerte">${esc(T("L'envoi par e-mail à {dest} n'a pas pu être effectué. Téléchargez la lettre ci-dessous et envoyez-la vous-même ; écrivez-nous pour être remboursé du supplément.", { dest: res.envoi.destinataire }))}</p>` : "";
      zone.innerHTML = `${echec}
        <p class="succes">✓ ${esc(T("Paiement confirmé. Merci !"))}</p>
        <p>${esc(T("Votre lettre « {titre} » est prête.", { titre: res.titre }))}</p>
        <p><a class="btn" href="${esc(res.lien)}">${esc(T("Télécharger ma lettre (PDF)"))}</a></p>
        <p>${esc(res.email_envoye ? T("Le lien vous a aussi été envoyé à {email}.", { email: res.email }) : T("Conservez cette page dans vos favoris : le lien reste valable 30 jours."))}</p>
        ${res.email_envoye ? `<p class="petit">${esc(T("Vous ne trouvez pas l'e-mail ? Regardez dans vos courriers indésirables (spam) et marquez-le comme « non indésirable »."))}</p>` : ""}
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
      zone.innerHTML = `<p>${esc(T("Votre paiement n'est pas encore confirmé. Si vous avez payé, la confirmation arrive en général en quelques minutes : actualisez cette page. Vous recevrez aussi le lien par e-mail. Pensez à vérifier vos courriers indésirables (spam)."))}</p>`;
    }
  }
  function afficherEnvoi(res) {
    const e = res.envoi;
    const quand = (iso) => new Date(iso).toLocaleString(langue === "en" ? "en-GB" : `${langue}-BE`, { dateStyle: "long", timeStyle: "short" });
    const etat = {
      en_attente: `<p>${esc(T("Envoi de votre lettre en cours…"))} <span class="roue"></span></p>`,
      en_cours: `<p class="succes">✓ ${esc(T("Votre lettre a été envoyée par e-mail à {organisme} ({dest}) le {date}.", { organisme: e.organisme, dest: e.destinataire, date: quand(e.envoye_le) }))}</p>
        <p>${esc(T("En attente de la confirmation de remise par le serveur de l'entreprise…"))}</p>`,
      remis: `<p class="succes">✓ ${esc(T("Votre lettre a été envoyée par e-mail à {organisme} ({dest}) le {date}.", { organisme: e.organisme, dest: e.destinataire, date: quand(e.envoye_le) }))}</p>
        <p class="succes">✓ ${esc(T("Remise confirmée : l'e-mail a bien été reçu par le serveur de l'entreprise."))}</p>`,
      refuse: `<p class="alerte">${esc(T("L'adresse {dest} a refusé l'e-mail (adresse inexistante ou boîte fermée). Vérifiez l'adresse, puis téléchargez la lettre et envoyez-la vous-même ; écrivez-nous pour être remboursé du supplément.", { dest: e.destinataire }))}</p>`,
    }[e.etat] || "";
    zone.innerHTML = `
      <p class="succes">✓ ${esc(T("Paiement confirmé. Merci !"))}</p>
      ${etat}
      ${e.numero ? `<p class="petit">${esc(T("Numéro d'envoi : {numero}", { numero: e.numero }))}</p>` : ""}
      ${res.email_envoye ? `<p>${esc(T("La preuve d'envoi et la lettre en PDF vous ont été envoyées à {email}.", { email: res.email }))}</p>` : ""}
      ${res.email_envoye ? `<p class="petit">${esc(T("Vous ne trouvez pas l'e-mail ? Regardez dans vos courriers indésirables (spam) et marquez-le comme « non indésirable »."))}</p>` : ""}
      <p><a class="btn btn-second" href="${esc(res.lien)}">${esc(T("Télécharger la lettre envoyée (PDF)"))}</a></p>
      <h2>${esc(T("Et maintenant ?"))}</h2>
      <ol class="suite">
        <li>${esc(T("Gardez l'e-mail de preuve d'envoi : il prouve la date de votre demande."))}</li>
        ${res.pj?.length ? `<li>${esc(T("Si l'entreprise demande un justificatif ({liste}), répondez-lui simplement par e-mail avec le document.", { liste: res.pj.join(" ; ") }))}</li>` : ""}
        <li>${esc(T("L'entreprise vous répondra directement par e-mail. Sans réponse après 15 jours, relancez-la ou envoyez la même lettre en recommandé."))}</li>
      </ol>
      <p class="petit">${esc(T("Vos informations seront effacées automatiquement dans 30 jours."))}</p>`;
  }

  verifier();
})();
