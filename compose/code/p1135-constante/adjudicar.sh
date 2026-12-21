#!/usr/bin/env bash
# p1135 — adjudica: normalizador p1134 x DOS predicados, sobre TODAS las familias.
# Tambien diagnostica POR QUE el normalizador p1135 difiere: cuenta las lineas de CUERPO
# que empiezan por «copyright» y que el p1135 borra de mas.
set -uo pipefail
DIR="${1:?dir}"
norm1134(){ sed -e '/[Cc]opyright (c)/d' -e '/[Cc]opyright [0-9]/d' -e '/[Aa]ll rights reserved/d' \
                -e '/APPENDIX: How to apply/,$d' "$1"; }
printf 'fichero\tbytes\tfamilia\tpun_LETRA\tpun_NUMERICO\tdelta\tlineas_cuerpo_que_empiezan_por_copyright\n'
for f in "$DIR"/*; do
  [ -f "$f" ] || continue; case "$f" in *.norm) continue;; esac
  fam=OTRA
  grep -q '^MIT License' "$f" && fam=MIT
  grep -q 'Apache License' "$f" && fam=Apache-2.0
  grep -q 'GNU GENERAL PUBLIC LICENSE' "$f" && fam=GPL-3.0
  grep -q 'GNU AFFERO' "$f" && fam=AGPL-3.0
  LE=$(norm1134 "$f" | tr -cs '[:alnum:]' '\n' | grep -cE '[A-Za-z]')
  NU=$(norm1134 "$f" | tr -cs '[:alnum:]' '\n' | grep -c .)
  EX=$(norm1134 "$f" | grep -ciE '^[[:space:]]*copyright')
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$(basename "$f")" "$(wc -c <"$f")" "$fam" "$LE" "$NU" "$((NU-LE))" "$EX"
done
