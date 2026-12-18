"""Génère les pages secondaires du site (blog, pages légales, sitemap).

Usage : python3 outils/construire_pages.py
Pour ajouter un article : ajoutez une entrée dans ARTICLES puis relancez.
"""
import datetime as dt
import os

ICI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "site")
# À remplacer par votre adresse définitive (ex : https://plume-planning.fr)
SITE_URL = os.environ.get("SITE_URL", "https://plume-et-planning.netlify.app")

# ⚠️ À COMPLÉTER avant de vendre (obligatoire en France) — voir README
EDITEUR = {
    "nom": "[Votre nom et prénom]",
    "statut": "[Micro-entrepreneur — SIRET : à compléter]",
    "adresse": "[Votre adresse postale]",
    "email": "[votre adresse e-mail de contact]",
    # Mention habituelle en micro-entreprise sous la franchise de TVA (à faire confirmer par l'URSSAF ou un comptable)
    "tva": "TVA non applicable, article 293 B du CGI",
}

ENTETE = """<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{titre} — Plume &amp; Planning</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><circle cx='50' cy='50' r='48' fill='%237c9a88'/><text x='50' y='68' font-size='52' text-anchor='middle' fill='white' font-family='Georgia' font-style='italic'>P</text></svg>">
  <link rel="stylesheet" href="/assets/style.css">
  {extra}
</head>
<body>
<header class="entete">
  <div class="conteneur">
    <a class="logo" href="/">Plume <span>&amp;</span> Planning</a>
    <nav class="nav">
      <a href="/#planners">Planners</a>
      <a href="/#gratuit">Gratuit</a>
      <a href="/blog/">Conseils</a>
      <a class="btn petit" href="/#planners">Voir les planners</a>
    </nav>
  </div>
</header>
<main class="section"><div class="etroit texte">
"""

PIED = """
</div></main>
<footer class="pied">
  <div class="conteneur">
    <div>© <span id="annee"></span> Plume &amp; Planning</div>
    <div><a href="/blog/">Conseils</a><a href="/mentions-legales.html">Mentions légales</a><a href="/cgv.html">CGV</a></div>
  </div>
</footer>
<script src="/assets/boutique.js"></script>
</body>
</html>
"""


def encart(produit, texte, libelle):
    return f"""<div class="encart"><p>{texte}</p>
<a class="btn" data-produit="{produit}" href="#">{libelle}</a>
<a class="btn secondaire" href="/gratuit/echantillon-gratuit.pdf" download style="margin-left:.5rem">Échantillon gratuit</a></div>"""


ARTICLES = [
    {
        "fichier": "faire-son-budget-mensuel.html",
        "titre": "Comment faire son budget mensuel en 5 étapes simples",
        "description": "La méthode simple pour faire son budget mensuel : lister ses revenus, ses dépenses fixes et variables, fixer un objectif d'épargne et suivre ses dépenses.",
        "resume": "La méthode simple en 5 étapes pour savoir où passe votre argent.",
        "corps": """
<p>Vous arrivez à la fin du mois sans savoir où est passé votre argent ? Vous n'êtes pas seul. Faire un budget n'a rien de compliqué : il suffit d'une méthode et de quelques minutes par semaine. Voici comment faire, étape par étape.</p>
<h2>1. Listez tous vos revenus</h2>
<p>Salaire, allocations, pension, revenus d'un travail indépendant… Notez le montant <strong>net</strong> que vous recevez réellement chaque mois. Si vos revenus varient, prenez le mois le plus bas des six derniers : vous serez prudent.</p>
<h2>2. Notez vos dépenses fixes</h2>
<p>Ce sont celles qui reviennent chaque mois avec un montant à peu près identique : loyer ou crédit, électricité, assurances, téléphone, internet, transports, abonnements. Reprenez vos trois derniers relevés bancaires pour n'en oublier aucune.</p>
<h2>3. Estimez vos dépenses variables</h2>
<p>Courses, carburant, sorties, vêtements, cadeaux… C'est ici que se cachent les fuites. Fixez un montant maximum pour chaque catégorie. Pour les courses, <a href="/blog/planifier-ses-repas-semaine.html">planifier ses repas</a> permet souvent d'économiser 15 à 20 %.</p>
<h2>4. Payez-vous en premier</h2>
<p>Décidez d'un montant à épargner <em>dès le début du mois</em>, avant de dépenser. Même 20 € suffisent pour démarrer : l'important est l'habitude. Un défi visuel, comme une grille de 100 cases à colorier, rend l'épargne beaucoup plus motivante.</p>
<h2>5. Suivez vos dépenses et comparez</h2>
<p>Notez chaque dépense au fil du mois, puis comparez le prévu et le réel en fin de mois. Vous verrez immédiatement où ajuster. Après deux ou trois mois, votre budget deviendra naturel.</p>
<h2>Le petit plus : traquez vos abonnements</h2>
<p>Streaming, applications, salle de sport inutilisée… Listez tous vos prélèvements et demandez-vous pour chacun : « Est-ce que je l'utilise vraiment ? » C'est souvent 30 à 50 € récupérés par mois.</p>
""" + encart("planner-budget", "Le <strong>Planner Budget</strong> (39 pages) reprend cette méthode pas à pas. Il contient un exemple de budget entièrement rempli, 12 mois datés avec budget et suivi des dépenses, les défis des 100 cases, des 52 semaines et des 30 jours sans dépense, ainsi que des pages pour l'épargne par projet, les dettes, les abonnements et le patrimoine.", "Planner Budget — 4,90 €"),
    },
    {
        "fichier": "planifier-ses-repas-semaine.html",
        "titre": "Planifier ses repas de la semaine : la méthode qui fait gagner du temps",
        "description": "Comment planifier ses menus de la semaine, faire une liste de courses efficace et réduire le gaspillage alimentaire. Méthode simple et modèle à imprimer.",
        "resume": "Gagnez du temps et de l'argent grâce au menu hebdomadaire.",
        "corps": """
<p>« Qu'est-ce qu'on mange ce soir ? » Si cette question vous stresse tous les jours, la planification des repas va changer votre semaine. Moins de courses impulsives, moins de gaspillage, et plus de temps pour vous.</p>
<h2>Pourquoi planifier ses repas ?</h2>
<p>En planifiant, vous n'achetez que ce dont vous avez besoin, vous cuisinez ce qui est déjà dans le frigo et vous évitez la livraison de dernière minute. Beaucoup de familles constatent une baisse nette de leur budget courses.</p>
<h2>Étape 1 : faites l'inventaire</h2>
<p>Avant de choisir les menus, regardez ce qu'il reste dans le frigo, le congélateur et les placards. Les produits qui arrivent à date deviennent les stars de la semaine.</p>
<h2>Étape 2 : remplissez le menu de la semaine</h2>
<p>Prévoyez les dîners en priorité, puis les déjeuners si vous mangez à la maison. Quelques astuces :</p>
<ul>
<li>Gardez une soirée « restes » pour finir ce qui traîne ;</li>
<li>Alternez plats rapides (moins de 20 min) et plats mijotés du week-end ;</li>
<li>Cuisinez en double et congelez une portion.</li>
</ul>
<h2>Étape 3 : la liste de courses par rayon</h2>
<p>Rangez votre liste par rayon (fruits et légumes, frais, épicerie…) : vous traverserez le magasin une seule fois, sans oublier d'article ni tomber dans les promotions inutiles.</p>
<h2>Étape 4 : le batch cooking</h2>
<p>Une heure le dimanche suffit pour éplucher les légumes, cuire les féculents et préparer deux sauces. En semaine, il ne reste qu'à assembler.</p>
""" + encart("planner-repas", "Le <strong>Planner Repas &amp; Courses</strong> (24 pages) contient 4 semaines de menus déjà remplis, 50 idées de repas rapides, 8 recettes de base, le calendrier des fruits et légumes de saison, un guide de conservation, ainsi que les menus, listes de courses et inventaires à remplir.", "Planner Repas — 3,90 €"),
    },
    {
        "fichier": "tenir-ses-bonnes-resolutions.html",
        "titre": "Tenir ses bonnes résolutions : pourquoi le suivi d'habitudes fonctionne",
        "description": "Comment tenir ses résolutions grâce au suivi d'habitudes (habit tracker) : méthode, exemples d'habitudes et modèle à imprimer.",
        "resume": "Pourquoi le suivi d'habitudes marche mieux que la volonté.",
        "corps": """
<p>Chaque janvier, on se promet de faire du sport, de lire plus ou de mieux dormir… et en février, tout est oublié. Le problème n'est pas la volonté : c'est l'absence de système. Le suivi d'habitudes est l'un des outils les plus simples et les plus efficaces.</p>
<h2>Le principe : ne pas casser la chaîne</h2>
<p>Chaque jour où vous réalisez une habitude, vous cochez une case. Très vite, une chaîne de cases cochées apparaît, et vous n'avez plus envie de la casser. Ce petit plaisir visuel entretient la motivation.</p>
<h2>Commencez petit, vraiment petit</h2>
<p>« Faire 1 heure de sport » est trop ambitieux pour démarrer. Préférez « 10 minutes de marche ». Une habitude minuscule tenue 30 jours vaut mieux qu'une grande résolution abandonnée au bout d'une semaine.</p>
<h2>Exemples d'habitudes à suivre</h2>
<ul>
<li>Boire 8 verres d'eau ;</li>
<li>Lire 10 pages ;</li>
<li>Se coucher avant 23 h ;</li>
<li>Pas d'écran au lit ;</li>
<li>Noter une dépense par jour ;</li>
<li>5 minutes de rangement.</li>
</ul>
<h2>Reliez vos habitudes à un objectif</h2>
<p>Une habitude a plus de sens quand elle sert un objectif clair. Découpez chaque objectif en étapes concrètes avec une date, anticipez les obstacles et prévoyez une récompense.</p>
<h2>Et si je rate un jour ?</h2>
<p>Ce n'est pas grave. La règle d'or : <strong>ne jamais rater deux fois de suite</strong>. Un jour manqué est un accident ; deux jours, c'est le début d'une nouvelle (mauvaise) habitude.</p>
""" + encart("planner-habitudes", "Le <strong>Planner Habitudes &amp; Objectifs</strong> (27 pages) contient un guide complet, 50 idées d'habitudes, la roue de la vie, 12 suivis d'habitudes mensuels datés, des défis de 30 jours, une revue hebdomadaire et un journal de gratitude.", "Planner Habitudes — 4,90 €"),
    },
]


def ecrire(chemin, contenu):
    chemin = os.path.join(ICI, chemin)
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as f:
        f.write(contenu)
    print("✔", os.path.relpath(chemin, ICI))


def page(titre, description, corps, extra="", h1=True):
    tete = ENTETE.format(titre=titre, description=description, extra=extra)
    return tete + (f"<h1>{titre}</h1>\n" if h1 else "") + corps + PIED


def main():
    urls = ["/", "/blog/"]
    for a in ARTICLES:
        ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article",'
              f'"headline":"{a["titre"]}","inLanguage":"fr"}}</script>')
        ecrire(f"blog/{a['fichier']}", page(a["titre"], a["description"], a["corps"], ld))
        urls.append(f"/blog/{a['fichier']}")

    cartes = "\n".join(
        f'<a class="article-carte" href="/blog/{a["fichier"]}"><h3>{a["titre"]}</h3><p>{a["resume"]}</p></a>'
        for a in ARTICLES)
    ecrire("blog/index.html", page(
        "Conseils d'organisation", "Conseils pratiques pour organiser son budget, ses repas et ses habitudes.",
        f'<p>Des guides pratiques pour mieux organiser votre quotidien.</p><div style="display:grid;gap:1rem">{cartes}</div>'))

    e = EDITEUR
    ecrire("mentions-legales.html", page("Mentions légales", "Mentions légales du site Plume & Planning.", f"""
<h2>Éditeur du site</h2>
<p>{e['nom']}<br>{e['statut']}<br>{e['adresse']}<br>Contact : {e['email']}</p>
<h2>Hébergement</h2>
<p>Netlify, Inc. — 512 2nd Street, Suite 200, San Francisco, CA 94107, États-Unis — netlify.com</p>
<h2>Vente et paiement</h2>
<p>Les paiements par carte sont traités par SumUp, prestataire de paiement agréé. Aucune donnée bancaire
ne transite par ce site ni n'y est conservée. {e['tva']}.</p>
<h2>Propriété intellectuelle</h2>
<p>Les planners, textes et visuels de ce site sont protégés. Toute reproduction, revente ou diffusion
des fichiers est interdite. Les fichiers achetés sont réservés à un usage personnel.</p>
<h2>Données personnelles</h2>
<p>Lors d'un achat, votre adresse e-mail est utilisée pour vous livrer vos fichiers et pour le suivi de votre
commande (factures, assistance). Elle est conservée pendant la durée légale de conservation des pièces comptables.</p>
<p>Si vous vous inscrivez à la lettre d'information, votre adresse e-mail est utilisée uniquement pour vous
prévenir des nouveaux planners. Elle n'est jamais revendue. Vous pouvez demander sa suppression à tout moment
à l'adresse de contact ci-dessus. Le site n'utilise pas de cookies publicitaires.</p>
"""))

    ecrire("cgv.html", page("Conditions générales de vente", "Conditions générales de vente de Plume & Planning.", f"""
<h2>Produits</h2>
<p>Les produits vendus sont des fichiers numériques au format PDF : une version à imprimer soi-même (A4)
et une version pour tablette. Aucun produit physique n'est expédié.</p>
<h2>Prix et paiement</h2>
<p>Les prix sont indiqués en euros. {e['tva']}. Le paiement s'effectue en ligne par carte bancaire,
sur la page de paiement sécurisée de notre prestataire SumUp.</p>
<h2>Livraison</h2>
<p>Dès la confirmation du paiement, vos fichiers sont téléchargeables sur votre page de commande personnelle.
Le lien est également envoyé à l'adresse e-mail indiquée lors de la commande. Il reste valable un an.</p>
<h2>Droit de rétractation</h2>
<p>Conformément à l'article L221-28 du Code de la consommation, le droit de rétractation ne peut être exercé
pour un contenu numérique fourni sur un support immatériel dont l'exécution a commencé, avec l'accord du
consommateur, avant la fin du délai de rétractation. En validant votre achat, vous acceptez la fourniture
immédiate du fichier et renoncez à ce droit. En cas de fichier défectueux, contactez-nous : nous le remplacerons.</p>
<h2>Licence d'utilisation</h2>
<p>L'achat donne droit à un usage personnel et non commercial : impression illimitée pour vous-même et votre foyer.
La revente, le partage ou la diffusion du fichier, même gratuite, sont interdits.</p>
<h2>Contact</h2>
<p>{e['nom']} — {e['email']}</p>
"""))

    ecrire("commande.html", page("Votre commande", "Téléchargez vos planners.", extra='<meta name="robots" content="noindex">', corps="""
<div id="commande"><p>Vérification de votre paiement…</p></div>
<script>
(function () {
  var zone = document.getElementById("commande");
  var ref = new URLSearchParams(location.search).get("ref");
  var essais = 0;
  function afficher(html) { zone.innerHTML = html; }
  function echapper(s) { var d = document.createElement("div"); d.textContent = s; return d.innerHTML; }
  function verifier() {
    if (!ref) { afficher("<p>Lien de commande incomplet. Utilisez le lien reçu par e-mail.</p>"); return; }
    fetch("/api/commande?ref=" + encodeURIComponent(ref), { cache: "no-store" })
      .then(function (r) { return r.json().catch(function () { return {}; }); })
      .then(function (d) {
        if (d.statut === "payee") {
          var liens = d.liens.map(function (l) {
            return '<p><a class="btn" href="' + l.url + '">⬇ ' + echapper(l.libelle) + '</a></p>';
          }).join("");
          afficher('<div class="encart"><p><b>Merci pour votre achat !</b> Votre commande <b>' + echapper(d.produit) +
            '</b> est prête.</p>' + liens + '</div>' +
            '<p><b>Gardez cette page dans vos favoris</b> : vos liens restent valables un an.' +
            (d.email_envoye ? ' Un e-mail avec ce lien a aussi été envoyé à ' + echapper(d.email) + '.' : '') + '</p>' +
            '<p>Sur tablette : ouvrez la version tablette avec GoodNotes, Notability, Noteshelf ou Samsung Notes ' +
            '(bouton « Partager » puis « Ouvrir dans… »).</p>');
        } else if (d.statut === "echec") {
          afficher('<p>Le paiement n\'a pas abouti et vous n\'avez pas été débité(e). ' +
            '<a href="/#planners">Réessayer</a></p>');
        } else if (d.erreur) {
          afficher("<p>" + echapper(d.erreur) + "</p>");
        } else if (essais++ < 20) {
          afficher("<p>Vérification de votre paiement… (cela peut prendre quelques secondes)</p>");
          setTimeout(verifier, 3000);
        } else {
          afficher("<p>Votre paiement est encore en cours de confirmation. Revenez sur cette page dans " +
            "quelques minutes (gardez-la dans vos favoris), ou contactez-nous si le problème persiste.</p>");
        }
      })
      .catch(function () { if (essais++ < 20) setTimeout(verifier, 3000); });
  }
  verifier();
})();
</script>"""))

    ecrire("merci.html", page("Merci !", "Inscription confirmée.", """
<p>Votre inscription est bien enregistrée. Vous serez prévenu(e) dès qu'un nouveau planner sera disponible.</p>
<p><a class="btn" href="/#planners">Retour aux planners</a></p>"""))

    ecrire("404.html", page("Page introuvable", "Cette page n'existe pas.", """
<p>Oups, cette page n'existe pas (ou plus).</p>
<p><a class="btn" href="/">Retour à l'accueil</a></p>"""))

    today = dt.date.today().isoformat()
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
               '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sitemap += [f"  <url><loc>{SITE_URL}{u}</loc><lastmod>{today}</lastmod></url>" for u in urls]
    sitemap.append("</urlset>")
    ecrire("sitemap.xml", "\n".join(sitemap) + "\n")
    with open(os.path.join(ICI, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")


if __name__ == "__main__":
    main()
