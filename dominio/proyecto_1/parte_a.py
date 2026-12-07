"""
Logica pura del Proyecto A (Unidad I):
Simulacion y calculos teoricos de distribuciones muestrales y Teorema del Limite Central (TLC).
"""

import numpy as np
import scipy.stats as stats

import configuracion
from dominio.comun.metricas import error_estandar_mc, estandarizar_medias


def ejecutar_parte_a(generador_aleatorio: np.random.Generator) -> dict:
    """
    Ejecuta la simulacion Monte Carlo y los calculos teoricos para la Parte A del Proyecto 1.
    """
    cantidad_repeticiones = configuracion.B
    tamannos_muestra = configuracion.TAMANOS_MUESTRA

    media_poblacion_normal = configuracion.POBLACION_NORMAL_MU
    sigma_poblacion_normal = configuracion.POBLACION_NORMAL_SIGMA

    media_poblacion_exponencial = configuracion.POBLACION_EXPONENCIAL_MEDIA
    escala_poblacion_exponencial = configuracion.POBLACION_EXPONENCIAL_ESCALA
    sigma_poblacion_exponencial = configuracion.POBLACION_EXPONENCIAL_SIGMA

    # Contenedores para distribuciones y datos crudos
    datos_crudos_normal_dict = {}
    datos_crudos_exponencial_dict = {}
    
    medias_muestrales_normal_dict = {}
    medias_muestrales_exponencial_dict = {}
    
    medias_estandarizadas_normal_dict = {}
    medias_estandarizadas_exponencial_dict = {}

    # Listas para almacenar las filas de las tablas de resultados
    tabla_medias_y_ee_filas = []
    tabla_colas_probabilidad_filas = []

    # Aproximacion Normal teorica para P(U_n > 2) segun el Teorema del Limite Central
    probabilidad_teorica_teorema_limite_central = float(1.0 - stats.norm.cdf(2.0))

    for tamano_muestra in tamannos_muestra:
        # 1. Generacion de datos sinteticos de forma (B, n)
        datos_normal = generador_aleatorio.normal(loc=media_poblacion_normal, scale=sigma_poblacion_normal, size=(cantidad_repeticiones, tamano_muestra))
        datos_crudos_normal_dict[tamano_muestra] = datos_normal

        datos_exponencial = generador_aleatorio.exponential(scale=escala_poblacion_exponencial, size=(cantidad_repeticiones, tamano_muestra))
        datos_crudos_exponencial_dict[tamano_muestra] = datos_exponencial

        # 2. Calculo de medias y errores estandar
        medias_muestrales_normal = np.mean(datos_normal, axis=1)
        medias_muestrales_exponencial = np.mean(datos_exponencial, axis=1)
        
        medias_muestrales_normal_dict[tamano_muestra] = medias_muestrales_normal
        medias_muestrales_exponencial_dict[tamano_muestra] = medias_muestrales_exponencial

        # Medias empiricas y desviaciones estandar empiricas de las B medias
        media_empirica_normal = float(np.mean(medias_muestrales_normal))
        desviacion_empirica_normal = float(np.std(medias_muestrales_normal, ddof=1))

        media_empirica_exponencial = float(np.mean(medias_muestrales_exponencial))
        desviacion_empirica_exponencial = float(np.std(medias_muestrales_exponencial, ddof=1))

        # Error Estandar teorico: EE_teorico = sigma / sqrt(n)
        error_estandar_teorico_normal = float(sigma_poblacion_normal / np.sqrt(tamano_muestra))
        error_estandar_teorico_exponencial = float(sigma_poblacion_exponencial / np.sqrt(tamano_muestra))

        # Guardar en la tabla de medias y errores estandar
        tabla_medias_y_ee_filas.append({
            'poblacion': 'Normal',
            'n': tamano_muestra,
            'media_teorica': media_poblacion_normal,
            'media_empirica': media_empirica_normal,
            'ee_teorico': error_estandar_teorico_normal,
            'ee_empirico': desviacion_empirica_normal
        })
        tabla_medias_y_ee_filas.append({
            'poblacion': 'Exponencial',
            'n': tamano_muestra,
            'media_teorica': media_poblacion_exponencial,
            'media_empirica': media_empirica_exponencial,
            'ee_teorico': error_estandar_teorico_exponencial,
            'ee_empirico': desviacion_empirica_exponencial
        })

        # 3. Estandarizacion de las medias muestrales (U_n)
        medias_estandarizadas_normal = estandarizar_medias(medias_muestrales_normal, media_poblacion_normal, sigma_poblacion_normal, tamano_muestra)
        medias_estandarizadas_exponencial = estandarizar_medias(medias_muestrales_exponencial, media_poblacion_exponencial, sigma_poblacion_exponencial, tamano_muestra)

        medias_estandarizadas_normal_dict[tamano_muestra] = medias_estandarizadas_normal
        medias_estandarizadas_exponencial_dict[tamano_muestra] = medias_estandarizadas_exponencial

        # 4. Contraste de colas P(U_n > 2)
        # Poblacion Normal
        probabilidad_simulada_normal = float(np.mean(medias_estandarizadas_normal > 2.0))
        error_estandar_monte_carlo_normal = error_estandar_mc(probabilidad_simulada_normal, cantidad_repeticiones)

        tabla_colas_probabilidad_filas.append({
            'poblacion': 'Normal',
            'n': tamano_muestra,
            'probabilidad_simulada': probabilidad_simulada_normal,
            'error_estandar_monte_carlo': error_estandar_monte_carlo_normal,
            'probabilidad_teorema_limite_central': probabilidad_teorica_teorema_limite_central,
            'probabilidad_exacta': probabilidad_teorica_teorema_limite_central
        })

        # Poblacion Exponencial
        probabilidad_simulada_exponencial = float(np.mean(medias_estandarizadas_exponencial > 2.0))
        error_estandar_monte_carlo_exponencial = error_estandar_mc(probabilidad_simulada_exponencial, cantidad_repeticiones)

        # Probabilidad Gamma Exacta (solo para la Exponencial)
        limite_suma = escala_poblacion_exponencial * tamano_muestra + 2.0 * escala_poblacion_exponencial * np.sqrt(tamano_muestra)
        probabilidad_gamma_exacta = float(1.0 - stats.gamma.cdf(limite_suma, a=tamano_muestra, scale=escala_poblacion_exponencial))

        tabla_colas_probabilidad_filas.append({
            'poblacion': 'Exponencial',
            'n': tamano_muestra,
            'probabilidad_simulada': probabilidad_simulada_exponencial,
            'error_estandar_monte_carlo': error_estandar_monte_carlo_exponencial,
            'probabilidad_teorema_limite_central': probabilidad_teorica_teorema_limite_central,
            'probabilidad_exacta': probabilidad_gamma_exacta
        })

    resultados = {
        'tablas': {
            'medias_y_ee': tabla_medias_y_ee_filas,
            'colas_probabilidad': tabla_colas_probabilidad_filas
        },
        'distribuciones': {
            'datos_crudos_normal': datos_crudos_normal_dict,
            'datos_crudos_exponencial': datos_crudos_exponencial_dict,
            'medias_muestrales_normal': medias_muestrales_normal_dict,
            'medias_muestrales_exponencial': medias_muestrales_exponencial_dict,
            'medias_estandarizadas_normal': medias_estandarizadas_normal_dict,
            'medias_estandarizadas_exponencial': medias_estandarizadas_exponencial_dict
        }
    }

    return resultados
