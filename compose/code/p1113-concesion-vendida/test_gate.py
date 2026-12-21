#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas de la puerta del pase 75 (`p1113`). Se ejecutan, no se prometen."""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (clasificar, concesion_propia, barrido_ingenuo,
                  es_restrictiva, es_nombre_de_concesion)

SNAP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                   "snapshot.json"), encoding="utf-8"))
fallos, pruebas = [], 0


def ok(cond, etiqueta):
    global pruebas
    pruebas += 1
    if not cond:
        fallos.append(etiqueta)
        print("  ROJO  %s" % etiqueta)
    else:
        print("  verde %s" % etiqueta)


print("== A. Clasificacion de rutas ==")
ok(clasificar("LICENSE") == "propia", "A1 LICENSE en raiz es propia")
ok(clasificar("obsidian/LICENSE") == "vendida", "A2 obsidian/LICENSE es VENDIDA")
ok(clasificar("proc/transform/java1_5_0/jre1.5.0_06/LICENSE") == "vendida",
   "A3 JRE LICENSE es VENDIDA")
ok(clasificar("bases_modelo/license.example/es_general.txt") == "plantilla",
   "A4 license.example/* es PLANTILLA de contenido, no concesion")
ok(clasificar("src/parser.py") == "no-concesion", "A5 fichero normal no es concesion")
ok(clasificar("COPYING.txt") == "propia", "A6 COPYING.txt en raiz es propia (caso Moodle, 74-L5)")
ok(clasificar("license.txt") == "propia", "A7 license.txt en raiz es propia (caso Frappe, 74-L5)")

print("== B. El censo de ausencia: 0 de 11 tienen concesion PROPIA ==")
arboles = SNAP["arboles"]
ok(len(arboles) == 11, "B1 son 11 arboles")
con_propia = [s for s, ps in arboles.items() if concesion_propia(ps) is not None]
ok(con_propia == [], "B2 CERO repos con concesion propia => G1111-2 CONFIRMADA")
ok(SNAP["hallazgos_en_raiz"] == 0, "B3 el barrido de 12 nombres en raiz dio 0")
ok(SNAP["nombres_probados"] == 12 and SNAP["peticiones_curl"] == 132,
   "B4 12 nombres x 11 repos = 132 peticiones, declaradas")

print("== C. El defecto que la puerta vigila: barrido INGENUO informa 2 falsos ==")
ingenuo = {s: barrido_ingenuo(ps) for s, ps in arboles.items()}
falsos = [s for s, ps in ingenuo.items() if ps]
ok(len(falsos) == 2, "C1 el barrido por NOMBRE informa concesion en exactamente 2 de 11")
ok(set(falsos) == {"baladon-lucas-pardinas/SyntaxGrammar-es-gn", "scieloorg/Web"},
   "C2 y son esos dos, nombrados")
ok(all(concesion_propia(arboles[s]) is None for s in falsos),
   "C3 NINGUNO de los dos tiene concesion propia => los 2 son FALSOS POSITIVOS")
ok(barrido_ingenuo(arboles["scieloorg/Web"]) and
   all(clasificar(p) != "propia" for p in barrido_ingenuo(arboles["scieloorg/Web"])),
   "C4 en scieloorg TODO lo que el ingenuo ve es vendido o plantilla")
# El aserto que mas duele: las plantillas NO deben colarse como concesion.
ok(not any(es_nombre_de_concesion(p) for p in arboles["scieloorg/Web"]
           if p.startswith("bases_modelo/")),
   "C5 las plantillas de contenido no casan por nombre (el basename no esta en la lista)")

print("== D. Direccion del redondeo: 75-L2 invierte a p941 ==")
vend = SNAP["concesiones_vendidas_leidas"]
ok(vend["jre1.5.0_06/LICENSE"]["propietaria"] is True,
   "D1 la concesion vendida de scieloorg es PROPIETARIA (Sun BCL)")
ok(vend["jre1.5.0_06/LICENSE"]["restriccion_marcadores"] == 7,
   "D2 7 marcadores de restriccion, medidos")
ok(vend["obsidian/LICENSE"]["licencia"] == "GPL-3.0",
   "D3 la de SyntaxGrammar es GPL-3.0, copyleft")
ok(all(v["licencia"] not in ("MIT", "Apache-2.0", "BSD-3-Clause", "CC0-1.0")
       for v in vend.values()),
   "D4 NINGUNA concesion vendida es permisiva => el redondeo va hacia lo RESTRICTIVO")
texto_sun = ("SUN MICROSYSTEMS, INC. IS WILLING TO LICENSE ... you may not "
             "modify; redistribution is prohibited; no right is granted")
ok(es_restrictiva(texto_sun) >= 3, "D5 el detector de restriccion discrimina sobre texto Sun")
ok(es_restrictiva("Permission is hereby granted, free of charge, to any person") == 0,
   "D6 y NO se dispara sobre MIT (control negativo del detector)")

print("== E. Canal e instrumento ==")
ok(SNAP["slugs_vivos"] == 11 and SNAP["slugs_muertos"] == 0,
   "E1 11/11 vivos por git ls-remote --symref")
ok(len(SNAP["ramas_reales"]) == 3,
   "E2 3 de 11 viven en 'master', no en 'main' => la RAMA es eje aparte (P750)")
ok(SNAP["controles"]["positivos_hallados"] == SNAP["controles"]["positivos_probados"] == 3,
   "E3 3/3 controles positivos hallados => el curl NO falla cerrado")
ok(SNAP["controles"]["negativo_codigo"] == 404,
   "E4 control negativo inventado da 404 => el instrumento discrimina")

print("== F. Umbral de la nominacion, fijado ANTES de mirar ==")
n = len(con_propia)
ok(n <= 1, "F1 n<=1 => 74-L5 es caso AISLADO de Moodle/Frappe, no defecto general del censo")
ok(not (n >= 3), "F2 n<3 => G1112-4 NO confirma defecto general; se cierra a favor del censo")

print("\n%d/%d aserciones verdes" % (pruebas - len(fallos), pruebas))
if fallos:
    print("FALLOS:", fallos)
    sys.exit(1)
print("PUERTA p1113: VERDE")
