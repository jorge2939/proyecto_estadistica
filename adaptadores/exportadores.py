# ==============================================================================
# ADAPTADOR DE EXPORTADORES
# Guarda las tablas de resultados numericos en formato CSV para el informe.
# ==============================================================================

os = __import__('os')
csv = __import__('csv')


def exportar_tablas_proyecto_1_a(tablas: dict, carpeta_salida: str) -> None:
    """
    Exporta las tablas del Proyecto 1 Parte A a archivos CSV en la carpeta especificada:
    1. a_medias_y_ee.csv: Media teorica vs empirica y EE teorico vs empirico.
    2. a_colas_probabilidad.csv: Comparacion de P(U_n > 2) entre Simulacion, TLC y Gamma exacta.
    """
    os.makedirs(carpeta_salida, exist_ok=True)

    # ==========================================================================
    # 1. Exportar a_medias_y_ee.csv
    # ==========================================================================
    ruta_archivo_medias = os.path.join(carpeta_salida, 'a_medias_y_ee.csv')
    filas_medias = tablas['medias_y_ee']

    if filas_medias:
        nombres_columnas_medias = list(filas_medias[0].keys())
        with open(ruta_archivo_medias, mode='w', newline='', encoding='ascii') as archivo_csv:
            escritor_csv = csv.DictWriter(archivo_csv, fieldnames=nombres_columnas_medias)
            escritor_csv.writeheader()
            for fila in filas_medias:
                escritor_csv.writerow(fila)

    # ==========================================================================
    # 2. Exportar a_colas_probabilidad.csv
    # ==========================================================================
    ruta_archivo_colas = os.path.join(carpeta_salida, 'a_colas_probabilidad.csv')
    filas_colas = tablas['colas_probabilidad']

    if filas_colas:
        nombres_columnas_colas = list(filas_colas[0].keys())
        with open(ruta_archivo_colas, mode='w', newline='', encoding='ascii') as archivo_csv:
            escritor_csv = csv.DictWriter(archivo_csv, fieldnames=nombres_columnas_colas)
            escritor_csv.writeheader()
            for fila in filas_colas:
                escritor_csv.writerow(fila)
