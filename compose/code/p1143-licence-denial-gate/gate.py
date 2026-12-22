"""Puerta de concesion de 2 pasos (pase 105 / p1143).

Distingue «hay fichero» de «hay permiso». Nace de
`Samielakkad/AI-EdTech-Sovereign-School-OS`, que sirve LICENSE con 200 y 688 B
cuyo cuerpo NIEGA todos los derechos, y al que la API de GitHub etiqueta
`NOASSERTION` -- el mismo valor que lleva un CC0.

No hace red: clasifica bytes ya servidos. Leer no es ejecutar.
"""

DENIAL_MARKERS = (
    "no permission is granted",
    "all rights reserved",
)

# Orden deliberado: las anclas mas especificas primero. AGPL antes que GPL
# porque la GPL-3.0 nombra a la AGPL en su §13 (p1139); ECL-2.0 lleva dentro el
# cuerpo de Apache-2.0, por eso Apache se ancla a su titulo y no a su cuerpo.
GRANT_MARKERS = (
    ("Apache-2.0", ("apache license",)),
    ("AGPL-3.0", ("gnu affero",)),
    ("GPL-family", ("gnu general public",)),
    ("MIT", ("permission is hereby granted, free of charge",)),
    ("BSD-family", ("redistribution and use in source and binary",)),
    ("Unlicense", ("this is free and unencumbered",)),
    ("CC-NO-ES-SOFTWARE", ("creative commons", "cc by")),
)


def classify(http_code, body):
    """Devuelve (veredicto, es_concesion_de_software).

    `es_concesion_de_software` es True SOLO si Globant puede embarcar el codigo.
    """
    if http_code != 200:
        return ("SIN-FICHERO", False)
    if body is None:
        return ("UNKNOWN-LEER-A-MANO", False)

    low = body.lower()

    # Paso 2a: la negacion gana a cualquier concesion aparente. Un fichero que
    # dice «all rights reserved» Y copia la formula MIT sigue siendo una
    # negacion: lo que importa es que no concede.
    for marker in DENIAL_MARKERS:
        if marker in low:
            # ... salvo el caso real de MIT/BSD, cuyo encabezado de copyright
            # legitimo NO contiene estas formulas. Si ademas hay formula de
            # concesion explicita, es ambiguo y se manda a lectura humana.
            for name, anchors in GRANT_MARKERS:
                if name in ("MIT", "BSD-family", "Apache-2.0") and any(a in low for a in anchors):
                    return ("UNKNOWN-LEER-A-MANO", False)
            return ("LICENCIA-QUE-NIEGA", False)

    # Paso 2b: concesion por ancla de cuerpo.
    for name, anchors in GRANT_MARKERS:
        if any(a in low for a in anchors):
            return (name, name in ("Apache-2.0", "MIT", "BSD-family", "Unlicense"))

    # Paso 2c: hay fichero y no se reconoce. NO es un veredicto.
    return ("UNKNOWN-LEER-A-MANO", False)
