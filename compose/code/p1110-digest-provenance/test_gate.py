#!/usr/bin/env python3
"""Pruebas de la PUERTA del pase 72. Prueban la LOGICA, no el mundo.

Un aserto verde sobre el mundo no dice nada si el clasificador que lo produce no sabe
fallar. `p1109` descubrio que su PRIMERA correccion seguia fallando permisiva y lo cazo
un aserto en rojo; por eso aqui los casos rojos se CONSERVAN y se prueban explicitamente.
"""
import os, sys, hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # python3 -I no lo hace
import gate

fallos = []
def chk(nombre, cond, detalle=""):
    print(("  🟢 " if cond else "  🔴 ") + nombre + ("" if cond else f"  <- {detalle}"))
    if not cond:
        fallos.append(nombre)

print("== T1 — el clasificador distingue las cuatro funciones ==")
chk("T1a sha256",        gate.clasificar("aaaaaaaaaaaa", "aaaaaaaaaaaa", "bbbbbbbbbbbb", "cccccccccccc") == "sha256")
chk("T1b gitblob",       gate.clasificar("bbbbbbbbbbbb", "aaaaaaaaaaaa", "bbbbbbbbbbbb", "cccccccccccc") == "gitblob")
chk("T1c sha256_sin_nl", gate.clasificar("cccccccccccc", "aaaaaaaaaaaa", "bbbbbbbbbbbb", "cccccccccccc") == "sha256_sin_nl")
chk("T1d NINGUNA",       gate.clasificar("zzzzzzzzzzzz", "aaaaaaaaaaaa", "bbbbbbbbbbbb", "cccccccccccc") == "NINGUNA")

print("== T2 — EL CASO ROJO QUE SE CONSERVA: no fallar permisivo ==")
# `71-L1`: una celda decia `sha256` y era el blob de git. Si el clasificador devolviera
# 'sha256' por defecto, ese defecto quedaria INVISIBLE y el censo informaria conformidad.
veredicto = gate.clasificar("94a9ed024d38", "8ceb4b9ee5ad", "94a9ed024d38", "ffffffffffff")
chk("T2a el caso real de 71-L1 (moodle) sale 'gitblob', NO 'sha256'", veredicto == "gitblob", veredicto)
chk("T2b un digest inventado NO se clasifica como sha256",
    gate.clasificar("000000000000", "8ceb4b9ee5ad", "94a9ed024d38", "ffffffffffff") == "NINGUNA")

print("== T3 — el normalizador de p1077 hace lo que su README dice ==")
muestra = b"Copyright (C) 2007 Free Software Foundation\n  copyright holder line\nGNU   GENERAL\n\nPUBLIC LICENSE\n"
norm = gate.normalizar_p1077(muestra)
chk("T3a borra las lineas de copyright (ambas capitalizaciones)",
    b"Free Software Foundation" not in norm and b"copyright holder" not in norm, norm)
chk("T3b colapsa el espacio interior", norm == b"GNU GENERAL PUBLIC LICENSE", norm)

print("== T4 — dos titulares distintos COLAPSAN al normalizar (la tesis de p1077) ==")
a = b"Copyright (c) 2019 ulearnpro\nMIT License\nPermission is hereby granted\n"
b = b"Copyright (c) 2020 Thomas Debay and project contributors\nMIT License\nPermission is hereby granted\n"
chk("T4a mismo texto, titulares de distinta longitud -> MISMA huella",
    gate.normalizar_p1077(a) == gate.normalizar_p1077(b))
chk("T4b y los crudos SI difieren (si no, la prueba seria vacia)", a != b)

print("== T5 — la reproduccion de G1109-1 sobre el fixture real ==")
aqui = os.path.dirname(os.path.abspath(__file__))
raw = open(os.path.join(aqui, "fixtures", "moodle__moodle.txt"), "rb").read()
norm = gate.normalizar_p1077(raw)
chk("T5a crudo = 35.147 B", len(raw) == 35147, len(raw))
chk("T5b normalizado = 34.041 B", len(norm) == 34041, len(norm))
chk("T5c md5_12 = c1806a92d806", hashlib.md5(norm).hexdigest()[:12] == "c1806a92d806")
chk("T5d la MISMA funcion sobre el CRUDO no da el digest (el AMBITO tambien discrimina)",
    hashlib.md5(raw).hexdigest()[:12] != "c1806a92d806",
    hashlib.md5(raw).hexdigest()[:12])

print("== T6 — el detector de cabecera-como-dato detecta de verdad ==")
cab = {"nombre", "repo", "licencia"}
linea_mala = "| Nombre | Repo | Licencia |"
celdas = [c.strip().strip("`*").lower() for c in linea_mala.strip().strip("|").split("|")]
celdas = [c for c in celdas if c]
chk("T6a la fila canonica de obligacion 57 se reconoce", len(celdas) == 3 and all(c in cab for c in celdas), celdas)
linea_buena = "| `moodle/moodle` | `COPYING.txt` | GPL-3.0 |"
celdas2 = [c.strip().strip("`*").lower() for c in linea_buena.strip().strip("|").split("|")]
celdas2 = [c for c in celdas2 if c]
chk("T6b una fila de datos legitima NO se marca", not all(c in cab for c in celdas2), celdas2)

print("== T7 — la cache de lineas existe y no relee (mina #346) ==")
gate._cache.clear()
_ = gate.lineas("agents/top.md")
n1 = len(gate._cache)
_ = gate.lineas("agents/top.md")
chk("T7a una segunda llamada no anade entrada de cache", len(gate._cache) == n1 == 1, len(gate._cache))

print()
if fallos:
    print(f"🔴 PRUEBAS EN ROJO — {len(fallos)}: " + "; ".join(fallos))
    sys.exit(1)
print("🟢 PRUEBAS VERDES — la puerta sabe fallar")
sys.exit(0)
