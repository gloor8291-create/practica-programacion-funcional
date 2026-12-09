"""
Análisis de calificaciones finales con programación funcional.

Facultad de Ciencias Informáticas.

Reglas que cumple este programa:
  - Enfoque declarativo: se describe QUÉ se calcula, no CÓMO recorrerlo.
  - Funciones puras: mismo dato de entrada -> mismo resultado, sin efectos secundarios.
  - Inmutabilidad: los datos son tuplas y NamedTuple; nunca se modifican.
  - Funciones de primera clase y de orden superior.
  - Uso de lambda, map, filter, reduce y zip.
  - Sin bucles imperativos (ni siquiera dentro de comprensiones).
"""

from functools import reduce
from typing import Callable, NamedTuple, Tuple


# ---------------------------------------------------------------------------
# 1. Datos inmutables
# ---------------------------------------------------------------------------

class Estudiante(NamedTuple):
    nombre: str
    notas: Tuple[float, ...]  # notas parciales (escala 0 - 10)


class Resultado(NamedTuple):
    nombre: str
    promedio: float
    estado: str


NOMBRES = (
    "Ana Zambrano",
    "Luis Mendoza",
    "María Cedeño",
    "Carlos Vera",
    "Sofía Macías",
    "Jorge Intriago",
    "Valeria Loor",
    "Andrés Pico",
)

NOTAS = (
    (9.0, 8.5, 9.5),
    (6.0, 5.5, 7.0),
    (7.5, 8.0, 7.0),
    (4.0, 5.0, 3.5),
    (10.0, 9.5, 9.0),
    (6.5, 7.0, 6.0),
    (8.0, 7.5, 8.5),
    (5.0, 4.5, 6.0),
)

NOTA_APROBACION = 7.0
NOTA_SUPLETORIO = 5.0

# zip une cada nombre con sus notas; map construye un Estudiante por pareja.
ESTUDIANTES: Tuple[Estudiante, ...] = tuple(
    map(lambda par: Estudiante(*par), zip(NOMBRES, NOTAS))
)


# ---------------------------------------------------------------------------
# 2. Funciones puras básicas
# ---------------------------------------------------------------------------

def sumar(valores: Tuple[float, ...]) -> float:
    """Suma los valores usando reduce."""
    return reduce(lambda acumulado, valor: acumulado + valor, valores, 0.0)


def promedio(valores: Tuple[float, ...]) -> float:
    """Promedio redondeado a 2 decimales; 0.0 si no hay valores."""
    return round(sumar(valores) / len(valores), 2) if valores else 0.0


def clasificar(nota: float) -> str:
    """Estado académico según la nota final."""
    return (
        "Aprobado" if nota >= NOTA_APROBACION
        else "Supletorio" if nota >= NOTA_SUPLETORIO
        else "Reprobado"
    )


def evaluar(estudiante: Estudiante) -> Resultado:
    """Convierte un Estudiante en su Resultado final (no modifica la entrada)."""
    final = promedio(estudiante.notas)
    return Resultado(estudiante.nombre, final, clasificar(final))


# ---------------------------------------------------------------------------
# 3. Funciones de orden superior (reciben o devuelven funciones)
# ---------------------------------------------------------------------------

def componer(*funciones: Callable) -> Callable:
    """componer(f, g, h)(x) == h(g(f(x))). Encadena funciones con reduce."""
    return lambda x: reduce(lambda valor, f: f(valor), funciones, x)


def filtrar_por(predicado: Callable[[Resultado], bool]) -> Callable:
    """Devuelve una función que filtra resultados con el predicado dado."""
    return lambda resultados: tuple(filter(predicado, resultados))


def con_estado(estado: str) -> Callable[[Resultado], bool]:
    """Fábrica de predicados: con_estado('Aprobado') -> función booleana."""
    return lambda resultado: resultado.estado == estado


def bonificar(puntos: float) -> Callable[[Estudiante], Estudiante]:
    """Devuelve una función que crea un NUEVO estudiante con notas bonificadas
    (máximo 10). El estudiante original no cambia."""
    return lambda est: est._replace(
        notas=tuple(map(lambda n: min(10.0, n + puntos), est.notas))
    )


def extremo(criterio: Callable[[float, float], bool]) -> Callable:
    """Devuelve una función que encuentra el resultado extremo según el criterio."""
    return lambda resultados: reduce(
        lambda a, b: a if criterio(a.promedio, b.promedio) else b, resultados
    )


mejor = extremo(lambda a, b: a >= b)
peor = extremo(lambda a, b: a <= b)


# ---------------------------------------------------------------------------
# 4. Análisis del grupo
# ---------------------------------------------------------------------------

def evaluar_grupo(estudiantes: Tuple[Estudiante, ...]) -> Tuple[Resultado, ...]:
    return tuple(map(evaluar, estudiantes))


def ranking(resultados: Tuple[Resultado, ...]) -> Tuple[Resultado, ...]:
    """Nueva tupla ordenada de mayor a menor promedio (sorted no muta)."""
    return tuple(sorted(resultados, key=lambda r: r.promedio, reverse=True))


def contar_por_estado(resultados: Tuple[Resultado, ...]) -> dict:
    """Cuenta cuántos estudiantes hay en cada estado, sin mutar nada:
    cada paso de reduce crea un diccionario nuevo."""
    return reduce(
        lambda conteo, r: {**conteo, r.estado: conteo.get(r.estado, 0) + 1},
        resultados,
        {"Aprobado": 0, "Supletorio": 0, "Reprobado": 0},
    )


def estadisticas(resultados: Tuple[Resultado, ...]) -> dict:
    promedios = tuple(map(lambda r: r.promedio, resultados))
    aprobados = filtrar_por(con_estado("Aprobado"))(resultados)
    return {
        "promedio_general": promedio(promedios),
        "mejor": mejor(resultados),
        "peor": peor(resultados),
        "porcentaje_aprobacion": round(len(aprobados) / len(resultados) * 100, 2),
        "conteo": contar_por_estado(resultados),
    }


# ---------------------------------------------------------------------------
# 5. Presentación (funciones que solo construyen texto)
# ---------------------------------------------------------------------------

def formatear_fila(posicion_y_resultado: Tuple[int, Resultado]) -> str:
    posicion, r = posicion_y_resultado
    return f"{posicion:>2}. {r.nombre:<16} {r.promedio:>6.2f}   {r.estado}"


def formatear_reporte(resultados: Tuple[Resultado, ...], titulo: str) -> str:
    ordenados = ranking(resultados)
    filas = map(formatear_fila, zip(range(1, len(ordenados) + 1), ordenados))
    est = estadisticas(resultados)
    conteo = est["conteo"]
    resumen = (
        f"Promedio general: {est['promedio_general']:.2f}",
        f"Mejor estudiante: {est['mejor'].nombre} ({est['mejor'].promedio:.2f})",
        f"Peor estudiante:  {est['peor'].nombre} ({est['peor'].promedio:.2f})",
        f"Aprobación: {est['porcentaje_aprobacion']:.2f} %",
        "Aprobados: {Aprobado} | Supletorio: {Supletorio} | Reprobados: {Reprobado}".format(**conteo),
    )
    linea = "-" * 44
    return "\n".join((titulo, linea, *filas, linea, *resumen))


# Pipeline declarativo: estudiantes -> resultados -> texto
reporte_normal = componer(evaluar_grupo, lambda rs: formatear_reporte(rs, "REPORTE DE CALIFICACIONES FINALES"))
reporte_bonificado = componer(
    lambda ests: tuple(map(bonificar(0.5), ests)),
    evaluar_grupo,
    lambda rs: formatear_reporte(rs, "REPORTE CON BONIFICACIÓN DE +0.5"),
)


def main() -> None:
    copia_antes = repr(ESTUDIANTES)
    print(reporte_normal(ESTUDIANTES))
    print()
    print(reporte_bonificado(ESTUDIANTES))
    print()
    # Demostración de inmutabilidad: los datos originales no cambiaron.
    print("¿Datos originales intactos?", repr(ESTUDIANTES) == copia_antes)


if __name__ == "__main__":
    main()
