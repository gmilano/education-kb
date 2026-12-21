"""Asertos de la puerta del pase 79 (p1117). Ejecutada ANTES del commit."""

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (  # noqa: E402
    alive, grant_files, grant_files_broken, is_real_nc, mit_base,
)

SNAP = json.load(
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "snapshot.json"))
)

ok, bad = 0, []


def check(name, cond):
    global ok
    if cond:
        ok += 1
        print(f"  VERDE  {name}")
    else:
        bad.append(name)
        print(f"  ROJO   {name}")


# ---------- POSITIVOS: el censo de concesiones ----------
koha = SNAP["koha_suffix_hits"]
check("A1 Koha: el patron de sufijo da 52 crudos",
      len(koha) == 52)
check("A2 Koha: tras filtrar codigo quedan 8 concesiones reales",
      len(grant_files(koha)) == 8)
check("A3 chamilo: 30 crudos -> 28 concesiones reales",
      len(SNAP["chamilo_suffix_hits"]) == 30
      and len(grant_files(SNAP["chamilo_suffix_hits"])) == 28)
check("A4 el sufijo captura nombres que NO empiezan por el token",
      "public/main/inc/lib/javascript/d3/d3.LICENSE"
      in grant_files(SNAP["chamilo_suffix_hits"]))

# ---------- POSITIVOS: el discriminador no comercial ----------
check("B1 chat.js de chamilo ES una restriccion no comercial real",
      is_real_nc(SNAP["chatjs_header"]))
check("B2 el texto GPL-3.0 NO lo es (F1)",
      not is_real_nc(SNAP["gpl3_f1_line"]))
check("B3 el texto GPL-2.0 NO lo es (F1, otra redaccion)",
      not is_real_nc(SNAP["gpl2_f1_line"]))
check("B4 el catalogo de licencias H5P NO lo es (F2)",
      not is_real_nc(SNAP["h5p_f2_line"]))

# ---------- POSITIVOS: la formula MIT ----------
check("C1 los 5 ficheros MIT dan BASE = 1057 constante",
      {mit_base(r["bytes"], r["holder"]) for r in SNAP["mit_rows"]} == {1057})
check("C2 el de 1089 B SI es MIT: 1089-32 = 1057",
      mit_base(1089, "Whiteboard AI Tutor contributors") == 1057)

# ---------- POSITIVOS: la GPL-3.0 y sus transcripciones ----------
check("D1 las 2 raices GPL-3.0 difieren 4 B y tienen 674 lineas las dos",
      SNAP["koha_license_bytes"] - SNAP["chamilo_license_bytes"] == 4
      and SNAP["gpl3_lines_equal"] is True)

# ---------- CONTROLES NEGATIVOS (deben reproducir el fallo) ----------
check("N1 (#387) el patron de PREFIJO pierde los 4 contratos de Sun",
      len(grant_files_broken(SNAP["sakai_license_paths"])) == 0
      and len(SNAP["sakai_license_paths"]) == 4)
check("N2 (#392) el patron de sufijo SIN filtro de extension admite "
      "License.pm como concesion",
      "Koha/ERM/License.pm" in koha
      and "Koha/ERM/License.pm" not in grant_files(koha))
def _raises(fn):
    try:
        fn()
        return False
    except ValueError:
        return True


check("N3 (#390) un 422 no se puede leer como ausencia",
      _raises(lambda: alive(422)))
check("N4 (#388) Notice.js se admite por nombre y se descarta por extension",
      "src/Notice.js" in grant_files_broken(["src/Notice.js"])
      and grant_files(["src/Notice.js"]) == [])
check("N5 solo 200 y 404 deciden; los dos brazos se separan",
      alive(200) is True and alive(404) is False)

print(f"\n  {ok} VERDES / {len(bad)} ROJOS")
if bad:
    print("  FALLAN: " + ", ".join(bad))
    sys.exit(1)
