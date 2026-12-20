# `p1093-latam-census` — puerta del pase 55

**Qué mide.** El censo de repositorios de educación en **español y portugués**, que la
nominación `#1` de `p1092` pidió para pagar `G1092-1`: saber si el bajo recuento LATAM de
esta KB es **del mundo o del instrumento**.

**Por qué hay DOS clasificadores y no uno.** `classify_stratum` responde «¿es software de
educación?» y `region_proxy` responde «¿de qué región es?». Mezclarlos convierte «el token
está en español» en «la fila es LATAM», y eso es falso en las dos direcciones: la plataforma
escolar danesa **`Aula`** es software de educación y es **EMEA**, y siete repositorios de
universidades **españolas** salen del mismo censo y también son **EMEA**.

**Ejecutar:**

```
python3 -I test_gate.py                 # 28/28 asertos
python3 -I run_axis.py <clones> <manifiesto>
```

`run_axis.py` **no reescribe** el clasificador de ejes: carga por ruta explícita el de
`p1092`, que a su vez hereda la autoridad de `p1091`, para que los tres pases sigan siendo
comparables. Lo único que este pase añade al eje es la precondición `axis_with_code_guard`
(defecto `D13`).

## Los 14 defectos que esta puerta cazó ANTES de escribir ningún fichero de contenido

Los casos rojos **se conservan**. Uno (`D13`) es del instrumento **heredado** de `p1091`/`p1092`;
tres (`D11`, `D14`, `D15`) no son de lógica sino de **herramienta**, y son los más peligrosos
porque fallan **en silencio y permisivo**: una suite que emite verde sin ejecutar sus asertos, un
heredoc que se come un token entre acentos graves, y un `grep -h` cuyo filtro de exclusión no
puede filtrar. **Los tres valen para cualquier KB de esta flota y no tienen nada que ver con
educación.**

| # | defecto | por qué importa |
|---|---|---|
| `D1` | novedad: un *slug* borrado por la reescritura de `p787` no es un *slug* «sostenido» | contaba 39 sostenidos; eran 31 + 6 BORRADOS + 2 vistos y nunca publicados |
| `D2` | el buscador de GitHub **no** normaliza acentos | `educación mcp` → 4 y `educacion mcp` → 8; plegar en la consulta pierde filas, no plegar también |
| `D3` | lengua ≠ región: la plataforma `Aula` danesa | software de educación real, y es **EMEA** |
| `D4` | España habla español y es **EMEA** | emitir `LATAM` por idioma infla la cifra regional |
| `D5` | sin marcador de país **no** se emite `LATAM` por defecto | un defecto permisivo en una cifra regional es el peor género |
| `D6` | marcador de institución por **subcadena** cruza regiones | `upc` (Perú) es subcadena de `upct` (España) |
| `D7` | un `\b` de cierre tras un patrón de **prefijo** | `educativ\b` no casa `educativo` |
| `D8` | léxico positivo sólo es/pt sobre un censo con descripciones en inglés | el idioma de la **consulta** no es el de la **descripción** |
| `D9` | **`bncc` es homógrafo CRUZA-REGIÓN** | Brasil (Base Nacional Comum Curricular) vs Indonesia (Bina Nusantara Computer Club) |
| `D10` | homografía de **nombre de módulo**: tres `gate.py` | `sys.path` decidía cuál respondía; mi propia puerta quedaba invisible |
| `D11` | asertos añadidos **después** de `sys.exit()` | la suite imprimía `23/23` verde sin ejecutarlos; eran 25 |
| `D12` | `tr '/' '__'` no produce `__` | el recorrido salió **vacío** y habría publicado un cero de instrumento |
| `D13` | `PLATFORM_PURE` con **0 ficheros de código** | `outcast2020/bncc-arara` sólo tiene `LICENSE`: vacío ≠ portable |
| `D14` | heredoc **sin comillas** + acento grave de Markdown | sustitución de comandos silenciosa: el token `bncc` **desapareció** del JSON |
| `D15` | `grep -h` quita el nombre de fichero ⇒ `grep -v '/archive/'` **no puede filtrar nada** | mi auditoría de vocabulario de región informó 2 valores fuera del conjunto cerrado que en realidad viven en `archive/` y son PROSA. **Falla permisivo: inventa un incumplimiento y lo habría hecho igual al revés** |

🔴 **`D9` es el que cambia una cifra publicable.** Con el token `bncc` crudo el censo daba
**65 filas LATAM**; separado el homógrafo, da **53**. La homografía no sólo ensucia un censo
(`T298`): cuando es **cruza-región**, **mis-atribuye** — y eso es peor, porque una fila
contaminada se descarta y se ve, mientras una fila mis-atribuida se conserva en el cubo
equivocado y no se ve.

🔴 **`D11` y `D14` no tienen nada que ver con educación y valen para toda la flota.** Una
suite que emite verde sin ejecutar sus asertos, y un heredoc que se come un token entre
acentos graves, fallan **permisivo y en silencio** en cualquier KB. Esta KB escribe prosa
densa en acentos graves por heredoc **en cada pase**.
