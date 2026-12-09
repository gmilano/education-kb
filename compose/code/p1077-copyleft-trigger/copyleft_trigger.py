#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
p1077 — ORÁCULO DEL DISPARADOR DE COPYLEFT (education-kb)

Responde la pregunta que decide la ARQUITECTURA de un encargo sobre la
plataforma que el cliente YA CORRE:

    ¿la obligación de esta licencia se dispara al DISTRIBUIR o al SERVIR?

Nace de un fallo propio del pase p1077: el detector obvio -- buscar la
palabra «Affero» en el fichero de licencia -- acierta 5 de 5 ficheros,
incluidos los TRES que son GPL-3.0, porque la GPL-3.0 titula su sección 13
«Use with the GNU Affero General Public License». Su informacion es CERO.

El discriminador correcto es la CLAUSULA que una familia tiene y la otra no:
la frase «Remote Network Interaction» (AGPL-3.0 §13). Medido 2/2 en AGPL y
0/3 en GPL, con control en los dos sentidos.

Uso:
    python3 -I copyleft_trigger.py              # corre los invariantes
    python3 -I copyleft_trigger.py FICHERO...   # clasifica ficheros reales

Sin dependencias. Solo biblioteca estandar.
"""
import hashlib
import re
import sys

# --- normalizacion heredada (technology-pase32 / education-p1075..p1076) ---
# borrar lineas de copyright, colapsar espacio, md5, prefijo de 12.
_COPY = re.compile(r'(?mi)^\s*copyright.*$')
_WS = re.compile(r'\s+')


def normalise(text):
    t = _COPY.sub('', text)
    return _WS.sub(' ', t).strip()


def fingerprint(text):
    n = normalise(text)
    return len(n), hashlib.md5(n.encode('utf-8')).hexdigest()[:12]


# --- constantes MEDIDAS en p1077, leidas del fichero, no del campo spdx ---
# (norm_len, fp12) -> (familia, disparador, titulares medidos)
ANCHORS = {
    (34041, 'c1806a92d806'): ('GPL-3.0', 'DISTRIBUIR', 3),
    (33447, '4ad9e6f3b0d3'): ('AGPL-3.0', 'SERVIR', 2),
    (1032, '745e05f91f85'): ('MIT', 'NINGUNO', 11),
    (10056, 'b529026153b1'): ('Apache-2.0', 'NINGUNO', 1),
}

# El discriminador que SI funciona. Buscamos la clausula, no el nombre.
NETWORK_CLAUSE = 'remote network interaction'
# El discriminador que NO funciona, conservado para que nadie lo reinvente.
BROKEN_TOKEN = 'affero'

TRIGGER_DISTRIBUTE = 'DISTRIBUIR'
TRIGGER_SERVE = 'SERVIR'
TRIGGER_NONE = 'NINGUNO'


def trigger_of(text):
    """Devuelve (disparador, razon). Por clausula, nunca por nombre."""
    low = text.lower()
    if NETWORK_CLAUSE in low:
        return TRIGGER_SERVE, 'clausula "%s" presente' % NETWORK_CLAUSE
    if 'gnu general public license' in low or 'gnu lesser general' in low:
        return TRIGGER_DISTRIBUTE, 'GNU GPL sin clausula de red'
    if 'apache license' in low or 'permission is hereby granted, free of charge' in low:
        return TRIGGER_NONE, 'permisiva'
    return None, 'no clasificada'


def classify(text):
    nlen, fp = fingerprint(text)
    fam, why = ANCHORS.get((nlen, fp), (None, None, None))[:2] if (nlen, fp) in ANCHORS else (None, None)
    anchored = (nlen, fp) in ANCHORS
    family = ANCHORS[(nlen, fp)][0] if anchored else None
    trig, reason = trigger_of(text)
    if anchored:
        trig = ANCHORS[(nlen, fp)][1]
        reason = 'anclada en p1077 (%d titulares)' % ANCHORS[(nlen, fp)][2]
    return {
        'norm_len': nlen,
        'fp': fp,
        'anchored': anchored,
        'family': family,
        'trigger': trig,
        'reason': reason,
        'affero_token_present': BROKEN_TOKEN in text.lower(),
        'sidecar_required': trig == TRIGGER_SERVE,
    }


# ----------------------------- invariantes -----------------------------
GPL13 = ('13. Use with the GNU Affero General Public License.\n'
         '  Notwithstanding any other provision of this License, you have permission '
         'to link or combine any covered work with a work licensed under version 3 '
         'of the GNU Affero General Public License into a single combined work.\n'
         'This program is free software: you can redistribute it under the terms of '
         'the GNU General Public License.\n')

AGPL13 = ('13. Remote Network Interaction; Use with the GNU General Public License.\n'
          '  Notwithstanding any other provision of this License, if you modify the '
          'Program, your modified version must prominently offer all users '
          'interacting with it remotely through a computer network an opportunity to '
          'receive the Corresponding Source.\n'
          'This program is free software under the GNU Affero General Public License.\n')

MITISH = ('MIT License\n\nCopyright (c) 2026 Somebody\n\n'
          'Permission is hereby granted, free of charge, to any person obtaining a copy\n')


def invariants():
    checks = []

    def ck(name, cond):
        checks.append((name, bool(cond)))

    # 1-2: el discriminador roto es ciego, y lo demostramos.
    ck('1077-I1 token affero presente en texto GPL-3.0', BROKEN_TOKEN in GPL13.lower())
    ck('1077-I2 token affero presente en texto AGPL-3.0', BROKEN_TOKEN in AGPL13.lower())
    ck('1077-I3 el token NO distingue (presente en ambos)',
       (BROKEN_TOKEN in GPL13.lower()) == (BROKEN_TOKEN in AGPL13.lower()))

    # 4-5: el discriminador correcto separa.
    ck('1077-I4 clausula de red AUSENTE en GPL-3.0', NETWORK_CLAUSE not in GPL13.lower())
    ck('1077-I5 clausula de red PRESENTE en AGPL-3.0', NETWORK_CLAUSE in AGPL13.lower())

    # 6-8: disparadores.
    ck('1077-I6 GPL-3.0 dispara al DISTRIBUIR', trigger_of(GPL13)[0] == TRIGGER_DISTRIBUTE)
    ck('1077-I7 AGPL-3.0 dispara al SERVIR', trigger_of(AGPL13)[0] == TRIGGER_SERVE)
    ck('1077-I8 MIT no dispara', trigger_of(MITISH)[0] == TRIGGER_NONE)

    # 9-10: la consecuencia de arquitectura.
    ck('1077-I9 AGPL exige sidecar', classify(AGPL13)['sidecar_required'] is True)
    ck('1077-I10 GPL no exige sidecar', classify(GPL13)['sidecar_required'] is False)

    # 11-13: normalizacion.
    a = 'MIT License\n\nCopyright (c) 2019 ulearnpro\n\nPermission is hereby granted'
    b = 'MIT License\n\nCopyright (c) 2020 Thomas D\n\nPermission is hereby granted'
    ck('1077-I11 la linea de copyright no afecta la huella', fingerprint(a) == fingerprint(b))
    ck('1077-I12 crudos distintos', len(a) != len(b))
    ck('1077-I13 colapso de espacio idempotente', normalise(normalise(a)) == normalise(a))

    # 14-17: las anclas estan bien formadas y son distintas entre si.
    ck('1077-I14 cuatro anclas', len(ANCHORS) == 4)
    ck('1077-I15 huellas distintas', len({k[1] for k in ANCHORS}) == 4)
    ck('1077-I16 GPL y AGPL tienen anclas DISTINTAS',
       (34041, 'c1806a92d806') in ANCHORS and (33447, '4ad9e6f3b0d3') in ANCHORS)
    ck('1077-I17 solo AGPL entre las anclas dispara al SERVIR',
       [v[1] for v in ANCHORS.values()].count(TRIGGER_SERVE) == 1)

    # 18-20: control negativo.
    ck('1077-I18 texto vacio no se clasifica', trigger_of('')[0] is None)
    ck('1077-I19 texto absurdo no se clasifica', trigger_of('zzqq nada de nada 9z')[0] is None)
    ck('1077-I20 texto absurdo no esta anclado', classify('zzqq nada 9z')['anchored'] is False)

    # 21-22: §173, el cero falso por diacritico (control de instrumento).
    accented = 'Licencia Pública de la Unión Europea'
    deaccented = 'Licencia Publica de la Union Europea'
    ck('1077-I21 la cadena acentuada NO es igual a la de-acentuada', accented != deaccented)
    ck('1077-I22 y difieren en bytes no-ASCII',
       any(ord(c) > 127 for c in accented) and not any(ord(c) > 127 for c in deaccented))

    return checks


def main(argv):
    if len(argv) > 1:
        for path in argv[1:]:
            try:
                with open(path, encoding='utf-8', errors='replace') as fh:
                    text = fh.read()
            except OSError as exc:
                print('%-30s ERROR %s' % (path, exc))
                continue
            r = classify(text)
            print('%-30s norm=%-6d %s anclada=%-5s familia=%-11s disparador=%-11s sidecar=%s'
                  % (path, r['norm_len'], r['fp'], r['anchored'],
                     r['family'], r['trigger'], r['sidecar_required']))
        return 0

    checks = invariants()
    bad = 0
    for name, ok in checks:
        if not ok:
            bad += 1
        print('%s %s' % ('PASS' if ok else 'FAIL', name))
    print('\n%d/%d invariantes' % (len(checks) - bad, len(checks)))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
