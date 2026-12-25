# photo : (auteur, licence, page Wikimedia Commons) ; image recadrée
SOURCES = {'kangourou.jpg': ('Yu Chu Chin', 'CC BY 4.0', 'https://commons.wikimedia.org/wiki/File:Macropus_giganteus_in_Cleland_Wildlife_Park.jpg'),
 'rascasse.jpg': ('Raita Futo', 'CC BY 2.0', 'https://commons.wikimedia.org/wiki/File:Lionfish_(24042042696).jpg'),
 'serpent.jpg': ('Q Phia', 'CC BY 2.0', 'https://commons.wikimedia.org/wiki/File:Sea_snake.jpg'),
 'aigle.jpg': ('NH53', 'CC BY 2.0', 'https://commons.wikimedia.org/wiki/File:Polemaetus_bellicosus_-Etosha_National_Park,_Namibia-8.jpg'),
 'plat.jpg': ('Vsevolod', 'CC BY 4.0', 'https://commons.wikimedia.org/wiki/File:Bothus_mancus_293598231.jpg'),
 'orchidee.jpg': ('sunoochi', 'CC BY 2.0', 'https://commons.wikimedia.org/wiki/File:Phalaenopsis_schilleriana_%27-180501%27_Rchb.f.,_Hamburger_Garten-_Blumenzeitung_16_115_(1860)_(45898566845).jpg')}
PHOTOS = {k: f'© {a} · {l}' for k, (a, l, p) in SOURCES.items()}
