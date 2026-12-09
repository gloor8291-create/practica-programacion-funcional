"""
Verifica las restricciones obligatorias de la práctica:
  1. No usar las palabras reservadas de bucle (ni en comprensiones).
  2. No modificar las estructuras originales.
También está escrito sin bucles, con map, filter y reduce.
"""

import io
import tokenize
from functools import reduce

import calificaciones as c

ARCHIVOS = ("calificaciones.py", "test_calificaciones.py", "verificar_restricciones.py")
PROHIBIDAS = frozenset(("f" + "or", "wh" + "ile"))


def tokens_de(ruta: str) -> tuple:
    with io.open(ruta, encoding="utf-8") as archivo:
        return tuple(tokenize.generate_tokens(archivo.readline))


def prohibidos_en(ruta: str) -> tuple:
    """Devuelve (ruta, línea, palabra) de cada bucle encontrado en el código
    (no cuenta comentarios ni textos)."""
    es_bucle = lambda t: t.type == tokenize.NAME and t.string in PROHIBIDAS
    return tuple(map(lambda t: (ruta, t.start[0], t.string), filter(es_bucle, tokens_de(ruta))))


def main() -> None:
    hallazgos = reduce(lambda acc, ruta: acc + prohibidos_en(ruta), ARCHIVOS, ())
    print("1) Bucles prohibidos en el código")
    print("\n".join(map(lambda r: f"   {r}: {len(prohibidos_en(r))} encontrados", ARCHIVOS)))
    print("   Resultado:", "CUMPLE" if not hallazgos else f"NO CUMPLE {hallazgos}")

    antes = repr(c.ESTUDIANTES)
    c.reporte_normal(c.ESTUDIANTES)
    c.reporte_bonificado(c.ESTUDIANTES)
    intactos = repr(c.ESTUDIANTES) == antes
    print("2) Estructuras originales sin modificar tras generar ambos reportes")
    print("   Tipo de ESTUDIANTES:", type(c.ESTUDIANTES).__name__, "de", type(c.ESTUDIANTES[0]).__name__)
    print("   Resultado:", "CUMPLE" if intactos else "NO CUMPLE")

    usadas = ("lambda", "map", "filter", "reduce", "zip")
    nombres = frozenset(map(lambda t: t.string, filter(lambda t: t.type == tokenize.NAME, tokens_de("calificaciones.py"))))
    print("3) Herramientas funcionales usadas en calificaciones.py")
    print("\n".join(map(lambda u: f"   {u:<7} {'sí' if u in nombres else 'NO'}", usadas)))


if __name__ == "__main__":
    main()
