#!/usr/bin/env bash
# p1135 — CRUCE: el normalizador del p1134 (copiado LITERAL de compose/code/p1134-anclas/puerta.sh)
# contra el del p1135, sobre los MISMOS ficheros. Aisla NORMALIZADOR de TEXTO.
set -uo pipefail
DIR="${1:?dir}"
norm1134(){ sed -e '/[Cc]opyright (c)/d' -e '/[Cc]opyright [0-9]/d' -e '/[Aa]ll rights reserved/d' \
                -e '/APPENDIX: How to apply/,$d' "$1"; }
norm1135(){ grep -viE '^[[:space:]]*copyright|all rights reserved' "$1" |
            sed -n '1,/APPENDIX: How to apply the Apache License/p' | sed '$d'; }
printf 'fichero\tbytes\tn1134_esp\tn1134_pun\tn1135_esp\tn1135_pun\tdelta_pun\n'
for f in "$DIR"/Apache-*; do
  [ -f "$f" ] || continue
  a=$(norm1134 "$f" | tr -s '[:space:]' '\n' | grep -c .)
  b=$(norm1134 "$f" | tr -cs '[:alnum:]' '\n' | grep -c .)
  c=$(norm1135 "$f" | tr -s '[:space:]' '\n' | grep -c .)
  d=$(norm1135 "$f" | tr -cs '[:alnum:]' '\n' | grep -c .)
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$(basename "$f")" "$(wc -c <"$f")" "$a" "$b" "$c" "$d" "$((b-d))"
done
