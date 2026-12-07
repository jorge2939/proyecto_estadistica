"""
Funciones estadisticas puras reutilizables para el dominio del curso de Estadistica Inferencial.
"""

import warnings
import numpy as np


py_advertencia = warnings


def error_estandar_mc(proporcion_estimada: float, repeticiones_b: int) -> float:
    """
    Calcula el Error Estandar Monte Carlo (EE_MC) para una proporcion estimada.
    EE_MC = sqrt(proporcion_estimada * (1 - proporcion_estimada) / repeticiones_b)
    
    Si la proporcion estimada es 0 o 1, emite una advertencia indicando que la estimacion
    del error estandar es poco informativa.
    """
    if proporcion_estimada <= 0.0 or proporcion_estimada >= 1.0:
        py_advertencia.warn(
            f"Advertencia: proporcion_estimada = {proporcion_estimada}. La proporcion estimada es 0 o 1, "
            "por lo que la estimacion del error estandar Monte Carlo es poco informativa.",
            UserWarning
        )
    
    if repeticiones_b <= 0:
        raise ValueError("El numero de repeticiones B debe ser mayor que 0.")
        
    ee_mc_calculado = np.sqrt(proporcion_estimada * (1.0 - proporcion_estimada) / repeticiones_b)
    return float(ee_mc_calculado)


def estandarizar_medias(medias_muestrales: np.ndarray, media_poblacional: float, sigma_poblacional: float, tamano_muestra: int) -> np.ndarray:
    """
    Estandariza las medias muestrales para obtener U_n.
    U_n = (medias_muestrales - media_poblacional) / (sigma_poblacional / sqrt(tamano_muestra))
    """
    if tamano_muestra <= 0:
        raise ValueError("El tamano de muestra n debe ser mayor que 0.")
    if sigma_poblacional <= 0:
        raise ValueError("La desviacion estandar sigma debe ser mayor que 0.")
        
    error_estandar_teorico = sigma_poblacional / np.sqrt(tamano_muestra)
    medias_estandarizadas = (medias_muestrales - media_poblacional) / error_estandar_teorico
    return medias_estandarizadas
