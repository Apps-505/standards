#!/usr/bin/env bash
# Compare les fichiers communs d'une appli aux références de ce repo : copies/ (même chemin) et configs/.
# À lancer à la racine de l'appli. Sans option : affiche tous les écarts et échoue
# s'il y en a. Avec --copier : remplace les copies par les références.
set -euo pipefail

RACINE=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)
MODE=${1:-verifier}
case "$MODE" in
  verifier | --copier) ;;
  *) echo "Usage : copies.sh [--copier]" >&2; exit 2 ;;
esac
if [ ! -f gradle/libs.versions.toml ]; then
  echo "À lancer à la racine d'une appli (gradle/libs.versions.toml introuvable)." >&2
  exit 2
fi
ecarts=0

traiter() { # <référence, depuis la racine de standards> <copie, depuis la racine de l'appli>
  local reference="$RACINE/$1" copie="$2"
  if [ "$MODE" = --copier ]; then
    mkdir -p "$(dirname "$copie")"
    cp "$reference" "$copie"
    if [ -x "$reference" ]; then chmod +x "$copie"; else chmod -x "$copie"; fi
    return
  fi
  local probleme=''
  if [ ! -f "$copie" ]; then
    probleme="est absent"
  elif ! diff -u "$copie" "$reference"; then
    probleme="diffère de la référence"
  elif [ -x "$reference" ] && [ ! -x "$copie" ]; then
    probleme="n'est pas exécutable"
  fi
  if [ -n "$probleme" ]; then
    echo "::error file=$copie::$copie $probleme. Référence : https://github.com/Apps-505/standards/blob/main/$1 (procédure « synchroniser-standards »)"
    ecarts=$((ecarts + 1))
  fi
}

traiter configs/.editorconfig .editorconfig
traiter configs/detekt.yml config/detekt/detekt.yml
nombre=2
# Absent des applis en stand-by (papayo-reloaded, skyjobar) : comparé seulement s'il est présent.
if [ -f config/detekt/detekt-compose.yml ]; then
  traiter configs/detekt-compose.yml config/detekt/detekt-compose.yml
  nombre=$((nombre + 1))
fi
communs=$nombre
while IFS= read -r -d '' fichier; do
  traiter "copies/$fichier" "$fichier"
  nombre=$((nombre + 1))
done < <(cd "$RACINE/copies" && find . -type f -printf '%P\0' | sort -z)
if [ "$nombre" = "$communs" ]; then
  echo "::error::Aucune référence trouvée dans $RACINE/copies"
  exit 1
fi

if [ "$MODE" = --copier ]; then
  echo "Fichiers communs copiés : $nombre."
elif [ "$ecarts" -gt 0 ]; then
  exit 1
else
  echo "Fichiers communs : OK ($nombre)"
fi
