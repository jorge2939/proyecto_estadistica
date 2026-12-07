# Orquestador principal del proyecto de estadistica inferencial.
# Fija la semilla, ejecuta la simulacion y presenta los resultados numericos.

import sys
import numpy as np
import configuracion
from dominio.proyecto_1.parte_a import ejecutar_parte_a

def main():
    print("==================================================")
    print(" CURSO: ESTADISTICA INFERENCIAL")
    print(" PROYECTO A: MEDIA Y TEOREMA DEL LIMITE CENTRAL")
    print("==================================================")
    
    # Impresion de metadatos del entorno para reproducibilidad
    print(f"Version de Python: {sys.version.split()[0]}")
    print(f"Version de NumPy: {np.__version__}")
    print(f"Semilla utilizada: {configuracion.SEMILLA}")
    print(f"Repeticiones Monte Carlo (B): {configuracion.B}")
    print(f"Tamanos de muestra: {configuracion.TAMANOS_MUESTRA}")
    print("--------------------------------------------------")
    
    # Inicializacion del generador aleatorio con semilla fija
    generador_aleatorio = np.random.default_rng(configuracion.SEMILLA)
    
    # Ejecucion de los calculos y simulaciones de la parte A
    resultados_parte_a = ejecutar_parte_a(generador_aleatorio)
    
    # Presentacion de resultados de medias y errores estandar
    print("\n--- RESUMEN DE MEDIAS Y ERRORES ESTANDAR ---")
    for fila_resultado in resultados_parte_a['tablas']['medias_y_ee']:
        print(f"Poblacion: {fila_resultado['poblacion']:<12} | n = {fila_resultado['n']:<3} | Media Emp.: {fila_resultado['media_empirica']:.4f} | EE Emp.: {fila_resultado['ee_empirico']:.4f} (Teo: {fila_resultado['ee_teorico']:.4f})")
        
    # Presentacion de resultados del contraste de colas P(U_n > 2)
    print("\n--- RESUMEN DE CONTRASTE DE COLAS P(U_n > 2) ---")
    for fila_resultado in resultados_parte_a['tablas']['colas_probabilidad']:
        probabilidad_exacta_str = f"{fila_resultado['probabilidad_exacta']:.4f}" if fila_resultado['probabilidad_exacta'] is not None else "N/A"
        print(f"Poblacion: {fila_resultado['poblacion']:<12} | n = {fila_resultado['n']:<3} | P_Sim: {fila_resultado['probabilidad_simulada']:.4f} (EE_MC: {fila_resultado['error_estandar_monte_carlo']:.4f}) | TLC: {fila_resultado['probabilidad_teorema_limite_central']:.4f} | Exacta: {probabilidad_exacta_str}")

if __name__ == "__main__":
    main()
