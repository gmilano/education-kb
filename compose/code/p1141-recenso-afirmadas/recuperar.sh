#!/usr/bin/env bash
# p1141 - Escalera de 15 nombres sobre raw.githubusercontent.com/{slug}/HEAD/{nombre}.
# HEAD evita el supuesto master/main/develop (leccion del p1140). Para en el primer 200.
set -u
OUT=/home/user/education-kb/compose/code/p1141-recenso-afirmadas/fixtures/textos
mkdir -p "$OUT"
NAMES="LICENSE LICENSE.md LICENSE.txt LICENCE LICENCE.md COPYING COPYING.txt COPYING.md UNLICENSE LICENSE-MIT LICENSE-APACHE NOTICE LICENSE.rst license.txt docs/License.txt"
fetch_one() {
  slug="$1"; clase="$2"; afirma="$3"
  safe=$(echo "$slug" | tr '/' '~')
  for n in $NAMES; do
    url="https://raw.githubusercontent.com/${slug}/HEAD/${n}"
    code=$(curl -sS -o "$OUT/$safe" -w '%{http_code}' --max-time 25 "$url" 2>/dev/null || echo "ERR")
    if [ "$code" = "200" ]; then
      printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$clase" "$afirma" "200" "$n" "$OUT/$safe"
      return
    fi
  done
  rm -f "$OUT/$safe"
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$clase" "$afirma" "SIN-FICHERO" "0-de-15" "n/a"
}
export -f fetch_one; export OUT NAMES
cut -f1,2,3 "$1" | while IFS=$'\t' read -r s c a; do printf '%s\t%s\t%s\n' "$s" "$c" "$a"; done \
  | xargs -P 10 -I{} bash -c 'IFS=$'"'"'\t'"'"' read -r s c a <<< "{}"; fetch_one "$s" "$c" "$a"'
