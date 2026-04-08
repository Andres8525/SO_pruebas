import psutil
import time

lista = []
UMBRAL_RAM = 70  # límite seguro (puedes subir a 75 si quieres)

print(" Iniciando estrés de memoria (CTRL + C para detener)\n")

try:
    i = 0
    while True:
        ram = psutil.virtual_memory().percent

        # 🔴 Protección
        if ram >= UMBRAL_RAM:
            print(f"\n Límite alcanzado: {ram}% de RAM")
            print(" Deteniendo para proteger el sistema...")
            break

        # Consumir memoria progresivamente
        lista.append("x" * 1000)

        # Mostrar estado cada cierto tiempo
        if i % 50000 == 0:
            print(f"Elementos: {i} | RAM: {ram}%")
            time.sleep(0.1)

        i += 1

except KeyboardInterrupt:
    print("\n Detenido manualmente por el usuario")