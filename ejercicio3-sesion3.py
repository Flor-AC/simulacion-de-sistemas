"""
    Módulo: Pruebas Estadìsticas para Nùmeros Pseudoaleatorios
    Ejercicio 3: Prueba de los promedios (prueba de uniformidad)
    Descripción: Evalúa si la media de una muestra de números pseudoaleatorios es
    estadísticamente gual a 0.5 con un nivel de confianza del 95%
"""

import math
import statistics

def prueba_promedio (R: list, alpha: float = 0.05) -> dict:
    """
    Realiza la prueba de los promedios (test Z) para verficiar uniformidad

    Parámetros:
    -----------
    R: list -> Lista de números pseudoaleatorios r_i en el intervalo (0,1)
    alpha: float -> Nivel de significancia (por defecto 0.05 para 95% de confianza)

    Retorna:
    --------
    dict -> Resultados cuantitativos y veredicto de la hipótesis.
    """
    n = len(R) #Tamaño de la muesra de números
    r_bar = statistics.fmean(R) #Media aritmética observada en la muestra

    # 1. Calculamos el estdístico de prueba Z0: (r_bar - 0.5) / (1 /sqrt(12 * n))
    error_estandar = 1 / math.sqrt(12 * n)
    Z0 = (r_bar - 0.5) / error_estandar

    # 2. Obtendremos el valor crítico de la distribucion normal estándar z_(alpha/2)
    Z_critico = statistics.NormalDist().inv_cdf(1 - alpha / 2)

    # 3. Regla de decisión: Si |Z0| < Z_critico, no se rechaza H0
    pasa_prueba = abs(Z0) < Z_critico

    # Armams el diccionario de retorno
    resultdos = {
        'n': n,
        'Media_Muestral': r_bar,
        'Estadistico_Z0': Z0,
        'Valor_Critico_Z': Z_critico,
        'Pasa_Prueba': pasa_prueba
    }
    return resultdos

#---Bloque principal de ejercicio ---
if __name__ == "__main__":
    # Serie de números r_i a probar
    datos_r = [0.375, 0.750, 0.625, 0.000, 0.875, 0.250, 0.125, 0.500, 0.450, 0.550]

    res = prueba_promedio(datos_r,alpha=0.05)

    print("=== PRUEBA DE PROMEDIOS (UNIFORMIDAD) ===")
    print(f"Cantidad de datos (n) : {res['n']}")
    print(f"Media obrvada (r_bar): {res['Estadistico_Z0']:.4f}")
    print(f"Límite Crítico (Z_alpha/2): +- {res['Valor_Critico_Z']:.4f}")
    print("----------------------------------------------------")
    if res['Pasa_Prueba']:
        print("DICTAMEN: APROBADO -> La muestra tiene una media estadísticamente aceptable de 0.5")
    else:
        print("DICTAMEN: RECHAZADO -> La muestra n cumple con la media de 0.5 esperada.")
