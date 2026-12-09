import unittest

import calificaciones as c


class PruebasFuncionales(unittest.TestCase):

    def test_promedio(self):
        self.assertEqual(c.promedio((9.0, 8.5, 9.5)), 9.0)
        self.assertEqual(c.promedio(()), 0.0)

    def test_clasificar(self):
        self.assertEqual(c.clasificar(7.0), "Aprobado")
        self.assertEqual(c.clasificar(5.0), "Supletorio")
        self.assertEqual(c.clasificar(4.99), "Reprobado")

    def test_funcion_pura(self):
        est = c.ESTUDIANTES[0]
        self.assertEqual(c.evaluar(est), c.evaluar(est))

    def test_bonificar_no_muta(self):
        original = c.ESTUDIANTES[1]
        nuevo = c.bonificar(1.0)(original)
        self.assertEqual(original.notas, (6.0, 5.5, 7.0))
        self.assertEqual(nuevo.notas, (7.0, 6.5, 8.0))
        self.assertEqual(c.bonificar(2.0)(c.ESTUDIANTES[4]).notas, (10.0, 10.0, 10.0))

    def test_inmutabilidad(self):
        with self.assertRaises(AttributeError):
            c.ESTUDIANTES[0].nombre = "Otro"
        with self.assertRaises(TypeError):
            c.ESTUDIANTES[0].notas[0] = 0.0

    def test_estadisticas(self):
        resultados = c.evaluar_grupo(c.ESTUDIANTES)
        est = c.estadisticas(resultados)
        self.assertEqual(est["mejor"].nombre, "Sofía Macías")
        self.assertEqual(est["peor"].nombre, "Carlos Vera")
        self.assertEqual(est["conteo"], {"Aprobado": 4, "Supletorio": 3, "Reprobado": 1})
        self.assertEqual(est["porcentaje_aprobacion"], 50.0)

    def test_componer(self):
        f = c.componer(lambda x: x + 1, lambda x: x * 2)
        self.assertEqual(f(3), 8)


if __name__ == "__main__":
    unittest.main()
