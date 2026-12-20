"""Cosecha concesiones por `raw.githubusercontent.com` y las clasifica con el
normalizador VERSIONADO de `p1075`.

OPERADOR DECLARADO: escalon COMPLETO de 8 nombres de `P733`, probado ENTERO
(no se corta en el primer 200) porque un repositorio puede servir varias
concesiones -- que es justo lo que `70-P2` predice.
Se decide por el CODIGO HTTP, nunca por el cuerpo (`P733`: el cuerpo de
rechazo 404 mide 14 B y es *truthy*).
"""
import hashlib
import json
import pathlib
import subprocess
import sys

sys.path.insert(0, "compose/code/p1075-licence-identity")
import licence_identity as L  # noqa: E402

LADDER = [
    "LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING",
    "COPYING.txt", "LICENCE", "license.txt", "docs/License.txt",
]
EXTRA = ["NOTICE", "NOTICE.TXT", "LICENSE-MIT", "LICENSE-APACHE", "COPYING.lib"]


def fetch(slug: str, path: str, ref: str = "HEAD"):
    url = f"https://raw.githubusercontent.com/{slug}/{ref}/{path}"
    out = subprocess.run(
        ["curl", "-s", "--max-time", "25", "-w", "\n%{http_code}", url],
        capture_output=True,
    )
    body = out.stdout
    idx = body.rfind(b"\n")
    code = body[idx + 1:].decode("ascii", "replace").strip()
    return code, body[:idx] if idx >= 0 else b""


def harvest(slugs, ladder=None):
    ladder = ladder or (LADDER + EXTRA)
    rows = []
    for slug in slugs:
        for path in ladder:
            code, data = fetch(slug, path)
            if code != "200":
                continue
            text = data.decode("utf-8", errors="replace")
            rows.append({
                "slug": slug, "path": path, "bytes": len(data),
                "raw_id": L.raw_id(data),
                "grant_id": L.grant_id(text),
                "holder": L.holder(text),
                "rider": bool(L.rider(text)),
            })
    return rows


if __name__ == "__main__":
    slugs = [s.strip() for s in open(sys.argv[1]) if s.strip()]
    rows = harvest(slugs)
    pathlib.Path(sys.argv[2]).write_text(
        json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"ficheros_de_concesion={len(rows)} "
          f"raw_ids={len({r['raw_id'] for r in rows})} "
          f"grant_ids={len({r['grant_id'] for r in rows})}")
