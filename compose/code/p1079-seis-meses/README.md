# `p1079-seis-meses` — ¿hay algún valor de la escalera de Moodle que SEA «seis meses»?

**Qué mide.** El art. 26(6) del Reglamento (UE) 2024/1689 obliga al responsable
del despliegue de un sistema de alto riesgo a conservar los registros generados
automáticamente «durante un período … de al menos seis meses». Moodle expresa la
retención en DÍAS ENTEROS elegidos de un `select` CERRADO. El piso legal y el
control de ingeniería están **en unidades distintas**, y la conversión **no es una
constante**: seis meses naturales son un número de días distinto según cuándo
empiecen. Este script calcula el PEOR CASO sobre todas las fechas de inicio
posibles y clasifica cada opción de la escalera contra el piso de CADA REGIÓN.

**Cómo ejecutarlo.** Sin dependencias fuera de la biblioteca estándar, sin
credenciales y **sin una sola llamada de red**:

```
python3 -I seis_meses.py
```

**Entradas, ambas FIJADAS como instantánea** para que las cifras publicadas sigan
siendo reproducibles aunque cambie el origen:

- `snapshot_loglifetime.json` — la escalera de `logstore_standard/loglifetime`
  leída de `moodle/moodle`, `public/admin/tool/log/store/standard/settings.php`,
  en `HEAD` = `f9d73c4aefc3`, el 2026-12-11.
- `snapshot_floors.json` — los pisos de retención por región, con el instrumento,
  la fecha de aplicación y el disparador de cada uno.

**Controles DENTRO del bucle** (si cualquiera falla, el script devuelve 2 y no
publica nada): positivo `100.000 d` debe salir `COMPLIANT` contra los dos pisos;
negativo `2 d` debe salir `SHORT` contra los dos; y un piso `None` debe salir
`UNSET` en vez de pasar por compatible.

## Resultado publicado (reproducible contra las instantáneas)

- Seis meses naturales son **181–184 días**, nunca 180. Cuatro tramos distintos.
- La escalera de Moodle: **`0, 1000, 365, 180, 150, 120, 90, 60, 35, 10, 5, 2`**,
  y el valor por omisión es **`0` = `neverdeletelogs`**.
- **Opciones DENTRO de la banda de seis meses: `0`.** La opción que un
  administrador LEE como «seis meses» es `180 d`, y **se queda corta entre 1 y 4
  días para TODA fecha de inicio posible.**
- EMEA: **9 de 12** opciones rompen el piso; sólo `1000` y `365` lo satisfacen.
- **North America es la región MÁS estricta, no la más laxa**: el piso de 3 años
  de la Colorado SB 26-189 son **1.095–1.096 días**, así que **incluso `1000 d` se
  queda corto** y **NINGUNA opción finita cumple**. El único ajuste conforme de
  Moodle en Norteamérica es `0` = no borrar nunca.
- APAC coincide con el NÚMERO de la UE (seis meses) sobre un DISPARADOR distinto
  (etiquetado de contenido), así que el mismo ajuste sirve por coincidencia.
- LATAM: el PL 2338/2023 **manda registrar y no fija plazo**, así que ahí la
  conformidad es inverificable por construcción.

## Lo que este script NO dice

No lee ningún texto normativo primario: los pisos vienen de fuentes secundarias
(`G1079-1`). Que «180 días» no sea «seis meses» **en derecho** es nuestra
interpretación (`G1079-2`); un tribunal podría admitir 180 como construcción
razonable. **La MEDICIÓN —181 a 184 días— no depende de ninguna de las dos
cosas.** Y mide una sola plataforma: los valores por omisión de Open edX, Canvas,
Chamilo, ILIAS y OpenOLAT están SIN MEDIR (`G1079-4`).
