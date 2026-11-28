"""
 PROYECTO: SUITE INTERACTIVA DE SIMULACIÑON DE SISTEMAS
 Asignatura: Simulacìon de Sistemas
 Descripción: Aplicacón interactiva de consola con navegación por menús para ejecutar modelos de
 cola, generadores congruenciales y pruebas estadisticas de aleatoridad.
"""

import sys
import numpy as np
import pandas as pd
from scipy import stats

# 1. Funciones de los ejercicos (mòdulos de código)

def ejec_colas_caja():
    # Ejercicio 1: Simulaciòn de una caja registradora (Eventos Discrtos)
    print ("\n" + "=" * 60)
    print ("SIMULACIÓN DE COLAS: ATENCIÓN EN VENTANILLA")
    print ("="*60)

    llegadas = [0 , 2, 3, 5]
    servicios = [3, 4, 2, 3]

    t_inicio, t_espera, t_salida, t_sistema = [], [], [], []

    t_caja_libre = 0

    for arr, dur in zip (llegadas, servicios):
        inicio = max (arr, t_caja_libre)
        espera = inicio - arr
        salida = inicio + dur
        sistema = salida - arr

        t_inicio.append(inicio)
        t_espera.append(espera)
        t_salida.append(salida)
        t_sistema.append(sistema)
        t_caja_libre = salida

    df = pd.DataFrame({
        'Cliente': range(1, len(llegadas) + 1),
        'T_Llegada': llegadas,
        'T_Servicio': servicios,
        'T_Inicio': t_inicio,
        'T_Espera_fila': t_espera,
        'T_Salida': t_salida,
        'T_Sistema': t_sistema
    })

    print ("\nTabla de Simulación:")
    print (df.to_string(index=False))
    print (f"\nPromedio de espera en fila: {df['T_Espera_fila'].mean():.2f} min")
    print (f"Promedio total en sistema: {df['T_Sistema'].mean():.2f} min")

def ejec_congruencial_mixto():
    #Ejecuciòn 2: Generador Congruencial Mixto
    print("\n" + "="*60)
    print("Generador congruencial mixto: X_{i+1} = (a*X_i + c) mod m")
    print("="*60)

    X0, a, c, m=4, 5, 7, 8
    Xi = X0
    historial = []

    for i in range(m):
        Xi_sig = (a * Xi + c) % m
        ri = Xi_sig / m
        historial.append({'Iteraciòn (i): ' i + 1, 'X_i': Xi_sig,})
