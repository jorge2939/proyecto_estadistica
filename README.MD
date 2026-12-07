# Proyecto
Curso: Estadistica Inferencial
Proyecto A: Media y Teorema del Limite Central (TLC)

## Integrantes
- Jorge Moreno
- Rafael Belisario
- Benjamin Marroquin

## Instrucciones de ejecucion
1. Instalar dependencias:
   pip install -r requirements.txt
2. Ejecutar el proyecto principal (orquestador):
   python principal.py

## Estructura del Repositorio
- dominio/: Contiene la logica matematica pura por proyectos y funciones comunes.
- adaptadores/: Modulos para generar graficos y exportar tablas.
- salidas/proyecto_1/: Directorio donde se almacenan las figuras en alta resolucion y las tablas numericas del Proyecto A.

## Parametros y Semilla
- Semilla fija: SEMILLA = 701
- Repeticiones Monte Carlo: B = 10000 (B >= 10000)
- Tamanos de muestra: n en [5, 25, 100]

## Notaciones 
- Poblacion Normal:
  - Y_N ~ N(mu = 100, sigma = 20)
  - Sin recortar ni filtrar valores negativos para preservar la ley Normal.
- Poblacion Exponencial:
  - Y_E ~ Exp(media = 100) (en NumPy: scale = 100.0).
  - Varianza sigma^2 = 100^2, desviacion tipica real sigma = 100.
- Estandarizacion de medias:
  - U_n = (bar{Y}_n - mu) / (sigma / sqrt(n))
- Error Estandar Teorico:
  - EE_teorico = sigma / sqrt(n)
- Error Estandar Monte Carlo (EE_MC):
  - EE_MC = sqrt(r_estimado * (1 - r_estimado) / B)
- Contraste de colas P(U_n > 2):
  - Aproximacion Normal (TLC): 1 - Phi(2) ~= 0.02275
  - Probabilidad Gamma Exacta (Exponencial): Suma de n exponenciales sigue Gamma(a = n, scale = 100). Evento U_n > 2 equivale a que la suma supere 100*n + 200*sqrt(n).
