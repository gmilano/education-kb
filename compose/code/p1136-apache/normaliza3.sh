#!/bin/bash
# Normalizador del p1136, TERCERA version. Corrige el defecto que este mismo pase se cazo:
# normaliza2.sh dejaba el espacio de cabecera/cola y fabricaba 12 falsos "reescritos".
sed '/APPENDIX: How to apply/,$d' "$1" \
  | grep -viE '^[[:space:]]*Copyright[[:space:]]*(\(c\)|\(C\)|©|[0-9])' \
  | grep -viE '^[[:space:]]*all rights reserved' \
  | tr -s '[:space:]' ' ' | sed 's/^ *//; s/ *$//'
