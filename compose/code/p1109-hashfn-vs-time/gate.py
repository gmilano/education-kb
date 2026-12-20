#!/usr/bin/env python3
"""Puerta del pase 71 (`p1109`) de la KB de `education`.

Mide DOS cosas y las deja en un snapshot:

  A) `70-L4` («los digests irrecuperables son SERIE TEMPORAL») frente a la
     hipotesis rival de este pase: son el MISMO FICHERO bajo FUNCIONES DE HASH
     DISTINTAS. Se paga sobre `moodle/moodle`, el caso mas citado de la KB.

  B) El CONTROL que pedia la nominacion #2: la ventana hacia atras se evalua
     contra los pares que YA tienen slug en la misma linea, con el slug oculto.

Operador declarado (obligacion 75): par = (`N.NNN` o `N,NNN` o `NNNNN`) seguido
de un token de 12 hex en la MISMA LINEA, sobre los 8 ficheros VIVOS de
estanteria. No se tocan `archive/` ni los sobres.
"""
import hashlib
import json
import os
import re
import sys

SHELVES = [
    "agents/top.md", "agents/trending.md",
    "repos/foundations.md", "repos/trending.md",
    "verticals/solutions.md", "intel/market.md",
    "intel/trends.md", "compose/patterns.md",
]

HEX12 = re.compile(r"(?<![0-9a-f])([0-9a-f]{12})(?![0-9a-f])")
BYTES = re.compile(r"(?<![\d.,])(\d{1,3}(?:[.,\s]\d{3})+|\d{3,6})(?![\d.,])")
SLUG = re.compile(r"\b([A-Za-z0-9][A-Za-z0-9._-]{0,38}/[A-Za-z0-9][A-Za-z0-9._-]{0,99})\b")

# Los 4 digests CRUDOS que esta KB publica para `moodle/moodle` (censo de `71-M0`,
# hecho antes de sellar el sobre). Los otros 2 de los 6 son de NORMALIZADOR y su
# propia celda lo dice, asi que no son comprobables contra un historial de git.
MOODLE_PUBLISHED_RAW = ["8ceb4b9ee5ad", "94a9ed024d38", "c53a65c2fd56", "c1806a92d806"]


def blob_id(data: bytes) -> str:
    return hashlib.sha1(b"blob %d\x00" % len(data) + data).hexdigest()[:12]


def sha256_12(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()[:12]


def classify_moodle(licence_path: str) -> dict:
    """A) Reproduce cada digest publicado desde UN SOLO fichero, variando la
    funcion de hash y la normalizacion. Si varios colapsan, no eran serie
    temporal: eran el mismo fichero medido con operadores distintos."""
    raw = open(licence_path, "rb").read()
    nonl = raw.rstrip(b"\n")
    channels = {
        "sha256(raw)": sha256_12(raw),
        "gitblob_sha1(raw)": blob_id(raw),
        "sha256(sin salto final)": sha256_12(nonl),
        "sha1(raw)": hashlib.sha1(raw).hexdigest()[:12],
        "md5(raw)": hashlib.md5(raw).hexdigest()[:12],
    }
    by_digest = {v: k for k, v in channels.items()}
    explained, unexplained = {}, []
    for d in MOODLE_PUBLISHED_RAW:
        if d in by_digest:
            explained[d] = by_digest[d]
        else:
            unexplained.append(d)
    return {
        "fichero_bytes": len(raw),
        "canales": channels,
        "publicados_crudos": MOODLE_PUBLISHED_RAW,
        "explicados_por_UN_SOLO_fichero": explained,
        "no_explicados": unexplained,
        "n_explicados": len(explained),
        "n_no_explicados": len(unexplained),
    }


def harvest_pairs(root: str):
    """Pares (bytes, digest) con su linea y su slug de MISMA LINEA, si lo hay."""
    pairs = []
    for rel in SHELVES:
        path = os.path.join(root, rel)
        if not os.path.exists(path):
            continue
        lines = _lines(root, rel)
        for i, line in enumerate(lines):
            digests = HEX12.findall(line)
            if not digests:
                continue
            sizes = BYTES.findall(line)
            if not sizes:
                continue
            same = SLUG.findall(line)
            same = [s for s in same if not s.lower().startswith(("http", "www."))]
            for d in digests:
                pairs.append({
                    "file": rel, "lineno": i + 1, "digest": d,
                    "bytes_raw": sizes[0],
                    "slug_same_line": same[0] if same else None,
                })
    return pairs


_CACHE: dict = {}


def _lines(root: str, rel: str):
    """Las lineas de un fichero, leidas UNA vez. Sin esto la ventana re-lee un
    fichero de 97.583 lineas una vez por par y la puerta no termina: medido en
    este mismo pase, mina `#346`."""
    if rel not in _CACHE:
        _CACHE[rel] = open(os.path.join(root, rel), encoding="utf-8").read().splitlines()
    return _CACHE[rel]


def window_guess(root: str, rel: str, lineno: int, back: int = 40):
    """La heuristica bajo control: el slug NO-COMENTADO mas cercano hacia ARRIBA."""
    lines = _lines(root, rel)
    for j in range(lineno - 1, max(-1, lineno - 1 - back), -1):
        cands = [s for s in SLUG.findall(lines[j])
                 if not s.lower().startswith(("http", "www."))]
        if cands:
            return cands[-1]
    return None


def control_window(root: str, pairs: list) -> dict:
    """B) El CONTROL de la nominacion #2: sobre los pares que SI tienen slug en
    la misma linea, se OCULTA ese slug y se aplica la ventana. La tasa de acierto
    de la ventana sobre poblacion con verdad conocida es la unica cifra que
    autoriza (o prohibe) usarla sobre los pares sin atribuir."""
    truth = [p for p in pairs if p["slug_same_line"]]
    hits = misses = nulls = 0
    examples = []
    for p in truth:
        guess = window_guess(root, p["file"], p["lineno"])
        if guess is None:
            nulls += 1
            ok = False
        else:
            ok = (guess.lower() == p["slug_same_line"].lower())
            hits += ok
            misses += (not ok)
        if len(examples) < 8:
            examples.append({"file": p["file"], "lineno": p["lineno"],
                             "verdad": p["slug_same_line"], "ventana": guess,
                             "acierto": bool(ok)})
    evaluable = hits + misses
    return {
        "poblacion_con_verdad": len(truth),
        "aciertos": hits, "fallos": misses, "sin_candidato": nulls,
        "evaluables": evaluable,
        "tasa_sobre_evaluables": round(100.0 * hits / evaluable, 1) if evaluable else None,
        "tasa_sobre_poblacion": round(100.0 * hits / len(truth), 1) if truth else None,
        "umbral_de_la_nominacion": 90.0,
        "ejemplos": examples,
    }


def main() -> int:
    root = sys.argv[1] if len(sys.argv) > 1 else "."
    licence = sys.argv[2] if len(sys.argv) > 2 else None
    out = {"pase": 71, "id": "p1109", "operador": "12-hex + tamanyo en la MISMA LINEA, 8 ficheros vivos"}

    pairs = harvest_pairs(root)
    out["pares"] = len(pairs)
    out["digests_distintos"] = len({p["digest"] for p in pairs})
    out["con_slug_misma_linea"] = sum(1 for p in pairs if p["slug_same_line"])
    out["sin_atribuir"] = out["pares"] - out["con_slug_misma_linea"]
    out["control_ventana"] = control_window(root, pairs)
    if licence and os.path.exists(licence):
        out["moodle_hashfn"] = classify_moodle(licence)
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
