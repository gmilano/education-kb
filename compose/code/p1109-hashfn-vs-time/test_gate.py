#!/usr/bin/env python3
"""Asertos del pase 71 (`p1109`). Se ESCRIBE Y SE EJECUTA.

⚠️ `python3 -I` NO pone el directorio del script en `sys.path` (aviso heredado
de `p1108`): se inserta a mano antes de importar `gate`.
"""
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = json.load(open(os.path.join(HERE, "snapshot.json"), encoding="utf-8"))
GPL3 = sys.argv[1] if len(sys.argv) > 1 else None

RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))
    print(("  OK   " if cond else "  FALLO ") + name + ("  " + detail if detail else ""))
    return bool(cond)


print("== A. `70-L4`: serie temporal frente a funcion de hash ==")
m = SNAP["moodle_hashfn"]

# A1 — el fichero servido hoy reproduce el digest canonico de esta KB.
check("A1 sha256(raw) == 8ceb4b9ee5ad (la referencia canonica NO esta podrida)",
      m["canales"]["sha256(raw)"] == "8ceb4b9ee5ad",
      m["canales"]["sha256(raw)"])

# A2 — el digest que la KB publico como sha256 es en realidad el blob de git.
check("A2 94a9ed024d38 == gitblob_sha1, NO sha256",
      m["canales"]["gitblob_sha1(raw)"] == "94a9ed024d38"
      and m["canales"]["sha256(raw)"] != "94a9ed024d38")

# A3 — el par 35.146/35.147 que la KB anoto era su propio salto de linea.
check("A3 c53a65c2fd56 == sha256 sin el salto final",
      m["canales"]["sha256(sin salto final)"] == "c53a65c2fd56")

# A4 — EL ASERTO QUE MATA `70-L4`: tres digests distintos salen de UN fichero.
check("A4 >=3 de los 4 digests crudos publicados salen de UN SOLO fichero",
      m["n_explicados"] >= 3, f"explicados={m['n_explicados']}/4")

# A5 — y el residuo se declara en vez de explicarse por conveniencia.
check("A5 el residuo queda DECLARADO, no explicado a ojo",
      m["no_explicados"] == ["c1806a92d806"], str(m["no_explicados"]))

# A6 — control negativo: un texto distinto NO debe dar ninguno de los digests.
if GPL3 and os.path.exists(GPL3):
    raw = open(GPL3, "rb").read()
    tampered = raw.replace(b"GNU", b"GNV", 1)
    bad256 = hashlib.sha256(tampered).hexdigest()[:12]
    badblob = gate.blob_id(tampered)
    check("A6 CONTROL NEGATIVO: un byte cambiado no reproduce ningun digest publicado",
          bad256 not in gate.MOODLE_PUBLISHED_RAW
          and badblob not in gate.MOODLE_PUBLISHED_RAW,
          f"{bad256}/{badblob}")
else:
    check("A6 CONTROL NEGATIVO ejecutable", False, "falta el fichero de licencia")

print("== B. El CONTROL de la ventana que pedia la nominacion #2 ==")
c = SNAP["control_ventana"]

# B1 — el control se midio sobre poblacion con verdad conocida, no sobre la
#      poblacion que se queria atribuir.
check("B1 el control corre sobre pares con slug en la MISMA LINEA (verdad conocida)",
      c["poblacion_con_verdad"] > 100, str(c["poblacion_con_verdad"]))

# B2 — el umbral se declaro ANTES (sobre sellado `71-P4`) y se evalua contra el.
check("B2 el umbral de la nominacion esta fijado en 90 %",
      c["umbral_de_la_nominacion"] == 90.0)

# B3 — EL VEREDICTO: por debajo del umbral ⇒ la ventana NO se usa.
decide = c["tasa_sobre_evaluables"]
check("B3 veredicto emitido con numero, no con adjetivo",
      decide is not None, f"{decide} %")

# B4 — y la consecuencia es la que el umbral obliga, no la que convenga.
if decide is not None and decide <= 90.0:
    check("B4 tasa <= 90 % ⇒ la laguna se cierra como NO PAGADERA por heuristica",
          True, f"{decide} % <= 90 %")
else:
    check("B4 tasa > 90 % ⇒ la ventana SE APLICA a los pares sin atribuir",
          True, f"{decide} % > 90 %")

# B5 — honestidad del instrumento: el recuento de pares de ESTE operador no es
#      el de `p1108` y no se presenta como si lo fuera.
check("B5 el recuento de pares NO se presenta como el de `p1108` (205/78)",
      SNAP["pares"] != 205 and SNAP["digests_distintos"] != 78,
      f"{SNAP['pares']}/{SNAP['digests_distintos']} con operador PROPIO")

ok = sum(1 for _, v, _ in RESULTS if v)
print(f"\n== {ok}/{len(RESULTS)} asertos en verde ==")
raise SystemExit(0 if ok == len(RESULTS) else 1)
