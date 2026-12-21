#!/bin/sh
# NOMINACION 3 del p1131 (`G1131-7`): dar a `1.416` una SEGUNDA POBLACION que no
# salga de las tablas de esta KB. Eleccion declarada: 12 proyectos Apache-2.0 de
# INFRAESTRUCTURA, ajenos al dominio educativo, de 12 propietarios distintos.
# Si la constante es propiedad del TEXTO y no de este estante, deben colapsar.
SLUGS="kubernetes/kubernetes tensorflow/tensorflow huggingface/transformers
apache/airflow apache/kafka apache/spark etcd-io/etcd containerd/containerd
moby/moby envoyproxy/envoy prometheus/prometheus vllm-project/vllm"
printf '%-34s %-8s %-9s %-14s %s\n' SLUG RAMA BYTES SHA256_12 PALABRAS_NORM
for s in $SLUGS; do
  out=$(git ls-remote --symref "https://github.com/$s" HEAD 2>/dev/null); rc=$?
  [ $rc -ne 0 ] && { printf '%-34s %s\n' "$s" "MUERTO rc=$rc"; continue; }
  br=$(echo "$out" | sed -n 's#^ref: refs/heads/\([^\t]*\).*#\1#p'); [ -z "$br" ] && br=main
  code=$(curl -s -o "l-$(echo $s|tr '/' '_').txt" -w '%{http_code}' \
    "https://raw.githubusercontent.com/$s/$br/LICENSE")
  [ "$code" != "200" ] && { printf '%-34s %-8s HTTP=%s\n' "$s" "$br" "$code"; continue; }
  f="l-$(echo $s|tr '/' '_').txt"
  w=$(if grep -q 'END OF TERMS AND CONDITIONS' "$f"; then \
        sed -n '/Apache License/,/END OF TERMS AND CONDITIONS/p' "$f"; else cat "$f"; fi \
      | grep -viE '^[[:space:]]*copyright[[:space:]]*(\[|\(c\)|©|[0-9]{4})' \
      | tr -c 'A-Za-z0-9' ' ' | tr -s ' ' '\n' | grep -cE '[A-Za-z]')
  printf '%-34s %-8s %-9s %-14s %s\n' "$s" "$br" "$(stat -c%s $f)" \
    "$(sha256sum $f | cut -c1-12)" "$w"
done
