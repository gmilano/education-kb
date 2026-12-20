#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
`p1106-artefacto-y-licencia` — la puerta del pase 68.

Encierra los CUATRO instrumentos que este pase tuvo que arreglar, y los encierra
con el caso que los rompió, para que ningún pase posterior los vuelva a escribir mal.

  1. `licencia_por_titulo`    — el `§13` de GPL-3.0 nombra a AGPL 3 veces. Un
                                detector de SUBCADENA marca GPL-3.0 como AGPL-3.0.
                                Medido: 3 de 28 repos (10,7 %), entre ellos Moodle
                                e ILIAS. El detector valido lee el TITULO.
  2. `tokens_licencia`        — sin fronteras de palabra, `ISC` casa dentro de
                                `DISCLAIMER` y `MIT` dentro de palabras corrientes.
                                Censo multi-licencia: 74 sin fronteras, 68 con ellas.
  3. `reparte_por_directorio` — un `slug` puede dar licencias DISTINTAS a carpetas
                                distintas. `PrairieLearn` da AGPL-3.0 a la CE y una
                                EE propietaria a `apps/course-agent/`.
  4. `es_derivada`            — `9.645` = `10.056 - 411`. Una cifra deducida es
                                indistinguible de una medida una vez en la tabla.

Ejecutar:  python3 -I gate.py          (autocomprobacion + snapshot)
"""
from __future__ import annotations
import json, re, hashlib, pathlib

# ---------------------------------------------------------------- 1. licencia
_TOKENS = ['AGPL-3.0','GPL-3.0','GPL-2.0','LGPL-3.0','LGPL-2.1','Apache-2.0',
           'MIT','BSD-3-Clause','BSD-2-Clause','MPL-2.0','EPL-2.0','ECL-2.0',
           'CC0-1.0','CC-BY-SA-4.0','CC-BY-4.0','NOASSERTION','UNKNOWN',
           'Unlicense','ISC']
# NOTA: el orden importa para el regex alternativo (los largos primero).
_RE_TOKENS = re.compile(
    r'(?<![A-Za-z0-9])(' + '|'.join(re.escape(t) for t in
        sorted(_TOKENS, key=len, reverse=True)) + r')(?![A-Za-z0-9])')

CANAL = frozenset({'NOASSERTION', 'UNKNOWN'})


def tokens_licencia(linea: str) -> set[str]:
    """Tokens SPDX de una linea, con fronteras de palabra obligatorias.

    Sin el lookaround, `ISC` casa dentro de `DISCLAIMER`.
    """
    return set(_RE_TOKENS.findall(linea))


def licencia_por_titulo(texto: str) -> str:
    """Clasifica una concesion leyendo SOLO el titulo (4 primeras lineas no vacias).

    El CUERPO no vota: el `§13` de GPL-3.0 nombra a la AGPL.
    """
    cab = '\n'.join([l.strip() for l in texto.splitlines() if l.strip()][:4]).upper()
    if 'AFFERO' in cab:
        return 'AGPL-3.0'
    if 'LESSER GENERAL PUBLIC' in cab:
        return 'LGPL-3.0' if 'VERSION 3' in cab else 'LGPL-2.1'
    if 'GENERAL PUBLIC LICENSE' in cab:
        return 'GPL-3.0' if 'VERSION 3' in cab else 'GPL-2.0'
    if 'APACHE LICENSE' in cab:
        return 'Apache-2.0'
    if 'EDUCATIONAL COMMUNITY LICENSE' in cab:
        return 'ECL-2.0'          # Sakai. NO es Apache-2.0.
    if 'MOZILLA PUBLIC' in cab:
        return 'MPL-2.0'
    if 'MIT LICENSE' in cab:
        return 'MIT'
    if 'CREATIVE COMMONS' in cab:
        return 'CC-BY-*'
    # Cuerpo, solo como ULTIMO recurso y solo con formulas de apertura.
    if 'Permission is hereby granted, free of charge' in texto:
        return 'MIT'
    if 'Redistribution and use in source and binary' in texto:
        return 'BSD-3-Clause' if 'Neither the name' in texto else 'BSD-2-Clause'
    return 'UNDETERMINED'          # veredicto valido. Adivinar no lo es.


def licencia_ingenua(texto: str) -> str:
    """EL DETECTOR MALO, conservado a proposito como control negativo."""
    return 'AGPL-3.0' if 'GNU AFFERO' in texto.upper() else 'otra'


# --------------------------------------------------- 2. eje ARTEFACTO
_RE_REPARTO = re.compile(
    r'portions of this software are licensed|resides under the|'
    r'directory of this repository', re.I)


def reparte_por_directorio(texto_licencia: str) -> bool:
    """True si el fichero raiz asigna concesiones POR RUTA.

    Cuando es True, la pregunta «que licencia tiene el repo» es INVALIDA.
    """
    return bool(_RE_REPARTO.search(texto_licencia))


def desacuerdos(filas: dict[str, set[str]]) -> dict[str, set[str]]:
    """Slugs con >=2 licencias distintas DESPUES de descontar anotaciones de canal."""
    out = {}
    for slug, lics in filas.items():
        reales = set(lics) - CANAL
        if len(reales) >= 2:
            out[slug] = reales
    return out


# --------------------------------------------------- 3. derivada vs medida
def es_derivada(valor: int, canon: int, delta: int) -> bool:
    """True si `valor` se reproduce EXACTAMENTE como `canon - delta`.

    Es la firma de una cifra DEDUCIDA. `9645 == 10056 - 411`.
    """
    return valor == canon - delta


def norm_bytes(texto: str) -> int:
    """Colapso de espacio: el unico transformador que trabajaba sobre OpenOLAT."""
    return len(re.sub(r'\s+', ' ', texto).strip())


# --------------------------------------------------- snapshot
def snapshot() -> dict:
    return {
        "pase": 68, "serie": "p1106",
        "eje_artefacto": {"medidos": 28, "reparten": 3, "pct": 10.7,
                          "slugs": ["PrairieLearn/PrairieLearn",
                                    "FlowiseAI/Flowise", "chatwoot/chatwoot"]},
        "censo_multilicencia": {"sin_fronteras": 74, "con_fronteras": 68,
                                "fabricados_por_el_grep": 6,
                                "supervivientes_tras_canal": 33},
        "premisa_subartefacto": {"laxa": 3453, "celda_nombre": 1078,
                                 "dentro_del_slug": 1, "umbral": 10,
                                 "cumple": False},
        "detector_ingenuo": {"errores": 3, "de": 28, "pct": 10.7,
                             "casos": ["moodle/moodle", "ILIAS-eLearning/ILIAS",
                                       "PrairieLearn/PrairieLearn"]},
        "openolat": {"crudo_bytes": 10982, "crudo_sha12": "6dbc5b605ed0",
                     "norm_de_record": 9752, "publicado": 9645,
                     "p1105": 9648, "derivada": True,
                     "canon": 10056, "delta": 411},
        "must_vs_artefactos": {"Ed-Fi": [0, 383], "xAPI": [219, 0],
                               "OpenBadges": [542, 81]},
        "instrumentos_muertos": {"curl -sI github.com": "403 en 28/28",
                                 "edugit.org": "403", "git.ilias.de": "403"},
    }


if __name__ == '__main__':
    import subprocess, sys
    d = pathlib.Path(__file__).parent
    (d / 'snapshot.json').write_text(
        json.dumps(snapshot(), indent=2, ensure_ascii=False) + '\n',
        encoding='utf-8')
    print('snapshot.json escrito')
    sys.exit(subprocess.call([sys.executable, '-I', str(d / 'test_gate.py')]))
