// Générateur de lettre : aperçu en direct (gratuit, paragraphes juridiques masqués) et achat.
(() => {
  const zone = document.querySelector(".generateur");
  if (!zone) return;
  const type = zone.dataset.type;
  const prix = zone.dataset.prix;
  const prixEmail = zone.dataset.prixEmail || ""; // vide : l'envoi par e-mail n'est pas proposé pour cette lettre
  const form = zone.querySelector(".formulaire");
  const feuille = zone.querySelector(".feuille");
  const boiteInfos = zone.querySelector(".infos");
  const boiteAlertes = zone.querySelector(".alertes");
  const manque = zone.querySelector(".manque");
  const btnAchat = zone.querySelector(".btn-achat");
  const langue = zone.dataset.langue || "fr";
  const pays = zone.dataset.pays || "fr";
  const CLE = `lettre-${type}`;
  const T = (s, v) => (window.TXT?.[s] || s).replace(/\{(\w+)\}/g, (m, k) => (v && k in v ? v[k] : m));

  // --- pays de la lettre : la question reste visible tant que le visiteur n'a pas choisi
  const blocPays = form.querySelector(".pays-lettre");
  if (blocPays) {
    let choisi = null;
    try { choisi = localStorage.getItem("pays"); } catch {}
    if (choisi === pays) blocPays.classList.add("confirme");
    blocPays.querySelector(".pays-btn.actif")?.addEventListener("click", () => {
      try { localStorage.setItem("pays", pays); } catch {}
      blocPays.classList.add("confirme");
      form.querySelector("[name=prenom]")?.focus();
    });
  }

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

  // --- lecture / mémorisation du formulaire (dans ce navigateur seulement)
  function lire() {
    const d = {};
    for (const el of form.elements) {
      if (!el.name || el.name.startsWith("_")) continue;
      if (el.closest("[data-si]")?.hidden) continue;
      d[el.name] = el.type === "checkbox" ? el.checked : el.value;
    }
    return d;
  }
  // Vos coordonnées suivent d'une lettre à l'autre (par exemple quand vous changez de pays)
  const IDENTITE = ["civilite", "prenom", "nom", "adresse", "cp", "ville", "lieu"];
  function restaurer() {
    let d;
    try { d = { ...JSON.parse(sessionStorage.getItem("identite") || "{}"), ...JSON.parse(sessionStorage.getItem(CLE) || "{}") }; } catch { d = null; }
    if (!d) return;
    for (const el of form.elements) {
      if (!el.name || el.name.startsWith("_") || !(el.name in d)) continue;
      if (el.type === "checkbox") el.checked = Boolean(d[el.name]); else el.value = d[el.name];
    }
  }
  function conditions() {
    for (const bloc of form.querySelectorAll("[data-si]")) {
      const source = form.elements[bloc.dataset.si];
      const valeurs = bloc.dataset.siValeurs.split("|");
      const v = source?.type === "checkbox" ? String(source.checked) : source?.value;
      bloc.hidden = !valeurs.includes(v);
    }
  }

  // --- aperçu
  function rendre(l) {
    const bloc = (lignes) => lignes.map(esc).join("<br>");
    const paras = l.paragraphes.map((p) =>
      `<p class="${p.masque ? "flou" : ""}">${esc(p.t).replace(/\n/g, "<br>")}</p>`).join("");
    feuille.innerHTML = `
      <div class="l-exp">${bloc(l.expediteur)}</div>
      <div class="l-dest">${bloc(l.destinataire)}</div>
      <div class="l-date">${esc(l.lieuDate)}</div>
      <p class="l-envoi"><b>${esc(l.envoi)}</b></p>
      <p><b>${esc(l.libelles?.objet || "Objet :")} ${esc(l.objet)}</b>${l.references.length ? "<br>" + bloc(l.references) : ""}</p>
      <p>${esc(l.salutation)}</p>
      ${paras}
      <p>${esc(l.formule)}</p>
      <p class="l-sign">${esc(l.signature)}<br><span>${esc((l.libelles?.signature || "Signature").replace(":", ""))}</span></p>
      ${l.pj.length ? `<p class="l-pj"><b>${esc(l.libelles?.pj || "Pièce(s) jointe(s) :")}</b><br>${l.pj.map((x) => "– " + esc(x)).join("<br>")}</p>` : ""}
      ${l.paragraphes.some((p) => p.masque) ? `<div class="bandeau">${esc(T("La suite de la lettre (articles de loi, délais, demandes précises) apparaît en clair dans la version complète."))}</div>` : ""}`;
    const liste = (titre, items) => `<b>${titre}</b><ul>${items.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`;
    boiteInfos.hidden = !l.infos.length;
    boiteInfos.innerHTML = l.infos.length ? liste(esc(T("Bon à savoir")), l.infos) : "";
    boiteAlertes.hidden = !l.alertes.length;
    boiteAlertes.innerHTML = l.alertes.length ? liste(esc(T("Attention")), l.alertes) : "";
  }

  let minuterie, numero = 0, derniereErreurs = ["…"];
  async function apercu() {
    const n = ++numero;
    const donnees = lire();
    try {
      sessionStorage.setItem(CLE, JSON.stringify(donnees));
      sessionStorage.setItem("identite", JSON.stringify(Object.fromEntries(IDENTITE.filter((k) => donnees[k]).map((k) => [k, donnees[k]]))));
    } catch {}
    try {
      const r = await fetch("/api/apercu", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type, donnees, langue, langue_lettre: langueLettre() }),
      });
      const res = await r.json().catch(() => ({}));
      if (n !== numero) return; // une réponse plus récente arrive
      if (!r.ok || !res.lettre) throw new Error(res.erreur || "apercu");
      rendre(res.lettre);
      derniereErreurs = res.erreurs || [];
      manque.textContent = derniereErreurs.length ? T("À compléter : {liste}", { liste: derniereErreurs.join(" · ") }) : "";
    } catch (e) {
      if (n === numero) manque.textContent = T("Aperçu momentanément indisponible. Réessayez dans un instant.");
    }
  }
  function langueLettre() { return form.querySelector("[name=_langue_lettre]:checked")?.value || ""; }
  const planifier = () => { clearTimeout(minuterie); minuterie = setTimeout(apercu, 350); };
  form.addEventListener("input", () => { conditions(); planifier(); });
  form.addEventListener("change", () => { conditions(); planifier(); });
  form.addEventListener("submit", (e) => e.preventDefault());

  // --- recherche du destinataire : on tape le nom, l'adresse se remplit
  const org = form.querySelector(".recherche-org");
  const orgApi = (() => {
    if (!org) return { verifier: () => {}, init: () => {} };
    const champ = org.querySelector("input");
    const liste = org.querySelector(".suggestions");
    const carte = org.querySelector(".org-choisie");
    const details = [...form.querySelectorAll("[data-detail]")];
    const auto = org.dataset.annuaire === "auto";
    const el = (n) => form.elements[n];
    let resultats = [], actif = -1, choisi = false, minuterieOrg, requete = 0;

    const manuel = document.createElement("button");
    manuel.type = "button";
    manuel.className = "lien";
    manuel.textContent = T("Je saisis l'adresse moi-même");
    org.insertBefore(manuel, carte);

    const montrerDetails = (oui) => { for (const d of details) d.hidden = !oui; manuel.hidden = oui || !auto; };
    const fermerListe = () => { liste.hidden = true; champ.setAttribute("aria-expanded", "false"); actif = -1; };

    function afficherCarte(source) {
      const lignes = [el("org_service")?.value, el("org_adresse")?.value,
        `${el("org_cp")?.value || ""} ${el("org_ville")?.value || ""}`.trim()].filter(Boolean);
      const note = source === "resiliation"
        ? T("Adresse du service résiliation. Vérifiez-la sur votre facture ou votre contrat.")
        : source === "siege"
          ? T("Siège social officiel de l'entreprise. Si votre contrat ou votre facture indique une adresse de résiliation différente, utilisez plutôt celle-ci.")
          : "";
      carte.innerHTML = `<div><b>📍 ${esc(champ.value)}</b><br>${lignes.map(esc).join("<br>")}</div>`
        + (note ? `<p>${esc(note)}</p>` : "") + `<button type="button" class="lien">${esc(T("Modifier l'adresse"))}</button>`;
      carte.hidden = false;
      manuel.hidden = true;
      carte.querySelector("button").addEventListener("click", () => { carte.hidden = true; montrerDetails(true); el("org_adresse")?.focus(); });
    }

    function choisir(r) {
      champ.value = r.nom;
      for (const [k, v] of [["org_service", r.service], ["org_adresse", r.adresse], ["org_cp", r.cp], ["org_ville", r.ville]]) if (el(k)) el(k).value = v || "";
      choisi = true;
      fermerListe();
      montrerDetails(false);
      afficherCarte(r.source);
      planifier();
    }

    function rendreListe() {
      if (!resultats.length) { fermerListe(); return; }
      liste.innerHTML = resultats.map((r, i) => `<li role="option" id="sug-${i}" class="${i === actif ? "actif" : ""}" aria-selected="${i === actif}">
        <b>${esc(r.nom)}</b><span>${esc([r.service, r.adresse, `${r.cp} ${r.ville}`].filter(Boolean).join(", "))}</span>
        <em class="${r.source}">${esc(r.source === "resiliation" ? T("adresse de résiliation") : T("siège social"))}</em></li>`).join("");
      liste.hidden = false;
      champ.setAttribute("aria-expanded", "true");
      liste.querySelectorAll("li").forEach((li, i) => li.addEventListener("mousedown", (e) => { e.preventDefault(); choisir(resultats[i]); }));
    }

    async function chercher() {
      const q = champ.value.trim();
      const n = ++requete;
      if (q.length < 2) { resultats = []; rendreListe(); return; }
      try {
        const r = await fetch(`/api/organismes?pays=${pays}&q=${encodeURIComponent(q)}`);
        const res = await r.json();
        if (n !== requete) return;
        resultats = res.resultats || [];
        actif = -1;
        rendreListe();
      } catch { /* recherche indisponible : saisie manuelle */ }
    }

    champ.addEventListener("input", () => {
      if (choisi) { // le nom change : l'adresse précédente ne vaut plus
        choisi = false;
        carte.hidden = true;
        for (const k of ["org_service", "org_adresse", "org_cp", "org_ville"]) if (el(k)) el(k).value = "";
        montrerDetails(!auto);
      }
      clearTimeout(minuterieOrg);
      minuterieOrg = setTimeout(chercher, 250);
    });
    champ.addEventListener("keydown", (e) => {
      if (liste.hidden) return;
      if (e.key === "ArrowDown" || e.key === "ArrowUp") {
        e.preventDefault();
        actif = (actif + (e.key === "ArrowDown" ? 1 : -1) + resultats.length) % resultats.length;
        rendreListe();
        champ.setAttribute("aria-activedescendant", `sug-${actif}`);
      } else if (e.key === "Enter" && actif >= 0) { e.preventDefault(); choisir(resultats[actif]); }
      else if (e.key === "Escape") { e.stopPropagation(); fermerListe(); }
    });
    champ.addEventListener("blur", () => setTimeout(fermerListe, 150));
    manuel.addEventListener("click", () => { fermerListe(); montrerDetails(true); el("org_adresse")?.focus(); });

    return {
      init() {
        const rempli = el("org_cp")?.value && el("org_ville")?.value;
        if (rempli && auto) { choisi = true; montrerDetails(false); afficherCarte(""); }
        else montrerDetails(!auto || Boolean(rempli));
      },
      // avant l'achat : s'il manque l'adresse, on affiche les champs
      verifier() { if (!(el("org_cp")?.value && el("org_ville")?.value) && champ.value.trim()) { carte.hidden = true; montrerDetails(true); } },
    };
  })();

  // --- achat
  const modale = document.createElement("div");
  modale.className = "modale";
  modale.hidden = true;
  modale.innerHTML = `
    <form class="modale-boite" novalidate>
      <button type="button" class="modale-x" aria-label="${esc(T("Fermer"))}">×</button>
      <h2>${esc(T("Recevoir ma lettre complète"))}</h2>
      ${prixEmail ? `
      <fieldset class="choix-envoi">
        <legend>${esc(T("Comment voulez-vous l'envoyer ?"))}</legend>
        <label><input type="radio" name="m-envoi" value="pdf" checked>
          <span><b>${esc(T("Je télécharge ma lettre"))} — ${esc(prix)}</b><small>${esc(T("PDF prêt à imprimer, à envoyer vous-même en recommandé."))}</small></span></label>
        <label><input type="radio" name="m-envoi" value="email">
          <span><b>${esc(T("Vous l'envoyez pour moi par e-mail"))} — ${esc(prixEmail)}</b><small>${esc(T("Nous l'envoyons à l'entreprise en votre nom. Vous recevez la preuve d'envoi et le PDF ; l'entreprise vous répond directement."))}</small></span></label>
      </fieldset>` : `<p>${esc(T("Votre lettre en PDF, prête à imprimer, avec tous les textes de loi. Le lien de téléchargement vous est aussi envoyé par e-mail."))}</p>`}
      <label for="m-email">${esc(T("Votre adresse e-mail"))}</label>
      <input id="m-email" type="email" autocomplete="email" required placeholder="${esc(T("vous@exemple.fr"))}">
      <div class="bloc-dest" hidden>
        <label for="m-dest">${esc(T("Adresse e-mail de l'entreprise"))}</label>
        <input id="m-dest" type="email" autocomplete="off" placeholder="${esc(T("resiliation@entreprise.com"))}">
        <p class="aide">${esc(T("Elle figure sur votre contrat, vos factures ou dans votre espace client. Vérifiez-la bien : la lettre partira à cette adresse."))}</p>
        <label class="modale-accord"><input type="checkbox" id="m-mandat">
          <span>${esc(T("J'autorise StopContract à envoyer cette lettre en mon nom à cette adresse, avec mon adresse e-mail pour la réponse."))}</span></label>
      </div>
      <label class="modale-accord"><input type="checkbox" id="m-accord">
        <span>${esc(T("J'accepte les conditions générales de vente et je demande la fourniture immédiate de ma lettre : je reconnais perdre ainsi mon droit de rétractation.")).replace(esc(T("conditions générales de vente")), `<a href="${zone.dataset.accueil || "/"}cgv.html" target="_blank">${esc(T("conditions générales de vente"))}</a>`)}</span></label>
      <p class="modale-erreur" role="alert"></p>
      <button class="btn" type="submit">${esc(T("Payer {prix} par carte", { prix }))}</button>
      <p class="petit">${esc(T("Paiement sécurisé sur la page de SumUp. Nous ne voyons jamais vos coordonnées bancaires."))}</p>
    </form>`;
  document.body.appendChild(modale);
  const erreur = modale.querySelector(".modale-erreur");
  const blocDest = modale.querySelector(".bloc-dest");
  const envoiChoisi = () => modale.querySelector("input[name=m-envoi]:checked")?.value || "pdf";
  const majEnvoi = () => {
    const parEmail = envoiChoisi() === "email";
    blocDest.hidden = !parEmail;
    modale.querySelector("button[type=submit]").textContent = T("Payer {prix} par carte", { prix: parEmail ? prixEmail : prix });
  };
  modale.querySelectorAll("input[name=m-envoi]").forEach((r) => r.addEventListener("change", () => {
    majEnvoi();
    if (envoiChoisi() === "email") modale.querySelector("#m-dest").focus();
  }));
  const fermer = () => { modale.hidden = true; };
  modale.querySelector(".modale-x").addEventListener("click", fermer);
  modale.addEventListener("click", (e) => { if (e.target === modale) fermer(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") fermer(); });

  btnAchat.addEventListener("click", async () => {
    clearTimeout(minuterie);
    await apercu();
    if (derniereErreurs.length) {
      orgApi.verifier();
      const premier = form.querySelector(":invalid") || form.querySelector("input,select,textarea");
      premier?.focus();
      manque.classList.add("secoue");
      setTimeout(() => manque.classList.remove("secoue"), 600);
      return;
    }
    erreur.textContent = "";
    modale.hidden = false;
    modale.querySelector("#m-email").focus();
  });

  // « Ou envoyée pour vous par e-mail… » : ouvre la même fenêtre, option e-mail déjà choisie
  zone.querySelector(".option-email")?.addEventListener("click", () => {
    const radio = modale.querySelector("input[name=m-envoi][value=email]");
    if (radio) { radio.checked = true; majEnvoi(); }
    btnAchat.click();
  });

  modale.querySelector("form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = modale.querySelector("#m-email").value.trim();
    const accord = modale.querySelector("#m-accord").checked;
    const envoi = envoiChoisi();
    const emailDest = modale.querySelector("#m-dest").value.trim();
    const mandat = modale.querySelector("#m-mandat").checked;
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { erreur.textContent = T("Indiquez une adresse e-mail valide."); return; }
    if (envoi === "email") {
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailDest)) { erreur.textContent = T("Indiquez l'adresse e-mail de l'entreprise."); modale.querySelector("#m-dest").focus(); return; }
      if (emailDest.toLowerCase() === email.toLowerCase()) { erreur.textContent = T("L'adresse de l'entreprise doit être différente de la vôtre."); return; }
      if (!mandat) { erreur.textContent = T("Cochez la case d'autorisation d'envoi pour continuer."); return; }
    }
    if (!accord) { erreur.textContent = T("Cochez la case pour continuer."); return; }
    const bouton = modale.querySelector("button[type=submit]");
    bouton.disabled = true;
    erreur.textContent = "";
    try {
      const r = await fetch("/api/acheter", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type, donnees: lire(), email, accord, langue, langue_lettre: langueLettre(),
          ...(envoi === "email" ? { envoi, email_dest: emailDest, mandat } : {}) }),
      });
      const res = await r.json().catch(() => ({}));
      if (!r.ok || !res.url) throw new Error(res.erreur || T("Le paiement est momentanément indisponible. Réessayez dans quelques minutes."));
      location.href = res.url;
    } catch (err) {
      erreur.textContent = err.message;
      bouton.disabled = false;
    }
  });

  restaurer();
  conditions();
  orgApi.init();
  apercu();
})();
