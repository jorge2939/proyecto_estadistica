"""Histogramas de medias muestrales y sus referencias normales."""

from pathlib import Path
from shutil import copyfile

from matplotlib.figure import Figure
import numpy as np
from scipy.stats import norm

from dominio.proyecto_1.parte_a import ResultadoMuestra


def guardar_histogramas(
    resultados: tuple[ResultadoMuestra, ...], directorio: Path
) -> tuple[Path, Path]:
    directorio.mkdir(parents=True, exist_ok=True)
    ruta_medias = directorio / "histogramas_medias.png"
    ruta_estandarizadas = directorio / "histogramas_estandarizados.png"

    _figura_histogramas(resultados, estandarizadas=False).savefig(ruta_medias, dpi=300)
    _figura_histogramas(resultados, estandarizadas=True).savefig(ruta_estandarizadas, dpi=300)
    _figura_poblaciones(resultados).savefig(directorio / "a_poblaciones_crudas.png", dpi=300)
    copyfile(ruta_estandarizadas, directorio / "a_tlc_convergencia.png")
    return ruta_medias, ruta_estandarizadas


def _figura_poblaciones(resultados: tuple[ResultadoMuestra, ...]) -> Figure:
    figura = Figure(figsize=(9, 4.2), constrained_layout=True)
    ejes = figura.subplots(1, 2)
    casos = [resultado for resultado in resultados if resultado.observaciones is not None]
    for eje, resultado in zip(ejes, casos):
        eje.hist(
            resultado.observaciones, bins=40, density=True, color="#87b7ce",
            edgecolor="white", linewidth=0.4,
        )
        eje.set_title(f"{resultado.poblacion} · n = {resultado.n}")
        eje.set_xlabel("Latencia individual (ms)")
        eje.grid(axis="y", color="#d9e2e8", linewidth=0.6)
        eje.set_axisbelow(True)
        eje.spines["top"].set_visible(False)
        eje.spines["right"].set_visible(False)
    figura.suptitle("Distribución de las latencias individuales", color="#18384b")
    figura.supylabel("Densidad")
    return figura


def _figura_histogramas(
    resultados: tuple[ResultadoMuestra, ...], *, estandarizadas: bool
) -> Figure:
    poblaciones = ("Normal", "Exponencial")
    columnas = len(resultados) // len(poblaciones)
    figura = Figure(figsize=(max(7, 3.5 * columnas), 5.8))
    ejes = figura.subplots(
        len(poblaciones), columnas, squeeze=False, sharex=estandarizadas, sharey=estandarizadas
    )
    limites_comunes = None
    if estandarizadas:
        limites_comunes = (
            min(-4.0, min(fila.medias_estandarizadas.min() for fila in resultados)),
            max(4.0, max(fila.medias_estandarizadas.max() for fila in resultados)),
        )

    for fila, poblacion in enumerate(poblaciones):
        casos = [resultado for resultado in resultados if resultado.poblacion == poblacion]
        for eje, resultado in zip(ejes[fila], casos):
            if estandarizadas:
                valores = resultado.medias_estandarizadas
                media, desviacion = 0.0, 1.0
            else:
                valores = resultado.medias
                media, desviacion = resultado.media_teorica, resultado.ee_teorico

            minimo, maximo = limites_comunes or (
                min(valores.min(), media - 4 * desviacion),
                max(valores.max(), media + 4 * desviacion),
            )
            eje.hist(
                valores, bins=np.linspace(minimo, maximo, 37), density=True,
                color="#87b7ce", edgecolor="white", linewidth=0.4, label="Simulación",
            )
            puntos = np.linspace(minimo, maximo, 400)
            eje.plot(
                puntos, norm.pdf(puntos, loc=media, scale=desviacion),
                color="#a94024", linewidth=1.8, label="Referencia normal",
            )
            eje.set_title(f"{poblacion} · n = {resultado.n}", fontsize=11)
            eje.set_xlim(minimo, maximo)
            eje.grid(axis="y", color="#d9e2e8", linewidth=0.6)
            eje.set_axisbelow(True)
            eje.spines["top"].set_visible(False)
            eje.spines["right"].set_visible(False)

    figura.legend(
        *ejes[0, 0].get_legend_handles_labels(), loc="lower center",
        ncol=2, frameon=False, bbox_to_anchor=(0.5, 0.015),
    )
    titulo = (
        "Distribución de las medias estandarizadas"
        if estandarizadas
        else "Distribución de las medias muestrales"
    )
    figura.suptitle(titulo, fontsize=16, color="#18384b")
    figura.supylabel("Densidad", x=0.015)
    etiqueta_x = r"$U_n$ (sin unidades)" if estandarizadas else r"Media muestral $\bar{Y}$ (ms)"
    figura.supxlabel(etiqueta_x, y=0.10)
    figura.subplots_adjust(
        left=0.09, right=0.98, bottom=0.19, top=0.87, wspace=0.25, hspace=0.43
    )
    return figura
