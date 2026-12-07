"""Funciones estadísticas reutilizables para el curso."""

from math import isfinite, sqrt
import warnings

import numpy as np


def error_estandar_mc(proporcion_estimada: float, repeticiones_b: int) -> float:
    """Calcula el error estándar Monte Carlo de una proporción."""
    if repeticiones_b <= 0:
        raise ValueError("El número de repeticiones B debe ser mayor que 0.")
    if not 0.0 <= proporcion_estimada <= 1.0:
        raise ValueError("La proporción estimada debe estar entre 0 y 1.")
    if proporcion_estimada in (0.0, 1.0):
        warnings.warn(
            f"La proporción estimada es {proporcion_estimada:.0f}. "
            "El error estándar Monte Carlo estimado es poco informativo.",
            UserWarning,
            stacklevel=2,
        )
    return sqrt(proporcion_estimada * (1.0 - proporcion_estimada) / repeticiones_b)


def estandarizar_medias(
    medias_muestrales: np.ndarray,
    media_poblacional: float,
    sigma_poblacional: float,
    tamano_muestra: int,
) -> np.ndarray:
    """Estandariza las medias usando el error estándar poblacional."""
    if tamano_muestra <= 0:
        raise ValueError("El tamaño de muestra n debe ser mayor que 0.")
    if not isfinite(sigma_poblacional) or sigma_poblacional <= 0:
        raise ValueError("La desviación estándar sigma debe ser finita y positiva.")

    error_estandar_teorico = sigma_poblacional / sqrt(tamano_muestra)
    return (medias_muestrales - media_poblacional) / error_estandar_teorico
