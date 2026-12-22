#!/usr/bin/env python3
"""p1141 - Puerta de regresion del defecto BUSL->Apache. Corre contra AMBOS clasificadores:
el v1 debe FALLAR el caso aulite (es su defecto) y el v2 debe PASARLO. Un control es algo que CORRE."""
import importlib.util, sys
def load(p, n):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m); return m
v1 = load("../p1139-ficha-vs-arbol/clasificar.py", "v1")
v2 = load("clasificar_v2.py", "v2")
aulite = open("fixtures/textos/el1ght~aulite", encoding="utf-8").read()
casos = [("el1ght/aulite (BUSL-1.1)", aulite, "BUSL-1.1")]
for nombre, ruta, esp in [("moodle (GPL-3.0)", "fixtures/textos/moodle~moodle", "GPL-3.0"),
                          ("canvas-lms (AGPL-3.0)", "fixtures/textos/instructure~canvas-lms", "AGPL-3.0"),
                          ("sakai (ECL-2.0)", "fixtures/textos/sakaiproject~sakai", "ECL-2.0"),
                          ("DriveWipe LICENSE-MIT (MIT)", "fixtures/textos/KodyDennon~DriveWipe", "MIT")]:
    try: casos.append((nombre, open(ruta, encoding="utf-8").read(), esp))
    except OSError: print(f"  (omitido, sin fixture: {nombre})")
fallos = 0
print(f"{'caso':34s} {'esperado':12s} {'v1':12s} {'v2':12s}")
for nombre, txt, esp in casos:
    a, b = v1.fam(txt), v2.fam(txt)
    ok1 = "ok" if a == esp else "FALLA"
    ok2 = "ok" if b == esp else "FALLA"
    print(f"{nombre:34s} {esp:12s} {a:12s}({ok1}) {b:12s}({ok2})")
    if b != esp: fallos += 1
assert v1.fam(aulite) == "Apache-2.0", "F1: el v1 deberia reproducir su propio defecto"
assert v2.fam(aulite) == "BUSL-1.1",   "F2: el v2 debe clasificar BUSL como BUSL"
print(f"\nF1 (el v1 reproduce el defecto: BUSL->Apache-2.0)  VERDE")
print(f"F2 (el v2 lo corrige: BUSL->BUSL-1.1)             VERDE")
print(f"regresiones del v2 sobre los demas casos: {fallos}")
sys.exit(1 if fallos else 0)
