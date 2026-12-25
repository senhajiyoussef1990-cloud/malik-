# Photos de l’épisode 1 : (auteur, licence, page Wikimedia Commons) ; images recadrées
SOURCES = {
 'papillon.jpg': ('Matemata', 'CC0', 'https://commons.wikimedia.org/wiki/File:La_farfalla_combattente.jpg'),
 'chenille.jpg': ('Clément Maouche', 'CC BY 4.0', 'https://commons.wikimedia.org/wiki/File:Papilio_machaon_755537602.jpg'),
 'coccinelle.jpg': ('ISAAC THE BOY', 'CC BY 4.0', 'https://commons.wikimedia.org/wiki/File:2024_early_spring_larger_lady_beetle_of_an_unidentified_species_on_a_daisy_Alconbury_Weald_UK.jpg'),
 'grues.jpg': ('Nuzree', 'CC0', 'https://commons.wikimedia.org/wiki/File:Birds-216827_640.jpg'),
}
PHOTOS = {k: f'© {a} · {l}' if l != 'CC0' else f'{a} · CC0' for k, (a, l, p) in SOURCES.items()}
