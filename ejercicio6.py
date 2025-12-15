#6. Programa iterativo. Normalizador de datos con funciones creadas 
#Crea una función llamada normalizar(lista, modo) que reciba: 
#• Una lista de números reales 
#• Un modo de normalización: "minmax", "zscore" o "unit" 
#La función debe devolver una nueva lista sin modificar la original. 
#Modos: 
#Reglas: 
#"minmax" 
#x' = (x - min) / (max - min) 
#"zscore" 
#x' = (x - media) / desviación estandar 
#"unit" (vector unitario) 
#x' = x / ||vector||                 
#• Debe validar el modo 
#norma del vector  
#• Debe manejar división por cero 
#Dados: 
#Salida: 
#valores = [10, 20, 30] 
#[0.0, 0.5, 1.0] 
#[-1.224744871391589, 0.0, 1.224744871391589] 
#[0.2672612419124244, 0.5345224838248488, 0.8017837257372732] 
#Original: [10, 20, 30] 
#2 versiones: una con Python puro (sin librerías externas) y otra con librería NumPy
import math
def normalizar(lista,modo):
    datos=list(lista)
    n=len(datos)

    if n==0:
        return []
    if modo=="minmax":
        min_val=min(datos)
        max_val=max(datos)
        rango = max_val-min_val

        if rango ==0:
            return [0.0 for _ in datos]
        return [(x - min_val) / rango for x in datos]
    elif modo =="zscore":
        media = sum(datos)/n
        varianza = sum((x-media)**2 for x in datos) /n
        desviacion = math.sqrt(varianza)

        if desviacion ==0:
            return [0.0 for _ in datos]
        return [(x-media)/desviacion for x in datos]
    elif modo =="unit":
        suma_cuadrados = sum(x**2 for x in datos)
        norma = math.sqrt(suma_cuadrados)

        if norma ==0:
            return [0.0 for _ in datos]
        return [x/norma for x in datos]
    else:
        print (f"Error: Modo '{modo}' no reconocido.")
        return[]
    
valores =[10,20,30]

print(f"Original: {valores}")
print(f"MinMax:   {normalizar(valores, 'minmax')}")
print(f"Z-Score:  {normalizar(valores, 'zscore')}")
print(f"Unit:     {normalizar(valores, 'unit')}")

import numpy as np
def normalizar_numpy(lista,modo):
    arr=np.array(lista, dtype=float)
    if modo =="minmax":
        rango = arr.max()-arr.min()
        if rango==0:
            return np.zeros_like(arr)
        return (arr-arr.min())/rango
    elif modo=="zscore":
        # std() en numpy calcula la desviación poblacional por defecto
        desviacion = arr.std()
        if desviacion ==0:
            return np.zeros_like(arr)
        return (arr-arr.mean())/desviacion
    elif modo=="unit":
        # linalg.norm calcula la norma del vector (magnitud)
        norma = np.linalg.norm(arr)
        if norma==0:
            return np.zeros_like(arr)
        return arr/norma
    else:
        print("Modo no válido")
        return[]
print("\n--- Versión NumPy ---")
print(f"Original: {valores}")
print(f"MinMax:   {normalizar_numpy(valores, 'minmax')}")
print(f"Z-Score:  {normalizar_numpy(valores, 'zscore')}")
print(f"Unit:     {normalizar_numpy(valores, 'unit')}")