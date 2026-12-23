"""fiche_seule.py CLE "Nom" "rôle" portrait.jpg pied.jpg : ajoute un personnage aux fiches officielles et fait sa planche"""
import sys
from PIL import Image, ImageDraw, ImageFont
k, n, r, b, p = sys.argv[1:]; F = '../fiches/'; B, P = Image.open(b).convert('RGB'), Image.open(p).convert('RGB'); B.save(f'{F}officielles/{k}_portrait.png'); P.save(f'{F}officielles/{k}_pied.png')
f = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s); c = Image.new('RGB', (1580, 1590), '#14121a'); d = ImageDraw.Draw(c)
d.text((30, 28), 'LE MANIPULATEUR · saison 2', font=f(38), fill='white'); c.paste(B.resize((750, 1312), Image.LANCZOS), (30, 100)); c.paste(P.resize((750, 1312), Image.LANCZOS), (800, 100))
d.text((34, 1428), n, font=f(56), fill='white'); d.text((34, 1506), r, font=f(36), fill='#ff9ac8'); c.save(f'{F}FICHE_{k}_ANIME.jpg', quality=92)
