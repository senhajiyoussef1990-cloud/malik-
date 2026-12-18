#!/usr/bin/env python3
"""Prépare la mise en ligne YouTube d'un épisode : titre, description avec chapitres, tags, et sous-titres SRT.

  python publication.py ../ep02_les_arnaqueurs

Le minutage vient de anim/travail/tl_<ep>.json (écrit par rendu_episode.js --tl) : les chapitres
tombent pile au début de chaque section, et les sous-titres reprennent les mots horodatés de la narration.
Écrit <ep>/youtube.md et <ep>/sous_titres.srt.
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__)); RACINE = os.path.dirname(ICI)
ep = os.path.abspath(sys.argv[1]); nom = os.path.basename(ep)
tl = json.load(open(os.path.join(RACINE, "anim", "travail", f"tl_{nom}.json")))
E = json.load(open(os.path.join(ep, "voix", "episode.json")))

INFOS = {
    "ep01_les_immortels": {
        "titre": "Ces animaux REFUSENT de mourir 🧊🦠 (l'un d'eux a survécu dans l'espace) | Super-Bêtes #1",
        "accroche": "Une grenouille qui se congèle tout l'hiver, un axolotl qui refait ses pattes, un requin de 400 ans… et Gérard, le tardigrade qui a survécu au vide spatial. Voici les animaux qui refusent de mourir !",
        "chapitres": {"s0": "Gérard, l'increvable", "s6": "N°6 · Sandrine, la grenouille surgelée", "s5": "N°5 · Kévin, l'axolotl", "s4": "N°4 · Bernard, le rat-taupe nu", "s3": "N°3 · Papy Jean-Claude, le requin du Groenland", "s2": "N°2 · Gérard, le tardigrade", "s1": "N°1 · Josiane, la méduse immortelle", "sconclusion": "Le bilan (et ton pouvoir préféré)"},
        "tags": ["animaux", "animaux incroyables", "tardigrade", "axolotl", "méduse immortelle", "requin du Groenland", "rat-taupe nu", "grenouille des bois", "immortalité", "documentaire animalier", "dessin animé", "science", "nature", "Super-Bêtes"],
        "sources": "Storey ; Larson et al. 2014 (grenouille des bois) · UICN (axolotl) · Buffenstein ; Park et al., Science 2017 (rat-taupe nu) · Nielsen et al., Science 2016 (requin du Groenland) · Jönsson et al. 2008 ; Tsujimoto et al. 2016 (tardigrade) · Piraino et al. 1996 (Turritopsis dohrnii)",
    },
    "ep02_les_arnaqueurs": {
        "avant": "▶️ Épisode précédent · Les Immortels : https://youtu.be/whgYGUA4m9s\n\n",
        "titre": "Les PIRES arnaqueurs de la nature 🕵️ (il fait le mort… et ça marche) | Super-Bêtes #2",
        "accroche": "Un opossum qui joue le cadavre, un oiseau qui crie « au loup » pour voler ton repas, une luciole femme fatale, une mante qui fait plus de vues qu'une fleur, un coucou qui fait garder ses enfants… et Mireille, la pieuvre aux mille visages. Enquête sur les plus grands escrocs du règne animal !",
        "chapitres": {"s0": "La « victime »", "s6": "N°6 · Gilbert, l'opossum qui fait le mort", "s5": "N°5 · Dédé, le drongo menteur", "s4": "N°4 · Vanessa, la luciole femme fatale", "s3": "N°3 · Jessica, la mante orchidée", "s2": "N°2 · Jean-Michel, le coucou", "s1": "N°1 · Mireille, la pieuvre mimétique", "sconclusion": "Les suspects (et ton avocat préféré)"},
        "tags": ["animaux", "animaux incroyables", "opossum", "faire le mort", "drongo", "suricate", "luciole", "mante orchidée", "coucou", "pieuvre mimétique", "camouflage", "mimétisme", "documentaire animalier", "dessin animé", "science", "nature", "Super-Bêtes"],
        "sources": "Francq 1969 ; Gabrielsen & Smith 1985 (opossum) · Flower 2011 ; Flower, Gribble & Ridley, Science 2014 (drongo) · Lloyd 1965, 1975 ; Eisner et al., PNAS 1997 (Photuris) · O'Hanlon et al., The American Naturalist 2014 (mante orchidée) · Davies, Cuckoo 2015 (coucou) · Norman, Finn & Tregenza, Proc. R. Soc. B 2001 (pieuvre mimétique)",
    },
    "ep03_les_costauds": {
        "avant": "▶️ Épisode 1 · Les Immortels : https://youtu.be/whgYGUA4m9s\n\n",
        "titre": "Les animaux les plus FORTS du monde 💪 (le n°1 boxe à 80 km/h) | Super-Bêtes #3",
        "accroche": "Une puce qui saute 100 fois sa taille, une fourmi au cou d'acier, le crocodile à la morsure record, un bousier qui tire 1141 fois son poids… battu par un acarien grand comme un point. Et Rocky, la crevette-mante qui boxe plus fort que tout le monde. Bienvenue au championnat des costauds !",
        "chapitres": {"s0": "Le championnat des costauds", "s6": "N°6 · Ginette, la puce", "s5": "N°5 · Fabrice, la fourmi", "s4": "N°4 · Bruno, le crocodile marin", "s3": "N°3 · Roger, le bousier", "s2": "N°2 · Mimi, l'acarien", "s1": "N°1 · Rocky, la crevette-mante paon", "sconclusion": "Le podium (et ton bras de fer)"},
        "tags": ["animaux", "animaux incroyables", "animal le plus fort", "puce", "fourmi", "crocodile marin", "morsure", "bousier", "acarien", "crevette-mante", "squille", "force", "documentaire animalier", "dessin animé", "science", "nature", "Super-Bêtes"],
        "sources": "Bennet-Clark & Alder 1967 ; Sutton & Burrows, J. Exp. Biol. 2011 (puce) · Nguyen et al., J. Biomech. 2014 (cou de la fourmi) · Erickson et al., PLoS ONE 2012 (morsure du crocodile marin) · Knell & Webberley, Proc. R. Soc. B 2004 (Onthophagus taurus) · Heethoff & Koerner, J. Exp. Biol. 2007 (Archegozetes longisetosus) · Patek et al., Nature 2004 ; Patek & Caldwell, J. Exp. Biol. 2005 (crevette-mante)",
    },
}
import textes_saison1
INFOS.update(textes_saison1.INFOS)
import textes_saison2
INFOS.update(textes_saison2.INFOS)
info = INFOS[nom]
hms = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
chap = [f"{hms(0 if s['id'] == 's0' else tl['S'][s['id']]['debut'] + .5)} {info['chapitres'][s['id']]}" for s in E["sections"]]
_cm = os.path.join(ep, "musique", "credits.json")
credits_musique = (f"Animation originale. Musique : {', '.join(chr(171) + ' ' + t + ' ' + chr(187) for t in json.load(open(_cm)))} de Kevin MacLeod (incompetech.com), licence Creative Commons Attribution 4.0 (creativecommons.org/licenses/by/4.0/).\n" if os.path.exists(_cm) else "Animation et musique originales. ")
md = f"""# Mise en ligne YouTube — {nom}

## Titre
{info['titre']}

## Description
{info['accroche']}

Chaque semaine, Super-Bêtes te présente les animaux les plus bizarres (et les plus forts) de la planète. Abonne-toi pour ne rater aucun épisode !

{info.get('avant', '')}⏱️ Chapitres
{chr(10).join(chap)}

📚 Sources scientifiques
{info['sources']}

{credits_musique}Narration : voix de synthèse (ElevenLabs).

#animaux #science #superbetes

## Tags
{', '.join(info['tags'])}

## Réglages conseillés
- Catégorie : Science et technologie (ou Éducation)
- Langue de la vidéo et des sous-titres : français ; importer `sous_titres.srt`
- Miniature : `anim/sortie/miniature_{nom[:4]}.jpg`
- Écran de fin : les 20 dernières secondes ; « S'abonner » + l'autre épisode
- Contenu modifié ou synthétique : cocher « oui » uniquement si YouTube le demande pour la voix de synthèse réaliste
"""
open(os.path.join(ep, "youtube.md"), "w").write(md)

# ---------------- sous-titres : blocs de 42 caractères max, coupés à la ponctuation, 0,9 s minimum
def srt_t(x): h, r = divmod(max(0, x), 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"
blocs = []
for s in E["sections"]:
    for rid in s["repliques"]:
        r = tl["R"][rid]; cur = []
        for a, b, m in r["mots"]:
            if re.fullmatch(r"\[.*\]", m): continue
            if cur and len(" ".join(x[2] for x in cur) + " " + m) > (52 if m[-1] in ".!?…," else 42): blocs.append(cur); cur = []
            cur.append((r["t"] + a, r["t"] + b, m))
            if m[-1] in ".!?…": blocs.append(cur); cur = []
        if cur: blocs.append(cur)
lignes = []
for i, bl in enumerate(blocs):
    a, b = bl[0][0], max(bl[-1][1] + .25, bl[0][0] + .9)
    if i + 1 < len(blocs): b = min(b, blocs[i + 1][0][0] - .02)
    lignes.append(f"{i + 1}\n{srt_t(a)} --> {srt_t(b)}\n{' '.join(x[2] for x in bl)}\n")
open(os.path.join(ep, "sous_titres.srt"), "w").write("\n".join(lignes))
print(nom, len(chap), "chapitres,", len(blocs), "sous-titres")
