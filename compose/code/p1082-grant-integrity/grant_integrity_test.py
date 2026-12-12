#!/usr/bin/env python3
"""Arnes de `grant_integrity` — pase 44 (`p1082`).

Corre OFFLINE contra `fixtures/`, que son los BYTES REALES servidos por cada
repositorio el 2026-12-12 (los hosts pueden quedar bloqueados; el arnes no debe
depender de la red). Regla de esta KB: EJECUTAR el arnes, no leerlo.

  python3 -I grant_integrity_test.py     ->  exit 0 y "N/N en verde"
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)          # `-I` quita el dir del script de sys.path
import grant_integrity as G

FX = os.path.join(HERE, 'fixtures')
def fx(n, as_bytes=True):
    with open(os.path.join(FX, n), 'rb') as f:
        b = f.read()
    return b if as_bytes else b.decode('utf-8', 'replace')

OK = FAIL = 0
def check(label, got, want):
    global OK, FAIL
    if got == want:
        OK += 1
    else:
        FAIL += 1
        print('  FAIL %-66s got=%r want=%r' % (label, got, want))

# ---------------------------------------------------------------------------
# 1. CONSTANTES. La concesion Apache-2.0 es la MISMA en cuatro dueños
#    independientes con CUATRO tamaños crudos distintos.
# ---------------------------------------------------------------------------
for n, raw in [('apache-2.0-canonico-kubernetes.txt', 11358),
               ('apache-2.0-canonico-grpc.txt', 30191),
               ('apache-2.0-canonico-ideas.txt', 11558)]:
    b = fx(n)
    check('raw size %s' % n, len(b), raw)
    g = G.grant(b)
    check('grant size %s' % n, len(g.encode()), G.APACHE20_GRANT[0])
    check('grant hash %s' % n, G.sha12(g), G.APACHE20_GRANT[1])
    check('veredicto CANONICO %s' % n, G.apache_integrity(b)[0], 'CANONICO')

# 🔴 LA PRUEBA DE QUE EL TAMAÑO NO PRUEBA NADA: 11.358 vs 30.191 vs 11.558 B
#    crudos, UNA sola concesion. Un censo por tamaño de fichero los separaria.
check('tres tamaños crudos distintos -> una concesion',
      len({len(fx(n)) for n in ['apache-2.0-canonico-kubernetes.txt',
                                'apache-2.0-canonico-grpc.txt',
                                'apache-2.0-canonico-ideas.txt']}), 3)
check('...y un solo hash de concesion',
      len({G.sha12(G.grant(fx(n))) for n in ['apache-2.0-canonico-kubernetes.txt',
                                             'apache-2.0-canonico-grpc.txt',
                                             'apache-2.0-canonico-ideas.txt']}), 1)

# ---------------------------------------------------------------------------
# 2. LA ESTIRPE DEEPTUTOR: tres mutaciones EN EL TEXTO NORMATIVO.
# ---------------------------------------------------------------------------
dt = fx('apache-2.0-deeptutor-MUTADO.txt')
v, muts, gh = G.apache_integrity(dt)
check('DeepTutor veredicto', v, 'MUTADO-ESTIRPE-DEEPTUTOR')
check('DeepTutor nº de mutaciones normativas', len(muts), 3)
check('DeepTutor mutaciones exactas', sorted(muts),
      sorted(['§1 Contribution', '§1 Contributor', '§4(d) NOTICE']))
check('DeepTutor concesion != canonica', gh[1] == G.APACHE20_GRANT[1], False)
check('DeepTutor concesion fijada', (gh[0], gh[1]), (9992, '4c0ec2ec1571'))
check('DeepTutor lleva la marca del apendice',
      G.DEEPTUTOR_APPENDIX_MARK in dt.decode(), True)
# el detector de GitHub dice `Apache-2.0` LIMPIO sobre este fichero: el falso
# positivo es el motivo de existir de este modulo.

# 3. EL PORTADOR QUE REPARA. itembank restauro SOLO la mutacion §4(d) --la
#    unica con peso semantico-- y conserva las otras dos.
itb = fx('apache-2.0-itembank-REPARADO-4d.txt')
v2, muts2, gh2 = G.apache_integrity(itb)
check('itembank sigue siendo estirpe', v2, 'MUTADO-ESTIRPE-DEEPTUTOR')
check('itembank ya NO lleva la mutacion §4(d)', '§4(d) NOTICE' in muts2, False)
check('itembank nº de mutaciones', len(muts2), 2)
check('itembank esta MAS cerca de la canonica que su upstream',
      len(muts2) < len(muts), True)
# aritmetica: canonica 9.986 + 4 + 4 = 9.994
check('itembank concesion = canonica + los dos "the"', gh2[0], 9994)

# ---------------------------------------------------------------------------
# 4. ATRIBUCION (Apache-2.0 §4(a)/(c)). Dos portadores la despojaron y la API
#    los declara `Apache-2.0` limpios a los dos.
# ---------------------------------------------------------------------------
HKU = 'University of Hong Kong'
check('DeepTutor conserva atribucion', G.attribution_kept(dt, HKU)[0], True)
check('itembank conserva atribucion', G.attribution_kept(itb, HKU)[0], True)
skat = fx('apache-2.0-skat-SIN-ATRIBUCION.txt')
keep, lines = G.attribution_kept(skat, HKU)
check('Skat despoja la atribucion', keep, False)
check('Skat no deja NINGUNA linea de copyright', lines, [])
me = fx('apache-2.0-mastereverything-ATRIBUCION-SUSTITUIDA.txt')
keep2, lines2 = G.attribution_kept(me, HKU)
check('master-everything despoja al titular', keep2, False)
check('...y pone la suya', len(lines2), 1)
check('...concesion intacta pese al despojo',
      G.sha12(G.grant(me)), G.sha12(G.grant(dt)))
# 📌 LA LECCION: la concesion puede ser byte-identica y el fichero incumplir.
#    Hay que comprobar CONCESION **y** ATRIBUCION. Son dos preguntas.

# ---------------------------------------------------------------------------
# 5. AGPL-3.0 Y EL DELTA QUE NO SE LOCALIZA (`G1081-9`, cerrada).
# ---------------------------------------------------------------------------
mast = fx('agpl-3.0-canonico-mastodon.txt')
frap = fx('agpl-3.0-frappe-DESANGRADO.txt')
check('AGPL-3 crudo canonico (constante heredada de p1081 REPRODUCIDA)',
      (len(mast), G.sha12(mast)), G.AGPL30_RAW)
check('frappe/lms es 627 B MENOS', len(mast) - len(frap), 627)
check('frappe/lms colapsa a la canonica', G.agpl_integrity(frap)[0],
      'CANONICO-INVARIANTE')
check('mastodon colapsa a la canonica', G.agpl_integrity(mast)[0],
      'CANONICO-INVARIANTE')
check('el delta de frappe ES de formato', G.delta_is_whitespace(frap, mast), True)
# control NEGATIVO del mismo test: un delta de 50 B que NO es de formato.
check('el delta de DeepTutor NO es de formato',
      G.delta_is_whitespace(dt, fx('apache-2.0-canonico-kubernetes.txt')), False)
check('misma cuenta de lineas pese a los 627 B',
      len(mast.decode().split('\n')) == len(frap.decode().split('\n')), True)
# 📌 627 == el total de blancos de SANGRIA de la canonica. El delta no vive en
#    ninguna seccion: esta repartido por toda linea sangrada.

# 6. ChatTutor: TRES bytes de `http:`->`https:`, la MISMA clase de mutacion que
#    p1081 midio en `claroline/Claroline`. Reproduccion en repo independiente.
chat = fx('agpl-3.0-chattutor-HTTPS.txt')
check('ChatTutor es AGPL-3 por bytes', G.classify(chat)[0], 'AGPL-3.0')
check('ChatTutor NO es la canonica', G.agpl_integrity(chat)[0], 'DISTINTO')
check('ChatTutor difiere en 3 B colapsados',
      len(G.collapse(chat).encode()) - len(G.collapse(mast).encode()), 3)
check('ChatTutor no deja http://www.gnu.org',
      G.collapse(chat).count('http://www.gnu.org'), 0)
check('ChatTutor pone https://www.gnu.org x2',
      G.collapse(chat).count('https://www.gnu.org'), 2)
check('canonica tiene http://www.gnu.org x2',
      G.collapse(mast).count('http://www.gnu.org'), 2)
# 📌 `G1081-3` CERRADA POR DIFERENCIAL: Claroline lleva ESTA misma mutacion de
#    3 B y la API dice `NOASSERTION`; ChatTutor la lleva y la API dice
#    `AGPL-3.0` LIMPIO. Luego los 3 B de https NO son el disparador: lo es el
#    titulo propio de 93 B de Claroline. Confirmado SIN sondear el detector.

# ---------------------------------------------------------------------------
# 7. REGRESION — los tres defectos que el arnes de p1081 cazo, y el PROPIO de
#    p1082. No se borran: se vuelven aserciones.
# ---------------------------------------------------------------------------
# (a) un puntero en prosa NO es un texto de licencia aunque nombre dos.
ptr = fx('puntero-en-prosa.md')
check('puntero en prosa -> NO-ES-LICENCIA', G.classify(ptr)[0], 'NO-ES-LICENCIA')
check('...y nombra MPL', 'mozilla public license' in ptr.decode().lower(), False)
check('...pero si nombra Apache', 'apache' in ptr.decode().lower(), True)
# (b) GPL-3.0 nombra la LGPL y la AGPL DENTRO DE SI: no debe clasificar como
#     ninguna de las dos (defecto heredado de `technology` pase 38).
moodle = fx('gpl-3.0-moodle.txt')
check('moodle COPYING.txt -> GPL', G.classify(moodle)[0], 'GPL')
check('...NO LGPL', G.classify(moodle)[0] == 'LGPL', False)
check('...NO AGPL', G.classify(moodle)[0] == 'AGPL-3.0', False)
# 🥇🥇🥇 ESTA ASERCION FALLO EN LA PRIMERA EJECUCION Y EL FALLO ES EL HALLAZGO
#     TRANSVERSAL DEL PASE, REPRODUCIDO DENTRO DE MI PROPIO ARNES.
#     El texto de GPL-3.0 SI nombra la LGPL, pero lo parte un salto de linea:
#         "...use the GNU Lesser General\nPublic License instead of this License."
#     luego `'lesser general public license' in texto_crudo` es **False**.
#     Es EXACTAMENTE el defecto que hace que la frase mutada de DeepTutor
#     devuelva 3 en vez de 76 en `search/code`: una frase que CRUZA UN SALTO DE
#     LINEA es invisible a la busqueda por subcadena. DOS instrumentos
#     independientes (el indice de GitHub y el operador `in` de Python), el
#     MISMO punto ciego, la MISMA causa y la MISMA cura: colapsar primero.
check('CRUDO: la LGPL parece NO estar nombrada (el punto ciego)',
      'lesser general public license' in moodle.decode().lower(), False)
check('COLAPSADO: la LGPL SI esta nombrada (la cura)',
      'lesser general public license' in G.collapse(moodle).lower(), True)
check('y el salto de linea es la causa exacta',
      'Lesser General\nPublic License' in moodle.decode(), True)
check('...y SI nombra la AGPL (esta en una sola linea, por eso no fallaba)',
      'affero' in moodle.decode().lower(), True)
check('la AGPL se nombra 3 veces en un GPL-3',
      moodle.decode().count('Affero'), 3)
# Corolario operativo: TODA prueba de subcadena sobre un documento legal
# ajustado a 72 columnas debe correr contra el texto COLAPSADO.
check('regla: colapsar hace visible lo que el ajuste de linea esconde',
      ('lesser general public license' in G.collapse(moodle).lower())
      and not ('lesser general public license' in moodle.decode().lower()), True)
# (c) `classify` acepta bytes Y str (un lector de raw trae bytes).
check('classify(bytes) == classify(str)',
      G.classify(moodle)[0], G.classify(moodle.decode())[0])
check('grant(bytes) == grant(str)',
      G.sha12(G.grant(dt)), G.sha12(G.grant(dt.decode())))
# (d) DEFECTO PROPIO DE p1082: CC0 no concede, RENUNCIA. Antes del parche este
#     fixture devolvia `NO-ES-LICENCIA` y la API tenia razon, no yo.
cc0 = fx('cc0-1.0-genmentor.txt')
check('CC0 es un fichero de licencia', G.has_operative_clause(cc0), True)
check('CC0 clasifica como CC0/CC', G.classify(cc0)[0], 'CC0/CC')
check('CC0 no finge ser MIT', G.classify(cc0)[0] == 'MIT', False)
# (e) MIT normal sigue funcionando.
check('OATutor -> MIT', G.classify(fx('mit-oatutor.txt'))[0], 'MIT')
# (f) fichero vacio.
check('vacio -> VACIO', G.classify(b'')[0], 'VACIO')
check('blancos -> VACIO', G.classify(b'   \n\n  ')[0], 'VACIO')

# ---------------------------------------------------------------------------
print()
print('%d/%d aserciones en verde' % (OK, OK + FAIL))
if FAIL:
    print('%d FALLOS' % FAIL)
    sys.exit(1)
print('exit 0')
