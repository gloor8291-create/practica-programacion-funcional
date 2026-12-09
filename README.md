# Práctica: Programación Funcional con Python y GitHub

Programa que analiza las calificaciones finales de un grupo de estudiantes de la
Facultad de Ciencias Informáticas usando **programación funcional**.

## Conceptos aplicados

| Concepto | Dónde se aplica |
| --- | --- |
| Enfoque declarativo | Pipelines `reporte_normal` y `reporte_bonificado` con `componer` |
| Funciones puras | `sumar`, `promedio`, `clasificar`, `evaluar` |
| Inmutabilidad | `NamedTuple` y tuplas; `bonificar` usa `_replace` y crea objetos nuevos |
| Funciones de primera clase | Funciones guardadas en variables (`mejor`, `peor`) y pasadas como argumento |
| Funciones de orden superior | `componer`, `filtrar_por`, `con_estado`, `bonificar`, `extremo` |
| `lambda`, `map`, `filter`, `reduce`, `zip` | En todo el módulo |

**Restricciones cumplidas:** no se usa `for` ni `while` (ni en comprensiones) y no se
modifican las estructuras originales.

## Ejecutar

```bash
python calificaciones.py
python -m unittest -v test_calificaciones
python verificar_restricciones.py
```

`verificar_restricciones.py` revisa el código con el analizador léxico de Python
(`tokenize`) y confirma que no hay bucles y que los datos originales no cambian.
