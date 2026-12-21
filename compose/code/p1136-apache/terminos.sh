#!/bin/bash
# Extrae SOLO el cuerpo operativo: de "TERMS AND CONDITIONS" a "END OF TERMS AND CONDITIONS"
sed -n '/^[[:space:]]*TERMS AND CONDITIONS/,/END OF TERMS AND CONDITIONS/p' "$1" | tr -s '[:space:]' ' '
