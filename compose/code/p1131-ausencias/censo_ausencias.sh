#!/bin/bash
# p1131 — ¿cuantas de las ausencias de licencia que esta KB PUBLICA son FALSAS?
# Instrumento: git ls-remote (resuelve/no resuelve, rc SIN tuberia) + raw con codigo HTTP.
# NO se usa `gh api .../contents` (technology 62 lo midio PERMISIVO) ni `curl -sI` a hosts no-GitHub.
LADDER="LICENSE LICENSE.txt LICENSE.md LICENCE LICENCE.txt COPYING COPYING.txt license LICENSE-CONTENT"
printf "%-52s %-9s %-9s %-18s %s\n" SLUG RESUELVE RAMA FICHERO_HALLADO BYTES
while read -r slug; do
  [ -z "$slug" ] && continue
  git ls-remote --symref "https://github.com/$slug" HEAD >ls.out 2>ls.err; rc=$?
  if [ $rc -ne 0 ]; then printf "%-52s %-9s %s\n" "$slug" "NO" "-"; continue; fi
  br=$(awk '/^ref:/{sub("refs/heads/","",$2); print $2; exit}' ls.out)
  found=""; bytes=""
  for cand in $LADDER; do
    code=$(curl -s -o tmp.bin -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/$cand")
    if [ "$code" = "200" ]; then found="$cand"; bytes=$(stat -c%s tmp.bin); break; fi
  done
  printf "%-52s %-9s %-9s %-18s %s\n" "$slug" "SI" "$br" "${found:-NINGUNO}" "${bytes:--}"
done < ausencias.txt
