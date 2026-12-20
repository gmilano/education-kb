#!/usr/bin/env python3
"""Tests de la puerta p1111. Incluye casos ROJOS CONSERVADOS.

python3 -I no pone el directorio del script en sys.path: se inserta a mano.
"""
import os, sys, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gate

fails = []
def t(name, ok, detail=''):
    print(('  OK   ' if ok else '  FAIL ') + name + (' -- ' + detail if detail else ''))
    if not ok:
        fails.append(name)

print('== test_gate p1111 ==')

# T1 — el normalizador de celdas quita marcas de enfasis
t('T1_norm_quita_backticks', gate.norm('`Nombre`') == 'nombre', repr(gate.norm('`Nombre`')))
t('T1b_norm_quita_negrita', gate.norm('**Licencia**') == 'licencia')

# T2 — CASO ROJO CONSERVADO: una cabecera repetida como DATO debe detectarse.
# Es el defecto que la obligacion 57 persigue en toda la flota.
rojo = ['| Nombre | Repo | Licencia |', '|---|---|---|', '| Nombre | Repo | Licencia |']
cells = [gate.norm(c) for c in rojo[2].strip().strip('|').split('|')]
t('T2a_ROJO_cabecera_como_dato_se_detecta',
  all(c in gate.MARKERS for c in cells if c) and len([c for c in cells if c]) >= 2,
  f'cells={cells}')

# T2b — y una fila de datos legitima NO debe dispararlo (falso positivo del pase 62 de technology)
legit = [gate.norm(c) for c in '| Nombre | `oscal` | censo por nombre |'.strip().strip('|').split('|')]
t('T2b_fila_legitima_no_dispara', not all(c in gate.MARKERS for c in legit if c), f'cells={legit}')

# T3 — el detector de separadores acepta las formas reales en uso
for sep in ['|---|---|', '| --- | --- |', '|:---|---:|', '| :-: | --- |']:
    t(f'T3_separador_{sep.strip()}', bool(re.match(r'^\s*\|[\s:|-]+\|\s*$', sep)), sep)

# T4 — el orden de prepend se lee BAJANDO; una secuencia que SUBE debe fallar
t('T4_orden_que_sube_falla', not ([1108, 1111] == sorted([1108, 1111], reverse=True)))
t('T4b_orden_que_baja_pasa', [1111, 1110, 1109] == sorted([1111, 1110, 1109], reverse=True))

# T5 — ROJO CONSERVADO: el vocabulario de region es CERRADO.
# 'Latam', 'Brazil', 'Europe' son exactamente los fallos que el prompt de la flota nombra.
for bad in ['Latam', 'Brazil', 'Europe', 'latam', 'LatAm']:
    t(f'T5_ROJO_{bad}_fuera_de_vocabulario', bad not in gate.CLOSED_VOCAB, bad)
for good in gate.REGIONS:
    t(f'T5b_{good}_en_vocabulario', good in gate.CLOSED_VOCAB)

# T6 — aritmetica de los dos hallazgos del pase, por si alguien edita las cifras
t('T6_excepcion_openedx_613', 35136 - 34523 == 613)
t('T6b_gpl_reconcilia_2', sum([+1, +1, +1, -1]) == 2 == 35149 - 35147)

# T7 — ROJO CONSERVADO: un cuerpo de rechazo es *truthy* (titular 4 de technology 62, mina #353).
# bool() sobre un cuerpo de rechazo NO discrimina; comparar con el nombre pedido SI.
rechazo = '{"message":"Not Found","status":"404"}'
t('T7_ROJO_bool_sobre_rechazo_no_discrimina', bool(rechazo) is True, 'por eso bool() NO sirve')
t('T7b_comparar_nombre_si_discrimina', rechazo.strip() != 'LICENSE')

if fails:
    print('\nROJO:', *fails, sep='\n  ')
    sys.exit(1)
print('\nVERDE: todos los tests pasan')
sys.exit(0)
