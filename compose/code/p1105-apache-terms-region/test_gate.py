"""Puerta de `p1105` — region de terminos. Se ESCRIBE y se EJECUTA."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (  # noqa: E402
    terms_region, terms_fingerprint, is_canonical_apache,
    has_end_marker, has_appendix, added_text_bytes, normalise,
    CANONICAL_TERMS_SHA12, CANONICAL_TERMS_LEN,
)

_HERE = os.path.dirname(os.path.abspath(__file__))
LIC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(_HERE, "fixtures")
GREEN, RED = [], []
NEG = 0

def check(name, got, want, negative=False):
    global NEG
    if negative: NEG += 1
    (GREEN if got == want else RED).append(name if got == want else f"{name}: got {got!r} want {want!r}")

def load(f):
    return open(os.path.join(LIC, f), encoding="utf-8", errors="replace").read()

# ---------------------------------------------- normalizador (reproducido)
check("N1 quita-copyright", normalise("Copyright (c) 2025 X\nhola"), "hola")
check("N2 quita-vacias", normalise("a\n\n\nb"), "a\nb")
check("N3 modern-http", normalise("http://x"), "https://x")
check("N4 NEG no-quita-texto", normalise("grant text"), "grant text", negative=True)
check("N5 NEG vacio", normalise(""), "", negative=True)

# ---------------------------------------------- recorte de region
t_end = "x\n" + "TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION\nBODY\nEND OF TERMS AND CONDITIONS\ntail"
seg, mode = terms_region(t_end)
check("R1 modo-end-marker", mode, "end-marker")
check("R2 no-arrastra-cola", "tail" in seg, False)
t_sep = "TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION\nBODY\n   *   *   *\nextra"
seg, mode = terms_region(t_sep)
check("R3 modo-fallback", mode, "fallback-sep")
check("R4 no-arrastra-extra", "extra" in seg, False)
seg, mode = terms_region("TERMS AND CONDITIONS FOR USE, REPRODUCTION, AND DISTRIBUTION\nBODY")
check("R5 modo-eof", mode, "eof")
# CONTROLES NEGATIVOS
seg, mode = terms_region("un fichero cualquiera")
check("R6 NEG sin-region", mode, "no-start", negative=True)
check("R7 NEG sin-region-devuelve-None", seg, None, negative=True)
seg, mode = terms_region("")
check("R8 NEG vacio", mode, "no-start", negative=True)

# ---------------------------------------------- marcadores
check("M1 END-presente", has_end_marker("... END OF TERMS AND CONDITIONS ..."), True)
check("M2 NEG END-ausente", has_end_marker("nada"), False, negative=True)
check("M3 APPENDIX-presente", has_appendix("APPENDIX: How to apply the Apache License"), True)
check("M4 NEG APPENDIX-ausente", has_appendix("nada"), False, negative=True)

# ---------------------------------------------- los TRES ficheros reales
snap = {}
if LIC and os.path.isdir(LIC):
    canon = load("canon_stmt.LICENSE")
    olat = load("openolat.LICENSE")
    dv = load("dataverse.LICENSE.md")

    lc, hc, mc = terms_fingerprint(canon)
    lo, ho, mo = terms_fingerprint(olat)
    ld, hd, md = terms_fingerprint(dv)

    # La afirmacion central del pase: UNA sola clase de CONCESION.
    check("F1 canonico-es-canonico", hc, CANONICAL_TERMS_SHA12)
    check("F2 openolat-concesion-canonica", ho, CANONICAL_TERMS_SHA12)
    check("F3 dataverse-concesion-canonica", hd, CANONICAL_TERMS_SHA12)
    check("F4 longitud-estable", (lc, lo, ld), (CANONICAL_TERMS_LEN,)*3)

    # El modo de hallazgo NO es el mismo, y ese es el hallazgo.
    check("F5 canonico-por-marcador", mc, "end-marker")
    check("F6 openolat-POR-FALLBACK", mo, "fallback-sep")
    check("F7 dataverse-por-marcador", md, "end-marker")

    # 🔴 El defecto del mundo
    check("F8 openolat-SIN-linea-de-cierre", has_end_marker(olat), False)
    check("F9 dataverse-CON-linea-de-cierre", has_end_marker(dv), True)

    # El apendice: AUSENTE en los dos cortos, PRESENTE en el canonico
    check("F10 canonico-con-apendice", has_appendix(canon), True)
    check("F11 openolat-sin-apendice", has_appendix(olat), False)
    check("F12 dataverse-sin-apendice", has_appendix(dv), False)

    # Bytes crudos: reproducen los fixtures PUBLICADOS por esta KB
    check("F13 openolat-bytes-fixture", len(olat.encode()), 10982)
    check("F14 dataverse-bytes-fixture", len(dv.encode()), 10889)
    check("F15 canon-bytes-fixture", len(canon.encode()), 11352)

    # CONTROL NEGATIVO sobre material real: un fichero NO-Apache no debe
    # salir canonico. Se fabrica mutando una palabra del cuerpo.
    mutated = canon.replace("perpetual", "revocable", 1)
    okm, _ = is_canonical_apache(mutated)
    check("F16 NEG apache-mutado-NO-canonico", okm, False, negative=True)
    check("F17 NEG mutacion-si-cambio-algo", mutated != canon, True, negative=True)

    ho_head, ho_tail = added_text_bytes(olat)
    hd_head, hd_tail = added_text_bytes(dv)
    snap = {
        "canonical_terms_sha12": CANONICAL_TERMS_SHA12,
        "canonical_terms_len": CANONICAL_TERMS_LEN,
        "files": {
            "canon_stmt(vladimir-aubrecht/StatementParser)": {
                "raw_bytes": len(canon.encode()), "terms_sha12": hc, "mode": mc,
                "appendix": has_appendix(canon), "end_marker": has_end_marker(canon)},
            "OpenOLAT/OpenOLAT": {
                "raw_bytes": len(olat.encode()), "terms_sha12": ho, "mode": mo,
                "appendix": has_appendix(olat), "end_marker": has_end_marker(olat),
                "added_head_bytes": ho_head, "added_tail_bytes": ho_tail},
            "IQSS/dataverse": {
                "raw_bytes": len(dv.encode()), "terms_sha12": hd, "mode": md,
                "appendix": has_appendix(dv), "end_marker": has_end_marker(dv),
                "added_head_bytes": hd_head, "added_tail_bytes": hd_tail},
        },
        "whole_file_classes": 3,
        "terms_region_classes": 1,
        "verdict_67_P4": "REFUTADA: el fichero entero da 3 clases; la hipotesis del apendice es FALSA",
        "verdict_grant": "los TRES conceden Apache-2.0 canonico, verificado en la region §1-§9",
    }

if __name__ == "__main__":
    print(f"VERDES: {len(GREEN)}")
    print(f"ROJOS:  {len(RED)}")
    print(f"CONTROLES NEGATIVOS: {NEG}")
    for r in RED: print("  🔴", r)
    print("TOTAL:", len(GREEN) + len(RED))
    if snap:
        snap["asserts"] = {"green": len(GREEN), "red": len(RED),
                           "negative_controls": NEG, "total": len(GREEN)+len(RED)}
        json.dump(snap, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "snapshot.json"), "w"),
                  indent=1, ensure_ascii=False, sort_keys=True)
        print("snapshot.json escrito")
    sys.exit(1 if RED else 0)
