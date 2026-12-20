---
industry: education
region: Global
updated: 2026-12-20
---

# `p1107-norm-vs-crudo` — la puerta que adjudica `G1106-5`

**Escrita y EJECUTADA en el pase 69 (`p1107`, 2026-12-20).** `17/17` asertos en verde,
`exit 0`. Sólo biblioteca estándar; **no toca la red** (decide sobre `snapshot.json`,
medido durante el pase).

```
python3 -I gate.py        # informe + exit 0/1
python3 -I test_gate.py   # 17 asertos
```

## Qué pregunta

`G1106-5` dejó escrito que *«la columna `norm` de esta KB procede de un normalizador QUE NO
ESTÁ VERSIONADO EN EL REPOSITORIO»* y que no se reparaba porque **«repararlo es re-normalizar
el sustrato entero y eso excede un pase»**. Esta puerta decide las dos mitades:

1. **¿Reproduce la columna `norm` con el único normalizador versionado aquí
   (`compose/code/p1075-licence-identity`)?** → **`0` de `5`.**
2. **¿Reproduce el canal CRUDO?** → **`6` de `6`.**

## Lo que la puerta separa, y que un recuento de bytes no ve

| aserto | qué caza |
|---|---|
| `C1` | **Una longitud `norm` puede COINCIDIR mientras la concesión difiere.** `openeducat` normaliza a `7.832`, exactamente la cifra publicada, y su huella **no** es `77693175841d`. |
| `C2` | **Un fichero INMUTABLE con dos cifras `norm` publicadas distintas** (`OpenOLAT`: `9.645` y `9.648`). El defecto no es sólo irreproducible: es internamente incoherente. |
| `D1`-`D3` | **El normalizador versionado COLAPSA lo que la columna `norm` separaba**: tres ficheros Apache de `11.358` · `11.357` · `11.352 B`, tres digests crudos distintos, **una sola concesión** `4a5e494e44b9`. La columna `norm` les daba `10.056` y `9.008`. |
| `E3` | **El cuerpo de rechazo de `raw` mide 14 B y es *truthy*.** Quien decida por el CUERPO informará presencia donde hay ausencia. Se decide por el CÓDIGO HTTP. |
| `F1`-`F2` | El eje ARTEFACTO contra los **umbrales declarados ANTES de medir** (suelo `4 %`, previo `10,7 %`). |

## Umbrales, y de dónde salen

Están en el código como constantes y vienen del sobre `compose/predicciones_p1107.md`,
sellado **antes** de la primera búsqueda web (`8.054 B`, `sha256₁₂ f271435392ce`,
`2026-12-20T18:37:16Z`):

- `UMBRAL_NORM_REPRODUCE = 5` — con `≥ 5` reproducciones, `69-P1` quedaba refutada.
- `SUELO_ARTEFACTO_PCT = 4.0` y `PREVIO_ARTEFACTO_PCT = 10.7` — los dos que `p1106` dejó escritos.

## El instrumento del *snapshot*

**`raw.githubusercontent.com`, no el HTML de `github.com`.** Medido en este pase:
`200` para los ficheros que existen, **`404` para el control inventado
`gmilano/repo-inventado-control-69`**, frente a **`403` del HTML para TODO, vivo o muerto**.
🔵 **`p1106` enterró `curl` entero; lo que estaba muerto era UN HOST, no la herramienta — y su
propia receta `P728` ya usaba el host bueno.**

## Lo que esta puerta NO hace

- **No repara el sustrato por sí sola.** Publica la sustitución (`grant_id` versionado en vez de
  `norm` no versionado) para las celdas que este pase consiguió descargar; las que no se
  descargaron se declaran, no se infieren.
- **No ejecuta terceros.** Lee ficheros descargados y ejecuta código PROPIO de esta KB.
