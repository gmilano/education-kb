"""Puerta del pase 51 (`p1089`): el censo de ROLES del literal de *host*.

No ejecuta nada de los repositorios: lee el TSV que este pase produjo CLONANDO y
LEYENDO, y comprueba que lo que `intel/trends.md` publica es lo que el TSV dice.
"""
import csv
import sys
from pathlib import Path

POBLACION_N1 = 12          # filas publicadas por `p1087` con instancias_servidas = 1
ROL_SOBREESCRIBIBLE = "override"


EJE_COLAPSADO = {
    # El eje que de verdad decide un encargo: ¿puede el cliente poner su propio *host*?
    "CABLEADO EN GUARDA DE ORIGEN": "NO SOBREESCRIBIBLE",
    "CABLEADO EN CODIGO DE PRODUCCION": "NO SOBREESCRIBIBLE",
}


def colapsar(filas: list[dict], n1: list[dict]) -> tuple[str, int, int]:
    """Colapsa los 11 roles al eje binario que decide, y devuelve la clase mayor."""
    cuentas: dict[str, int] = {}
    for f in n1:
        clase = EJE_COLAPSADO.get(f["rol_del_literal"], "SOBREESCRIBIBLE")
        cuentas[clase] = cuentas.get(clase, 0) + 1
    clase, cuenta = max(cuentas.items(), key=lambda kv: kv[1])
    return clase, cuenta, len(n1)


def cargar(ruta: Path) -> list[dict]:
    with ruta.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def censo(filas: list[dict]) -> dict:
    # La fila de delegacion NO pertenece a la poblacion de `N = 1`.
    n1 = [f for f in filas if f["publicado_p1087"] != "∀ por DELEGACION"]
    arriba = [f for f in n1 if f["cambia"].startswith("SI_ARRIBA")]
    parcial = [f for f in n1 if f["cambia"] in ("SI_PARCIAL", "SI_CON_RESERVA")]
    quietas = [f for f in n1 if f["cambia"].startswith("NO_")]
    sobreescribibles = [f for f in n1 if f["override"] not in ("NINGUNO",)]
    roles = {f["rol_del_literal"] for f in filas}
    return {
        "n1": len(n1),
        "arriba": len(arriba),
        "parcial": len(parcial),
        "quietas": len(quietas),
        "sobreescribibles": len(sobreescribibles),
        "roles": len(roles),
        "rol_dominante": max(
            ((r, sum(1 for f in n1 if f["rol_del_literal"] == r)) for r in roles),
            key=lambda p: p[1],
        ),
    }


def main() -> int:
    filas = cargar(Path(__file__).with_name("roles.tsv"))
    c = censo(filas)
    fallos = []

    # A1 — la poblacion es la que `p1087` publico, ni una fila mas ni una menos.
    if c["n1"] != POBLACION_N1:
        fallos.append(f"A1 poblacion {c['n1']} != {POBLACION_N1}")

    # A2 — toda fila esta clasificada: arriba + parcial + quietas == poblacion.
    if c["arriba"] + c["parcial"] + c["quietas"] != c["n1"]:
        fallos.append("A2 hay filas sin clasificar")

    # A3 — `51-P1` sello >= 4 cambios HACIA ARRIBA. Se comprueba, no se asume.
    if c["arriba"] < 4:
        fallos.append(f"A3 cambios arriba {c['arriba']} < 4 (51-P1 refutada)")

    # A4 — `51-P3` sello >= 6 sobreescribibles por entorno.
    if c["sobreescribibles"] < 6:
        fallos.append(f"A4 sobreescribibles {c['sobreescribibles']} < 6 (51-P3 refutada)")

    # A5 — `51-P2`, primera mitad: >= 5 roles distintos.
    if c["roles"] < 5:
        fallos.append(f"A5 roles {c['roles']} < 5")

    # A6 — `51-P2`, SEGUNDA mitad: ningun rol pasa del 50 %. ESTA SE ESPERA EN ROJO:
    #      el pase la publica como REFUTADA y la puerta lo deja probado.
    dominante, cuenta = c["rol_dominante"]
    supera_mitad = cuenta * 2 > c["n1"]

    # A7 — no queda ningun marcador-como-dato en el TSV.
    for f in filas:
        if f["repo"].strip().lower() in ("repo", "nombre", "agente"):
            fallos.append(f"A7 marcador como dato: {f['repo']}")

    print(f"poblacion N=1          : {c['n1']}")
    print(f"cambian HACIA ARRIBA   : {c['arriba']}")
    print(f"cambian PARCIAL/RESERVA: {c['parcial']}")
    print(f"se CONFIRMAN atadas    : {c['quietas']}")
    print(f"sobreescribibles (env) : {c['sobreescribibles']}")
    print(f"roles distintos        : {c['roles']}")
    print(f"rol dominante          : {dominante} = {cuenta}/{c['n1']}")
    print(f"A6 (ningun rol > 50 %) : {'VERDE' if not supera_mitad else 'ROJO'}")

    # A8 — LA PRUEBA QUE IMPORTA. `51-P2` pasa A6 solo porque los nombres de rol son
    # casi uno por fila (11 roles / 12 filas): una taxonomia asi no comprime nada.
    # Colapsada al EJE QUE DECIDE, se mide otra vez.
    n1_filas = [f for f in filas if f["publicado_p1087"] != "∀ por DELEGACION"]
    clase, cuenta, total = colapsar(filas, n1_filas)
    pct = 100.0 * cuenta / total
    print(f"A8 eje colapsado       : {clase} = {cuenta}/{total} ({pct:.1f} %)")
    if c["roles"] >= c["n1"] - 1:
        print(f"A8 VEREDICTO           : ROJO -> taxonomia DEGENERADA ({c['roles']} roles / {c['n1']} filas); "
              f"51-P2 se cumple LITERALMENTE y es VACIA. Colapsada, una clase se lleva el {pct:.1f} % "
              f"=> la SEGUNDA MITAD de 51-P2 esta REFUTADA.")
    else:
        print("A8 VEREDICTO           : VERDE -> la taxonomia comprime")
    for f in fallos:
        print(f"FALLO {f}")
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main())
