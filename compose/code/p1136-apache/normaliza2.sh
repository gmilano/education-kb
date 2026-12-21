#!/bin/bash
# Normalizador CORREGIDO del p1136. Diferencia con normaliza.sh: la linea de titular
# se reconoce por su FORMA (Copyright (c) / Copyright <anio>), no por contener la palabra,
# de modo que NO se come las lineas ENVUELTAS de §1 y §2.
sed '/APPENDIX: How to apply/,$d' "$1" \
  | grep -viE '^[[:space:]]*Copyright[[:space:]]*(\(c\)|\(C\)|©|[0-9])' \
  | grep -viE '^[[:space:]]*all rights reserved' \
  | tr -s '[:space:]' ' '
