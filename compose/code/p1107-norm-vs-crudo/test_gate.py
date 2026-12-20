"""Asertos de la puerta del pase 69 (`p1107`). `python3 -I test_gate.py`.

⚠️ `python3 -I` NO pone el directorio del *script* en `sys.path`: se inserta a mano.
"""
from __future__ import annotations
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import gate  # noqa: E402

FALLOS: list[str] = []


def ok(etiqueta: str, cond: bool) -> None:
    print(("  🟢 " if cond else "  🔴 ") + etiqueta)
    if not cond:
        FALLOS.append(etiqueta)


def main() -> int:
    snap = gate.load()
    v = gate.veredicto(snap)
    rows = {r["slug"]: r for r in snap["licence_fixtures"]}

    print("=== A. el canal CRUDO reproduce entero ===")
    ok("A1 · los 6 ficheros reproducen bytes crudos y digest crudo",
       v["reproduce_crudo"] == 6)
    ok("A2 · `numbas/Numbas` da la constante Apache SERVIDA `11.357`/`c71d239df917`",
       rows["numbas/Numbas"]["raw_bytes"] == 11357
       and rows["numbas/Numbas"]["raw_sha12"] == "c71d239df917")
    ok("A3 · el canon de apache.org mide UN byte mas que lo servido (`11.358`)",
       rows["apache.org/licenses"]["raw_bytes"]
       - rows["numbas/Numbas"]["raw_bytes"] == 1)

    print("=== B. la columna `norm` no reproduce, y el umbral estaba declarado ===")
    ok("B1 · CERO celdas `norm` reproducen con el normalizador versionado",
       v["reproduce_norm"] == 0)
    ok("B2 · queda por DEBAJO del umbral declarado (>= 5 habria refutado `69-P1`)",
       v["reproduce_norm"] < gate.UMBRAL_NORM_REPRODUCE)
    ok("B3 · el veredicto es NO: `norm` no sale de `p1075-licence-identity`",
       v["norm_es_del_normalizador_versionado"] is False)

    print("=== C. los dos modos de fallo que un recuento de bytes NO ve ===")
    ok("C1 · `openeducat` normaliza a la cifra publicada (`7.832`) y su HUELLA difiere",
       "openeducat/openeducat_erp" in v["longitud_sin_concesion"]
       and rows["openeducat/openeducat_erp"]["norm_bytes_p1075"] == 7832
       and rows["openeducat/openeducat_erp"]["grant_id_p1075"] != "77693175841d")
    ok("C2 · `OpenOLAT` publica DOS cifras `norm` distintas para un fichero INMUTABLE",
       "OpenOLAT/OpenOLAT" in v["celdas_incoherentes"])

    print("=== D. el normalizador versionado COLAPSA lo que la columna `norm` separaba ===")
    clase = v["clases_de_concesion"].get("4a5e494e44b9", [])
    ok("D1 · tres ficheros Apache con TRES tamanos crudos distintos -> UNA concesion",
       sorted(clase) == sorted(["vladimir-aubrecht/StatementParser",
                                "apache.org/licenses", "numbas/Numbas"]))
    ok("D2 · y sus bytes crudos son efectivamente los tres distintos",
       len({rows[s]["raw_bytes"] for s in clase}) == 3)
    ok("D3 · mientras la columna `norm` les daba cifras DISTINTAS (`9.008` vs `10.056`)",
       rows["vladimir-aubrecht/StatementParser"]["norm_bytes_published"]
       != rows["apache.org/licenses"]["norm_bytes_published"])

    print("=== E. el instrumento, y la mina del cuerpo de rechazo ===")
    ok("E1 · `raw` discrimina: `200` lo que existe, `404` el control inventado",
       v["instrumento_discrimina"])
    ok("E2 · el HTML de `github.com` da `403` y por tanto NO discrimina",
       snap["probe_http"]["github_com_html"] == 403)
    ok("E3 · el cuerpo de rechazo tiene LONGITUD NO NULA (es *truthy*): "
       "hay que decidir por el CODIGO",
       snap["probe_http"]["reject_body_bytes"] > 0)

    print("=== F. el eje ARTEFACTO contra los umbrales declarados ANTES ===")
    ok("F1 · la tasa cae por debajo del suelo del 4 % declarado",
       v["artefacto_por_debajo_del_suelo"])
    ok("F2 · y por tanto NO alcanza el 10,7 % de `p1106`",
       not v["artefacto_alcanza_el_previo"])
    ok("F3 · el censo leyo >= 50 ficheros de licencia, como pedia la nominacion",
       snap["artefacto_census"]["with_licence_file"] >= 50)
    ok("F4 · y publica los que NO tienen fichero en vez de omitirlos",
       len(snap["artefacto_census"]["without_licence_file"]) == 4)

    print()
    print(f"=== {17 - len(FALLOS)} / 17 asertos en verde ===")
    for f in FALLOS:
        print("  FALLO: " + f)
    return 1 if FALLOS else 0


if __name__ == "__main__":
    raise SystemExit(main())
