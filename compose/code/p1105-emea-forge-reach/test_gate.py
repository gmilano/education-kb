"""Puerta de `p1105` — alcance de forja. Se ESCRIBE y se EJECUTA."""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gate import (  # noqa: E402
    classify_probe, core_on_github, verdict, host_of,
    ABSENT, UNREACHABLE, ON_GITHUB,
)

GREEN, RED = [], []
NEG = 0
def check(name, got, want, negative=False):
    global NEG
    if negative: NEG += 1
    (GREEN if got == want else RED).append(name if got == want else f"{name}: got {got!r} want {want!r}")

check("H1 host-github", host_of("https://github.com/a/b"), "github.com")
check("H2 host-propio", host_of("https://develop.studip.de/x/y.git"), "develop.studip.de")
check("H3 NEG host-vacio", host_of(""), "", negative=True)

# La regla central y su CONTROL NEGATIVO
check("C1 github-vivo", classify_probe("https://github.com/a/b", True), ON_GITHUB)
check("C2 github-muerto-es-AUSENTE", classify_probe("https://github.com/a/b", False), ABSENT)
check("C3 forja-propia-rechazada-NO-es-ausencia",
      classify_probe("https://develop.studip.de/a/b", False), UNREACHABLE)
check("C4 403-explicito-es-fuera-de-alcance",
      classify_probe("https://cualquier.host/a/b", False, proxy_status=403), UNREACHABLE)
# 🔴 CONTROL NEGATIVO que importa: si esto saliera ABSENT, el instrumento
# estaria fabricando ceros EMEA, que es justo el defecto que se mide.
check("C5 NEG rechazado-NUNCA-es-ausente",
      classify_probe("https://edugit.org/a/b", False) == ABSENT, False, negative=True)
check("C6 NEG gitlab-alcanzable-si-puede-ser-ausente",
      classify_probe("https://gitlab.com/a/b", False), ABSENT, negative=True)
check("C7 NEG host-desconocido-no-se-afirma",
      classify_probe("https://host.inventado.xyz/a/b", False), "NO-DETERMINABLE", negative=True)

# nucleo vs ecosistema de complementos
studip_hits = [("studip/studip-rest.ip", 2017, False),
               ("elan-ev/studip-opencast-plugin", 2026, False),
               ("elan-ev/studip-meeting", 2026, False)]
check("E1 complementos-vivos-NO-son-nucleo", core_on_github(studip_hits), False)
ilias_hits = [("ILIAS-eLearning/ILIAS", 2026, True)]
check("E2 nucleo-si-es-nucleo", core_on_github(ilias_hits), True)
check("E3 NEG sin-resultados", core_on_github([]), False, negative=True)

# ---------------------------------------------------- censo real de este pase
MEASURED = {
    "ILIAS":        {"pais": "Alemania",        "core_on_github": True,  "url": "https://github.com/ILIAS-eLearning/ILIAS"},
    "OpenOLAT":     {"pais": "Suiza",           "core_on_github": True,  "url": "https://github.com/OpenOLAT/OpenOLAT"},
    "Chamilo":      {"pais": "Espana/Belgica",  "core_on_github": True,  "url": "https://github.com/chamilo/chamilo-lms"},
    "Claroline":    {"pais": "Belgica",         "core_on_github": True,  "url": "https://github.com/claroline/Claroline"},
    "edu-sharing":  {"pais": "Alemania",        "core_on_github": True,  "url": "https://github.com/edu-sharing/Edu-Sharing"},
    "Opencast":     {"pais": "Alemania/UE",     "core_on_github": True,  "url": "https://github.com/opencast/opencast"},
    "SchulCloud":   {"pais": "Alemania",        "core_on_github": True,  "url": "https://github.com/hpi-schul-cloud/schulcloud-server"},
    "Stud.IP":      {"pais": "Alemania",        "core_on_github": False, "own_forge_refused": True,
                     "forja": "develop.studip.de (403 del proxy)"},
    "Opigno":       {"pais": "Belgica/Suiza",   "core_on_github": False, "own_forge_refused": True,
                     "forja": "git.drupalcode.org (403 del proxy)"},
}
V = verdict(MEASURED)
check("W1 N-del-barrido", len(MEASURED), 9)
check("W2 en-github", sum(1 for v in V.values() if v == ON_GITHUB), 7)
check("W3 fuera-de-github", sum(1 for v in V.values() if v != ON_GITHUB), 2)
check("W4 studip-no-se-declara-inexistente", "INEXISTENTE" not in V["Stud.IP"], True)
check("W5 opigno-no-se-declara-inexistente", "INEXISTENTE" not in V["Opigno"], True)

if __name__ == "__main__":
    print(f"VERDES: {len(GREEN)}")
    print(f"ROJOS:  {len(RED)}")
    print(f"CONTROLES NEGATIVOS: {NEG}")
    for r in RED: print("  🔴", r)
    print("TOTAL:", len(GREEN)+len(RED))
    print()
    for k, v in sorted(V.items()):
        print(f"  {k:<14} {v}")
    json.dump({
        "N": len(MEASURED), "measured": MEASURED, "verdict": V,
        "on_github": 7, "not_on_github": 2,
        "proxy_refused_hosts": ["git.drupalcode.org", "develop.studip.de",
                                "gitea.studip.de", "edugit.org"],
        "proxy_reachable_hosts": ["github.com", "gitlab.com"],
        "finding": ("las CUATRO forjas autoalojadas probadas dan el MISMO 403 del proxy; "
                    "gitlab.com SI es alcanzable, luego el limite no es 'GitLab' sino AUTOALOJADO"),
        "correction_to_G1104_7": ("el sesgo no es una eleccion de esta KB sino un limite del "
                                  "entorno; los ceros EMEA de censos solo-GitHub son INFALSABLES desde aqui"),
        "asserts": {"green": len(GREEN), "red": len(RED), "negative_controls": NEG,
                    "total": len(GREEN)+len(RED)},
    }, open("snapshot.json", "w"), indent=1, ensure_ascii=False, sort_keys=True)
    sys.exit(1 if RED else 0)
