import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import classify, family, is_restriction  # noqa: E402

OK, BAD = [], []


def check(tag, got, want):
    (OK if got == want else BAD).append((tag, got, want))


GPL3 = """GNU GENERAL PUBLIC LICENSE
Version 3, 29 June 2007
To prevent this, the GPL assures that patents cannot be used to render the
program non-free. Developers that use the GNU GPL protect your rights."""

AGPL3 = """GNU AFFERO GENERAL PUBLIC LICENSE Version 3, 19 November 2007"""

MIT = """MIT License
Permission is hereby granted, free of charge, to any person obtaining a copy"""

ECL2 = """Educational Community License, Version 2.0
Licensed under the Educational Community License, Version 2.0"""

SUN_BCL = """Sun Microsystems, Inc.
Binary Code License Agreement
1. LICENSE TO USE. Sun grants you a non-exclusive and non-transferable license
for the internal use only of the accompanying software and documentation.
2. RESTRICTIONS. Software is confidential and copyrighted. you may not make
copies of Software, other than a single copy for archival purposes."""

CC_PICKER = """| Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License |
| Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International License |"""

UI_STRING = '{"copyrightLicense": "Licencia", "nc": "Non-commercial"}'

REAL_NC = """This software is provided for noncommercial use only. Any commercial
use is prohibited without written permission from the author."""

# --- POSITIVOS -------------------------------------------------------------
check("A1 GPL-3.0 reconocida", classify(GPL3), "GPL-3.0")
check("A2 AGPL antes que GPL", classify(AGPL3), "AGPL-3.0")
check("A3 MIT reconocida", classify(MIT), "MIT")
check("A4 ECL-2.0 reconocida", classify(ECL2), "ECL-2.0")
check("A5 Sun BCL es PROPRIETARY", classify(SUN_BCL), "PROPRIETARY")
check("A6 NC real es NONCOMMERCIAL", classify(REAL_NC), "NONCOMMERCIAL")
check("A7 catalogo CC es PICKER", classify(CC_PICKER), "PICKER")
check("A8 Sun BCL ES restriccion", is_restriction(classify(SUN_BCL)), True)
check("A9 NC real ES restriccion", is_restriction(classify(REAL_NC)), True)

# --- CONTROLES NEGATIVOS: cada uno reproduce un falso positivo MEDIDO -------
# F1: el texto GPL dice "non-free" y hablaba de patentes, no de una restriccion NC.
check("C1 NEG F1 GPL no es NONCOMMERCIAL", classify(GPL3) == "NONCOMMERCIAL", False)
check("C2 NEG F1 GPL NO es restriccion", is_restriction(classify(GPL3)), False)
# F2: el catalogo CC de ILIAS/Open edX/H5P lista CC-BY-NC y NO concede nada.
check("C3 NEG F2 catalogo NO es restriccion", is_restriction(classify(CC_PICKER)), False)
# F3: la cadena de interfaz traducida de H5P no es una concesion.
check("C4 NEG F3 cadena UI NO es restriccion", is_restriction(classify(UI_STRING)), False)
# El orden importa: un contrato propietario que ADEMAS liste CC-NC sigue siendo P.
check("C5 NEG orden P>PICKER", classify(SUN_BCL + "\n" + CC_PICKER), "PROPRIETARY")
# Y una GPL que mencione CC-NC en un anexo sigue siendo GPL, no PICKER.
check("C6 NEG orden familia>PICKER", classify(GPL3 + "\n" + CC_PICKER), "GPL-3.0")
# `family()` NO debe inventar familia para un contrato propietario.
check("C7 NEG Sun sin familia", family(SUN_BCL), None)
# Un fichero vacio no es una concesion.
check("C8 NEG vacio es UNKNOWN", classify(""), "UNKNOWN")

print(f"VERDES {len(OK)}  ROJOS {len(BAD)}  (negativos: 8)")
for t, g, w in BAD:
    print(f"  ROJO {t}: got={g!r} want={w!r}")
sys.exit(1 if BAD else 0)
