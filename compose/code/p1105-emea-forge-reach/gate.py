"""p1105 (pase 67) — alcance de FORJA, y por que `G1104-7` no era lo que decia.

Paga la nominacion #3 de `p1104`. La laguna decia: «`git ls-remote` contra
`github.com` no distingue "no existe" de "no esta en GitHub"; `AlekSIS` vive
en GitLab; sesgo SISTEMATICO contra EMEA».

Este pase lo MIDE en vez de declararlo, y el resultado CORRIGE la laguna:
el sesgo no es una ELECCION de esta KB (mirar solo GitHub), es un LIMITE DEL
ENTORNO. Las forjas AUTOALOJADAS europeas son inalcanzables desde esta
sesion, y el rechazo del proxy (`403 connect_rejected`) es indistinguible,
al nivel de `git`, de «el repositorio no existe».

Tres estados que NINGUN instrumento de un solo canal separa:
  `AUSENTE-DE-GITHUB`  — medible, y se mide por la API de GitHub
  `FUERA-DE-ALCANCE`   — el proxy rechaza el host: NO es un hecho del mundo
  `INEXISTENTE`        — NO SE AFIRMA NUNCA desde aqui
"""

ABSENT = "AUSENTE-DE-GITHUB"
UNREACHABLE = "FUERA-DE-ALCANCE"
ON_GITHUB = "EN-GITHUB"
UNKNOWN = "NO-DETERMINABLE"

# Hosts cuyo 403 vino del proxy de esta sesion, no del mundo.
PROXY_REFUSED = {
    "git.drupalcode.org",
    "develop.studip.de",
    "gitea.studip.de",
    "edugit.org",
}

PROXY_REACHABLE = {"github.com", "gitlab.com", "raw.githubusercontent.com"}


def host_of(url):
    u = url.split("://", 1)[-1]
    return u.split("/", 1)[0].split(":", 1)[0]


def classify_probe(url, ls_remote_live, proxy_status=None):
    """Clasifica UNA sonda. `ls_remote_live` es el booleano de
    `git ls-remote --exit-code`; `proxy_status` el codigo que dio el proxy.

    🔴 La regla central: un `dead` sobre un host REFUSADO POR EL PROXY no
    se puede leer como ausencia. Esa confusion es exactamente `G1104-7`.
    """
    h = host_of(url)
    if ls_remote_live:
        return ON_GITHUB if h == "github.com" else "EN-FORJA-PROPIA"
    if h in PROXY_REFUSED or proxy_status == 403:
        return UNREACHABLE
    if h in PROXY_REACHABLE:
        return ABSENT
    return UNKNOWN


def core_on_github(github_hits):
    """¿Esta el NUCLEO en GitHub?

    `github_hits` son los repositorios que la API devuelve para el nombre de
    la plataforma, como `(slug, pushed_year, is_core)`. Un ecosistema de
    COMPLEMENTOS vivo no es un nucleo: `elan-ev/studip-*` esta vivisimo y no
    es Stud.IP.
    """
    return any(is_core for _slug, _yr, is_core in github_hits)


def verdict(platform_rows):
    """Veredicto por plataforma, sin afirmar nunca inexistencia."""
    out = {}
    for name, data in platform_rows.items():
        if data.get("core_on_github"):
            out[name] = ON_GITHUB
        elif data.get("own_forge_refused"):
            # NO esta en GitHub Y su forja esta fuera de alcance.
            out[name] = f"{ABSENT} + {UNREACHABLE}"
        else:
            out[name] = ABSENT
    return out
