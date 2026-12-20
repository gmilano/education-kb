"""Asertos de la puerta `p1094`. Los casos ROJOS se CONSERVAN escritos.

🔴 `D11` de `p1093` acatado: este fichero NO llama a `sys.exit()` antes del final.
El recuento se imprime UNA vez, al terminar, y se compara contra `ESPERADOS`.
Una suite que emite verde sin ejecutar sus asertos es el peor defecto de la flota.
"""
import importlib.util, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

g91 = _load('g91', os.path.join(HERE, '..', 'p1091-federation-axis', 'gate.py'))
G   = _load('g94', os.path.join(HERE, 'gate.py'))

ESPERADOS = 48
ok = 0; fail = []

def check(etiqueta, got, want):
    global ok
    if got == want:
        ok += 1
    else:
        fail.append(f'{etiqueta}: obtenido {got!r}, esperado {want!r}')

# ---- A. RFC 2606 / 6761 ----------------------------------------------------
check('A1 client.example reservado',       G.rfc_reserved('client.example'), True)
check('A2 x.example reservado',            G.rfc_reserved('x.example'), True)
check('A3 foo.test reservado',             G.rfc_reserved('foo.test'), True)
check('A4 bar.invalid reservado',          G.rfc_reserved('bar.invalid'), True)
check('A5 host real NO reservado',         G.rfc_reserved('siga.cps.sp.gov.br'), False)
# 🔴 ROJO CONSERVADO: `example.com` NO lleva TLD reservado; lo caza `p1091`, no R1.
# Si alguien "repara" R1 para que lo cace, duplicará la regla y ocultará quién decide.
check('A6 example.com NO es TLD reservado', G.rfc_reserved('example.com'), False)
check('A7 .example con punto final',       G.rfc_reserved('x.example.'), True)
try:
    G.rfc_reserved('');  check('A8 vacío lanza', 'no lanzó', 'ValueError')
except ValueError:
    check('A8 vacío lanza', 'ValueError', 'ValueError')

# ---- B. metadato de dependencias -------------------------------------------
check('B1 package-lock',  G.dependency_metadata('/r/package-lock.json'), True)
check('B2 pnpm-lock',     G.dependency_metadata('/r/pnpm-lock.yaml'), True)
check('B3 go.sum',        G.dependency_metadata('/r/go.sum'), True)
check('B4 Gemfile.lock mayúsculas', G.dependency_metadata('/r/Gemfile.lock'), True)
# 🔴 ROJO CONSERVADO: `package.json` SÍ es del autor. Excluirlo borraría
# configuración legítima. La frontera es el FICHERO DE BLOQUEO, no el `.json`.
check('B5 package.json NO es metadato', G.dependency_metadata('/r/package.json'), False)
check('B6 src .js no es metadato', G.dependency_metadata('/r/src/a.js'), False)
try:
    G.dependency_metadata(''); check('B7 vacío lanza', 'no lanzó', 'ValueError')
except ValueError:
    check('B7 vacío lanza', 'ValueError', 'ValueError')

# ---- C. host de documentación multilingüe ----------------------------------
check('C1 school.edu (inglés, ya conocido)', G.doc_host('school.edu'), True)
check('C2 instituicao.edu (portugués)',      G.doc_host('api.tutor.instituicao.edu'), True)
check('C3 escuela.edu (español)',            G.doc_host('mi.escuela.edu'), True)
check('C4 universidade.edu.br',              G.doc_host('universidade.edu.br'), True)
check('C5 sekolah.sch.id (indonesio)',       G.doc_host('app.sekolah.sch.id'), True)
check('C6 kampus.ac.id (indonesio)',         G.doc_host('kampus.ac.id'), True)
# 🔴 ROJOS CONSERVADOS: campus REALES que NO deben caer como documentación.
check('C7 campus real brasileño',  G.doc_host('siga.cps.sp.gov.br'), False)
check('C8 campus real colombiano', G.doc_host('sia.unal.edu.co'), False)
check('C9 campus real mexicano',   G.doc_host('aulavirtual.unam.mx'), False)
check('C10 supabase del autor',    G.doc_host('biijnyhamoyzanriocil.supabase.co'), False)
# 🔴 ROJO CONSERVADO Y ES EL MÁS CARO: exigir las DOS condiciones. Una raíz de
# documentación con TLD de gobierno NO es documentación.
check('C11 escuela.gov.co NO es doc', G.doc_host('escuela.gov.co'), False)
# 🔴 ROJO CONSERVADO: subcadena NO, etiqueta SÍ. `preescuela` no es `escuela`.
# Es el defecto `D6` de `p1093` (`upc` casando `upct`), evitado por construcción.
check('C12 subcadena no basta', G.doc_host('preescuela.edu'), False)
try:
    G.doc_host(None); check('C13 None lanza', 'no lanzó', 'ValueError')
except ValueError:
    check('C13 None lanza', 'ValueError', 'ValueError')

# ---- D. clasificador compuesto ---------------------------------------------
P = g91.classify_hostpin
check('D1 funding en lockfile -> DEP_NOISE',
      G.classify_host_repaired('feross.org', '/r/package-lock.json', P), G.DEP_NOISE)
check('D2 .example en test -> PLACEHOLDER',
      G.classify_host_repaired('client.example', '/r/test/harness.ts', P), G.PLACEHOLDER)
check('D3 doc host pt -> PLACEHOLDER',
      G.classify_host_repaired('api.tutor.instituicao.edu', '/r/mensagem.js', P), G.PLACEHOLDER)
check('D4 campus real -> REAL_INSTANCE',
      G.classify_host_repaired('siga.cps.sp.gov.br', '/r/src/g.js', P), G.REAL_INSTANCE)
check('D5 supabase del autor -> REAL_INSTANCE',
      G.classify_host_repaired('biijnyhamoyzanriocil.supabase.co', '/r/src/breno.ts', P), G.REAL_INSTANCE)
# 🔴 ROJO CONSERVADO: `p1091` conserva autoridad sobre lo que ya sabía (`D7`).
check('D6 localhost sigue PLACEHOLDER',
      G.classify_host_repaired('localhost', '/r/src/a.js', P), G.PLACEHOLDER)
check('D7 github.com sigue PRODUCT',
      G.classify_host_repaired('github.com', '/r/src/a.js', P), G.PRODUCT)
# 🔴 ROJO CONSERVADO: el mismo host REAL en un lockfile sigue siendo ruido de
# dependencias. La procedencia manda sobre el literal.
check('D8 host real en lockfile -> DEP_NOISE',
      G.classify_host_repaired('siga.cps.sp.gov.br', '/r/package-lock.json', P), G.DEP_NOISE)

# ---- E. R4: el resolutor es ciego aquí -------------------------------------
check('E1 R4 declarado', G.RESOLVER_IS_BLIND, True)


# ---- F. R5: terceros empaquetados y dominio de validez ---------------------
check('F1 vendor/', G.vendored('public/vendor/jquery/jquery.js'), True)
check('F2 node_modules', G.vendored('node_modules/x/y.js'), True)
check('F3 minificado', G.vendored('src/app.min.js'), True)
check('F4 assets/', G.vendored('assets/plugins/chart.js'), True)
# 🔴 ROJOS CONSERVADOS: el codigo del autor NO es vendored.
check('F5 src propio', G.vendored('src/breno.ts'), False)
check('F6 raiz propia', G.vendored('agente.py'), False)
# 🔴 ROJO CONSERVADO: `vendor` como ULTIMO segmento es el FICHERO, no un directorio.
check('F7 fichero llamado vendor', G.vendored('src/vendor'), False)
check('F8 eje aplicable a conector', G.axis_applicable(30, 3)[0], True)
check('F9 eje NO aplicable si satura', G.axis_applicable(30, 164)[0], False)
check('F10 eje NO aplicable a app grande', G.axis_applicable(900, 5)[0], False)
try:
    G.vendored(''); check('F11 vacio lanza', 'no lanzo', 'ValueError')
except ValueError:
    check('F11 vacio lanza', 'ValueError', 'ValueError')

print(f'{ok}/{ok + len(fail)} asertos en verde (esperados {ESPERADOS})')
for f in fail:
    print('  🔴', f)
if ok + len(fail) != ESPERADOS:
    print(f'  🔴 RECUENTO: se ejecutaron {ok + len(fail)} asertos, no {ESPERADOS} — D11')
