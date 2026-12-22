# `p1143-licence-denial-gate` — la puerta de concesión de 2 pasos

**Por qué existe.** Hasta el pase 105 esta KB trataba `escalera == 200` como «concesión localizada».
`Samielakkad/AI-EdTech-Sovereign-School-OS` sirve `LICENSE` con `200` y `688` B cuyo cuerpo dice
`NO PERMISSION is granted … All rights reserved`. **Presencia del fichero y existencia del permiso son dos
hechos distintos.** La API de GitHub lo etiqueta `NOASSERTION`, el mismo valor que lleva un `CC0`.

**Qué hace.** `classify(http_code, body)` → `(veredicto, es_concesion_de_software)`.
`es_concesion_de_software` es `True` **sólo** si Globant puede embarcar el código.

**Qué NO hace.** No toca la red. Clasifica bytes ya servidos. **Leer no es ejecutar.**

**El aserto que importa es el `G1`:** un fichero que niega **y** copia la fórmula `MIT` **no** puede salir
`MIT`. Sin esa rama la puerta falla *permisiva*, que es la dirección cara: publicar «adoptable» sobre cero
derechos. Es la misma dirección de fallo que `technology` `62` encontró en su censo de ausencias.

**Correr:** `python3 -I test_gate.py`. El `-I` es deliberado —aísla de un `gate.py` plantado en el `cwd`—
y por eso el test **reinyecta su propia ruta explícitamente**: con `-I` a secas, `from gate import classify`
falla con `ModuleNotFoundError`. Se deja escrito porque mi primera versión del README mandaba correrlo de
una forma que no funcionaba, y lo cazó la ejecución, no la lectura.
