#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
`licence_identity` — el oráculo de IDENTIDAD DE CONCESIÓN del pase 37 (`p1075`).

Escrito para el plano de la COPIA EN FORMATO ACCESIBLE (Tratado de Marrakech),
pero el oráculo NO es del plano: corrige un error de método que esta KB arrastra
en los OCHO vértices anteriores.

EL PROBLEMA QUE RESUELVE
------------------------
Esta KB registra cada concesión como `N B / sha256[0:12]` del fichero crudo. El
canal se recuperó por REPRODUCCIÓN en este pase (ver README): `veraPDF`
`LICENSE.MPL` -> 15.921 B / `af175b9d96ee`, exactamente lo que anotó `p1074`.

Pero el par `(bytes, hash)` NO es la identidad de la concesión, y en este pase
se midieron los DOS contraejemplos, uno de cada lado:

  (a) MISMA CONCESIÓN, TAMAÑOS DISTINTOS. Nueve ficheros MIT reales, OCHO
      tamaños distintos (1.064 .. 1.090 B). Toda la dispersión es la LONGITUD
      DE LA LÍNEA DE COPYRIGHT: «ASU CIC» (1.064) frente a «Smithsonian OCIO
      Data Science Lab» (1.090). 26 B de nombre, 26 B de dispersión.

  (b) MISMO TAMAÑO, HASH DISTINTO. `internetarchive/openlibrary` y
      `ravibellamkonda/a11y-agent` sirven AGPL-3.0 con EXACTAMENTE 34.523 B y
      hashes distintos (`0d96a4ff68ad` / `8486a10c4393`). La única diferencia
      es DÓNDE CAE UN SALTO DE LÍNEA: «as published by / the Free Software
      Foundation» frente a «as published / by the Free Software Foundation».
      Las palabras son idénticas. El tamaño es idéntico. El digest no.

      ⇒ Un re-flujo cambia el hash y NO cambia el tamaño. Por tanto ni el hash
        ni el tamaño deciden, y la regla heredada de esta KB («el recuento de
        bytes es MÁS robusto que el digest») es CIERTA pero INSUFICIENTE: aquí
        el recuento tampoco distingue.

  (c) Y el tercer caso, que es el peligroso al revés: DOS DUEÑOS, FICHERO
      BYTE-IDÉNTICO. `CUNY-AI-Lab/pdf-accessibility` sirve
      `Copyright (c) 2025 ASU CIC`. No es un fork para GitHub (`fork=false`),
      se creó 18 meses después y pesa ~110 MB. El grafo de forks NO lo muestra.
      La identidad BYTE a BYTE del fichero de licencia es lo único que lo delata.

QUÉ HACE
--------
`grant_id(texto)` normaliza hacia la CONCESIÓN y no hacia el fichero:
  1. quita las líneas de titularidad (`Copyright (c) ...`),
  2. quita el APÉNDICE de Apache-2.0 (es INSTRUCCIÓN, no concesión),
  3. colapsa todo espacio en blanco a un espacio único (mata el re-flujo),
y devuelve `sha256[0:12]` de eso.

`holder(texto)` devuelve la titularidad declarada, que es el dato que el par
`(bytes, hash)` esconde y que decide QUIÉN concede.

`needs_market_check(jurisdiccion)` implementa la OTRA decisión del plano: el
art. 4(4) del Tratado hace OPCIONAL la comprobación de disponibilidad
comercial y obliga a NOTIFICARLA al Director General de la OMPI. Por tanto la
portabilidad de la tubería es un BOOLEANO PÚBLICO, no una opinión.

Ejecutar:  python3 -I licence_identity.py            (autocomprobación)
           python3 -I licence_identity.py FICHERO...  (informe por fichero)

Sólo biblioteca estándar. No toca la red.
"""

from __future__ import annotations

import hashlib
import re
import sys
import unicodedata

# --------------------------------------------------------------------------
# Normalización hacia la CONCESIÓN
# --------------------------------------------------------------------------

# 🔴 CORRECCIÓN DEL PROPIO PASE (`1075-R2`). La primera versión de este fichero
#    usaba `^\s*(copyright|\(c\)|©)\b` y eso marca como «aviso de titularidad»
#    una línea de CONTINUACIÓN de la §4 de Apache-2.0 («copyright notice that is
#    included in or attached to the work»), que no es un aviso y SÍ es concesión.
#    Un aviso real lleva año o `(c)`/`©`. Exigirlo arregla las DOS cosas a la
#    vez: deja de borrar texto de la concesión y deja de inventar titulares.
_COPYRIGHT = re.compile(
    r"^\s*copyright\b(?=.*(?:\(c\)|©|\b(?:19|20)\d{2}\b|\[yyyy\]))|^\s*(?:\(c\)|©)\s*(?:19|20)\d{2}\b",
    re.IGNORECASE,
)

# El apéndice de Apache-2.0 es una INSTRUCCIÓN de cómo aplicar la licencia a tu
# propia obra. Quitarlo (o rellenarlo) no cambia lo concedido: las nueve
# secciones numeradas 1..9 son la concesión.
_APPENDIX = re.compile(
    r"\n[ \t]*APPENDIX:.*$",
    re.IGNORECASE | re.DOTALL,
)

_END_OF_TERMS_MARK = re.compile(
    r"\n[ \t]*END OF TERMS AND CONDITIONS[ \t]*\n",
    re.IGNORECASE,
)

# Lo que la cola de un fichero de licencia trae LEGÍTIMAMENTE tras los términos:
# el apéndice/instructivo de cómo aplicarlos. Cualquier otra cosa es un AÑADIDO
# del titular, y un añadido puede CONCEDER MÁS (o menos).
_CANONICAL_TAIL = re.compile(
    r"^(?:\s|APPENDIX:|How to Apply These Terms|END OF TERMS)",
    re.IGNORECASE,
)

_HOLDER = re.compile(
    r"copyright\s*(?:\(c\)|©)?\s*((?:19|20)\d{2}(?:\s*[-–,]\s*(?:19|20)?\d{2})?)?\s*(?:by\s+)?(.+?)\s*$",
    re.IGNORECASE,
)


def _strip_bom(text: str) -> str:
    return text.lstrip("﻿")


def rider(text: str) -> str | None:
    """El AÑADIDO del titular tras los términos, si existe. Puede CONCEDER MÁS.

    🔴 ESTA FUNCIÓN EXISTE PORQUE EL ORÁCULO FALLÓ (`1075-R1`). La primera
    versión cortaba todo lo que seguía a `END OF TERMS AND CONDITIONS`, y al
    correrla contra los cuatro AGPL-3.0 reales del plano dio el MISMO
    `grant_id` para los cuatro — incluido `openedx/edx-platform`, que trae
    `+613 B` de recorte de red APPENDIDO: declara que la comunicación por
    interfaz (RPC incluido) NO es obra derivada y que el «Corresponding
    Source» NO incluye el código de los servicios que sólo la sirven.

    Es decir: el normalizador borraba precisamente la cláusula que hace a
    Open edX MÁS PERMISIVO que su etiqueta `AGPL-3.0`. Un falso negativo que
    habría costado una decisión de arquitectura.
    """
    m = _END_OF_TERMS_MARK.search(text)
    if not m:
        return None
    tail = text[m.end():]
    # Quita el apéndice canónico y su instructivo; lo que sobre es el añadido.
    blocks = [b for b in re.split(r"\n\s*\n", tail) if b.strip()]
    extra = [b for b in blocks if not _CANONICAL_TAIL.match(b.strip())]
    # El instructivo canónico incluye el aviso de ejemplo y las líneas de uso;
    # nos quedamos sólo con bloques que no son plantilla de ejemplo.
    extra = [
        b for b in extra
        if not re.search(r"<(year|name of author|one line)|\[yyyy\]|\[name of", b, re.I)
        and not re.match(r"^\s*(This program|You should have received|If the program|Also add|For more information|The hypothetical|<program>|  )", b)
    ]
    joined = "\n\n".join(b.strip() for b in extra).strip()
    return joined or None


def strip_appendix(text: str) -> str:
    """Quita el apéndice de Apache-2.0 (INSTRUCCIÓN, no concesión).

    ⚠️ NO corta en `END OF TERMS AND CONDITIONS`: ahí puede haber un AÑADIDO
    que concede. Eso lo decide `rider()`, y `grant_id` lo incorpora.
    """
    return _APPENDIX.sub("\n", text)


def strip_holders(text: str) -> str:
    """Quita las líneas de titularidad, que es lo que mueve el tamaño."""
    keep = [ln for ln in text.splitlines() if not _COPYRIGHT.match(ln)]
    return "\n".join(keep)


_SCHEME = re.compile(r"\bhttps?://", re.IGNORECASE)


def collapse_space(text: str) -> str:
    """Colapsa espacio en blanco y el esquema de las URL.

    - El re-flujo de líneas no concede nada (par AGPL de 34.523 B).
    - `http` -> `https` tampoco: es la TERCERA causa de divergencia medida en
      este pase. `instructure/canvas-lms` y `internetarchive/openlibrary`
      sirven AGPL-3.0 y difieren en TRES bytes, todos ellos el esquema de la
      URL de la FSF y de gnu.org. Misma concesión, 3 B y hash distintos.
    """
    text = unicodedata.normalize("NFC", text)
    text = _SCHEME.sub("//", text)
    return re.sub(r"\s+", " ", text).strip()


def normalise_grant(text: str) -> str:
    """Texto -> forma canónica de la CONCESIÓN."""
    return collapse_space(strip_holders(strip_appendix(_strip_bom(text))))


def grant_id(text: str) -> str:
    """sha256[0:12] de la concesión normalizada."""
    return hashlib.sha256(normalise_grant(text).encode("utf-8")).hexdigest()[:12]


def raw_id(data: bytes) -> str:
    """El canal HEREDADO de esta KB: sha256[0:12] del fichero CRUDO.

    Recuperado por reproducción contra la constante de `p1074`
    (`veraPDF` LICENSE.MPL = 15.921 B / af175b9d96ee). Se conserva porque es
    el que la KB tiene anotado en cientos de filas, no porque decida.
    """
    return hashlib.sha256(data).hexdigest()[:12]


def holder(text: str) -> str | None:
    """La titularidad declarada, o None si el fichero no la trae.

    Es el campo que `(bytes, hash)` esconde y el que decide QUIÉN concede.
    """
    for ln in _strip_bom(text).splitlines():
        if _COPYRIGHT.match(ln):
            m = _HOLDER.search(ln.strip())
            if m:
                who = (m.group(2) or "").strip(" .,;")
                # Las plantillas sin rellenar no son titularidad.
                if who and not re.fullmatch(
                    r"[\[<].*[\]>]|<?name of (the )?(copyright )?(owner|author)>?",
                    who,
                    re.IGNORECASE,
                ):
                    return who
    return None


def same_grant(a: str, b: str) -> bool:
    """¿Conceden lo mismo, ignorando titularidad, apéndice y re-flujo?"""
    return grant_id(a) == grant_id(b)


def same_file(a: bytes, b: bytes) -> bool:
    """¿Es el MISMO FICHERO? Detector de copia cuando `fork=false`."""
    return raw_id(a) == raw_id(b)


# --------------------------------------------------------------------------
# La otra decisión del plano: art. 4(4) y la portabilidad de la tubería
# --------------------------------------------------------------------------

# 🔴 TABLA DE PROCEDENCIA MIXTA. Cada fila lleva su grado de fuente.
#    'notified' = se midió que la jurisdicción exige comprobar disponibilidad
#    comercial antes de amparar la copia en la excepción.
#    NINGUNA fila se leyó del registro de notificaciones del art. 4(4) de la
#    OMPI: ese registro NO se pudo abrir en este entorno (hueco declarado).
#    Por eso `source` nunca dice 'primaria'.
MARKET_CHECK = {
    # jurisdicción: (exige_comprobación, grado_de_fuente, nota)
    "EU": (
        False,
        "secundaria-oficial",
        "La evaluación de la Comisión SWD(2025) 406 (2025-12-11) registra que la "
        "Directiva (UE) 2017/1564 NO obliga a la entidad autorizada a comprobar "
        "si ya existe una versión accesible en el mercado.",
    ),
    "JP": (
        True,
        "secundaria",
        "Japón limitó la excepción a los casos en que el formato accesible no se "
        "puede obtener comercialmente en condiciones razonables.",
    ),
    "US": (
        False,
        "secundaria",
        "17 U.S.C. 121A no impone prueba de disponibilidad comercial; impone "
        "PRÁCTICAS a la entidad autorizada (verificar beneficiario, limitar la "
        "distribución, respetar el mercado).",
    ),
    "AR": (
        False,
        "secundaria-conflicto",
        "Ley 27.588 (2020). Una fuente sostiene que la excepción se limita al "
        "territorio argentino y NO cubre el intercambio transfronterizo.",
    ),
}

UNKNOWN = ("desconocido", "no-medido")


def needs_market_check(jurisdiction: str):
    """(exige, grado, nota). 'desconocido' NO es 'no exige'.

    El art. 4(4) hace la condición OPCIONAL y obliga a notificarla a la OMPI,
    así que la respuesta correcta es siempre verificable; lo que no es correcto
    es asumir que el silencio significa 'no'.
    """
    j = (jurisdiction or "").strip().upper()
    if j in MARKET_CHECK:
        exige, grado, nota = MARKET_CHECK[j]
        return (exige, grado, nota)
    return (
        None,
        "no-medido",
        "No medido en el pase 37. Leer el registro de notificaciones del "
        "art. 4(4) de la OMPI antes de desplegar en esta jurisdicción.",
    )


def pipeline_is_portable(jurisdictions) -> tuple[bool, list[str]]:
    """¿Sirve UNA sola tubería para todas estas jurisdicciones?

    No, si alguna exige la comprobación de mercado y otra no: la compuerta de
    disponibilidad comercial cambia el grafo, no un parámetro.
    """
    needs, unknown = set(), []
    for j in jurisdictions:
        exige, _grado, _nota = needs_market_check(j)
        if exige is None:
            unknown.append(j.upper())
        else:
            needs.add(bool(exige))
    return (len(needs) <= 1 and not unknown, unknown)


# --------------------------------------------------------------------------
# Autocomprobación: los especímenes REALES medidos en el pase 37
# --------------------------------------------------------------------------

def _selftest() -> int:
    import os

    here = os.path.dirname(os.path.abspath(__file__))
    fx = os.path.join(here, "fixtures")

    def rd(name):
        with open(os.path.join(fx, name), "rb") as fh:
            return fh.read()

    checks, failures = 0, []

    def ok(label, cond):
        nonlocal checks
        checks += 1
        if not cond:
            failures.append(label)
        print(("  OK   " if cond else "  FALLA ") + label)

    mit_files = [
        "ASUCICREPO_PDF_Accessibility_LICENSE",
        "CUNY-AI-Lab_pdf-accessibility_LICENSE",
        "audioses_omni-describer_LICENSE",
        "svinkle_alt-text-generator_LICENSE",
        "jsugg_alt-text-generator_LICENSE",
        "vincentcostet_ai-accessibility-agent_LICENSE",
        "gverafei_web-accessibility-harness_LICENSE",
        "Swanand33_accessible-ai-agents_LICENSE",
        "sidatasciencelab_nmnh_image_accessibility_LICENSE",
        "daisy_ace_LICENSE.txt",
    ]
    present = [f for f in mit_files if os.path.exists(os.path.join(fx, f))]

    print("== (a) MISMA CONCESIÓN, TAMAÑOS DISTINTOS (familia MIT real) ==")
    sizes = {len(rd(f)) for f in present}
    gids = {grant_id(rd(f).decode("utf-8", "replace")) for f in present}
    raws = {raw_id(rd(f)) for f in present}
    print(f"  {len(present)} ficheros · {len(sizes)} tamaños crudos {sorted(sizes)}")
    print(f"  hashes CRUDOS distintos : {len(raws)}")
    print(f"  grant_id distintos      : {len(gids)} -> {sorted(gids)}")
    ok(f"{len(present)} MIT reales colapsan a UN grant_id", len(gids) == 1)
    ok("y el canal crudo los habría contado como varias concesiones", len(raws) > 1)

    print("== (b) MISMO TAMAÑO, HASH DISTINTO (par AGPL re-flujado) ==")
    a, b = rd("agpl_wrap_A.txt"), rd("agpl_wrap_B.txt")
    print(f"  tamaños: {len(a)} / {len(b)}   crudo: {raw_id(a)} / {raw_id(b)}")
    print(f"  grant_id: {grant_id(a.decode())} / {grant_id(b.decode())}")
    ok("tamaño IDÉNTICO", len(a) == len(b))
    ok("hash crudo DISTINTO (el canal heredado los separa)", raw_id(a) != raw_id(b))
    ok("misma CONCESIÓN (el re-flujo no concede nada)", same_grant(a.decode(), b.decode()))

    print("== (c) DOS DUEÑOS, FICHERO BYTE-IDÉNTICO (detector de copia) ==")
    if os.path.exists(os.path.join(fx, "CUNY-AI-Lab_pdf-accessibility_LICENSE")):
        asu = rd("ASUCICREPO_PDF_Accessibility_LICENSE")
        cuny = rd("CUNY-AI-Lab_pdf-accessibility_LICENSE")
        ok("fichero byte-idéntico entre dos dueños", same_file(asu, cuny))
        ok("y la titularidad de AMBOS es 'ASU CIC'",
           holder(cuny.decode()) == holder(asu.decode()) == "ASU CIC")
        print(f"  titular declarado por CUNY: {holder(cuny.decode())!r}")

    print("== (d) la plantilla SIN RELLENAR no es titularidad ==")
    ok("'Copyright (C) <year> <name of author>' -> None",
       holder("Copyright (C) <year>  <name of author>") is None)
    ok("'Copyright [yyyy] [name of copyright owner]' -> None",
       holder("Copyright [yyyy] [name of copyright owner]") is None)

    print("== (d2) el ESQUEMA de la URL no concede (3.ª causa medida) ==")
    s_http = "Terms. See <http://www.gnu.org/licenses/> for details."
    s_https = "Terms. See <https://www.gnu.org/licenses/> for details."
    ok("http:// y https:// dan la MISMA concesión", same_grant(s_http, s_https))
    ok("y el canal crudo los habría separado",
       raw_id(s_http.encode()) != raw_id(s_https.encode()))

    print("== (d3) un AÑADIDO real SÍ separa, y se muestra ==")
    base = (
        "Terms apply.\n"
        "END OF TERMS AND CONDITIONS\n"
        "\nHow to Apply These Terms to Your New Programs\n"
    )
    with_rider = base + (
        "\nAcme Inc. wishes to state, in clarification of the above license "
        "terms, that communication over RPC is not a work based on our "
        "copyrighted work.\n"
    )
    ok("el añadido CAMBIA el grant_id", not same_grant(base, with_rider))
    ok("rider() lo devuelve", (rider(with_rider) or "").startswith("Acme Inc."))
    ok("y no inventa añadido donde no hay", rider(base) is None)

    print("== (e) art. 4(4): la tubería NO es portable ==")
    port_eu_jp, unk = pipeline_is_portable(["EU", "JP"])
    ok("EU + JP NO comparten tubería (uno exige compuerta de mercado)", port_eu_jp is False)
    port_eu_us, _ = pipeline_is_portable(["EU", "US"])
    ok("EU + US sí la comparten", port_eu_us is True)
    exige, grado, _ = needs_market_check("BR")
    ok("jurisdicción no medida devuelve None, NO False", exige is None and grado == "no-medido")

    print()
    print(f"{checks - len(failures)}/{checks} invariantes OK")
    if failures:
        for f in failures:
            print("  FALLÓ: " + f)
        return 1
    return 0


def _report(paths) -> int:
    for p in paths:
        try:
            with open(p, "rb") as fh:
                data = fh.read()
        except OSError as exc:
            print(f"{p}: NO LEÍDO ({exc})")
            continue
        text = data.decode("utf-8", "replace")
        rd = rider(text)
        print(f"{p}")
        print(f"  crudo    : {len(data)} B / {raw_id(data)}")
        print(f"  concesión: {grant_id(text)}")
        print(f"  titular  : {holder(text) or '(ninguno declarado)'}")
        if rd:
            print(f"  🔴 AÑADIDO ({len(rd)} B) — LEERLO, puede conceder MÁS:")
            print("     " + " ".join(rd.split())[:300])
    return 0


if __name__ == "__main__":
    sys.exit(_report(sys.argv[1:]) if len(sys.argv) > 1 else _selftest())
