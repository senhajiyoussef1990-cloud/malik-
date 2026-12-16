# Cortexa — test de QI en ligne

Site statique (HTML/CSS/JS, sans dépendance). Ouvrir `index.html` dans un navigateur, ou le déployer tel quel (GitHub Pages, Netlify, Vercel…).

Parcours : accueil → genre → âge → consignes → 20 questions chronométrées (20 min) → analyse → résultat (QI estimé, percentile, courbe de Gauss, détail par catégorie) → bouton « Inviter un ami » (lien `?ref=invite`).

- `questions.js` : banque de questions (matrices dessinées en SVG, suites, logique) et ordre de passage.
- `app.js` : navigation, minuteur, calcul du score, partage.
- `style.css` : thème.
