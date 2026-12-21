#!/bin/sh
# NOMINACION 2 del p1131: preguntar por FUNCION, no por «agente educativo».
# Metodo = `P823` de esta casa: `ls-remote --symref` como UNICO oraculo de
# existencia (rc capturado SIN tuberia), luego escalera de `raw` con el CODIGO
# HTTP como discriminador. NO se usa `search/repositories` (`Gap 253`).
SLUGS="anand-kamble/automatic-grading-using-llm
Integrated-Intelligence-Lab/llm_assisted_grading
sam-k0/ExamGen
AY2324S2-DSA4213-TeamBloopers/Intelli-Exam
tinbyte/rag_sql_quiz_generation
gmilano/repo-inventado-control-1132"
printf '%-52s %-5s %-14s %-10s %-9s %s\n' SLUG RC RAMA FICHERO BYTES SHA256_12
echo "$SLUGS" | while read -r s; do
  [ -z "$s" ] && continue
  out=$(git ls-remote --symref "https://github.com/$s" HEAD 2>/dev/null); rc=$?
  if [ $rc -ne 0 ] || [ -z "$out" ]; then
    printf '%-52s %-5s %-14s %-10s %-9s %s\n' "$s" "$rc" MUERTO - - -
    continue
  fi
  br=$(echo "$out" | sed -n 's#^ref: refs/heads/\([^\t]*\).*#\1#p')
  [ -z "$br" ] && br=HEAD
  found=NINGUNO; bytes=-; sha=-
  for f in LICENSE LICENSE.txt LICENSE.md LICENCE COPYING license; do
    code=$(curl -s -o /tmp/lic.$$ -w '%{http_code}' \
      "https://raw.githubusercontent.com/$s/$br/$f" 2>/dev/null)
    if [ "$code" = "200" ]; then
      found=$f; bytes=$(stat -c%s /tmp/lic.$$); sha=$(sha256sum /tmp/lic.$$ | cut -c1-12)
      cp /tmp/lic.$$ "$(dirname "$0")/lic-$(echo "$s" | tr '/' '_').txt"
      break
    fi
  done
  rm -f /tmp/lic.$$
  printf '%-52s %-5s %-14s %-10s %-9s %s\n' "$s" "$rc" "$br" "$found" "$bytes" "$sha"
done
