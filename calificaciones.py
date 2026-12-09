from functools import reduce
from typing import Callable, NamedTuple, Tuple


class Estudiante(NamedTuple):
    nombre: str
    notas: Tuple[float, ...]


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

ESTUDIANTES: Tuple[Estudiante, ...] = tuple(
    map(lambda par: Estudiante(*par), zip(NOMBRES, NOTAS))
)


def sumar(valores: Tuple[float, ...]) -> float:
    return reduce(lambda acumulado, valor: acumulado + valor, valores, 0.0)


def promedio(valores: Tuple[float, ...]) -> float:
    return round(sumar(valores) / len(valores), 2) if valores else 0.0


def clasificar(nota: float) -> str:
    return (
        "Aprobado" if nota >= NOTA_APROBACION
        else "Supletorio" if nota >= NOTA_SUPLETORIO
        else "Reprobado"
    )


def evaluar(estudiante: Estudiante) -> Resultado:
    final = promedio(estudiante.notas)
    return Resultado(estudiante.nombre, final, clasificar(final))


def componer(*funciones: Callable) -> Callable:
    return lambda x: reduce(lambda valor, f: f(valor), funciones, x)


def filtrar_por(predicado: Callable[[Resultado], bool]) -> Callable:
    return lambda resultados: tuple(filter(predicado, resultados))


def con_estado(estado: str) -> Callable[[Resultado], bool]:
    return lambda resultado: resultado.estado == estado


def bonificar(puntos: float) -> Callable[[Estudiante], Estudiante]:
    return lambda est: est._replace(
        notas=tuple(map(lambda n: min(10.0, n + puntos), est.notas))
    )


def extremo(criterio: Callable[[float, float], bool]) -> Callable:
    return lambda resultados: reduce(
        lambda a, b: a if criterio(a.promedio, b.promedio) else b, resultados
    )


mejor = extremo(lambda a, b: a >= b)
peor = extremo(lambda a, b: a <= b)


def evaluar_grupo(estudiantes: Tuple[Estudiante, ...]) -> Tuple[Resultado, ...]:
    return tuple(map(evaluar, estudiantes))


def ranking(resultados: Tuple[Resultado, ...]) -> Tuple[Resultado, ...]:
    return tuple(sorted(resultados, key=lambda r: r.promedio, reverse=True))


def contar_por_estado(resultados: Tuple[Resultado, ...]) -> dict:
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
    print("¿Datos originales intactos?", repr(ESTUDIANTES) == copia_antes)


if __name__ == "__main__":
    main()
