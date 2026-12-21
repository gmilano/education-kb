#!/bin/bash
# Etapa 2: ¿declara licencia FUERA del fichero de licencia?
# Canal: raw.githubusercontent.com sobre la rama por defecto REAL de symref.tsv (91-L3).
# Reglas (fijadas en el sobre p1130, 92-P1):
#   (i) manifiesto con campo license no vacio  => DECLARA
#   (ii) README con nombre de licencia concreta => DECLARA
#   "open source" generico NO cuenta y se marca aparte.
printf 'grupo\tslug\trama\tfichero\thttp\tveredicto\tevidencia\n'
while IFS=$'\t' read -r grp slug br sha; do
  [ "$br" = "NO-RESUELVE" ] && { printf '%s\t%s\t-\tNO-RESUELVE\t-\t-\t-\n' "$grp" "$slug"; continue; }
  for f in README.md package.json pyproject.toml setup.py; do
    url="https://raw.githubusercontent.com/$slug/$br/$f"
    code=$(curl -s -o "payload/$(echo "$slug$f" | tr '/.' '__')" -w '%{http_code}' "$url")
    if [ "$code" != "200" ]; then
      printf '%s\t%s\t%s\t%s\t%s\t-\t-\n' "$grp" "$slug" "$br" "$f" "$code"
      continue
    fi
    p="payload/$(echo "$slug$f" | tr '/.' '__')"
    ev=""; ver="NO"
    case "$f" in
      package.json|pyproject.toml|setup.py)
        ev=$(grep -ioE '"license"[[:space:]]*:[[:space:]]*"[^"]+"|license[[:space:]]*=[[:space:]]*["{][^"}]+|license[[:space:]]*=[[:space:]]*"[^"]+"' "$p" | head -1)
        [ -n "$ev" ] && ver="DECLARA-MANIFIESTO" || ver="MANIFIESTO-SIN-CAMPO"
        ;;
      README.md)
        ev=$(grep -ioE '\b(MIT|Apache[ -]?2(\.0)?|GPL(v)?-?[23](\.0)?|AGPL|LGPL|BSD[ -]?[23]?|MPL[ -]?2\.0|CC[ -]?BY[A-Z-]*|CC0|Unlicense|ISC|ECL[ -]?2\.0)\b' "$p" | sort -u | tr '\n' ',' | sed 's/,$//')
        [ -n "$ev" ] && ver="DECLARA-README" || ver="README-SIN-NOMBRE"
        gen=$(grep -ciE 'open[ -]source' "$p")
        [ "$ver" = "README-SIN-NOMBRE" ] && [ "$gen" -gt 0 ] && ver="README-SOLO-GENERICO"
        ;;
    esac
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$grp" "$slug" "$br" "$f" "$code" "$ver" "${ev:0:70}"
  done
done < symref.tsv
