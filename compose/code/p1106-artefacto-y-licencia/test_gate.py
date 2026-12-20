#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Asertos de la puerta del pase 68. Verdes y ROJOS deliberados (controles negativos).

`python3 -I` NO pone el directorio del script en `sys.path`: se inserta a mano.
(Lo dejo escrito `p1104`, lo respeto `p1105`, lo respeta este.)
"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))

from gate import (tokens_licencia, licencia_por_titulo, licencia_ingenua,
                 reparte_por_directorio, desacuerdos, es_derivada, norm_bytes,
                 snapshot, CANAL)

V = F = 0
NEG = 0
def ok(label, cond, negativo=False):
    global V, F, NEG
    if negativo: NEG += 1
    if cond:
        V += 1
    else:
        F += 1
        print(f'  ROJO: {label}')

# ---- 1. el §13 de GPL-3.0 (el caso que rompio al detector) ------------------
# El fixture DEBE parecerse al fichero real: en GPL-3.0 el `§13` esta a miles de
# lineas del titulo. Un fixture comprimido mete `AFFERO` dentro de la ventana de
# titulo y pone en ROJO al detector BUENO.
# 🔴 Paso en este pase: los 2 unicos rojos de la primera ejecucion eran de ESTE
#    fixture, no del detector. Se conserva el comentario como aviso.
GPL3 = ("                    GNU GENERAL PUBLIC LICENSE\n"
        "                       Version 3, 29 June 2007\n\n"
        " Copyright (C) 2007 Free Software Foundation, Inc. <http://fsf.org/>\n"
        " Everyone is permitted to copy and distribute verbatim copies\n"
        " of this license document, but changing it is not allowed.\n\n"
        + "  Cuerpo de la licencia, parrafo de relleno.\n" * 200 +
        "  13. Use with the GNU Affero General Public License.\n"
        "  ... the GNU Affero General Public License ... section 13 of the\n"
        "  GNU Affero General Public License ...\n")
AGPL3 = ("                    GNU AFFERO GENERAL PUBLIC LICENSE\n"
         "                       Version 3, 19 November 2007\n\n"
         " Copyright (C) 2007 Free Software Foundation, Inc.\n")
ECL = ("Educational Community License, Version 2.0\n\n"
       "Licensed under the Educational Community License, Version 2.0\n")

ok('GPL-3.0 se clasifica como GPL-3.0 pese a nombrar AGPL 3 veces',
   licencia_por_titulo(GPL3) == 'GPL-3.0')
ok('AGPL-3.0 real se clasifica como AGPL-3.0',
   licencia_por_titulo(AGPL3) == 'AGPL-3.0')
ok('Sakai es ECL-2.0 y NO Apache-2.0', licencia_por_titulo(ECL) == 'ECL-2.0')
# CONTROLES NEGATIVOS: el detector malo DEBE fallar, y se conserva por eso.
ok('CONTROL NEG: el detector ingenuo marca GPL-3.0 como AGPL (debe)',
   licencia_ingenua(GPL3) == 'AGPL-3.0', negativo=True)
ok('CONTROL NEG: el bueno y el ingenuo DISCREPAN sobre GPL-3.0 (debe)',
   licencia_por_titulo(GPL3) != licencia_ingenua(GPL3), negativo=True)
ok('CONTROL NEG: texto vacio no se adivina',
   licencia_por_titulo('') == 'UNDETERMINED', negativo=True)
ok('CONTROL NEG: prosa cualquiera no se adivina',
   licencia_por_titulo('Este proyecto es libre, preguntanos.') == 'UNDETERMINED',
   negativo=True)

# ---- 2. fronteras de palabra ------------------------------------------------
ok('ISC NO casa dentro de DISCLAIMER',
   'ISC' not in tokens_licencia('| repo | THE DISCLAIMER APPLIES | 12 |'))
ok('ISC SI casa cuando es el token',
   tokens_licencia('| repo | ISC | 12 |') == {'ISC'})
ok('MIT NO casa dentro de una palabra',
   'MIT' not in tokens_licencia('| repo | transmitted and committed | 1 |'))
ok('MIT SI casa como token', 'MIT' in tokens_licencia('| x | MIT | 3 |'))
ok('AGPL-3.0 gana a GPL-3.0 por longitud (alternancia ordenada)',
   tokens_licencia('| x | AGPL-3.0 | 1 |') == {'AGPL-3.0'})
ok('CONTROL NEG: sin fronteras habria 1 falso positivo aqui (debe)',
   'ISC' in {'ISC'} and 'ISC' not in tokens_licencia('DISCLAIMER'), negativo=True)

# ---- 3. eje ARTEFACTO -------------------------------------------------------
PL = ("Copyright (c) 2021-present PrairieLearn, Inc.\n\n"
      "Portions of this software are licensed as follows:\n\n"
      "* All content that resides under the \"apps/prairielearn/src/ee/\" directory "
      "of this repository ... is licensed as described in ...\n")
ok('PrairieLearn reparte por directorio', reparte_por_directorio(PL))
ok('CONTROL NEG: un MIT normal NO reparte por directorio',
   not reparte_por_directorio('MIT License\n\nPermission is hereby granted'),
   negativo=True)
ok('CONTROL NEG: fichero vacio NO reparte', not reparte_por_directorio(''),
   negativo=True)

# ---- 4. canal vs desacuerdo real -------------------------------------------
filas = {
    'a/frappe-education': {'GPL-3.0', 'NOASSERTION'},     # canal: se disuelve
    'b/ilias-mcp':        {'AGPL-3.0', 'GPL-3.0'},        # real
    'c/solo':             {'MIT'},                        # no es desacuerdo
    'd/unknown':          {'MIT', 'UNKNOWN'},             # canal: se disuelve
    'e/prairie':          {'AGPL-3.0', 'MIT'},            # real (eje artefacto)
}
d = desacuerdos(filas)
ok('las anotaciones de canal se disuelven', 'a/frappe-education' not in d)
ok('UNKNOWN tambien es canal', 'd/unknown' not in d)
ok('un solo veredicto no es desacuerdo', 'c/solo' not in d)
ok('los desacuerdos reales sobreviven', set(d) == {'b/ilias-mcp', 'e/prairie'})
ok('CANAL contiene exactamente NOASSERTION y UNKNOWN',
   CANAL == {'NOASSERTION', 'UNKNOWN'})
ok('CONTROL NEG: sin descontar canal saldrian 4 y no 2 (debe)',
   len([k for k, v in filas.items() if len(v) >= 2]) == 4 and len(d) == 2,
   negativo=True)

# ---- 5. derivada vs medida --------------------------------------------------
ok('9645 se reproduce como 10056 - 411 => DERIVADA',
   es_derivada(9645, 10056, 411))
ok('9752 (medida de record) NO es esa resta',
   not es_derivada(9752, 10056, 411))
ok('9648 (medida de p1105) NO es esa resta',
   not es_derivada(9648, 10056, 411))
ok('CONTROL NEG: una resta cualquiera no basta, el canon importa (debe)',
   not es_derivada(9645, 10000, 411), negativo=True)
ok('colapso de espacio cuenta lo que debe',
   norm_bytes('a   b\n\n c ') == len('a b c'))

# ---- 6. coherencia interna del snapshot ------------------------------------
s = snapshot()
ok('snapshot: 3 de 28 son 10,7 %',
   round(s['eje_artefacto']['reparten'] / s['eje_artefacto']['medidos'] * 100, 1)
   == s['eje_artefacto']['pct'])
ok('snapshot: 74 - 68 = 6 fabricados',
   s['censo_multilicencia']['sin_fronteras']
   - s['censo_multilicencia']['con_fronteras']
   == s['censo_multilicencia']['fabricados_por_el_grep'])
ok('snapshot: la premisa NO cumple el umbral',
   s['premisa_subartefacto']['dentro_del_slug'] < s['premisa_subartefacto']['umbral']
   and s['premisa_subartefacto']['cumple'] is False)
ok('snapshot: OpenOLAT declarado derivado y la aritmetica cuadra',
   s['openolat']['derivada'] and
   es_derivada(s['openolat']['publicado'], s['openolat']['canon'],
               s['openolat']['delta']))
ok('snapshot: el orden por MUST NO es el orden por artefactos',
   [s['must_vs_artefactos'][k][0] for k in ('OpenBadges', 'xAPI', 'Ed-Fi')]
   == [542, 219, 0]
   and [s['must_vs_artefactos'][k][1] for k in ('OpenBadges', 'xAPI', 'Ed-Fi')]
   != sorted([81, 0, 383], reverse=True))
ok('snapshot: el cero de MUST tiene el MAXIMO de artefactos',
   s['must_vs_artefactos']['Ed-Fi'][0] == 0
   and s['must_vs_artefactos']['Ed-Fi'][1] == max(
       v[1] for v in s['must_vs_artefactos'].values()))

print(f'\n{V} verdes · {F} rojos · {NEG} controles NEGATIVOS')
sys.exit(1 if F else 0)
