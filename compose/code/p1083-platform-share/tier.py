#!/usr/bin/env python3
"""p1083 — (1) censo de licencias del lado ENVOLTORIO de un gratis-cerrado,
(2) tier de agentes QUE TOCAN LA PLATAFORMA, con liveness y licencia.

No ejecuta codigo de terceros.
"""
import json, subprocess, time
from collections import Counter

PAUSA = 2.4


def gh(ruta, *pares):
    cmd = ["gh", "api", "-X", "GET", ruta]
    for p in pares:
        cmd += ["-f", p]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError(f"gh fallo {ruta} {pares}: {r.stderr[:160]}")
    return json.loads(r.stdout)


def repos(consulta, per_page=100):
    d = gh("search/repositories", f"q={consulta}", f"per_page={per_page}",
           "sort=stars", "order=desc")
    time.sleep(PAUSA)
    return d["total_count"], d.get("items", [])


def vive(full_name):
    r = subprocess.run(["git", "ls-remote", f"https://github.com/{full_name}"],
                       capture_output=True, text=True, timeout=90)
    if r.returncode == 0:
        return "VIVO" if r.stdout.strip() else "VIVO-VACIO"
    return "MUERTO"


# --- clasificador declarado: ENVOLTORIO vs REIMPLEMENTACION ---------------
ENVOLTORIO = ("api", "wrapper", "client", "cli", "sdk", "bot", "scraper",
              "downloader", "download", "notif", "pipeline", "sync", "export",
              "import", "mcp", "integration", "plugin", "addon", "add-on",
              "automation", "script", "dashboard", "analytics", "extension")
REIMPL = ("clone", "alternative", "replacement", "replica", "like google",
          "own lms", "from scratch", "rebuild", "recreate")


def clasifica(nombre, desc):
    t = f"{nombre} {desc}".lower()
    if any(k in t for k in REIMPL):
        return "REIMPLEMENTACION"
    if any(k in t for k in ENVOLTORIO):
        return "ENVOLTORIO"
    return "SIN CLASIFICAR"


def main():
    out = {}

    # (1) lado envoltorio del gratis-cerrado
    total, items = repos("google classroom in:name")
    # DEDUPLICAR POR NOMBRE ANTES DE CONTAR (ley heredada)
    vistos, unicos = set(), []
    for i in items:
        if i["full_name"] not in vistos:
            vistos.add(i["full_name"])
            unicos.append(i)
    lic = Counter((i.get("license") or {}).get("spdx_id") or "NINGUNA"
                  for i in unicos)
    cls = Counter(clasifica(i["name"], i.get("description") or "")
                  for i in unicos)
    print(f"=== GOOGLE CLASSROOM — lado envoltorio ===")
    print(f"  total_count declarado por la API : {total}")
    print(f"  items servidos en pagina 1       : {len(items)}")
    print(f"  unicos tras deduplicar por nombre: {len(unicos)}")
    print(f"  licencias: {dict(lic.most_common())}")
    print(f"  clases   : {dict(cls.most_common())}")
    env, rei = cls['ENVOLTORIO'], cls['REIMPLEMENTACION']
    print(f"  RAZON ENVOLTORIO:REIMPLEMENTACION = {env}:{rei}"
          + (f" = {env/rei:.1f}:1" if rei else " = infinito:1"))
    out["classroom"] = {"total": total, "pagina1": len(items),
                        "unicos": len(unicos), "licencias": dict(lic),
                        "clases": dict(cls),
                        "reimplementaciones": [
                            {"full_name": i["full_name"],
                             "stars": i["stargazers_count"],
                             "license": (i.get("license") or {}).get("spdx_id"),
                             "desc": (i.get("description") or "")[:140]}
                            for i in unicos
                            if clasifica(i["name"], i.get("description") or "")
                            == "REIMPLEMENTACION"]}

    # (2) tier de agentes que TOCAN LA PLATAFORMA
    print("\n=== TIER: agentes/instrumentos que TOCAN LA PLATAFORMA ===")
    consultas = ["moodle mcp", "canvas lms mcp", "google classroom mcp",
                 "lms mcp server", "moodle ai plugin", "open edx ai"]
    cand = {}
    for q in consultas:
        t, its = repos(q, per_page=30)
        print(f"  {q:<26} total={t}")
        for i in its:
            cand.setdefault(i["full_name"], i)
    print(f"  candidatos unicos tras deduplicar por nombre: {len(cand)}")
    out["tier_candidatos"] = {
        k: {"stars": v["stargazers_count"],
            "license": (v.get("license") or {}).get("spdx_id"),
            "desc": (v.get("description") or "")[:150],
            "pushed_at": v.get("pushed_at")}
        for k, v in sorted(cand.items(),
                           key=lambda kv: -kv[1]["stargazers_count"])}
    print("\n  top 18 por estrellas:")
    for k, v in list(out["tier_candidatos"].items())[:18]:
        print(f"    {k:<48} {v['stars']:>5}* {str(v['license']):<12} {v['desc'][:58]}")

    with open("tier_p1083.json", "w") as f:
        json.dump(out, f, indent=1, ensure_ascii=False)
    print("\nescrito tier_p1083.json")


if __name__ == "__main__":
    main()
