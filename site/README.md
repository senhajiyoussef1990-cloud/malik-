# Cortexa — test de QI en ligne

Site statique (HTML/CSS/JS, sans dépendance). Ouvrir `index.html` dans un navigateur, ou le déployer tel quel (GitHub Pages, Netlify, Vercel…).

Parcours : accueil → genre → âge → consignes → 20 questions chronométrées (20 min) → analyse → résultat (QI estimé, percentile, courbe de Gauss, détail par catégorie) → bouton « Inviter un ami » (lien `?ref=invite`).

- `questions.js` : banque de questions (matrices dessinées en SVG, suites, logique) et ordre de passage.
- `app.js` : navigation, minuteur, calcul du score, partage.
- `style.css` : thème.

## Paiement : 1 € pour voir le résultat (SumUp, paiement unique, sans abonnement)

À la fin du test, le score est flouté. La personne saisit son e-mail, puis paie 1 € par carte
dans le formulaire SumUp affiché directement sur la page. Frais SumUp en ligne : 2,5 %, sans frais fixes.

Après le paiement, `netlify/functions/sumup.js` vérifie auprès de SumUp que le paiement est bien
de 1 € et payé, puis envoie le résultat par e-mail via **Resend** (`lib/email.js`).
SumUp prévient aussi le site tout seul : l'e-mail part même si la personne ferme la page.
Un seul e-mail par paiement.

### Mise en route

1. **SumUp** : Profil → Développeurs (ou developer.sumup.com) → créer une **clé API** (`sk_live_...`).
   Noter votre **code marchand** (ex. `MXXXXXXX`). Les paiements en ligne doivent être activés sur le compte.
2. **Resend** (resend.com) : vérifier votre nom de domaine, créer une clé API.
3. **Netlify** → Site configuration → Environment variables :
   - `SUMUP_API_KEY` — `sk_live_...`
   - `SUMUP_MERCHANT_CODE` — `MXXXXXXX`
   - `RESEND_API_KEY` — `re_...`
   - `EMAIL_FROM` — ex. `Cortexa <resultats@votre-domaine.fr>`
   - `SITE_URL` — ex. `https://cortexa-qi.netlify.app`
4. **Bancontact** : demander à SumUp (formulaire de contact développeurs) d'activer Bancontact
   pour le « Payment Widget ». Il apparaît alors tout seul dans le formulaire de paiement.
   Après validation dans l'appli bancaire, le client revient sur `/?paiement=retour` et le site vérifie le paiement.
5. Dans `config.js`, passer `sumup: true`, puis redéployer.

Tant que `sumup` vaut `false`, le site est en **mode démo** : le résultat se débloque sans payer.
