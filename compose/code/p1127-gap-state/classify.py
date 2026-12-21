#!/usr/bin/env python3
"""Clasificador de ESTADO de laguna para la cola de los pases 84-88 (G1122-*..G1126-*).

Paga la nominacion 1 del p1126 (`G1126-4`: el estado de una laguna no es legible por maquina)
ESCRIBIENDO EL CAMPO sobre la cola corta, no con otro barrido sobre las 390.

OPERADOR DECLARADO (88-L8: citas por OBJETO, no por numero de linea):
  - se recogen TODAS las lineas de *.md que mencionan el identificador;
  - se busca en ellas un MARCADOR de estado de un vocabulario CERRADO;
  - el marcador mas fuerte gana, con precedencia declarada abajo.

v1 (DOS VALORES: cerrada/abierta) FALLA EL CONTROL DE CORPUS y sus rojos se CONSERVAN:
ver classify_test.py, casos ROJO-CONSERVADO. v2 anade el tercer valor `sucedida`.
"""
import os, re, sys, json

NEG = re.compile(r"\b(?:no|NO|sin|SIN)\s+(?:se\s+)?(?:cerrada|CERRADA|cierra|pagada|PAGADA|cerrar)")

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))

# Vocabulario CERRADO de marcadores, en orden de PRECEDENCIA (el primero que casa, gana).
MARKERS = [
    # 🔴 SEGUNDO ROJO-CONSERVADO, mecanismo DISTINTO del primero y descubierto SOLO despues de
    # corregirlo: `G1124-2` volvio a salir `cerrada` por la frase "**RECLASIFICADA, no cerrada**".
    # La palabra de estado estaba bajo NEGACION, y un clasificador por marcador la lee al reves.
    # Ademas aparece un CUARTO valor que el campo de dos no puede sostener: `reclasificada`.
    ("reclasificada", [r"`?%s`?(?:(?!G\d{3,4}-\d)[^.\n]){0,40}(?:RECLASIFICADA|reclasificada)\b"]),
    ("sucedida", [r"[Ss]ucede a\s+`?%s`?", r"`?%s`?\s+pasa a\s+`?G\d{3,4}-\d+`?"]),
    # 🔴 ROJO-CONSERVADO: la segunda forma (palabra de estado ANTES del id) producia un
    # FALSO POSITIVO sobre el corpus real -- `G1124-2` salia `cerrada` por una frase que dice
    # "`G1099-3` como cerrada y ...`G1124-2` como abiertas". La palabra pertenecia a OTRO id.
    # Regla corregida: el id debe PRECEDER a la palabra de estado y no puede haber otro
    # identificador `G####-#` entre ambos.
    ("cerrada",  [r"`?%s`?(?:(?!G\d{3,4}-\d)[^.\n]){0,40}(?:CERRADA|cerrada|PAGADA|pagada)\b"]),
    ("abierta",  [r"`?%s`?(?:(?!G\d{3,4}-\d)[^.\n]){0,60}(?:sigue\s+)?(?:ABIERTA|abierta)\b",
                  r"[Ll]aguna\s+`?%s`?,?\s+(?:abierta|ABIERTA)",
                  r"`?%s`?(?:(?!G\d{3,4}-\d)[^.\n]){0,60}NO se cierra",
                  r"`?%s`?(?:(?!G\d{3,4}-\d)[^.\n]){0,60}REAPERTURA"]),
]

def md_files():
    for dp, dn, fn in os.walk(ROOT):
        if os.sep + ".git" in dp:
            continue
        for f in fn:
            if f.endswith(".md"):
                yield os.path.join(dp, f)

def mentions(gid, files=None):
    out = []
    pat = re.compile(r"\b" + re.escape(gid) + r"\b")
    for p in (files if files is not None else md_files()):
        try:
            with open(p, encoding="utf-8") as fh:
                for i, line in enumerate(fh, 1):
                    if pat.search(line):
                        out.append((os.path.relpath(p, ROOT), i, line.rstrip("\n")))
        except (UnicodeDecodeError, OSError):
            continue
    return out

def classify(gid, lines, two_valued=False):
    """Devuelve (estado, evidencia) donde evidencia es (fichero, linea) o None."""
    vocab = [m for m in MARKERS if not (two_valued and m[0] == "sucedida")]
    for estado, pats in vocab:
        for raw in pats:
            rx = re.compile(raw % re.escape(gid))
            for f, i, txt in lines:
                # el SOBRE de este pase no es evidencia de estado: se excluye por nombre
                if "predicciones_p1127" in f:
                    continue
                m = rx.search(txt)
                if m and not NEG.search(m.group(0)):
                    return estado, (f, i)
    return "indeterminado", None

def main():
    ids = [l.strip() for l in open(os.path.join(os.path.dirname(__file__), "tail_ids.txt")) if l.strip()]
    files = list(md_files())
    res = {}
    for gid in ids:
        ls = mentions(gid, files)
        estado, ev = classify(gid, ls)
        res[gid] = {"estado": estado, "apariciones": len(ls),
                    "evidencia": (f"{ev[0]}:{ev[1]}" if ev else None)}
    print(json.dumps(res, indent=1, ensure_ascii=False))
    tally = {}
    for v in res.values():
        tally[v["estado"]] = tally.get(v["estado"], 0) + 1
    print("TALLY", json.dumps(tally, ensure_ascii=False), file=sys.stderr)

if __name__ == "__main__":
    main()
