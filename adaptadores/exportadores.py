"""Exportación de las tablas del Proyecto A a CSV."""

import csv
from pathlib import Path

from dominio.proyecto_1.parte_a import ResultadoMuestra


def exportar_tablas(resultados: tuple[ResultadoMuestra, ...], directorio: Path) -> None:
    directorio.mkdir(parents=True, exist_ok=True)
    tablas = {
        "medias_y_ee": (
            "poblacion", "n", "media_teorica", "media_empirica", "ee_teorico", "ee_empirico",
        ),
        "colas_probabilidad": (
            "poblacion", "n", "probabilidad_simulada", "error_estandar_monte_carlo",
            "probabilidad_tlc", "probabilidad_exacta",
        ),
    }
    for nombre, columnas in tablas.items():
        filas = [tuple(getattr(resultado, columna) for columna in columnas) for resultado in resultados]
        _escribir_tabla(directorio / f"{nombre}.csv", columnas, filas)
        columnas_originales = tuple(
            "probabilidad_teorema_limite_central" if columna == "probabilidad_tlc" else columna
            for columna in columnas
        )
        _escribir_tabla(directorio / f"a_{nombre}.csv", columnas_originales, filas)


def _escribir_tabla(ruta: Path, columnas: tuple[str, ...], filas: list[tuple]) -> None:
    with ruta.open("w", encoding="utf-8", newline="") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow(columnas)
        escritor.writerows(filas)
