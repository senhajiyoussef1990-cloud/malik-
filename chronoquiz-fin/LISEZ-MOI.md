# Chrono Quiz : vidéos avec la fin « lien en bio »

- `videos/` : les 100 épisodes (branche `quiz`, `quiz/sortie/`), inchangés, plus un écran de fin de 7,7 s
  dans le style du thème : « BON SCORE ? Teste ton cerveau avec le vrai test de QI. LIEN EN BIO, monqitest.com »,
  avec la voix Henri.
- `outils/` : les 3 écrans de fin (foot, logique, culture) et le script qui les fabrique
  (`fin.py` réutilise `quiz/outils/generer.py`).

Les vidéos d'origine ne sont pas réencodées : la fin est simplement collée derrière.
