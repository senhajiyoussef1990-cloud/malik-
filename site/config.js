// Paiement du résultat : 0,99 €, paiement unique, via SumUp.
// Mettre sumup: true une fois les variables SUMUP_* et RESEND_* renseignées dans Netlify (voir README.md).
// sumup: false = mode démo (le résultat se débloque sans payer).
window.CORTEXA_PAYMENT = {
  sumup: true,
  api: "/.netlify/functions/sumup",
};
