#!/usr/bin/env python3
"""Puerta del pase 50 (p1088) de la KB `education`.

HEREDA la puerta de `p1087` ENTERA (incluidas su G1 del porcentaje sobre
`n <= 5` y su H1 de la ausencia sin control positivo) y AÑADE UNA
comprobación nueva, nacida de `§262` de ESTE pase:

  NUEVA (I1): VEREDICTO DE COBERTURA ADJUDICADO POR LA PRESENCIA DE UN
  NOMBRE DE MÁQUINA. Este pase midió que **un literal de *host* dentro de
  una prueba NO es evidencia de atadura: lo decide su ROL.** En `3` de las
  `4` piezas `∀`, el literal aparece justamente para demostrar que el
  *host* es un PARÁMETRO VALIDADO (guarda de mismo origen que RECHAZA
  otros orígenes; vector de lista de sufijos públicos; inyección por
  `settings`). `p1086` y `p1087` adjudicaron «¿atado?» por la PRESENCIA
  de una cadena de *host*, y la presencia es justo el instrumento
  equivocado: falla INFRAVALORANDO la cobertura.
  ⇒ Toda sección de ESTE pase que publique un veredicto de cobertura
  (`∀`, `instancias_servidas`, «atado», «genérico») debe declarar el ROL
  de la evidencia —parámetro, guarda de mismo origen, sufijo público,
  orquestador, `settings`, delegación, marcador reservado— y no sólo el
  sitio. Un veredicto que cita una cadena de *host* y nada más es
  INADJUDICABLE.

🔧 CORRECCION DE INSTRUMENTO HECHA EN ESTE PASE, SOBRE LA H1 HEREDADA:
la H1 de `p1087` casaba la frase "control positivo" contra el texto CRUDO,
y el texto de esta KB va JUSTIFICADO A ~88 COLUMNAS, asi que un
"**Control\npositivo en esta misma seccion:**" NO casaba y la puerta
informaba AUSENCIA DE CONTROL donde el control SI estaba escrito. Disparo
8 veces sobre secciones de `p1088`. 🔴 Se corrige NORMALIZANDO EL ESPACIO
EN BLANCO antes de casar (y lo mismo en I1).
⚠️ CONSECUENCIA QUE SE DECLARA: el `0` que `p1087` publico para su propia
H1 se midio con el casador sensible al salto de linea, asi que NO ESTA
COMPROBADO -- no se afirma que fuera falso, se afirma que su instrumento
tenia este defecto.

LEYES DE PUERTA QUE SE RESPETAN (deuda 4 de `travel 77`, deuda 9 de
`enterprise 58`): TODA rama que imprime un defecto hace `+= 1`, y la
PRIMERA asercion es que el corpus NO ESTA VACIO (`leidos == 0` es
DEFECTO, no silencio).

Uso:  puerta.p1088.py [--autotest]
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
# I1: veredicto de COBERTURA y vocabulario de ROL de la evidencia (`§262`)
VEREDICTO = re.compile(r'(instancias_servidas|\u2200|\batado\b|\bATADO\b|gen\u00e9rico|GEN\u00c9RICO)')
ROL = re.compile(r'(par\u00e1metro|parametriz|mismo origen|same[_ -]?host|same[- ]?origin|'
                 r'sufijo p\u00fablico|public[_ -]?suffix|PSL|orquestador|settings|delegaci\u00f3n|'
                 r'delegado|marcador reservado|RFC\s?2606|RFC\s?6761|reservad|mock|'
                 r'inyect|primer arranque|lista blanca)', re.I)
HOSTLIT = re.compile(r'\b[a-z0-9-]+(?:\.[a-z0-9-]+){1,}\.(?:edu|ac\.uk|com|ch|br|ar|org|net|gh|de)\b', re.I)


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
            blob = re.sub(r'\s+', ' ', blob)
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
    # NOTA DE INSTRUMENTO (p1088): la primera version de esta comprobacion disparo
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

    # ---- 7. NUEVA (I1): veredicto de cobertura sin ROL de la evidencia ----
    sin_rol = 0
    for rel, t in textos.items():
        for sec in re.split(r"^(?=## )", t, flags=re.M):
            sec = re.sub(r'\s+', ' ', sec)
            if pase_tag not in sec[:400]:
                continue
            if not VEREDICTO.search(sec):
                continue
            if ROL.search(sec):
                continue
            cab = sec.split("\n", 1)[0][:70]
            print(f"DEFECTO 7 (I1): veredicto de cobertura SIN ROL de la evidencia en {rel}: {cab!r}")
            d += 1
            sin_rol += 1
    print(f"[7] veredictos de cobertura sin rol declarado: {sin_rol}")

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
        base[r] += "## `2026-12-19` (p1088) — x\n\n## `2026-12-01` (p1000) — y\n"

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
         {"agents/top.md": base["agents/top.md"] + "Pase 50 (p1088): la tasa es `100 %` con n = 2 y ya.\n"}, 1),
        ("NUEVA: % sobre n<=5 CON granularidad (debe CALLAR)",
         {"agents/top.md": base["agents/top.md"] +
          "Pase 50 (p1088): `100 %` (n = 2, CUANTIZADA: solo 0/50/100 expresables).\n"}, 0),
        ("NUEVA: % sobre n grande (debe CALLAR)",
         {"agents/top.md": base["agents/top.md"] + "Pase 50 (p1088): `50,0 %` con n = 20.\n"}, 0),
        ("NUEVA H1: ausencia SIN control positivo",
         {"intel/trends.md": base["intel/trends.md"] +
          "## Pase 50 (`p1088`) — x\n\n`28` de `28` no resuelve por DNS.\n"}, 1),
        ("NUEVA H1: ausencia CON control positivo (debe CALLAR)",
         {"intel/trends.md": base["intel/trends.md"] +
          "## Pase 50 (`p1088`) — x\n\n`28` de `28` no resuelve por DNS. "
          "Control positivo FUERA del canal privilegiado: `google.com` tampoco "
          "resuelve, asi que el cero es del instrumento.\n"}, 0),
        ("NUEVA H1: seccion de pase SIN ausencia (debe CALLAR)",
         {"intel/trends.md": base["intel/trends.md"] +
          "## Pase 50 (`p1088`) — x\n\nSe midieron `23` filas y las `23` sirven contenido.\n"}, 0),
        ("NUEVA I1: veredicto de cobertura SIN rol",
         {"agents/top.md": base["agents/top.md"] +
          "## Pase 50 (`p1088`) — x\n\n`jtayped/sakai-mcp` es `\u2200`: pone `sakai.example.edu`.\n"}, 1),
        ("NUEVA I1: veredicto de cobertura CON rol (debe CALLAR)",
         {"agents/top.md": base["agents/top.md"] +
          "## Pase 50 (`p1088`) — x\n\n`jtayped/sakai-mcp` es `\u2200`: `sakai.example.edu` es el "
          "PAR\u00c1METRO `BASE` de una guarda de mismo origen que RECHAZA otros or\u00edgenes.\n"}, 0),
        ("NUEVA I1: seccion de pase SIN veredicto (debe CALLAR)",
         {"agents/top.md": base["agents/top.md"] +
          "## Pase 50 (`p1088`) — x\n\nSe leyeron `5` repositorios y se clon\u00f3 cada uno.\n"}, 0),
        ("append-only roto",
         {"agents/trending.md": "---\nindustry: education\nregion: Global\nupdated: 2026-12-19\n---\n"
                                "## `2026-12-01` (p1000) — y\n## `2026-12-19` (p1088) — x\n"}, 1),
        ("historico borrado",
         {"repos/trending.md": "---\nindustry: education\nregion: Global\nupdated: 2026-12-19\n---\n"
                               "## `2026-12-19` (p1088) — x\n"}, 1),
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
            got = revisar(tmp, "p1088")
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
    sys.exit(1 if revisar(raiz, "p1088") else 0)
