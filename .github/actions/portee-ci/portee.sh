#!/usr/bin/env bash
# Dit ce que la CI doit vérifier, d'après les fichiers modifiés (un chemin par ligne sur l'entrée standard) :
#   code=false  documentation seule : ni compilation, ni test
#   base=false  rien qui touche la base de données : pas de tests sur émulateur
# Dans le doute, on teste : seuls les chemins listés sont ignorés, tout autre fichier (même nouveau) compte.
#
# À lancer à la racine de l'appli. Ses chemins sont dans .github/portee-ci.txt, une instruction par ligne :
#   documentation <regex>                     autre documentation que celle connue d'office
#   sans-base <regex>                         code compilé et testé, mais sans effet sur la base
#   exemple <code> <base> <fichier>...        résultat attendu, vérifié par « portee.sh --essai »
# Les expressions (grep -E) portent sur le chemin entier. Lignes vides et commentaires (#) ignorés.
set -euo pipefail

RACINE=$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)
REGLAGES=.github/portee-ci.txt
[ -f "$REGLAGES" ] || { echo "::error::$REGLAGES introuvable" >&2; exit 1; }
if grep -qvE '^(#.*|[[:space:]]*|documentation [^ ]+|sans-base [^ ]+|exemple (true|false) (true|false) [^ ].*)$' "$REGLAGES"; then
  echo "::error file=$REGLAGES::Ligne non comprise : $(grep -vE -m1 '^(#.*|[[:space:]]*|documentation [^ ]+|sans-base [^ ]+|exemple (true|false) (true|false) [^ ].*)$' "$REGLAGES")" >&2
  exit 1
fi

chemins() { sed -n "s/^$1 //p" "$REGLAGES"; }

# Documentation connue d'office, dans toutes les applis.
documentation=$(printf '%s\n' '[^/]+\.md' 'docs/.*' '\.github/ISSUE_TEMPLATE/.*' "$(chemins documentation)" | grep .)
sans_base=$(chemins sans-base)
# Fichiers copiés de ce repo : ils ne se compilent pas, mais le job de compilation les compare à leur référence.
# Une PR qui les modifie doit donc le lancer, sans l'émulateur. .editorconfig et detekt.yml comptent comme du code.
copies=$(cd "$RACINE/copies" && find . -type f -printf '%P\n')
[ -n "$copies" ] || { echo "::error::Aucune référence trouvée dans $RACINE/copies" >&2; exit 1; }

portee() { # fichiers modifiés sur l'entrée standard
  local fichiers copies_modifiees code_modifie touche_base code=true base=true
  fichiers=$(cat)
  if [ -n "$fichiers" ]; then
    copies_modifiees=$(grep -xF "$copies" <<< "$fichiers" || true)
    code_modifie=$(grep -vxF "$copies" <<< "$fichiers" | grep -vxE "$documentation" || true)
    touche_base=$code_modifie
    if [ -n "$sans_base" ]; then touche_base=$(grep -vxE "$sans_base" <<< "$code_modifie" || true); fi
    [ -n "$code_modifie$copies_modifiees" ] || code=false
    [ -n "$touche_base" ] || base=false
  fi
  echo "code=$code"
  echo "base=$base"
}

case "${1:-}" in
  '') portee ;;
  --essai)
    echecs=0
    nombre=0
    while read -r _ code base fichiers; do
      read -r -a liste <<< "$fichiers"
      obtenu=$(printf '%s\n' "${liste[@]}" | portee | paste -sd' ')
      nombre=$((nombre + 1))
      if [ "$obtenu" != "code=$code base=$base" ]; then
        echo "::error file=$REGLAGES::$fichiers : attendu « code=$code base=$base », obtenu « $obtenu »" >&2
        echecs=1
      fi
    done < <(grep '^exemple ' "$REGLAGES")
    [ "$nombre" -gt 0 ] || { echo "::error file=$REGLAGES::Aucun exemple" >&2; exit 1; }
    [ "$echecs" = 0 ] && echo "Portée de la CI : $nombre exemples OK"
    exit "$echecs"
    ;;
  *) echo "Usage : portee.sh [--essai]" >&2; exit 2 ;;
esac
