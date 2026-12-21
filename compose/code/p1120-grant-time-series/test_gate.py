#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta del pase 82 (`p1120`). ESCRITA Y EJECUTADA.
Los controles NEGATIVOS (N*) reproducen EN ROJO los defectos reales de este pase.
"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (classify, base_family, grant_sequence, changed_grant,
                  LICENSE_NAMES, TITLE_WINDOW)

FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")
def read(n):
    with open(os.path.join(FIX, n), encoding="utf-8", errors="replace") as f:
        return f.read()

ok = fail = 0
def check(label, got, want):
    global ok, fail
    good = got == want
    if good: ok += 1
    else: fail += 1
    print(("  OK   " if good else "  ROJO ") + label + f"  [obtenido={got!r} esperado={want!r}]")

print("== A. Clasificacion positiva, sobre bytes servidos por los propios repos ==")
check("A1 tutor-gpt es GPL-3.0",            classify(read("gpl-3.0-tutorgpt-35149.LICENSE")), "GPL-3.0")
check("A2 learnhouse es AGPL-3.0",          classify(read("agpl-3.0-learnhouse-34523.LICENSE")), "AGPL-3.0")
check("A3 PhysicsOS es Apache-2.0",         classify(read("apache-2.0-physicsos-11356.LICENSE")), "Apache-2.0")
check("A4 stardust-agent es MIT",           classify(read("mit-stardust-1070.LICENSE")), "MIT")
check("A5 Wisepen es BUSL-1.1",             classify(read("busl-1.1-wisepen-4539.LICENSE")), "BUSL-1.1")
check("A6 moodle-ai-skill-nav (BOM) es GPL-3.0",
      classify(read("gpl-3.0-bom-moodleaiskillnav-35153.LICENSE")), "GPL-3.0")
check("A7 human-skill-tree corto es AGPL-3.0",
      classify(read("agpl-3.0-humanskilltree-corto-1134.LICENSE")), "AGPL-3.0")

print("== B. Declaraciones de UNA LINEA: son concesion declarada, no cuerpo canonico ==")
check("B1 'License: MIT' (12 B)",        classify(read("oneline-mit-frappelms-12.txt")), "MIT(1L)")
check("B2 'License: GNU GPL V3' (19 B)", classify(read("oneline-gpl3-frappeeducation-19.txt")), "GPL-3.0(1L)")
check("B3 'License: AGPL' SIN version no se adivina",
      classify(read("oneline-agpl-noversion-frappelms-14.txt")), "DESCONOCIDA")

print("== N. CONTROLES NEGATIVOS: cada uno reproduce un defecto REAL de este pase ==")

# N1 / mina #409
gpl = read("gpl-3.0-tutorgpt-35149.LICENSE")
ingenuo = "AGPL-3.0" if re.search(r"GNU AFFERO GENERAL PUBLIC LICENSE", gpl, re.I) else "GPL-3.0"
check("N1 #409 el clasificador INGENUO llama AGPL a un GPL-3.0", ingenuo, "AGPL-3.0")
check("N1b #409 y el anclado al titulo NO cae",  classify(gpl), "GPL-3.0")
check("N1c #409 la cita vive en el cuerpo (seccion 13)",
      bool(re.search(r"Affero", gpl)) and not bool(re.search(r"Affero", "\n".join(gpl.splitlines()[:TITLE_WINDOW]))), True)

# N2 / mina #409 por el otro lado: grep sensible a mayusculas NO ve "Affero"
check("N2 #409 'AFFERO' sensible a caja da 0 en un fichero que SI la cita",
      gpl.count("AFFERO"), 0)
check("N2b #409 y con caja correcta aparece", gpl.count("Affero") > 0, True)

# N3 / mina #410: pathspec de corchetes no ve minusculas
import fnmatch
check("N3 #410 'LICEN[CS]E*' no casa 'license.txt'",
      fnmatch.fnmatchcase("license.txt", "LICEN[CS]E*"), False)
check("N3b #410 la lista literal SI lo contiene", "license.txt" in LICENSE_NAMES, True)

# N4 / mina #412: preambulo de copyright encima del titulo
pl = read("agpl-3.0-prairielearn-preambulo-37237.LICENSE")
check("N4 #412 PrairieLearn cae al fallback y queda MARCADO",
      classify(pl).endswith("?cuerpo"), True)
check("N4b #412 pero su concesion BASE sigue siendo AGPL-3.0", base_family(classify(pl)), "AGPL-3.0")
check("N4c #412 y un marcador de degradacion NO es un cambio de concesion",
      changed_grant([{"family": "AGPL-3.0"}, {"family": "AGPL-3.0?cuerpo"}]), False)

# N5: DESCONOCIDA no decide en ninguna direccion
check("N5 DESCONOCIDA no fabrica un cambio",
      changed_grant([{"family": "MIT"}, {"family": "DESCONOCIDA"}, {"family": "MIT"}]), False)
check("N5b pero un cambio real SI se ve",
      changed_grant([{"family": "MIT(1L)"}, {"family": "DESCONOCIDA"}, {"family": "AGPL-3.0"}]), True)

print("== G. Secuencias medidas este pase ==")
check("G1 frappe/lms MIT->AGPL-3.0",
      grant_sequence([{"family": "MIT(1L)"}, {"family": "DESCONOCIDA"}, {"family": "AGPL-3.0"}]),
      ["MIT", "DESCONOCIDA", "AGPL-3.0"])
check("G2 tutor-gpt MIT->GPL-3.0",
      grant_sequence([{"family": "MIT"}, {"family": "GPL-3.0"}]), ["MIT", "GPL-3.0"])
check("G3 kolibri MIT constante pese a 7 commits",
      changed_grant([{"family": "MIT?cuerpo"}, {"family": "MIT"}, {"family": "MIT"}]), False)
check("G4 DeepTutor AGPL-3.0->Apache-2.0",
      grant_sequence([{"family": "AGPL-3.0"}, {"family": "Apache-2.0"}]), ["AGPL-3.0", "Apache-2.0"])

print("== T. Tamanos: la constante MIT = 1.057 B + len(TITULAR) en BYTES (mina #405) ==")
mit = read("mit-stardust-1070.LICENSE")
holder = re.search(r"Copyright \(c\) \d{4} (.+)", mit).group(1).strip()
check("T1 titular medido en BYTES, no en caracteres",
      1057 + len(holder.encode("utf-8")), len(mit.encode("utf-8")))
check("T2 Apache-2.0 canonica son 11.356 B",
      len(read("apache-2.0-physicsos-11356.LICENSE").encode("utf-8")), 11356)
check("T3 el BOM explica 3 de los 6 B del GPL de moodle-ai-skill-navigator",
      read("gpl-3.0-bom-moodleaiskillnav-35153.LICENSE").encode("utf-8")[:3], b"\xef\xbb\xbf")

print(f"\nASERTOS: {ok+fail}   VERDES: {ok}   ROJOS: {fail}")
sys.exit(1 if fail else 0)
