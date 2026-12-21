#!/usr/bin/env python3
"""Puerta de `p1127`: asertos del clasificador de ESTADO de laguna.

Disciplina heredada de `88-L5`: DOS controles positivos, uno SINTETICO y otro SOBRE EL CORPUS,
y el segundo es el que decide. Los ROJOS de v1 y v2 se CONSERVAN como casos, porque borrarlos
seria borrar el hallazgo.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import classify as C

FAILS = []
def ok(name, cond, got=None):
    print(("  VERDE  " if cond else "  ROJO   ") + name + ("" if cond else f"   got={got!r}"))
    if not cond:
        FAILS.append(name)

def syn(txt):
    return [("fixture.md", 1, txt)]

print("== A. CONTROLES SINTETICOS (fixtures) ==")
ok("A1 cierre directo", C.classify("G1-1", syn("`G1-1` queda CERRADA con bytes"))[0] == "cerrada")
ok("A2 apertura directa", C.classify("G1-2", syn("Laguna `G1-2`, abierta y nombrada"))[0] == "abierta")
ok("A3 sucesion", C.classify("G1-3", syn("(Sucede a `G1-3`.)"))[0] == "sucedida")
ok("A4 id inexistente no se clasifica", C.classify("G9-9", syn("nada que ver"))[0] == "indeterminado")
ok("A5 forma vacia", C.classify("G1-4", [])[0] == "indeterminado")

print("== B. ROJOS CONSERVADOS: los dos falsos positivos que este pase cometio ==")
# B1: la palabra de estado pertenecia a OTRO identificador de la MISMA frase (clase D5 del p1126)
B1 = "`G1099-3` como cerrada y `G1117-6`/`G1118-6`/`G1120-3`/`G1124-2` como abiertas"
ok("B1 atribucion cruzada NO da 'cerrada'", C.classify("G1124-2", syn(B1))[0] != "cerrada",
   C.classify("G1124-2", syn(B1))[0])
# B2: la palabra de estado bajo NEGACION -- descubierto SOLO tras corregir B1
B2 = "- **`G1124-2`** -- RECLASIFICADA, no cerrada: no es laguna de la region"
ok("B2 negacion NO da 'cerrada'", C.classify("G1124-2", syn(B2))[0] != "cerrada",
   C.classify("G1124-2", syn(B2))[0])
ok("B3 y la negacion se lee como el CUARTO valor", C.classify("G1124-2", syn(B2))[0] == "reclasificada",
   C.classify("G1124-2", syn(B2))[0])
# B4: control de que la guarda de negacion NO rompe el cierre legitimo
ok("B4 la guarda no mata el cierre real", C.classify("G1-5", syn("`G1-5` PAGADA: sube al estante"))[0] == "cerrada")

print("== C. CONTROL POSITIVO SOBRE EL CORPUS (el que decide, 88-L5) ==")
res = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gap_state.json")))
ok("C1 G1125-1 CERRADA (p1126 la pago con 4/4 y bytes)", res["G1125-1"]["estado"] == "cerrada",
   res["G1125-1"]["estado"])
ok("C2 G1123-1 CERRADA (p1124 la cerro con bytes)", res["G1123-1"]["estado"] == "cerrada",
   res["G1123-1"]["estado"])
ok("C3 G1123-3 ABIERTA (la prosa lo dice 3 veces)", res["G1123-3"]["estado"] == "abierta",
   res["G1123-3"]["estado"])
ok("C4 G1124-2 NO es 'cerrada' sobre el corpus real", res["G1124-2"]["estado"] != "cerrada",
   res["G1124-2"]["estado"])
ok("C5 el sobre de ESTE pase no es evidencia de estado",
   all((v["evidencia"] is None) or ("predicciones_p1127" not in v["evidencia"]) for v in res.values()))

print("== D. LA COLA Y EL RECUENTO PREDICHO EN EL SOBRE ==")
ok("D1 la cola tiene 19 identificadores distintos", len(res) == 19, len(res))
t = {}
for v in res.values():
    t[v["estado"]] = t.get(v["estado"], 0) + 1
print("     TALLY MAQUINA:", t)
ok("D2 cerradas <= 6 (sobre 89-P1)", t.get("cerrada", 0) <= 6, t.get("cerrada", 0))
ok("D3 total dentro de [18,32] (sobre 89-P1)", 18 <= len(res) <= 32, len(res))
ok("D4 >=1 NO CLASIFICABLE, y se marca en vez de forzarse (sobre 89-P1)",
   t.get("indeterminado", 0) >= 1, t.get("indeterminado", 0))
ok("D5 el campo necesita >=4 valores, no 2", len([k for k in t if k != "indeterminado"]) >= 3,
   sorted(t))

print()
print(("TODOS VERDES" if not FAILS else "FALLOS: " + ", ".join(FAILS)))
sys.exit(1 if FAILS else 0)
