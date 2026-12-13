#!/usr/bin/env python3
"""Aserciones del arnes de p1083. SIN RED: todo contra fixtures en memoria.

Prueba los umbrales POR LOS DOS LADOS y exige que las funciones LANCEN en vez
de devolver basura, como pide la convencion de esta KB.
"""
import re, sys

# ------------------------------------------------- piezas bajo prueba
def colapsa(b: bytes) -> bytes:
    return re.sub(rb"\s+", b" ", b).strip()

def sin_copyright(b: bytes) -> bytes:
    out = [l for l in b.split(b"\n")
           if not re.match(rb"\s*Copyright\s*(\(c\)|\xc2\xa9)?\s*\d", l, re.I)]
    return colapsa(b"\n".join(out))

def es_producto(repo, umbral=21):
    if not isinstance(repo, dict) or "stargazers_count" not in repo:
        raise LookupError("fila sin stargazers_count: no se adivina")
    lic = (repo.get("license") or {}).get("spdx_id")
    if lic in (None, "NOASSERTION", "NINGUNA"):
        return False
    if repo["stargazers_count"] < umbral:
        return False
    d = (repo.get("description") or "").lower()
    return not any(s in d for s in
                   ("very basic", "not finished", "mid term", "midterm",
                    "term project", "semester project", "assignment",
                    "tutorial", "practice", "learning project"))

def marcador_relleno(texto, tok):
    """Un marcador real es: (a) seguido de ':' o '(' en cualquier posicion,
    (b) una vineta que empieza por el token, o (c) una linea que es SOLO el
    token. Ser INICIAL DE LINEA no basta: 'TODO EL CUERPO DE LA CONCESION'
    empieza la linea y es espanol. Este fallo lo cazo este propio test."""
    if re.search(rf"\b{tok}\s*[:(]", texto):
        return True
    if re.search(rf"(?m)^[-*]\s+{tok}\b", texto):
        return True
    return bool(re.search(rf"(?m)^\s*{tok}\s*$", texto))

def tabla_sana(lineas):
    if len(lineas) < 3:
        return False
    if not re.match(r"^\|[\s:|-]+\|$", lineas[1].strip()):
        return False
    cab = lineas[0].strip().lower()
    return all(f.strip().lower() != cab for f in lineas[2:])

def mejor_instrumento(d):
    """Devuelve el token con mejor precision. LANZA si no hay ninguno medido."""
    medidos = {k: v for k, v in d.items() if v is not None}
    if not medidos:
        raise LookupError("ningun instrumento con precision medida")
    return max(medidos, key=medidos.get)

# ------------------------------------------------- aserciones
n = 0
def ok(cond, msg):
    global n
    n += 1
    if not cond:
        print(f"🔴 FALLO: {msg}")
        sys.exit(1)

MIT_A = b"MIT License\n\nCopyright (c) 2026 Alice\n\nPermission is hereby\ngranted, free of charge\n"
MIT_B = b"MIT License\n\nCopyright (c) 2025 Bob Smith\n\n   Permission is hereby granted,    free of charge\n"

# 1-4: la constante MIT colapsa entre duenos, y la clausula es load-bearing
ok(sin_copyright(MIT_A) == sin_copyright(MIT_B),
   "dos duenos deben colapsar al mismo texto sin copyright")
ok(colapsa(MIT_A) != colapsa(MIT_B),
   "con la linea de copyright NO deben coincidir (clausula load-bearing)")
ok(len(MIT_A) != len(MIT_B), "los tamanos crudos difieren (sangria/ajuste)")
ok(colapsa(b"a   \n\t b") == b"a b", "colapso de blancos")

# 5-6: el colapso mata el salto de linea que cego a p1082
cruza = b"Please also get an\n\"Alarm or alarm\" copyright header"
ok(b'an "Alarm' not in cruza, "sin colapsar, la frase que cruza es invisible")
ok(b'an "Alarm' in colapsa(cruza), "colapsada, la frase aparece")

# 7-12: el separador ejercicio/producto, UMBRAL POR LOS DOS LADOS
clon = {"stargazers_count": 20, "license": None,
        "description": "A very basic Google Classroom Clone"}
deber = {"stargazers_count": 1, "license": None, "description": "Mid term project"}
prod = {"stargazers_count": 349, "license": {"spdx_id": "MIT"},
        "description": "Canvas LMS MCP server"}
justo = {"stargazers_count": 21, "license": {"spdx_id": "MIT"}, "description": "x"}
casi = {"stargazers_count": 20, "license": {"spdx_id": "MIT"}, "description": "x"}
ok(es_producto(clon) is False, "un clon sin licencia no es producto")
ok(es_producto(deber) is False, "un 'Mid term project' no es producto")
ok(es_producto(prod) is True, "una pieza MIT con traccion si es producto")
ok(es_producto(justo) is True, "umbral 21 incluido (lado de dentro)")
ok(es_producto(casi) is False, "umbral 20 excluido (lado de fuera)")
ok(es_producto({"stargazers_count": 500, "license": {"spdx_id": "NOASSERTION"},
                "description": "x"}) is False, "NOASSERTION no es embarcable")

# 13: lanza en vez de devolver basura
try:
    es_producto({"license": None})
    ok(False, "deberia lanzar LookupError sin stargazers_count")
except LookupError:
    ok(True, "lanza LookupError")

# 14-18: el detector de relleno NO debe morder el espanol en MAYUSCULAS
ok(marcador_relleno("- TODO: medir esto", "TODO") is True, "vineta + TODO:")
ok(marcador_relleno("TODO(alguien) arreglar", "TODO") is True, "TODO(")
ok(marcador_relleno("TODO EL CUERPO DE LA CONCESION es identico", "TODO")
   is False, "espanol en MAYUSCULAS no es marcador")
ok(marcador_relleno("colapsar TODO el espacio en blanco", "TODO") is False,
   "TODO dentro de frase no es marcador")
ok(marcador_relleno("y TBD: queda", "TBD") is True, "TBD:")

# 19-22: cabecera como dato -> test ESTRUCTURAL, no lexico
ancha = ["| Nombre | Repo | Licencia | ★ | Señal |", "|---|---|---|---|---|",
         "| Moodle | moodle/moodle | GPL-3.0 | 7710 | x |"]
ok(tabla_sana(ancha) is True, "una cabecera ANCHA legitima debe pasar")
ok(tabla_sana(["| a | b |", "|---|---|"]) is False, "tabla sin datos falla")
ok(tabla_sana(["| a | b |", "| a | b |", "| a | b |"]) is False,
   "tabla sin separador falla")
ok(tabla_sana(["| A | B |", "|---|---|", "| a | b |"]) is False,
   "fila de datos identica a la cabecera falla")

# 23-25: mejor_instrumento LANZA en vez de devolver basura
ok(mejor_instrumento({"frase": 1.00, "numero": 0.17}) == "frase",
   "elige la mayor precision")
ok(mejor_instrumento({"a": None, "b": 0.5}) == "b", "ignora los no medidos")
try:
    mejor_instrumento({"a": None})
    ok(False, "deberia lanzar LookupError")
except LookupError:
    ok(True, "lanza LookupError sin precisiones")

# 26-28: liveness — el discriminador correcto es el CODIGO DE SALIDA
def veredicto(rc, salida):
    if rc == 0:
        return "VIVO" if salida.strip() else "VIVO-VACIO"
    return "MUERTO"
ok(veredicto(0, "abc123\trefs/heads/main") == "VIVO", "con refs: VIVO")
ok(veredicto(0, "") == "VIVO-VACIO", "sin refs pero rc=0: existe y esta vacio")
ok(veredicto(128, "") == "MUERTO", "rc=128: no existe")

print(f"🟢 {n} aserciones en verde, sin red")
