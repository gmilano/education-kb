"""Extrae tripletes (slug, bytes_crudos, sha256_12) de los ficheros vivos de esta KB.

OPERADOR DECLARADO (obligacion 75): ficheros = los 8 vivos, nunca el arbol entero.
El par se reconoce como `<cifra>`/`<12 hex>` o `<cifra>` / `<12 hex>`; el slug es el
ULTIMO `owner/repo` entre comillas invertidas que aparece a la IZQUIERDA en la misma
linea. Si no hay ninguno, el triplete se emite con slug None y se CUENTA como huerfano
en vez de descartarse en silencio.
"""
import re
import sys

LIVE = [
    "agents/top.md", "agents/trending.md",
    "repos/foundations.md", "repos/trending.md",
    "verticals/solutions.md",
    "intel/market.md", "intel/trends.md",
    "compose/patterns.md",
]

PAIR = re.compile(r"`(?P<bytes>[0-9][0-9.,]{2,})`\s*/\s*`(?P<dig>[0-9a-f]{12})`")
SLUG = re.compile(r"`(?P<slug>[A-Za-z0-9_.-]+/[A-Za-z0-9_.()-]+)`")


def extract(root="."):
    out = []
    for rel in LIVE:
        try:
            with open(f"{root}/{rel}", encoding="utf-8") as fh:
                lines = fh.readlines()
        except FileNotFoundError:
            continue
        for n, line in enumerate(lines, 1):
            for m in PAIR.finditer(line):
                left = line[: m.start()]
                slugs = SLUG.findall(left)
                side = "izq"
                if slugs:
                    slug = slugs[-1]
                else:
                    # fila de tabla: el slug puede estar a la DERECHA de la celda del par
                    rightm = SLUG.search(line[m.end():])
                    slug = rightm.group("slug") if rightm else None
                    side = "der" if slug else "ninguno"
                raw = m.group("bytes")
                # separador de millares de esta KB: punto. Coma = decimal anglosajon.
                digits = raw.replace(".", "").replace(",", "")
                out.append({
                    "file": rel, "line": n, "slug": slug,
                    "bytes_text": raw,
                    "bytes": int(digits) if digits.isdigit() else None,
                    "digest": m.group("dig"),
                    "side": side,
                })
    return out


if __name__ == "__main__":
    rows = extract(sys.argv[1] if len(sys.argv) > 1 else ".")
    digs = {r["digest"] for r in rows}
    orph = [r for r in rows if r["slug"] is None]
    slugs = {r["slug"] for r in rows if r["slug"]}
    print(f"pares={len(rows)} digests_distintos={len(digs)} slugs_distintos={len(slugs)} huerfanos={len(orph)}")
