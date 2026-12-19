#!/usr/bin/env python3
"""Puerta del pase 49 (p1087) de la KB `education`.

HEREDA la puerta de `p1086` ENTERA (incluida su comprobacion G1 del
porcentaje sobre `n <= 5`) y AÑADE UNA comprobación nueva, nacida de
`§256` de ESTE pase:

  NUEVA (H1): CERO O AUSENCIA PUBLICADA SIN CONTROL POSITIVO DECLARADO.
  `§256` midio que los `28` IdP de SWITCH-AAI dan `28/28` "no resuelve"
  y que el cero es DEL INSTRUMENTO: el resolutor de esta sesion es una
  LISTA BLANCA (`google.com`, `switch.ch`, `arxiv.org` tampoco resuelven;
  `github.com` si). 🔴 El control conocido-FALSO fue SILENCIOSO -- tambien
  fallo, de acuerdo con un instrumento roto. Solo un control POSITIVO lo
  caza, y solo si se elige FUERA del canal privilegiado.
  ⇒ Toda seccion de ESTE pase que publique una ausencia (un `0 de N`, un
  "no resuelve", un "ninguno", un `404`) debe declarar un CONTROL POSITIVO
  en la MISMA seccion. Un cero sin control positivo es inadjudicable.

LEYES DE PUERTA QUE SE RESPETAN (deuda 4 de `travel 77`, deuda 9 de
`enterprise 58`): TODA rama que imprime un defecto hace `+= 1`, y la
PRIMERA asercion es que el corpus NO ESTA VACIO (`leidos == 0` es
DEFECTO, no silencio).

Uso:  puerta.p1087.py [--autotest]
"""
import os, re, sys

VOCAB = {"North America", "EMEA", "APAC", "LATAM", "Global"}
VIVOS = ["agents/top.md", "repos/foundations.md", "verticals/solutions.md",
         "intel/market.md", "intel/trends.md", "compose/patterns.md"]
APPEND_ONLY = ["agents/trending.md", "repos/trending.md"]
TODOS = VIVOS + APPEND_ONLY

PCT = re.compile(r'`?(\d{1,3}(?:[.,]\d+)?)\s?%`?')
NGRP = re.compile(r'(?:n\s?=\s?(\d+)|`(\d+)`\s*(?:de|of|/)\s*`?(\d+)`?|\((\d+)\s*(?:de|of)\s*(\d+)\))', re.I)
GRAN = re.compile(r'(cuantizad|granularidad|expresabl|NO es una tasa|no son tasas|INDEFINID)', re.I)
SEP = re.compile(r'^\s*\|[\s:|-]+\|\s*$')
# H1: marcas de AUSENCIA publicada y de CONTROL POSITIVO declarado (`§256`)
AUSENCIA = re.compile(r'(\b0\s*(?:de|of|/)\s*\d+\b|no resuelve|NO RESUELVE|ninguno|NINGUN|\bcero\b|\bCERO\b|\b404\b|MUERTO|no existe|sin fichero|ausencia|AUSENCIA)')
CTRLPOS = re.compile(r'(control(?:es)? positivo|CONTROL POSITIVO|controles? POSITIVO)', re.I)


def frontmatter(texto):
    L = texto.split("\n")
    if not L or L[0].strip() != "---":
        return None
    fm = {}
    for l in L[1:12]:
        if l.strip() == "---":
            break
        if ":" in l:
            k, v = l.split(":", 1)
            fm[k.strip()] = v.strip()
    return fm


def revisar(raiz, pase_tag):
    d = 0
    leidos = 0
    textos = {}

    for rel in TODOS:
        p = os.path.join(raiz, rel)
        if not os.path.exists(p):
            print(f"FALTA EL FICHERO: {rel}")
            d += 1
            continue
        textos[rel] = open(p, encoding="utf8").read()
        leidos += 1

    # ---- ASERCION 0: el corpus no esta vacio (un silencio NO es un pase) ----
    if leidos == 0:
        print("DEFECTO 0: NO SE LEYO NI UN FICHERO -- corpus vacio, la puerta NO pasa en silencio")
        return d + 1
    print(f"[0] ficheros leidos: {leidos} de {len(TODOS)}")

    # ---- 1. frontmatter + vocabulario CERRADO de region ----
    for rel, t in textos.items():
        fm = frontmatter(t)
        if fm is None:
            print(f"DEFECTO 1: SIN FRONTMATTER: {rel}")
            d += 1
            continue
        if fm.get("industry") != "education":
            print(f"DEFECTO 1: industry != education en {rel}: {fm.get('industry')!r}")
            d += 1
        if fm.get("region") not in VOCAB:
            print(f"DEFECTO 1: region FUERA DE VOCABULARIO en {rel}: {fm.get('region')!r}")
            d += 1
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fm.get("updated", "")):
            print(f"DEFECTO 1: updated mal formado en {rel}: {fm.get('updated')!r}")
            d += 1

    # ---- 2. ancla regional UNICA, con sus bloques DENTRO y 0 FUERA ----
    mk = textos.get("intel/market.md", "")
    anclas = len(re.findall(r"^## Opportunities by region$", mk, re.M))
    if anclas != 1:
        print(f"DEFECTO 2: '## Opportunities by region' aparece {anclas} veces (debe ser 1)")
        d += 1
    dentro, fuera, visto = 0, 0, False
    for l in mk.split("\n"):
        if re.fullmatch(r"## Opportunities by region", l):
            visto = True
            continue
        m = re.fullmatch(r"### (.+)", l)
        if m and m.group(1) in VOCAB:
            (dentro if visto else fuera).__class__
            if visto:
                dentro += 1
            else:
                fuera += 1
    if fuera:
        print(f"DEFECTO 2: {fuera} bloque(s) de region FUERA del ancla")
        d += 1
    if dentro < 4:
        print(f"DEFECTO 2: solo {dentro} bloques de region DENTRO del ancla (minimo 4)")
        d += 1
    print(f"[2] ancla regional: {anclas} · bloques dentro: {dentro} · fuera: {fuera}")

    # ---- 3. ninguna fila de CABECERA viva como dato ----
    cab = 0
    for rel, t in textos.items():
        L = t.split("\n")
        for i, l in enumerate(L):
            if not l.strip().startswith("|"):
                continue
            celdas = [c.strip().strip("*`") for c in l.strip().strip("|").split("|")]
            gen = {"nombre", "name", "repo", "licencia", "license", "agente", "descripcion",
                   "descripción", "url", "plataforma"}
            if len(celdas) >= 3 and sum(1 for c in celdas if c.lower() in gen) >= 2:
                sig = L[i + 1] if i + 1 < len(L) else ""
                if not SEP.match(sig):
                    print(f"DEFECTO 3: fila de CABECERA viva como dato: {rel}:{i+1}")
                    d += 1
                    cab += 1
    print(f"[3] filas de cabecera usadas como dato: {cab}")

    # ---- 4. NUEVA: porcentaje sobre n<=5 sin granularidad declarada ----
    nuevos = 0
    for rel, t in textos.items():
        for i, l in enumerate(t.split("\n"), 1):
            if pase_tag not in l:
                continue
            for m in PCT.finditer(l):
                ns = [int(x) for g in NGRP.finditer(l) for x in g.groups() if x and x.isdigit()]
                if ns and min(ns) <= 5 and not GRAN.search(l):
                    print(f"DEFECTO 4 (NUEVA): {rel}:{i} publica {m.group(0)} sobre n={min(ns)} "
                          f"sin declarar granularidad")
                    d += 1
                    nuevos += 1
    print(f"[4] porcentajes de {pase_tag} sobre n<=5 sin granularidad: {nuevos}")

    # ---- H1 NUEVA: cero/ausencia publicada SIN control positivo declarado ----
    #      Nace de `§256`: un control conocido-falso es SILENCIOSO ante un
    #      instrumento roto; solo un control POSITIVO discrimina.
    ausentes = 0
    for rel, t in textos.items():
        # trocea en secciones por '^## ' y quedate con las de ESTE pase
        secs, cur = [], []
        for l in t.split("\n"):
            if l.startswith("## "):
                if cur:
                    secs.append(cur)
                cur = [l]
            elif cur:
                cur.append(l)
        if cur:
            secs.append(cur)
        for sec in secs:
            blob = "\n".join(sec)
            if pase_tag not in blob:
                continue
            if not AUSENCIA.search(blob):
                continue
            if CTRLPOS.search(blob):
                continue
            print(f"DEFECTO H1 (NUEVA): {rel}: la seccion {sec[0][:60]!r} publica una "
                  f"AUSENCIA sin declarar CONTROL POSITIVO en la misma seccion "
                  f"(un cero sin control positivo es inadjudicable, `§256`)")
            d += 1
            ausentes += 1
    print(f"[H1] ausencias de {pase_tag} sin control positivo: {ausentes}")

    # ---- 5. append-only: la seccion del pase va ANTES del primer '## ' viejo ----
    for rel in APPEND_ONLY:
        t = textos.get(rel, "")
        cab_pase = [i for i, l in enumerate(t.split("\n")) if l.startswith(f"## `2026-12-19` ({pase_tag})")]
        otras = [i for i, l in enumerate(t.split("\n")) if l.startswith("## ")]
        if not cab_pase:
            print(f"DEFECTO 5: {rel} no lleva seccion de {pase_tag}")
            d += 1
        elif otras and cab_pase[0] != otras[0]:
            print(f"DEFECTO 5: {rel} no antepone la seccion de {pase_tag} (append-only roto)")
            d += 1
        if len(otras) < 2:
            print(f"DEFECTO 5: {rel} perdio su historico ({len(otras)} secciones)")
            d += 1
    print(f"[5] append-only conservado en los {len(APPEND_ONLY)} logs")

    # ---- 6. toda URL de github escrita con duenno/repo plausible ----
    # NOTA DE INSTRUMENTO (p1087): la primera version de esta comprobacion disparo
    # 79 veces y NINGUNA era del corpus -- 65 por enfasis markdown pegado al final
    # (`**`, `;`), el resto por marcadores de plantilla `<owner>/<repo>` y por
    # ENLACES PROFUNDOS legitimos (advisories, blob). Se corrigio el INSTRUMENTO
    # antes que el corpus: se limpia la cola, se saltan los marcadores y se validan
    # SOLO los dos primeros segmentos.
    malas = 0
    for rel, t in textos.items():
        for m in re.finditer(r"https://github\.com/([^\s|)`,\]]+)", t):
            slug = m.group(1).rstrip("/.,;:!?*_\\~\u201d\u201c\u00bb\u00ab").strip('"\'')
            slug = re.sub(r"\.git(@\S+)?$", "", slug)   # URL de instalacion pip
            # marcadores de plantilla en cualquiera de sus tres formas
            if any(ch in slug for ch in "<>{}") or "&lt;" in slug or "&gt;" in slug:
                continue
            # primeros segmentos que NO son un duenno: son rutas del sitio
            if slug.split("/")[0].lower() in {
                    "topics", "trending", "search", "orgs", "apps", "features",
                    "settings", "about", "pricing", "collections", "sponsors",
                    "marketplace", "explore", "readme", "login", "join", "new"}:
                continue
            if slug.count("/") < 1 or slug.upper().startswith("OWNER"):
                continue
            duenno_repo = "/".join(slug.split("/")[:2])
            if not re.fullmatch(r"[A-Za-z0-9._-]+/[A-Za-z0-9._-]+", duenno_repo):
                print(f"DEFECTO 6: direccion mal formada en {rel}: {slug[:60]!r}")
                malas += 1
    if malas:
        print(f"DEFECTO 6: {malas} direcciones de github mal formadas")
        d += 1
    print(f"[6] direcciones de github mal formadas: {malas}")

    print(f"\ntotal_defectos = {d}")
    return d


def autotest():
    """Demuestra que CADA comprobacion dispara, y que las que deben callar, callan."""
    import tempfile, shutil
    fire = silent = 0
    base = {r: "---\nindustry: education\nregion: Global\nupdated: 2026-12-19\n---\n"
            for r in TODOS}
    base["intel/market.md"] += ("## Opportunities by region\n### North America\n### EMEA\n"
                                "### APAC\n### LATAM\n")
    for r in APPEND_ONLY:
        base[r] += "## `2026-12-19` (p1087) — x\n\n## `2026-12-01` (p1000) — y\n"

    casos = [
        ("SANO (debe CALLAR)", {}, 0),
        ("sin frontmatter", {"agents/top.md": "# sin fm\n"}, 1),
        ("region fuera de vocabulario",
         {"agents/top.md": "---\nindustry: education\nregion: Latam\nupdated: 2026-12-19\n---\n"}, 1),
        ("industry equivocada",
         {"agents/top.md": "---\nindustry: gaming\nregion: Global\nupdated: 2026-12-19\n---\n"}, 1),
        ("updated mal formado",
         {"agents/top.md": "---\nindustry: education\nregion: Global\nupdated: ayer\n---\n"}, 1),
        ("ancla regional duplicada",
         {"intel/market.md": base["intel/market.md"] + "## Opportunities by region\n"}, 1),
        ("bloque de region FUERA del ancla",
         {"intel/market.md": "---\nindustry: education\nregion: Global\nupdated: 2026-12-19\n---\n"
                             "### LATAM\n## Opportunities by region\n### North America\n### EMEA\n"
                             "### APAC\n### LATAM\n"}, 1),
        ("cabecera viva como dato",
         {"agents/top.md": base["agents/top.md"] + "| Nombre | Repo | Licencia |\n| dato | dato | dato |\n"}, 1),
        ("cabecera CON separador (debe CALLAR)",
         {"agents/top.md": base["agents/top.md"] + "| Nombre | Repo | Licencia |\n|---|---|---|\n| a | b | c |\n"}, 0),
        ("NUEVA: % sobre n<=5 sin granularidad",
         {"agents/top.md": base["agents/top.md"] + "Pase 49 (p1087): la tasa es `100 %` con n = 2 y ya.\n"}, 1),
        ("NUEVA: % sobre n<=5 CON granularidad (debe CALLAR)",
         {"agents/top.md": base["agents/top.md"] +
          "Pase 49 (p1087): `100 %` (n = 2, CUANTIZADA: solo 0/50/100 expresables).\n"}, 0),
        ("NUEVA: % sobre n grande (debe CALLAR)",
         {"agents/top.md": base["agents/top.md"] + "Pase 49 (p1087): `50,0 %` con n = 20.\n"}, 0),
        ("NUEVA H1: ausencia SIN control positivo",
         {"intel/trends.md": base["intel/trends.md"] +
          "## Pase 49 (`p1087`) — x\n\n`28` de `28` no resuelve por DNS.\n"}, 1),
        ("NUEVA H1: ausencia CON control positivo (debe CALLAR)",
         {"intel/trends.md": base["intel/trends.md"] +
          "## Pase 49 (`p1087`) — x\n\n`28` de `28` no resuelve por DNS. "
          "Control positivo FUERA del canal privilegiado: `google.com` tampoco "
          "resuelve, asi que el cero es del instrumento.\n"}, 0),
        ("NUEVA H1: seccion de pase SIN ausencia (debe CALLAR)",
         {"intel/trends.md": base["intel/trends.md"] +
          "## Pase 49 (`p1087`) — x\n\nSe midieron `23` filas y las `23` sirven contenido.\n"}, 0),
        ("append-only roto",
         {"agents/trending.md": "---\nindustry: education\nregion: Global\nupdated: 2026-12-19\n---\n"
                                "## `2026-12-01` (p1000) — y\n## `2026-12-19` (p1087) — x\n"}, 1),
        ("historico borrado",
         {"repos/trending.md": "---\nindustry: education\nregion: Global\nupdated: 2026-12-19\n---\n"
                               "## `2026-12-19` (p1087) — x\n"}, 1),
        ("CORPUS VACIO", "VACIO", 1),
    ]
    for nombre, parche, espera in casos:
        tmp = tempfile.mkdtemp()
        try:
            if parche != "VACIO":
                for r, c in base.items():
                    fp = os.path.join(tmp, r)
                    os.makedirs(os.path.dirname(fp), exist_ok=True)
                    open(fp, "w", encoding="utf8").write(parche.get(r, c))
            print(f"\n--- autotest: {nombre}")
            got = revisar(tmp, "p1087")
            ok = (got > 0) == (espera > 0)
            if espera:
                fire += 1
            else:
                silent += 1
            print(f"    => {'FIRE' if got else 'SILENT'} ({got} defectos) :: {'OK' if ok else 'FALLO DEL AUTOTEST'}")
            if not ok:
                return 1
        finally:
            shutil.rmtree(tmp)
    print(f"\nautotest: {len(casos)} controles -- {fire} FIRE / {silent} SILENT -- todos correctos")
    return 0


if __name__ == "__main__":
    if "--autotest" in sys.argv:
        sys.exit(autotest())
    # .../education-kb/compose/code/p1087-puerta/puerta.p1087.py -> CUATRO niveles
    raiz = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
    sys.exit(1 if revisar(raiz, "p1087") else 0)
