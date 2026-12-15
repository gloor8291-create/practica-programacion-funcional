# Práctica: programación funcional con Python y GitHub

Programa que analiza las calificaciones finales de un grupo de estudiantes de la
Facultad de Ciencias Informáticas. Calcula promedios, clasifica a cada estudiante y
genera dos reportes sin usar `for` ni `while` (tampoco en comprensiones) y sin
modificar los datos originales.

## Conceptos aplicados

| Concepto | Dónde se aplica |
| --- | --- |
| Enfoque declarativo | `reporte_normal` y `reporte_bonificado`, armados con `componer` |
| Funciones puras | `sumar`, `promedio`, `clasificar`, `evaluar` |
| Inmutabilidad | `NamedTuple` y tuplas; `bonificar` usa `_replace` y crea objetos nuevos |
| Funciones de primera clase | `mejor` y `peor` son funciones guardadas en variables; otras se pasan como argumento |
| Funciones de orden superior | `componer`, `filtrar_por`, `con_estado`, `bonificar`, `extremo` |
| `lambda`, `map`, `filter`, `reduce`, `zip` | En todo el módulo |

## Ejecutar

```bash
python calificaciones.py
python -m unittest -v test_calificaciones
python verificar_restricciones.py
```

El último comando busca bucles en el código con `tokenize`, el analizador léxico de
Python, y comprueba que los datos originales no cambian.
