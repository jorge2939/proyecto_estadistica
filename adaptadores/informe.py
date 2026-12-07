"""Informe PDF del Proyecto A generado a partir de la ejecución."""

from math import sqrt
from pathlib import Path
from platform import python_version
from textwrap import fill

import matplotlib
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.figure import Figure
from matplotlib.image import imread
import numpy as np
import scipy

from dominio.proyecto_1.parte_a import ResultadoMuestra

COLOR_TITULO = "#18384b"


def guardar_informe(
    resultados: tuple[ResultadoMuestra, ...],
    *,
    semilla: int,
    figuras: tuple[Path, Path],
    destino: Path,
) -> None:
    """Genera un informe de cinco páginas con las tablas y figuras de la ejecución."""
    normal = next(fila for fila in resultados if fila.poblacion == "Normal")
    exponenciales = sorted(
        (fila for fila in resultados if fila.poblacion == "Exponencial"),
        key=lambda fila: fila.n,
    )
    menor_n, mayor_n = exponenciales[0], exponenciales[-1]
    repeticiones = normal.medias.size
    repeticiones_texto = f"{repeticiones:,}".replace(",", "\u00a0")
    cuatro_veces_b = f"{4 * repeticiones:,}".replace(",", "\u00a0")
    tamanos = ", ".join(str(fila.n) for fila in exponenciales)
    sigma_normal = normal.ee_teorico * sqrt(normal.n)

    with PdfPages(destino, metadata={"Title": "Proyecto A · Media y TLC"}) as pdf:
        pagina = _pagina(1, "Media y teorema del límite central", "Método y reproducibilidad")
        _parrafo(
            pagina, 0.805,
            "Jorge Moreno · Rafael Belisario · Benjamin Marroquin",
        )
        _seccion(
            pagina, 0.74, "Pregunta de estudio",
            "¿Cómo influye el tamaño de muestra en la precisión y en la forma de la "
            "distribución de la latencia media de un servicio? Se estudian una población "
            "normal y una asimétrica. Las medias estandarizadas permiten comparar "
            "la forma de ambas distribuciones en una escala común.",
        )
        _seccion(
            pagina, 0.615, "Diseño de la simulación",
            f"Para cada población y tamaño n = {tamanos} se generaron {repeticiones_texto} "
            "muestras de n latencias independientes e idénticamente distribuidas dentro "
            "de cada población. Las repeticiones y las dos poblaciones se simularon de "
            "forma independiente. Las latencias se expresan en milisegundos.",
        )
        _parrafo(
            pagina, 0.48,
            f"Normal con media {normal.media_teorica:g} ms y desviación estándar de "
            f"{sigma_normal:g} ms. Exponencial con escala, media y desviación estándar "
            f"de {menor_n.media_teorica:g} ms. Se conservaron todas las observaciones, "
            "incluidos los posibles valores negativos de la población normal.",
        )
        _seccion(
            pagina, 0.36, "Estadísticos",
            "Para cada muestra se calculó su media. El error estándar empírico es la "
            "desviación estándar de las medias simuladas, con divisor B − 1. Se comparó "
            "con el error estándar teórico y se reescaló cada media para comparar "
            "distribuciones en las mismas unidades.",
        )
        pagina.text(
            0.09, 0.225,
            r"$EE_{\mathrm{teórico}}=\sigma/\sqrt{n}"
            r"\qquad U_n=(\bar{Y}-\mu)/(\sigma/\sqrt{n})$",
            fontsize=14,
        )
        _seccion(
            pagina, 0.175, "Entorno",
            f"Semilla {semilla}, generador numpy.random.default_rng. Python {python_version()}, "
            f"NumPy {np.__version__}, SciPy {scipy.__version__} y Matplotlib "
            f"{matplotlib.__version__}. Ejecución desde principal.py.",
        )
        pdf.savefig(pagina)

        pagina = _pagina(2, "Distribución de la media", "Medias y errores estándar")
        _tabla(
            pagina, (0.09, 0.615, 0.82, 0.245),
            ("Población", "n", "Media teór.", "Media emp.", "EE teórico", "EE empírico"),
            [
                (r.poblacion, str(r.n), f"{r.media_teorica:.2f}", f"{r.media_empirica:.2f}",
                 f"{r.ee_teorico:.3f}", f"{r.ee_empirico:.3f}")
                for r in resultados
            ],
        )
        _parrafo(
            pagina, 0.587,
            "La media empírica se mantiene cerca de la media poblacional y la dispersión "
            "de las medias se reduce al aumentar n. Los errores estándar empíricos "
            "siguen de cerca los valores teóricos. Las medias y los EE se expresan en ms.",
        )
        _insertar_figura(pagina, figuras[0], (0.055, 0.16, 0.89, 0.36))
        _parrafo(
            pagina, 0.14,
            "Figura 1. Cada panel muestra el histograma de densidad y una referencia "
            "normal centrada en la media poblacional con desviación σ/√n. Los paneles "
            "usan escalas distintas para mostrar toda la distribución observada.",
        )
        pdf.savefig(pagina)

        pagina = _pagina(3, "Medias estandarizadas", "Forma de la distribución")
        _parrafo(
            pagina, 0.84,
            "La estandarización centra la media en cero y cambia su escala a unidades "
            "de error estándar teórico. Con ejes comunes se puede comparar la forma "
            "entre poblaciones y tamaños sin que la escala de la latencia domine.",
        )
        _insertar_figura(pagina, figuras[1], (0.05, 0.40, 0.9, 0.39))
        _parrafo(
            pagina, 0.39,
            "Figura 2. Histogramas de densidad de las medias estandarizadas. La curva "
            "superpuesta es la densidad de la normal estándar.",
        )
        _seccion(
            pagina, 0.29, "Población normal",
            "La distribución de la media estandarizada es normal estándar para todos "
            "los tamaños. Las irregularidades de los histogramas reflejan la variación "
            "de una simulación finita.",
        )
        _seccion(
            pagina, 0.17, "Población exponencial",
            "La media estandarizada presenta asimetría hacia la derecha para el menor "
            "tamaño. Al aumentar n se acerca a la normal, como predice el TLC. "
            "El contraste de la página siguiente cuantifica la diferencia en la cola superior.",
        )
        pdf.savefig(pagina)

        pagina = _pagina(4, "Probabilidad de cola superior", "Comparación teórica y experimental")
        _parrafo(
            pagina, 0.845,
            "La proporción simulada cuenta las repeticiones en las que Uₙ supera 2. "
            "La normal estándar da la referencia del TLC y es exacta para la población "
            "normal. Para la exponencial se usa la distribución gamma de la suma, con "
            "forma n y escala igual a la de la población.",
        )
        pagina.text(
            0.09, 0.728,
            r"$P(U_n>2)=P(S_n>\theta(n+2\sqrt{n})),"
            r"\qquad S_n\sim\mathrm{Gamma}(n,\theta)$",
            fontsize=13,
        )
        _tabla(
            pagina, (0.09, 0.445, 0.82, 0.24),
            ("Población", "n", "Simulada", "EE MC", "TLC", "Exacta"),
            [
                (r.poblacion, str(r.n), f"{r.probabilidad_simulada:.5f}",
                 f"{r.error_estandar_monte_carlo:.5f}", f"{r.probabilidad_tlc:.5f}",
                 f"{r.probabilidad_exacta:.5f}")
                for r in resultados
            ],
        )
        _seccion(
            pagina, 0.402, "Incertidumbre de simulación",
            r"El EE Monte Carlo de $\hat{r}$ mide la variación esperada entre corridas. "
            r"Si $\hat{r}$ vale 0 o 1, el EE estimado es cero y resulta poco informativo.",
        )
        pagina.text(0.09, 0.295, r"$EE_{\mathrm{MC}}=\sqrt{\hat{r}(1-\hat{r})/B}$", fontsize=14)
        _seccion(
            pagina, 0.235, "Lectura de la cola exponencial",
            f"Para n = {menor_n.n}, la gamma exacta da {menor_n.probabilidad_exacta:.5f} y "
            f"la normal de referencia da {menor_n.probabilidad_tlc:.5f}. La simulación da "
            f"{menor_n.probabilidad_simulada:.5f}, con un EE MC de "
            f"{menor_n.error_estandar_monte_carlo:.5f}. "
            f"En n = {mayor_n.n} la gamma da {mayor_n.probabilidad_exacta:.5f}. "
            "La diferencia con la normal se reduce, y la gamma proporciona la "
            "referencia exacta para estos tamaños finitos.",
        )
        pdf.savefig(pagina)

        pagina = _pagina(5, "Tamaño de muestra y repeticiones", "Interpretación y limitaciones")
        _seccion(
            pagina, 0.84, "Efecto de n: precisión de cada media",
            f"Al pasar de n = {menor_n.n} a n = {mayor_n.n}, el EE teórico exponencial "
            f"pasa de {menor_n.ee_teorico:.2f} a {mayor_n.ee_teorico:.2f} ms. El EE "
            "teórico baja en proporción a 1/√n y la media poblacional sigue fija. "
            "Para la exponencial, aumentar n también mejora la referencia normal.",
        )
        ee_mc_referencia = sqrt(
            menor_n.probabilidad_exacta * (1 - menor_n.probabilidad_exacta) / repeticiones
        )
        _seccion(
            pagina, 0.675, "Efecto de B: precisión de la simulación",
            f"Con n fijo en {menor_n.n} para la exponencial, la probabilidad exacta "
            "permite calcular el EE Monte Carlo teórico. "
            f"Con B = {repeticiones_texto} es {ee_mc_referencia:.5f} y con "
            f"B = {cuatro_veces_b} sería {ee_mc_referencia / 2:.5f}. "
            "Cuadruplicar B reduce este EE a la mitad y conserva la misma "
            "distribución muestral.",
        )
        _seccion(
            pagina, 0.49, "Alcance y limitaciones",
            "Las latencias son sintéticas y se suponen independientes. Una secuencia "
            "real podría mostrar congestión, dependencia temporal o cambios de régimen. "
            "La normal admite valores negativos por construcción y la exponencial "
            "representa una forma específica de asimetría. Las conclusiones describen "
            "estos modelos y la incertidumbre de su simulación.",
        )
        _seccion(
            pagina, 0.30, "Conclusión",
            "Para mejorar la precisión de una media de latencias se necesitan más "
            "observaciones por muestra. Para afinar una estimación Monte Carlo se "
            "necesitan más repeticiones. En la población exponencial conviene contrastar "
            "las colas con la gamma cuando la aproximación normal aún difiere.",
        )
        _parrafo(
            pagina, 0.135,
            "Referencia del ejercicio: Universidad de Carabobo, FaCyT, CA0701, "
            "Unidad I, Distribuciones muestrales, pp. 57–62.",
        )
        pdf.savefig(pagina)


def _pagina(numero: int, titulo: str, subtitulo: str) -> Figure:
    pagina = Figure(figsize=(8.27, 11.69))
    pagina.text(0.09, 0.94, "ESTADÍSTICA INFERENCIAL  /  PROYECTO A", color=COLOR_TITULO, fontsize=10)
    pagina.text(0.09, 0.895, titulo, color=COLOR_TITULO, fontsize=22, weight="bold")
    pagina.text(0.09, 0.864, subtitulo, fontsize=12, color="#435b68")
    pagina.text(0.09, 0.045, "Universidad de Carabobo · FaCyT · CA0701", color="#435b68", fontsize=9)
    pagina.text(0.91, 0.045, str(numero), ha="right", color="#435b68", fontsize=9)
    return pagina


def _parrafo(pagina: Figure, y: float, texto: str) -> None:
    pagina.text(0.09, y, fill(texto, width=80), fontsize=10.5, va="top", linespacing=1.42)


def _seccion(pagina: Figure, y: float, titulo: str, texto: str) -> None:
    pagina.text(0.09, y, titulo, fontsize=12, color=COLOR_TITULO, weight="bold", va="top")
    _parrafo(pagina, y - 0.027, texto)


def _tabla(
    pagina: Figure,
    posicion: tuple[float, float, float, float],
    titulos: tuple[str, ...],
    filas: list[tuple[str, ...]],
) -> None:
    eje = pagina.add_axes(posicion)
    eje.set_axis_off()
    tabla = eje.table(cellText=filas, colLabels=titulos, cellLoc="center", bbox=(0, 0, 1, 1))
    tabla.auto_set_font_size(False)
    tabla.set_fontsize(9.0)
    for (fila, _), celda in tabla.get_celld().items():
        celda.set_edgecolor("white")
        if fila == 0:
            celda.set_facecolor(COLOR_TITULO)
            celda.get_text().set_color("white")
            celda.get_text().set_weight("bold")
        else:
            celda.set_facecolor("#edf3f6" if fila % 2 else "#f7f9fa")


def _insertar_figura(
    pagina: Figure, ruta: Path, posicion: tuple[float, float, float, float]
) -> None:
    eje = pagina.add_axes(posicion)
    eje.imshow(imread(ruta))
    eje.set_axis_off()
