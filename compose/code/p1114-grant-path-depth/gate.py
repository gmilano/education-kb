#!/usr/bin/env python3
"""p1114 / pase 76 — Censo de PROFUNDIDAD de las celdas de concesion publicadas.

Nominacion #1 del p1113: extender `75-L2` (la profundidad de la ruta es parte del
dato) al resto de la KB. El `grep` ingenuo (`'/' in ruta`) da 29,5 % de anidadas y
ESE NUMERO ES UN ARTEFACTO: la notacion publicada mete TRES cosas distintas en la
misma cadena -- la RAMA (`main/LICENSE`), el HOST (`apache.org/licenses/...`) y la
ruta REAL dentro del repo (`vendor/x/LICENSE`). Clasificar por `/` las confunde.

Este clasificador separa las tres y, cuando no puede decidir, lo DICE en vez de
elegir. `UNDECIDABLE` no es un fallo del censo: es el resultado.
"""
import re

# Vocabulario de REF: un primer componente que es rama/tag/sha, no directorio.
REF = re.compile(r'''^(
      main|master|HEAD|develop|dev|trunk|latest|newnew
    | v?\d+(\.\d+)*(\.x)?            # 19.0, 4.x, 2.12, v30.0.00, 1.6
    | [0-9a-f]{7,40}                 # sha corto o largo
    | Version-\d+ | release[-/].*
    | v\d+\.\d+\.x-develop | \d+\.\d+\.x-develop
)$''', re.X)

HOSTISH = re.compile(r'^[a-z0-9-]+(\.[a-z0-9-]+)+$', re.I)   # apache.org, raw.githubusercontent.com
PLACEHOLDER = re.compile(r'[{}<>*?\[\]]|\.\.\.|…|::|%0A|\\\|')
KB_ARTIFACT = re.compile(r'''(
      ^compose/ | ^intel/ | ^lib/ | ^evidence/ | ^fixtures/ | ^scratchpad/
    | ^p\d+[-/] | ^pass\d+[-/] | ^scripts?/
    | ^evidence/ | \.tsv$
    | ^docs?/LICENSE_AUDIT\.md$ | ^docs?/CONTENT_LICENSES\.md$
)''', re.X)

# 🔴 MINA #374: la version por PREFIJO casaba `licensee` y `license-list-data`.
# El nombre COMPLETO debe ser de concesion, con sufijo opcional tras `.` o `-`.
GRANTFILE = re.compile(
    r'^(LICEN[CS]E|COPYING|COPYRIGHT|UNLICENSE|NOTICE)'
    r'([.-][A-Za-z0-9][A-Za-z0-9._+-]*)?$', re.I)

# Extensiones de CODIGO: un `license.h` o un `license.go` no es una concesion.
CODE_EXT = re.compile(r'\.(sh|py|rb|go|h|c|cc|cpp|vue|xml|json|ya?ml|js|ts|php|java|'
                      r'rst|fandoc|html?|sql)$', re.I)

ROOT, NESTED, UNDEC = 'REPO_ROOT', 'REPO_NESTED', 'UNDECIDABLE'
OUT_URL, OUT_TPL, OUT_KB, OUT_NOTGRANT = 'OUT_URL', 'OUT_TEMPLATE', 'OUT_KB_ARTIFACT', 'OUT_NOT_GRANT_FILE'


def classify(path: str) -> str:
    """Clasifica UNA cadena de ruta publicada."""
    p = path.strip().strip('`').lstrip('/')
    if not p:
        return OUT_TPL
    if PLACEHOLDER.search(p):
        return OUT_TPL
    if p.startswith(('http://', 'https://')):
        return OUT_URL

    parts = p.split('/')

    # 🔴 MINA #375: un TAG DE VERSION (`19.0`, `4.x`, `v30.0.00`) tiene la MISMA
    # forma que un dominio (`algo.algo`), asi que `HOSTISH` se los tragaba como
    # host. El ref se resuelve ANTES que el host: es la tercera cara del mismo
    # homografo que las minas #373 y #374.
    had_ref = False
    if len(parts) > 1 and REF.match(parts[0]):
        parts = parts[1:]
        had_ref = True

    # 🔴 MINA #373: `HOSTISH` sola casaba `COPYING.txt` (parece `host.tld`).
    # Un host solo es host si DESPUES viene una ruta, y nunca tras un ref.
    if not had_ref and len(parts) > 1 and HOSTISH.match(parts[0]):
        return OUT_URL

    if KB_ARTIFACT.search('/'.join(parts)):
        return OUT_KB
    if CODE_EXT.search(parts[-1]):
        return OUT_NOTGRANT
    # 🔴 MINA #374: el nombre COMPLETO del ultimo componente debe ser de concesion.
    if not GRANTFILE.match(parts[-1]):
        return OUT_NOTGRANT

    if len(parts) == 1:
        return ROOT

    # primer componente ambiguo: puede ser nombre de repo truncado O subdirectorio.
    # Un directorio de VENDORIZACION reconocible SI decide.
    VENDORY = {'vendor', 'node_modules', 'third_party', 'packages', 'lib', 'libs',
               'external', 'docs', 'doc', 'html', 'public', 'src', 'app', 'apps',
               'META-INF', 'dist-info', 'licenses', 'LICENSES', 'LICENSE', 'legal',
               'gems', 'plugin', 'plugins', 'skills', 'core', 'examples', 'tests',
               'impl', 'backends', 'development', 'docs-site', 'student_panel',
               'mcp-server', 'ee', 'v2', 'icons', 'cmake', 'bases_modelo', 'proc',
               'htdocs', 'wwwroot', 'obsidian', 'chamilo', 'autogen', 'ralph',
               'course-agent', 'legacy_reference', 'setup', 'Setup', 'documentation',
               'software_development', 'phpmailer', 'mecab', 'mecab-ipadic',
               'mecab-jumandic', 'dados', 'ob_v2p0', 'ob_v3p0', 'ob_v2p1',
               'EnergyPlus', 'baselines_energyplus', 'wasm', 'ggml', 'debian'}
    if parts[0] in VENDORY or len(parts) > 2:
        return NESTED
    return UNDEC
