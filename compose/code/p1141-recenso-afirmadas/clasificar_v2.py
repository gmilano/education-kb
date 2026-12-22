"""p1141 / pase 103 - clasificar.py v2. CORRIGE un defecto de la v1 (p1139):
BUSL-1.1 nombra "Apache License, Version 2.0" como su CHANGE LICENSE, y la v1 probaba
Apache ANTES que BUSL por subcadena global => devolvia Apache-2.0 para un fichero BUSL.
FALLA PERMISIVO: informa permisivo sobre una concesion RESTRINGIDA. Medido en el1ght/aulite,
cuyos bytes coinciden EXACTAMENTE con la ficha de esta KB (3.483 B / 77f3f82ba159), de modo
que el defecto NO es de la ficha ni del canal: es del clasificador.
N1: una concesion que NOMBRA otra licencia se prueba ANTES que la licencia nombrada."""
import sys, re

def fam(t):
    n = re.sub(r"\s+", " ", t).strip().lower()
    if not n:
        return "VACIO"
    # 101-L1: la familia GNU se decide por la CABECERA, NUNCA por subcadena global.
    # GPL-3.0 contiene literalmente "GNU Affero General Public License" en su SS13,
    # de modo que un test de subcadena AGPL-antes-que-GPL etiqueta mal TODO GPL-3.0.
    # N3: el discriminante es el BLOQUE DE TITULO (3 primeras lineas no vacias),
    # no una ventana de palabras: con preambulo corto la ventana alcanza el SS13.
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    head = " ".join(lines[:3]).lower()
    if "gnu affero general public license" in head:
        return "AGPL-3.0" if "version 3" in head else "AGPL"
    if "gnu lesser general public license" in head:
        return "LGPL-3.0" if "version 3" in head else "LGPL-2.1"
    if "gnu general public license" in head:
        if "version 3" in head: return "GPL-3.0"
        if "version 2" in head: return "GPL-2.0"
        return "GPL"
    # 101-L5: ECL-2.0 es Apache-2.0 con el SS3 (patente) ESTRECHADO. Se prueba ANTES
    # que Apache porque su cuerpo es el de Apache y un test de Apache lo absorberia.
    if "educational community license" in head:
        return "ECL-2.0" if "2.0" in head else "ECL"
    if "business source license" in n:
        return "BUSL-1.1"
    if "apache license" in n and "version 2.0" in n:
        return "Apache-2.0"
    if "mozilla public license" in n and "2.0" in n:
        return "MPL-2.0"
    if "eclipse public license" in n and ("v 2.0" in n or "version 2.0" in n):
        return "EPL-2.0"
    if "european union public licence" in n or "european union public license" in n:
        return "EUPL-1.2"
    if "cc0 1.0 universal" in n:
        return "CC0-1.0"
    if "creative commons attribution-sharealike 4.0" in n:
        return "CC-BY-SA-4.0"
    if "creative commons attribution 4.0" in n:
        return "CC-BY-4.0"
    if "free and unencumbered software released into the public domain" in n:
        return "Unlicense"
    if "permission is hereby granted, free of charge" in n:
        return "MIT"
    if "permission to use, copy, modify, and/or distribute this software" in n:
        return "ISC"
    if "redistribution and use in source and binary forms" in n:
        if "neither the name" in n:
            return "BSD-3-Clause"
        return "BSD-2-Clause"
    if "public domain" in n:
        return "DOMINIO-PUBLICO"
    return "DESCONOCIDA"

if __name__ == "__main__":
    print(fam(open(sys.argv[1], encoding="utf-8", errors="replace").read()))
