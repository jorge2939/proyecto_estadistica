"""Simulación de medias muestrales para el Proyecto A."""

from dataclasses import dataclass
from math import isfinite, sqrt

import numpy as np
from scipy import stats

from dominio.comun.metricas import error_estandar_mc, estandarizar_medias

UMBRAL_COLA = 2.0


@dataclass(frozen=True)
class ResultadoMuestra:
    """Series y estadísticas para una población y un tamaño de muestra."""

    poblacion: str
    n: int
    medias: np.ndarray
    medias_estandarizadas: np.ndarray
    media_teorica: float
    media_empirica: float
    ee_teorico: float
    ee_empirico: float
    probabilidad_simulada: float
    error_estandar_monte_carlo: float
    probabilidad_tlc: float
    probabilidad_exacta: float
    observaciones: np.ndarray | None


def ejecutar_parte_a(
    generador_aleatorio: np.random.Generator,
    *,
    repeticiones: int,
    tamanos_muestra: tuple[int, ...],
    media_normal: float,
    sigma_normal: float,
    escala_exponencial: float,
) -> tuple[ResultadoMuestra, ...]:
    """Compara medias y colas Monte Carlo con sus referencias teóricas."""
    if repeticiones < 2:
        raise ValueError("Se requieren al menos dos repeticiones para calcular el EE empírico.")
    if not tamanos_muestra or any(n <= 0 for n in tamanos_muestra):
        raise ValueError("Se requiere al menos un tamaño de muestra y todos deben ser positivos.")
    if not isfinite(media_normal):
        raise ValueError("La media normal debe ser finita.")
    if not isfinite(sigma_normal) or sigma_normal <= 0:
        raise ValueError("La desviación estándar normal debe ser finita y positiva.")
    if not isfinite(escala_exponencial) or escala_exponencial <= 0:
        raise ValueError("La escala exponencial debe ser finita y positiva.")

    probabilidad_tlc = float(stats.norm.sf(UMBRAL_COLA))
    tamano_referencia = max(tamanos_muestra)
    resultados = []
    for n in tamanos_muestra:
        forma = (repeticiones, n)
        muestras_normal = generador_aleatorio.normal(
            loc=media_normal, scale=sigma_normal, size=forma
        )
        muestras_exponencial = generador_aleatorio.exponential(
            scale=escala_exponencial, size=forma
        )

        # La suma de n exponenciales tiene forma n y la misma escala.
        limite_suma = escala_exponencial * (n + UMBRAL_COLA * sqrt(n))
        probabilidad_gamma = float(stats.gamma.sf(limite_suma, a=n, scale=escala_exponencial))

        resultados.append(
            _resumir_muestra(
                "Normal", n, muestras_normal.mean(axis=1), media_normal, sigma_normal,
                probabilidad_tlc, probabilidad_tlc,
                observaciones=muestras_normal.ravel() if n == tamano_referencia else None,
            )
        )
        resultados.append(
            _resumir_muestra(
                "Exponencial", n, muestras_exponencial.mean(axis=1), escala_exponencial,
                escala_exponencial,
                probabilidad_tlc, probabilidad_gamma,
                observaciones=muestras_exponencial.ravel() if n == tamano_referencia else None,
            )
        )

    return tuple(resultados)


def _resumir_muestra(
    poblacion: str,
    n: int,
    medias: np.ndarray,
    media_teorica: float,
    sigma: float,
    probabilidad_tlc: float,
    probabilidad_exacta: float,
    *,
    observaciones: np.ndarray | None,
) -> ResultadoMuestra:
    medias_estandarizadas = estandarizar_medias(medias, media_teorica, sigma, n)
    probabilidad_simulada = float(np.mean(medias_estandarizadas > UMBRAL_COLA))
    return ResultadoMuestra(
        poblacion=poblacion,
        n=n,
        medias=medias,
        medias_estandarizadas=medias_estandarizadas,
        media_teorica=media_teorica,
        media_empirica=float(medias.mean()),
        ee_teorico=sigma / sqrt(n),
        ee_empirico=float(medias.std(ddof=1)),
        probabilidad_simulada=probabilidad_simulada,
        error_estandar_monte_carlo=error_estandar_mc(probabilidad_simulada, medias.size),
        probabilidad_tlc=probabilidad_tlc,
        probabilidad_exacta=probabilidad_exacta,
        observaciones=observaciones,
    )
