#!/usr/bin/env python3
"""Puerta del pase 72 (`p1110`) — PROCEDENCIA de un digest frente a su FUNCION y su AMBITO.

Qué prueba, y por qué cada aserto existe:

  A — Los 43 digests heredados del sustrato de `p1108` reproducen bajo `sha256(raw)`.
      El falsador de `72-P1` era `>=3` filas que reprodujeran `gitblob_sha1` y NO `sha256`.
  B — `c1806a92d806` (G1109-1) SI reproduce: es `md5_12` sobre el NORMALIZADOR de `p1077`
      (borrar lineas `^\\s*[Cc]opyright`, colapsar espacio) cuya longitud es 34.041 B.
  C — El MISMO texto normalizado bajo `sha256` NO da `c1806a92d806`. Sin este aserto, A y B
      podrian cumplirse por casualidad: C es lo que prueba que la FUNCION es discriminante.
  D — Clasificador que falla PERMISIVO: una fila cuyo `raw_id` coincide con `gitblob` y no con
      `sha256` DEBE salir clasificada `gitblob`. Es el caso que `71-L1` encontro en prosa y el
      que `p1109` cazo en rojo en su propia primera correccion: se CONSERVA.
  E — Vocabulario de region cerrado y frontmatter conforme en los ficheros tocados.
  F — Puerta de tablas: ninguna fila de CABECERA publicada como DATO.

⚠️ `python3 -I` no pone el directorio del script en `sys.path`: se inserta a mano (nominacion p1109).
⚠️ Mina `#346`: los ficheros de esta KB se leen UNA vez y se CACHEAN. `agents/trending.md` pasa de
   97.000 lineas y releerlo por iteracion hace que la puerta no termine.
"""
import os, sys, re, json, hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

KB = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
REGIONES = {"North America", "EMEA", "APAC", "LATAM", "Global"}
TOCADOS = ["agents/top.md", "agents/trending.md", "repos/foundations.md", "repos/trending.md",
           "verticals/solutions.md", "intel/market.md", "intel/trends.md", "compose/patterns.md"]

_cache = {}
def lineas(rel):
    """Lee y CACHEA. Mina #346: releer por iteracion no termina."""
    if rel not in _cache:
        with open(os.path.join(KB, rel), encoding="utf-8") as fh:
            _cache[rel] = fh.read().splitlines()
    return _cache[rel]


def normalizar_p1077(raw: bytes) -> bytes:
    """Normalizador HEREDADO de `p1077`, reimplementado tal como su README lo describe:
    borrar lineas `^\\s*[Cc]opyright`, colapsar todo el espacio en blanco."""
    txt = raw.decode("utf-8", "replace")
    keep = [l for l in txt.splitlines() if not re.match(r"^\s*[Cc]opyright", l)]
    return re.sub(r"\s+", " ", " ".join(keep)).strip().encode("utf-8")


def clasificar(raw_id: str, sha256_12: str, gitblob_12: str, sin_nl_12: str) -> str:
    """Devuelve el NOMBRE de la funcion que reproduce `raw_id`, o 'NINGUNA'.

    🔴 El orden importa y es deliberado: se comprueba `sha256` primero porque es lo que la
    columna DECLARABA, pero NO se devuelve 'sha256' por defecto. Un clasificador que
    devolviera 'sha256' cuando nada casa fallaria PERMISIVO, que es el modo de fallo que
    `technology` 62 y `p1109` pagaron en carne propia."""
    if raw_id == sha256_12:  return "sha256"
    if raw_id == gitblob_12: return "gitblob"
    if raw_id == sin_nl_12:  return "sha256_sin_nl"
    return "NINGUNA"


def cargar_harvest(path):
    filas = []
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            p = ln.rstrip("\n").split("\t")
            if len(p) >= 10 and p[4] == "OK":
                filas.append(dict(slug=p[0], path=p[1], bytes_pub=int(p[2]), raw_id=p[3],
                                  rama=p[5], bytes_hoy=int(p[6]), sha256_12=p[7],
                                  gitblob_12=p[8], sin_nl_12=p[9]))
            elif len(p) >= 5:
                filas.append(dict(slug=p[0], path=p[1], raw_id=p[3], estado="MISSING"))
    return filas


def filas_cabecera_como_dato():
    """Obligacion 57: una fila `| Nombre | Repo | Licencia |` compilada como entidad.
    Se buscan filas de datos cuyas celdas sean TODAS palabras de cabecera."""
    cab = {"nombre", "repo", "licencia", "name", "license", "repository", "descripcion",
           "description", "agente", "agent", "plataforma", "platform", "region", "fuente"}
    malas = []
    for rel in TOCADOS:
        for i, l in enumerate(lineas(rel), 1):
            if not l.startswith("|"):
                continue
            celdas = [c.strip().strip("`*").lower() for c in l.strip().strip("|").split("|")]
            celdas = [c for c in celdas if c]
            if len(celdas) >= 3 and all(c in cab for c in celdas):
                malas.append((rel, i, l[:70]))
    return malas


def frontmatter(rel):
    ls = lineas(rel)
    if not ls or ls[0].strip() != "---":
        return None
    fm = {}
    for l in ls[1:12]:
        if l.strip() == "---":
            break
        if ":" in l:
            k, v = l.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def main():
    aqui = os.path.dirname(os.path.abspath(__file__))
    filas = cargar_harvest(os.path.join(aqui, "harvest.tsv"))
    snap = json.load(open(os.path.join(aqui, "snapshot.json"), encoding="utf-8"))
    fallos = []

    def ok(nombre, cond, detalle=""):
        print(("  🟢 " if cond else "  🔴 ") + nombre + ("" if cond else f"  <- {detalle}"))
        if not cond:
            fallos.append(nombre)

    print("== A — los 43 digests heredados, por FUNCION ==")
    vivas = [f for f in filas if f.get("estado") != "MISSING"]
    cuenta = {"sha256": 0, "gitblob": 0, "sha256_sin_nl": 0, "NINGUNA": 0}
    for f in vivas:
        cuenta[clasificar(f["raw_id"], f["sha256_12"], f["gitblob_12"], f["sin_nl_12"])] += 1
    print(f"     reparto medido: {cuenta}")
    ok("A1 las 43 filas del sustrato respondieron 200", len(vivas) == 43, f"vivas={len(vivas)}")
    ok("A2 cero digests resultan ser gitblob (falsador de 72-P1 era >=3)",
       cuenta.get("gitblob", 0) == 0, f"gitblob={cuenta.get('gitblob',0)}")
    ok("A3 cero digests sin funcion que los reproduzca",
       cuenta.get("NINGUNA", 0) == 0, f"NINGUNA={cuenta.get('NINGUNA',0)}")
    ok("A4 el reparto coincide con el snapshot sellado",
       cuenta == snap["reparto_por_funcion"], f"{cuenta} != {snap['reparto_por_funcion']}")

    print("== B/C — G1109-1: funcion Y ambito del digest `c1806a92d806` ==")
    for slug, ruta in snap["gpl3_reproducido"]["slugs"]:
        fx = os.path.join(aqui, "fixtures", slug.replace("/", "__") + ".txt")
        raw = open(fx, "rb").read()
        norm = normalizar_p1077(raw)
        md5_12 = hashlib.md5(norm).hexdigest()[:12]
        sha_12 = hashlib.sha256(norm).hexdigest()[:12]
        ok(f"B {slug}: crudo 35.147 -> normalizado 34.041",
           len(raw) == 35147 and len(norm) == 34041, f"crudo={len(raw)} norm={len(norm)}")
        ok(f"B {slug}: md5_12(normalizado) == c1806a92d806",
           md5_12 == "c1806a92d806", f"md5={md5_12}")
        ok(f"C {slug}: sha256_12(normalizado) != c1806a92d806 (la funcion discrimina)",
           sha_12 != "c1806a92d806", f"sha256={sha_12}")

    print("== D — el clasificador NO falla permisivo ==")
    ok("D1 una fila gitblob se clasifica gitblob, no sha256",
       clasificar("bbbbbbbbbbbb", "aaaaaaaaaaaa", "bbbbbbbbbbbb", "cccccccccccc") == "gitblob")
    ok("D2 una fila que no casa con nada sale NINGUNA, no sha256",
       clasificar("zzzzzzzzzzzz", "aaaaaaaaaaaa", "bbbbbbbbbbbb", "cccccccccccc") == "NINGUNA")

    print("== E — frontmatter y vocabulario de region ==")
    for rel in TOCADOS:
        fm = frontmatter(rel)
        ok(f"E {rel}: frontmatter con industry/region/updated",
           bool(fm) and fm.get("industry") == "education"
           and fm.get("region") in REGIONES and re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm.get("updated", "")),
           str(fm))
    mal = set()
    for l in lineas("intel/market.md"):
        m = re.match(r"^### ([A-Za-z ]+)$", l.strip())
        if m and m.group(1).strip() in {"Latam", "LatAm", "Europe", "Brazil", "Asia"}:
            mal.add(m.group(1).strip())
    ok("E9 ninguna variante de region fuera del vocabulario cerrado", not mal, str(mal))

    print("== F — obligacion 57: cabecera como dato ==")
    malas = filas_cabecera_como_dato()
    ok("F1 ninguna fila de cabecera publicada como dato", not malas,
       "; ".join(f"{a}:{b}" for a, b, _ in malas[:4]))

    print("== G — los trending PREPONEN (los pases BAJAN) ==")
    for rel in ("agents/trending.md", "repos/trending.md"):
        ps = [int(m.group(1)) for l in lineas(rel)
              if l.startswith("## ") for m in [re.search(r"p(\d{3,4})", l)] if m][:4]
        ok(f"G {rel}: los 4 primeros pases bajan {ps}", ps == sorted(ps, reverse=True) and len(ps) >= 2, str(ps))

    print()
    if fallos:
        print(f"🔴 PUERTA EN ROJO — {len(fallos)} aserto(s): " + "; ".join(fallos))
        return 1
    print("🟢 PUERTA VERDE — todos los asertos pasan")
    return 0


if __name__ == "__main__":
    sys.exit(main())
