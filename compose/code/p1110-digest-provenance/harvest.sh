#!/bin/bash
# P739 aplicado al sustrato HEREDADO: para cada (slug,path) del snapshot de p1108,
# recupera el fichero y calcula las TRES identidades con su FUNCION declarada.
# Operador declarado: rama por defecto via `git ls-remote --symref HEAD`, mas main/master
# como escalon de respaldo. Canal: raw.githubusercontent.com (el unico que responde aqui).
set -u
OUT="$1"
: > "$OUT"
python3 -I -c "
import json
d=json.load(open('../p1108-grant-class/snapshot-grants.json'))
for r in d: print(r['slug'],r['path'],r['bytes'],r['raw_id'])
" | while read -r slug path bytes rawid; do
  # rama por defecto, UNA peticion
  def=$(git ls-remote --symref "https://github.com/$slug" HEAD 2>/dev/null \
        | sed -n 's#^ref: refs/heads/\([^\t]*\).*#\1#p' | head -1)
  got=""; code=""
  for br in $def main master; do
    [ -n "$br" ] || continue
    u="https://raw.githubusercontent.com/$slug/$br/$path"
    code=$(curl -s -o /tmp/p1110.g -w '%{http_code}' --max-time 25 "$u")
    if [ "$code" = 200 ]; then got="$br"; break; fi
  done
  if [ -z "$got" ]; then
    printf '%s\t%s\t%s\t%s\tMISSING\t%s\t-\t-\t-\n' "$slug" "$path" "$bytes" "$rawid" "${code:-nores}" >> "$OUT"
    continue
  fi
  b=$(stat -c%s /tmp/p1110.g)
  s=$(sha256sum /tmp/p1110.g | cut -c1-12)
  g=$(git hash-object /tmp/p1110.g | cut -c1-12)
  # sha256 del fichero SIN salto de linea final (eje de p1109)
  n=$(printf '%s' "$(cat /tmp/p1110.g)" | sha256sum | cut -c1-12)
  printf '%s\t%s\t%s\t%s\tOK\t%s\t%s\t%s\t%s\t%s\n' \
    "$slug" "$path" "$bytes" "$rawid" "$got" "$b" "$s" "$g" "$n" >> "$OUT"
done
echo "HARVEST DONE lines=$(wc -l < "$OUT")"
