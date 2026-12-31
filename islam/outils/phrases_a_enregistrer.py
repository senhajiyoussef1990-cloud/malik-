#!/usr/bin/env python3
"""Page à donner à la personne qui enregistre les formules, pour remplacer les voix d'archive.org sans licence connue (formules.py, adhan.py).
Les textes viennent des leçons, la phonétique de cours/phonetique.json. Usage : python phrases_a_enregistrer.py"""
import html, json, re
from pathlib import Path
I = Path(__file__).resolve().parents[1]; cle = lambda s: re.sub(r"[\s،]+", " ", s).strip()
P = {cle(k): v for k, v in json.loads((I / "cours/phonetique.json").read_text()).items()}
A1, A2, LA, TK = "أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ", "أَشْهَدُ أَنَّ مُحَمَّدًا رَسُولُ اللَّهِ", "لَا إِلَٰهَ إِلَّا اللَّهُ", "اللَّهُ أَكْبَرُ اللَّهُ أَكْبَرُ"
SA, FA, QA, KH = "حَيَّ عَلَى الصَّلَاةِ", "حَيَّ عَلَى الفَلَاحِ", "قَدْ قَامَتِ الصَّلَاةُ", "الصَّلَاةُ خَيْرٌ مِنَ النَّوْمِ"
PHRASES = [(LA, "leçons 2, 3 et 5"), (A1, "leçon 3"), ("وَ" + A2, "leçon 3"), (A1 + " وَ" + A2, "leçon 3"), ("أَسْتَغْفِرُكَ وَأَتُوبُ إِلَيْكَ", "leçon 4"), ("بِسْمِ اللَّهِ", "leçons 5 et 6"), ("يَرْحَمُكَ اللَّهُ", "leçon 5"),
           ("أَشْهَدُ أَنْ لَا إِلَٰهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ وَأَشْهَدُ أَنَّ مُحَمَّدًا عَبْدُهُ وَرَسُولُهُ", "leçon 6"), ("اللَّهُمَّ اجْعَلْنِي مِنَ التَّوَّابِينَ وَاجْعَلْنِي مِنَ المُتَطَهِّرِينَ", "leçon 6")]
ADHAN = [(TK, 1), (A1, 2), (A2, 2), (SA, 2), (FA, 2), (TK, 1), (LA, 1)]
IQAMA = [(TK, 1), (A1, 1), (A2, 1), (SA, 1), (FA, 1), (QA, 1), (TK, 1), (LA, 1)]
textes = {cle(m) for f in I.glob("cours/lecon*/segments.json") for s in json.loads(f.read_text()) for m in re.findall(r"[\u0600-\u06ff][\u0600-\u06ff\s،]*[\u0600-\u06ff]", s["texte"])}
assert all(cle(t) in textes for t, _ in PHRASES + ADHAN + IQAMA), [t for t, _ in PHRASES + ADHAN + IQAMA if cle(t) not in textes]
def li(t, note): return f'<li><label><input type="checkbox"><span><span class="a" lang="ar" dir="rtl">{t}</span><i>{html.escape(P[cle(t)])}</i><small>{note}</small></span></label></li>'
fois = lambda n: "une fois" if n == 1 else f"{n} fois"
page = '''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Phrases à enregistrer</title><style>
*{box-sizing:border-box}body{margin:0;background:#0b1615;color:#eef3f0;font:18px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}main{max-width:680px;margin:auto;padding:28px 16px 60px}
h1,h2{font-family:Georgia,serif;font-weight:400}h1{font-size:32px;line-height:1.2;margin:0 0 8px}h2{font-size:25px;margin:40px 0 8px}p{color:#c3d0cc;margin:0 0 14px}ol.r{padding-left:22px;margin:0}ol.r li{margin:0 0 8px}
ul{list-style:none;margin:0;padding:0}ul li{border-top:1px solid #29403d}label{display:flex;gap:14px;padding:14px 0;cursor:pointer}input{width:24px;height:24px;margin:8px 0 0;accent-color:#dcb96a;flex:none}label>span{flex:1;min-width:0}
.a{display:block;font:30px/1.75 "Noto Naskh Arabic","Geeza Pro","Traditional Arabic",serif;text-align:right}i{display:block;color:#dcb96a}small{display:block;color:#a9bab5;font-size:15px}.c{background:#12211f;border-radius:6px;padding:16px;margin:0 0 14px}
@media print{body{background:#fff;color:#000}p,small{color:#333}i{color:#6b4c00}.c{background:#f3f3f3}li{break-inside:avoid}}
</style></head><body><main><h1>Phrases à enregistrer</h1><p>Pour les leçons de la chaîne Taallam, un cours d'islam pour débutants. Merci de nous prêter ta voix.</p>
<h2>Comment enregistrer</h2><ol class="r"><li>Va dans une pièce calme, sans écho : une chambre avec des rideaux, pas une salle vide ni une salle de bains.</li><li>Pose le téléphone à une main de ta bouche. Utilise l'enregistreur vocal, sans musique ni effet.</li><li>Laisse trois secondes de silence au début et à la fin de chaque enregistrement.</li><li>Envoie le fichier original, en pièce jointe. Un message vocal de messagerie abîme le son.</li></ol>
<h2>1. Les phrases des leçons 2 à 6</h2><p>Dis chaque phrase d'un trait, lentement et clairement, sans chanter, comme pour quelqu'un qui l'apprend. Répète chaque phrase deux fois, avec trois secondes de silence entre les deux : on gardera la meilleure.</p><ul>''' + "".join(li(t, n[0].upper() + n[1:]) for t, n in PHRASES) + '''</ul>
<h2>2. L'appel à la prière</h2><p>Leçon 10. Par un muezzin, en entier, comme à la mosquée, dans cet ordre. Une petite pause entre les phrases. « 2 fois » : la phrase est dite deux fois de suite.</p><ul>''' + "".join(li(t, "À dire " + fois(n)) for t, n in ADHAN) + '''</ul>
<p>À part, une seule fois, la phrase de l'aube. Elle ne va pas dans l'appel ci-dessus :</p><ul>''' + li(KH, "Seulement pour la prière de l'aube") + '''</ul>
<h2>3. Le second appel</h2><p>Leçon 10. Par la même personne si possible, en entier, dans cet ordre.</p><ul>''' + "".join(li(t, "À dire " + fois(n)) for t, n in IQAMA) + '''</ul>
<h2>L'accord écrit</h2><p>La personne recopie ce message, le complète et l'envoie. Garde-le.</p><div class="c">Je m'appelle [nom]. J'ai enregistré moi-même ces phrases. J'autorise la chaîne Taallam à utiliser ma voix dans ses vidéos, gratuitement et sans limite de durée, sur YouTube et les autres réseaux, même si les vidéos gagnent de l'argent, et à couper ou régler le son. Je veux que mon nom soit cité : oui / non. Date : [date].</div>
<div class="c a" lang="ar" dir="rtl" style="font-size:23px">اسمي [الاسم]. سجّلتُ هذه العبارات بصوتي. آذن لقناة « تَعَلَّمْ » باستعمال صوتي في مقاطعها مجانًا ودون تحديد مدة، على يوتيوب وغيره من المواقع، حتى إن حققت المقاطع دخلًا، وبقصّ الصوت وضبطه. أرغب في ذكر اسمي: نعم / لا. التاريخ: [التاريخ].</div>
</main></body></html>'''
(I / "phrases_a_enregistrer.html").write_text(page); print(len(PHRASES), "phrases")
