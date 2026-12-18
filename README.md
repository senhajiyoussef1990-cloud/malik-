# Plume & Planning — boutique de planners PDF à imprimer

Site de vente de produits numériques (planners PDF en français). Après la mise en place,
les ventes se font sans intervention : le client paie par carte sur la page sécurisée **SumUp**,
télécharge aussitôt ses deux PDF (imprimable + tablette) et reçoit le lien par e-mail.
L'argent arrive sur votre compte SumUp.

## Ce qu'il y a dans le dépôt

| Dossier | Contenu |
|---|---|
| `site/` | Le site internet (HTML/CSS), publié tel quel sur Netlify |
| `netlify/functions/` | La vente automatique : paiement SumUp, vérification, livraison, téléchargement |
| `netlify/functions/_lib/catalogue.mjs` | **Les prix** (seule source de vérité) |
| `outils/envoyer_fichiers.mjs` | Envoie les PDF payants dans le stockage privé de Netlify |
| `outils/test_vente.mjs` | Test du parcours d'achat complet, sans vrai paiement (`npm test`) |
| `outils/generer_planners.py` | Crée les 5 PDF à vendre dans `produits/pdf/` (non publiés) |
| `outils/planners/` | Contenu et mise en page de chaque planner |
| `outils/generer_apercus.sh` | Crée les images d'aperçu du site |
| `outils/construire_pages.py` | Crée le blog, les pages légales et le sitemap |

> ⚠️ Le dépôt GitHub est public : les PDF payants **ne sont pas** enregistrés dans git
> (voir `.gitignore`). Pour les recréer : `pip install reportlab python-dateutil` puis
> `python3 outils/generer_planners.py`. Mieux encore : passez le dépôt en privé
> (GitHub → Settings → Danger Zone → Change visibility).

## Produits et prix

| Produit | Fichier | Pages | Prix |
|---|---|---|---|
| Pack complet (les 4 réunis) | `pack-complet.pdf` | 172 | 12,90 € |
| Agenda 2027 — 53 semaines datées, 12 mois, bilans | `agenda-2027.pdf` | 88 | 6,90 € |
| Planner Budget — guide, exemple rempli, 12 mois, défis | `planner-budget.pdf` | 39 | 4,90 € |
| Habitudes & Objectifs — guide, 50 idées, 12 suivis datés | `planner-habitudes.pdf` | 27 | 4,90 € |
| Repas & Courses — menus remplis, recettes, saisons | `planner-repas.pdf` | 24 | 3,90 € |

Chaque produit existe en **deux versions, vendues ensemble** :
- `produits/pdf/*.pdf` : à imprimer (A4) ;
- `produits/pdf/tablette/*-tablette.pdf` : pour GoodNotes, Notability… avec onglets cliquables
  sur le côté de chaque page.
Échantillon gratuit (4 vraies pages, téléchargeable sur le site) : `site/gratuit/echantillon-gratuit.pdf`.

**Régénérer :** `python3 outils/generer_planners.py` puis `bash outils/generer_apercus.sh`
(images du site). Le contenu (textes, menus, recettes) est dans `outils/planners/`.

## Mise en route

1. **Statut** : déclarez une micro-entreprise sur autoentrepreneur.urssaf.fr (gratuit).
2. **SumUp** : vérifiez que le paiement en ligne est activé, puis créez une clé API :
   me.sumup.com, puis profil, *Paramètres*, *Pour les développeurs*, *Toolkit*, *Clés API*, puis *Créer*.
   Notez aussi votre **code marchand** (commence souvent par « M », visible dans votre profil).
3. **Netlify** : créez le site à partir de ce dépôt GitHub. Dans *Site configuration*, puis
   *Environment variables*, ajoutez :

   | Variable | Valeur |
   |---|---|
   | `SUMUP_API_KEY` | votre clé API SumUp (secrète, ne la donnez à personne) |
   | `SUMUP_MERCHANT_CODE` | votre code marchand |
   | `RESEND_API_KEY` *(optionnel)* | clé Resend pour l'e-mail de livraison |
   | `EMAIL_FROM` *(optionnel)* | ex. `Plume & Planning <commandes@votre-domaine.fr>` (domaine vérifié chez Resend) |

   Sans `RESEND_API_KEY`, la vente fonctionne quand même : le client télécharge depuis sa page de commande.
4. **Fichiers** : envoyez les PDF dans le stockage privé :
   `NETLIFY_SITE_ID=… NETLIFY_AUTH_TOKEN=… node outils/envoyer_fichiers.mjs`
5. **Mentions légales** : complétez `EDITEUR` dans `outils/construire_pages.py`, puis
   `python3 outils/construire_pages.py`.
6. **Premier essai** : achetez le planner le moins cher avec votre propre carte, vérifiez le
   téléchargement, puis remboursez-vous depuis SumUp.
7. **Google** : ajoutez le site dans Google Search Console et envoyez `sitemap.xml`.

### Fonctionnement de la vente
1. Le client clique sur « Acheter », indique son e-mail et accepte les CGV (`/api/acheter`).
2. Il paie sur la page SumUp, puis revient sur `commande.html`.
3. SumUp prévient le site (`/api/sumup-webhook`). Le message n'étant pas signé, le site **relit toujours
   le paiement chez SumUp** et vérifie le statut, le montant et la référence avant de livrer.
4. Le client télécharge ses 2 PDF (`/api/telecharger`, 30 téléchargements max., valable 1 an).

## Faire venir des visiteurs (le vrai levier des revenus)

- **Pinterest** (le plus efficace pour les planners) : créez un compte pro et épinglez
  les images d'aperçu avec un lien vers le site. Une épingle continue d'apporter des
  visiteurs pendant des mois.
- **Etsy** : publiez les mêmes PDF sur Etsy ; on y trouve beaucoup d'acheteurs de planners.
- **Blog** : chaque article répond à une recherche Google. Ajoutez-en dans `ARTICLES`
  (`outils/construire_pages.py`).
- **Chaque automne** : générez l'agenda de l'année suivante en changeant `ANNEE` dans
  `outils/planners/base.py`.
