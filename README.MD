# Proyecto A · Media y teorema del límite central

Curso de Estadística Inferencial, Universidad de Carabobo, FaCyT.
Integrantes: Jorge Moreno, Rafael Belisario y Benjamin Marroquin.

El proyecto compara la distribución de la latencia media de un servicio para
poblaciones normal y exponencial sintéticas. El enunciado está en las páginas
57–62 de [Unidad I · Distribuciones muestrales](docs/Unidad_I_Distribuciones_Muestrales.pdf).

## Ejecución

Desde la raíz del repositorio, con Python 3.10 o posterior:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python principal.py
python -m unittest discover -s pruebas
```

El programa muestra los resultados en consola y genera estos archivos en
`salidas/proyecto_1/`:

| Archivo | Contenido |
| --- | --- |
| `tablas/medias_y_ee.csv` | Medias y errores estándar en milisegundos |
| `tablas/colas_probabilidad.csv` | Probabilidades simuladas, teóricas y exactas, con EE Monte Carlo |
| `figuras/histogramas_medias.png` | Distribución de las medias y referencia normal para las seis combinaciones |
| `figuras/histogramas_estandarizados.png` | Distribución de las medias estandarizadas, con ejes comunes y normal estándar |
| `figuras/a_poblaciones_crudas.png` | Latencias individuales de las dos poblaciones, tomadas de las repeticiones del mayor tamaño de muestra |
| [`informe_proyecto_a.pdf`](salidas/proyecto_1/informe_proyecto_a.pdf) | Informe de cinco páginas con método, tablas, figuras, interpretación y limitaciones |

La ejecución también conserva las rutas de salida `a_medias_y_ee.csv`,
`a_colas_probabilidad.csv` y `a_tlc_convergencia.png`.

El informe registra las versiones exactas de Python, NumPy, SciPy y Matplotlib
usadas en cada ejecución. Para repetir los resultados en otro equipo, instale
esas mismas versiones y conserve la semilla y los parámetros.

## Diseño del experimento

La semilla es 701. Para cada tamaño n en (5, 25, 100) se simulan B = 10 000
muestras independientes de cada población. Las latencias dentro de cada muestra
son independientes e idénticamente distribuidas. La normal tiene media de
100 ms y desviación estándar de 20 ms. Se conservan sus posibles valores
negativos. La exponencial tiene escala de 100 ms, que también es su media y
su desviación estándar.

El error estándar teórico de la media es σ/√n. El empírico es la desviación
estándar de las B medias simuladas, con divisor B − 1. El contraste compara
la frecuencia de Uₙ > 2 con la cola normal estándar y con la cola gamma
exacta para la población exponencial.

Aumentar n reduce el error estándar de la media y mejora la aproximación normal
para la población exponencial. Aumentar B reduce el error Monte Carlo de la
probabilidad estimada. A n fijo, cuadruplicar B reduce ese error a la mitad.

## Organización del código

- `principal.py` configura y ejecuta el experimento, muestra las tablas y genera los archivos.
- `configuracion.py` contiene la semilla y los parámetros del ejercicio.
- `dominio/proyecto_1/parte_a.py` simula las muestras y devuelve las series y sus resúmenes.
- `dominio/comun/metricas.py` contiene los cálculos reutilizables.
- `adaptadores/` convierte los resultados a CSV, PNG y PDF.
