"""Fiches officielles de 30 JOURS : copie les dessins retenus et assemble la planche"""
from PIL import Image, ImageDraw, ImageFont
F = '../fiches/'; E = '../epF30/'
L = [('NOAH', 'Noah', '17 ans · le héros', 'b1', 'p2', '#7ab8ff'), ('SARAH', 'Sarah', '17 ans · la meilleure amie', 'b1', 'p1', '#ffc04a'), ('JADE', 'Jade', '17 ans · la nouvelle', 'b4', 'p2', '#4fe0c0'), ('THEO', 'Théo', '16 ans · le clown de la classe', 'b1', 'p1', '#90e060'),
     ('LUCAS', 'Lucas', '18 ans · le caïd', 'b3', 'p2', '#ff6a6a'), ('ILYES', 'Ilyès', '17 ans · le silencieux', 'b1', 'p2', '#c0a0ff'), ('MOREL', 'M. Morel', '52 ans · le prof principal', 'b5', 'p3', '#e8b070'), ('FAURE', 'Mme Faure', '58 ans · la proviseure', 'b1', 'p1', '#c8c8d8')]
f = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s); w, h, m = 460, 805, 24; W, H = 4 * w + 5 * m, 4 * m + 120 + 2 * (h + 120)
c = Image.new('RGB', (W, H), '#0e0c14'); d = ImageDraw.Draw(c); d.text((m, 32), '30 JOURS', font=f(56), fill='#ff3a50'); d.text((m + 350, 46), 'les personnages, version anime', font=f(38), fill='white')
for i, (k, n, r, b, p, col) in enumerate(L):
    x, y = m + (i % 4) * (w + m), 120 + m + (i // 4) * (h + 120 + m)
    for t, s in ((b, 'portrait'), (p, 'pied')): Image.open(f'{E}images/{k}_{t}.jpg').convert('RGB').save(f'{F}officielles/{k}_{s}.png')
    c.paste(Image.open(f'{E}nettes/{k}_{b}.jpg').convert('RGB').resize((w, h), Image.LANCZOS), (x, y)); q = Image.open(f'{E}nettes/{k}_{p}.jpg').convert('RGB').resize((round(w * .29), round(h * .29)), Image.LANCZOS)
    X, Y = x + w - q.width - 10, y + h - q.height - 10; d.rectangle((X - 4, Y - 4, X + q.width + 3, Y + q.height + 3), fill=col); c.paste(q, (X, Y)); d.rectangle((x, y + h, x + w - 1, y + h + 6), fill=col)
    d.text((x + 4, y + h + 16), n, font=f(40), fill='white'); d.text((x + 4, y + h + 68), r, font=f(23), fill=col)
c.save(F + 'PLANCHE_30_JOURS_ANIME.jpg', quality=93); print(c.size)
