"""Módulo de filtrado de ruido térmico para calderas (Transductor RTD PT100).

Calcula el promedio móvil acumulado en tiempo lineal O(N) para reducir
el costo computacional frente al enfoque cuadrático O(N^2) de la Tarea 4.
"""

TEMPERATURAS_CALDERA = [110.5, 112.3, 115.8, 111.2, 118.4] * 2000


def filtrar_ruido_termico_optimizado(
    lecturas: list[float] | None = None,
) -> list[float]:
    """Calcula el promedio móvil de forma lineal evitando recálculos."""
    datos_entrada = (
        TEMPERATURAS_CALDERA if lecturas is None else lecturas
    )
    temperaturas_filtradas: list[float] = []
    acumulado = 0.0

    for indice, temperatura in enumerate(datos_entrada, start=1):
        acumulado += temperatura
        temperaturas_filtradas.append(acumulado / indice)

    return temperaturas_filtradas


if __name__ == "__main__":
    resultado_filtrado = filtrar_ruido_termico_optimizado()
    print(
        "Total de lecturas filtradas procesadas correctamente:",
        len(resultado_filtrado),
    )
    print(
        "Primeros 5 valores del promedio móvil:",
        resultado_filtrado[:5],
    )