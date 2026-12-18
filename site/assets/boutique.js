// Boutons « Acheter » : fenêtre e-mail + conditions, puis redirection vers le paiement SumUp.
(function () {
  var PRODUITS = {
    "pack-complet": "Pack complet — 12,90 €",
    "agenda-2027": "Agenda 2027 — 6,90 €",
    "planner-budget": "Planner Budget — 4,90 €",
    "planner-habitudes": "Habitudes & Objectifs — 4,90 €",
    "planner-repas": "Repas & Courses — 3,90 €"
  };

  var modale = document.createElement("div");
  modale.className = "modale";
  modale.hidden = true;
  modale.innerHTML =
    '<div class="modale-fond" data-fermer></div>' +
    '<form class="modale-boite" novalidate>' +
    '  <button type="button" class="modale-x" data-fermer aria-label="Fermer">×</button>' +
    '  <h3>Votre commande</h3>' +
    '  <p class="modale-produit"></p>' +
    '  <p class="modale-info">Vous recevez la version à imprimer <b>et</b> la version tablette.</p>' +
    '  <label for="m-email">Votre adresse e-mail (pour recevoir vos fichiers)</label>' +
    '  <input id="m-email" type="email" required autocomplete="email" placeholder="votre@email.fr">' +
    '  <label class="modale-accord"><input type="checkbox" id="m-accord"> ' +
    '  J\'accepte les <a href="/cgv.html" target="_blank">conditions de vente</a>. Je demande à recevoir ' +
    '  le fichier immédiatement et je reconnais perdre mon droit de rétractation une fois le téléchargement possible.</label>' +
    '  <p class="modale-erreur" role="alert"></p>' +
    '  <button class="btn" type="submit">Payer en toute sécurité</button>' +
    '  <p class="modale-secu">🔒 Paiement par carte sur la page sécurisée de notre prestataire SumUp.</p>' +
    '</form>';
  document.body.appendChild(modale);

  var form = modale.querySelector("form");
  var erreur = modale.querySelector(".modale-erreur");
  var bouton = form.querySelector('button[type=submit]');
  var produitCourant = null;

  function ouvrir(p) {
    produitCourant = p;
    modale.querySelector(".modale-produit").textContent = PRODUITS[p] || p;
    erreur.textContent = "";
    modale.hidden = false;
    document.getElementById("m-email").focus();
  }
  function fermer() { modale.hidden = true; bouton.disabled = false; bouton.textContent = "Payer en toute sécurité"; }

  modale.addEventListener("click", function (e) { if (e.target.hasAttribute("data-fermer")) fermer(); });
  document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !modale.hidden) fermer(); });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var email = document.getElementById("m-email").value.trim();
    var accord = document.getElementById("m-accord").checked;
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) { erreur.textContent = "Vérifiez votre adresse e-mail."; return; }
    if (!accord) { erreur.textContent = "Merci de cocher la case pour continuer."; return; }
    erreur.textContent = "";
    bouton.disabled = true;
    bouton.textContent = "Redirection vers le paiement…";
    fetch("/api/acheter", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ produit: produitCourant, email: email, accord: true })
    })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (x) {
        if (x.ok && x.d.url) { window.location.href = x.d.url; return; }
        throw new Error(x.d.erreur || "Erreur");
      })
      .catch(function (err) {
        erreur.textContent = err.message && err.message !== "Failed to fetch" && err.message !== "Erreur"
          ? err.message : "Le paiement est momentanément indisponible. Réessayez dans quelques minutes.";
        bouton.disabled = false;
        bouton.textContent = "Payer en toute sécurité";
      });
  });

  document.querySelectorAll("[data-produit]").forEach(function (btn) {
    btn.addEventListener("click", function (e) { e.preventDefault(); ouvrir(btn.dataset.produit); });
  });

  var annee = document.getElementById("annee");
  if (annee) annee.textContent = new Date().getFullYear();
})();
