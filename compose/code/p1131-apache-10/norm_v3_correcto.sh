#!/bin/bash
# p1131 normalizador Apache v3 — CORRIGE EL DEFECTO 93-L1.
# El filtro heredado (62-L6) era `grep -vi '^\s*(copyright|all rights reserved)'` y borraba
# CUALQUIER linea que EMPIECE por "copyright". En un Apache-2.0 canonico (ancho ~55) el ajuste
# de linea pone "copyright" al principio de DOS lineas OPERATIVAS:
#   - la cola de la definicion de "Work" (§1): "copyright notice that is included in or attached..."
#   - la CONCESION de §2 en persona:          "copyright license to reproduce, prepare Derivative..."
# v3 ancla en la linea del TITULAR, que es lo unico que se queria excluir:
#   "Copyright [yyyy] [name of copyright owner]" / "Copyright (c) 2025 Fulano" / "Copyright 2025 ..."
f="$1"
a=$(grep -n -m1 'Apache License' "$f" | cut -d: -f1)
b=$(grep -n -m1 'END OF TERMS AND CONDITIONS' "$f" | cut -d: -f1)
[ -z "$a" ] || [ -z "$b" ] && { echo "NO_CANONICO"; exit; }
sed -n "${a},${b}p" "$f" \
  | grep -viE '^[[:space:]]*copyright[[:space:]]*(\[|\(c\)|©|[0-9]{4})' \
  | grep -viE '^[[:space:]]*all rights reserved' \
  | tr -c 'A-Za-z0-9' ' ' | tr -s ' ' '\n' | grep -cE '[A-Za-z]'
