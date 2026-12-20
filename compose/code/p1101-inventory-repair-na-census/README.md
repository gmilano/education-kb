# `p1101` — reparación del inventario (`G1100-8`) + censo de Norteamérica (`G1099-8`)

```
python3 -I test_gate.py
```

**Resultado de este pase: 24 asertos VERDES · 3 ROJOS — y los tres rojos son FALLOS DE PREDICCIÓN
declarados en el sobre, no defectos de código.** Se conservan en rojo a propósito: un aserto que
se reescribe para quedar verde deja de medir.

## Qué mide

1. **`G1100-8`, la cifra `41,7 %`.** Reconstruye `hosts_de()` de `p1100` **letra a letra** y
   descubre que su población no era el inventario `hosts` sino el campo DERIVADO
   `decisivos_snapshot`. El bloque de control `D-*` **reproduce `5/5/2/2` en verde antes** de medir
   nada propio; `D-bis` mide sobre el inventario entero y sale **`11/12` bajo las cuatro
   políticas**. ⇒ **el CAMPO mueve 9 filas, la POLÍTICA 3.**
2. **De quién es la bandera `in_production`.** `0` pares `(slug, host, donde)` y `0` valores de
   `donde` con las dos banderas ⇒ es propiedad del **fichero**, y «un literal, una bandera» era un
   remedio inconcedible.
3. **El censo de Canadá y México**, con licencia **leída POR BYTES** (`CENSO_NA`): `CA` 7 vivos / 6
   Apache-2.0, `MX` 0.
4. **La huella Apache-2.0 en bytes:** `{11357: 4, 11358: 2}`, separadas por una línea en blanco
   inicial.

## Dos reglas que este módulo obedece porque costaron un rojo

- 🔴 **`D-propio-62-1` (heredada de `p1100`):** el módulo heredado se llama `gate.py` y éste
  también. Se carga **POR RUTA**, nunca por `sys.path` + `import gate`.
- 🔴 **`G1100-6`:** la licencia se lee del **fichero del clon**, nunca por `gh api`, que sobre un
  repositorio fuera del ámbito de la sesión devuelve un cuerpo de rechazo ***truthy***.

## Correcciones de MI PROPIO instrumento, cazadas en rojo y conservadas

- **El aserto `E1`** predecía que reparar por clave `(host, donde, bandera)` retiraría los 107
  «redundantes». Retiró **cero**: no había duplicados exactos. Los 107 son el mismo anfitrión en
  ficheros **distintos** — dato legítimo, y el nombre «redundantes» era mío y estaba mal puesto.
- **El aserto `B2`** existe porque `63-P2` falló: una lista `hosts` **vacía** no es un dato ausente,
  es una **ausencia medida**, y su veredicto se deriva sin tocar ningún clon (`([], [])`).

## Lo que este módulo NO puede medir

`0/20` ramas sin fundir en `main`. `git merge-base --is-ancestor` sobre un objeto **ausente**
responde igual que sobre uno **excluido**, y el clon de `globant-kb` es **somero**. Los dos
controles pasan (un *commit* de `main` sale ancestro; la rama propia no), lo que acota el fallo al
alcance y no a la lógica. **Se declara como `G1101-5` en vez de publicarse.**
