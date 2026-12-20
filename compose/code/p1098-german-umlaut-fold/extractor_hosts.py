"""p1098 — Extractor de inventario COMPLETO de hosts, con bandera in_production.

Paga la parte que faltaba de la obligacion 79 para la poblacion de las 17 filas:
`snapshot.p1095.json` guarda solo los literales DECISIVOS y `snapshot.p1096.json`
solo los VEREDICTOS, asi que ninguno de los dos permite re-derivar nada.

DECLARACION DE OPERADOR (obligacion 75, heredada de `technology` 62): este
extractor NO es el de `p1095` ni el de `p1096`. `G1097-2` ya dejo escrito que los
extractores discrepan entre si. Por tanto todo veredicto que salga de aqui es una
propiedad del par (mundo, ESTE extractor), y se publica nombrando el operador.

Reglas, declaradas antes de mirar:
  · se leen ficheros de texto bajo el arbol, excluido `.git`;
  · un host es cualquier dominio dentro de una URL http(s) o un literal con punto
    en una variable de entorno/constante de aspecto hostname;
  · in_production = el fichero NO vive bajo un directorio de pruebas, ejemplos,
    fixtures o documentacion generada.
"""
import os, re

_URL = re.compile(r'https?://([A-Za-z0-9._~-]+(?:\.[A-Za-z0-9._~-]+)+)')
_BARE = re.compile(r'(?:^|["\'=\s:])((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})(?:["\'\s/:,)]|$)')
_NO_PROD = re.compile(
    r'(^|/)(tests?|__tests__|spec|specs|fixtures?|examples?|sample[s]?|docs?|'
    r'documentation|mocks?|stubs?|e2e|cypress|\.github)(/|$)', re.I)
_TEXTO = ('.py','.js','.ts','.tsx','.jsx','.json','.md','.txt','.yml','.yaml','.toml',
          '.cfg','.ini','.env','.sh','.java','.kt','.dart','.rs','.go','.php','.rb',
          '.cs','.html','.xml','.gradle','.properties','.lock','.example','.sample')
# extensiones de dependencia: NO son codigo del autor, pero SI cuentan como
# literal presente; se marcan no-produccion para no inflar campus_prod.
_DEP = re.compile(r'(^|/)(node_modules|vendor|\.venv|venv|dist|build|target)(/|$)')


# ---- D-propio-1 de p1098, CAZADO EN ROJO POR LA PUERTA AJENA ---------------
# La primera version de `_BARE` aceptaba cualquier cosa con un punto y emitio
# `urllib.parse`, `args.mode`, `self.root`, `vitest.mjs`, `hatchling.build` y
# `argparse.rawdescriptionhelpformatter` como HOSTS. No lo caze yo: lo cazo
# `p1096.clasificar(estricto=True)`, que LEVANTA ante un dominio no declarado en
# vez de adivinar — 15 de 17 filas en rojo. Un identificador con punto no es un
# nombre de dominio, y el discriminante es el ULTIMO componente.
#
# 📌 Es la virtud de diseno que `p1096` declaro ("levanta en vez de adivinar")
# pagando por primera vez sobre un instrumento AJENO. Un extractor permisivo mas
# un clasificador permisivo no habrian dado ningun rojo: habrian dado un numero.
_GTLD = frozenset({
    'com','org','net','edu','gov','int','mil','io','dev','app','ai','co','info',
    'biz','me','sh','xyz','site','online','tech','cloud','store','blog','page',
    'wiki','name','pro','mobi','asia','tv','cc','ly','gl','gg','to',
})
# 🔴 `.build` y `.run` SON gTLD reales y aun asi se EXCLUYEN de la lista, por una
# colision medida en este corpus: `hatchling.build` y `setuptools.build_meta` son
# backends de construccion de Python, no hosts, y el aserto H4 salio en ROJO por
# `.build` cuando ya habia reparado el resto. Se declara el intercambio: se pierde
# un hipotetico `algo.build` real a cambio de no inventar un host por fichero
# `pyproject.toml`. El fallo queda RESTRICTIVO, que es la direccion correcta.

def tld_plausible(host):
    """True si el ULTIMO componente puede ser un TLD: ccTLD de 2 letras o gTLD declarado."""
    if not host or '.' not in host:
        return False
    tld = host.rsplit('.', 1)[-1]
    if not tld.isalpha():
        return False
    if len(tld) == 2:
        return True
    return tld in _GTLD

def es_texto(path):
    return os.path.splitext(path)[1].lower() in _TEXTO


def in_production(rel):
    """False si el fichero vive en pruebas/ejemplos/docs/dependencias."""
    if _NO_PROD.search(rel) or _DEP.search(rel):
        return False
    return True


def extraer(raiz):
    """Devuelve [{'host':..,'in_production':bool,'donde':rel}] SIN deduplicar por host.

    Un mismo host puede aparecer en produccion y en pruebas; se conservan ambos
    porque `classify_portability` mira la bandera por entrada.
    """
    salida = []
    for dirpath, dirnames, filenames in os.walk(raiz):
        dirnames[:] = [d for d in dirnames if d != '.git']
        for fn in filenames:
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, raiz)
            if not es_texto(rel):
                continue
            try:
                with open(full, encoding='utf-8', errors='ignore') as fh:
                    txt = fh.read(400000)
            except OSError:
                continue
            prod = in_production(rel)
            vistos = set()
            for m in _URL.finditer(txt):
                h = m.group(1).lower().strip().strip('.')
                # guarda: un literal que se queda en nada tras normalizar NO es un
                # host. Sin esta guarda el extractor emite '' y el clasificador
                # heredado levanta (y hace bien: la ausencia no es clasificable).
                if not tld_plausible(h):
                    continue
                if h not in vistos:
                    vistos.add(h)
                    salida.append({'host': h, 'in_production': prod, 'donde': rel})
            for m in _BARE.finditer(txt):
                h = m.group(1).lower().strip().strip('.')
                # un literal desnudo solo cuenta si parece hostname, no un fichero
                if not tld_plausible(h) or h in vistos:
                    continue
                tld = h.rsplit('.', 1)[-1]
                if tld in ('py','js','ts','json','md','txt','yml','yaml','toml','png',
                           'jpg','svg','css','html','xml','csv','sh','lock','cfg',
                           'ini','env','java','kt','dart','rs','go','php','rb','cs',
                           'gz','zip','pdf','ico','map','min','test','spec','tsx','jsx'):
                    continue
                vistos.add(h)
                salida.append({'host': h, 'in_production': prod, 'donde': rel})
    return salida


def decisivos_de(hosts, gate1095):
    """Los literales que COMPITEN por el veredicto bajo el eje de `p1095`.

    Declarado: decisivo = ni local/plantilla ni cadena de herramientas. Es la
    definicion de ESTE pase; `p1095` no dejo la suya por escrito, y por eso
    `G1097-1` no era pagable sin re-extraer.
    """
    out = []
    for e in hosts:
        h = e['host']
        if gate1095.local_host(h) or gate1095.template_host(h):
            continue
        if gate1095.vendor_tooling(h):
            continue
        if h not in out:
            out.append(h)
    return out
