"""Asertos de la puerta `p1097`. Se ESCRIBEN y se EJECUTAN.

Los asertos en ROJO se conservan en el fichero: cazar un fallo es el valor de la puerta,
y borrar el caso que lo cazó destruye la prueba (lección de `60-F2` en `technology`).
"""
import json, sys, os
# `python3 -I` no antepone el directorio del script a sys.path: se antepone a mano
# para que la puerta sea ejecutable en modo aislado.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (
    es_perfil, es_spam_plantilla, clasificar, licenciado, resumen_por_clase,
    NOMBRE_PROPIO, PERFIL, HOMOGRAFO, SPAM_PLANTILLA, PLATAFORMA, AGENTE, DATOS,
    ESCUELA_UNICA, EDUCATIVO, REUTILIZABLE,
)
from adjudicacion import ADJUDICACION

FALLOS = []

def check(nombre, cond, detalle=""):
    estado = "VERDE" if cond else "ROJO"
    if not cond:
        FALLOS.append(nombre)
    print(f"  [{estado}] {nombre}" + (f" — {detalle}" if detalle else ""))
    return cond

def cargar(path):
    return [json.loads(l) for l in open(path, encoding="utf-8")]


def main(path):
    filas = cargar(path)
    print(f"\n=== A. Integridad de la entrada ({len(filas)} filas) ===")
    check("A1 once tokens exactamente", len({f["token"] for f in filas}) == 11,
          f"tokens={len({f['token'] for f in filas})}")
    check("A2 tres clases exactamente", {f["clase"] for f in filas} == {"B", "A", "C"})
    check("A3 ninguna fila sin slug", all("/" in f["slug"] for f in filas))

    print("\n=== B. La adjudicación no contiene slugs fantasma ===")
    # Este aserto existe porque los nombres se leyeron de una tabla TRUNCADA en pantalla:
    # un slug mal copiado se comporta como «no adjudicado» y FALLA SILENCIOSO Y RESTRICTIVO.
    presentes = {f["slug"] for f in filas}
    fantasma = sorted(set(ADJUDICACION) - presentes)
    check("B1 cero slugs adjudicados inexistentes", not fantasma,
          f"{len(fantasma)} fantasma: {fantasma[:6]}")

    print("\n=== C. Reglas deterministas ===")
    check("C1 perfil usuario/usuario", es_perfil("Diksha85/Diksha85", ""))
    check("C2 perfil usuario/usuario.github.io", es_perfil("swayam5342/swayam5342.github.io", ""))
    check("C3 no-perfil cuando difieren", not es_perfil("microsoft/Shiksha-Copilot", ""))
    check("C4 perfil por descripcion de config", es_perfil("a/b", "Config files for my GitHub profile."))
    check("C5 spam plantilla con arroba", es_spam_plantilla("नमस्ते, मैं एक छात्र हूं, आईडी @MaatoufiM10"))
    check("C6 no-spam sin arroba", not es_spam_plantilla("छात्र डेटाबेस एवं परीक्षा प्रबंधन प्रणाली"))

    print("\n=== D. Licencia: NOASSERTION NO cuenta como concesión (y se abre aparte) ===")
    check("D1 MIT licenciado", licenciado({"lic": "MIT"}))
    check("D2 NONE no licenciado", not licenciado({"lic": "NONE"}))
    check("D3 NOASSERTION no licenciado por API", not licenciado({"lic": "NOASSERTION"}),
          "62-L4: no es senal de riesgo, es senal de ABRELO — se verifica por bytes")
    check("D4 Unlicense SI es concesion", licenciado({"lic": "Unlicense"}))

    print("\n=== D-bis. Presencia de fichero != concesión (defecto CAZADO este pase) ===")
    from gate import concede_por_bytes
    check("Db1 sin fichero no concede", not concede_por_bytes("", 0)[0])
    check("Db2 LICENSE de 0 bytes NO concede",
          concede_por_bytes("LICENSE", 0) == (False, "FICHERO_VACIO"),
          "me-anurag/Deep-Learning-NPTEL: el nombre existe y la concesion no")
    check("Db3 CC BY-NC-ND NO es reutilizable por Globant",
          concede_por_bytes("LICENSE.md", 398, 'rel="license" href="http://creativecommons.org/licenses/by-nc-nd/4.0/"')[1]
          in ("NO_COMERCIAL", "SIN_DERIVADAS"),
          "ada-nai/nptel-PMLTF")
    check("Db4 Unlicense SI concede",
          concede_por_bytes("LICENSE", 1225, "This is free and unencumbered software released into the public domain")
          == (True, "CONCEDE"), "TheTechnicalServer: NOASSERTION por API, dominio publico por bytes")
    check("Db5 MIT normal SI concede",
          concede_por_bytes("LICENSE", 1141, "MIT License Copyright (c) Microsoft Corporation")[0])

    print("\n=== E. La presunción de nombre de pila falla RESTRICTIVO ===")
    f_diksha = {"slug": "zzz/algo-diksha", "desc": "una cosa", "token": "diksha", "clase": "A"}
    cod, via = clasificar(f_diksha, ADJUDICACION)
    check("E1 token nombre-de-pila sin adjudicar => contaminacion", cod == NOMBRE_PROPIO,
          f"cod={cod} via={via}")
    f_otro = {"slug": "zzz/algo-udise", "desc": "una cosa", "token": "udise", "clase": "A"}
    cod2, _ = clasificar(f_otro, ADJUDICACION)
    check("E2 token no-nombre sin adjudicar => educativo NO reutilizable",
          cod2 == ESCUELA_UNICA and cod2 in EDUCATIVO and cod2 not in REUTILIZABLE, f"cod={cod2}")
    check("E3 la adjudicacion MANDA sobre la presuncion",
          clasificar({"slug": "DIKSHA-NCTE/NDEAR-DIKSHA-Community", "desc": "", "token": "diksha",
                      "clase": "A"}, ADJUDICACION)[0] == PLATAFORMA)

    print("\n=== F. El resumen es coherente consigo mismo ===")
    res = resumen_por_clase(filas, ADJUDICACION)
    for cls, r in res.items():
        check(f"F1[{cls}] educativas+contaminadas == filas",
              r["educativas"] + r["contaminadas"] == r["filas"],
              f"{r['educativas']}+{r['contaminadas']}=={r['filas']}")
        check(f"F2[{cls}] reutilizables <= educativas", r["reutilizables"] <= r["educativas"],
              f"{r['reutilizables']}<={r['educativas']}")
        check(f"F3[{cls}] licenciadas <= reutilizables",
              r["reutilizables_licenciadas"] <= r["reutilizables"],
              f"{r['reutilizables_licenciadas']}<={r['reutilizables']}")
        check(f"F4[{cls}] la lista de slugs cuadra con el recuento",
              len(r["slugs_reut_lic"]) == r["reutilizables_licenciadas"])

    print("\n=== G. El veredicto del sobre `59-P1a` se calcula UNA sola vez ===")
    b, a, c = res["B"]["reutilizables_licenciadas"], res["A"]["reutilizables_licenciadas"], res["C"]["reutilizables_licenciadas"]
    print(f"  B={b}  A={a}  C={c}")
    check("G1 ninguna clase negativa", min(b, a, c) >= 0)
    check("G2 el total no excede las filas", b + a + c <= len(filas))

    print(f"\n=== RESULTADO: {len(FALLOS)} ROJOS ===")
    if FALLOS:
        print("  ROJOS:", FALLOS)
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 1 if FALLOS else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
