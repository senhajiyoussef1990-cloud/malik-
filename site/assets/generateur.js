// Générateur de lettre : aperçu en direct (gratuit, paragraphes juridiques masqués) et achat.
(() => {
  const zone = document.querySelector(".generateur");
  if (!zone) return;
  const type = zone.dataset.type;
  const prix = zone.dataset.prix;
  const form = zone.querySelector(".formulaire");
  const feuille = zone.querySelector(".feuille");
  const boiteInfos = zone.querySelector(".infos");
  const boiteAlertes = zone.querySelector(".alertes");
  const manque = zone.querySelector(".manque");
  const btnAchat = zone.querySelector(".btn-achat");
  const CLE = `lettre-${type}`;

  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);

  // --- lecture / mémorisation du formulaire (dans ce navigateur seulement)
  function lire() {
    const d = {};
    for (const el of form.elements) {
      if (!el.name) continue;
      if (el.closest("[data-si]")?.hidden) continue;
      d[el.name] = el.type === "checkbox" ? el.checked : el.value;
    }
    return d;
  }
  function restaurer() {
    let d;
    try { d = JSON.parse(sessionStorage.getItem(CLE) || "null"); } catch { d = null; }
    if (!d) return;
    for (const el of form.elements) {
      if (!el.name || !(el.name in d)) continue;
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
      <p><b>Objet : ${esc(l.objet)}</b>${l.references.length ? "<br>" + bloc(l.references) : ""}</p>
      <p>${esc(l.salutation)}</p>
      ${paras}
      <p>${esc(l.formule)}</p>
      <p class="l-sign">${esc(l.signature)}<br><span>Signature</span></p>
      ${l.pj.length ? `<p class="l-pj"><b>Pièce(s) jointe(s) :</b><br>${l.pj.map((x) => "– " + esc(x)).join("<br>")}</p>` : ""}
      ${l.paragraphes.some((p) => p.masque) ? '<div class="bandeau">La suite de la lettre (articles de loi, délais, demandes précises) apparaît en clair dans la version complète.</div>' : ""}`;
    const liste = (titre, items) => `<b>${titre}</b><ul>${items.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`;
    boiteInfos.hidden = !l.infos.length;
    boiteInfos.innerHTML = l.infos.length ? liste("Bon à savoir", l.infos) : "";
    boiteAlertes.hidden = !l.alertes.length;
    boiteAlertes.innerHTML = l.alertes.length ? liste("Attention", l.alertes) : "";
  }

  let minuterie, numero = 0, derniereErreurs = ["…"];
  async function apercu() {
    const n = ++numero;
    const donnees = lire();
    try { sessionStorage.setItem(CLE, JSON.stringify(donnees)); } catch {}
    try {
      const r = await fetch("/api/apercu", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type, donnees }),
      });
      const res = await r.json().catch(() => ({}));
      if (n !== numero) return; // une réponse plus récente arrive
      if (!r.ok || !res.lettre) throw new Error(res.erreur || "Aperçu indisponible");
      rendre(res.lettre);
      derniereErreurs = res.erreurs || [];
      manque.textContent = derniereErreurs.length ? `À compléter : ${derniereErreurs.join(" · ")}` : "";
    } catch (e) {
      if (n === numero) manque.textContent = "Aperçu momentanément indisponible. Réessayez dans un instant.";
    }
  }
  const planifier = () => { clearTimeout(minuterie); minuterie = setTimeout(apercu, 350); };
  form.addEventListener("input", () => { conditions(); planifier(); });
  form.addEventListener("change", () => { conditions(); planifier(); });
  form.addEventListener("submit", (e) => e.preventDefault());

  // --- achat
  const modale = document.createElement("div");
  modale.className = "modale";
  modale.hidden = true;
  modale.innerHTML = `
    <form class="modale-boite" novalidate>
      <button type="button" class="modale-x" aria-label="Fermer">×</button>
      <h2>Recevoir ma lettre complète</h2>
      <p>Votre lettre en PDF, prête à imprimer, avec tous les textes de loi. Le lien de téléchargement vous est aussi envoyé par e-mail.</p>
      <label for="m-email">Votre adresse e-mail</label>
      <input id="m-email" type="email" autocomplete="email" required placeholder="vous@exemple.fr">
      <label class="modale-accord"><input type="checkbox" id="m-accord">
        <span>J'accepte les <a href="/cgv.html" target="_blank">conditions générales de vente</a> et je demande la fourniture immédiate de ma lettre : je reconnais perdre ainsi mon droit de rétractation.</span></label>
      <p class="modale-erreur" role="alert"></p>
      <button class="btn" type="submit">Payer ${esc(prix)} par carte</button>
      <p class="petit">Paiement sécurisé sur la page de SumUp. Nous ne voyons jamais vos coordonnées bancaires.</p>
    </form>`;
  document.body.appendChild(modale);
  const erreur = modale.querySelector(".modale-erreur");
  const fermer = () => { modale.hidden = true; };
  modale.querySelector(".modale-x").addEventListener("click", fermer);
  modale.addEventListener("click", (e) => { if (e.target === modale) fermer(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") fermer(); });

  btnAchat.addEventListener("click", async () => {
    clearTimeout(minuterie);
    await apercu();
    if (derniereErreurs.length) {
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

  modale.querySelector("form").addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = modale.querySelector("#m-email").value.trim();
    const accord = modale.querySelector("#m-accord").checked;
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { erreur.textContent = "Indiquez une adresse e-mail valide."; return; }
    if (!accord) { erreur.textContent = "Cochez la case pour continuer."; return; }
    const bouton = modale.querySelector("button[type=submit]");
    bouton.disabled = true;
    erreur.textContent = "";
    try {
      const r = await fetch("/api/acheter", {
        method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ type, donnees: lire(), email, accord }),
      });
      const res = await r.json().catch(() => ({}));
      if (!r.ok || !res.url) throw new Error(res.erreur || "Le paiement est momentanément indisponible. Réessayez dans quelques minutes.");
      location.href = res.url;
    } catch (err) {
      erreur.textContent = err.message;
      bouton.disabled = false;
    }
  });

  restaurer();
  conditions();
  apercu();
})();
