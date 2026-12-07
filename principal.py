"""Ejecuta y presenta el Proyecto A de Estadística Inferencial."""

from pathlib import Path
from platform import python_version

import matplotlib
import numpy as np
import scipy

import configuracion
from adaptadores.exportadores import exportar_tablas
from adaptadores.graficos import guardar_histogramas
from adaptadores.informe import guardar_informe
from dominio.proyecto_1.parte_a import ejecutar_parte_a


def main(directorio_salida: Path | None = None) -> None:
    if directorio_salida is None:
        directorio_salida = Path(__file__).resolve().parent / "salidas" / "proyecto_1"

    resultados = ejecutar_parte_a(
        np.random.default_rng(configuracion.SEMILLA),
        repeticiones=configuracion.B,
        tamanos_muestra=configuracion.TAMANOS_MUESTRA,
        media_normal=configuracion.POBLACION_NORMAL_MU,
        sigma_normal=configuracion.POBLACION_NORMAL_SIGMA,
        escala_exponencial=configuracion.POBLACION_EXPONENCIAL_ESCALA,
    )

    print("Proyecto A · Media y teorema del límite central")
    print(
        f"Python {python_version()} · NumPy {np.__version__} · "
        f"SciPy {scipy.__version__} · Matplotlib {matplotlib.__version__}"
    )
    tamanos = ", ".join(map(str, configuracion.TAMANOS_MUESTRA))
    print(f"Semilla {configuracion.SEMILLA} · B = {configuracion.B} · n = {tamanos}")

    print("\nMedias y errores estándar (ms)")
    print(
        f"{'Población':<12} {'n':>3} {'Media teórica':>14} {'Media empírica':>15} "
        f"{'EE teórico':>11} {'EE empírico':>11}"
    )
    for fila in resultados:
        print(
            f"{fila.poblacion:<12} {fila.n:>3} {fila.media_teorica:>14.4f} "
            f"{fila.media_empirica:>15.4f} {fila.ee_teorico:>11.4f} {fila.ee_empirico:>11.4f}"
        )

    print("\nProbabilidad de cola P(U_n > 2)")
    print(f"{'Población':<12} {'n':>3} {'Simulada':>9} {'EE MC':>9} {'TLC':>9} {'Exacta':>9}")
    for fila in resultados:
        print(
            f"{fila.poblacion:<12} {fila.n:>3} {fila.probabilidad_simulada:>9.5f} "
            f"{fila.error_estandar_monte_carlo:>9.5f} {fila.probabilidad_tlc:>9.5f} "
            f"{fila.probabilidad_exacta:>9.5f}"
        )

    exportar_tablas(resultados, directorio_salida / "tablas")
    figuras = guardar_histogramas(resultados, directorio_salida / "figuras")
    informe = directorio_salida / "informe_proyecto_a.pdf"
    guardar_informe(resultados, semilla=configuracion.SEMILLA, figuras=figuras, destino=informe)
    print(f"\nTablas, figuras e informe guardados en {directorio_salida}")


if __name__ == "__main__":
    main()
