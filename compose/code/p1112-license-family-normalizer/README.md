# `p1112-license-family-normalizer` — la identidad de una licencia no es el digest de su fichero

**Pase 74 (`p1112`), 2026-12-20.** Paga la nominación `#1` de `p1111` y cierra `G1111-6`.

## Qué pregunta responde

`p1111` dejó `73-L2`: dos ficheros GPL-3.0 de la misma versión con `sha256` distintos, y atribuyó
la divergencia a la migración `http`→`https` de las URL de la FSF. La nominación `#1` pedía contar
cuántas ediciones canónicas hay por versión, con la premisa de que serían **exactamente dos**.

**La premisa es falsa y el eje propuesto no aparece.** Sobre los `8` ficheros servidos de esta
tanda, los `6` en inglés de la familia v3 son **`http`-only** (`https:// == 0`). La divergencia de
tamaño existe igual. Los ejes que sí la producen, medidos:

| eje | evidencia | ¿lo colapsa el normalizador? |
|---|---|---|
| Sangría inicial | `frappe/lms` sirve la AGPL-3.0 sin la sangría de la FSF: `33.893 B` frente a `34.520 B`, texto idéntico | 🟢 sí, y debe |
| Reajuste de línea | el apéndice «How to Apply» parte los mismos renglones en puntos distintos | 🟢 sí, y debe |
| Idioma | `portabilis/i-diario` sirve la AGPL-3.0 **traducida al portugués** (`35.326 B`) | 🔴 **no, y no debe** |
| Texto del titular | la excepción de red de edX Inc. (`+616 B`) | 🔴 **no, y no debe** |

## Qué hay aquí

| fichero | qué es |
|---|---|
| `normalize.py` | el normalizador: `collapse()`, `identity()`, `file_digest()`, `url_scheme_census()` |
| `gate.py` | la puerta: `22` aserciones sobre el corpus real, en `7` bloques `A`–`G` |
| `test_gate.py` | `16` pruebas del NORMALIZADOR con casos construidos, **`5` de ellas en ROJO a propósito** |
| `fixtures/` | los `8` ficheros de concesión **tal y como se sirvieron**, sin tocar un byte |
| `snapshot.json` | la medida de este pase, para que el siguiente pueda diferenciar |

```bash
python3 -I test_gate.py        # 16/16
python3 -I gate.py fixtures    # 22/22
```

⚠️ **Se ejecuta con `-I` a propósito:** `fixtures/` son ficheros **descargados**, y un intérprete
carga módulos del directorio del script. Por eso `gate.py` y `test_gate.py` insertan su propia ruta
de forma explícita en vez de confiar en el `sys.path` por defecto.

## Lo que esta puerta cazó de su propio autor

🔴 **`B1`/`B2` salieron en ROJO en la primera ejecución, y tenían razón.** La afirmación
«`https:// == 0` en todo el corpus» se **midió sobre `5` ficheros y se escribió sobre `8`**. El
fichero portugués está en la edición `https` y la GPL-2.0 no lleva URL ninguna. **Es el error de
muestra que esta KB lleva varios pases reprochando a sus predecesores, cometido aquí.** Las
aserciones se reescribieron ACOTADAS y se añadieron `B3`/`B4`, que afirman algo **más fuerte**:
el único fichero en edición `https` es la traducción ⇒ **el eje URL y el eje idioma están
CONFUNDIDOS en el único caso donde cualquiera de los dos aparece.**
🔴 **`E2` también salió en rojo, y el defecto era del ASERTO:** quitaba a mano `Ç` y `Á` y dejaba la
`Ú` de `PÚBLICA`. Se arregló con `unicodedata`. **Los dos casos se conservan documentados en el
código, porque una puerta que nunca se puso roja no está comprobada.**

## Límite declarado

⚠️ **El corpus son `8` ficheros de `8` repositorios.** No es una muestra aleatoria del mundo: son las
piezas que esta KB ya citaba. **Las invariantes `C`–`G` son propiedades del normalizador y viajan;
los recuentos de `B` son de ESTA muestra y no se deben extrapolar** — que es exactamente lo que la
primera redacción hizo mal.
