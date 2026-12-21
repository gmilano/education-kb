#!/usr/bin/env bash
# p1135 — la constante de palabras CON SUS TRES COORDENADAS (96-L2 / P836):
#   texto (crudo|normalizado) x particion (espacio|puntuacion) x predicado (exige-letra|acepta-numerico)
# Normalizador de la casa: excluye linea de copyright, "all rights reserved" y el apendice de Apache-2.0.
set -uo pipefail
# PARCHE p1135: un cuerpo de rechazo de 14 B («404: Not Found») se colaba como licencia de familia OTRA.
# El gate ahora RECHAZA todo fichero < 200 B y lo dice en voz alta, en vez de contar sus 2 palabras.
DIR="${1:?dir con ficheros de licencia}"
norm() { grep -viE '^[[:space:]]*copyright|all rights reserved' "$1" |
         sed -n '1,/APPENDIX: How to apply the Apache License/p' | sed '$d'; }
cuenta() { # $1 fichero, $2 particion, $3 predicado
  local f="$1" part="$2" pred="$3" toks
  if [ "$part" = espacio ];  then toks=$(tr -s '[:space:]' '\n' <"$f"); else toks=$(tr -cs '[:alnum:]' '\n' <"$f"); fi
  if [ "$pred" = letra ]; then printf '%s\n' "$toks" | grep -cE '[A-Za-z]'; else printf '%s\n' "$toks" | grep -c .; fi
}
printf 'fichero\tbytes\tfamilia\tcrudo_esp_letra\tcrudo_pun_letra\tnorm_esp_letra\tnorm_pun_letra\tnorm_pun_numerico\n'
for f in "$DIR"/*; do
  [ -f "$f" ] || continue
  if [ "$(wc -c <"$f")" -lt 200 ]; then printf "%s\tRECHAZADO\tcuerpo-demasiado-corto\t-\t-\t-\t-\t-\n" "$(basename "$f")"; continue; fi
  fam=OTRA
  grep -q '^MIT License' "$f" && fam=MIT
  grep -q 'Apache License' "$f" && fam=Apache-2.0
  grep -q 'GNU GENERAL PUBLIC LICENSE' "$f" && fam=GPL
  grep -q 'GNU AFFERO' "$f" && fam=AGPL
  norm "$f" > "$f.norm"
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$(basename "$f")" "$(wc -c <"$f")" "$fam" \
    "$(cuenta "$f" espacio letra)" "$(cuenta "$f" puntuacion letra)" \
    "$(cuenta "$f.norm" espacio letra)" "$(cuenta "$f.norm" puntuacion letra)" \
    "$(cuenta "$f.norm" puntuacion numerico)"
  rm -f "$f.norm"
done
