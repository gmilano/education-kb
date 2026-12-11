---
industry: education
region: Global
updated: 2026-12-11
---

# Predicciones selladas — Pase 41 (`p1079`)

**Plano:** `EL REGISTRO AUTOMÁTICO` — el deber de CONSERVAR los registros que el
sistema genera por sí mismo (Reglamento (UE) 2024/1689: art. 12 capacidad de
registro del PROVEEDOR, art. 19 conservación por el PROVEEDOR, art. 26(6)
conservación por el RESPONSABLE DEL DESPLIEGUE, piso de SEIS MESES), aplicado a
los usos de Anexo III punto 3 en educación.

**Selladas ANTES de la primera búsqueda web, del primer `curl`, del primer
`gh api` y de la primera medición de licencia.** El plano se eligió con una
SONDA DE VOCABULARIO ACOTADO sobre la propia KB (controles: `moodle` = 4.632
aciertos, token inventado = 0), que descartó cuatro planos candidatos ya
cubiertos: alfabetización en IA / art. 4 (`ai literacy` = 106), FRIA / art. 27
(`FRIA` = 35), supervisión de exámenes (`proctor` = 742) e interoperabilidad de
expedientes (`LTI` = 1.563, `xAPI` = 1.184, `Ed-Fi` = 754, `OneRoster` = 694).
Tokens decisivos del plano elegido, los dieciséis medidos: `registros
automáticos` = 0, `automatically generated logs` = 0, `log retention` = 0,
`art. 12` = 0, `art. 19` = 0, `art. 26` = 1, `period of use` = 0, `reference
database` = 0.

## P1 — La capacidad de registro no nombra el deber

De las plataformas educativas libres medibles (Moodle, Open edX, Canvas LMS,
Chamilo, ILIAS, OpenOLAT y equivalentes), **NINGUNA nombra el art. 12, el
art. 19 ni el art. 26(6) del Reglamento (UE) 2024/1689 en su documentación de
registro**, y como máximo UNA de las medibles nombra el Reglamento siquiera.
Falsable: si ≥2 lo nombran, P1 cae.

## P2 — La acreditación no tiene denominador (otra vez)

Una búsqueda de repositorios por el artefacto de cumplimiento del plano
(conservación de registros de IA de alto riesgo / retención art. 26(6))
devuelve **`total_count` ≤ 5**, y el mejor resultado tiene **< 50 estrellas**.
Falsable: si aparece un repo ≥ 50★ específicamente del plano, P2 cae.

## P3 — La asimetría EMITIR : CONSERVAR es de al menos dos órdenes de magnitud

El lado de la EMISIÓN/observabilidad de registros (OpenTelemetry, trazado de
LLM y similares) supera al lado de la CONSERVACIÓN-POR-DEBER en **≥ 100 : 1 en
estrellas**. Falsable: si el cociente medido queda por debajo de 100 : 1, P3
cae. (Predicción de MAGNITUD, no de signo: el signo ya lo dan once vértices.)

## P4 — El conflicto de dirección es REAL y pasa por el MISMO ajuste

En **al menos una** plataforma libre grande, la retención de registros se
gobierna con un ÚNICO ajuste global, de modo que la dirección del RGPD
(suprimir pronto) y la dirección del art. 26(6) (conservar ≥ 6 meses) **no se
pueden satisfacer a la vez sin distinguir CLASES de registro**. Falsable: si
toda plataforma medida separa la retención por clase de registro, P4 cae.

## P5 — Metrología de licencias, en las unidades de ESTA KB

De los ficheros `LICENSE` que lea este pase: la banda MIT en BYTES CRUDOS cae
dentro de `1.032`–`1.094 B` (la banda publicada por esta KB), y **al menos uno**
de los Apache-2.0 que lea reproduce el canon EXACTAMENTE bajo el normalizador
declarado de esta KB, verificado con un CONTROL POSITIVO dentro del MISMO
bucle. Falsable: si ninguna Apache reproduce el canon, o si una MIT cae fuera de
la banda sin que yo localice la causa, P5 cae.
