"""p1105 (pase 67) — comparador por CANAL, no por TOKEN.

Paga la nominacion #1 de `p1104` y la laguna `G1104-2`.

La unidad de comparacion deja de ser `(slug, token)` y pasa a ser
`(slug, canal, veredicto)`. La hipotesis que se somete a prueba es que buena
parte de los 18 "desacuerdos" supervivientes de `p1104` no son conflictos de
veredicto sino ANOTACIONES DE CANAL: `GPL-3.0` por bytes y `NOASSERTION` por
API son las dos ciertas sobre `frappe/education`.

CERO red: todo el material ya esta publicado en esta KB y extraido por `p1104`.
"""

import re

# ---------------------------------------------------------------- canales
# El orden importa: se evalua de mas especifico a menos.
CHANNEL_PATTERNS = [
    ("API", [
        r"\bAPI\b",
        r"GitHub la sirve",
        r"GitHub lo sirve",
        r"la sirve como",
        r"canal autom[aá]tico",
        r"licenseInfo",
        r"\bNOASSERTION\b(?!.*\bB\b)",
    ]),
    ("MANIFEST", [
        r"package\.json",
        r"\bmanifiesto\b",
        r"\bmanifest\b",
        r"pyproject",
        r"composer\.json",
        r"\bgemspec\b",
        r"insignia",
        r"\bbadge\b",
    ]),
    ("BYTES", [
        r"license\.txt",
        r"licence\.txt",
        r"\bLICENSE\b",
        r"\bLICENCE\b",
        r"\bCOPYING\b",
        r"sha256",
        r"\(fichero\)",
        r"por fichero",
        r"\bbytes\b",
        r"\bB\b\s*·",
        r"\d+\s*B\b",
    ]),
    ("README", [
        r"\bREADME\b",
        r"\bLEEME\b",
    ]),
]

VERDICT_RE = re.compile(
    r"\b("
    r"AGPL-3\.0|GPL-3\.0|LGPL-3\.0|LGPL-2\.1|GPL-2\.0|"
    r"Apache-2\.0|MIT|BSD-3-Clause|BSD-2-Clause|MPL-2\.0|EPL-2\.0|"
    r"EUPL-1\.2|CC0-1\.0|CC-BY-4\.0|CC-BY-SA-4\.0|ODbL-1\.0|"
    r"BUSL-1\.1|SSPL-1\.0|Elastic-2\.0|PolyForm|"
    r"NOASSERTION|UNKNOWN|UNRESOLVED"
    r")\b"
)

# Veredictos que NO son concesiones sino estados del canal.
NON_GRANTS = {"NOASSERTION", "UNKNOWN", "UNRESOLVED"}

PERMISSIVE = {"MIT", "Apache-2.0", "BSD-3-Clause", "BSD-2-Clause", "CC0-1.0"}
RESTRICTIVE = {
    "AGPL-3.0", "GPL-3.0", "GPL-2.0", "LGPL-3.0", "LGPL-2.1",
    "BUSL-1.1", "SSPL-1.0", "Elastic-2.0", "PolyForm",
}


def classify_channel(cell):
    """Devuelve el canal al que la celda atribuye su veredicto.

    `UNSPECIFIED` cuando la celda no nombra ningun canal: es un estado
    legitimo y frecuente (una celda que solo dice `Apache-2.0`), y NO se
    adivina.
    """
    for name, pats in CHANNEL_PATTERNS:
        for p in pats:
            if re.search(p, cell):
                return name
    return "UNSPECIFIED"


def verdicts_in(cell):
    """Veredictos distintos nombrados por la celda, en orden de aparicion."""
    out = []
    for m in VERDICT_RE.finditer(cell):
        v = m.group(1)
        if v not in out:
            out.append(v)
    return out


def units_for(rows):
    """Construye las unidades `(canal, veredicto)` de un slug."""
    units = set()
    for r in rows:
        ch = classify_channel(r["cell"])
        for v in verdicts_in(r["cell"]):
            units.add((ch, v))
    return units


def by_channel(rows):
    """Mapa canal -> conjunto de veredictos."""
    out = {}
    for ch, v in units_for(rows):
        out.setdefault(ch, set()).add(v)
    return out


def dissolves(rows):
    """¿El desacuerdo se disuelve al comparar por canal?

    Se disuelve cuando NINGUN canal nombrado lleva dos concesiones distintas
    en conflicto. Reglas, declaradas antes de correr:

    1. Dentro de un canal, varios veredictos NO son conflicto si todos menos
       uno son NO-CONCESIONES (`NOASSERTION`/`UNKNOWN`/`UNRESOLVED`): la
       celda esta narrando la correccion del propio canal.
    2. `UNSPECIFIED` no crea conflicto si su veredicto esta sostenido por
       algun canal nombrado. Solo cuenta si afirma algo que ningun canal
       sostiene.
    3. Si tras eso algun canal conserva >= 2 concesiones distintas, el
       desacuerdo SOBREVIVE.
    """
    chans = by_channel(rows)
    named = {c: vs for c, vs in chans.items() if c != "UNSPECIFIED"}

    supported = set()
    for vs in named.values():
        supported |= vs

    for ch, vs in named.items():
        grants = {v for v in vs if v not in NON_GRANTS}
        if len(grants) >= 2:
            return False, f"{ch} lleva {sorted(grants)}"

    unspec = chans.get("UNSPECIFIED", set())
    orphan = {v for v in unspec if v not in supported and v not in NON_GRANTS}
    if orphan and named:
        all_grants = {v for v in supported if v not in NON_GRANTS}
        if all_grants and orphan - all_grants == orphan:
            return False, f"UNSPECIFIED afirma {sorted(orphan)} sin canal que lo sostenga"

    return True, "sin conflicto intra-canal"


def permissive_over_restrictive(rows):
    """Detecta la direccion PELIGROSA: canal autoritativo restrictivo y una
    celda publicando permisivo sin decir el canal.

    El canal autoritativo es BYTES cuando existe; si no, MANIFEST; si no, API.
    """
    chans = by_channel(rows)
    for auth in ("BYTES", "MANIFEST", "API"):
        if auth in chans:
            auth_grants = {v for v in chans[auth] if v not in NON_GRANTS}
            if not auth_grants:
                continue
            if auth_grants & RESTRICTIVE:
                others = set()
                for c, vs in chans.items():
                    if c != auth:
                        others |= {v for v in vs if v not in NON_GRANTS}
                leak = others & PERMISSIVE
                if leak:
                    return True, f"{auth}={sorted(auth_grants)} pero se publica {sorted(leak)}"
            return False, f"{auth}={sorted(auth_grants)}"
    return False, "sin canal autoritativo"
