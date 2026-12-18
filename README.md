# Plume & Planning — boutique de planners PDF à imprimer

Site de vente de produits numériques (planners PDF en français). Après la mise en place,
les ventes se font sans intervention : le client paie sur Gumroad, reçoit son PDF par e-mail,
et l'argent arrive sur votre compte Gumroad (virement automatique vers votre banque).

## Ce qu'il y a dans le dépôt

| Dossier | Contenu |
|---|---|
| `site/` | Le site internet (HTML/CSS), publié tel quel sur Netlify |
| `site/assets/config.js` | **Le seul fichier à modifier** : vos liens Gumroad |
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

## Mise en route (≈ 1 heure, une seule fois)

1. **Statut** : déclarez une micro-entreprise sur autoentrepreneur.urssaf.fr (gratuit),
   obligatoire pour vendre régulièrement en France.
2. **Gumroad** : créez un compte sur gumroad.com, puis pour chaque produit :
   *New product → Digital product*, nom, prix, envoyez **les deux PDF** (imprimable + tablette)
   et les images d'aperçu
   (`site/assets/apercus/`). Renseignez vos coordonnées bancaires dans *Settings → Payments*.
   Gumroad gère le paiement, la livraison du fichier **et la TVA européenne**.
3. **Liens** : copiez l'adresse de chaque produit Gumroad dans `site/assets/config.js`.
4. **Mentions légales** : complétez `EDITEUR` dans `outils/construire_pages.py`
   (nom, SIRET, adresse, e-mail) puis lancez `python3 outils/construire_pages.py`.
5. **Mise en ligne** : Netlify → *Add new site → Import from GitHub* → ce dépôt.
   Le fichier `netlify.toml` configure tout. Chaque modification poussée sur GitHub
   met le site à jour automatiquement.
6. **Google** : ajoutez le site dans Google Search Console et envoyez `sitemap.xml`.

## Faire venir des visiteurs (le vrai levier des revenus)

- **Pinterest** (le plus efficace pour les planners) : créez un compte pro et épinglez
  les images d'aperçu avec un lien vers le site. Une épingle continue d'apporter des
  visiteurs pendant des mois.
- **Etsy** : publiez les mêmes PDF sur Etsy ; on y trouve beaucoup d'acheteurs de planners.
- **Blog** : chaque article répond à une recherche Google. Ajoutez-en dans `ARTICLES`
  (`outils/construire_pages.py`).
- **Chaque automne** : générez l'agenda de l'année suivante en changeant `ANNEE` dans
  `outils/planners/base.py`.
