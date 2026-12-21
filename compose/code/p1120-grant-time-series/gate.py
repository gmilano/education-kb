#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Clasificador de CONCESION anclado al TITULO + censo de la licencia como SERIE TEMPORAL.
Pase 82 (`p1120`) de la KB de `education`.

Minas que este fichero existe para no volver a pisar:
  #409  el cuerpo canonico de GPL-3.0 CITA a la AGPL por su nombre en su seccion 13
        ("Use with the GNU Affero General Public License"). Casar el NOMBRE en cualquier
        posicion clasifica GPL-3.0 como AGPL-3.0, y FALLA PERMISIVO (sobredeclara copyleft
        de red). El discriminante es el TITULO, no la mencion.
  #410  el pathspec de git 'LICEN[CS]E*' es SENSIBLE A MAYUSCULAS: no ve `license.txt`.
  #411  ':(icase)' y '--icase-pathspecs' NO componen con el glob de corchetes: devuelven 0
        para TODO arbol. Dos arreglos con pinta de autoridad y CERO bits.
  #412  anclar SOLO en las primeras lineas crea un falso positivo nuevo: hay licencias con
        preambulo de copyright ENCIMA del titulo (PrairieLearn). El fallback debe MARCARSE
        y NO contar como cambio de concesion.
"""
import re

# Nombres LITERALES. No se usan globs: ver #410 y #411.
LICENSE_NAMES = [
    "LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md", "LICENCE.txt",
    "license", "license.txt", "license.md", "licence", "licence.txt",
    "COPYING", "COPYING.txt", "COPYING.md", "copying", "UNLICENSE",
    "LICENSE-MIT", "LICENSE-APACHE",
]

TITLE_PATTERNS = [
    ("AGPL-3.0",   r"GNU AFFERO GENERAL PUBLIC LICENSE"),
    ("GPL-3.0",    r"GNU GENERAL PUBLIC LICENSE\s*\n?\s*Version 3"),
    ("GPL-2.0",    r"GNU GENERAL PUBLIC LICENSE\s*\n?\s*Version 2"),
    ("LGPL",       r"GNU LESSER GENERAL PUBLIC LICENSE"),
    ("Apache-2.0", r"Apache License\s*\n?\s*Version 2\.0"),
    ("BSD-3",      r"Redistributions of source code must retain|BSD 3-Clause"),
    ("BUSL-1.1",   r"Business Source License 1\.1"),
    ("CC",         r"Creative Commons|CC BY"),
    ("MIT",        r"Permission is hereby granted, free of charge|^\s*MIT License"),
]

ONELINE_PATTERNS = [
    ("AGPL-3.0(1L)", r"^\s*Licen[cs]e:\s*(GNU\s+)?AGPL\s*v?\.?\s*3"),
    ("GPL-3.0(1L)",  r"^\s*Licen[cs]e:\s*(GNU\s+)?GPL\s*v?\.?\s*3"),
    ("MIT(1L)",      r"^\s*Licen[cs]e:\s*MIT"),
    ("Apache(1L)",   r"^\s*Licen[cs]e:\s*Apache"),
]

TITLE_WINDOW = 6          # lineas
FALLBACK_SUFFIX = "?cuerpo"


def classify(text):
    """Devuelve la familia de concesion. El sufijo `?cuerpo` MARCA que el titulo no estaba
    en la ventana y que la respuesta sale del cuerpo: es una respuesta DEGRADADA (#412)."""
    head = "\n".join(text.splitlines()[:TITLE_WINDOW])
    for name, pat in TITLE_PATTERNS:
        if re.search(pat, head, re.I | re.M):
            return name
    for name, pat in ONELINE_PATTERNS:
        if re.search(pat, text, re.I | re.M):
            return name
    for name, pat in TITLE_PATTERNS:
        if re.search(pat, text, re.I | re.M):
            return name + FALLBACK_SUFFIX
    return "DESCONOCIDA"


def base_family(fam):
    """`AGPL-3.0?cuerpo` y `AGPL-3.0` son LA MISMA concesion. Sin esto, el marcador de
    degradacion se cuenta como cambio de concesion (#412)."""
    return fam.replace(FALLBACK_SUFFIX, "").replace("(1L)", "")


def grant_sequence(series):
    """series: lista de dicts con 'family', MAS ANTIGUO PRIMERO. Colapsa repeticiones."""
    out = []
    for s in series:
        b = base_family(s["family"])
        if not out or out[-1] != b:
            out.append(b)
    return out


def changed_grant(series):
    """True solo si la concesion BASE cambia. DESCONOCIDA no decide en ninguna direccion.

    DEFECTO CAZADO POR LA PROPIA PUERTA (aserto N5 en rojo): colapsar ANTES de descartar
    `DESCONOCIDA` deja `MIT -> DESCONOCIDA -> MIT` como dos entradas y FABRICA un cambio.
    Hay que descartar PRIMERO y colapsar DESPUES."""
    seq = []
    for s in series:
        b = base_family(s["family"])
        if b == "DESCONOCIDA":
            continue
        if not seq or seq[-1] != b:
            seq.append(b)
    return len(seq) > 1
