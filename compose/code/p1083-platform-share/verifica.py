#!/usr/bin/env python3
"""p1083 — verificacion de las filas que se publican + censo de la capa MCP
por plataforma. Liveness con ls-remote SIN --exit-code (leccion #86)."""
import json, subprocess, time
PAUSA = 2.4

def gh(ruta, *pares):
    cmd = ["gh", "api", "-X", "GET", ruta]
    for p in pares: cmd += ["-f", p]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if r.returncode != 0: raise RuntimeError(f"{ruta} {pares}: {r.stderr[:160]}")
    return json.loads(r.stdout)

def vive(fn):
    r = subprocess.run(["git","ls-remote",f"https://github.com/{fn}"],
                       capture_output=True, text=True, timeout=90)
    if r.returncode == 0:
        return "VIVO" if r.stdout.strip() else "VIVO-VACIO"
    return f"MUERTO(rc={r.returncode})"

FILAS = ["vishalsachdev/canvas-mcp","Berserk-hub150/moodle-ai-skill-navigator",
 "Faixiang/Moodle-MCP","boyuchengz/canvas-mcp","Selleo/mentingo",
 "DMontgomery40/mcp-canvas-lms","RohanMuppa/brightspace-mcp-server",
 "loyaniu/moodle-mcp","kaorii-ako/Shiori-v1","peancor/moodle-mcp-server",
 "SaadRahman01/claude-moodle-dev","G36maid/moodle-mcp","CaioCastro1/usp-mcp",
 "onbirdev/moodle-webservice_mcp",
 "saylordotorg/moodle-local_ai_course_assistant",
 "infinitimeless/LMStudio-MCP",
 "sakaiproject/sakai","primefaces/sakai-vue","mob-sakai/UIEffect",
 "GibbonEdu/core","ILIAS-eLearning/ILIAS","chamilo/chamilo-lms",
 "atharvadeosthale/google-classroom-clone","kippnorcal/google_classroom",
 "faizan45640/google-classroom-mcp-server",
 # control negativo: nombre inventado impronunciable
 "quetzal-obsidiana/narval-criptozoico-pangolina"]

print("=== VERIFICACION FILA A FILA ===")
print(f"{'repo':<50}{'estrellas':>9} {'licencia':<14}{'liveness':<14}")
res = {}
for fn in FILAS:
    try:
        d = gh(f"search/repositories", f"q=repo:{fn}", "per_page=1")
        time.sleep(PAUSA)
        if d["total_count"] == 0:
            est, lic, arch = None, "NO-ENCONTRADO", None
        else:
            it = d["items"][0]
            est = it["stargazers_count"]
            lic = (it.get("license") or {}).get("spdx_id") or "NINGUNA"
            arch = it.get("archived")
    except Exception as e:
        est, lic, arch = None, f"ERROR", None
    lv = vive(fn)
    res[fn] = {"stars": est, "license": lic, "liveness": lv, "archived": arch}
    print(f"{fn:<50}{str(est):>9} {lic:<14}{lv:<14}{'ARCHIVADO' if arch else ''}")

# censo de la capa MCP por plataforma
print("\n=== CAPA MCP POR PLATAFORMA (¿existe capa externa?) ===")
mcp = {}
for p in ["moodle","canvas-lms","openedx","chamilo","ilias","openolat",
          "sakai","claroline","rosariosis","brightspace","blackboard",
          "google classroom"]:
    d = gh("search/repositories", f"q={p} mcp", "per_page=100", "sort=stars",
           "order=desc")
    time.sleep(PAUSA)
    items = d.get("items", [])
    # DEDUPLICAR POR NOMBRE ANTES DE CONTAR, y exigir 'mcp' en el NOMBRE
    # del repositorio (no del dueño) para matar el barrido de full_name
    estrictos = sorted({i["full_name"] for i in items
                        if "mcp" in i["name"].lower()})
    mcp[p] = {"total_api": d["total_count"], "pagina1": len(items),
              "con_mcp_en_nombre_de_repo": len(estrictos),
              "ejemplos": estrictos[:4]}
    print(f"  {p:<18} total_api={d['total_count']:>5}  "
          f"mcp-en-nombre-de-repo={len(estrictos):>3}")

json.dump({"filas": res, "mcp_por_plataforma": mcp},
          open("verifica_p1083.json","w"), indent=1, ensure_ascii=False)
print("\nescrito verifica_p1083.json")
