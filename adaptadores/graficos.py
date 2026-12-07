# ==============================================================================
# ADAPTADOR DE GRAFICOS (MATPLOTLIB)
# Genera y guarda las figuras en alta resolucion (300 dpi) para el Proyecto A.
# ==============================================================================

import os
import numpy as np
import matplotlib.pyplot as plt
import scipy.stats as stats


def graficar_proyecto_1_a(distribuciones: dict, carpeta_salida: str) -> None:
    """
    Genera y guarda las figuras del Proyecto 1 Parte A en la carpeta especificada:
    1. a_poblaciones_crudas.png: Histogramas de datos individuales de la Normal y Exponencial.
    2. a_tlc_convergencia.png: Cuadricula 2x3 con histogramas de densidad de U_n y curva N(0,1).
    """
    os.makedirs(carpeta_salida, exist_ok=True)
    
    # Configuracion general de estilo para graficos limpios y profesionales
    plt.rcParams.update({
        'font.size': 10,
        'axes.labelsize': 11,
        'axes.titlesize': 12,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'figure.autolayout': True
    })

    # ==========================================================================
    # FIGURA 1: a_poblaciones_crudas.png
    # ==========================================================================
    figura_1, ejes_1 = plt.subplots(1, 2, figsize=(12, 5))
    
    # Tomamos como referencia el tamano de muestra mayor (n=100) para ver la poblacion cruda
    tamano_referencia = list(distribuciones['datos_crudos_normal'].keys())[-1]
    datos_normal_crudos = distribuciones['datos_crudos_normal'][tamano_referencia].flatten()
    datos_exponencial_crudos = distribuciones['datos_crudos_exponencial'][tamano_referencia].flatten()

    # Histograma poblacion Normal
    ejes_1[0].hist(datos_normal_crudos, bins=40, density=True, color='skyblue', edgecolor='black', alpha=0.7)
    ejes_1[0].set_title('Poblacion Normal: N(mu=100, sigma=20)')
    ejes_1[0].set_xlabel('Valor de Y')
    ejes_1[0].set_ylabel('Densidad')
    ejes_1[0].grid(True, linestyle='--', alpha=0.5)

    # Histograma poblacion Exponencial
    ejes_1[1].hist(datos_exponencial_crudos, bins=40, density=True, color='salmon', edgecolor='black', alpha=0.7)
    ejes_1[1].set_title('Poblacion Exponencial: Exp(media=100)')
    ejes_1[1].set_xlabel('Valor de Y')
    ejes_1[1].set_ylabel('Densidad')
    ejes_1[1].grid(True, linestyle='--', alpha=0.5)

    ruta_figura_1 = os.path.join(carpeta_salida, 'a_poblaciones_crudas.png')
    figura_1.savefig(ruta_figura_1, dpi=300)
    plt.close(figura_1)

    # ==========================================================================
    # FIGURA 2: a_tlc_convergencia.png (Cuadr?cula 2 filas x 3 columnas)
    # Fila 0: Normal, Fila 1: Exponencial
    # Columnas: n en [5, 25, 100]
    # ==========================================================================
    tamanos_muestra = sorted(list(distribuciones['medias_estandarizadas_normal'].keys()))
    figura_2, ejes_2 = plt.subplots(2, len(tamanos_muestra), figsize=(15, 8), sharex=True, sharey=True)

    # Rango eje X para la curva teorica N(0,1)
    rango_eje_x = np.linspace(-4, 4, 200)
    curva_normal_estandar = stats.norm.pdf(rango_eje_x, loc=0.0, scale=1.0)

    for indice_columna, tamano_muestra in enumerate(tamanos_muestra):
        # --- Fila Normal ---
        eje_normal = ejes_2[0, indice_columna]
        datos_estandarizados_normal = distribuciones['medias_estandarizadas_normal'][tamano_muestra]
        
        eje_normal.hist(datos_estandarizados_normal, bins=35, density=True, color='skyblue', edgecolor='black', alpha=0.6, label='Simulacion (U_n)')
        eje_normal.plot(rango_eje_x, curva_normal_estandar, 'r-', linewidth=2, label='N(0,1) Teorica')
        eje_normal.set_title(f'Poblacion Normal (n = {tamano_muestra})')
        eje_normal.set_ylabel('Densidad')
        eje_normal.grid(True, linestyle='--', alpha=0.5)
        if indice_columna == 0:
            eje_normal.legend(loc='upper right', fontsize=8)

        # --- Fila Exponencial ---
        eje_exponencial = ejes_2[1, indice_columna]
        datos_estandarizados_exponencial = distribuciones['medias_estandarizadas_exponencial'][tamano_muestra]
        
        eje_exponencial.hist(datos_estandarizados_exponencial, bins=35, density=True, color='salmon', edgecolor='black', alpha=0.6, label='Simulacion (U_n)')
        eje_exponencial.plot(rango_eje_x, curva_normal_estandar, 'r-', linewidth=2, label='N(0,1) Teorica')
        eje_exponencial.set_title(f'Poblacion Exponencial (n = {tamano_muestra})')
        eje_exponencial.set_xlabel('Valor estandarizado U_n')
        eje_exponencial.set_ylabel('Densidad')
        eje_exponencial.grid(True, linestyle='--', alpha=0.5)
        if indice_columna == 0:
            eje_exponencial.legend(loc='upper right', fontsize=8)

    ruta_figura_2 = os.path.join(carpeta_salida, 'a_tlc_convergencia.png')
    figura_2.savefig(ruta_figura_2, dpi=300)
    plt.close(figura_2)
