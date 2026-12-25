"""Ajoute la série 30 JOURS (30 épisodes, sans date) à un « Calendrier des chaînes » : calendrier.py ENTREE.html SORTIE.html"""
import json, sys
from pathlib import Path
s = Path(sys.argv[1]).read_text(); T = json.loads((Path(__file__).parent / 'textes.json').read_text()); assert '"serie": "trente"' not in s, 'série déjà présente'
def rem(a, b, n=1):
    global s; assert s.count(a) == n, (s.count(a), a[:80]); s = s.replace(a, b)
N = [dict(serie='trente', id=f"trente-{d['n']}", num=d['n'], titre=f"J-{d['j']} · {d['titre']}", date='', heure='19 h', fichiers=f"Vidéo : {d['fichier']}", f=dict(
    meta=[['Titre', d['fbt']], ['Description', d['fb']]], yt=[['Titre', d['yt']], ['Description', d['yd']], ['Tags (champ YouTube Studio)', d['tags']]], tt=[['Description', d['tt']]],
    story=[['Texte de la story', f"30 JOURS · J-{d['j']}\n« {d['titre']} »\nNouvel épisode aujourd'hui ⏳\n\nQuestion : {d['q']}"]],
    storytt=[['Texte de la story', f"Nouvel épisode aujourd'hui ⏳\n30 JOURS · J-{d['j']}\n« {d['titre']} »\n\n#psychosaga #30jours #pourtoi"]])) for d in T]
L = s.split('\n'); i = next(k for k, l in enumerate(L) if l.startswith('const DATA=[')); assert L[i].endswith('}];'); L[i] = L[i][:-2] + ', ' + json.dumps(N, ensure_ascii=False)[1:-1] + '];'; s = '\n'.join(L)
rem('--betes:#2e8b57;', '--betes:#2e8b57;--trente:#c62828;'); rem('--betes:#5fd08f;', '--betes:#5fd08f;--trente:#ff6b6b;', 2)
rem('.card.betes{--c:var(--betes)}tr.betes .pill{--c:var(--betes)}', '.card.betes{--c:var(--betes)}tr.betes .pill{--c:var(--betes)}\n.card.trente{--c:var(--trente)}tr.trente .pill{--c:var(--trente)}.lot{background:var(--soft);border-radius:12px;padding:12px 14px;display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:14px}')
rem("['manip','PsychoSaga'],", "['manip','PsychoSaga'],['trente','PsychoSaga · 30 JOURS'],"); rem("manip:'PsychoSaga · Le Manipulateur',", "manip:'PsychoSaga · Le Manipulateur',trente:'PsychoSaga · 30 JOURS',"); rem("manip:'PsychoSaga',betes", "manip:'PsychoSaga',trente:'30 JOURS',betes")
rem('teaser saison 2 le 14 ;', 'teaser saison 2 le 14 ; série « 30 JOURS » en anime ajoutée le 25 décembre : 30 épisodes sans date, à publier quand tu veux ;')
rem("dans l’ordre (chaque épisode, puis ses 6 Shorts). Donne", "dans l’ordre${st.ser==='betes'?' (chaque épisode, puis ses 6 Shorts)':''}. Donne")
# 30 JOURS : programmer toute la série d'un coup, un épisode par jour
rem(" if(U.length){const h=document.createElement('div');h.className='sansdate'", """ if(st.ser==='trente'){const T=DATA.filter(d=>d.serie==='trente'),b=document.createElement('div');b.className='lot';b.innerHTML='<label for="lot">Programmer les 30 épisodes, un par jour, à partir du</label><input type="date" id="lot"><button type="button" class="copy">Programmer</button>';b.querySelector('input').value=dateDe(T[0])||jour.value;
  b.querySelector('button').onclick=()=>{const v=b.querySelector('input').value;if(!v)return;T.forEach((d,i)=>{st.dates[d.id]=add(v,i)});jour.value=v;rendu()};
  if(T.some(d=>dateDe(d))){const x=document.createElement('button');x.type='button';x.className='copy';x.textContent='Enlever les dates';x.onclick=()=>{T.forEach(d=>delete st.dates[d.id]);rendu()};b.append(x)}C.prepend(b)}
 if(U.length){const h=document.createElement('div');h.className='sansdate'""")
Path(sys.argv[2]).write_text(s)
