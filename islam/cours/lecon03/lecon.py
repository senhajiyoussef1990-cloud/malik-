# Leçon 3. Suit le livre passage après passage, dans son ordre, sans rien prendre plus loin. La voix parle comme un professeur ; les mots exacts du livre sont à l'écran, avec la page. Parties communes : cours/communs.py
from communs import *
neuf()
NUMERO, TITRE = 3, "Sa parole, le destin et les prophètes"
PLAN = ["Rappel", "Dieu parle", "Le destin", "Les prophètes", "Révision"]
C1 = "رِسَالَة, chapitre 1, p. %s. " + B
T = debut(3, "troisième", "Sa parole, le destin<br>et les prophètes", "chapitre 1", [
 f"Nous continuons à découvrir {DIEU}.",
 "Aujourd'hui, nous parlons de sa parole, du destin et des prophètes."]) + [
rappel(3, "رِسَالَة, chapitre 1, p. 13", [
 ("Que veut dire le mot وَاحِد ?", "Un, unique", "Que veut dire le mot وَاحِد ?", "Un, unique."),
 ("À combien de choses faut-il croire ?", "Six", "Et à combien de choses faut-il croire ?", "Six. Dieu, ses anges, ses livres, ses messagers, le Jour Dernier et la prédestination.")]),
tb(2, "Dieu a parlé à Moïse", C1 % 15, [
 cit(1, "كَلَّمَ مُوسَى بِكَلَامِهِ", None, "« Il a parlé à Moïse avec Sa Parole. »"),
 pt(3, "« il s'est manifesté au Mont qui, frappé par sa Majesté, a été nivelé au sol »")], [
 "Deuxième partie : la parole de Dieu. Dieu a-t-il déjà parlé à un homme ?",
 "Oui. Il a parlé à Moïse, que la paix soit sur lui.",
 "Moïse est un prophète, c'est-à-dire un homme envoyé par Dieu.",
 "Dieu s'est aussi montré à une montagne. Et la montagne s'est écroulée, devant sa grandeur."]),
tb(2, "Le Coran", C1 % 15, [
 cit(1, "وَأَنَّ القُرْآنَ كَلَامُ اللَّهِ لَيْسَ بِمَخْلُوقٍ", None, "« Le Coran est la parole de Dieu, non point créée »")], [
 "Et le Coran ? Voici ce qu'il faut croire.", "C'est la parole de Dieu.",
 "Le ciel, la terre, les hommes ont été créés. Mais la parole de Dieu n'est pas créée.",
 "C'est pourquoi le musulman lit le Coran avec tant de respect : ce n'est pas la parole d'un homme."]),
tb(3, "Le bien et le mal, le doux et l'amer", C1 % "15-16", [
 cit(1, "وَالإِيمَانُ بِالقَدَرِ خَيْرِهِ وَشَرِّهِ<br>حُلْوِهِ وَمُرِّهِ", "wa l-îmânou bi-l-qadari khayrihi wa charrihi houlwihi wa mourrih", "« croire à la prédestination du mal comme du bien ; de ce qui est douceur, comme de ce qui est amertume »")], [
 "Troisième partie : le destin. Dans la vie, il y a des jours doux, et des jours amers.",
 "Le musulman croit que tout cela, c'est Dieu qui l'a décidé : le bien et le mal, le doux et l'amer."]),
tb(3, "Il sait avant", C1 % 16, [
 cit(0, "عَلِمَ كُلَّ شَيْءٍ قَبْلَ كَوْنِهِ", "‘alima koulla chay’in qabla kawnih", "« Il a connaissance de toute chose avant qu'elle ne soit »"),
 pt(1, "Ses serviteurs « ne prononcent point de parole et ne font point d'acte » qu'il n'ait décidé")], [
 "Dieu connaît chaque chose avant qu'elle arrive.",
 "Nos paroles, nos actes : il les connaissait déjà, et il les avait décidés."]),
tb(3, "Celui qu'il guide", C1 % 16, [
 dict(t="cit", q=0, f="« Par sa grâce, il dirige qui il veut dans la bonne voie et il l'assiste »"),
 dict(t="cit", q=1, f="« Dans sa justice, il égare qui il veut et il l'abandonne »"),
 pt(2, "Rien, « dans son royaume », « qui ne résulte point de sa volonté »")], [
 "Par sa grâce, Dieu guide qui il veut, et il l'aide.",
 "Et dans sa justice, il égare qui il veut.",
 "Rien n'arrive dans son royaume sans qu'il le veuille. Et personne ne peut se passer de lui."]),
tb(4, "Pourquoi des envoyés ?", C1 % 17, [
 cit(1, "البَاعِثُ الرُّسُلَ إِلَيْهِمْ لِإِقَامَةِ الحُجَّةِ عَلَيْهِمْ", None, "« …qui leur a envoyé les Prophètes afin que ceux-ci engagent, par leur témoignage, la responsabilité des hommes. »")], [
 "Quatrième partie : les envoyés. Pourquoi Dieu envoie-t-il des prophètes ?",
 "Pour que les hommes connaissent son message, et qu'ils en soient responsables.",
 "Quand le message est arrivé, personne ne peut plus dire : je ne savais pas."]),
dict(p=4, h="Le mot à retenir", e=[
 dict(t="mot", q=0, a="رَسُول", f="envoyé, messager"), dict(t="rep", q=1)],
 s="Mot tiré du passage lu, رِسَالَة, chapitre 1", d=[
 ("Le mot de cette leçon est رَسُول. Il veut dire : envoyé, messager.", .8),
 ("Écoute, puis répète : رَسُول.", 3.0), ("Encore une fois : رَسُول.", 3.0),
 ("Tu entends la ressemblance avec le titre de notre livre ? الرِّسَالَة, c'est le message, la lettre que l'on envoie.", .9)]),
tb(4, "Le dernier des prophètes", C1 % 17, [
 cit(1, "ثُمَّ خَتَمَ الرِّسَالَةَ وَالنِّذَارَةَ وَالنُّبُوَّةَ بِمُحَمَّدٍ نَبِيِّهِ", None, "« Il a clos la série des Prophètes et mis un terme à leur mission d'avertisseurs, avec Muhammad, son Prophète. »")], [
 "Qui est le dernier de ces envoyés ?",
 "C'est مُحَمَّد صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ. Après lui, il n'y a plus de prophète.",
 "Tu te souviens de cette prière ? On l'ajoute toujours après son nom.",
 "Par ces mots, on demande à Dieu de le bénir et de lui accorder le salut."]),
dict(p=4, h="Ce que dit le Coran", e=[
 dict(t="cit", q=0, a="مَّا كَانَ مُحَمَّدٌ أَبَآ أَحَدٖ مِّن رِّجَالِكُمۡ وَلَٰكِن رَّسُولَ ٱللَّهِ وَخَاتَمَ ٱلنَّبِيِّـۧنَۗ وَكَانَ ٱللَّهُ بِكُلِّ شَيۡءٍ عَلِيمٗا ۝٤٠", f="« Muhammad n'a jamais été le père de l'un de vos hommes, mais le messager de Dieu et le dernier des prophètes. » « Allah est Omniscient. »", qf=1)],
 s="Coran, sourate 33, verset 40. Traduction citée en note, رِسَالَة, p. 17 ; fin : M. Hamidullah", d=[
 ("C'est écrit dans le Coran, dans la sourate trente-trois. Écoute.", 0.9),
 ("@033040", 1.2),
 ("En voici le sens : « مُحَمَّد n'a jamais été le père de l'un de vos hommes, mais le messager de Dieu et le dernier des prophètes. »", 0.6),
 ("Et le verset se termine ainsi : « اللَّه est Omniscient. » Il sait tout.", 0.7),
 ("Après lui, il n'y a donc plus de nouveau prophète.", 0.9)]),
dict(p=4, h="Sa mission", e=[
 dict(t="pt", q=1, x="« pour annoncer la bonne nouvelle »"),
 dict(t="pt", q=2, x="« pour avertir »"),
 dict(t="pt", q=3, x="« pour appeler à la religion de Dieu »"),
 dict(t="pt", q=4, x="« un lumineux flambeau »")],
 s=C1 % 17, d=[
 ("Quelle est la mission du Prophète ?", 0.5),
 ("Dieu l'a envoyé annoncer une bonne nouvelle.", 0.5),
 ("Il l'a aussi envoyé avertir. Avertir, c'est prévenir.", 0.5),
 ("Il appelle les gens à la religion de Dieu.", 0.5),
 ("Il est comme une lampe allumée dans la nuit : une lumière qui montre le chemin.", 0.9)]),
tb(4, "Le Livre qu'il a reçu", C1 % 17, [
 cit(1, "وَأَنْزَلَ عَلَيْهِ كِتَابَهُ الحَكِيمَ<br>وَشَرَحَ بِهِ دِينَهُ القَوِيمَ", None, "« Dieu a révélé à son Prophète son Livre plein de sagesse. » « Par lui, il a expliqué sa religion bien établie, a dirigé les hommes dans la voie droite. »")], [
 "À quoi sert ce Livre ?", "Dieu l'a révélé à son Prophète. Révéler, c'est faire connaître.",
 "Quand tu cherches ta route, tu regardes une carte. Le Coran, lui, explique la religion, et il te montre le bon chemin."])] + fin(3, 5, "رِسَالَة, chapitre 1, p. 15-17", [
 ("Le Coran est-il la parole d'un homme ?", "Non, c'est la parole de Dieu", "Le Coran est-il la parole d'un homme ?", "Non. C'est la parole de Dieu."),
 ("Que veut dire le mot رَسُول ?", "Envoyé, messager", "Que veut dire le mot رَسُول ?", "Envoyé, messager."),
 ("Y a-t-il un prophète après Muhammad ?", "Non, il est le dernier", "Y a-t-il un prophète après مُحَمَّد ?", "Non. Il est le dernier.")],
 [("Répéter le mot رَسُول", "Répète le mot رَسُول."),
  ("Réécouter le verset de la sourate 33", "Et réécoute le verset de la sourate trente-trois.")],
 ("Suite du chapitre 1 : le Jour Dernier", "Dans la leçon quatre, nous parlerons du Jour Dernier."), "رِسَالَة, chapitre 1, p. 17-20")
SOURCES = sources("chapitre 1") + '''

**Coran 33:40**
> مَّا كَانَ مُحَمَّدٌ أَبَآ أَحَدٖ مِّن رِّجَالِكُمۡ وَلَٰكِن رَّسُولَ ٱللَّهِ وَخَاتَمَ ٱلنَّبِيِّـۧنَۗ وَكَانَ ٱللَّهُ بِكُلِّ شَيۡءٍ عَلِيمٗا
'''
RELECTEUR = '''- **À vérifier en priorité** : le destin. « Nos paroles, nos actes : il les avait décidés », « il égare qui il veut » : ce sont les mots du livre. Faut-il ajouter que l'homme reste responsable de ses choix ?
- « Dieu s'est aussi montré à une montagne » : la traduction dit « il s'est manifesté au Mont ». Convient-il ?
- Le verset 33:40 vient de la note 3 de la page 17.
- La carte et la lampe sont des comparaisons de nous ; « un lumineux flambeau » est dans le livre.''' + REGLES
