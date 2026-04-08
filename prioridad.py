import os
import time

def tarea_pesada():
    suma = 0
    for i in range(50_000_000):  # carga moderada (no congela)
        suma += i
    return suma

print(f"PID del proceso: {os.getpid()}")

inicio = time.time()
resultado = tarea_pesada()
fin = time.time()

print(f"Resultado: {resultado}")
print(f"Tiempo de ejecución: {fin - inicio:.2f} segundos")