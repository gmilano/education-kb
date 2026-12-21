# `p1130` — la constante de palabras de `Apache-2.0`

Paga la nominación `3` del `p1129`. `apache.sh` lee la concesión de `8` repositorios por
`raw.githubusercontent.com` sobre su rama por defecto REAL y aplica el normalizador de `P817`
(excluir líneas que empiecen por `copyright`, excluir `all rights reserved`, contar PALABRAS),
en dos variantes: con apéndice y **sin** el bloque `APPENDIX: How to apply the Apache License`.

**Resultado (`apache.tsv`):** `5` de `8` colapsan en **`1.394`** palabras sin apéndice.
Los `3` que no: `opencast` **`1.701`** (es **ECL-2.0**, no Apache-2.0), `DeepTutor` **`1.396`**
(Apache-2.0 **editada**: dos `the` añadidos), `OpenOLAT` **`1.493`** (sin apéndice, con declaración
adicional propia).

🔵 **Los ficheros de concesión descargados NO se versionan**; `apache.sh` los vuelve a bajar.
