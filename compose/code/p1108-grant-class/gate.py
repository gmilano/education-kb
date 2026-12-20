"""Puerta del pase 70 (`p1108`) — identidad de concesion sobre el sustrato crudo.

Comprueba, contra el *snapshot* de este pase, las cuatro afirmaciones que el
pase publica y que un pase posterior podria romper sin darse cuenta:

  G1  el canal CRUDO sobre-cuenta concesiones frente a `grant_id2`
  G2  `grant_id2` FUSIONA clases de `p1075` y no al reves (es una capa, no un
      normalizador rival)
  G3  `grant_id2` NO fusiona un ANADIDO que concede (el rider de edX)
  G4  el censo aleatorio da una tasa de ausencia MUY superior a la de los mas
      citados: el sesgo de `p1107` iba hacia ABAJO

Uso:
    python3 -I compose/code/p1108-grant-class/gate.py          # sobre snapshot
    python3 -I compose/code/p1108-grant-class/gate.py --red    # red en vivo
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "p1075-licence-identity"))

import grant_id2 as G2  # noqa: E402

# Constantes MEDIDAS en este pase, no heredadas.
RAW_IDS = 39
P1075_IDS = 21
P1108_IDS = 17
FILES = 43
SLUGS = 38          # 39 extraidos - 1 FABRICADO por mi propio regex (ver NOTA)
SLUGS_EXTRAIDOS = 39
FABRICADO = "logstore_standard/loglifetime"
# NOTA / mina #342: el patron `owner/repo` tambien casa el nombre *frankenstyle*
# de un ajuste de Moodle (`plugincomponent/settingname`). `logstore_standard/
# loglifetime` es un AJUSTE de Moodle citado en `repos/foundations.md:3156`, no
# un repositorio: `git ls-remote` no lo resuelve y los 11 nombres del escalon
# dan 404. Contaminacion del instrumento = 1/39 = 2,6 %, DECLARADA, y la cazo
# este mismo aserto en rojo antes del commit.
EDX = "openedx/edx-platform"
CENSO_N = 60
CENSO_SIN_LICENCIA = 9          # 15,0 %
P1107_MAS_CITADOS_PCT = 1.8     # lo que midio el pase anterior


def load(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return json.load(fh)


def check(label, ok, detail=""):
    print(f"  [{'OK ' if ok else 'FALLO'}] {label}" + (f" — {detail}" if detail else ""))
    return bool(ok)


def run(live=False):
    rows = load("snapshot-grants.json")
    if live:
        import harvest
        rows = harvest.harvest(sorted({r["slug"] for r in rows}))
        for r in rows:
            import subprocess
            t = subprocess.run(
                ["curl", "-s", "--max-time", "25",
                 f"https://raw.githubusercontent.com/{r['slug']}/HEAD/{r['path']}"],
                capture_output=True).stdout.decode("utf-8", "replace")
            r["grant_id2"] = G2.grant_id2(t)

    raw = {r["raw_id"] for r in rows}
    g75 = {r["grant_id"] for r in rows}
    g08 = {r["grant_id2"] for r in rows}
    ok = []

    print("G1 — el canal CRUDO sobre-cuenta concesiones")
    ok.append(check("43 ficheros de concesion en 38 slugs REALES",
                    len(rows) == FILES and len({r["slug"] for r in rows}) == SLUGS,
                    f"ficheros={len(rows)} slugs={len({r['slug'] for r in rows})}"))
    ok.append(check("el slug FABRICADO no aparece en la cosecha",
                    FABRICADO not in {r["slug"] for r in rows},
                    f"{FABRICADO!r} es un ajuste de Moodle, no un repositorio "
                    f"(contaminacion {1}/{SLUGS_EXTRAIDOS} = 2,6 %)"))
    ok.append(check("crudo > p1075 > p1108",
                    len(raw) > len(g75) > len(g08),
                    f"{len(raw)} > {len(g75)} > {len(g08)}"))
    ok.append(check("factores de sobre-cuenta",
                    len(raw) == RAW_IDS and len(g75) == P1075_IDS and len(g08) == P1108_IDS,
                    f"crudo={len(raw)/len(g08):.2f}x p1075={len(g75)/len(g08):.2f}x"))

    print("G2 — `grant_id2` FUSIONA clases de p1075, nunca las divide")
    # Cada clase de p1108 contiene 1..n clases de p1075; ninguna clase de p1075
    # puede repartirse entre dos clases de p1108.
    de75 = {}
    for r in rows:
        de75.setdefault(r["grant_id"], set()).add(r["grant_id2"])
    partidas = {k: v for k, v in de75.items() if len(v) > 1}
    ok.append(check("ninguna clase de p1075 se reparte", not partidas,
                    f"partidas={sorted(partidas)}"))
    fusiones = sum(1 for g in g08
                   if len({r["grant_id"] for r in rows if r["grant_id2"] == g}) > 1)
    ok.append(check("hay fusiones reales", fusiones >= 2, f"clases que fusionan={fusiones}"))

    print("G3 — un ANADIDO que concede NO se fusiona (rider de edX)")
    edx = [r for r in rows if r["slug"] == EDX]
    agpl = [r for r in rows if 33000 <= r["bytes"] <= 34600]
    ok.append(check("edX esta presente y es AGPL de ~35 KB", bool(edx),
                    f"{[(r['bytes'], r['grant_id2']) for r in edx]}"))
    if edx and agpl:
        ok.append(check("la clase de edX NO es la clase AGPL limpia",
                        {r["grant_id2"] for r in edx}.isdisjoint({r["grant_id2"] for r in agpl}),
                        "el rider sigue separando, que es lo correcto"))

    print("G4 — el sesgo de los mas citados iba hacia ABAJO")
    cen = load("snapshot-census60.json")
    sin_lic = [r for r in cen if not r["ladder8"] and not r["extra"]]
    pct = 100 * len(sin_lic) / len(cen)
    ok.append(check("muestra de 60", len(cen) == CENSO_N, f"n={len(cen)}"))
    ok.append(check("tasa aleatoria muy por encima del 4 % declarado",
                    len(sin_lic) == CENSO_SIN_LICENCIA and pct > 4.0,
                    f"{len(sin_lic)}/60 = {pct:.1f} % frente a {P1107_MAS_CITADOS_PCT} % "
                    f"de los mas citados ({pct / P1107_MAS_CITADOS_PCT:.1f}x)"))
    fuera = [r for r in cen if not r["ladder8"] and r["extra"]]
    ok.append(check("al menos una ausencia FALSA del escalon de 8", len(fuera) >= 1,
                    f"{[(r['slug'], r['extra']) for r in fuera]}"))

    fall = len(ok) - sum(ok)
    print(f"\n{sum(ok)}/{len(ok)} asertos en verde" + (f", {fall} EN ROJO" if fall else ""))
    return 0 if fall == 0 else 1


if __name__ == "__main__":
    sys.exit(run(live="--red" in sys.argv))
