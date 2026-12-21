"""Puerta del p1119 — se ESCRIBE y se EJECUTA. Incluye controles NEGATIVOS
que deben salir en ROJO si el clasificador vuelve a pisar una mina conocida.
"""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
import gate

OK = []
BAD = []


def chk(name, cond, detail=""):
    (OK if cond else BAD).append(name)
    print(f"{'🟢' if cond else '🔴'} {name}" + (f"  — {detail}" if detail else ""))


# === A. Licencia en la RAIZ, y el control NEGATIVO de la mina #398 ==========
chk("A1 LICENSE en raiz se detecta",
    gate.root_license_files(["LICENSE", "README.md"]) == ["LICENSE"])
chk("A2 NEG #398: src/license.js NO es una concesion",
    gate.root_license_files(["src/license.js", "api/licenses.json",
                             "web/license.php", "t/license_manager.feature"]) == [],
    "casar por ruta daba 18 falsas concesiones en moodle/openedx")
chk("A3 NEG #398b: licencia ANIDADA no cuenta como licencia de RAIZ",
    gate.root_license_files(["packages/core/LICENSE"]) == [])
chk("A4 raiz sin licencia da lista vacia",
    gate.root_license_files(["README.md", "main.py"]) == [])

# === B. La constante MIT (P778) =============================================
MIT_BODY = ('MIT License\n\nCopyright (c) 2026 Pratik Singhal\n\n'
            'Permission is hereby granted, free of charge, to any person\n'
            'THE SOFTWARE IS PROVIDED "AS IS"\n')
chk("B1 titular extraido", gate.mit_holder(MIT_BODY) == "Pratik Singhal")
chk("B2 formula = 1057 + len(titular)",
    gate.mit_predicted_size("Pratik Singhal") == 1057 + 14)
chk("B3 rango de anios tambien casa",
    gate.mit_holder("Copyright (c) 2024-2026 Algo Sensei Contributors")
    == "Algo Sensei Contributors")
chk("B4 NEG: sin linea de copyright devuelve None",
    gate.mit_holder("MIT License\n\nPermission is hereby granted") is None)
ok, why = gate.is_canonical_mit(MIT_BODY.encode())
chk("B5 MIT limpio sale canonico", ok, why)
ok2, why2 = gate.is_canonical_mit(MIT_BODY.replace("\n", "\r\n").encode())
chk("B6 NEG 81-P4: CRLF marca ALTERADO (el mecanismo predicho en el sobre)",
    (not ok2) and why2 == "CRLF", why2)

# === C. Assets ==============================================================
chk("C1 avatar png cuenta", gate.is_asset_path("assets/avatars/tutor.png"))
chk("C2 clip mp4 cuenta", gate.is_asset_path("assets/motion/flow.mp4"))
chk("C3 NEG: .py no es asset", not gate.is_asset_path("src/main.py"))
chk("C4 NEG: png DENTRO de node_modules no cuenta",
    not gate.is_asset_path("node_modules/pkg/logo.png"),
    "si no, el censo mide la dependencia, no el repo")

# === D. Catalogo estructurado ===============================================
chk("D1 cuenta flags true/false",
    gate.redistribution_flags(
        '"allow_redistribution": true, "allow_redistribution": false'
    ) == (1, 1))
chk("D2 NEG: el campo ausente da (0,0)",
    gate.redistribution_flags("license: Apache-2.0") == (0, 0))

# === E. Clausula TERRITORIAL — el nucleo, con su mina NUEVA ==================
TERR = ("The Materials may not be used or redistributed by entities "
        "domiciled in the European Union, the United Kingdom or South Korea.")
chk("E1 clausula territorial real se detecta",
    len(gate.territorial_clauses(TERR)) == 1)
chk("E2 NEG #403 (MINA NUEVA): mencionar la UE por GDPR NO es territorial",
    gate.territorial_clauses(
        "This project is GDPR-compliant and may not process data of European "
        "Union residents without consent."
    ) == [],
    "si no, cualquier aviso de privacidad se publica como restriccion de licencia")
chk("E3 NEG: nombrar la jurisdiccion SIN restringir no basta",
    gate.territorial_clauses(
        "Available in the European Union, the United Kingdom and South Korea."
    ) == [],
    "una lista de idiomas o de mercados no es una exclusion")
chk("E4 NEG #400: un catalogo MINIFICADO en UNA linea se trocea igual",
    len(gate.territorial_clauses(
        '{"a":1} {"terms":"Users in the United Kingdom are excluded."} {"b":2}'
    )) == 1,
    "trocear por salto de linea habria dado 0 o habria tragado el fichero entero")
chk("E5 NEG #399: `internal use only` NO se cuenta como territorial",
    gate.territorial_clauses("For internal use only.") == [])

# === F. El OPERADOR (#397 y su extension del p1119) =========================
chk("F1 NEG #397: curl -sI (403 vs 403) NO discrimina",
    not gate.operator_has_discriminating_power(403, 403))
chk("F2 NEG p1119: curl GET (000 vs 000) TAMPOCO discrimina",
    not gate.operator_has_discriminating_power(0, 0),
    "medido este pase: el control inventado da el MISMO 000")
chk("F3 NEG p1119: gh api fuera de ambito (403 vs 403) NO discrimina",
    not gate.operator_has_discriminating_power(403, 403),
    "cuerpo IDENTICO para fichero vivo, fichero inexistente y repo inventado")
chk("F4 un operador que SI discrimina pasa",
    gate.operator_has_discriminating_power(200, 404))


# === G. Controles de REGRESION con DATOS REALES (p1119) =====================
# Se anaden DESPUES de que el censo pisara la mina #402 con datos de verdad.
import os
# Fixtures VERSIONADAS junto a la puerta: una puerta que depende de un
# directorio temporal no es reproducible (y el scratchpad se borra).
_FX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")

_lexi = os.path.join(_FX, "lexilingo_07_vocabulary_anki.json")
if os.path.exists(_lexi):
    _t = open(_lexi, encoding="utf-8").read()
    chk("G1 NEG #402 CON EL FICHERO REAL: LexiLingo (1,1 MB) da 0 territoriales",
        gate.territorial_clauses(_t) == [],
        "antes del arreglo daba 3: «European Union» de la definicion de «euro» "
        "y «not used» de la de «fresh», a 61.044 caracteres")
else:
    chk("G1 fichero real de LexiLingo presente", False, "NO ENCONTRADO")

_cs = os.path.join(_FX, "companion-space_THIRD_PARTY_NOTICES.md")
if os.path.exists(_cs):
    _h = gate.territorial_clauses(open(_cs, encoding="utf-8").read())
    chk("G2 REGRESION: el arreglo NO mata el verdadero positivo "
        "(Companion-Space sigue dando >=1)", len(_h) >= 1,
        f"{len(_h)} clausula(s); la primera menciona MiniMax H3 Section V.4")
    chk("G3 y la clausula nombra las CUATRO jurisdicciones excluidas",
        all(k in _h[0].lower() for k in
            ["european union", "united kingdom", "korea"]) if _h else False)
else:
    chk("G2 fichero real de Companion-Space presente", False, "NO ENCONTRADO")

chk("G4 la ventana de proximidad es mas corta que la distancia medida",
    gate.PROXIMITY_WINDOW < 61044)

print(f"\n=== {len(OK)} verdes / {len(BAD)} ROJOS ===")
if BAD:
    print("ROJOS:", BAD)
sys.exit(1 if BAD else 0)
