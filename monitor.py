import psutil
import time
from datetime import datetime

UMBRAL_RAM = 80  # porcentaje

def monitorear():
    print(" Monitor iniciado (CTRL + C para detener)\n")

    try:
        while True:
            cpu = psutil.cpu_percent(interval=1)
            ram = psutil.virtual_memory().percent

            estado = f"[{datetime.now().strftime('%H:%M:%S')}] CPU: {cpu}% | RAM: {ram}%"
            print(estado)

            # Guardar log si supera el umbral
            if ram > UMBRAL_RAM:
                with open("log_ram.txt", "a") as f:
                    f.write(f"{datetime.now()} - ALERTA RAM: {ram}%\n")

            time.sleep(1)

    except KeyboardInterrupt:
        print("\n Monitor detenido por el usuario")

if __name__ == "__main__":
    monitorear()