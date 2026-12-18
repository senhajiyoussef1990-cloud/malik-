# StopContract : générateur de lettres de résiliation

Le visiteur choisit une lettre (box internet, assurance, mutuelle, préavis de logement…) et remplit
un formulaire simple. Il voit un **aperçu gratuit** dont la suite est floutée, paie **1,49 €** par carte
sur la page sécurisée **SumUp**, puis télécharge aussitôt sa lettre personnalisée en PDF.
Tout est automatique : vous n'intervenez pas, l'argent arrive sur votre compte SumUp.

Le site couvre **la Belgique, la France et les Pays-Bas**, en **français, néerlandais et anglais**. L'accueil
(`/`, `/nl/`, `/en/`) montre directement la liste des services à résilier. Le pays se choisit sur la
page de la lettre et reste modifiable en haut à droite (le choix est retenu dans le navigateur).
Les lettres pour la France sont rédigées en français, celles pour les Pays-Bas en néerlandais ;
les lettres belges en français ou en néerlandais, au choix du client. La liste des services et leur lettre dans chaque pays est
`SERVICES` dans `outils/construire_site.mjs`.

## Ce qu'il y a dans le dépôt

| Fichier | Rôle |
|---|---|
| `netlify/functions/_lib/modeles_fr.mjs` | **Les 16 lettres françaises** : champs du formulaire, texte, articles de loi, délais calculés, conseils |
| `netlify/functions/_lib/modeles_be.mjs` | **Les 8 lettres belges**, chacune en français et en néerlandais |
| `netlify/functions/_lib/modeles_nl.mjs` | **Les 9 lettres néerlandaises**, rédigées en néerlandais. Pas d'annuaire gratuit des entreprises aux Pays-Bas (l'API de la KVK est payante) : le client saisit l'adresse. |
| `netlify/functions/_lib/base.mjs` | Prix (`PRIX_LETTRE`), pays, langues, dates, formules de politesse |
| `netlify/functions/_lib/traductions.mjs` | **Traductions** néerlandais et anglais de tous les textes du site (clé : le texte français). `node outils/traductions.mjs` liste ceux qui manquent. |
| `netlify/functions/_lib/modeles.mjs` | Registre des lettres, validation du formulaire, rédaction de la lettre |
| `netlify/functions/_lib/annuaire.mjs` | **Recherche du destinataire** : le client tape le nom de la société, l'adresse se remplit. France : adresses de résiliation connues (liste courte, à revérifier chaque année), sinon siège social via recherche-entreprises.api.gouv.fr (officiel, gratuit). Belgique : siège social lu sur la recherche publique de la BCE (kbopub) ; ce n'est pas une API officielle, elle peut changer : le client peut toujours saisir l'adresse lui-même. |
| `netlify/functions/_lib/pdf.mjs` | Met la lettre en page en PDF (A4, adresse placée pour enveloppe à fenêtre) |
| `netlify/functions/` | `apercu` (aperçu flouté), `acheter`, `sumup-webhook`, `commande`, `telecharger`, `purge` (effacement quotidien des données) |
| `outils/construire_site.mjs` | Crée toutes les pages du site (`site/`) à partir des modèles |
| `outils/test_vente.mjs` | Teste les 33 modèles (France, Belgique en FR et NL, Pays-Bas), les traductions, l'annuaire et le parcours d'achat complet, sans vrai paiement (`npm test`) |
| `site/assets/` | Style, script du formulaire (`generateur.js`) et de la page de commande |

Après une modification des modèles ou du nom du site : `node outils/construire_site.mjs`, puis `npm test`.

## Les lettres

### France

- **Abonnements** : box internet, forfait mobile, abonnement reconduit (loi Chatel), salle de sport, électricité/gaz, compte bancaire
- **Assurances** : auto/habitation après 1 an (loi Hamon), à l'échéance, mutuelle, changement de situation, vente du véhicule
- **Logement** : préavis du locataire (délai de 1 ou 3 mois calculé), restitution du dépôt de garantie
- **Achats** : rétractation 14 jours, garantie légale de conformité, contestation d'un prélèvement

### Pays-Bas
- Internet, TV, mobile ; électricité/gaz ; salle de sport ; abonnement reconduit ; assurance après la 1re année
- Préavis du locataire (date de fin calculée) ; restitution de la caution (14 ou 30 jours, Wet goed verhuurderschap)
- Rétractation 14 jours ; garantie légale (conformité)

### Belgique
- Internet, télévision, GSM (loi du 13 juin 2005) ; électricité/gaz ; salle de sport ; assurance à l'échéance (loi du 4 avril 2014, art. 85)
- Renon du bail (préavis de 3 mois et indemnité calculés ; Bruxelles, Wallonie, Flandre) ; libération de la garantie locative
- Rétractation 14 jours (CDE VI.47) ; garantie légale de 2 ans

Chaque page affiche les délais et les pièces à joindre, et alerte en cas de délai dépassé.
⚠️ Ce sont des modèles, pas des conseils juridiques. Faites-les relire si possible, et revérifiez-les
une fois par an (la date de mise à jour est `MAJ_JURIDIQUE` dans `base.mjs`).
⚠️ Les traductions néerlandaises et anglaises ont été écrites sans relecture par un locuteur natif :
faites-les relire (surtout le néerlandais des lettres belges) avant d'en faire la promotion.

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
   | `RESEND_API_KEY` *(optionnel)* | clé Resend : lien de téléchargement par e-mail et option « envoi par e-mail » |
   | `ANTHROPIC_API_KEY` *(optionnel)* | clé Anthropic pour « Remplir avec ma facture » |
   | `STATS_CLE` *(optionnel)* | mot de passe de votre choix (12 caractères au moins) pour voir les statistiques sur `/stats.html` |
   | `EMAIL_FROM` *(optionnel)* | ex. `StopContract <envoi@stopcontract.net>` (domaine vérifié chez Resend) |

   Rappels : rien à régler. La tâche `rappels-envoi` envoie chaque jour les rappels que les clients ont demandés à l'achat (11 mois plus tard).

   Sans `RESEND_API_KEY`, la vente fonctionne quand même : le client télécharge depuis sa page de commande
   (l'option « envoi par e-mail » est alors refusée avec un message clair).

### « Remplir avec ma facture » (lecture par IA)

Sur chaque page de lettre, le client peut envoyer une photo ou un PDF de facture : Claude (Anthropic,
modèle `claude-opus-5-5`) lit le document et remplit le formulaire (identité, adresse, entreprise,
numéros de client/contrat, e-mail de l'entreprise pour l'option d'envoi). Voir `netlify/functions/lire-facture.mjs`
et `netlify/functions/_lib/facture.mjs`.

- Variable `ANTHROPIC_API_KEY` (console.anthropic.com) : sans elle, le bouton n'apparaît pas.
- Coût : environ 2 centimes par facture lue. Limites anti-abus : 6 lectures par visiteur et par heure,
  et `LIMITE_FACTURES_JOUR` (300 par défaut) pour tout le site.
- La facture n'est jamais enregistrée ; l'adresse IP n'est gardée que hachée, 2 jours au plus.

### Option « envoi par e-mail » (2,49 €)

Le client peut demander que StopContract envoie la lettre à l'entreprise :
- la lettre (texte + PDF joint) part de `EMAIL_FROM` vers l'adresse de l'entreprise donnée par le client,
  avec « Répondre à » = l'adresse du client : l'entreprise lui répond directement ;
- le client reçoit aussitôt une preuve d'envoi (date, heure, destinataire, numéro d'envoi Resend) avec le PDF ;
- la page de commande interroge Resend et affiche « remise confirmée » ou « adresse refusée » ;
- si Resend échoue 3 fois, le client reçoit le lien de téléchargement à la place.

Désactivée pour les lettres que la loi impose en recommandé (préavis et caution de location,
résiliation d'assurance en Belgique) : liste `SANS_EMAIL` dans `netlify/functions/_lib/modeles.mjs`.
Le domaine de `EMAIL_FROM` doit être vérifié chez Resend (enregistrements SPF/DKIM), sinon les e-mails
risquent d'arriver en spam chez les entreprises.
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
ajoutez de nouveaux modèles (un modèle de plus dans `modeles_fr.mjs` ou `modeles_be.mjs` donne une page de plus dans chaque langue), et partagez
les pages dans les forums et groupes d'entraide consommateurs.
