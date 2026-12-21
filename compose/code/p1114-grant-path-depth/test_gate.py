#!/usr/bin/env python3
"""Puerta del p1114. Cada aserto nombra el defecto que caza."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (classify, ROOT, NESTED, UNDEC,
                  OUT_URL, OUT_TPL, OUT_KB, OUT_NOTGRANT)

CASES = [
    # --- A: el defecto CENTRAL del pase. Un prefijo de RAMA no es profundidad. ---
    ('A1', 'main/LICENSE',               ROOT,   'rama main -> RAIZ, no anidada'),
    ('A2', 'master/LICENSE',             ROOT,   'rama master -> RAIZ'),
    ('A3', 'HEAD/LICENSE.txt',           ROOT,   'HEAD -> RAIZ'),
    ('A4', '19.0/LICENSE',               ROOT,   'tag de version -> RAIZ'),
    ('A5', '4.x/LICENSE.txt',            ROOT,   'rama 4.x -> RAIZ'),
    ('A6', '693b3df/LICENSE.md',         ROOT,   'sha corto -> RAIZ'),
    ('A7', 'develop/COPYING',            ROOT,   'rama develop -> RAIZ'),
    ('A8', 'v30.0.00/LICENSE',           ROOT,   'tag con ceros -> RAIZ'),

    # --- B: anidada DE VERDAD (lo que 75-L2 queria medir) ---
    ('B1', 'proc/transform/java1_5_0/jre1.5.0_06/LICENSE', NESTED, 'Sun vendorizado (p1113)'),
    ('B2', 'third_party/eigen/COPYING.GPL',                NESTED, 'vendor de terceros'),
    ('B3', 'main/licenses/LICENSE-MIT',                    NESTED, 'rama + subdir = anidada'),
    ('B4', 'META-INF/LICENSE',                             NESTED, 'empaquetado java'),
    ('B5', 'src-tauri/vendor/lancedb/LICENSE',             NESTED, 'vendor rust'),

    # --- C: NO es ruta de repo. El censo ingenuo las contaba. ---
    ('C1', 'apache.org/licenses/LICENSE-2.0.txt',  OUT_URL, 'HOST, no repo'),
    ('C2', 'www.gnu.org/licenses/gpl-3.0.txt',     OUT_URL, 'HOST'),
    ('C3', 'raw.githubusercontent.com/x/y/main/LICENSE', OUT_URL, 'HOST'),
    ('C4', 'raw.githubusercontent.com/{slug}/{branch}/LICENSE', OUT_TPL, 'plantilla ANTES que host'),
    ('C5', '<//gnu.org/licenses/>',                OUT_TPL, 'basura de escape'),
    ('C6', 'packages/{cache,mail,vfs}/LICENSE',    OUT_TPL, 'llaves = plantilla'),
    ('C7', '^package/(LICEN[CS]E|COPYING)[^/]*$',  OUT_TPL, 'REGEX, no ruta'),

    # --- D: artefactos de la PROPIA KB, no concesiones de terceros ---
    ('D1', 'compose/code/lib/license_family.sh',   OUT_KB, 'script propio'),
    ('D2', 'evidence/licence-bytes.2026-10-29-p520.tsv', OUT_KB, 'evidencia propia'),
    ('D3', 'lib/licence_path.sh',                  OUT_KB, 'libreria propia'),
    ('D4', 'p283/manifest_license.py',             OUT_KB, 'codigo de pase propio'),

    # --- E: el ultimo componente no es un fichero de concesion ---
    ('E1', 'src/v/security/license.h',  OUT_NOTGRANT, 'cabecera C: NO es concesion'),
    ('E2', 'licensee/licensee',                    OUT_NOTGRANT, 'nombre de herramienta'),
    # 🔴 Expectativa CORREGIDA en este pase: por FORMA, `license-list-data` es
    # indistinguible de `LICENSE-MIT`. `UNDECIDABLE` es la respuesta honesta,
    # y forzar `OUT_NOT_GRANT_FILE` exigiria una lista negra por nombre propio.
    ('E3', 'spdx/license-list-data',               UNDEC, 'misma forma que LICENSE-MIT'),

    # --- F: honestidad. No se puede decidir -> se DICE. ---
    ('F1', 'ExamIntellect/LICENSE',  UNDEC, 'repo truncado O subdir: INDECIDIBLE'),
    ('F2', 'Rethlas/LICENSE',        UNDEC, 'idem'),

    # --- G: raiz simple ---
    ('G1', 'LICENSE',       ROOT, 'raiz pelada'),
    ('G2', 'COPYING.txt',   ROOT, 'raiz pelada'),
    ('G3', '/LICENSE',      ROOT, 'barra inicial no es profundidad'),
]

def main():
    bad = 0
    for cid, path, want, why in CASES:
        got = classify(path)
        ok = got == want
        if not ok:
            bad += 1
            print(f'🔴 {cid} FALLA  {path!r}\n     esperado={want} obtenido={got}  ({why})')
        else:
            print(f'🟢 {cid}  {want:<18} {path[:52]}')
    print(f'\n{len(CASES)-bad}/{len(CASES)} asertos en verde')
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main())
