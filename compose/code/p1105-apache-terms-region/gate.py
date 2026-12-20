"""p1105 (pase 67) — la REGION DE TERMINOS, no el fichero entero.

Paga la nominacion #2 de `p1104` y CIERRA la laguna `G1104-5`.

Hipotesis declarada en el sobre (`67-P4`): los dos recuentos crudos cortos
(`10.982` OpenOLAT, `10.889` dataverse) se deben al apendice «How to apply»
ausente, y al normalizar AMBOS COLAPSAN en la clase canonica.

RESULTADO: REFUTADA. Al normalizar el FICHERO ENTERO salen TRES clases
distintas. La causa no es (solo) el apendice: los dos ficheros ADEMAS
ANADEN texto propio. Pero la concesion subyacente SI es canonica, y se
demuestra cambiando la unidad de medida del FICHERO a la REGION §1-§9.

🔴 Defecto del mundo que esto destapa: `OpenOLAT/OpenOLAT` NO TIENE la linea
`END OF TERMS AND CONDITIONS`. Ningun analizador que recorte «de A a B»
puede hallar donde acaba Apache y donde empiezan las clausulas propias del
proyecto.
"""

import hashlib
import re

TERMS_START = "TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION"
TERMS_END = "END OF TERMS AND CONDITIONS"
APPENDIX = "APPENDIX: How to apply the Apache License"

# Separadores propios que un proyecto usa cuando borra la linea de cierre.
FALLBACK_END = r"\*\s+\*\s+\*"

# Huella normalizada de la region §1-§9 de Apache-2.0, re-derivada en este
# pase a partir de TRES ficheros independientes.
CANONICAL_TERMS_SHA12 = "6fd904caa8a1"
CANONICAL_TERMS_LEN = 8906


def normalise(text):
    """El normalizador de `p1103`, reproducido sin alterarlo."""
    lines = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s:
            continue
        low = s.lower()
        if low.startswith("copyright") or "all rights reserved" in low:
            continue
        s = s.replace("http://", "https://")
        s = re.sub(r"\s+", " ", s)
        lines.append(s)
    return "\n".join(lines)


def terms_region(text):
    """Recorta la region §1-§9 y dice COMO la encontro.

    Devuelve `(segmento, modo)`. `modo` es uno de:
      - `end-marker`   : se hallo `END OF TERMS AND CONDITIONS` (lo normal)
      - `fallback-sep` : NO hay linea de cierre; se uso el separador propio
      - `eof`          : ni cierre ni separador — el recorte llega a EOF
      - `no-start`     : no hay region de terminos que recortar
    """
    i = text.find(TERMS_START)
    if i == -1:
        return None, "no-start"
    rest = text[i:]
    j = rest.find(TERMS_END)
    if j != -1:
        return rest[:j], "end-marker"
    m = re.search(FALLBACK_END, rest)
    if m:
        return rest[:m.start()], "fallback-sep"
    return rest, "eof"


def terms_fingerprint(text):
    """`(len, sha12, modo)` de la region de terminos normalizada."""
    seg, mode = terms_region(text)
    if seg is None:
        return None, None, mode
    n = normalise(seg)
    return len(n), hashlib.sha256(n.encode()).hexdigest()[:12], mode


def is_canonical_apache(text):
    """¿La CONCESION es Apache-2.0 canonica, sea cual sea el tamano del fichero?"""
    _, h, mode = terms_fingerprint(text)
    return h == CANONICAL_TERMS_SHA12, mode


def has_end_marker(text):
    return TERMS_END in text


def has_appendix(text):
    return APPENDIX in text


def added_text_bytes(text):
    """Bytes ANADIDOS fuera de la region canonica: cabecera antes de
    `Apache License` y cola despues del cierre de terminos."""
    i = text.find("Apache License")
    head = len(text[:i]) if i != -1 else 0
    j = text.find(TERMS_END)
    tail = len(text[j + len(TERMS_END):]) if j != -1 else 0
    return head, tail
