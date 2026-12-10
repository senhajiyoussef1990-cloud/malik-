"""Textes de publication des épisodes 4 à 8 (saison 1) : titre, accroche, chapitres, tags, sources, Shorts.

Source unique : publication.py et shorts.py lisent ce fichier, et `python textes_saison1.py` écrit
<ep>/youtube.md (chapitres à minuter après la narration) et <ep>/shorts.md.
"""
import os

EP1 = "▶️ Épisode 1 · Les Immortels : https://youtu.be/whgYGUA4m9s\n\n"

INFOS = {
    "ep04_les_batisseurs": {
        "num": 4, "nom": "Les Bâtisseurs", "avant": EP1,
        "titre": "Ces animaux construisent MIEUX que nous 🏗️ (le n°1 n'a même pas de mains) | Super-Bêtes #4",
        "accroche": "Un castor dont le barrage se voit depuis l'espace, un oiseau qui bâtit un immeuble de cent chambres, une araignée qui tend un pont au-dessus d'une rivière, des termites qui ont inventé la climatisation, un dragueur qui décore tout en bleu… et Hervé, le poisson qui dessine des rosaces de deux mètres sans les mains. Bienvenue chez Super-Bêtes Immobilier : aucun de ces architectes n'a de diplôme.",
        "chapitres": {"s0": "Super-Bêtes Immobilier", "s6": "N°6 · Didier, le castor", "s5": "N°5 · Monique, le tisserin républicain", "s4": "N°4 · Nadine, l'araignée de Darwin", "s3": "N°3 · Paulette, la termite", "s2": "N°2 · Thierry, le jardinier satiné", "s1": "N°1 · Hervé, le poisson-globe", "sconclusion": "La vitrine (et ta maison de rêve)"},
        "tags": ["animaux", "animaux incroyables", "animaux bâtisseurs", "castor", "barrage", "tisserin républicain", "nid géant", "araignée de Darwin", "termitière", "jardinier satiné", "oiseau à berceau", "poisson-globe", "cercle mystérieux", "architecture animale", "documentaire animalier", "dessin animé", "science", "nature", "Super-Bêtes"],
        "sources": "Müller-Schwarze, The Beaver 2011 ; Gordon et al., Nature Communications 2020 ; Parcs Canada (castor) · Maclean 1973 ; Lowney et al., Frontiers in Ecology and Evolution 2020 (tisserin républicain) · Agnarsson, Kuntner & Blackledge, PLOS ONE 2010 (araignée de Darwin) · Turner 2000 ; King, Ocko & Mahadevan, PNAS 2015 (termites) · Borgia 1985 ; Bravery et al., Animal Behaviour 2006 (jardinier satiné) · Kawase, Okata & Ito, Scientific Reports 2013 ; Matsuura 2015 (Torquigener albomaculosus)",
        "hashtags": "#animaux #science #superbetes",
        "shorts": [
            {"id": "herve_artiste", "repliques": ["s1_01", "s1_02"], "titre": ["CE POISSON", "EST UN ARTISTE"], "sous": "(2 mètres de dessin)",
             "yt": "Ce poisson dessine des CERCLES de 2 mètres 🐡 (sans les mains) #Shorts",
             "desc": "Pendant des années, des plongeurs japonais ont trouvé des rosaces parfaites dans le sable. Les extraterrestres ? Non : Hervé, un poisson-globe de 12 cm, qui creuse tout ça avec ses nageoires.",
             "tags": "#poissonglobe #ocean #animaux #science #superbetes #shorts",
             "legende": "Ce n'est pas un ovni, c'est Hervé 🐡 12 cm, zéro main, une rosace de 2 mètres. #poissonglobe #animaux #science #pourtoi"},
            {"id": "didier_vu_espace", "repliques": ["s6_03", "s6_04"], "titre": ["SON BARRAGE", "SE VOIT DE L'ESPACE"], "sous": "(850 mètres, sans permis)",
             "yt": "Ce castor a construit un barrage visible depuis l'ESPACE 🦫 (sans permis) #Shorts",
             "desc": "Au Canada, des castors ont bâti un barrage d'environ 850 mètres. On ne l'a trouvé que sur des images satellites. Didier, lui, voulait juste que l'eau arrête de couler.",
             "tags": "#castor #barrage #animaux #science #superbetes #shorts",
             "legende": "Il a fallu des satellites pour retrouver le chantier de Didier 🦫🛰️ #castor #animaux #science #pourtoi"},
            {"id": "thierry_garconniere", "repliques": ["s2_01", "s2_02"], "titre": ["IL DÉCORE", "TOUT EN BLEU"], "sous": "(et il sabote le voisin)",
             "yt": "Cet oiseau décore sa garçonnière TOUT EN BLEU 💙 (même avec des stylos) #Shorts",
             "desc": "Le jardinier satiné construit une allée qui ne sert à rien… sauf à draguer. Plumes, fleurs, bouchons, stylos : tout doit être bleu. Thierry ne sait pas ce qu'est un stylo, mais il est bleu.",
             "tags": "#oiseau #jardiniersatine #animaux #science #superbetes #shorts",
             "legende": "Thierry ne sait pas ce qu'est un stylo. Mais il est bleu 💙 #oiseau #animaux #science #pourtoi"},
        ],
    },
    "ep05_les_empoisonneurs": {
        "num": 5, "nom": "Les Empoisonneurs", "avant": EP1,
        "titre": "Ne touche SURTOUT PAS ces animaux ☠️ (la n°1 tient sur un pouce) | Super-Bêtes #5",
        "accroche": "Un primate qui lèche son coude pour mordre, un oiseau aux plumes toxiques, un ornithorynque armé d'un éperon, un scarabée qui tire un jet bouillant par le derrière, un escargot qui harponne des poissons… et Dorothée, cinq centimètres de grenouille dorée, assez de poison pour une dizaine d'humains. Bienvenue au centre antipoison des Super-Bêtes. Gardez vos gants.",
        "chapitres": {"s0": "Le centre antipoison", "s6": "N°6 · Laurent, le loris lent", "s5": "N°5 · Pierrot, le pitohui", "s4": "N°4 · Patrice, l'ornithorynque", "s3": "N°3 · Bertrand, le coléoptère bombardier", "s2": "N°2 · Corinne, le cône géographique", "s1": "N°1 · Dorothée, la grenouille dorée", "sconclusion": "L'armoire à poisons (et ta plus grande peur)"},
        "tags": ["animaux", "animaux incroyables", "animaux venimeux", "animaux toxiques", "loris lent", "pitohui", "ornithorynque", "coléoptère bombardier", "cône géographique", "grenouille dorée", "dendrobate", "poison", "venin", "documentaire animalier", "dessin animé", "science", "nature", "Super-Bêtes"],
        "sources": "Nekaris et al., J. Venom. Anim. Toxins 2013 ; Fuller et al., Toxins 2018 (loris lent) · Dumbacher et al., Science 1992 (pitohui) · Fenner et al., Med. J. Aust. 1992 ; Whittington & Belov, Toxins 2014 (ornithorynque) · Aneshansley et al., Science 1969 ; Sugiura & Sato, Biology Letters 2018 (bombardier) · Safavi-Hemami et al., PNAS 2015 (cône géographique) · Myers, Daly & Malkin 1978 ; Tarvin et al., Science 2017 (Phyllobates terribilis)",
        "hashtags": "#animaux #science #superbetes",
        "shorts": [
            {"id": "dorothee_mortelle", "repliques": ["s1_01", "s1_02"], "titre": ["5 CENTIMÈTRES", "ET MORTELLE"], "sous": "(assez pour 10 humains)",
             "yt": "5 cm et assez de poison pour 10 HUMAINS 🐸 (ne la lèche pas) #Shorts",
             "desc": "La grenouille dorée de Colombie est l'un des animaux les plus toxiques du monde. Elle sort en plein jour, en jaune fluo : c'est un panneau « danger ». Dorothée n'a pas besoin de se cacher.",
             "tags": "#grenouille #poison #animaux #science #superbetes #shorts",
             "legende": "Dorothée tient sur un pouce. Ne la mets pas sur ton pouce ☠️🐸 #grenouille #animaux #science #pourtoi"},
            {"id": "bertrand_crapaud", "repliques": ["s3_03", "s3_04"], "titre": ["AVALÉ…", "ET IL RESSORT"], "sous": "(le crapaud vomit)",
             "yt": "Avalé par un crapaud… il RESSORT vivant 🪲 (le crapaud vomit) #Shorts",
             "desc": "Le coléoptère bombardier tire un jet à 100 °C. Même avalé, il continue de tirer depuis l'intérieur du crapaud… qui finit par le recracher. Bertrand s'essuie et repart.",
             "tags": "#insecte #bombardier #animaux #science #superbetes #shorts",
             "legende": "Bertrand est le seul invité qui fait vomir son hôte et repart à pied 🪲 #insecte #animaux #science #pourtoi"},
            {"id": "laurent_coude", "repliques": ["s6_01", "s6_02"], "titre": ["IL LÈCHE SON COUDE", "POUR MORDRE"], "sous": "(primate venimeux)",
             "yt": "Il lève les bras… et ce n'est PAS pour des chatouilles 🙅 #Shorts",
             "desc": "Le loris lent est l'un des seuls primates venimeux. Quand il a peur, il lève les bras, lèche une glande au creux de son coude… et sa salive devient du venin. Laurent ne veut pas de chatouilles.",
             "tags": "#loris #venin #animaux #science #superbetes #shorts",
             "legende": "Laurent lève les bras. Ce n'est pas pour des chatouilles 🙅 #loris #animaux #science #pourtoi"},
        ],
    },
    "ep06_les_rapides": {
        "num": 6, "nom": "Les Rapides", "avant": EP1,
        "titre": "Les animaux les plus RAPIDES du monde ⚡ (flashé à 389 km/h) | Super-Bêtes #6",
        "accroche": "Un poisson qui a menti sur sa vitesse pendant des années, un guépard qui a l'autonomie d'un vieux téléphone, un insecte qui court si vite qu'il devient aveugle, une fourmi qui s'éjecte avec ses dents, un oiseau qui vole 10 mois sans se poser… et Frédéric, le faucon flashé à 389 km/h. Le radar des Super-Bêtes n'était pas prêt.",
        "chapitres": {"s0": "Le radar des Super-Bêtes", "s6": "N°6 · Hugo, le voilier", "s5": "N°5 · Gaston, le guépard", "s4": "N°4 · Thibault, la cicindèle", "s3": "N°3 · Odile, la fourmi à mâchoires-piège", "s2": "N°2 · Martine, le martinet noir", "s1": "N°1 · Frédéric, le faucon pèlerin", "sconclusion": "Le tableau des records (et ta course)"},
        "tags": ["animaux", "animaux incroyables", "animal le plus rapide", "vitesse", "voilier", "guépard", "cicindèle", "fourmi à mâchoires-piège", "martinet noir", "faucon pèlerin", "record", "documentaire animalier", "dessin animé", "science", "nature", "Super-Bêtes"],
        "sources": "Marras et al., Integr. Comp. Biol. 2015 ; Svendsen et al., Biology Open 2016 (voilier) · Wilson et al., Nature 2013 (guépard) · Gilbert, J. Comp. Physiol. A 1997 (cicindèle) · Patek et al., PNAS 2006 (Odontomachus bauri) · Hedenström et al., Current Biology 2016 (martinet noir) · Tucker, J. Exp. Biol. 1998 ; Ratcliffe, Nature 1967 (faucon pèlerin)",
        "hashtags": "#animaux #science #superbetes",
        "shorts": [
            {"id": "frederic_389", "repliques": ["s1_01", "s1_02"], "titre": ["FLASHÉ À", "389 KM/H"], "sous": "(le plus rapide du monde)",
             "yt": "Flashé à 389 KM/H 🦅 (sans moteur, sans essence) #Shorts",
             "desc": "En piqué, le faucon pèlerin est l'animal le plus rapide du monde. Record mesuré : 389 km/h, à côté d'un parachutiste… qu'il a doublé. Frédéric, PV encadré au mur.",
             "tags": "#faucon #vitesse #animaux #science #superbetes #shorts",
             "legende": "Le parachutiste tombait. Frédéric le doublait 🦅 389 km/h. #faucon #animaux #science #pourtoi"},
            {"id": "hugo_menteur", "repliques": ["s6_01", "s6_02"], "titre": ["LE POISSON LE + RAPIDE ?", "IL A MENTI"], "sous": "(sur son CV)",
             "yt": "Le poisson le plus rapide du monde ? Il a MENTI 🐟 (110 → 35 km/h) #Shorts",
             "desc": "On a longtemps écrit que le voilier nageait à 110 km/h. En 2015, des chercheurs l'ont enfin mesuré en pleine chasse : environ 35 km/h. Hugo a menti sur son CV.",
             "tags": "#voilier #poisson #animaux #science #superbetes #shorts",
             "legende": "110 km/h sur les paquets de céréales. 35 km/h dans la vraie vie 🐟 #poisson #animaux #science #pourtoi"},
            {"id": "odile_ejectable", "repliques": ["s3_03", "s3_04"], "titre": ["ELLE S'ÉJECTE", "AVEC SES DENTS"], "sous": "(mâchoires à 230 km/h)",
             "yt": "Cette fourmi s'ÉJECTE avec ses dents 🐜 (mâchoires à 230 km/h) #Shorts",
             "desc": "La fourmi à mâchoires-piège claque ses mandibules à plus de 200 km/h. Et quand elle a peur, elle les claque contre le sol pour s'envoler. Il a fallu 50 000 images par seconde pour la filmer.",
             "tags": "#fourmi #insecte #animaux #science #superbetes #shorts",
             "legende": "Odile s'enfuit en se donnant un coup de mâchoire 🐜 #fourmi #animaux #science #pourtoi"},
        ],
    },
    "ep07_les_parents": {
        "num": 7, "nom": "Les Parents", "avant": EP1,
        "titre": "Les parents les plus FOUS de la nature 👶 (un papa est enceint) | Super-Bêtes #7",
        "accroche": "Une maman kiwi qui pond un œuf énorme, une maman qui sert de buffet à ses bébés, une grenouille qui porte ses petits dans le dos, un papa manchot qui jeûne tout l'hiver, un papa hippocampe enceint… et Odette, la pieuvre qui a gardé ses œufs quatre ans et demi sans manger. Le jury du Prix des Parents de l'Année a beaucoup de mal à départager.",
        "chapitres": {"s0": "Le Prix des Parents de l'Année", "s6": "N°6 · Brigitte, le kiwi", "s5": "N°5 · Sabine, la cécilie", "s4": "N°4 · Pascale, le pipa", "s3": "N°3 · Marcel, le manchot empereur", "s2": "N°2 · Hippolyte, l'hippocampe", "s1": "N°1 · Odette, la pieuvre des grands fonds", "sconclusion": "Le palmarès (et ton parent préféré)"},
        "tags": ["animaux", "animaux incroyables", "parents animaux", "kiwi", "cécilie", "pipa", "crapaud pipa", "manchot empereur", "hippocampe", "papa enceint", "pieuvre", "Graneledone", "record", "documentaire animalier", "dessin animé", "science", "nature", "Super-Bêtes"],
        "sources": "Calder, Scientific American 1979 (kiwi) · Kupfer et al., Nature 2006 ; Mailho-Fontana et al., Science 2024 (cécilies) · Rabb & Rabb, Zoologica 1960 (pipa) · Prévost 1961 ; Gilbert et al., Biology Letters 2006 (manchot empereur) · Vincent & Sadler, Animal Behaviour 1995 ; Stölting & Wilson, BioEssays 2007 (hippocampe) · Robison, Seibel & Drazen, PLOS ONE 2014 (Graneledone boreopacifica)",
        "hashtags": "#animaux #science #superbetes",
        "shorts": [
            {"id": "odette_53_mois", "repliques": ["s1_02", "s1_03"], "titre": ["4 ANS ½", "SANS MANGER"], "sous": "(pour garder ses œufs)",
             "yt": "Elle a gardé ses œufs 4 ANS ½ sans manger 🐙 (record absolu) #Shorts",
             "desc": "Au large de la Californie, un robot sous-marin est revenu 18 fois voir la même pieuvre. Pendant 53 mois, Odette n'a pas lâché ses œufs. Le record de tout le monde animal.",
             "tags": "#pieuvre #ocean #animaux #science #superbetes #shorts",
             "legende": "53 mois sans quitter ses œufs. Même avec un crabe sous le nez 🐙 #pieuvre #animaux #science #pourtoi"},
            {"id": "hippolyte_papa_enceint", "repliques": ["s2_02", "s2_03", "s2_04"], "titre": ["CE PAPA", "EST ENCEINT"], "sous": "(et pas pour de rire)",
             "yt": "Ce papa est ENCEINT 🤰 (et il accouche de 1000 bébés) #Shorts",
             "desc": "Chez les hippocampes, c'est le papa qui porte les œufs dans sa poche, et qui accouche, avec des contractions. Parfois plus de mille bébés, gros comme un grain de riz.",
             "tags": "#hippocampe #papa #animaux #science #superbetes #shorts",
             "legende": "Hippolyte n'a jamais demandé de congé paternité 🤰 #hippocampe #animaux #science #pourtoi"},
            {"id": "sabine_maman_buffet", "repliques": ["s5_01", "s5_02"], "titre": ["SES BÉBÉS", "MANGENT SA PEAU"], "sous": "(et elle est d'accord)",
             "yt": "Ses bébés MANGENT sa peau 😳 (et elle est d'accord) #Shorts",
             "desc": "Chez la cécilie de Taita, la peau de la maman devient épaisse et nourrissante. Ses petits la grattent et la mangent, puis elle repousse. Sabine ne prépare pas le repas : Sabine est le repas.",
             "tags": "#cecilie #amphibien #animaux #science #superbetes #shorts",
             "legende": "Sabine ne prépare pas le repas. Sabine EST le repas 😳 #animaux #science #nature #pourtoi"},
        ],
    },
    "ep08_les_super_sens": {
        "num": 8, "nom": "Les Super-Sens", "avant": EP1,
        "titre": "Ces animaux ont des SUPER-POUVOIRS 🦸 (la n°1 a un 6e sens) | Super-Bêtes #8",
        "accroche": "Un papillon de nuit qui entend mieux que tout le monde, un serpent qui voit la chaleur, une éléphante qui écoute avec ses pieds, une chouette qui chasse dans le noir total, une taupe au nez en étoile qui mange en un clin d'œil… et Colette, la tortue qui traverse l'océan grâce au champ magnétique de la Terre. Dernier épisode de la saison : la Ligue des Super-Bêtes recrute.",
        "chapitres": {"s0": "La Ligue des Super-Bêtes recrute", "s6": "N°6 · Mélanie, la fausse teigne", "s5": "N°5 · Raymond, le crotale", "s4": "N°4 · Éléonore, l'éléphante", "s3": "N°3 · Hector, la chouette effraie", "s2": "N°2 · Étienne, le condylure étoilé", "s1": "N°1 · Colette, la tortue caouanne", "sconclusion": "La Ligue au complet (et le bilan de la saison)"},
        "tags": ["animaux", "animaux incroyables", "super-pouvoirs", "sens des animaux", "fausse teigne", "ouïe", "crotale", "infrarouge", "éléphant", "chouette effraie", "condylure étoilé", "taupe nez en étoile", "tortue caouanne", "magnétisme", "documentaire animalier", "dessin animé", "science", "nature", "Super-Bêtes"],
        "sources": "Moir, Jackson & Windmill, Biology Letters 2013 (Galleria mellonella) · Gracheva et al., Nature 2010 (crotale) · O'Connell-Rodwell, Physiology 2007 (éléphant) · Payne, J. Exp. Biol. 1971 ; Konishi 1973 (chouette effraie) · Catania & Remple, Nature 2005 ; Catania, Nature 2006 (condylure étoilé) · Lohmann et al., Science 2004 ; Brothers & Lohmann, Current Biology 2015 (tortue caouanne)",
        "hashtags": "#animaux #science #superbetes",
        "shorts": [
            {"id": "melanie_300000", "repliques": ["s6_02", "s6_03"], "titre": ["ELLE ENTEND", "300 000 HZ"], "sous": "(record du monde animal)",
             "yt": "Ce petit papillon a les MEILLEURES oreilles du monde 🦋 (et il est moche) #Shorts",
             "desc": "Nous, on entend jusqu'à 20 000 vibrations par seconde. La fausse teigne de la cire : près de 300 000. Le record de tout le monde animal, pour entendre arriver les chauves-souris.",
             "tags": "#papillon #insecte #animaux #science #superbetes #shorts",
             "legende": "Mélanie n'est pas belle. Mais elle entend 15 fois plus aigu que toi 🦋 #insecte #animaux #science #pourtoi"},
            {"id": "raymond_chaleur", "repliques": ["s5_02", "s5_03"], "titre": ["IL VOIT", "LA CHALEUR"], "sous": "(dans le noir total)",
             "yt": "Ce serpent voit la CHALEUR 🐍 (la souris clignote comme un sapin) #Shorts",
             "desc": "Entre l'œil et la narine, le crotale a deux petites fossettes qui captent les infrarouges. Dans le noir total, une souris brille pour lui comme une petite lampe.",
             "tags": "#serpent #crotale #animaux #science #superbetes #shorts",
             "legende": "La souris pense qu'elle est cachée. Elle clignote comme un sapin de Noël 🐍 #serpent #animaux #science #pourtoi"},
            {"id": "etienne_eclair", "repliques": ["s2_02", "s2_03"], "titre": ["IL MANGE EN", "0,12 SECONDE"], "sous": "(avec une étoile sur le nez)",
             "yt": "Il mange en 0,12 SECONDE ⭐ (avec une étoile sur le nez) #Shorts",
             "desc": "Le condylure étoilé est presque aveugle, mais son nez en étoile porte 25 000 capteurs du toucher. Il trouve et avale un ver en à peine plus d'un dixième de seconde : le mangeur le plus rapide du monde.",
             "tags": "#taupe #condylure #animaux #science #superbetes #shorts",
             "legende": "Le temps que tu dises « bon appétit », Étienne a déjà mangé. Trois fois ⭐ #taupe #animaux #science #pourtoi"},
        ],
    },
}

# pour shorts.py : (NOM DE L'ÉPISODE, [spécifications des Shorts])
TOUS = {ep: (i["nom"].upper(), [{k: s[k] for k in ("id", "repliques", "titre", "sous")} | {"plein": True} for s in i["shorts"]]) for ep, i in INFOS.items()}


def description(i, chapitres=None):
    chap = chapitres or "(à minuter après la narration : python publication.py ../" + [k for k, v in INFOS.items() if v is i][0] + ")\n" + "\n".join(i["chapitres"].values())
    return f"""{i['accroche']}

Chaque semaine, Super-Bêtes te présente les animaux les plus bizarres (et les plus forts) de la planète. Abonne-toi pour ne rater aucun épisode !

{i['avant']}⏱️ Chapitres
{chap}

📚 Sources scientifiques
{i['sources']}

Animation et musique originales. Narration : voix de synthèse (ElevenLabs).

{i['hashtags']}"""


def lien(i): return f"« Super-Bêtes #{i['num']} · {i['nom']} »"


def shorts_md(i):
    out = [f"# Shorts — Super-Bêtes #{i['num']} · {i['nom']}\n", f"Chaque Short renvoie vers l'épisode long {lien(i)}.\n"]
    for n, s in enumerate(i["shorts"], 1):
        out.append(f"""---

## Short {n} · `short_{s['id']}.mp4`

Couverture : `anim/sortie/miniatures_shorts/miniature_short_{s['id']}.jpg` · Répliques : {', '.join(s['repliques'])}

**Titre YouTube**
{s['yt']}

**Description YouTube**
{s['desc']}

🎬 L'épisode complet : {lien(i)} (lien juste au-dessus du titre)
{s['tags']}

**Légende TikTok / Instagram**
{s['legende']}
""")
    out.append("""## Réglages pour chaque Short
- **Vidéo associée** (dans YouTube Studio, onglet du Short) : choisir l'épisode long ci-dessus. C'est ce qui affiche le lien cliquable sous le Short.
- Après publication, épingler en commentaire : « 👉 L'épisode complet est sur la chaîne ! »
- TikTok / Instagram : même vidéo, légende ci-dessus ; mettre le lien de la chaîne dans la bio.
""")
    return "\n".join(out)


if __name__ == "__main__":
    RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for ep, i in INFOS.items():
        d = os.path.join(RACINE, ep)
        if not os.path.exists(os.path.join(d, "youtube.md")) or "à minuter" in open(os.path.join(d, "youtube.md")).read():
            open(os.path.join(d, "youtube.md"), "w").write(f"""# Mise en ligne YouTube — {ep}

## Titre
{i['titre']}

## Description
{description(i)}

## Tags
{', '.join(i['tags'])}

## Réglages conseillés
- Catégorie : Science et technologie (ou Éducation)
- Langue de la vidéo et des sous-titres : français ; importer `sous_titres.srt` (après la narration)
- Miniature : `anim/sortie/miniature_{ep[:4]}.jpg`
- Écran de fin : les 20 dernières secondes ; « S'abonner » + l'autre épisode
- Contenu modifié ou synthétique : cocher « oui » uniquement si YouTube le demande pour la voix de synthèse réaliste
""")
        open(os.path.join(d, "shorts.md"), "w").write(shorts_md(i))
        print(ep, "ok")
