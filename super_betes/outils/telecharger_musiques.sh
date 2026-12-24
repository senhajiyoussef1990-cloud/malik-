#!/bin/bash
# Musiques libres de droit : Kevin MacLeod (incompetech.com), licence CC BY 4.0 (créditer dans la description).
set -e
D="$(dirname "$0")/../musique_libre"; mkdir -p "$D"
while read -r t; do [ -f "$D/$t.mp3" ] || curl -sf -o "$D/$t.mp3" "https://incompetech.com/music/royalty-free/mp3-royaltyfree/${t// /%20}.mp3"; done <<'L'
Bossa Antigua
Carefree
Fig Leaf Rag
Fluffing a Duck
Hep Cats
Hillbilly Swing
Investigations
Local Forecast - Elevator
Merry Go
Mining by Moonlight
Monkeys Spinning Monkeys
Overcast
Pamgaea
Pixelland
Quirky Dog
Run Amok
Scheming Weasel faster
Smooth Lovin
Sneaky Adventure
Sneaky Snitch
Spy Glass
Thatched Villagers
Wallpaper
Chase
Clash Defiant
Hitman
Movement Proposition
Stormfront
Volatile Reaction
L
