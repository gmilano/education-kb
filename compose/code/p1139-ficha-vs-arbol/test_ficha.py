#!/usr/bin/env python3
"""Puerta del pase 101 (p1139). Ejecutada ANTES del commit.
Conserva EN ROJO-HISTORICO el caso que destapo el defecto: GPL-3.0 menciona
"GNU Affero General Public License" en su SS13, y el clasificador N1 lo etiquetaba AGPL-3.0.
Se conserva igual que el p1138 conservo su caso, por la obligacion de no borrar el caso que caza."""
import sys, pathlib, importlib.util

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("clasificar", HERE / "clasificar.py")
C = importlib.util.module_from_spec(spec); spec.loader.exec_module(C)

GPL3_HEAD = """                    GNU GENERAL PUBLIC LICENSE
                       Version 3, 29 June 2007

 Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>
"""
GPL3_S13 = """
  13. Use with the GNU Affero General Public License.

  Notwithstanding any other provision of this License, you have permission
to link or combine any covered work with a work licensed under version 3
of the GNU Affero General Public License into a single combined work,
but the special requirements of the GNU Affero General Public License,
section 13, concerning interaction through a network will apply.
"""
AGPL3_HEAD = """                    GNU AFFERO GENERAL PUBLIC LICENSE
                       Version 3, 19 November 2007
"""
MIT = "MIT License\n\nPermission is hereby granted, free of charge, to any person obtaining a copy\n"
APACHE = "                                 Apache License\n                           Version 2.0, January 2004\n"
BSD3 = ("Redistribution and use in source and binary forms, with or without modification,\n"
        "are permitted provided that the following conditions are met:\n"
        "Neither the name of the copyright holder nor the names of its contributors\n")
BSD2 = ("Redistribution and use in source and binary forms, with or without modification,\n"
        "are permitted provided that the following conditions are met:\n")

CASES = [
    # (id, texto, esperado, por que esta aqui)
    ("A1 GPL-3.0 COMPLETA (el caso que cazo el defecto)", GPL3_HEAD + GPL3_S13, "GPL-3.0",
     "SS13 menciona AGPL: N1 devolvia AGPL-3.0. ESTE ASERTO ES EL REGRESION-GUARD DEL PASE."),
    ("A2 AGPL-3.0 de verdad", AGPL3_HEAD, "AGPL-3.0", "control positivo: la cabecera SI es Affero"),
    ("A3 GPL-3.0 sin SS13", GPL3_HEAD, "GPL-3.0", "control: sin la mencion tambien acierta"),
    ("A4 MIT", MIT, "MIT", "familia modal de la poblacion (667 de 1252)"),
    ("A5 Apache-2.0", APACHE, "Apache-2.0", "segunda familia (252 de 1252)"),
    ("A6 BSD-3-Clause", BSD3, "BSD-3-Clause", "discrimina por 'neither the name'"),
    ("A7 BSD-2-Clause", BSD2, "BSD-2-Clause", "control negativo de A6"),
    ("A8 vacio", "", "VACIO", "un fichero vacio NO es una concesion"),
    ("A9 ruido sin concesion", "esto es un readme cualquiera\n", "DESCONOCIDA",
     "el clasificador debe poder decir NO SE, obligacion de no fallar permisivo"),
    ("A10 CC0 (el caso de bagit-python)", "CC0 1.0 Universal\n", "CC0-1.0",
     "la concesion que la ficha declaro ausente"),
    ("A11 ECL-2.0 (el caso de sakai)",
     "Educational Community License, Version 2.0 (ECL-2.0)\n\nEducational Community License\n\n"
     "Version 2.0, April 2007\n\nThe Educational Community License version 2.0 consists of the Apache\n"
     "2.0 license, modified to change the scope of the patent grant in section 3.\n", "ECL-2.0",
     "el cuerpo ES el de Apache-2.0: un clasificador de Apache lo absorbe y pierde el SS3 estrechado"),
    ("A12 Apache-2.0 de verdad no debe salir ECL", APACHE, "Apache-2.0",
     "control negativo de A11"),
]

def main():
    ok = fail = 0
    for cid, text, want, why in CASES:
        got = C.fam(text)
        if got == want:
            ok += 1; print(f"  VERDE  {cid}: {got}")
        else:
            fail += 1; print(f"  ROJO   {cid}: esperaba {want}, obtuvo {got}  <- {why}")
    print(f"\n{ok}/{ok+fail} VERDE" + ("" if fail else "  (puerta PASA)"))
    return 1 if fail else 0

if __name__ == "__main__":
    sys.exit(main())
