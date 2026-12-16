// Paiement du résultat : 1 €, paiement unique, via SumUp.
// Mettre sumup: true une fois les variables SUMUP_* et RESEND_* renseignées dans Netlify (voir README.md).
// sumup: false = mode démo (le résultat se débloque sans payer).
window.CORTEXA_PAYMENT = {
  sumup: false,
  api: "/.netlify/functions/sumup",
};
