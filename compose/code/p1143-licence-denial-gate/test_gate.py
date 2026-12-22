"""Asertos de la puerta. Rojo = la puerta miente. Correr: python3 -I test_gate.py

`-I` vacia sys.path del directorio del script a proposito (aisla de un `gate.py`
plantado en el cwd), asi que la ruta propia se reinyecta explicitamente aqui.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gate import classify

FAIL = []


def check(label, got, want):
    if got != want:
        FAIL.append(f"{label}: got {got!r} want {want!r}")
    print(("  ok   " if got == want else "  FAIL ") + label)


# A -- el caso que PARIO la clase, con sus bytes reales servidos el 2026-12-22
DENIAL = (
    "Copyright (c) 2026 Sami El Akkad. All rights reserved.\n\n"
    "This repository is made publicly visible for review, evaluation, and reference\n"
    "only (for example, by recruiters, collaborators, and other developers).\n\n"
    "NO PERMISSION is granted to use, copy, modify, merge, publish, distribute,\n"
    "sublicense, sell, train machine-learning models on, or create derivative works\n"
    "from any part of this repository"
)
check("A1 el LICENSE que niega NO es concesion", classify(200, DENIAL), ("LICENCIA-QUE-NIEGA", False))

# B -- el falso negativo que esta puerta existe para NO cometer: un MIT real
MIT = ('MIT License\n\nCopyright (c) 2026 nanfeng081\n\n'
       'Permission is hereby granted, free of charge, to any person obtaining a copy')
check("B1 MIT real sigue siendo concesion", classify(200, MIT), ("MIT", True))

# C -- 200 con cuerpo irreconocible NO es un veredicto, es una orden de leer
check("C1 cuerpo raro -> leer a mano", classify(200, "see our website"), ("UNKNOWN-LEER-A-MANO", False))

# D -- el 404 de la escalera
check("D1 404 -> SIN-FICHERO", classify(404, None), ("SIN-FICHERO", False))

# E -- Creative Commons: hay fichero, hay permiso, NO es software
check("E1 CC no es concesion de software",
      classify(200, "Attribution-ShareAlike 4.0 International\nCreative Commons Corporation"),
      ("CC-NO-ES-SOFTWARE", False))

# F -- AGPL no debe colarse como GPL-family (la GPL-3.0 nombra a la AGPL en §13)
check("F1 AGPL se clasifica como AGPL", classify(200, "GNU AFFERO GENERAL PUBLIC LICENSE\nVersion 3"),
      ("AGPL-3.0", False))

# G -- EL ASERTO QUE CAZA EL FALLO PERMISIVO: un fichero que niega Y copia la
# formula MIT no puede salir «MIT». Debe ir a lectura humana, nunca a concesion.
check("G1 niega + formula MIT -> NO concede",
      classify(200, "All rights reserved.\nPermission is hereby granted, free of charge, to any person"),
      ("UNKNOWN-LEER-A-MANO", False))

# H -- un MIT legitimo NO lleva «all rights reserved»; si lo lleva, es sospechoso
#      y el aserto G ya cubre ese camino. Aqui se comprueba que el titular largo
#      no rompe la clasificacion (leccion 62-L6 de technology).
check("H1 titular largo no rompe MIT",
      classify(200, "MIT License\n\nCopyright (c) 2026 Fundacion Muy Larga De Nombre Interminable A.C.\n\n"
                    "Permission is hereby granted, free of charge, to any person obtaining a copy"),
      ("MIT", True))

print()
if FAIL:
    print(f"ROJO -- {len(FAIL)} aserto(s) en fallo:")
    for f in FAIL:
        print("   " + f)
    raise SystemExit(1)
print("VERDE -- 8/8 asertos")
