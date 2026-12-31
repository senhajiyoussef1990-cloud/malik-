"""Ce que toutes les leçons ont en commun, à partir de la 17 : début, rappel, questions, fin, sources. Chaque tableau est au même format que dans les leçons précédentes."""
import re
B, BI = "Trad. L. Bercher, revue par M. Zawi", "السَّلَامُ عَلَيْكُمْ<br>وَرَحْمَةُ اللَّهِ وَبَرَكَاتُهُ"
SAL = BI.replace("<br>", " ")
DIEU = "اللَّه, سُبْحَانَهُ وَتَعَالَى"      # la première fois que Dieu est nommé dans la leçon
P, LIVRE, CORAN = {}, [], []      # phonétique de la leçon ; arabe du livre affiché ; versets affichés
cle = lambda s: re.sub(r"[\s،]+", " ", s.replace("<br>", " ")).strip()
def neuf(): P.clear(); LIVRE.clear(); CORAN.clear()
def ar(a, ph=None):
    if ph: P[cle(a)] = ph
    return a
def cit(q, a, ph, f, t="cit"): LIVRE.append(cle(a)); return dict(t=t, q=q, a=ar(a, ph), f=f)
def geste(q, a, ph, f): return cit(q, a, ph, f, "geste")
def verset(q, ref, a, ph, f, brut): CORAN.append((ref, brut)); return dict(t="mot", q=q, a=ar(a, ph), f=f)
def mot(q, a, ph, f): return dict(t="mot", q=q, a=ar(a, ph), f=f)
def lig(q, a, ph, f, s): return dict(t="lig", q=q, a=ar(a, ph), f=f, s=s)
def pt(q, x): return dict(t="pt", q=q, x=x)
def rep(q): return dict(t="rep", q=q)
def dire(d): d = [x if isinstance(x, tuple) else (x, .6) for x in d]; return d[:-1] + [(d[-1][0], max(.9, d[-1][1]))]
def tb(p, h, s, e, d, g=None): return dict(p=p, h=h, **({"g": g} if g else {}), e=e, s=s, d=dire(d))
def questions(L): return [dict(t="qu", q=2 * i + 1, r=2 * i + 2, x=x[0], y=x[1]) for i, x in enumerate(L)]
def debut(n, ordre, titre, chap, d):
    return [dict(p=0, e=[dict(t="mot", q=0, a=BI, f=f"Bienvenue dans la {ordre} leçon")], d=[(SAL + ".", .5), (f"Bienvenue dans cette {ordre} leçon.", .8)]),
            dict(p=0, e=[dict(t="titre", q=0, n=f"Leçon {n}", x=titre, s=f"Lecture guidée de la رِسَالَة, {chap}")], d=dire(d))]
def rappel(n, s, L):      # L : (question à l'écran, réponse à l'écran, question dite, réponse dite)
    return dict(p=1, h=f"Rappel de la leçon {n - 1}", e=questions(L), s=s, d=[("D'abord, deux questions sur la leçon précédente.", .5)] + [y for x in L for y in ((x[2], 4.0), (x[3], .8))])
def fin(n, p, s, L, travail, suite, s2):      # travail : (écran, voix) ; suite : (écran, voix)
    N = ["Première", "Deuxième", "Troisième"]
    return [dict(p=p, h="Vérifions", e=questions(L), s="Réponses : " + s, d=[("Terminons par trois questions.", .5)] + [y for i, x in enumerate(L) for y in ((f"{N[i]} question. {x[2]}", 4.0), (x[3], .8))]),
            dict(p=p, h="Pour la prochaine fois", e=[pt(i + 1, x[0]) for i, x in enumerate(travail)] + [dict(t="suite", q=len(travail) + 1, n=f"Leçon {n + 1}", x=suite[0])], s=s2 + ". " + B,
                 d=[("Pour la prochaine fois, voici ton travail.", .4)] + [(x[1], .6) for x in travail] + [(suite[1], .6), ("Merci pour ton attention, et prends soin de toi. " + SAL + ".", 2.0)])]
def sources(chap, plus=()):
    vu = []; [vu.append(x) for x in [*LIVRE, *plus] if x not in vu]
    return ("**Livre suivi** : *La Risâla, ou Épître sur les éléments du dogme et de la loi de l'Islam selon le rite malikite*, Ibn Abî Zayd al-Qayrawânî, traduction Léon Bercher, revue et corrigée par Mohammed Zawi, Dar Al-Kotob Al-Ilmiyah, Beyrouth. [Lire en ligne](https://archive.org/details/AlQayrawaniLaRissala). Texte arabe : corpus OpenITI (0386IbnAbiZaydQayrawani.Risala).\n\n"
            f"**Risâla, {chap}**\n" + "\n".join("> " + x for x in vu) + "".join(f"\n\n**Coran {r}** (traduction Hamidullah)\n> {b}" for r, b in CORAN))
REGLES = """
- **Règle du propriétaire** : la voix enseigne comme un professeur, avec des mots simples ; les mots exacts du livre sont à l'écran, avec la page. Les règles dites par la voix sont-elles bien les mêmes que celles de l'écran ?
- Les voyelles de l'arabe et la phonétique ont été ajoutées par nous. Sont-elles justes ?"""
