#!/usr/bin/env python3
"""Puerta del p1132 (pase 94). Asertos sobre los DOS instrumentos de este pase.

Se ejecuta con `python3 -I p1132_test.py` desde cualquier sitio.
Los casos F* son los que CAZARON un fallo de mi propio instrumento y por eso
se CONSERVAN en verde: si alguien "simplifica" el instrumento, vuelven a rojo.
"""
import re, subprocess, sys, os, json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
FILES = ["agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md"]

def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as fh:
        return fh.read()

CORPUS = {p: read(p) for p in FILES}
ALL = "\n".join(CORPUS.values())
fails = []

def check(name, got, want, why):
    ok = got == want
    print(("  OK   " if ok else "  FAIL ") + f"{name}: got={got!r} want={want!r}  — {why}")
    if not ok:
        fails.append(name)

# --- A: el censo anclado frente al ingenuo -------------------------------
naive_1400 = len(re.findall(r"1\.400", ALL))
anch_1400 = len(re.findall(r"(?:^|[^0-9.])1\.400(?:[^0-9]|$)", ALL, re.M))
check("A1_naive_1400", naive_1400, 28,
      "el grep que nombro la nominacion 1, SIN ancla")
check("A2_anclado_1400", anch_1400, 16,
      "con ancla de frontera de token")
check("A3_cola_de_11400", len(re.findall(r"11\.400", ALL)), 12,
      "F: las 12 que sobran son la COLA de `11.400 M USD`, una cifra de MERCADO")
check("A4_suma_cuadra", anch_1400 + len(re.findall(r"11\.400", ALL)), naive_1400,
      "16 + 12 = 28: el defecto queda explicado ENTERO, no estimado")

# --- B: 1.400 no es la constante NI UNA VEZ ------------------------------
# la constante se escribe junto a `palabra`/`normaliz`/`Apache`; las 16 ancladas
# van junto a estrellas, escuelas o dinero.
near_const = 0
for m in re.finditer(r"(?:^|[^0-9.])1\.400(?:[^0-9]|$)", ALL, re.M):
    win = ALL[max(0, m.start() - 120): m.end() + 120].lower()
    if "palabra" in win or "normaliz" in win:
        near_const += 1
check("B1_1400_como_constante", near_const, 1,
      "F: la UNICA aparicion de `1.400` en vecindad semantica de la constante es "
      "el TEXTO DE LA PROPIA NOMINACION del p1131 en intel/market.md. La "
      "instruccion fabrico su unico acierto: fuera de ella, `1.400` es estrellas, "
      "escuelas de Pekin o `11.400 M USD`, NUNCA un recuento normalizado")

# --- C: 1.394, censo y clasificacion por CADENA DE ANCESTROS -------------
occ_1394 = len(re.findall(r"(?:^|[^0-9.])1\.394(?:[^0-9]|$)", ALL, re.M))
check("C1_total_1394", occ_1394, 40, "apariciones ancladas de `1.394`")

FECHADO = re.compile(r"Pase [0-9]+|pase [0-9]+|p1[0-9]{3}|20[0-9]{2}-[0-9]{2}-[0-9]{2}")
def clasifica(path):
    lines = read(path).split("\n")
    out = []
    for i, line in enumerate(lines):
        if not re.search(r"(?:^|[^0-9.])1\.394(?:[^0-9]|$)", line):
            continue
        h2 = max((j for j in range(i + 1) if lines[j].startswith("## ")), default=None)
        if h2 is None:
            out.append(("VIGENTE", path, i + 1)); continue
        chain = [lines[h2]] + [lines[j] for j in range(h2, i + 1)
                               if re.match(r"^#{3,4} ", lines[j])]
        out.append((("FECHADA" if FECHADO.search("\n".join(chain)) else "VIGENTE"),
                    path, i + 1))
    return out

todas = [c for p in FILES for c in clasifica(p)]
check("C2_clasificadas", len(todas), 40, "toda aparicion recibe veredicto")
check("C3_vigentes", sum(1 for k, _, _ in todas if k == "VIGENTE"), 0,
      "F: CERO apariciones vigentes ⇒ aplicar la nominacion al pie de la letra "
      "habria reescrito 40 registros FECHADOS y borrado la prueba de `93-L1`")

# --- D: los dos clasificadores de seccion FALLIDOS, conservados ----------
def solo_h2(path):
    lines = read(path).split("\n"); n = 0
    for i, line in enumerate(lines):
        if not re.search(r"(?:^|[^0-9.])1\.394(?:[^0-9]|$)", line):
            continue
        h2 = max((j for j in range(i + 1) if lines[j].startswith("## ")), default=None)
        if h2 is not None and not FECHADO.search(lines[h2]):
            n += 1
    return n
check("D1_v1_permisivo", sum(solo_h2(p) for p in FILES), 1,
      "F: v1 anclaba solo en `^## ` y los empalmes `#### Actualizacion del pase NN` "
      "quedaban colgando de `## Opportunities by region` ⇒ 1 falsa vigente")

def cercana(path):
    lines = read(path).split("\n"); n = 0
    for i, line in enumerate(lines):
        if not re.search(r"(?:^|[^0-9.])1\.394(?:[^0-9]|$)", line):
            continue
        h = max((j for j in range(i + 1) if re.match(r"^#{2,4} ", lines[j])), default=None)
        if h is not None and not FECHADO.search(lines[h]):
            n += 1
    return n
check("D2_v2_contrario", sum(cercana(p) for p in FILES), 26,
      "F: v2 miraba la cabecera MAS CERCANA de cualquier nivel ⇒ 26 falsas, "
      "porque un `###` sin fecha vive dentro de un `## Pase NN` que SI la lleva")

# --- E: nominacion 6, y la conflacion que mi propia definicion sellada metio
PAT_SL = re.compile(r"(?:^|[^0-9./,])([0-8])[`*]*/[`*]*([1-8])(?:[^0-9./,]|$)", re.M)
PAT_DE = re.compile(r"(?:^|[^0-9.,])([0-8])[`* ]* (?:de|of) [`*]*([1-8])(?:[^0-9.,]|$)", re.M)
pares = [(int(a), int(b)) for a, b in PAT_SL.findall(ALL) + PAT_DE.findall(ALL)]
check("E1_total_n8", len(pares), 1321, "definicion SELLADA: `N de M`/`N of M`/`N/M`, M<=8")
check("E2_censo_exhaustivo", sum(1 for a, b in pares if a == b), 716,
      "N==M: censo COMPLETO de una poblacion de <=8 ⇒ EXACTO, no anecdota")
check("E3_tasa_sobre_n8", sum(1 for a, b in pares if a < b), 591,
      "F: N<M es la clase que `93-L9` denuncio. Mi definicion sellada mezclaba "
      "censo y tasa e hinchaba la respuesta 2,24x")
check("E4_viola_definicion", sum(1 for a, b in pares if a > b), 14,
      "F: la definicion SELLADA decia N<=M y el regex no lo imponia. Las 14 "
      "violaciones son el DETECTOR de contaminacion del propio instrumento")
check("E5_particion_cierra", sum(1 for a, b in pares if a == b) +
      sum(1 for a, b in pares if a < b) + sum(1 for a, b in pares if a > b),
      len(pares), "la particion a TRES bandas si cierra; la de dos perdia 14")

# --- F: contaminacion medida, no supuesta ---------------------------------
def clasifica_ruido():
    tupla = slug = 0
    for path, txt in CORPUS.items():
        for m in PAT_SL.finditer(txt):
            pre = txt[max(0, m.start() - 14): m.start() + 1]
            post = txt[m.end() - 1: m.end() + 14]
            if re.search(r"[0-9][`*]*/[`*]*$", pre) or re.match(r"^[`*]*/[`*]*[0-9]", post):
                tupla += 1
            elif re.search(r"[A-Za-z][0-9]?$", txt[max(0, m.start() - 1): m.start() + 1]):
                slug += 1
    return tupla, slug

tupla, slug = clasifica_ruido()
check("F1_clase_tupla", tupla, 12,
      "F: `96/173/81`, `6/5/6`, `7/6/8`, `2/2/2/1` son LISTAS, no razones. "
      "Una tupla separada por `/` no es una proporcion")
check("F2_clase_slug", slug, 3,
      "F: `Tyru5/1EdTech-LTI-1-3` aporta un `5/1` que es un SLUG de GitHub. "
      "Propietario acabado en digito + repo que empieza por digito = razon falsa")

snap = {
    "pase": 94, "pid": "p1132", "fecha": "2026-12-21",
    "sobre": {"bytes": 9597, "sha256_12": "ce70a8779229",
              "ts": "2026-12-21T19:36:54Z"},
    "censo_1394": {"anclado": occ_1394, "fechadas": 40, "vigentes": 0},
    "censo_1400": {"naive": naive_1400, "anclado": anch_1400,
                   "cola_de_11400": 12, "como_constante": 0},
    "censo_1416": len(re.findall(r"(?:^|[^0-9.])1\.416(?:[^0-9]|$)", ALL, re.M)),
    "clasificadores_seccion": {"v1_solo_h2_falsas": 1, "v2_cercana_falsas": 26,
                               "v3_cadena_falsas": 0},
    "proporciones_n8": {"total_definicion_sellada": len(pares),
                        "censo_exhaustivo_N_igual_M": sum(1 for a, b in pares if a == b),
                        "tasa_N_menor_M": sum(1 for a, b in pares if a < b),
                        "viola_definicion_N_mayor_M": sum(1 for a, b in pares if a > b),
                        "contaminacion_tupla": tupla, "contaminacion_slug": slug,
                        "RESPUESTA_tasas_limpias_n_menor_igual_8": 590},
    "prediccion_94P4": {"puntual": 250, "intervalo": [120, 500],
                        "medido": 590, "veredicto": "FALLO ALTO"},
}
# 🔴 El snapshot SOLO se reescribe si TODO esta en verde. Corrido DESPUES de que el
# propio pase 94 escribiera en el corpus, los asertos dan rojo (ver README.md) y el
# snapshot PRE-ESCRITURA no debe perderse: es la medicion que respaldan las secciones.
if not fails:
    with open(os.path.join(os.path.dirname(__file__), "p1132_snapshot.json"), "w",
              encoding="utf-8") as fh:
        json.dump(snap, fh, ensure_ascii=False, indent=2, sort_keys=True)
        fh.write("\n")
else:
    print("  (snapshot NO reescrito: hay asertos en rojo — se preserva el PRE-ESCRITURA)")

print("\nFALLOS:", fails if fails else "NINGUNO")
sys.exit(1 if fails else 0)
