"""p1098 — asertos de la puerta. Se ejecuta:  python3 -I test_gate.py rows.jsonl"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate
from adjudicacion import ADJUDICACION

ROJOS = []
VERDES = []

def ok(nombre, cond, detalle=""):
    (VERDES if cond else ROJOS).append(nombre)
    print(("  [ok]   " if cond else "  [ROJO] ") + nombre + ("  " + detalle if detalle else ""))

def main(path):
    filas = [json.loads(l) for l in open(path, encoding="utf-8")]
    slugs = {f["slug"] for f in filas}
    print("== A. Integridad de la ENTRADA")
    ok("A1 hay filas", len(filas) > 0, "n=%d" % len(filas))
    ok("A2 las 4 clases presentes", {f["clase"] for f in filas} == {"A","B","C","D"})
    ok("A3 los 14 tokens presentes", len({f["token"] for f in filas}) == 14,
       "n=%d" % len({f["token"] for f in filas}))

    print("== B. La adjudicacion no tiene entradas MUERTAS (fallo permisivo)")
    # Una entrada adjudicada cuyo slug no esta en el censo no hace NADA y no se
    # nota: es exactamente el fallo permisivo que esta KB persigue.
    muertas = sorted(s for s in ADJUDICACION if s not in slugs)
    ok("B1 cero entradas adjudicadas muertas", not muertas,
       "muertas=%d: %s" % (len(muertas), muertas[:8]))

    print("== C. Coherencia de clasificar()")
    for f in filas:
        codigo, reut, via = gate.clasificar(f, ADJUDICACION)
        assert codigo in gate.EDUCATIVOS or codigo in gate.CONTAMINACION, (f["slug"], codigo)
        assert not (reut and codigo not in gate.REUTILIZABLES_POSIBLES)
    ok("C1 todo codigo es educativo XOR contaminacion", True)
    ok("C2 ninguna reutilizable con codigo no reutilizable", True)
    sin_adj = [f for f in filas if f["slug"] not in ADJUDICACION]
    ok("C3 el defecto NUNCA concede reutilizable",
       all(not gate.clasificar(f, ADJUDICACION)[1] for f in sin_adj),
       "sin adjudicar=%d" % len(sin_adj))

    print("== D. NOASSERTION no tiene signo (62-L4 de technology)")
    ok("D1 NOASSERTION no cuenta como licenciado",
       not gate.licenciado("NOASSERTION") and not gate.permisiva("NOASSERTION"))
    ok("D2 copyleft SI es licenciado pero NO permisivo",
       gate.licenciado("GPL-3.0") and not gate.permisiva("GPL-3.0"))
    ok("D3 NONE no es licenciado", not gate.licenciado("NONE"))

    print("== E. ASIMETRIA DE CANAL — la prueba del eje de PLEGADO")
    can = gate.asimetria_de_canal(filas)
    b = can["B"]
    ok("E1 clase B NUNCA alcanza por SLUG (la dieresis no cabe en un nombre de repo)",
       b["SLUG"] == 0 and b["AMBOS"] == 0,
       "B: SLUG=%d AMBOS=%d DESC=%d" % (b["SLUG"], b["AMBOS"], b["DESC"]))
    c = can["C"]
    ok("E2 clase C SI alcanza por SLUG", c["SLUG"] + c["AMBOS"] > 0,
       "C: SLUG=%d AMBOS=%d DESC=%d" % (c["SLUG"], c["AMBOS"], c["DESC"]))

    print("== F. canal() es correcto sobre casos fabricados")
    ok("F1 canal AMBOS", gate.canal("schueler", "x/schueler-app", "ein schueler tool") == "AMBOS")
    ok("F2 canal SLUG", gate.canal("schueler", "x/schueler-app", "ein tool") == "SLUG")
    ok("F3 canal DESC", gate.canal("schueler", "x/app", "ein schueler tool") == "DESC")
    ok("F4 canal NINGUNO", gate.canal("schueler", "x/app", "ein tool") == "NINGUNO")
    ok("F5 canal ignora mayusculas", gate.canal("schueler", "x/Schueler", "") == "SLUG")

    print("== G. Resumen por clase")
    res = gate.resumen_por_clase(filas, ADJUDICACION)
    for cl in ["B","A","C","D"]:
        d = res[cl]
        print("   %s filas=%-4d educ=%-4d cont=%-4d (%4.1f%%) reut=%-4d reut+lic=%-3d reut+permisiva=%-3d"
              % (cl, d["filas"], d["educativas"], d["contaminadas"], d["pct_contaminacion"],
                 d["reutilizables"], d["reutilizables_licenciadas"], d["reutilizables_permisivas"]))
    ok("G1 educativas+contaminadas == filas, por clase",
       all(res[c]["educativas"] + res[c]["contaminadas"] == res[c]["filas"] for c in res))
    ok("G2 reut+lic <= reut, por clase",
       all(res[c]["reutilizables_licenciadas"] <= res[c]["reutilizables"] for c in res))
    ok("G3 reut+permisiva <= reut+lic, por clase",
       all(res[c]["reutilizables_permisivas"] <= res[c]["reutilizables_licenciadas"] for c in res))

    print("== H. Las 17 filas re-derivadas (G1097-1 / G1097-3). Casos CONSERVADOS")
    import importlib.util
    h17 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "snapshot17.p1098.json")
    if os.path.exists(h17):
        d17 = json.load(open(h17, encoding="utf-8"))
        F = d17["filas"]
        ok("H1 las 17 filas estan y ninguna cayo", len(F) == 17, "n=%d" % len(F))
        ok("H2 obligacion 79: toda fila guarda su inventario COMPLETO",
           all(isinstance(f.get("hosts"), list) for f in F))
        ok("H3 el inventario completo es MAYOR que los decisivos del snapshot heredado",
           sum(f["n_hosts_unicos"] for f in F) > sum(f["n_decisivos_snapshot"] for f in F),
           "unicos=%d vs snapshot=%d" % (sum(f["n_hosts_unicos"] for f in F),
                                         sum(f["n_decisivos_snapshot"] for f in F)))
        # D-propio-1 CONSERVADO: un identificador con punto NO es un host
        import extractor_hosts as E
        ok("H4 D-propio-1 conservado: urllib.parse / args.mode / vitest.mjs NO son hosts",
           not any(E.tld_plausible(x) for x in
                   ["urllib.parse", "args.mode", "self.root", "vitest.mjs",
                    "hatchling.build", "fundamental.xlsx"]),
           "y shields.io SI lo es: %s" % E.tld_plausible("shields.io"))
        ok("H5 tld_plausible acepta ccTLD de 2 letras y gTLD declarado",
           E.tld_plausible("unlam.edu.ar") and E.tld_plausible("bncc.dev")
           and not E.tld_plausible("urllib.request"))
        # 57-L1 reproducida sobre el PROPIO p1095
        g95 = importlib.util.spec_from_file_location(
            "g95x", "/tmp/education-kb/compose/code/p1095-portability-vs-hostcount/gate.py")
        m95 = importlib.util.module_from_spec(g95); g95.loader.exec_module(m95)
        ok("H6 57-L1: retirar 918 de 1040 literales NO puede mover el veredicto",
           m95.axis_is_threshold_not_count(1040, 122) is True)
        from collections import Counter
        c = Counter(f["p1095_rederivado"] for f in F)
        ok("H7 classify_portability SATURA en CAMPUS_WIRED bajo inventario completo",
           c.most_common(1)[0][0] == "CAMPUS_WIRED" and c.most_common(1)[0][1] >= 15,
           "mayoritaria=%s %d/17" % (c.most_common(1)[0][0], c.most_common(1)[0][1]))
        # G1097-3: la precedencia, por ESCRITO y con efecto medido
        g96 = importlib.util.spec_from_file_location(
            "g96x", "/tmp/education-kb/compose/code/p1096-controller-axis/gate.py")
        m96 = importlib.util.module_from_spec(g96); g96.loader.exec_module(m96)
        ok("H8 G1097-3: autoridad_publica GANA a autor_del_repo",
           m96.clasificar(["api.bncc.dev", "downloadbncc.mec.gov.br"], 2) == "NATIONAL_ENDPOINT")
        ok("H9 G1097-3: y con SOLO el host del autor sale AUTHOR_API",
           m96.clasificar(["api.bncc.dev"], 1) == "AUTHOR_API")
        gb = [f for f in F if "grafo-bncc" in f["slug"]]
        ok("H10 el snapshot heredado OMITIA el host estatal que decide la fila",
           bool(gb) and "downloadbncc.mec.gov.br" in gb[0]["decisivos_mios"]
           and "downloadbncc.mec.gov.br" not in gb[0]["decisivos_snapshot"])
    else:
        ok("H1 snapshot17 presente", False, "falta snapshot17.p1098.json")

    print("\n== MARCADOR: %d verdes, %d ROJOS" % (len(VERDES), len(ROJOS)))
    if ROJOS:
        print("   ROJOS: " + ", ".join(ROJOS))
    return 1 if ROJOS else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "rows.jsonl"))
