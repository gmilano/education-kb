# `p1106-artefacto-y-licencia` — puerta del pase 68

**Qué encierra.** Los cuatro instrumentos que este pase tuvo que ARREGLAR, cada uno junto al caso
concreto que lo rompió, para que ningún pase posterior los vuelva a escribir mal.

| función | defecto que previene | caso que lo rompió | coste del defecto |
|---|---|---|---|
| `licencia_por_titulo` | clasificar por subcadena del CUERPO | el `§13` de GPL-3.0 nombra a la AGPL **3** veces | **3 de 28 repos mal (10,7 %)**, entre ellos Moodle e ILIAS |
| `tokens_licencia` | patrón SPDX sin fronteras de palabra | `ISC` dentro de `DISCLAIMER`; `MIT` dentro de palabras | **6 *slugs* multi-licencia FABRICADOS de 74** |
| `reparte_por_directorio` | preguntar «qué licencia tiene el repo» | `PrairieLearn`: CE `AGPL-3.0` + `course-agent/` EE propietaria | se construye sobre una carpeta no redistribuible |
| `es_derivada` | publicar una deducción como medida | `9.645 = 10.056 − 411`, exacto | **dos pases y una nominación 🥇🥇 gastados** |

**Ejecución de este pase: `33` verdes · `0` rojos · `9` controles NEGATIVOS.**

🔴 **Y la puerta se cobró una pieza en su PRIMERA ejecución, que es para lo que está.** Los dos únicos
rojos iniciales **no eran del detector: eran de mi propio *fixture***, que comprimía GPL-3.0 y metía
`AFFERO` dentro de la ventana de título — algo que en el fichero real (`35.147 B`) no ocurre nunca.
**Se arregló el *fixture*, no el detector, y el aviso queda escrito dentro de `test_gate.py` para que
nadie lo vuelva a comprimir.**

## Controles negativos (9)

Un aserto verde que no puede ponerse rojo no mide nada. Esta puerta conserva **a propósito** el
detector malo (`licencia_ingenua`) y comprueba que **discrepa** del bueno sobre GPL-3.0; comprueba que
texto vacío y prosa cualquiera dan `UNDETERMINED` en vez de adivinar; que un MIT normal **no** reparte
por directorio; que sin descontar canal saldrían `4` desacuerdos y no `2`; y que `es_derivada` exige el
canon correcto, no una resta cualquiera.

## Cómo correrla

```
python3 -I gate.py        # escribe snapshot.json y ejecuta test_gate.py
```

⚠️ **`python3 -I` NO pone el directorio del *script* en `sys.path`**: `test_gate.py` lo inserta a mano.
Lo dejó escrito `p1104`, lo respetó `p1105` y lo respeta éste.

## Lo que esta puerta NO cubre, y se dice

- **No lee licencias MÚLTIPLES dentro de un mismo fichero** más allá de detectar que el reparto existe:
  `reparte_por_directorio` devuelve un booleano, **no** el mapa ruta → concesión. Construirlo es la
  nominación `#2` de `p1107`.
- **No normaliza**: `norm_bytes` sólo colapsa espacio, que es el único transformador que trabajaba
  sobre OpenOLAT. **La columna `norm` de esta KB viene de un normalizador que no está versionado en el
  repositorio (`G1106-5`) y esta puerta no lo reconstruye.**
