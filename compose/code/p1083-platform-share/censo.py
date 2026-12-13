#!/usr/bin/env python3
"""p1083 — proxy de CUOTA DE PLATAFORMA medible desde un instrumento alcanzable.

Cierra G1081-6/G1082-6 por PROXY, con el denominador DECLARADO, despues de que
las cuatro fuentes primarias que la propia laguna nombra resultaran
irresolubles en la politica de red de esta sesion.

NO ejecuta codigo de terceros. Solo consulta la API de busqueda de GitHub.
"""
import json, subprocess, time, sys

PAUSA = 2.4  # medido por la flota: ~2,3 s entre llamadas a search/*


def gh(ruta, *pares):
    cmd = ["gh", "api", "-X", "GET", ruta]
    for p in pares:
        cmd += ["-f", p]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"gh fallo en {ruta} {pares}: {r.stderr[:200]}")
    return json.loads(r.stdout)


def contar(consulta):
    """Devuelve (total_count, [items]) para una consulta de repositorios."""
    d = gh("search/repositories", f"q={consulta}", "per_page=100", "sort=stars",
           "order=desc")
    time.sleep(PAUSA)
    return d["total_count"], d.get("items", [])


def vive(full_name):
    """Liveness SIN --exit-code: rc=0 existe, rc=128 no existe.

    La leccion #86 de la flota: --exit-code da MUERTO a un repo que existe
    pero esta vacio, porque un repo sin push no tiene refs.
    """
    r = subprocess.run(["git", "ls-remote", f"https://github.com/{full_name}"],
                       capture_output=True, text=True, timeout=90)
    if r.returncode == 0:
        return ("VIVO" if r.stdout.strip() else "VIVO-VACIO")
    return "MUERTO"


# ---------------------------------------------------------------- plataformas
# La consulta de cada plataforma usa el token MAS RARO que la identifica.
# `precision_nota` declara por que el token es o no es fiable.
PLATAFORMAS = [
    ("Moodle",          "moodle",            "raro: acronimo propio"),
    ("Canvas LMS",      "canvas-lms",        "AMBIGUO solo: 'canvas' es termino grafico; uso el token compuesto"),
    ("Open edX",        "openedx",           "raro: compuesto propio"),
    ("Chamilo",         "chamilo",           "raro: nombre inventado"),
    ("ILIAS",           "ilias",             "AMBIGUO: nombre de persona y la Iliada"),
    ("OpenOLAT",        "openolat",          "raro: compuesto propio"),
    ("Sakai",           "sakai",             "AMBIGUO: apellido japones muy comun"),
    ("Gibbon",          "gibbonedu",         "AMBIGUO solo: 'gibbon' es un simio; uso el token compuesto"),
    ("Claroline",       "claroline",         "raro: nombre inventado"),
    ("RosarioSIS",      "rosariosis",        "raro: compuesto propio"),
    ("OpenEduCat",      "openeducat",        "raro: compuesto propio"),
    ("openSIS",         "opensis",           "raro-ish: compuesto propio"),
    ("Fedena",          "fedena",            "raro: nombre inventado"),
    ("Frappe LMS",      "frappe lms",        "compuesto: 'frappe' es el framework"),
    ("Google Classroom","google classroom",  "GRATIS-CERRADO: no tiene upstream abierto"),
]

# Controles negativos IMPRONUNCIABLES (sellados en el sobre p1083).
CONTROLES = [
    "chamilo quetzal obsidiana retencion",
    "ilias narval criptozoico instalaciones",
    "openolat pangolina cuota sil4",
]


def main():
    salida = {"plataformas": {}, "controles": {}}

    print("=== CONTROLES NEGATIVOS (deben dar 0) ===", flush=True)
    for c in CONTROLES:
        n, _ = contar(c)
        salida["controles"][c] = n
        print(f"  {n:>6}  {c}", flush=True)

    print("\n=== PROXY DE DESPLIEGUE POR PLATAFORMA ===", flush=True)
    print(f"{'plataforma':<18} {'repos':>7} {'en nombre':>10}  nota de precision", flush=True)
    for nombre, token, nota in PLATAFORMAS:
        total, items = contar(token)
        # 'in:name' = intencion de despliegue/derivado declarada en el NOMBRE
        en_nombre, items_n = contar(f"{token} in:name")
        # DEDUPLICAR POR NOMBRE ANTES DE CONTAR (ley de p1082/travel)
        vistos = {i["full_name"] for i in items_n}
        salida["plataformas"][nombre] = {
            "token": token,
            "total": total,
            "en_nombre": en_nombre,
            "en_nombre_unicos_pagina1": len(vistos),
            "nota_precision": nota,
            "top": [
                {
                    "full_name": i["full_name"],
                    "stars": i["stargazers_count"],
                    "license": (i.get("license") or {}).get("spdx_id"),
                    "desc": (i.get("description") or "")[:160],
                }
                for i in items_n[:12]
            ],
        }
        print(f"{nombre:<18} {total:>7} {en_nombre:>10}  {nota}", flush=True)

    with open("censo_p1083.json", "w") as f:
        json.dump(salida, f, indent=1, ensure_ascii=False)
    print("\nescrito censo_p1083.json", flush=True)


if __name__ == "__main__":
    main()
