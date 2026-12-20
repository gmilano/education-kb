# `p1100` — el CUBO POR DEFECTO de `classify_portability` (pase 62)

Paga la nominación `#1` de `p1099` (`G1099-1`) y **la refuta en sus dos mitades**.

## Qué pedía la nominación

1. «Que el extractor **valide TLD contra una lista real** antes de emitir.»
2. «Di si el `41,7 %` aguanta también con la rama `else` puesta en `INDETERMINADO`.»

## Qué se midió

| mitad | resultado |
|---|---|
| (1) filtro de TLD real | retira **7 de 47** literales (**14,9 %**) y **ninguno** de los seis que la propia laguna nombra: `.id` (Indonesia) y `.name` (genérico) **son delegaciones reales**. El ruido sigue en **83,0 %** |
| (2) `else` ⇒ `INDETERMINADO` | **no mueve** el porcentaje: lo **anula**. `campus_prod` se poblaba en **UNA sola línea** (la 207, la propia rama `else`) ⇒ `CAMPUS_WIRED` queda **inalcanzable**: `5/12 → 0/12` y `0/17` |

## Y lo que apareció al abrirlo, que nadie había pedido

🔴 **El `41,7 %` es propiedad de la POLÍTICA DE DUPLICADOS del inventario, no del mundo.** El
*snapshot* registra **15 literales decisivos distintos (20 ocurrencias) con bandera
`in_production` CONTRADICTORIA**, y las 20 van siempre `True` primero y `False` después:

| política | `CAMPUS_WIRED` / 12 | cifra |
|---|---|---|
| `primero` (`setdefault`, la de `p1099`) · `or` | 5 | **41,7 %** |
| `ultimo` · `and` | 2 | **16,7 %** |

⇒ **Factor `2,50×`.** Los «tres instrumentos independientes» con que `p1099` declaró la cifra
citable variaban la **regla de decisión** y compartían la **política de entrada**.

## Instrumento, declarado

🔴 **La lista real de TLD NO viene de `data.iana.org`:** esa máquina devuelve **`403` en `CONNECT`**
bajo la política de red de esta sesión (medido). Viene de un **clon por bytes** de
`github.com/publicsuffix/list` (`12c041c`, `public_suffix_list.dat`, `sha256_12 4354ae7182c0`),
**sección ICANN únicamente** — la sección `PRIVATE` lleva sufijos de proveedor (`github.io`,
`vercel.app`) que no son delegaciones de la zona raíz. **1.285 TLD de una etiqueta.**

## Cómo se ejecuta

```sh
python3 -I test_gate.py public_suffix_list.dat
```

**21 asertos, 0 en rojo.** Dos defectos propios se cazaron **EN ROJO** antes de publicar:

- **`D-propio-62-1`** — este fichero y el heredado se llaman los dos `gate.py`; `sys.path.insert` +
  `import gate` devolvía **el propio módulo**. Se carga **por ruta** con `importlib`.
- **`D-propio-62-2`** — conté **15** literales contradictorios donde el aserto contaba **20**
  ocurrencias. **Se publican los dos números con su nombre**, no el que quedaba mejor.

## Ficheros

- `gate.py` — `tlds_reales`, `tld_es_real`, `cubo_por_defecto`,
  `classify_portability_else_indeterminado`, `reparto_tld`.
- `test_gate.py` — 21 asertos, con **controles negativos** (TLD inventado rechazado, PSL ausente
  ⇒ `ValueError`, *host* vacío ⇒ `ValueError`, política desconocida ⇒ `ValueError`). **Ninguno
  falla permisivo**, que es la trampa de `61-L9`.
- `snapshot.p1100.json` — el reparto bajo las cuatro políticas y los 15 literales contradictorios.
- `public_suffix_list.dat` — la lista real, comiteada para que la puerta sea reproducible.
