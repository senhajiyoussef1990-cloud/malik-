# Cortexa — test de QI en ligne

Site statique (HTML/CSS/JS, sans dépendance). Ouvrir `index.html` dans un navigateur, ou le déployer tel quel (GitHub Pages, Netlify, Vercel…).

Parcours : accueil → genre → âge → consignes → 20 questions chronométrées (20 min) → analyse → résultat (QI estimé, percentile, courbe de Gauss, détail par catégorie) → bouton « Inviter un ami » (lien `?ref=invite`).

- `questions.js` : banque de questions (matrices dessinées en SVG, suites, logique) et ordre de passage.
- `app.js` : navigation, minuteur, calcul du score, partage.
- `style.css` : thème.

## Paiement : 1 € pour voir le résultat (paiement unique, sans abonnement)

À la fin du test, le score est flouté ; le bouton « Voir mon résultat — 1 € » ouvre un Payment Link Stripe.

1. Créer un compte Stripe, puis un produit « Résultat du test de QI » à **1,00 €, paiement unique**.
2. Créer un **Payment Link** pour ce produit. Dans « Après le paiement » → « Rediriger vers votre site » :
   `https://VOTRE-SITE/?session_id={CHECKOUT_SESSION_ID}`
3. Coller le lien dans `config.js` (`link`).
4. Déployer sur **Netlify** (dossier `site/`) et ajouter la variable d'environnement `STRIPE_SECRET_KEY`.
   La fonction `netlify/functions/verify.js` vérifie auprès de Stripe que la session est payée et correspond bien au test.

Sans lien configuré, le site fonctionne en **mode démo** (résultat débloqué sans payer).
Tester d'abord avec les clés et le lien en mode test de Stripe (carte `4242 4242 4242 4242`).
