#!/usr/bin/env python3
"""p1140 - El clasificador INGENUO: exactamente lo que 101-L1 declara inseguro.
Prueba AGPL antes que GPL por SUBCADENA GLOBAL, no por bloque de titulo.
No es codigo de tercero: es la reconstruccion del ANTI-PATRON que esta casa documento."""
import re
def fam_ingenuo(t):
    n = re.sub(r"\s+", " ", t).strip().lower()
    if not n: return "VACIO"
    if "gnu affero general public license" in n: return "AGPL-3.0"
    if "gnu lesser general public license" in n: return "LGPL"
    if "gnu general public license" in n:
        return "GPL-3.0" if "version 3" in n else "GPL-2.0"
    if "apache license" in n and "version 2.0" in n: return "Apache-2.0"
    if "permission is hereby granted, free of charge" in n: return "MIT"
    if "redistribution and use in source and binary forms" in n:
        return "BSD-3-Clause" if "neither the name" in n else "BSD-2-Clause"
    return "DESCONOCIDA"
