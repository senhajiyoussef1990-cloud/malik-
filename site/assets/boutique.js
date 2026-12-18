// Branche les boutons « Acheter » sur les liens Gumroad définis dans config.js
document.querySelectorAll("[data-produit]").forEach(function (btn) {
  var lien = (window.BOUTIQUE || {})[btn.dataset.produit];
  if (lien) {
    btn.href = lien;
    btn.rel = "noopener";
  } else {
    btn.textContent = "Bientôt disponible";
    btn.setAttribute("aria-disabled", "true");
    btn.addEventListener("click", function (e) { e.preventDefault(); });
  }
});
var annee = document.getElementById("annee");
if (annee) annee.textContent = new Date().getFullYear();
