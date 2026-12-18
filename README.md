# Ma Lettre Prête : générateur de lettres de résiliation

Le visiteur choisit une lettre (box internet, assurance, mutuelle, préavis de logement…) et remplit
un formulaire simple. Il voit un **aperçu gratuit** dont la suite est floutée, paie **1,49 €** par carte
sur la page sécurisée **SumUp**, puis télécharge aussitôt sa lettre personnalisée en PDF.
Tout est automatique : vous n'intervenez pas, l'argent arrive sur votre compte SumUp.

## Ce qu'il y a dans le dépôt

| Fichier | Rôle |
|---|---|
| `netlify/functions/_lib/modeles.mjs` | **Les 16 modèles de lettres** : champs du formulaire, texte, articles de loi, délais calculés, conseils. Le prix (`PRIX_LETTRE`) est défini ici aussi. |
| `netlify/functions/_lib/annuaire.mjs` | **Recherche du destinataire** : le client tape le nom de la société, l'adresse se remplit. Adresses de résiliation connues (liste courte, à revérifier chaque année), sinon siège social officiel via l'annuaire des entreprises de l'État (recherche-entreprises.api.gouv.fr, gratuit, sans clé). |
| `netlify/functions/_lib/pdf.mjs` | Met la lettre en page en PDF (A4, adresse placée pour enveloppe à fenêtre) |
| `netlify/functions/` | `apercu` (aperçu flouté), `acheter`, `sumup-webhook`, `commande`, `telecharger`, `purge` (effacement quotidien des données) |
| `outils/construire_site.mjs` | Crée toutes les pages du site (`site/`) à partir des modèles |
| `outils/test_vente.mjs` | Teste les 16 modèles et le parcours d'achat complet, sans vrai paiement (`npm test`) |
| `site/assets/` | Style, script du formulaire (`generateur.js`) et de la page de commande |

Après une modification des modèles ou du nom du site : `node outils/construire_site.mjs`, puis `npm test`.

## Les lettres

- **Abonnements** : box internet, forfait mobile, abonnement reconduit (loi Chatel), salle de sport, électricité/gaz, compte bancaire
- **Assurances** : auto/habitation après 1 an (loi Hamon), à l'échéance, mutuelle, changement de situation, vente du véhicule
- **Logement** : préavis du locataire (délai de 1 ou 3 mois calculé), restitution du dépôt de garantie
- **Achats** : rétractation 14 jours, garantie légale de conformité, contestation d'un prélèvement

Chaque page affiche les délais et les pièces à joindre, et alerte en cas de délai dépassé.
⚠️ Ce sont des modèles, pas des conseils juridiques. Faites-les relire si possible, et revérifiez-les
une fois par an (la date de mise à jour est `MAJ_JURIDIQUE` dans `modeles.mjs`).

## Mise en route

1. **Nom et mentions légales** : dans `outils/construire_site.mjs`, complétez `EDITEUR` (nom de la SRL, numéro d'entreprise BCE,
   RPM, siège social, e-mail, numéro de TVA), et éventuellement `MARQUE` et
   `SITE_URL`. Puis lancez `node outils/construire_site.mjs`.
2. **SumUp** : vérifiez que le paiement en ligne est activé, puis créez une clé API **dédiée à ce site** :
   me.sumup.com, puis profil, *Paramètres*, *Pour les développeurs*, *Toolkit*, *Clés API*, puis *Créer*.
   Notez aussi votre **code marchand** (souvent il commence par « M », visible dans votre profil).
3. **Netlify** : créez le site à partir de ce dépôt GitHub. Dans *Site configuration*, puis
   *Environment variables*, ajoutez :

   | Variable | Valeur |
   |---|---|
   | `SUMUP_API_KEY` | votre clé API SumUp (secrète, ne la donnez à personne) |
   | `SUMUP_MERCHANT_CODE` | votre code marchand |
   | `RESEND_API_KEY` *(optionnel)* | clé Resend pour envoyer le lien par e-mail |
   | `EMAIL_FROM` *(optionnel)* | ex. `Ma Lettre Prête <lettres@votre-domaine.fr>` (domaine vérifié chez Resend) |

   Sans `RESEND_API_KEY`, la vente fonctionne quand même : le client télécharge depuis sa page de commande.
4. **Premier essai** : achetez une lettre avec votre propre carte, vérifiez le PDF, puis
   remboursez-vous depuis SumUp.
5. **Google** : ajoutez le site dans Google Search Console et envoyez `sitemap.xml`.

## Fonctionnement de la vente

1. Pendant la saisie, `/api/apercu` renvoie la lettre avec tout sauf le premier paragraphe brouillé
   (le texte n'est jamais envoyé en clair au navigateur avant paiement).
2. « Obtenir ma lettre » : e-mail et accord CGV/renonciation à la rétractation, puis `/api/acheter`
   vérifie le formulaire et crée le paiement SumUp au prix fixé par le serveur.
3. SumUp prévient le site (`/api/sumup-webhook`). Ce message n'est pas signé, donc le site **relit toujours
   le paiement chez SumUp** et vérifie le statut, le montant et la référence avant de livrer.
4. Le client télécharge son PDF (`/api/telecharger`, 10 fois maximum, pendant 30 jours).
5. Chaque nuit, `purge` efface les commandes payées depuis plus de 30 jours et les commandes
   non payées depuis plus de 2 jours (RGPD).

## Faire venir des visiteurs

Chaque lettre a sa propre page, optimisée pour les recherches du type « lettre résiliation box internet »
ou « préavis logement 1 mois ». Pour gagner des visites : inscrivez le site dans Google Search Console,
ajoutez de nouveaux modèles (un modèle de plus dans `modeles.mjs` donne une page de plus), et partagez
les pages dans les forums et groupes d'entraide consommateurs.
