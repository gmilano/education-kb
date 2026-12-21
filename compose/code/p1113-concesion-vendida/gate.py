#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Puerta del pase 75 (`p1113`) — clase de defecto CONCESION VENDIDA.

Por que existe
--------------
`G1112-4` pedia re-medir los 11 repositorios iberofonos declarados «sin fichero de
concesion» con la lista ampliada de 12 nombres de `P752`. Resultado: 0 de 11.
Pero al listar el ARBOL ENTERO (no solo la raiz), 2 de los 11 SI tienen ficheros
que un barrido por NOMBRE llamaria concesion — y NINGUNO de los dos es la
concesion del repositorio:

  - baladon-lucas-pardinas/SyntaxGrammar-es-gn -> obsidian/LICENSE (GPL-3.0 de Obsidian)
  - scieloorg/Web -> .../jre1.5.0_06/LICENSE (Sun BCL, PROPIETARIA) + phpmailer (LGPL-2.1)
                  -> bases_modelo/license.example/* (plantillas de CONTENIDO, no software)

La leccion (`75-L2`): la profundidad de la ruta es parte del dato. Un detector que
solo mira el NOMBRE informa concesion donde no la hay, y en este pase la redondea
hacia lo RESTRICTIVO (propietaria), no hacia lo permisivo como observo `p941`.
"""

ROOT_NAMES = {
    "license", "license.txt", "license.md", "copying", "copying.txt",
    "copying.lesser", "licence", "licence.txt", "unlicense", "notice", "copyright",
}


def es_nombre_de_concesion(path):
    """True si el BASENAME parece un fichero de concesion (lo unico que ve un barrido por nombre)."""
    return path.rsplit("/", 1)[-1].lower() in ROOT_NAMES


def clasificar(path):
    """Clasifica una ruta tipo-licencia. Devuelve 'propia' | 'vendida' | 'plantilla' | 'no-concesion'.

    - 'propia'      : esta en la RAIZ del repositorio => es la concesion del repo.
    - 'vendida'     : nombre de concesion pero ANIDADA => grant de un tercero vendorizado.
    - 'plantilla'   : vive bajo un directorio *.example / templates => plantilla de CONTENIDO.
    - 'no-concesion': el nombre no es de concesion.
    """
    partes = path.split("/")
    if any(p.lower().endswith(".example") or p.lower() in ("templates", "template")
           for p in partes[:-1]):
        return "plantilla"
    if not es_nombre_de_concesion(path):
        return "no-concesion"
    if len(partes) == 1:
        return "propia"
    return "vendida"


def concesion_propia(paths):
    """La concesion del repositorio, o None. Es la UNICA respuesta citable."""
    for p in paths:
        if clasificar(p) == "propia":
            return p
    return None


def barrido_ingenuo(paths):
    """Lo que informaria un barrido recursivo POR NOMBRE: el defecto que esta puerta vigila."""
    return [p for p in paths if es_nombre_de_concesion(p)]


RESTRICCION = ("may not", "shall not", "prohibited", "no right")


def es_restrictiva(texto):
    """Marcadores de restriccion. No clasifica la licencia; solo dice si restringe."""
    bajo = texto.lower()
    return sum(1 for m in RESTRICCION if m in bajo)
