"""Puerta del pase 80 (`p1118`). Se ESCRIBE Y SE EJECUTA.

Controles NEGATIVOS incluidos (reproducen EN ROJO un defecto conocido si se quita el arreglo):
  F1 — `#396` (NUEVO en este pase): el clasificador por MARCADOR de comentario pierde la
       cabecera de `chat.js` de `chamilo`, que es la UNICA restriccion que el `p1117` demostro.
  F2 — `#388` (`Notice.js`): un patron sobre el NOMBRE del fichero clasifica `license.js`,
       `licenses.json` y `license_manager.feature` como concesiones. Son CODIGO.
  F3 — texto de la PROPIA GPL («allowed only occasionally and noncommercially») contado como
       restriccion: es un PERMISO. Sin la exclusion, el censo INVIERTE la verdad en `chamilo`.
  F4 — `curl -sI` como prueba de existencia: devuelve `403` para VIVO y para INEXISTENTE.
       El enunciado del disparo ordena este operador; en esta sesion tiene CERO bits.
  F5 — `#387` (anclar de mas): un fichero minificado tiene TODO el contenido en la linea 1, asi
       que «linea <= 30» lo mete entero en la region de cabecera. La posicion sola tampoco basta.
"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate

G, R = 0, 0
def ok(cond, label):
    global G, R
    if cond: G += 1; print(f'  \033[32mVERDE\033[0m  {label}')
    else:    R += 1; print(f'  \033[31mROJO \033[0m  {label}')

SNAP = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'snapshot.json'), encoding='utf-8'))

# ---- La linea real de `chamilo`, copiada del censo de este pase (linea 5 de chat.js) -------
CHATJS = ('non-commercial', 'public/main/inc/lib/javascript/chat/js/chat.js', 5,
          'This script may be used for non-commercial purposes only. For any')
GPL_PERMISSION = ('noncommercial', 'LICENSE', 271,
                  '    alternative is allowed only occasionally and noncommercially, and')
MOODLE_PICKER = ('noncommercial', 'public/lib/licenses.json', 38,
                 '      "fullname": "Creative Commons - NonCommercial 4.0 International",')
SUN_CONTRACT = ('internal use only', 'licenses/jta.license.txt', 7,
                '1.  LICENSE TO USE.  Sun grants you a non-exclusive and non-transferable license '
                'for the internal use only of')
API_IDIOM = ('internal use only', 'xmodule/modulestore/split_mongo/split.py', 412,
             '        internal use only, do not call from outside')

print('== A. El clasificador ve lo que DEBE ver ==')
ok(gate.classify_hit(*CHATJS[1:]) == 'HEADER_REGION',
   'A1 la cabecera de chat.js de chamilo se clasifica como HEADER_REGION (la verdad del p1117)')
ok(gate.classify_hit(*SUN_CONTRACT[1:]) == 'LICENCE_FILE',
   'A2 el contrato de Sun de Sakai se clasifica como LICENCE_FILE')
ok(gate.classify_hit(*API_IDIOM[1:]) == 'CODE_BODY',
   'A3 el modismo de visibilidad de API NO es restriccion (CODE_BODY)')
ok(gate.classify_hit(*GPL_PERMISSION[1:]) == 'BENIGN',
   'A4 el texto de permiso de la GPL se excluye como BENIGN')

print('== B. CONTROLES NEGATIVOS: cada uno reproduce un defecto conocido ==')
ok(gate.classify_hit_BROKEN_marker(*CHATJS[1:]) == 'CODE_BODY',
   'F1 (#396) el clasificador por MARCADOR pierde chat.js -> defecto reproducido')
ok(gate.classify_hit_BROKEN_marker(*CHATJS[1:]) != gate.classify_hit(*CHATJS[1:]),
   'F1b y el arreglo lo CORRIGE: los dos clasificadores discrepan en el caso que importa')
ok(gate.LICENCE_PATH.search(MOODLE_PICKER[1]) is not None and
   gate.classify_hit(*MOODLE_PICKER[1:]) == 'BENIGN',
   'F2 (#388) licenses.json casa por NOMBRE pero el filtro de selector lo descarta')
_LJS = ('cms/static/js/views/license.js', 29, "name: gettext('Noncommercial'),")
ok(gate.LICENCE_PATH.search(_LJS[0]) is not None and gate.classify_hit(*_LJS) == 'BENIGN',
   'F2b el defecto de RUTA sigue vivo (license.js casa el patron de nombre) y lo que lo rescata '
   'es el filtro de CONTENIDO, no la ruta -> si se quita el filtro, el defecto #388 vuelve')
ok(gate.is_benign_boilerplate(GPL_PERMISSION[3]),
   'F3 el permiso de la GPL se reconoce como boilerplate benigno')
ok(gate.classify_hit('lib/vis/dist/vis.js.map', 1, '{"version":3,"sources":[...]}') == 'HEADER_REGION',
   'F5 (#387) un minificado mete TODO en la region de cabecera -> la posicion sola no basta')

print('== C. El operador de existencia ==')
L = SNAP['liveness']
ok(L['curl_head_alive'] == L['curl_head_dead'] == 403,
   'C1 curl -sI devuelve EL MISMO codigo para repo vivo y repo inexistente')
obs = [(403, True, True)] * 5 + [(403, False, False)] * 2
bits_curl, bits_ls = gate.discriminating_power(obs)
ok(bits_curl == 0, 'F4 curl NO separa vivo de muerto: poder discriminante = 0')
ok(bits_ls == 1, 'C2 git ls-remote SI separa: 5 vivos / 2 muertos, 7 de 7')
ok(gate.liveness(403, True) == 'ALIVE' and gate.liveness(403, False) == 'DEAD',
   'C3 el veredicto se toma por ls-remote, NO por el codigo HTTP')

print('== D. La constante MIT del p1117, FUERA DE MUESTRA ==')
for r in SNAP['mit_constant']:
    ok(gate.mit_size(r['holder']) == r['bytes'],
       f"D {r['slug']}: 1057 + len('{r['holder']}') = {r['bytes']} B EXACTO")

print('== E. Lo que el censo adjudicado dice de verdad ==')
ok(SNAP['classifier_marker_rule_trees'] == 1 and
   SNAP['classifier_position_rule_trees'] == 8 and
   SNAP['classifier_hand_adjudicated_trees'] == 2,
   'E1 el MISMO corpus da 1, 8 o 2 arboles segun el CLASIFICADOR (80-L2)')
ok(sorted(SNAP['adjudicated_restricted_trees']) == ['chamilo/chamilo-lms', 'sakaiproject/sakai'],
   'E2 arboles con restriccion embarcada = 2 de 10, y NINGUNO es nuevo (80-P1 FALLA)')
ok(SNAP['istack']['family'] == 'BSD-3-Clause' and SNAP['istack']['http'] == 200,
   'E3 G1117-4 cierra BENIGNA: istack es BSD-3-Clause, leida en bytes')

print('== F. Companion-Space (G1116-6), cerrada tras cuatro pases ==')
C = SNAP['companion_space']
ok(len(C['families']) == 5,
   f"F6 la raiz declara UNA licencia y los assets llevan {len(C['families'])} familias")
ok(C['territorial_excluded'] == 124,
   'F7 124 assets con EXCLUSION TERRITORIAL (MiniMax H3: EU/UK/KR/US excluidos)')
ok(C['redistribution']['false'] == 487 and C['asset_rows'] == 1058,
   'F8 487 de 1058 assets (46,0 %) marcados allow_redistribution: false')
ok(SNAP['companion_52_resolved']['allow_redistribution'] is True,
   'F9 los 52 manifiestos dicen true mientras el indice dice false: CONTRADICCION interna')

print('== G. AGPL-3.0: referencia no es concesion ==')
ok(SNAP['agpl_full_bytes'] > 30 * SNAP['human_skill_tree_licence_bytes'],
   f"G1 34.522 B (AGPL completo) vs 1.134 B: factor {SNAP['agpl_full_bytes']//SNAP['human_skill_tree_licence_bytes']}x")

print(f'\n==== RESULTADO: {G} VERDES / {R} ROJOS ====')
sys.exit(1 if R else 0)
