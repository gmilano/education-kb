"""p1119 (pase 81) — puerta del censo de PROCEDENCIA DE ASSETS.

Clasificadores PUROS. Se escriben ANTES de medir y se prueban con controles
NEGATIVOS que reproducen en rojo las minas ya documentadas por esta KB.

Minas que estos clasificadores tienen PROHIBIDO volver a pisar:
  #388/#398 (p1115/p1118) — casar una concesion por el NOMBRE DE FICHERO/RUTA
                            (`license.js`, `licenses.json`, `license.php`).
  #399      (p1118)       — `internal use only` es HOMOGRAFO (modismo de API).
  #387/#400 (p1115/p1118) — un fichero MINIFICADO mete todo en la linea 1.
  #396      (p1118)       — clasificar por MARCADOR de comentario pierde las
                            lineas interiores de un bloque /* */.
  #397      (p1118)       — `curl -sI` no discrimina; en el p1119 se midio que
                            `curl` NO DISCRIMINA NADA (ni el control inventado).
  #403 NUEVA (p1119)      — mencionar la UE por PROTECCION DE DATOS no es una
                            restriccion TERRITORIAL de licencia.
  #402 NUEVA (p1119)      — la CO-OCURRENCIA dentro de una mega-frase NO es
                            proximidad: en un JSON de datos de 1,1 MB la UE
                            salia de la definicion de «euro» y `not used` de la
                            definicion de «fresh», a 61.044 CARACTERES de
                            distancia. El arreglo de #400 (trocear sin depender
                            del salto de linea) FABRICO esta mina al crear
                            pseudo-frases de hasta 348.957 caracteres.
"""

import os
import re

# --- 1. Fichero de licencia EN LA RAIZ ---------------------------------------
# Lista CERRADA de nombres de raiz. No es un patron: es un conjunto, justo para
# no repetir #398 (casar por subcadena de ruta).
ROOT_LICENSE_NAMES = {
    "LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "LICENCE.md",
    "LICENSE-MIT", "LICENSE-APACHE", "COPYING", "COPYING.txt",
    "UNLICENSE", "UNLICENSE.md", "LICENSE.rst",
}


def root_license_files(rel_paths):
    """Ficheros de licencia EN LA RAIZ. `rel_paths` son rutas relativas."""
    out = []
    for p in rel_paths:
        if "/" in p:
            continue                      # <- mata #398: solo la RAIZ
        if p.upper() in {n.upper() for n in ROOT_LICENSE_NAMES}:
            out.append(p)
    return sorted(out)


# --- 2. La constante MIT del p1117 (P778) ------------------------------------
MIT_CONST = 1057
_COPYRIGHT_RE = re.compile(
    r"^Copyright\s*\(c\)\s*(?:\d{4}(?:\s*-\s*\d{4})?)\s+(.+?)\s*$",
    re.IGNORECASE | re.MULTILINE,
)


def mit_holder(text):
    """Titular de la linea de copyright, o None."""
    m = _COPYRIGHT_RE.search(text)
    return m.group(1) if m else None


def mit_predicted_size(holder):
    return MIT_CONST + len(holder)


def is_canonical_mit(raw_bytes):
    """Un MIT CANONICO: sin CRLF y con las frases nucleares intactas."""
    if b"\r\n" in raw_bytes:
        return False, "CRLF"
    t = raw_bytes.decode("utf-8", "replace")
    needed = [
        "Permission is hereby granted, free of charge",
        "THE SOFTWARE IS PROVIDED \"AS IS\"",
        "MIT",
    ]
    missing = [n for n in needed[:2] if n not in t]
    if missing:
        return False, "falta frase nuclear"
    return True, "canonico"


# --- 3. Assets: que cuenta como salida de modelo generativo embarcada --------
ASSET_EXT = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp",
    ".mp4", ".webm", ".mov", ".avi",
    ".wav", ".mp3", ".ogg", ".flac", ".m4a",
    ".glb", ".gltf", ".fbx", ".vrm",
}
# Extensiones que NO cuentan aunque sean binarias: son CODIGO o DOC.
ASSET_EXCLUDE_DIRS = {".git", "node_modules", "vendor", "dist", "build"}


def is_asset_path(rel_path):
    parts = rel_path.split("/")
    if any(d in ASSET_EXCLUDE_DIRS for d in parts[:-1]):
        return False
    ext = os.path.splitext(parts[-1])[1].lower()
    return ext in ASSET_EXT


# --- 4. Catalogo ESTRUCTURADO de licencia de assets --------------------------
_REDIST_RE = re.compile(r"allow_redistribution\W{0,4}(true|false)", re.IGNORECASE)


def redistribution_flags(text):
    """(n_true, n_false) de los campos allow_redistribution declarados."""
    vals = [m.group(1).lower() for m in _REDIST_RE.finditer(text)]
    return vals.count("true"), vals.count("false")


# --- 5. Clausula TERRITORIAL (el nucleo de 80-L3) ----------------------------
JURISDICTIONS = [
    "european union", "european economic area", "united kingdom",
    "south korea", "republic of korea", "united states", "switzerland",
]
_RESTRICT_NEAR = re.compile(
    r"\b(not\s+(?:be\s+)?(?:available|permitted|licensed|distributed|used)"
    r"|excluded?|exclusion|prohibited|restricted|may\s+not|shall\s+not"
    r"|unavailable|ineligible|outside\s+of)\b",
    re.IGNORECASE,
)
# #403: si la frase va de PROTECCION DE DATOS, la UE aparece por privacidad,
# no por una restriccion territorial de la concesion.
_DATAPROT_RE = re.compile(
    r"\b(gdpr|general data protection|data protection|privacy policy|gdpr-?compliant"
    r"|gdpr compliance|gdpr\b|ccpa|data subject)\b",
    re.IGNORECASE,
)


def _sentences(text):
    """Trocea en frases SIN depender de saltos de linea: un fichero minificado
    (#400) o un JSON de una sola linea no debe salir como una sola frase."""
    flat = re.sub(r"\s+", " ", text)
    return [s for s in re.split(r"(?<=[.;])\s+|(?<=\})\s+", flat) if s.strip()]


# #402: la restriccion y la jurisdiccion tienen que estar CERCA. Una ventana
# de 240 caracteres cabe de sobra en una clausula real ("Excluded territories
# include the European Union, United Kingdom, South Korea, and United States;
# outputs may not be used..." mide ~150) y excluye la co-ocurrencia a 61.044.
PROXIMITY_WINDOW = 240


def territorial_clauses(text):
    """Frases que restringen por JURISDICCION NOMBRADA **y en PROXIMIDAD**.
    Devuelve las frases para que un humano las LEA: el clasificador propone,
    no adjudica."""
    hits = []
    for s in _sentences(text):
        low = s.lower()
        if _DATAPROT_RE.search(s):          # <- mata #403
            continue
        for j in JURISDICTIONS:
            i = low.find(j)
            if i < 0:
                continue
            lo = max(0, i - PROXIMITY_WINDOW)
            hi = i + len(j) + PROXIMITY_WINDOW
            if _RESTRICT_NEAR.search(s[lo:hi]):   # <- mata #402
                hits.append(s[lo:hi].strip()[:400])
                break
    return hits


# --- 6. Control del OPERADOR (#397 + p1119) ----------------------------------
def operator_has_discriminating_power(code_live, code_dead):
    """Un operador solo sirve si da respuestas DISTINTAS a vivo y a muerto."""
    return code_live != code_dead
