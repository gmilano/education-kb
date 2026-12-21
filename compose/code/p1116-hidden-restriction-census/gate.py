"""Clasificador de FICHEROS DE CONCESION para el censo de restriccion oculta del pase 78 (p1116).

Problema que resuelve: `grep -li 'noncommercial'` sobre un arbol da hits que NO son
restricciones. En el pase 78 se midieron TRES clases distintas de falso positivo:

  F1  el propio texto GPL/AGPL menciona "non-free" / "noncommercial" al argumentar;
  F2  un CATALOGO de licencias seleccionables (el selector CC de H5P, de Open edX y
      de los metadatos de ILIAS) LISTA `CC BY-NC-*` sin concederla sobre el codigo;
  F3  una cadena de interfaz traducida (`copyright-semantics/*.json` de H5P) que es
      la etiqueta de un desplegable.

Solo la clase P (concesion PROPIETARIA sobre codigo embarcado) y la clase N
(concesion NO COMERCIAL real) son restricciones. El clasificador las separa por el
VERBO DE CONCESION, no por la aparicion del termino.
"""

FAMILIES = (
    ("AGPL-3.0", ("GNU AFFERO GENERAL PUBLIC LICENSE",)),
    ("GPL-3.0", ("GNU GENERAL PUBLIC LICENSE", "Version 3")),
    ("GPL-2.0", ("GNU GENERAL PUBLIC LICENSE", "Version 2")),
    ("LGPL", ("GNU LESSER GENERAL PUBLIC LICENSE",)),
    ("Apache-2.0", ("Apache License", "Version 2.0")),
    ("ECL-2.0", ("Educational Community License",)),
    ("MPL", ("Mozilla Public License",)),
    ("BSD", ("Redistribution and use in source and binary forms",)),
    ("MIT", ("Permission is hereby granted, free of charge",)),
)

# Verbos de concesion PROPIETARIA: aparecen en un contrato de licencia binaria.
PROPRIETARY_GRANTS = (
    "binary code license agreement",
    "for the internal use only",
    "internal use only of the accompanying software",
    "software is confidential and copyrighted",
    "you may not make copies of software",
)

# Concesion NO COMERCIAL real sobre la obra que acompana.
NONCOMMERCIAL_GRANTS = (
    "for noncommercial use only",
    "for non-commercial use only",
    "may not be used for commercial",
    "commercial use is prohibited",
    "licensed for non-commercial purposes only",
)

# Marcas de CATALOGO / SELECTOR: el fichero enumera licencias elegibles.
PICKER_MARKS = (
    "creative commons attribution-noncommercial",
    "cc by-nc",
)


def family(text):
    """Familia SPDX del fichero, o None si no se reconoce."""
    for name, needles in FAMILIES:
        if all(n.lower() in text.lower() for n in needles):
            return name
    return None


def classify(text):
    """Devuelve 'PROPRIETARY' | 'NONCOMMERCIAL' | 'PICKER' | <familia> | 'UNKNOWN'.

    Orden deliberado: la concesion propietaria gana sobre todo lo demas, porque un
    contrato binario puede citar una licencia libre en un anexo. El catalogo se
    comprueba ANTES de la familia para que un fichero que solo ENUMERA CC-NC no
    cuente como restriccion, y DESPUES de las concesiones reales para que un
    contrato que ademas liste CC-NC no se degrade a catalogo.
    """
    low = text.lower()
    if any(g in low for g in PROPRIETARY_GRANTS):
        return "PROPRIETARY"
    if any(g in low for g in NONCOMMERCIAL_GRANTS):
        return "NONCOMMERCIAL"
    fam = family(text)
    if fam:
        return fam
    if any(m in low for m in PICKER_MARKS):
        return "PICKER"
    return "UNKNOWN"


def is_restriction(verdict):
    """Una restriccion OCULTA es la que invalida el permiso que promete la raiz."""
    return verdict in ("PROPRIETARY", "NONCOMMERCIAL")
