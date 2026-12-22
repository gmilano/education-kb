#!/usr/bin/env bash
# p1142 - Nominacion 3 + control del canal: MISMA escalera de 15, MISMOS 278 slugs,
# pero concurrencia 3 (no 10) y UN reintento por nombre. Si aparecen ficheros que
# el p1141 no vio, la causa es el CANAL, no el nombre.
set -u
P=/home/user/education-kb/compose/code/p1141-recenso-afirmadas/fixtures/plan.tsv
OUT=/home/user/p1142-probe/reprobe.tsv
NAMES="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt COPYING.md UNLICENSE LICENSE-MIT LICENSE-APACHE NOTICE LICENSE.rst license.txt docs/License.txt"
fetch_one() {
  slug="$1"
  for n in $NAMES; do
    for intento in 1 2; do
      code=$(curl -sS -o /dev/null -w '%{http_code}' --max-time 25 "https://raw.githubusercontent.com/${slug}/HEAD/${n}" 2>/dev/null || echo ERR)
      [ "$code" = "200" ] && { printf '%s\t200\t%s\t%s\n' "$slug" "$n" "$intento"; return; }
      [ "$code" = "404" ] && [ "$intento" = "1" ] && sleep 0.3
    done
  done
  printf '%s\tSIN-FICHERO\t0-de-15\t-\n' "$slug"
}
export -f fetch_one; export NAMES
: > "$OUT"
cut -f1 "$P" | xargs -P 3 -I{} bash -c 'fetch_one "$@"' _ {} >> "$OUT"
sort -o "$OUT" "$OUT"
echo "FILAS=$(wc -l < "$OUT")"
