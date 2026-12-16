// Configuration du paiement (1 €, paiement unique).
// 1. Dans Stripe : Produits → créer « Résultat du test de QI » à 1,00 € (paiement unique).
// 2. Créer un Payment Link pour ce produit. Dans « Après le paiement », choisir
//    « Rediriger vers votre site » avec l'URL :  https://VOTRE-SITE/?session_id={CHECKOUT_SESSION_ID}
// 3. Coller le lien ci-dessous (ex. "https://buy.stripe.com/xxxx").
// Laisser vide = mode démo (le résultat se débloque sans payer).
window.CORTEXA_PAYMENT = {
  link: "",
  // Vérification côté serveur (recommandée) : fonction Netlify fournie dans netlify/functions/verify.js.
  // Mettre "" si le site n'est pas hébergé sur Netlify.
  verifyUrl: "/.netlify/functions/verify",
};
