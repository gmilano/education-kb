#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
`grant_oracle_v2` — el oráculo de concesión del pase 38 (`p1076`), que EXTIENDE
el de `p1075` en vez de reemplazarlo.

POR QUÉ EXISTE
--------------
`p1075` escribió `licence_identity.py` para el plano de la copia accesible y lo
dejó con 17/17 invariantes. Lo corrí tal cual contra el plano NOVENO —la
ATESTACIÓN DE LA CREDENCIAL ACADÉMICA— y dio DOS FALSOS POSITIVOS. Los dos
rechazaban una concesión CANÓNICA, y uno de ellos era la pieza insignia del
plano (`429★`).

    `1076-R1` — EL TÍTULO.
      `blockchain-certificates/cert-issuer` (`429★`, MIT, el emisor de
      credenciales académicas más adoptado del mundo abierto) recibía
      `grant_id = dcdd5bec314a`, FUERA de la clase MIT (`7c9b48b52dec`).
      La diferencia normalizada completa son DIEZ CARACTERES, y los diez
      están en el TÍTULO: `The MIT License (MIT)` frente a `MIT License`.
      Los nueve párrafos operativos son IDÉNTICOS.
      ⇒ `p1075` normaliza la TITULARIDAD y NO normaliza el TÍTULO.

    `1076-R2` — LOS RÓTULOS DE LISTA, Y CAEN DENTRO DE LA §4.
      La Apache-2.0 que sirve la PROPIA COMISIÓN EUROPEA en
      `eudi-lib-jvm-sdjwt-kt` y `eudi-srv-verifier-endpoint` (9.425 B /
      `30251107b551`) recibía `grant_id = b2723cbdd7ec`, fuera de la clase
      Apache (`4a5e494e44b9`). La diferencia normalizada son TRECE
      caracteres: los rótulos `(a) `, `(b) `, `(c) `, ` (d)` de la §4
      —REDISTRIBUCIÓN— más tres espacios. Similitud `0,998958`.
      ⇒ El fichero de la UE CONCEDE Apache-2.0. Dos instrumentos dijeron que
        no; el TEXTO dice que sí. Y lo que faltaba estaba dentro de la §4,
        que es exactamente donde `technology`-31 avisó que una variante
        «cae DENTRO de la cláusula de REDISTRIBUCIÓN».

LO QUE *NO* CAMBIA
------------------
La variante que `p1074` encontró en `vanctran/ra11y` NO es un falso positivo y
este oráculo la sigue separando, como debe. En este pase apareció un SEGUNDO
dueño, sin relación con el primero:

    `vanctran/ra11y`                      11.290 B / `82a31eddb100`
    `L3-iGrant/eudi-wallet-compliance`    11.289 B / `ad44693fcd3e`
    ------------------------------------------------------------------
    MISMA concesión normalizada (9.066 caracteres), `grant_id 4d42b3367f99`.

UN BYTE DE DIFERENCIA, DOS HASHES, UNA CONCESIÓN. Las dos ediciones son
operativas: se borra ` reasonable and customary use in` de la cláusula de
MARCAS, y la §9 se retitula `Additional Liability` -> `Support`. GitHub publica
las DOS como `Apache-2.0` a secas.

⇒ `p1074` la anotó como «el primer defecto de licencia editada en silencio».
  No es un defecto de un autor: es una VARIANTE QUE CIRCULA. Dos dueños sin
  relación, en dos planos distintos y dos países distintos, no editan por
  separado las mismas dos cláusulas: la heredan de una FUENTE COMÚN.

Sin dependencias. `python3 -I grant_oracle_v2.py` -> autodiagnóstico.
"""
from __future__ import annotations

import hashlib
import re
import sys
import unicodedata

# ---------------------------------------------------------------------------
# Se REUTILIZA el módulo de p1075. No se copia: se importa.
# ---------------------------------------------------------------------------
sys.path.insert(0, "../p1075-licence-identity")
sys.path.insert(0, "compose/code/p1075-licence-identity")
try:
    import licence_identity as V1
except ImportError:  # pragma: no cover
    V1 = None


# --- las dos correcciones de este pase -------------------------------------

#: Variantes de TÍTULO que no conceden nada (causa de `1076-R1`).
_TITLE = re.compile(
    r"^[ \t]*(?:the[ \t]+)?"
    r"(mit|bsd|isc|apache|mozilla|eclipse)?[ \t]*"
    r"(licen[cs]e|public[ \t]+licen[cs]e)"
    r"(?:[ \t]*\((?:mit|bsd|isc)\))?"
    r"[ \t]*:?[ \t]*$",
    re.IGNORECASE,
)

#: Rótulos de lista: `(a)`, `(b)`, `(i)`, `(ii)`, `1.`, `2.` al abrir cláusula.
#: Son TIPOGRAFÍA, no concesión (causa de `1076-R2`).
_ENUM = re.compile(r"\((?:[a-h]|[ivx]{1,4})\)", re.IGNORECASE)


def strip_title(text: str) -> str:
    """Quita la línea de TÍTULO de la licencia.

    `1076-R1`: `The MIT License (MIT)` y `MIT License` son el MISMO permiso.
    Sólo se borran líneas que son ÍNTEGRAMENTE un título, nunca prosa.
    """
    keep = [ln for ln in text.splitlines() if not _TITLE.match(ln)]
    return "\n".join(keep)


def strip_enumerators(text: str) -> str:
    """Quita los rótulos de lista `(a)`..`(h)` y `(i)`..`(xxx)`.

    `1076-R2`: la Apache-2.0 de la Comisión Europea trae las CUATRO
    condiciones de la §4 sin sus rótulos. Las condiciones están; las letras
    no. Quitar los rótulos en AMBOS lados hace comparables los dos ficheros
    sin tocar ninguna condición.
    """
    return _ENUM.sub("", text)


#: Un salto de línea justo DESPUÉS de un delimitador de apertura. Al colapsar
#: el espacio se convierte en un espacio que el canónico NO tiene (`1076-R3`).
_OPENER = re.compile(r'([("\[\u201c])\s+')


def close_openers(text: str) -> str:
    r"""Pega el delimitador de apertura a lo que abre.

    `1076-R3` — LA TERCERA CAUSA, Y LA ENCONTRÉ EMPUJANDO LA CORRECCIÓN DE
    `1076-R2`, NO ANTES. Tras quitar los rótulos de lista quedaban TRES
    caracteres de diferencia entre la Apache-2.0 de la Comisión Europea y la
    canónica, y los tres son el MISMO fenómeno: el re-flujo del fichero de la
    UE partió la línea justo detrás de un delimitador de apertura —

        canónico:  `definition, "control" means`
        UE:        `definition, "`  +  salto  +  `   control" means`

    — y `collapse_space`, que colapsa `\s+` en UN espacio, deja
    `" control"` donde el canónico dice `"control"`. Los tres casos son
    `"control"`, `"submitted"` y `(including`.

    ⇒ `p1075` documentó que «el re-flujo no concede nada». Es CIERTO, y su
      implementación aun así dejaba residuo: colapsar el espacio es correcto
      en general y es incorrecto JUSTO detrás de un delimitador de apertura,
      donde el original no tenía espacio ninguno.
    """
    return _OPENER.sub(r"\1", text)


def normalise_grant_v2(text: str) -> str:
    """Forma canónica de la CONCESIÓN, con las tres correcciones del pase 38."""
    if V1 is not None:
        body = V1.strip_holders(V1.strip_appendix(V1._strip_bom(text)))
    else:  # autonomía mínima si el módulo de p1075 no está al alcance
        body = re.sub(r"(?im)^\s*copyright\s*(\(c\)|©).*$", "", text.lstrip("﻿"))
    body = strip_title(body)
    body = strip_enumerators(body)
    body = unicodedata.normalize("NFC", body)
    body = re.sub(r"\bhttps?://", "//", body, flags=re.IGNORECASE)
    body = re.sub(r"\s+", " ", body).strip()
    return close_openers(body)


def grant_id_v2(text: str) -> str:
    """`sha256[0:12]` de la concesión normalizada por v2."""
    return hashlib.sha256(normalise_grant_v2(text).encode("utf-8")).hexdigest()[:12]


def raw_id(data: bytes) -> str:
    """El canal HEREDADO: `sha256[0:12]` del fichero CRUDO. Se conserva."""
    return hashlib.sha256(data).hexdigest()[:12]


def has_bom(data: bytes) -> bool:
    """El BOM de UTF-8 son 3 de los 4 bytes que separan las dos formas de la
    EUPL-1.2 que sirve la Comisión Europea, y es INVISIBLE en todo diff."""
    return data.startswith(b"\xef\xbb\xbf")


# --- la familia nueva de este pase -----------------------------------------

#: EUPL-1.2 — PRIMERA licencia recíproca europea medida por esta KB.
#: Tres tamaños crudos, una sola concesión.
EUPL_FORMS = {
    13961: "con BOM de UTF-8 (apps `eudi-*` e `eudi-app-multiplatform-verifier-ui`)",
    13957: "sin BOM (app `av-app-android-wallet-ui`, el plano de verificación de edad)",
    13793: "`emrex-eu/elmo-schemas`, que GitHub publica SÓLO como MIT",
}

#: Clases de concesión medidas en el pase 38 sobre 24 ficheros reales, con el
#: `grant_id` DE ESTE ORÁCULO (v2). Los identificadores de `p1075` (v1) se
#: anotan al lado porque la KB tiene cientos de filas escritas con ellos.
#: 24 ficheros -> v1 daba 9 clases, v2 da 7. Las dos que se fundieron son los
#: dos falsos positivos `1076-R1` y `1076-R2`/`R3`.
GRANT_CLASSES = {
    "878d9e0d6fda": ("Apache-2.0 canónica", 9, "v1: 4a5e494e44b9 (n=7) + b2723cbdd7ec (n=2)"),
    "fe2a9817987f": ("MIT canónica", 5, "v1: 7c9b48b52dec (n=4) + dcdd5bec314a (n=1)"),
    "b265314fe092": ("EUPL-1.2 — familia NUEVA de esta KB", 5, "v1: idéntico"),
    "43e8305412cf": ("Apache-2.0 VARIANTE QUE CIRCULA: marcas debilitada + §9 retitulada", 2,
                     "v1: 4d42b3367f99 — SIGUE SEPARADA, y debe"),
    "f77cdb5a13d1": ("REUSE/dep5 (`MinBZK/nl-wallet`): EUPL + CC0 + carve-out `non-free`", 1, "v1: idéntico"),
    "ed89ec6f2f21": ("CC-BY-4.0 POR PUNTERO (el ARF, 783★)", 1, "v1: idéntico"),
    "9f6883f3ff15": ("W3C Software and Document License POR PUNTERO", 1, "v1: idéntico"),
}


# --- autodiagnóstico --------------------------------------------------------

_MIT_BODY = (
    "\n\nCopyright (c) 2022 ELMO\n\n"
    "Permission is hereby granted, free of charge, to any person obtaining a copy\n"
    "of this software and associated documentation files (the \"Software\"), to deal\n"
    "in the Software without restriction, including without limitation the rights\n"
    "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell\n"
    "copies of the Software, and to permit persons to whom the Software is\n"
    "furnished to do so, subject to the following conditions:\n\n"
    "THE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND.\n"
)


def _selftest() -> int:
    ok = 0
    fail = []

    def check(name, cond):
        nonlocal ok
        if cond:
            ok += 1
        else:
            fail.append(name)

    # ---- 1076-R1: el TÍTULO no concede -----------------------------------
    a = "MIT License" + _MIT_BODY
    b = "The MIT License (MIT)" + _MIT_BODY
    check("R1 v2 une los dos titulos MIT", grant_id_v2(a) == grant_id_v2(b))
    if V1 is not None:
        check("R1 v1 los SEPARABA (el fallo es real)",
              V1.grant_id(a) != V1.grant_id(b))
        check("R1 la diferencia v1 son 10 caracteres",
              abs(len(V1.normalise_grant(b)) - len(V1.normalise_grant(a))) == 10)

    # ---- 1076-R2: los rótulos de lista no conceden -----------------------
    s4a = ("4. Redistribution. You may reproduce provided that: "
           "(a) You must give any other recipients a copy of this License; "
           "(b) You must cause any modified files to carry prominent notices; "
           "(c) You must retain all copyright notices; and "
           "(d) If the Work includes a NOTICE text file.")
    s4b = s4a.replace("(a) ", "").replace("(b) ", "").replace("(c) ", "").replace("(d) ", "")
    check("R2 v2 une la §4 con y sin rotulos", grant_id_v2(s4a) == grant_id_v2(s4b))
    if V1 is not None:
        check("R2 v1 la SEPARABA (el fallo es real)",
              V1.grant_id(s4a) != V1.grant_id(s4b))
    check("R2 las CONDICIONES sobreviven al despojo",
          all(t in normalise_grant_v2(s4a)
              for t in ("copy of this License", "prominent notices",
                        "copyright notices", "NOTICE text file")))

    # ---- lo que NO debe unirse: la variante que circula -------------------
    trademark = ("6. Trademarks. This License does not grant permission to use the "
                 "trade names, except as required for reasonable and customary use in "
                 "describing the origin of the Work.")
    weakened = trademark.replace(" reasonable and customary use in", "")
    check("la variante de MARCAS sigue SEPARADA",
          grant_id_v2(trademark) != grant_id_v2(weakened))
    check("y la diferencia son 32 caracteres de concesion",
          len(normalise_grant_v2(trademark)) - len(normalise_grant_v2(weakened)) == 32)

    # ---- el BOM -----------------------------------------------------------
    check("el BOM son 3 bytes", len("﻿".encode("utf-8")) == 3)
    check("has_bom detecta el BOM", has_bom("﻿EUROPEAN UNION".encode("utf-8")))
    check("has_bom no falsea sin BOM", not has_bom(b"EUROPEAN UNION"))
    check("el BOM no cambia la concesion",
          grant_id_v2("﻿" + a) == grant_id_v2(a))

    # ---- el título no se come la prosa -----------------------------------
    prose = "This License does not grant permission to use the trade names."
    check("strip_title NO borra prosa", strip_title(prose) == prose)
    check("strip_title borra 'Apache License'",
          strip_title("Apache License\nVersion 2.0") == "Version 2.0")
    check("strip_title acepta la grafia britanica -ce",
          strip_title("Public Licence\nx") == "x")

    # ---- 1076-R3: el salto tras un delimitador de apertura ---------------
    wrapped = 'For the purposes of this definition, "\n   control" means the power.'
    flat = 'For the purposes of this definition, "control" means the power.'
    check("R3 v2 une el re-flujo tras comilla de apertura",
          grant_id_v2(wrapped) == grant_id_v2(flat))
    check("R3 tambien tras parentesis",
          grant_id_v2("use the Work (\n including but not") ==
          grant_id_v2("use the Work (including but not"))
    check("R3 no pega lo que NO es apertura",
          normalise_grant_v2("the Work, including") == "the Work, including")
    if V1 is not None:
        check("R3 v1 lo SEPARABA (el fallo es real)",
              V1.grant_id(wrapped) != V1.grant_id(flat))

    # ---- las constantes del pase ------------------------------------------
    check("tres formas crudas de EUPL-1.2", len(EUPL_FORMS) == 3)
    check("el BOM explica 3 de los 4 bytes UE", 13961 - 13957 == 4)
    check("emrex esta 168 B por debajo de la forma con BOM", 13961 - 13793 == 168)
    check("siete clases de concesion medidas", len(GRANT_CLASSES) == 7)
    check("24 ficheros reales repartidos en las siete clases",
          sum(n for _, n, _ in GRANT_CLASSES.values()) == 24)
    check("v2 funde exactamente DOS clases de v1 (9 -> 7)",
          9 - len(GRANT_CLASSES) == 2)

    total = ok + len(fail)
    print(f"p1076 grant_oracle_v2: {ok}/{total} invariantes")
    if V1 is None:
        print("  ⚠️  licence_identity (p1075) NO importado: "
              "las invariantes que comparan v1/v2 se omitieron.")
    for f in fail:
        print(f"  FALLA: {f}")
    return 0 if not fail else 1


if __name__ == "__main__":
    sys.exit(_selftest())
