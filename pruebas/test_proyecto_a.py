import math
import unittest

import numpy as np

from dominio.comun.metricas import error_estandar_mc
from dominio.proyecto_1.parte_a import ejecutar_parte_a


class ProyectoATest(unittest.TestCase):
    def test_las_latencias_graficadas_provienen_de_las_muestras_simuladas(self):
        resultados = ejecutar_parte_a(
            np.random.default_rng(701),
            repeticiones=2000,
            tamanos_muestra=(25, 5),
            media_normal=100.0,
            sigma_normal=20.0,
            escala_exponencial=100.0,
        )

        for resultado in resultados:
            with self.subTest(poblacion=resultado.poblacion, n=resultado.n):
                if resultado.n == 25:
                    muestras = resultado.observaciones.reshape(2000, 25)
                    np.testing.assert_array_equal(muestras.mean(axis=1), resultado.medias)
                else:
                    self.assertIsNone(resultado.observaciones)

    def test_la_escala_exponencial_gobierna_muestreo_y_estandarizacion(self):
        def simular(escala):
            return ejecutar_parte_a(
                np.random.default_rng(701),
                repeticiones=1000,
                tamanos_muestra=(25,),
                media_normal=100.0,
                sigma_normal=20.0,
                escala_exponencial=escala,
            )

        normal, exponencial = simular(100.0)
        misma_normal, doble_exponencial = simular(200.0)
        np.testing.assert_array_equal(normal.medias, misma_normal.medias)
        np.testing.assert_allclose(doble_exponencial.medias, 2 * exponencial.medias)
        np.testing.assert_allclose(
            doble_exponencial.medias_estandarizadas, exponencial.medias_estandarizadas
        )
        self.assertEqual(doble_exponencial.media_teorica, 200.0)
        self.assertEqual(doble_exponencial.ee_teorico, 2 * exponencial.ee_teorico)
        self.assertAlmostEqual(
            doble_exponencial.probabilidad_exacta, exponencial.probabilidad_exacta
        )

    def test_colas_exactas_con_referencias_independientes(self):
        normal, exponencial = ejecutar_parte_a(
            np.random.default_rng(701),
            repeticiones=2000,
            tamanos_muestra=(5,),
            media_normal=100.0,
            sigma_normal=20.0,
            escala_exponencial=100.0,
        )
        limite_suma_escalada = 5 + 2 * math.sqrt(5)
        referencia_gamma = math.exp(-limite_suma_escalada) * sum(
            limite_suma_escalada**k / math.factorial(k) for k in range(5)
        )
        self.assertAlmostEqual(normal.probabilidad_exacta, math.erfc(math.sqrt(2)) / 2)
        self.assertAlmostEqual(exponencial.probabilidad_exacta, referencia_gamma)
        self.assertAlmostEqual(exponencial.probabilidad_tlc, normal.probabilidad_exacta)
        self.assertEqual(
            exponencial.probabilidad_simulada,
            float(np.mean(exponencial.medias_estandarizadas > 2)),
        )

    def test_error_mc_advierte_en_extremos_y_rechaza_proporciones_invalidas(self):
        for proporcion in (0.0, 1.0):
            with self.subTest(proporcion=proporcion), self.assertWarns(UserWarning):
                self.assertEqual(error_estandar_mc(proporcion, 10_000), 0.0)
        for proporcion in (-0.01, 1.01, float("nan")):
            with self.subTest(proporcion=proporcion), self.assertRaises(ValueError):
                error_estandar_mc(proporcion, 10_000)
