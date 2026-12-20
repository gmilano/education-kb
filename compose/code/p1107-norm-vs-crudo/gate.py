"""Puerta del pase 69 (`p1107`) — LO CRUDO REPRODUCE, LO NORMALIZADO NO.

Decide, sobre el *snapshot* medido en el pase, si la familia de cifras `norm`
que esta KB publica procede del unico normalizador VERSIONADO en el repositorio
(`compose/code/p1075-licence-identity`).

No toca la red. El *snapshot* se midio con `raw.githubusercontent.com`, que es el
instrumento que SI discrimina en este entorno (`200` lo que existe, `404` el
control inventado), frente al HTML de `github.com`, que da `403` para todo.

Uso:
    python3 -I gate.py            # informe + exit 0/1
    python3 -I test_gate.py       # asertos
"""
from __future__ import annotations
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, "snapshot.json")

# Umbrales DECLARADOS ANTES de medir (sobre `compose/predicciones_p1107.md`).
UMBRAL_NORM_REPRODUCE = 5     # `69-P1` FALLA si reproducen >= 5
SUELO_ARTEFACTO_PCT = 4.0     # `69-P3` FALLA si cae por debajo
PREVIO_ARTEFACTO_PCT = 10.7   # `69-P3` FALLA si lo alcanza


def load(path: str = SNAPSHOT) -> dict:
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def reproduce_crudo(row: dict) -> bool:
    """El canal HEREDADO: bytes crudos y, si se publico, el digest crudo."""
    if row["raw_bytes"] != row["raw_bytes_published"]:
        return False
    pub = row["raw_sha12_published"]
    return pub is None or row["raw_sha12"] == pub


def reproduce_norm(row: dict) -> bool:
    """La columna `norm`: basta con que el normalizador versionado de CUALQUIERA
    de las cifras publicadas para ese fichero, Y su huella."""
    if not row["norm_bytes_published"]:
        return False                      # nada publicado => nada que reproducir
    bytes_ok = row["norm_bytes_p1075"] in row["norm_bytes_published"]
    fing_ok = row["grant_id_p1075"] in row["norm_fingerprint_published"]
    return bytes_ok and fing_ok


def longitud_coincide_pero_concesion_no(row: dict) -> bool:
    """El modo de fallo que un recuento de bytes NO detecta.

    `openeducat` normaliza a `7.832`, EXACTAMENTE la cifra publicada, y su
    huella NO es la publicada. Una longitud que coincide no es prueba de que el
    normalizador sea el mismo.
    """
    if not row["norm_bytes_published"]:
        return False
    return (row["norm_bytes_p1075"] in row["norm_bytes_published"]
            and row["grant_id_p1075"] not in row["norm_fingerprint_published"])


def celdas_internamente_incoherentes(row: dict) -> bool:
    """Un fichero INMUTABLE con dos cifras `norm` publicadas distintas."""
    return len(set(row["norm_bytes_published"])) > 1


def clases_de_concesion(snap: dict) -> dict[str, list[str]]:
    """Agrupa por `grant_id`: lo que el normalizador VERSIONADO considera
    la misma concesion, por mucho que los bytes crudos difieran."""
    out: dict[str, list[str]] = {}
    for row in snap["licence_fixtures"]:
        out.setdefault(row["grant_id_p1075"], []).append(row["slug"])
    return out


def tasa_artefacto(snap: dict) -> float:
    cen = snap["artefacto_census"]
    return 100.0 * len(cen["directory_split_strict"]) / cen["with_licence_file"]


def instrumento_discrimina(snap: dict) -> bool:
    """`raw.githubusercontent.com` separa lo que existe de lo inventado.

    ⚠️ Y el cuerpo de rechazo mide 14 B: es *truthy*. Quien decida por el CUERPO
    y no por el CODIGO informara presencia donde hay ausencia.
    """
    p = snap["probe_http"]
    return (p["raw_githubusercontent_existing"] == 200
            and p["raw_githubusercontent_invented"] == 404
            and p["github_com_html"] == 403
            and p["reject_body_bytes"] > 0)


def veredicto(snap: dict) -> dict:
    rows = snap["licence_fixtures"]
    con_norm = [r for r in rows if r["norm_bytes_published"]]
    rep_crudo = sum(reproduce_crudo(r) for r in rows)
    rep_norm = sum(reproduce_norm(r) for r in con_norm)
    clases = clases_de_concesion(snap)
    tasa = tasa_artefacto(snap)
    return {
        "ficheros": len(rows),
        "celdas_norm_publicadas": len(con_norm),
        "reproduce_crudo": rep_crudo,
        "reproduce_norm": rep_norm,
        "norm_es_del_normalizador_versionado": rep_norm >= UMBRAL_NORM_REPRODUCE,
        "longitud_sin_concesion": [r["slug"] for r in rows
                                   if longitud_coincide_pero_concesion_no(r)],
        "celdas_incoherentes": [r["slug"] for r in rows
                                if celdas_internamente_incoherentes(r)],
        "clases_de_concesion": clases,
        "clase_mayor": max(len(v) for v in clases.values()),
        "tasa_artefacto_pct": round(tasa, 1),
        "artefacto_por_debajo_del_suelo": tasa < SUELO_ARTEFACTO_PCT,
        "artefacto_alcanza_el_previo": tasa >= PREVIO_ARTEFACTO_PCT,
        "instrumento_discrimina": instrumento_discrimina(snap),
    }


def main() -> int:
    snap = load()
    v = veredicto(snap)
    print("=== Puerta `p1107` — `norm` frente a CRUDO ===")
    print(f"  ficheros medidos                : {v['ficheros']}")
    print(f"  celdas `norm` publicadas        : {v['celdas_norm_publicadas']}")
    print(f"  reproducen en CRUDO             : {v['reproduce_crudo']} / {v['ficheros']}")
    print(f"  reproducen en NORM              : {v['reproduce_norm']} / {v['celdas_norm_publicadas']}"
          f"   (umbral declarado: >= {UMBRAL_NORM_REPRODUCE})")
    print(f"  => `norm` sale del normalizador versionado: "
          f"{'SI' if v['norm_es_del_normalizador_versionado'] else 'NO'}")
    print(f"  longitud coincide y concesion NO: {v['longitud_sin_concesion'] or '—'}")
    print(f"  celdas internamente incoherentes: {v['celdas_incoherentes'] or '—'}")
    print(f"  clases de concesion (`grant_id`): {len(v['clases_de_concesion'])}"
          f"  — mayor agrupa {v['clase_mayor']} ficheros")
    for gid, slugs in sorted(v["clases_de_concesion"].items(), key=lambda kv: -len(kv[1])):
        print(f"      {gid}  {slugs}")
    print(f"  eje ARTEFACTO                   : {v['tasa_artefacto_pct']} %"
          f"  (suelo {SUELO_ARTEFACTO_PCT} %, previo {PREVIO_ARTEFACTO_PCT} %)")
    print(f"  instrumento discrimina          : {'SI' if v['instrumento_discrimina'] else 'NO'}")
    ok = (v["reproduce_crudo"] == v["ficheros"]
          and not v["norm_es_del_normalizador_versionado"]
          and v["instrumento_discrimina"])
    print("=== " + ("CONSISTENTE con lo publicado en el pase 69" if ok
                    else "INCONSISTENTE — revisar antes de citar") + " ===")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
